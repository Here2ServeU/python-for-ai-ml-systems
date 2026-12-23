def describe_pet(pet: dict) -> str:
    status = "vaccinated" if pet["vaccinated"] else "needs shots"
    return f"{pet['name']} ({pet['species']}, {pet['age']}y) - {status}"

if __name__ == "__main__":
    pets = [
        {"name": "Milo", "species": "dog", "age": 2, "vaccinated": True},
        {"name": "Luna", "species": "cat", "age": 4, "vaccinated": False},
    ]
    for p in pets:
        print(describe_pet(p))
