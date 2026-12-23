import json

pet = {"name": "Pepper", "kind": "dog", "age_years": 2}

print("CSV")
print("name,kind,age_years")
print("Pepper,dog,2")

print()
print("JSON")
print(json.dumps(pet, indent=2))

print()
print("JSONL")
print(json.dumps(pet))
print(json.dumps({"name": "Luna", "kind": "cat", "age_years": 0}))
