import pandas as pd
from sklearn.linear_model import LogisticRegression

CLUES = ["age_years", "kind", "size", "house_trained"]

# 1. Read the pets. Skip the ones with no age, like in Step 4.
pets = pd.read_csv("data/pets.csv").dropna(subset=["age_years"])

# 2. Turn words into numbers, because models only read numbers.
clues = pd.get_dummies(pets[CLUES])
answers = pets["adopted_soon"]            # 1 = adopted soon, 0 = still waiting

# 3. Study.
model = LogisticRegression(max_iter=1000, class_weight="balanced")
model.fit(clues, answers)

# 4. Guess about two new pets.
new_pets = pd.DataFrame([
    {"age_years": 0, "kind": "cat", "size": "small", "house_trained": "yes"},
    {"age_years": 9, "kind": "dog", "size": "large", "house_trained": "no"},
])
new_clues = pd.get_dummies(new_pets).reindex(columns=clues.columns, fill_value=0)
chances = model.predict_proba(new_clues)[:, 1]

print(f"kitten:        {chances[0]:.0%} chance of a home soon")
print(f"older big dog: {chances[1]:.0%} chance of a home soon")
