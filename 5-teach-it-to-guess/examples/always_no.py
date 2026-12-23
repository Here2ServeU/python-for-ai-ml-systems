import pandas as pd
from sklearn.metrics import accuracy_score, f1_score

pets = pd.read_csv("data/pets.csv").dropna(subset=["age_years"])
answers = pets["adopted_soon"]        # 1 = adopted soon, 0 = still waiting
always_no = [0] * len(pets)           # say "no" to every pet

print("pets:", len(pets))
print("really adopted soon:", answers.sum())
print("found by saying no:", 0)
print(f"right: {accuracy_score(answers, always_no):.1%}")
print(f"F1: {f1_score(answers, always_no):.3f}")
