import csv

with open("data/pets.csv", encoding="utf-8") as file:
    pets = list(csv.DictReader(file))

blank = 0
for pet in pets:
    if pet["age_years"] == "":
        blank = blank + 1

print("rows:", len(pets))
print("blank ages:", blank)
