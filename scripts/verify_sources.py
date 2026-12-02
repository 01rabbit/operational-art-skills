#!/usr/bin/env python3
"""Check the skills' citations and quotations against local copies of the source texts.

The source texts are not part of this repository. Put plain-text copies in one folder:

  ADP3-0.txt, FM3-12.txt, JP5-0.txt ...   doctrine converted with pdftotext -layout
                                          (file name = publication without spaces)
  SunTzu_Giles.txt              Giles translation, verses numbered "18. ..." under "CHAPTER <name>" lines
  Gorinsho.txt                  the text of Go Rin no Sho
  ch01.txt ... ch50.txt         Handbook chapters (optional)
  IJA_SentoKoyoSoan.txt, IJA_SentoKoyo.txt, IJA_SakusenYomurei.txt
                                Imperial Army manuals, NDL Digital Collections OCR text (PIDs 917148, 1457979, 1438366)
  Higuchi2023a.txt, Higuchi2023b.txt
                                Higuchi's two articles on 指揮の要訣, pdftotext -layout

It reports doctrine paragraphs that do not exist, Sun Tzu verses that do not exist, Go Rin no Sho sections whose
name cannot be found, and English quotations (text in double quotes) that appear in no source.

Usage: python3 scripts/verify_sources.py SOURCE_DIR
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import SKILLS_DIR, SKILLS_JA_DIR, find_citations, kanji_number, skill_bodies  # noqa: E402

ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8, "IX": 9, "X": 10,
         "XI": 11, "XII": 12, "XIII": 13}
QUOTE = re.compile(r"\"([^\"]{12,})\"|“([^”]{12,})”")
MIN_QUOTE_WORDS = 3
IJA_FILES = {"戦闘綱要草案": "IJA_SentoKoyoSoan", "戦闘綱要": "IJA_SentoKoyo", "作戦要務令": "IJA_SakusenYomurei"}
JA_QUOTE = re.compile(r"「([^「」]{8,})」")
OLD_FORMS = str.maketrans("實圖與獨斷餘屬對發應戰狀變隨鬪闘擊處歸當爲擧據數體從圓將兵團會關單總舊轉齊廣", "実図与独断余属対発応戦状変随闘闘撃処帰当為挙拠数体従円将兵団会関単総旧転斉広")
KANJI_NUMERALS = "〇一二三四五六七八九"
IJA_SECTION = re.compile(r"(?m)^[ \t　]*(綱[ \t　]*領|本[ \t　]*則|[総總][ \t　]*則)(?=[ \t　]*第|[ \t　]*$)")
IJA_ARTICLE = re.compile(r"(?m)^[ \t　]*第[ \t　]*([一二三四五六七八九十百](?:[ \t　]*[一二三四五六七八九十百])*)")


def kanji(number):
    """Write 1-999 as a kanji numeral the way the manuals number their articles."""
    hundreds, rest = divmod(number, 100)
    tens, ones = divmod(rest, 10)
    out = ""
    if hundreds:
        out += ("" if hundreds == 1 else KANJI_NUMERALS[hundreds]) + "百"
    if tens:
        out += ("" if tens == 1 else KANJI_NUMERALS[tens]) + "十"
    if ones:
        out += KANJI_NUMERALS[ones]
    return out


def normalize_ja(text):
    """Compare Japanese text without spaces, line breaks, or the difference between old and new kanji forms."""
    return re.sub(r"[\s〓・、。]", "", text.translate(OLD_FORMS)).replace("ヽ", "")


def normalize(text):
    text = text.replace(" ", " ").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    text = re.sub(r"-\s*\n\s*", "", text)
    return re.sub(r"\s+", " ", text).lower()


def quotation_sources(rest_of_line, japanese=False):
    """Return the source file stems named by the next parenthetical citation."""
    citation = re.search(r"[（(]([^()（）]*)[)）]", rest_of_line)
    if not citation:
        return set()
    sources = set()
    for key in find_citations(citation.group()):
        if japanese:
            if key.startswith("IJA "):
                sources.add(IJA_FILES[key.split()[1].split(":")[0]])
            elif key.startswith("Higuchi "):
                sources.add(key.replace(" ", ""))
        elif key.startswith("Handbook Ch. "):
            sources.add(f"ch{int(key.split()[-1]):02d}")
        elif key.startswith("Sunzi "):
            sources.add("SunTzu_Giles")
        elif key.startswith(("ADP ", "FM ", "ATP ", "JP ")):
            sources.add(key.split(",")[0].replace(" ", ""))
    return sources


def quotation_matches(parts, sources, texts):
    return any(all(part in texts[source] for part in parts if part) for source in sources if source in texts)


def load_sources(source_dir):
    texts = {}
    for path in Path(source_dir).glob("*.txt"):
        texts[path.stem] = path.read_text(encoding="utf-8", errors="ignore")
    return texts


def sunzi_verses(text):
    """Map chapter number to the set of verse numbers present, reading the 'CHAPTER' markers in order."""
    verses = {}
    chapter = 0
    for line in text.splitlines():
        if line.startswith("CHAPTER"):
            chapter += 1
            verses[chapter] = set()
            continue
        match = re.match(r"\s*(\d+)(?:,(\d+))?\.", line)
        if match and chapter:
            verses[chapter].update({int(match.group(1)), int(match.group(2) or match.group(1))})
    return verses


def check_key(key, texts, verses):
    if key.startswith("Handbook"):
        return None
    if key.startswith("Sunzi"):
        chapter, verse = key.split()[1].split(".")
        return None if int(verse) in verses.get(ROMAN[chapter], set()) else "節が見つかりません"
    if key.startswith("Gorin"):
        section = key.split(":", 1)[1]
        stem = re.sub(r"(と云ふ)?事$", "", section)
        stem = stem.replace("の卷", "").replace("之巻", "")
        gorin = texts.get("Gorinsho", "")
        return None if stem and stem in gorin else "項目名が原文に見つかりません"
    if key.startswith("IJA"):
        title, article = key.split()[1].split(":")
        text = texts.get(IJA_FILES[title])
        if text is None:
            return "原文ファイルがありません"
        koryo = article.startswith("綱領")
        marker = kanji(int(article.removeprefix("綱領")))
        sections = IJA_SECTION.split(text)
        headings = ["", *(re.sub(r"\s", "", heading) for heading in sections[1::2])]
        if koryo and "綱領" not in headings:
            return "綱領が見つかりません"
        for heading, section in zip(headings, sections[::2]):
            if (heading == "綱領") == koryo:
                if any(re.sub(r"\s", "", number) == marker for number in IJA_ARTICLE.findall(section)):
                    return None
        return "条が見つかりません"
    if key.startswith("Higuchi"):
        return None if texts.get("Higuchi" + key.split()[1]) else "原文ファイルがありません"
    publication, paragraph = key.split(", ")
    text = texts.get(publication.replace(" ", ""))
    if text is None:
        return "原文ファイルがありません"
    if paragraph.startswith("Table"):
        return None if paragraph in text else "表が見つかりません"
    if publication.startswith("JP"):
        footer = rf"(?m)^\s*(?:{re.escape(publication)}\s+)?{re.escape(paragraph)}(?:\s+{re.escape(publication)})?\s*$"
        return None if re.search(footer, text) else "ページが見つかりません"
    return None if re.search(rf"(?m)^\s*{re.escape(paragraph)}\.\s", text) else "段落が見つかりません"


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    texts = load_sources(sys.argv[1])
    verses = sunzi_verses(texts.get("SunTzu_Giles", ""))
    english = {name: normalize(text) for name, text in texts.items()}
    problems = 0
    for skill_dir in sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir()):
        for file_name, body in skill_bodies(skill_dir):
            problems += check_body(f"{skill_dir.name}/{file_name}", body, texts, verses, english)
    japanese = {name: normalize_ja(text) for name, text in texts.items() if name.startswith(("IJA_", "Higuchi"))}
    for skill_dir in sorted(path for path in SKILLS_JA_DIR.iterdir() if path.is_dir()):
        for file_name, body in skill_bodies(skill_dir):
            problems += check_japanese_quotes(f"{skill_dir.name}/{file_name}（日本語版）", body, japanese)
    print("OK  すべての引用を原文で確認しました" if not problems else f"{problems} 件の問題があります")
    return 1 if problems else 0


def check_japanese_quotes(label, body, japanese):
    """Check 「」 quotations whose next citation on the line is an Imperial Army manual or Higuchi's articles."""
    problems = 0
    for line in body.splitlines():
        for match in JA_QUOTE.finditer(line):
            sources = quotation_sources(line[match.end():], japanese=True)
            if not sources:
                continue
            parts = [normalize_ja(part) for part in re.split(r"…+|\.\.\.", match.group(1))]
            if not quotation_matches(parts, sources, japanese):
                problems += 1
                print(f"NG  {label}: 引用が原文に見つかりません: 「{match.group(1)}」")
    return problems


def check_body(label, body, texts, verses, english):
    problems = 0
    for key in sorted(find_citations(body)):
        problem = check_key(key, texts, verses)
        if problem:
            problems += 1
            print(f"NG  {label}: {key}: {problem}")
    for line in body.splitlines():
        for match in QUOTE.finditer(line):
            quote = match.group(1) or match.group(2)
            if len(quote.split()) < MIN_QUOTE_WORDS:
                continue
            sources = quotation_sources(line[match.end():])
            if not sources:
                continue
            parts = [normalize(part).strip(" .,") for part in re.split(r"…+|\.\.\.", quote)]
            if not quotation_matches(parts, sources, english):
                problems += 1
                print(f'NG  {label}: 引用が原文に見つかりません: "{quote}"')
    return problems


if __name__ == "__main__":
    sys.exit(main())
