# Count as you go. Start at 0, and add 1 for each adult dog.
pets = [
    {"name": "Pepper", "age": 2},
    {"name": "Luna", "age": 0},
    {"name": "Clover", "age": 5},
]

adults = 0
for pet in pets:
    if pet["age"] >= 1:
        adults = adults + 1

print("adults:", adults)
