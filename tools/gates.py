import json
from pathlib import Path

def main():
    required = [
        "README.md", "START-HERE.md", "LEARN-TOGETHER.md",
        "COURSE_MAP.md", "PROGRESS.md", "GLOSSARY.md",
        "CHANGELOG.md", "LICENSE", "SECURITY.md",
        "Makefile", ".env.example", ".gitignore",
        ".devcontainer/devcontainer.json", ".github/workflows/ci.yml",
        "docs/EXPLAINER.md", "docs/CAPSTONE.md", "docs/REVIEW.md",
        "docs/VERSIONS.md", "docs/FIRST-TIMER-TEST.md",
        "setup/doctor.sh", "setup/ready.sh",
        "tools/readability.py", "tools/gates.py",
        "model/card.json",
    ]
    missing = [p for p in required if not Path(p).exists()]
    if missing:
        raise SystemExit(f"Gate check failed. Missing: {', '.join(missing)}")

    card = json.loads(Path("model/card.json").read_text(encoding="utf-8"))
    assert card["target_service"] == "pet-service"
    print("All v6 repo gates passed.")

if __name__ == "__main__":
    main()
