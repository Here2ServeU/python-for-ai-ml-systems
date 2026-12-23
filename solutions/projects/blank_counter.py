import csv


def count_blank(rows: list, column: str) -> int:
    """Count the blank values in one column."""
    blank = 0
    for row in rows:
        if row[column] == "":
            blank = blank + 1
    return blank


with open("data/pets.csv", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))
for column in rows[0]:
    print(column, count_blank(rows, column))
