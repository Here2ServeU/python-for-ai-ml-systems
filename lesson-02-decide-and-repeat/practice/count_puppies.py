# Six new dogs came in today. Fill the 4 gaps marked ____ and run it again.
pets = [
    {"name": "Milo", "age": 0},
    {"name": "Rosie", "age": 4},
    {"name": "Bolt", "age": 0},
    {"name": "Nala", "age": 7},
    {"name": "Teddy", "age": 1},
    {"name": "Coco", "age": 0},
]

puppies = 0
for pet in ____:                  # gap 1: what holds all the dogs?
    print(pet["____"])            # gap 2: which label holds the name?
    if pet["age"] < ____:         # gap 3: a puppy is younger than what?
        puppies = ____            # gap 4: add 1 to the count

print("puppies:", puppies)
