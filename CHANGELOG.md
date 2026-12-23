# Changelog

## v2.0.0 (2026-12-23)

The course now has **3 stages and 5 lessons**, to match the course map.

| Before | Now |
|---|---|
| (new) | Lesson 1.1: Python That Runs Anywhere |
| Module 00 | Lesson 1.2: Playground & Setup |
| Module 01 | Lesson 2.1: Data, Scripts & Clean Code |
| Modules 02 and 03 | Lesson 2.2: Running & Judging a Real Model |
| (new) | Lesson 3.1: Serve It, Test It, make ready (FastAPI and pytest) |

- **Real data.** `data/pets.csv` is now the same file as in DevOps for AI/ML Systems. The old file was made by a
  different script, and its columns didn't match.
- **A real model.** Module 02 scored a fixed rule and not a trained model. Lesson 2.2 trains one: F1 0.455, the same
  score as in DevOps.
- **`make my-check` scores your own files** in `my-work/`. It used to score the course's files.
- **`make ready` needs your finished work**, with one check for each part of the promise.
- **Exact versions** in `requirements.txt`, the same ones as DevOps.
- **Removed:** `model/card.json`. It wasn't made from a model. You make a real one in DevOps.

**Already cloned it?** Run `git pull`. If `data/pets.csv` blocks it, delete that file and pull again. Then rebuild your
box with `python -m pip install -r requirements.txt`. Each old module folder has a link to its new lesson.

## v1.0.0 (2026-12-22)
- Rewrote the course for complete beginners.
- Aligned with the 12-course T2S path (Course 2 of 12, code `python`, feeds Zero to AI chapters 01-05 and ARK lessons 01-02).
- Added `setup/doctor.sh`, `setup/ready.sh`, `tools/readability.py`, `tools/gates.py`, `SECURITY.md`, `docs/REVIEW.md`, `docs/VERSIONS.md`, and `docs/FIRST-TIMER-TEST.md`.
- Standardized module folders (`module-NN-<slug>`) with `Makefile`, `practice/`, `stage-1-local/`, `tests/`, and `docs/build-along.md`.
- Added `model/card.json` handoff stub targeting `pet-service` in **DevOps for AI/ML Systems**.
