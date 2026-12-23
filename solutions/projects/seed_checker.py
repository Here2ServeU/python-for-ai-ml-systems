import pandas as pd
from sklearn.model_selection import train_test_split

pets = pd.read_csv("data/pets.csv")


def first_three(seed):
    train, _ = train_test_split(pets, test_size=0.2, random_state=seed)
    return list(train["pet_id"][:3])


print("seed 42, twice:", first_three(42) == first_three(42))
print("seed 42 and 7: ", first_three(42) == first_three(7))
