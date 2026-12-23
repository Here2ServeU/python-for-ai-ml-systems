pets = [
    {"name": "Milo", "age": 0},
    {"name": "Rosie", "age": 4},
    {"name": "Bolt", "age": 0},
    {"name": "Nala", "age": 7},
    {"name": "Teddy", "age": 1},
    {"name": "Coco", "age": 0},
]

puppies = 0
for pet in pets:
    print(pet["name"])
    if pet["age"] < 1:
        puppies = puppies + 1

print("puppies:", puppies)
