import csv, json
from pathlib import Path

def main():
    csv_path = Path("data/pets.csv")
    if not csv_path.exists():
        raise SystemExit("error: data/pets.csv not found. Run: python3 data/make_pets.py")
    total = 0
    blank_ages = 0
    with csv_path.open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            total += 1
            if row["age_years"] == "":
                blank_ages += 1
    out = Path("module-01/report.json")
    report = {"total_rows": total, "blank_ages": blank_ages, "valid_ages": total - blank_ages}
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {out}: {report}")

if __name__ == "__main__":
    main()
