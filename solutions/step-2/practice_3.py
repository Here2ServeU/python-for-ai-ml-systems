ages = [2, 9, 0, 12, 5]
print("pets:", len(ages))

seniors = 0
for age in ages:
    if age >= 8:
        seniors = seniors + 1
print("seniors:", seniors)
