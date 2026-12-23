import csv
import json


def count_blank_ages(pets):
    """Count the pets whose age is blank."""
    blank = 0
    for pet in pets:
        if pet["age_years"] == "":
            blank = blank + 1
    return blank


# Read it
with open("data/pets.csv", encoding="utf-8") as file:
    pets = list(csv.DictReader(file))

# Check it
blank = count_blank_ages(pets)
report = {"total_rows": len(pets), "blank_ages": blank, "good_rows": len(pets) - blank}

# Report it
with open("my-work/example_report.json", "w", encoding="utf-8") as file:
    json.dump(report, file, indent=2)
print(report)
print("saved my-work/example_report.json")
