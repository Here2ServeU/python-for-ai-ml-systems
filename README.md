# Python for AI/ML Systems

**Build a Pet Shelter Helper in Python. It reads 1,000 pet records, guesses who gets adopted soon, and answers questions through a tested API.**

A hands-on course by **Emmanuel Naweji** · Transformed 2 Succeed (T2S). Plain, everyday words. Free and offline once you're set up.

## Start here

You need no IT experience. Never opened a terminal? Good, you're who this is for.

1. **Watch the setup video for your computer.** Only that one. Pause when you need to, and type along.
   - Mac: [Install Git, Python and VS Code on a Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0) <!-- TODO: swap in Emmanuel's own T2S Mac video -->
   - Windows: [Install Git, Python and VS Code on Windows](https://www.youtube.com/watch?v=f091sbQSv7I) <!-- TODO: swap in Emmanuel's own T2S Windows video -->
2. Follow **[START-HERE.md](START-HERE.md)**. You'll meet the terminal, and download the course.
3. Open **[Lesson 1](lesson-01-talk-to-the-computer/README.md)**. Your name is on the screen in 3 minutes.

New to the idea? Read the [one-page explainer](docs/EXPLAINER.md) first.

## The promise

> By the end, you write a clean Python script, run and fairly judge a real model, serve it with FastAPI and tests,
> and pass the `ready` check to enter DevOps.

## The one picture

**The Pet Shelter Helper is an assembly line.** Each lesson builds one station.

| Station | What happens | Lesson |
|---|---|:-:|
| **1. Write a card** | One pet's facts go on one card | 1 |
| **2. Sort the cards** | Puppy or adult? A loop does the whole room | 2 |
| **3. Read the list** | 1,000 pets go in. 27 have no age, and we say so | 3 |
| **4. Guess, and check the meter** | A model guesses who gets adopted soon, and gets a fair score. We price an AI call before we make one | 4 |
| **5. Open the counter** | One order in, one answer out | 5 |
| **6. Pack it** | The whole line runs on any computer | 6 |

## The journey: 6 lessons, 120 minutes

| Lesson | Title | Core idea | You make | Time |
|:-:|---|---|---|:-:|
| 1 | [Talk to the Computer](lesson-01-talk-to-the-computer/README.md) | *A variable is a labeled box.* | A pet card | 20 min |
| 2 | [Decide and Repeat](lesson-02-decide-and-repeat/README.md) | *A loop repeats. A dictionary labels.* | A puppy counter | 20 min |
| 3 | [Recipes and Files](lesson-03-recipes-and-files/README.md) | *Bad data in, bad answers out.* | `report.json` | 20 min |
| 4 | [Guess, Then Judge Fairly](lesson-04-guess-then-judge-fairly/README.md) | *Don't trust the Desert Forecaster.* | `metrics.json` and `summary.md` | 25 min |
| 5 | [Open the Counter](lesson-05-open-the-counter/README.md) | *One order in, one answer out.* | A tested API | 20 min |
| 6 | [Pack It and Prove It](lesson-06-pack-it-and-prove-it/README.md) | *Box it, pin it, rebuild it.* | A box you can rebuild | 15 min |

**20 + 20 + 20 + 25 + 20 + 15 = 120 minutes.** Setup and the Terminal Bridge are outside the clock.
Tick each lesson off in [PROGRESS.md](PROGRESS.md).

## What this course is, and isn't

This course does not teach all of Python. It teaches the Python that AI/ML systems work uses every day.

**Not yet:** classes in depth, decorators, generators, async, deep pandas and NumPy, building a model's math from scratch,
containers, pipelines, and putting it in the cloud. You'll see a class and a decorator in Lesson 5, but only to use them.

## What you'll be able to do

| By the end, you can | You'll also see |
|---|---|
| Write a small, clean Python script | Why 77% right can be useless |
| Read a data file, and report what's missing | What an AI call costs |
| Judge two models with F1, and pick one | FastAPI's test page |
| Serve a model, and test it | |
| Rebuild a project's box with exact versions | |

## Check your work

| Command | Shortcut, if you have `make` | What it tells you |
|---|---|---|
| `python course.py my-check` | `make my-check` | A score for your own work, with hints |
| `python course.py ready` | `make ready` | Are you ready for the next course? |
| `python course.py check` | `make check` | Does the course work on this computer? |

You save your files in [my-work/](my-work/README.md). Try each lab before you open [solutions/](solutions/README.md).

## Learn together

It's more fun with someone beside you. See [LEARN-TOGETHER.md](LEARN-TOGETHER.md).

## Where this course fits

This is **course 2 of 12**, and foundation 2 of 4:

| # | Course | |
|:-:|---|---|
| 1 | [Linux for AI/ML Systems](https://github.com/Here2ServeU/linux-for-ai-ml-systems) | The terminal, files and programs |
| **2** | **Python for AI/ML Systems** | **You are here** |
| 3 | [DevOps for AI/ML Systems](https://github.com/Here2ServeU/devops-for-ai-ml-systems) | Save this same model, test it and pack it |
| 4 | [Cloud for AI/ML Systems](https://github.com/Here2ServeU/cloud-for-ai-ml-systems) | Put it on a real computer in the cloud, safely |

It leads to Chapters 01 to 05 of [Zero to AI/ML Systems Engineering](https://github.com/Here2ServeU/zero-2-ai-systems-engineer),
and to Lessons 01 and 02 of the ARK Agent Platform.

## License

Code: MIT. Course text: © Emmanuel Naweji. See [LICENSE](LICENSE).

**Get every course with the T2S membership: [transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**
