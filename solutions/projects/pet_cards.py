pets = [
    {"name": "Pepper", "kind": "dog", "age": 2},
    {"name": "Luna", "kind": "cat", "age": 0},
    {"name": "Clover", "kind": "rabbit", "age": 5},
]
for pet in pets:
    print("+----------------+")
    print(f"| {pet['name']:<14} |")
    print(f"| {pet['kind']}, age {pet['age']}".ljust(17) + "|")
print("+----------------+")
