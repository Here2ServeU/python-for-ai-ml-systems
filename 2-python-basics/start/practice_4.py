# Practice 4. Replace each ____.
pets = [
    {"name": "Milo", "kind": "cat", "age": 0},
    {"name": "Rosie", "kind": "dog", "age": 4},
]

cats = 0
for pet in pets:
    print(f"{pet['____']}, age {pet['age']}")   # gap 1: which label holds the name?
    if pet["____"] == "cat":                    # gap 2: which label holds cat or dog?
        cats = cats + 1
print("cats:", cats)
