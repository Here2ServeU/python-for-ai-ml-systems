"""For course authors: does the repo keep its own rules? Run: python tools/gates.py"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
listed = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True, check=True)
files = [ROOT / name for name in listed.stdout.splitlines() if (ROOT / name).is_file()]
problems = []

MUST_HAVE = """README.md START-HERE.md LEARN-TOGETHER.md COURSE_MAP.md PROGRESS.md GLOSSARY.md CHANGELOG.md LICENSE
SECURITY.md Makefile course.py requirements.txt .env.example .gitignore docs/EXPLAINER.md docs/CAPSTONE.md docs/REVIEW.md
docs/VERSIONS.md docs/FIRST-TIMER-TEST.md projects/README.md solutions/README.md""".split()
problems += [f"missing: {name}" for name in MUST_HAVE if not (ROOT / name).exists()]

HEADINGS = ["## The story", "## New words", "## Break it, then fix it", "## Lab", "## Checkpoint",
            "## Stuck?", "## Self-check", "## Teach it back", "## Your win"]
for lesson in sorted(ROOT.glob("lesson-*/README.md")):
    text, name = lesson.read_text(encoding="utf-8"), lesson.parent.name
    places = [text.find("\n" + heading) for heading in HEADINGS]
    if -1 in places or places != sorted(places):
        problems.append(f"{name}: a section is missing or out of order")
    if "> **Core idea:**" not in text:
        problems.append(f"{name}: no core idea")
    if "**Your station:**" not in text:
        problems.append(f"{name}: doesn't name its station on the one picture")
    if "typed exactly as written, from the course folder" not in text:
        problems.append(f"{name}: doesn't say where the commands run")
    words = text.split("## New words")[1].split("\n## ")[0]
    if len(re.findall(r"^\| \*\*", words, re.M)) > 3:
        problems.append(f"{name}: more than 3 new words")
    if not (ROOT / "solutions" / name).is_dir():
        problems.append(f"{name}: no sample answer")

SECRET = re.compile(r"sk-ant-[\w-]{10,}|AKIA[0-9A-Z]{16}|gh[pousr]_\w{30,}|github_pat_\w{20,}|-----BEGIN [A-Z ]*PRIVATE KEY")
LEARNER_AGE = re.compile(r"\b\d+[- ]year[- ]old\b|\bboy or girl\b|\bages? \d+ and (?:up|over)\b", re.I)
for file in files:
    if file.suffix in {".pptx", ".mp4", ".zip", ".key", ".srt"}:
        problems.append(f"{file.name}: presenter files stay out of the repo")
        continue
    text = file.read_text(encoding="utf-8", errors="ignore")
    if SECRET.search(text):
        problems.append(f"{file.relative_to(ROOT)}: looks like a secret")
    if file.suffix == ".md" and (LEARNER_AGE.search(text) or re.search(r"\[(?:ADD|VERIFY)\b", text)):
        problems.append(f"{file.relative_to(ROOT)}: mentions a learner's age, or has an unfinished mark")

if problems:
    sys.exit("RED\n  " + "\n  ".join(problems))
print("GREEN: every gate passed.")
