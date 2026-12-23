import pandas as pd
from sklearn.model_selection import train_test_split

pets = pd.read_csv("data/pets.csv").dropna(subset=["age_years"])

# First hide the test pile. Then split what is left.
rest, test = train_test_split(pets, test_size=0.2, random_state=42, stratify=pets["adopted_soon"])
train, validation = train_test_split(rest, test_size=0.25, random_state=42, stratify=rest["adopted_soon"])

print("train:", len(train))
print("validation:", len(validation))
print("test:", len(test))
print("first pet in the train pile:", train.iloc[0]["name"])
