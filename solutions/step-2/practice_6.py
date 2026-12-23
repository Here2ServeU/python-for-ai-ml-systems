pets = [
    {"name": "Biscuit", "age": "3"},
    {"name": "Olive", "age": ""},
    {"name": "Hazel", "age": "2"},
]

missing = 0
with open("my-work/good_pets.txt", "w", encoding="utf-8") as file:
    for pet in pets:
        if pet["age"] == "":
            print(f"{pet['name']}: age is missing")
            missing = missing + 1
        else:
            file.write(f"{pet['name']}, {pet['age']}\n")
print("missing ages:", missing)
print("saved my-work/good_pets.txt")
