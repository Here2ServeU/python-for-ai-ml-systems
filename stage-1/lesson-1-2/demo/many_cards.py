# Many pet cards. A list holds the pets, and a loop visits each one.
pets = [
    {"name": "Pepper", "kind": "dog", "age": 2},
    {"name": "Luna", "kind": "cat", "age": 0},
    {"name": "Clover", "kind": "rabbit", "age": 5},
]


def age_group(age):
    if age < 1:
        return "baby"
    else:
        return "grown-up"


for pet in pets:
    group = age_group(pet["age"])
    print(f"{pet['name']} the {pet['kind']}: {group}")
