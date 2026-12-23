import pandas as pd
from sklearn.metrics import accuracy_score, f1_score

payments = pd.read_csv("data/transactions.csv")
truth = payments["is_fraud"]
always_no = [0] * len(payments)
print("payments:", len(payments))
print("fraud:", truth.sum())
print(f"accuracy: {accuracy_score(truth, always_no):.1%}")
print(f"F1: {f1_score(truth, always_no):.3f}")
