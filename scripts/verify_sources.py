#!/usr/bin/env python3
"""Check the skills' citations and quotations against local copies of the source texts.

The source texts are not part of this repository. Put plain-text copies in one folder:

  ADP3-0.txt, FM3-12.txt, JP5-0.txt ...   doctrine converted with pdftotext -layout
                                          (file name = publication without spaces)
  SunTzu_Giles.txt              Giles translation, verses numbered "18. ..." under "CHAPTER <name>" lines
  Gorinsho.txt                  the text of Go Rin no Sho
  ch01.txt ... ch50.txt         Handbook chapters (optional)

It reports doctrine paragraphs that do not exist, Sun Tzu verses that do not exist, Go Rin no Sho sections whose
name cannot be found, and English quotations (text in double quotes) that appear in no source.

Usage: python3 scripts/verify_sources.py SOURCE_DIR
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import SKILLS_DIR, find_citations, skill_bodies  # noqa: E402

ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8, "IX": 9, "X": 10,
         "XI": 11, "XII": 12, "XIII": 13}
QUOTE = re.compile(r"\"([^\"]{12,})\"|“([^”]{12,})”")
MIN_QUOTE_WORDS = 3


def normalize(text):
    text = text.replace(" ", " ").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    text = re.sub(r"-\s*\n\s*", "", text)
    return re.sub(r"\s+", " ", text).lower()


def cites_checkable_source(rest_of_line):
    """A quotation is checked only when the next citation on its line is doctrine, Sun Tzu, or the Handbook.

    Quotations of Go Rin no Sho are translations, and other quoted text in the skills is the authors' own example.
    """
    match = re.search(r"\(([^)]*)\)", rest_of_line)
    return bool(match) and bool(re.match(r"(ADP|FM|ATP|JP) |Sunzi |Chs?\. ", match.group(1)))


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
    corpus = normalize("\n".join(texts.values()))
    problems = 0
    for skill_dir in sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir()):
        for file_name, body in skill_bodies(skill_dir):
            problems += check_body(f"{skill_dir.name}/{file_name}", body, texts, verses, corpus)
    print("OK  すべての引用を原文で確認しました" if not problems else f"{problems} 件の問題があります")
    return 1 if problems else 0


def check_body(label, body, texts, verses, corpus):
    problems = 0
    for key in sorted(find_citations(body)):
        problem = check_key(key, texts, verses)
        if problem:
            problems += 1
            print(f"NG  {label}: {key}: {problem}")
    for line in body.splitlines():
            for match in QUOTE.finditer(line):
                quote = match.group(1) or match.group(2)
                if len(quote.split()) < MIN_QUOTE_WORDS or not cites_checkable_source(line[match.end():]):
                    continue
                parts = [normalize(part).strip(" .,") for part in quote.split("...")]
                if not all(part in corpus for part in parts if part):
                    problems += 1
                    print(f"NG  {label}: 引用が原文に見つかりません: \"{quote}\"")
    return problems


if __name__ == "__main__":
    sys.exit(main())
