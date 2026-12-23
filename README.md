# Python for AI/ML Systems

**Build a Pet Shelter Helper in Python: read 1,000 pet records, train and fairly judge a real model, estimate what an AI call costs, and hand off a clean starter pack to DevOps.**

A hands-on course by **Emmanuel Naweji** · Transformed 2 Succeed (T2S). Written in plain, everyday words for beginners, families, and working pros.

📚 **Part of the T2S course library at `transformed2succeed.com/membership`.** Subscribe once and get access to **all** T2S courses.

Everything here is written in plain, everyday language. If a smart 12-year-old couldn't follow it, we wrote it wrong.

## Start here (Install Git, Python & VS Code)
1. **Mac setup:** [How To Install Git, Python and Visual Studio Code on Mac Computers](http://www.youtube.com/watch?v=8ZIiXg4XOY0)
2. **Windows setup:** [How to Install Git, Python and Visual Studio Code on Windows Computers](http://www.youtube.com/watch?v=f091sbQSv7I)
3. Follow **[START-HERE.md](START-HERE.md)**, turn on `.venv`, and run `bash setup/doctor.sh`.

## Where this course fits
**Course 2 of 4 prerequisites for Zero to AI/ML Systems Engineering:**

| # | Course | What it gives you |
| --- | --- | --- |
| 1 | [Linux for AI/ML Systems](https://github.com/Here2ServeU/linux-for-ai-ml-systems) | The terminal, files, processes |
| **2** | **Python for AI/ML Systems (you are here)** | **The Pet Shelter Helper: data in, a fairly tested model, metered summary, `model/card.json`** |
| 3 | [DevOps for AI/ML Systems](https://github.com/Here2ServeU/devops-for-ai-ml-systems) | That same model: saved, tested, online at `/predict` (`pet-service`), packed, and gated |
| 4 | Cloud for AI/ML (coming soon) | Bills, identity, networks, Terraform |

Then comes [Zero to AI/ML Systems Engineering](https://github.com/Here2ServeU/zero-2-ai-systems-engineer) (Chapters 01–05 start here; Chapters 06, 09, and 14–15 build on DevOps). After that comes the **ARK Agent Platform**, where AI agents are files in git.

## The one picture to keep in your head
**Your helper is a three-station assembly line** feeding the bakery in DevOps:

| In the assembly line | In your project |
| --- | --- |
| Station 1: Read the list | `data/pets.csv` (1,000 rows, 27 blank ages) -> clear error + `report.json` |
| Station 2: Guess who's next | 3-way split, pinned seed (`42`), F1 score -> `metrics.json` |
| Station 3: Check the meter | Token cost math, offline-first `summary.md`, `model/card.json` receipt |

## The 2-hour journey
| # | Module | Phrase | Deliverable | Time |
| --- | --- | --- | --- | --- |
| 00 | [Python Playground](module-00/README.md) | *Type it. Run it. Read it.* | Variables, `if`, loops, lists, dicts, functions | 25 min |
| 01 | [Read and Clean Data](module-01/README.md) | *Box it. Pin it. Rebuild it.* | `report.json` + 5,000-row fraud contrast | 25 min |
| 02 | [Trust Your Model](module-02/README.md) | *Don't trust the Desert Forecaster.* | `metrics.json` (F1 over naive accuracy) | 35 min |
| 03 | [Metered AI and Handoff](module-03/README.md) | *Check the meter.* | `summary.md` + `model/card.json` for `pet-service` | 35 min |

## Every module, the same two stages
| Stage | Question | Where | Cost |
| --- | --- | --- | --- |
| **1. Do the lab** | Can I solve it myself? | Your `.venv` (`practice/check.py` / `make my-check`) | Free |
| **2. Check it** | Does the whole module work end to end? | A throwaway run (`tests/e2e.py` / `make check`) | Free |

## Common beginner fixes
| If you see | Do this |
| --- | --- |
| `ModuleNotFoundError: No module named 'pandas'` | Turn on `.venv` first, then run `pip install -r requirements.txt`. |
| `data/pets.csv not found` | Run `python3 data/make_pets.py` from the repo root. |
| `ANTHROPIC_API_KEY is not set` | Leave `OFFLINE=true` in `.env` — the core course is 100% free offline. |

## Finish line
```bash
bash setup/ready.sh
```
When every check is green, you are ready for **DevOps for AI/ML Systems** (`pet-service`).

## License
Code: MIT. Course text and slides: © Emmanuel Naweji. See [LICENSE](LICENSE).
