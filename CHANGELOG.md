# Changelog

## Unreleased

- **Lesson 5: the plain address works now.** `http://127.0.0.1:8000` used to say `Not Found`. It now sends you to the
  `/docs` test page. Section 1 has three clear steps, and the Stuck? table covers more errors.

## v3.0.0 (2026-12-23)

The course now starts from zero. You need no Python, and you don't need to have used a terminal.
It has **6 lessons and 120 minutes**: 20 + 20 + 20 + 25 + 20 + 15. Setup is outside the clock.

| Before | Now |
|---|---|
| (new) | START-HERE: the Terminal Bridge, and building your box |
| Lesson 1.2, first half | Lesson 1: Talk to the Computer |
| Lesson 1.2, second half | Lesson 2: Decide and Repeat |
| Lesson 2.1 (and functions, from 1.2) | Lesson 3: Recipes and Files |
| Lesson 2.2 | Lesson 4: Guess, Then Judge Fairly |
| Lesson 3.1 | Lesson 5: Open the Counter |
| Lesson 1.1, and the final check from 3.1 | Lesson 6: Pack It and Prove It |

- **Your name is on the screen in 3 minutes.** The box and exact versions moved to the end, when they make sense.
- **Every lesson has one error to make and fix**, and a Stuck? table that says what each error means.
- **New labs.** Lesson 1: invent a pet. Lesson 2: count the puppies. Lesson 4: judge a second model. Lesson 5: add a
  field and its test. Lesson 6: write the recipe card for your own files.
- **The Lesson 3 lab has a half-done file now.** Writing it from a blank page is the "Want more?" step.
- **The old pet card lab**, which asks for a name and an age, is now project 6.
- **Lesson numbers are 1 to 6** in every command, like `python course.py my-check 4`.
- **Removed:** the old `module-00` to `module-03` redirect pages, `setup/doctor.sh` and `setup/ready.sh` (use the `python`
  commands), and an empty test log in `docs/`.
- **The data, the model and the scores did not change:** 1,000 pets, 27 blank ages, F1 0.455.

**Already started?** Your files in `my-work/` are safe. `clean_pets.py` still counts for Lesson 3. The other labs
ask for something new, so run `python course.py my-check` to see what's left.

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
