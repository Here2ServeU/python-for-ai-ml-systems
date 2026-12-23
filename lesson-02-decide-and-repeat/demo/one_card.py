# One pet card. A dictionary holds many facts, each with a label.
pet = {"name": "Pepper", "kind": "dog", "age": 2}

print("Name:", pet["name"])
print("Age:", pet["age"])

if pet["age"] < 1:
    print("Group: puppy")
else:
    print("Group: adult")
