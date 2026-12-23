# Half done. Fill the 4 gaps marked ____ and run it again.
import csv
import json
import sys


def load_pets(path):
    """Read a CSV file and return one dictionary per pet."""
    try:
        with open(path, encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        sys.exit(f"error: {path} not found. Run this from the course folder, and check the file name.")


def is_number(text):
    """Return True if the text can be read as a number."""
    try:
        float(text)
        return True
    except ValueError:
        return False


def make_report(pets):
    """Count the blank ages, the bad ages and the good rows."""
    blank = 0
    bad = 0
    good = 0
    for pet in pets:
        if pet["age_years"] == ____:              # gap 1: how does a blank age look?
            blank = blank + 1
        elif is_number(pet["____"]):              # gap 2: which label holds the age?
            good = good + 1
        else:
            bad = ____                            # gap 3: add 1 to the bad count
    return {"total_rows": len(pets), "blank_ages": blank, "bad_ages": bad, "good_rows": good}


report = make_report(load_pets(____))             # gap 4: the messy file, in quotes
with open("my-work/report.json", "w", encoding="utf-8") as file:
    json.dump(report, file, indent=2)
print(report)
