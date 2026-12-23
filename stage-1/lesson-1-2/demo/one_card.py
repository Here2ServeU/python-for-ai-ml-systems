# One pet card. A dictionary holds values with labels.
pet = {"name": "Pepper", "kind": "dog", "age": 2}

print("Name:", pet["name"])
print("Age:", pet["age"])

if pet["age"] < 1:
    print("Group: baby")
else:
    print("Group: grown-up")
