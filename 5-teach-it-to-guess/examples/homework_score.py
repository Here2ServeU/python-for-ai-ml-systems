import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.model_selection import train_test_split

pets = pd.read_csv("data/pets.csv").dropna(subset=["age_years"])
clues = pd.get_dummies(pets[["age_years", "kind", "size", "house_trained"]])
answers = pets["adopted_soon"]
X_rest, X_test, y_rest, y_test = train_test_split(
    clues, answers, test_size=0.2, random_state=42, stratify=answers)
X_train, X_quiz, y_train, y_quiz = train_test_split(
    X_rest, y_rest, test_size=0.25, random_state=42, stratify=y_rest)

model = LogisticRegression(max_iter=1000, class_weight="balanced")
model.fit(X_train, y_train)

print(f"F1 on the homework: {f1_score(y_train, model.predict(X_train)):.3f}")
print(f"F1 on the quiz:     {f1_score(y_quiz, model.predict(X_quiz)):.3f}")
