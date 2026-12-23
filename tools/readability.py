"""For course authors: how hard is each lesson to read? It reports, and never fails. Run: python tools/readability.py

It skips code, tables, links and glossary words, because real terms raise the score unfairly.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
terms = re.findall(r"^\| \*\*(.+?)\*\*", (ROOT / "GLOSSARY.md").read_text(encoding="utf-8"), re.M)
terms += ["Python", "FastAPI", "VS Code", "terminal", "PowerShell"]


def prose(text):
    text = re.sub(r"```.*?```|<!--.*?-->|<[^>]+>", " ", text, flags=re.S)
    text = re.sub(r"^\s*(\||#|---).*$", ".", text, flags=re.M)
    text = re.sub(r"`[^`]*`", "it", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"^\s*(?:[-*>]|\d+\.)\s+(?:\[ \])?", ". ", text, flags=re.M)
    return re.sub(r"[*_]", "", text)


def syllables(word):
    count = len(re.findall(r"[aeiouy]+", word.lower())) - (word.lower().endswith("e") and not word.lower().endswith("le"))
    return max(1, count)


for page in [ROOT / "README.md", ROOT / "START-HERE.md", *sorted(ROOT.glob("stage-*/lesson-*/README.md"))]:
    sentences = [re.findall(r"[A-Za-z']+", s) for s in re.split(r"[.!?:]+(?:\s|$)|\n\s*\n", prose(page.read_text(encoding="utf-8")))]
    sentences = [s for s in sentences if len(s) > 2]
    words = [w for s in sentences for w in s]
    plain = [w for w in words if w.lower() not in {t.lower() for t in terms}]
    grade = 0.39 * len(words) / len(sentences) + 11.8 * sum(map(syllables, plain)) / len(plain) - 15.59
    print(f"grade {grade:4.1f}  {page.relative_to(ROOT).as_posix()}")
    for sentence in sentences:
        if len(sentence) > 25:
            print(f"    long ({len(sentence)} words): {' '.join(sentence[:9])} ...")
