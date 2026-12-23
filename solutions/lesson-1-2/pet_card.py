def age_group(age):
    if age < 1:
        return "baby"
    else:
        return "grown-up"


name = input("Pet's name? ")
age = int(input("Pet's age in years? "))
pet = {"name": name, "age": age}

print()
print("----- PET CARD -----")
print("Name: ", pet["name"])
print("Age:  ", pet["age"])
print("Group:", age_group(pet["age"]))
print("--------------------")
