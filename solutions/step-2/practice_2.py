name = "Moose"
age = 9
size = "large"

if age < 1:
    group = "baby"
elif age < 8:
    group = "grown-up"
else:
    group = "senior"
print(f"{name} is a {group}.")

if size == "large":
    print(f"{name} needs a big bed.")
