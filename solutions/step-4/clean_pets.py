import csv
import json
import sys

DATA = "data/pets_messy.csv"
REPORT = "my-work/report.json"


def load_pets(path):
    """Read a CSV file and return one dictionary per pet."""
    try:
        with open(path, encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        sys.exit(f"error: {path} not found. Check the file name.")


def is_number(text):
    """Return True if the text can be read as a number."""
    try:
        float(text)
        return True
    except ValueError:
        return False


pets = load_pets(DATA)
blank = 0
bad = 0
good = 0
for pet in pets:
    age = pet["age_years"]
    if age == "":
        blank = blank + 1
    elif is_number(age):
        good = good + 1
    else:
        bad = bad + 1

report = {"total_rows": len(pets), "blank_ages": blank, "bad_ages": bad, "good_rows": good}
with open(REPORT, "w", encoding="utf-8") as file:
    json.dump(report, file, indent=2)
print(report)
