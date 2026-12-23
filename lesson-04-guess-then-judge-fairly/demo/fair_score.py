import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split

# Read it. Models only read numbers, so get_dummies turns words into yes/no columns.
pets = pd.read_csv("data/pets.csv").dropna(subset=["age_years"])
clues = pd.get_dummies(pets[["age_years", "kind", "size", "house_trained"]],
                       columns=["kind", "size", "house_trained"])
truth = pets["adopted_soon"]

# Split it into three piles. The test pile stays closed.
X_rest, X_test, y_rest, y_test = train_test_split(
    clues, truth, test_size=0.2, random_state=42, stratify=truth)
X_train, X_val, y_train, y_val = train_test_split(
    X_rest, y_rest, test_size=0.25, random_state=42, stratify=y_rest)

# Study the train pile. "balanced" tells the model to care about the rare answer.
model = LogisticRegression(max_iter=1000, class_weight="balanced")
model.fit(X_train, y_train)

# Score it on pets it has never seen.
guesses = model.predict(X_val)
print("pets scored:", len(X_val))
print(f"accuracy:  {accuracy_score(y_val, guesses):.3f}")
print(f"precision: {precision_score(y_val, guesses):.3f}")
print(f"recall:    {recall_score(y_val, guesses):.3f}")
print(f"F1:        {f1_score(y_val, guesses):.3f}")
