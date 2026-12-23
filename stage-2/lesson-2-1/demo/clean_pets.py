import csv
import json
import sys

DATA = "data/pets.csv"
REPORT = "my-work/demo_report.json"


def load_pets(path: str) -> list:
    """Read a CSV file and return one dictionary per pet."""
    try:
        with open(path, encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        sys.exit(f"error: {path} not found. Run this from the course folder, and check the file name.")


def count_blank_ages(pets: list) -> int:
    """Count the pets whose age is blank."""
    blank = 0
    for pet in pets:
        if pet["age_years"] == "":
            blank = blank + 1
    return blank


pets = load_pets(DATA)
blank = count_blank_ages(pets)
report = {"total_rows": len(pets), "blank_ages": blank, "good_rows": len(pets) - blank}

with open(REPORT, "w", encoding="utf-8") as file:
    json.dump(report, file, indent=2)

print(report)
print("saved", REPORT)
