import csv
import random
from pathlib import Path

def main():
    rng = random.Random(42)
    out = Path(__file__).parent / "pets.csv"
    species_list = ["dog", "cat"]
    sizes = ["small", "medium", "large"]
    blank_indices = set(rng.sample(range(1000), 27))
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["pet_id", "species", "size", "age_years", "vaccinated", "adopted_fast"])
        for i in range(1000):
            sp = rng.choice(species_list)
            sz = rng.choice(sizes)
            age = "" if i in blank_indices else round(rng.uniform(0.5, 12.0), 1)
            vax = rng.choice([0, 1])
            score = (1 if vax else 0) + (1 if (age != "" and age < 4) else 0) + (1 if sz == "small" else 0)
            adopted = 1 if score >= 2 else 0
            w.writerow([i + 1, sp, sz, age, vax, adopted])
    print(f"Wrote {out} (1000 rows, 27 blank ages)")

if __name__ == "__main__":
    main()
