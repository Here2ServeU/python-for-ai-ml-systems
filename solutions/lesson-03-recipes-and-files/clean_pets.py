import csv
import json
import sys

DATA = "data/pets_messy.csv"
REPORT = "my-work/report.json"


def load_pets(path: str) -> list:
    """Read a CSV file and return one dictionary per pet."""
    try:
        with open(path, encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        sys.exit(f"error: {path} not found. Run this from the course folder, and check the file name.")


def is_number(text: str) -> bool:
    """Return True if the text can be read as a number."""
    try:
        float(text)
        return True
    except ValueError:
        return False


def make_report(pets: list) -> dict:
    """Count the blank ages, the bad ages and the good rows."""
    blank = 0
    bad = 0
    good = 0
    for pet in pets:
        if pet["age_years"] == "":
            blank = blank + 1
        elif is_number(pet["age_years"]):
            good = good + 1
        else:
            bad = bad + 1
    return {"total_rows": len(pets), "blank_ages": blank, "bad_ages": bad, "good_rows": good}


report = make_report(load_pets(DATA))
with open(REPORT, "w", encoding="utf-8") as file:
    json.dump(report, file, indent=2)
print(report)
