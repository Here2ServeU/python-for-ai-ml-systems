# Many pet cards. A list holds the dogs, and a loop visits each one.
pets = [
    {"name": "Pepper", "age": 2},
    {"name": "Luna", "age": 0},
    {"name": "Clover", "age": 5},
]

for pet in pets:
    if pet["age"] < 1:
        group = "puppy"
    else:
        group = "adult"
    print(f"{pet['name']}: {group}")
