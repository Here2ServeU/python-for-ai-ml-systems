def dog_years(age):
    """One year for a person is about 7 for a dog."""
    return age * 7


def count_seniors(ages):
    """Count the pets that are 8 or older."""
    seniors = 0
    for age in ages:
        if age >= 8:
            seniors = seniors + 1
    return seniors


print("dog years:", dog_years(2))
print("seniors:", count_seniors([2, 9, 0, 12, 5]))
