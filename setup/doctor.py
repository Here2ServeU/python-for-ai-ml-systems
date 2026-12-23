import sys
from pathlib import Path

def main():
    print("Python version:", sys.version.split()[0])
    checks = [
        ("README.md", Path("README.md").exists()),
        ("model/card.json", Path("model/card.json").exists()),
        ("data/make_pets.py", Path("data/make_pets.py").exists()),
    ]
    ok = True
    for name, passed in checks:
        print(f"[{'OK' if passed else 'MISSING'}] {name}")
        if not passed:
            ok = False
    if not ok:
        sys.exit(1)
    print("Environment check passed!")

if __name__ == "__main__":
    main()
