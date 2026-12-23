# A function is a recipe. The age goes in, and the group comes out.
def age_group(age):
    if age < 1:
        return "puppy"
    else:
        return "adult"


print(age_group(0))
print(age_group(5))
