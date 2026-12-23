#!/usr/bin/env python3
"""The course helper. `make check` and `python course.py check` do the same thing.

  python course.py check          the course itself works on this computer
  python course.py my-check       score your own work (add a lesson number to score just one: my-check 2)
  python course.py ready          are you ready for DevOps for AI/ML Systems?
  python course.py catch-up 4     copy the finished work from the lessons before 4 into a new folder
"""
import shutil
import subprocess
import sys
from pathlib import Path

from lab.checks import LESSONS, ROOT, folder_name, installed, score

WORK = ROOT / "my-work"


def need_tools():
    missing = [name for name in ("pandas", "scikit-learn", "fastapi", "httpx2", "pytest") if not installed(name)]
    if missing:
        sys.exit(f"error: missing {', '.join(missing)}. Turn on your box (.venv), then run: python -m pip install -r requirements.txt")


def check():
    need_tools()
    print("Checking the course. This takes 1 to 3 minutes.")
    done = subprocess.run([sys.executable, "-m", "pytest", "tests", "-q", "-p", "no:cacheprovider"], cwd=ROOT)
    if done.returncode:
        sys.exit("RED: something in the course doesn't work here. Read the first FAILED line above.")
    print("GREEN: the course works in this box.")


def my_check(lesson=""):
    if lesson and lesson not in LESSONS:
        sys.exit(f"error: no lesson {lesson}. Pick one of: {', '.join(LESSONS)}")
    unfinished = False
    for number in [lesson] if lesson else LESSONS:
        title, _, files, _ = LESSONS[number]
        result = score(number, WORK)
        print(f"Lesson {number} - {title}")
        if result is None:
            print(f"  not started: make {' and '.join('my-work/' + f for f in files)}")
            unfinished = unfinished or bool(lesson)
            continue
        for passed, hint in result:
            if not passed:
                print(f"  hint: {hint}")
        points = sum(passed for passed, _ in result)
        print(f"  Score: {points} / {len(result)}")
        unfinished = unfinished or points < len(result)
    if unfinished:
        sys.exit(1)


def ready(work=WORK):
    print("Ready for DevOps for AI/ML Systems?\n")
    to_do = 0
    for number, (_, skill, _, _) in LESSONS.items():
        result = score(number, work)
        points = sum(passed for passed, _ in result) if result else 0
        if points == 3:
            print(f"  [OK]   {number}  {skill}")
        else:
            to_do += 1
            print(f"  [TODO] {number}  {skill} ({points} / 3)")
            print(f"         next: python course.py my-check {number}")
    if to_do:
        sys.exit(f"\n{to_do} to finish. Start with the first 'next' line.")
    print("\nGREEN: you're ready for DevOps for AI/ML Systems.")


def catch_up(lesson=""):
    if lesson not in LESSONS or lesson == "1":
        sys.exit("error: add the lesson you want to start, like: python course.py catch-up 4")
    folder = ROOT / "catch-up" / f"before-lesson-{lesson}"
    if folder.exists():
        sys.exit(f"error: {folder.relative_to(ROOT)} is already there. Nothing was changed.")
    folder.mkdir(parents=True)
    for number in LESSONS:
        if number == lesson:
            break
        for name in LESSONS[number][2]:
            shutil.copy(ROOT / "solutions" / folder_name(number) / name, folder / name)
    print(f"Copied the finished work to {folder.relative_to(ROOT).as_posix()}. Your my-work folder is unchanged.")


def main():
    commands = {"check": check, "my-check": my_check, "ready": ready, "catch-up": catch_up}
    args = [arg for arg in sys.argv[1:] if arg]
    if not args or args[0] not in commands or len(args) > 2 or (len(args) == 2 and args[0] in ("check", "ready")):
        sys.exit(__doc__.strip())
    if args[0] in ("my-check", "ready"):
        lesson = args[1] if len(args) == 2 else ""
        if lesson not in ("1", "2", "3", "6"):      # these four run without extra tools
            need_tools()
    commands[args[0]](*args[1:])


if __name__ == "__main__":
    main()
