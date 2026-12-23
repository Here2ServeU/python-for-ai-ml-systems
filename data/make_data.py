import csv
import random
from pathlib import Path

def main():
    rng = random.Random(42)
    out = Path(__file__).parent / "transactions.csv"
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["tx_id", "amount", "international", "is_fraud"])
        for i in range(5000):
            amt = round(rng.uniform(5.0, 500.0), 2)
            intl = rng.choice([0, 0, 0, 1])
            fraud = 1 if (intl == 1 and amt > 300) else 0
            w.writerow([i + 1, amt, intl, fraud])
    print(f"Wrote {out} (5000 rows)")

if __name__ == "__main__":
    main()
