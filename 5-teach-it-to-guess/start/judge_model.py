# Half done. Fill the 4 gaps marked ____ and run it again.
import json

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split

PRICE_IN = 3.00      # practice prices, in dollars per million tokens
PRICE_OUT = 15.00

# Read it
pets = pd.read_csv("data/pets.csv").dropna(subset=["age_years"])
clues = pd.get_dummies(pets[["age_years", "kind", "size", "house_trained"]],
                       columns=["kind", "size", "house_trained"])
answers = pets["adopted_soon"]

# Split it
X_rest, X_test, y_rest, y_test = train_test_split(
    clues, answers, test_size=0.2, random_state=42, stratify=answers)
X_train, X_quiz, y_train, y_quiz = train_test_split(
    X_rest, y_rest, test_size=0.25, random_state=42, stratify=y_rest)

# Study, then guess
model = LogisticRegression(max_iter=1000, class_weight="balanced")
model.fit(____, ____)                          # gap 1: which two piles does it study?
guesses = model.predict(____)                  # gap 2: which pile does it guess on?

# Score it
f1 = round(float(f1_score(____, ____)), 3)   # gap 3: true answers first, then guesses
accuracy = round(float(accuracy_score(y_quiz, guesses)), 3)
precision = round(float(precision_score(y_quiz, guesses)), 3)
recall = round(float(recall_score(y_quiz, guesses)), 3)

# Price it
question = f"The model's F1 is {f1} and its accuracy is {accuracy}. Explain this to the shelter manager."
reply = (f"The helper's fair score (F1) is {f1}. It finds about two out of three pets who get adopted soon. "
         "It also raises many false alarms, so use it as a hint.")
tokens_in = len(question) // 4
tokens_out = len(reply) // 4
cost = (tokens_in * PRICE_IN + tokens_out * ____) / 1_000_000   # gap 4: price the words that come back

# Save it
metrics = {"accuracy": accuracy, "precision": precision, "recall": recall, "f1": f1,
           "tokens_in": tokens_in, "tokens_out": tokens_out, "cost_usd": cost}
with open("my-work/metrics.json", "w", encoding="utf-8") as file:
    json.dump(metrics, file, indent=2)
with open("my-work/summary.md", "w", encoding="utf-8") as file:
    file.write(f"# Pet Shelter Helper\n\n{reply}\n\nCost of this AI call: ${cost:.6f} (practice prices)\n")

print("F1:", f1)
print(f"cost of one AI call: ${cost:.6f}")
print("saved my-work/metrics.json and my-work/summary.md")
