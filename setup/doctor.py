"""Is this computer set up? Mac or Linux: python3 setup/doctor.py. Windows: python setup/doctor.py"""
import shutil
import sys
from pathlib import Path

problems = 0


def line(good, name, fix):
    global problems
    print(f"  [{'OK' if good else 'FIX'}] {name}")
    if not good:
        problems += 1
        print(f"        {fix}")


print("Python for AI/ML Systems - doctor\n")
line((3, 11) <= sys.version_info[:2] <= (3, 13), f"Python {sys.version.split()[0]}",
     "This course needs Python 3.11, 3.12 or 3.13. See 'Wrong Python version?' in START-HERE.md.")
line(shutil.which("git") is not None, "Git", "Install Git with the setup video in START-HERE.md.")
line(Path("data/pets.csv").exists(), "You're in the course folder", "Run: cd python-for-ai-ml-systems")
print("\nVS Code can't be checked from here. If it opens, it's fine.")
sys.exit("\nFix the lines above, then run this again." if problems else print("\nAll set. Go back to START-HERE.md, and build your box."))
