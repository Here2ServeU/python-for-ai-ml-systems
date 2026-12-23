#!/usr/bin/env python3
"""The course helper. Run it from the course folder.

  python course.py               your journey: what's done, and what's next
  python course.py demo          open the finished app in your browser
  python course.py my-check 2    score your own work for Step 2
  python course.py ready         finished? Check every step at once

  python course.py doctor        is this computer set up?
  python course.py check         does the course itself work on this computer?
  python course.py catch-up 5    copy the finished work from the steps before Step 5 into a new folder
"""
import shutil
import socket
import subprocess
import sys
import time
import webbrowser
from pathlib import Path

from tools.checks import FINISHED_APP, ROOT, STEPS, installed, practice, score

WORK = ROOT / "my-work"


def in_the_box():
    return sys.prefix != sys.base_prefix


def need_tools():
    missing = [name for name in ("pandas", "scikit-learn", "fastapi", "uvicorn", "httpx2", "pytest") if not installed(name)]
    if missing and not in_the_box():
        sys.exit("Your box is off. Turn on .venv, then try again. Forgot how? Open 1-start-here/README.md, part C.")
    if missing:
        sys.exit(f"Some tools are missing: {', '.join(missing)}. Run: python -m pip install -r requirements.txt")


def done(number, work):
    result = score(number, work)
    return bool(result) and all(passed for passed, _ in result)


def journey():
    print("Your journey to the Pet Shelter Helper\n")
    here = None
    for number, step in STEPS.items():
        if here is None and not done(number, WORK):
            here = number
            print(f"  [ ] Step {number}  {step.title}   <-- you are here")
        else:
            print(f"  [{'x' if here is None else ' '}] Step {number}  {step.title}")
    folder = STEPS[here].folder if here else "7-share-it"
    print(f"\nNext: open {folder}/README.md")


def free_port():
    for port in range(8000, 8020):
        with socket.socket() as spare:
            try:
                spare.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    sys.exit("error: ports 8000 to 8019 are all busy. Close the other apps, then try again.")


def ask_name():
    """Ask once for a first name, so the app can say who built it."""
    file = WORK / "name.txt"
    if file.exists() and file.read_text(encoding="utf-8-sig", errors="replace").strip():
        return
    try:
        name = input("What's your first name? ").strip()[:40]
    except EOFError:
        name = ""
    if name:
        file.write_text(name + "\n", encoding="utf-8")


def demo():
    need_tools()
    ask_name()
    port = free_port()
    print("Opening the Pet Shelter Helper. The first time can take a minute.")
    command = [sys.executable, "-m", "uvicorn", "app:app", "--app-dir", str(FINISHED_APP), "--port", str(port),
               "--log-level", "warning"]
    server = subprocess.Popen(command, cwd=ROOT)
    try:
        while server.poll() is None:
            with socket.socket() as knock:
                if knock.connect_ex(("127.0.0.1", port)) == 0:
                    break
            time.sleep(0.3)
        else:
            sys.exit("error: the app didn't start. The lines above say why.")
        address = f"http://127.0.0.1:{port}"
        print(f"\nYour app is open: {address}\nTo close it, come back here and press Ctrl + C.", flush=True)
        webbrowser.open(address)
        server.wait()
    except KeyboardInterrupt:
        print("\nClosed. See you at the next step.")
    finally:
        server.terminate()
        server.wait(timeout=20)


def check():
    need_tools()
    print("Checking the course. This takes 1 to 3 minutes.")
    result = subprocess.run([sys.executable, "-m", "pytest", "tools", "-q", "-p", "no:cacheprovider"], cwd=ROOT)
    if result.returncode:
        sys.exit("RED: something in the course doesn't work here. Read the first FAILED line above.")
    print("GREEN: the course works on this computer.")


def my_check(number=""):
    if number and number not in STEPS:
        sys.exit(f"error: there is no Step {number}. Pick one of: {', '.join(STEPS)}")
    if number not in ("1", "2", "3"):
        need_tools()
    unfinished = False
    for each in [number] if number else STEPS:
        step = STEPS[each]
        result = score(each, WORK)
        print(f"Step {each} - {step.title}")
        files = practice(WORK) if each == "2" else None
        if files:
            left = [name for name, right in files.items() if not right]
            print(f"  Practice: {6 - len(left)} of 6 done{'. Next: my-work/' + left[0] if left else ''}")
        if result is None:
            print(f"  not started: make {' and '.join('my-work/' + name for name in step.files)}")
            unfinished = unfinished or bool(number)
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
    need_tools()
    print("Is your Pet Shelter Helper finished?\n")
    to_do = 0
    for number, step in STEPS.items():
        if done(number, work):
            print(f"  [OK]   Step {number}  {step.skill}")
        else:
            to_do += 1
            print(f"  [TODO] Step {number}  {step.skill}")
            print(f"         next: python course.py my-check {number}")
    if to_do:
        sys.exit(f"\n{to_do} to finish. Start with the first 'next' line.")
    print("\nGREEN: you built a real app, and you're ready for DevOps for AI/ML Systems.")


def catch_up(number=""):
    if number not in ("3", "4", "5", "6"):
        sys.exit("error: add the step you want to start, from 3 to 6. For example: python course.py catch-up 5")
    folder = ROOT / "catch-up" / f"before-step-{number}"
    if folder.exists():
        sys.exit(f"error: {folder.relative_to(ROOT).as_posix()} is already there. Nothing was changed.")
    folder.mkdir(parents=True)
    for each in range(2, int(number)):
        for name in STEPS[str(each)].files:
            shutil.copy(STEPS[str(each)].sample / name, folder / name)
    print(f"Copied the finished work to {folder.relative_to(ROOT).as_posix()}. Your my-work folder is unchanged.")


def doctor():
    problems = 0

    def line(good, name, fix):
        nonlocal problems
        print(f"  [{'OK' if good else 'FIX'}] {name}")
        if not good:
            problems += 1
            print(f"        {fix}")
    print("Is this computer set up?\n")
    line((3, 11) <= sys.version_info[:2] <= (3, 13), f"Python {sys.version.split()[0]}",
         "This course needs Python 3.11, 3.12 or 3.13. The setup video shows how to install it.")
    line(shutil.which("git") is not None, "Git", "Install Git with the setup video in 1-start-here/README.md.")
    line((ROOT / "data/pets.csv").exists(), "The course files", "A file is missing. Download the course again.")
    if problems:
        sys.exit("\nFix the lines above, then run this again.")
    print("\nAll set.")


COMMANDS = {"demo": demo, "my-check": my_check, "ready": ready, "doctor": doctor, "check": check, "catch-up": catch_up}


def main():
    args = [arg for arg in sys.argv[1:] if arg]
    if not args:
        return journey()
    if args[0] not in COMMANDS or len(args) > (2 if args[0] in ("my-check", "catch-up") else 1):
        sys.exit(__doc__.strip())
    COMMANDS[args[0]](*args[1:])


if __name__ == "__main__":
    main()
