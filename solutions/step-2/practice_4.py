pets = [
    {"name": "Milo", "kind": "cat", "age": 0},
    {"name": "Rosie", "kind": "dog", "age": 4},
]

cats = 0
for pet in pets:
    print(f"{pet['name']}, age {pet['age']}")
    if pet["kind"] == "cat":
        cats = cats + 1
print("cats:", cats)
