# Practice 5. Replace each ____.
def dog_years(age):
    """One year for a person is about 7 for a dog."""
    ____ age * 7                  # gap 1: which word sends the answer back?


def count_seniors(ages):
    """Count the pets that are 8 or older."""
    seniors = 0
    for age in ages:
        if age >= 8:
            seniors = seniors + 1
    return ____                   # gap 2: what did we count?


print("dog years:", ____(2))      # gap 3: press the first button
print("seniors:", count_seniors([2, 9, 0, 12, 5]))
