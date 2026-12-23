import pandas as pd
from sklearn.metrics import accuracy_score, f1_score

pets = pd.read_csv("data/pets.csv").dropna(subset=["age_years"])
truth = pets["adopted_soon"]          # 1 = adopted soon, 0 = still waiting
always_no = [0] * len(pets)           # say "no" to every pet

print("pets:", len(pets))
print("really adopted soon:", truth.sum())
print(f"accuracy: {accuracy_score(truth, always_no):.1%}")
print(f"F1: {f1_score(truth, always_no):.3f}")
