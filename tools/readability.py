from pathlib import Path

def main():
    checked = 0
    for md in Path(".").rglob("*.md"):
        if ".git" in md.parts or ".catch-up" in md.parts:
            continue
        text = md.read_text(encoding="utf-8")
        assert len(text.strip()) > 0, f"Empty markdown file: {md}"
        checked += 1
    print(f"Readability check passed ({checked} markdown files checked).")

if __name__ == "__main__":
    main()
