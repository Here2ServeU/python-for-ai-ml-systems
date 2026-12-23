import sys
from pathlib import Path

def main():
    required = [
        "module-00/README.md",
        "module-01/README.md",
        "module-02/README.md",
        "module-03/README.md",
        "model/card.json",
    ]
    missing = [p for p in required if not Path(p).exists()]
    if missing:
        print("Missing files:", ", ".join(missing))
        sys.exit(1)
    print("READY: Course structure verified. You are ready for DevOps for AI/ML Systems!")

if __name__ == "__main__":
    main()
