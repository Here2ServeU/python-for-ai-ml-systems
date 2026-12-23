import json
from pathlib import Path

OFFLINE = True

def estimate_cost(input_tokens: int, output_tokens: int) -> float:
    return round((input_tokens / 1_000_000) * 3.0 + (output_tokens / 1_000_000) * 15.0, 6)

def main():
    cost = estimate_cost(200, 60)
    summary = (
        "# Pet Shelter Helper Summary\n\n"
        f"- Mode: {'OFFLINE' if OFFLINE else 'LIVE'}\n"
        f"- Estimated AI call cost: ${cost:.6f}\n"
        "- Next step: hand off model/card.json to DevOps (pet-service)\n"
    )
    out = Path("module-03/summary.md")
    out.write_text(summary, encoding="ascii")
    print(f"Wrote {out} (estimated cost ${cost:.6f})")

if __name__ == "__main__":
    main()
