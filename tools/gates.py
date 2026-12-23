"""For course authors: does the repo keep its own rules? Run: python tools/gates.py"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
listed = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True, check=True)
files = [ROOT / name for name in listed.stdout.splitlines() if (ROOT / name).is_file()]
problems = []

MUST_HAVE = """README.md COURSE_MAP.md LEARN-TOGETHER.md GLOSSARY.md CHANGELOG.md LICENSE SECURITY.md Makefile course.py requirements.txt
.env.example .gitignore tools/VERSIONS.md tools/FIRST-TIMER-TEST.md solutions/README.md my-work/README.md
7-share-it/build-your-own.md 7-share-it/remember-it.md 7-share-it/small-projects.md""".split()
problems += [f"missing: {name}" for name in MUST_HAVE if not (ROOT / name).exists()]

# Every folder a learner sees is a step in the journey, or one of these four.
ALLOWED = {"data", "my-work", "solutions", "tools"}
STEPS = sorted(p for p in ROOT.iterdir() if p.is_dir() and re.match(r"\d-", p.name))
problems += [f"extra folder: {name}" for name in {f.relative_to(ROOT).parts[0] for f in files if len(f.relative_to(ROOT).parts) > 1}
             if not name.startswith(".") and name not in ALLOWED | {p.name for p in STEPS}]

HEADINGS = ["**At the end of this step,**", "## The story", "## Good to know", "## Stuck?", "## Your win", "### Next"]
for number, step in enumerate(STEPS, 1):
    text = (step / "README.md").read_text(encoding="utf-8")
    if not step.name.startswith(f"{number}-") or f"You are here: Step {number} of {len(STEPS)}" not in text:
        problems.append(f"{step.name}: the step number is wrong")
    if "> **Big idea:**" not in text:
        problems.append(f"{step.name}: no big idea")
    if number == len(STEPS):
        continue
    wanted = [h for h in HEADINGS if number > 1 or h != "## Good to know"]
    places = [text.find("\n" + heading) for heading in wanted]
    if -1 in places or places != sorted(places):
        problems.append(f"{step.name}: a section is missing or out of order")
    if f"](../{STEPS[number].name}/README.md)" not in text.split("### Next")[1]:
        problems.append(f"{step.name}: no link to the next step")
    # The journey starts with a win. No error may show up before the learner's first success.
    first_win = text.find("**You should see")
    if re.search(r"\b\w+Error\b|Traceback", text[:first_win]):
        problems.append(f"{step.name}: an error shows up before the first win")
    if "|---|---|\n" in text and len(re.findall(r"^\| \*\*", text.split("## New words")[-1].split("\n## ")[0], re.M)) > 5:
        problems.append(f"{step.name}: more than 5 new words")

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
