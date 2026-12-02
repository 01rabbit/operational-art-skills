#!/usr/bin/env python3
"""Validate every skill in both languages and keep docs/coverage.md in step with what each skill cites.

skills/ holds the English skills and skills-ja/ the Japanese ones. Both must contain the same skill names, and each
pair must cite the same set of sources in its body (the Source section is not compared). A citation is one of:

  Handbook chapter     (Ch. 3)  （第3章）
  Army doctrine        (ADP 3-0, 4-17)  (FM 3-12, 2-18; ADP 3-90, 4-6)   paragraph number
  Joint doctrine       (JP 5-0, IV-25)  (JP 5-0, J-1)                    page number
  Sun Tzu (Giles)      (Sunzi VI.28)  (Sunzi IV.1–2)
  Go Rin no Sho        (Go Rin no Sho, Fire: 枕をおさふる事)  （五輪書・火之巻「枕をおさふる事」）
  Imperial Army manual (Sento Koyo Soan, art. 6) (Sento Koyo Soan, Koryo art. 5)  （戦闘綱要草案 第六）（戦闘綱要草案 綱領第五）
                       also Sento Koyo / 戦闘綱要 and Sakusen Yomurei / 作戦要務令; the number is the article
  Higuchi's articles   (Higuchi 2023a)  （樋口 2023a）

Usage:
  python3 scripts/check.py            # validate only; exits 1 on any problem or stale coverage
  python3 scripts/check.py --write    # validate and regenerate docs/coverage.md
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
SKILLS_JA_DIR = ROOT / "skills-ja"
COVERAGE_FILE = ROOT / "docs" / "coverage.md"

NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SOURCE_HEADINGS = ("## Source", "## 出典")
MAX_NAME_LENGTH = 64
MAX_DESCRIPTION_LENGTH = 1024

CHAPTER_PATTERNS = [
    re.compile(r"第(\d+)(?:\s*[〜~–-]\s*(\d+))?章"),
    re.compile(r"\bChs?\.\s*(\d+)(?:\s*[–-]\s*(\d+))?"),
]
PARENTHESES = re.compile(r"[（(]([^()（）]*)[)）]")
PUBLICATION = re.compile(r"^(ADP|FM|ATP|JP) (\d+(?:-\d+)*(?:\.\d+)?)$")
PARAGRAPH = re.compile(
    r"^((?:\d+|[IVX]+|[A-Z])-\d+)(?:\s*[–-]\s*(?:\d+|[IVX]+|[A-Z])-\d+)?(?: note)?$|^(?:Table|表) ?(\d+-\d+)$"
)
SUNZI = re.compile(r"Sunzi ([IVX]+)\.(\d+)(?:\s*[–-]\s*(\d+))?")
GORIN_SCROLLS = {"Earth": "地", "Water": "水", "Fire": "火", "Wind": "風", "Void": "空"}
GORIN_EN = re.compile(r"Go Rin no Sho, (Earth|Water|Fire|Wind|Void): ([^)）;]+)")
GORIN_JA = re.compile(r"五輪書・(地|水|火|風|空)之巻「([^」]+)」")
IJA_TITLES = {"Sento Koyo Soan": "戦闘綱要草案", "Sento Koyo": "戦闘綱要", "Sakusen Yomurei": "作戦要務令"}
IJA_EN = re.compile(r"(Sento Koyo Soan|Sento Koyo|Sakusen Yomurei), (Koryo )?art\. (\d+)")
IJA_JA = re.compile(r"(戦闘綱要草案|戦闘綱要|作戦要務令)\s?(綱領)?第([一二三四五六七八九十百]+)")
HIGUCHI = re.compile(r"(?:Higuchi|樋口) (2023[ab])")
KANJI_DIGITS = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}


def kanji_number(text):
    """Read a kanji numeral up to 999, such as 六 or 二百六十六."""
    total, digit = 0, 0
    for char in text:
        if char in KANJI_DIGITS:
            digit = KANJI_DIGITS[char]
        elif char in "十百":
            total += (digit or 1) * (10 if char == "十" else 100)
            digit = 0
    return total + digit


def parse_frontmatter(text):
    """Return the frontmatter as a dict of plain key: value lines, or None when it is missing."""
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return None
    fields = {}
    for line in match.group(1).splitlines():
        key, separator, value = line.partition(":")
        if separator:
            fields[key.strip()] = value.strip().strip('"')
    return fields


def doctrine_citations(text):
    """Collect publication-and-paragraph pairs from parentheses such as (ADP 3-0, 4-17; FM 3-12, 2-18)."""
    found = set()
    for inside in PARENTHESES.findall(text):
        for part in re.split(r"[;；]", inside):
            pieces = [piece.strip() for piece in re.split(r"[,、，]", part)]
            match = PUBLICATION.match(pieces[0]) if pieces else None
            if not match:
                continue
            publication = f"{match.group(1)} {match.group(2)}"
            for piece in pieces[1:]:
                paragraph = PARAGRAPH.match(piece)
                if paragraph:
                    found.add(f"{publication}, {paragraph.group(1) or 'Table ' + paragraph.group(2)}")
    return found


def find_citations(text):
    """Return every citation key in the text, normalized so that the English and Japanese forms compare equal."""
    keys = set()
    for pattern in CHAPTER_PATTERNS:
        for first, last in pattern.findall(text):
            for number in range(int(first), int(last or first) + 1):
                keys.add(f"Handbook Ch. {number}")
    keys |= doctrine_citations(text)
    for chapter, first, last in SUNZI.findall(text):
        for verse in range(int(first), int(last or first) + 1):
            keys.add(f"Sunzi {chapter}.{verse}")
    keys |= {f"Gorin {GORIN_SCROLLS[scroll]}:{section.strip()}" for scroll, section in GORIN_EN.findall(text)}
    keys |= {f"Gorin {scroll}:{section.strip()}" for scroll, section in GORIN_JA.findall(text)}
    keys |= {f"IJA {IJA_TITLES[title]}:{'綱領' if koryo else ''}{int(number)}" for title, koryo, number in IJA_EN.findall(text)}
    keys |= {f"IJA {title}:{koryo}{kanji_number(number)}" for title, koryo, number in IJA_JA.findall(text)}
    keys |= {f"Higuchi {year}" for year in HIGUCHI.findall(text)}
    return keys


def body_without_source(text):
    for heading in SOURCE_HEADINGS:
        if heading in text:
            return text.split(heading)[0]
    return text


def validate_skill(skill_dir):
    """Collect the problems in one skill folder so that all of them are reported in a single run."""
    skill_file = skill_dir / "SKILL.md"
    if not skill_file.is_file():
        return [f"{skill_dir.name}: SKILL.md がありません"]
    text = skill_file.read_text(encoding="utf-8")
    fields = parse_frontmatter(text)
    if fields is None:
        return [f"{skill_dir.name}: frontmatter がありません"]

    problems = []
    name = fields.get("name", "")
    description = fields.get("description", "")
    if name != skill_dir.name:
        problems.append(f"{skill_dir.name}: name '{name}' がフォルダ名と一致しません")
    if not NAME_PATTERN.match(name) or len(name) > MAX_NAME_LENGTH:
        problems.append(f"{skill_dir.name}: name は64文字以内の kebab-case にしてください")
    if not description:
        problems.append(f"{skill_dir.name}: description が空です")
    if len(description) > MAX_DESCRIPTION_LENGTH:
        problems.append(f"{skill_dir.name}: description が{MAX_DESCRIPTION_LENGTH}文字を超えています")
    if "<" in description or ">" in description:
        problems.append(f"{skill_dir.name}: description に山括弧は使えません")
    if not find_citations(body_without_source(text)):
        problems.append(f"{skill_dir.name}: 本文に出典の引用がひとつもありません")
    return problems


def skill_bodies(skill_dir):
    """Yield the citable text of a skill: SKILL.md up to its source list, then each reference file."""
    yield "SKILL.md", body_without_source((skill_dir / "SKILL.md").read_text(encoding="utf-8"))
    for reference in sorted((skill_dir / "references").glob("*.md")):
        yield f"references/{reference.name}", body_without_source(reference.read_text(encoding="utf-8"))


def body_citations(skill_dir):
    cited = set()
    for _, body in skill_bodies(skill_dir):
        cited |= find_citations(body)
    return cited


def compare_languages(en_dirs, ja_dirs):
    """Report skills present in only one language, and pairs whose bodies cite different sources."""
    problems = []
    en_names = {path.name for path in en_dirs}
    ja_names = {path.name for path in ja_dirs}
    for name in sorted(en_names - ja_names):
        problems.append(f"{name}: skills-ja/ に日本語版がありません")
    for name in sorted(ja_names - en_names):
        problems.append(f"{name}: skills/ に英語版がありません")
    for name in sorted(en_names & ja_names):
        if not all((root / name / "SKILL.md").is_file() for root in (SKILLS_DIR, SKILLS_JA_DIR)):
            continue
        en_cited = body_citations(SKILLS_DIR / name)
        ja_cited = body_citations(SKILLS_JA_DIR / name)
        if en_cited != ja_cited:
            problems.append(
                f"{name}: 英語版と日本語版で引用が違います（英語のみ {sorted(en_cited - ja_cited)}、"
                f"日本語のみ {sorted(ja_cited - en_cited)}）"
            )
    return problems


def source_group(key):
    if key.startswith("Handbook"):
        return "Handbook of Military Sciences"
    if key.startswith("Sunzi"):
        return "孫子（Giles 訳）"
    if key.startswith("Gorin"):
        return "五輪書"
    if key.startswith("IJA"):
        return "旧陸軍の典令範（" + key.split()[1].split(":")[0] + "）"
    if key.startswith("Higuchi"):
        return "樋口俊作の論考（教育訓練研究本部）"
    return key.split(",")[0]


def render_coverage(skill_dirs):
    """Build the source-to-skill table so readers can see which skill draws on which source."""
    citations = {skill_dir.name: body_citations(skill_dir) for skill_dir in skill_dirs}
    groups = {}
    for name, keys in citations.items():
        for key in keys:
            groups.setdefault(source_group(key), {}).setdefault(name, set()).add(key)
    lines = [
        "# 出典とスキルの対応",
        "",
        "`scripts/check.py --write` が各 SKILL.md（英語版）の本文の引用から生成します。手で編集しないでください。",
        "",
        "| 出典 | 引用数 | 参照しているスキル |",
        "|---|---:|---|",
    ]
    for group in sorted(groups):
        users = groups[group]
        count = len(set().union(*users.values()))
        lines.append(f"| {group} | {count} | {', '.join(sorted(users))} |")
    lines.append("")
    return "\n".join(lines)


def main():
    write = "--write" in sys.argv[1:]
    skill_dirs = sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir())
    ja_dirs = sorted(path for path in SKILLS_JA_DIR.iterdir() if path.is_dir())

    problems = [problem for skill_dir in skill_dirs + ja_dirs for problem in validate_skill(skill_dir)]
    problems += compare_languages(skill_dirs, ja_dirs)

    if not problems:
        coverage = render_coverage(skill_dirs)
        if write:
            COVERAGE_FILE.write_text(coverage, encoding="utf-8")
        elif not COVERAGE_FILE.exists() or COVERAGE_FILE.read_text(encoding="utf-8") != coverage:
            problems.append("docs/coverage.md が古くなっています。scripts/check.py --write を実行してください")

    for problem in problems:
        print(f"NG  {problem}")
    if problems:
        return 1
    print(f"OK  {len(skill_dirs)} スキル（英語版と日本語版）を確認しました")
    return 0


if __name__ == "__main__":
    sys.exit(main())
