# Half done. Fill the 4 gaps marked ____ and run it again.
import json

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

PRICE_IN = 3.00      # practice prices, in dollars per million tokens
PRICE_OUT = 15.00

# Read it
pets = pd.read_csv("data/pets.csv").dropna(subset=["age_years"])
clues = pd.get_dummies(pets[["age_years", "kind", "size", "house_trained"]],
                       columns=["kind", "size", "house_trained"])
truth = pets["adopted_soon"]

# Split it
X_rest, X_test, y_rest, y_test = train_test_split(
    clues, truth, test_size=0.2, random_state=42, stratify=truth)
X_train, X_val, y_train, y_val = train_test_split(
    X_rest, y_rest, test_size=0.25, random_state=42, stratify=y_rest)

# The first model: study, guess, score
model = LogisticRegression(max_iter=1000, class_weight="balanced")
model.fit(X_train, y_train)
guesses = model.predict(X_val)
f1 = round(float(f1_score(y_val, guesses)), 3)
accuracy = round(float(accuracy_score(y_val, guesses)), 3)
precision = round(float(precision_score(y_val, guesses)), 3)
recall = round(float(recall_score(y_val, guesses)), 3)

# The second model: the same three steps
second = DecisionTreeClassifier(max_depth=3, random_state=42)
second.fit(____, ____)                                   # gap 1: which two piles does it study?
second_guesses = second.predict(____)                    # gap 2: which pile does it guess on?
second_accuracy = round(float(accuracy_score(y_val, second_guesses)), 3)
second_f1 = round(float(f1_score(y_val, second_guesses)), 3)

# Pick the winner
if ____ > ____:                                          # gap 3: compare the two fair scores
    winner = "first"
else:
    winner = "second"

# Price it
question = f"The model's F1 is {f1} and its accuracy is {accuracy}. Explain this to the shelter manager."
reply = (f"The helper's fair score (F1) is {f1}. It finds about two out of three pets who get adopted soon. "
         "It also raises many false alarms, so use it as a hint.")
tokens_in = len(question) // 4
tokens_out = len(reply) // 4
cost = (tokens_in * PRICE_IN + tokens_out * ____) / 1_000_000   # gap 4: price the words that come back

# Save it
metrics = {"accuracy": accuracy, "precision": precision, "recall": recall, "f1": f1,
           "second_accuracy": second_accuracy, "second_f1": second_f1, "winner": winner,
           "tokens_in": tokens_in, "tokens_out": tokens_out, "cost_usd": cost}
with open("my-work/metrics.json", "w", encoding="utf-8") as file:
    json.dump(metrics, file, indent=2)
with open("my-work/summary.md", "w", encoding="utf-8") as file:
    file.write(f"# Pet Shelter Helper\n\n{reply}\n\nThe winner is the {winner} model: F1 {f1} against {second_f1}.\n\nCost of this AI call: ${cost:.6f} (practice prices)\n")

print(f"first model:  accuracy {accuracy:.3f}, F1 {f1:.3f}")
print(f"second model: accuracy {second_accuracy:.3f}, F1 {second_f1:.3f}")
print("winner:", winner)
print(f"cost of one AI call: ${cost:.6f}")
print("saved my-work/metrics.json and my-work/summary.md")
