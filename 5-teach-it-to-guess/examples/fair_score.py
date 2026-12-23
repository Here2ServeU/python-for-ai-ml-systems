import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split

pets = pd.read_csv("data/pets.csv").dropna(subset=["age_years"])
clues = pd.get_dummies(pets[["age_years", "kind", "size", "house_trained"]])
answers = pets["adopted_soon"]

# Deal the pets into three piles. The test pile stays closed.
X_rest, X_test, y_rest, y_test = train_test_split(
    clues, answers, test_size=0.2, random_state=42, stratify=answers)
X_train, X_quiz, y_train, y_quiz = train_test_split(
    X_rest, y_rest, test_size=0.25, random_state=42, stratify=y_rest)

# Study the train pile. Then guess on the quiz pile, which the model has never seen.
model = LogisticRegression(max_iter=1000, class_weight="balanced")
model.fit(X_train, y_train)
guesses = model.predict(X_quiz)

print("pets in the quiz:", len(y_quiz))
print("really adopted soon:", y_quiz.sum())
print("found by the model:", ((guesses == 1) & (y_quiz == 1)).sum())
print("false alarms:", ((guesses == 1) & (y_quiz == 0)).sum())
print(f"right: {accuracy_score(y_quiz, guesses):.1%}")
print(f"F1: {f1_score(y_quiz, guesses):.3f}")
