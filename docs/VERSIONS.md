# Versions

| Tool | Version | Why |
|---|---|---|
| Python | 3.11, 3.12 or 3.13 | The pinned tools were run on these |
| pandas, numpy, scikit-learn, scipy, joblib, FastAPI, uvicorn, httpx2 | See [requirements.txt](../requirements.txt) | The same pins as DevOps for AI/ML Systems |
| pytest | See [requirements.txt](../requirements.txt) | Runs the tests in Lesson 3.1 |
| `actions/checkout` | v4.2.2, pinned to a commit | Used by the automatic check on GitHub |
| `actions/setup-python` | v5.6.0, pinned to a commit | Used by the automatic check on GitHub |

**Data:** `data/pets.csv` has 1,000 made-up pets and 27 blank ages. It's the same file as in DevOps for AI/ML Systems:

```text
sha256 a836d137de712aaa2b9e2d0d9d9b90bf87593eccab587ae1a532db46a9cf9997
```

**AI prices:** the $3 and $15 in Lesson 2.2 are practice prices, not a quote from any company.
