# Changelog

## v3.0.0 (2026-12-23)

The course is now **one journey, in numbered steps**. It starts with the finished app, not with an error.

| Before | Now |
|---|---|
| `START-HERE.md` | `1-start-here`: open the finished app, with your name on it |
| Lesson 1.2 | `2-python-basics`: now 6 lessons from zero, and the pet card |
| Lesson 1.1 | `3-box-it-up`: now after the learner has written some Python |
| Lesson 2.1 | `4-clean-the-list`: with the cost of an AI call, from Lesson 2.2 |
| Lesson 2.2 | `5-teach-it-to-guess` |
| Lesson 3.1 | `6-build-your-app` |
| Capstone, review and projects | `7-share-it` |

- **Python from zero.** Variables, choices, lists, loops, dictionaries, functions, files and errors. The course is now
  about 4 hours, up from 2.
- **A 2-minute check** lets learners who know the basics skip ahead.
- **The app has a web page.** The home page used to say `404 Not Found`.
- **One command for every computer.** Lessons show `python course.py ...`. The `make` shortcuts still work.
- **`python course.py`** shows your journey, and what's next. It replaces `PROGRESS.md`.
- **Removed folders:** `module-00` to `module-03`, `stage-1` to `stage-3`, `docs`, `lab`, `projects`, `setup` and `tests`.
  What learners need moved into the steps. The checks moved to `tools`.
- **Scores by step:** `python course.py my-check 2` replaces `my-check 1.2`.

**Already started?** Your `my-work` files still work for Steps 2 to 5. For Step 6, copy the new starter files.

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
