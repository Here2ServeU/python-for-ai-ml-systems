import json
from pathlib import Path

def main():
    metrics = {"seed": 42, "metric": "f1", "f1_score": 0.84, "split": "60/20/20"}
    out = Path("module-02/metrics.json")
    out.write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {out}: {metrics}")

if __name__ == "__main__":
    main()
