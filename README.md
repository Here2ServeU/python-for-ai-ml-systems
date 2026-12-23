# Python for AI/ML Systems

**Build a Pet Shelter Helper in Python. It reads 1,000 pet records, guesses who gets adopted soon, and answers questions through a tested API.**

A hands-on course by **Emmanuel Naweji** · Transformed 2 Succeed (T2S). Plain, everyday words. Free and offline once you're set up.

## Start here

1. **Watch one setup video.** It installs Git, Python and VS Code: **[Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0)** · **[Windows](https://www.youtube.com/watch?v=f091sbQSv7I)**
2. Follow **[START-HERE.md](START-HERE.md)** to download the course.
3. Open **[Lesson 1.1](stage-1/lesson-1-1/README.md)**.

New to the idea? Read the [one-page explainer](docs/EXPLAINER.md) first.

## The promise

> By the end, you write a clean Python script, run and fairly judge a real model, serve it with FastAPI and tests,
> and pass `make ready` to enter DevOps.

## The one picture

**The Pet Shelter Helper is an assembly line.** The last lesson adds a counter, so other programs can order from it.

| Station | What happens | Lesson |
|---|---|:-:|
| **1. Read the list** | 1,000 pets go in. 27 have no age, and we say so | 2.1 |
| **2. Guess who is next** | A model guesses who gets adopted soon, and gets a fair score | 2.2 |
| **3. Check the meter** | We count what an AI call costs before we make one | 2.2 |
| **The counter** | One order in, one answer out | 3.1 |

## The journey: 3 stages, 5 lessons, 120 minutes

| Lesson | Title | Core idea | You make | Time |
|:-:|---|---|---|:-:|
| | **Stage 1: Foundations & Reproducible Python** | | | **45 min** |
| 1.1 | [Python That Runs Anywhere](stage-1/lesson-1-1/README.md) | *Box it, pin it, rebuild it.* | A box you can rebuild | 25 min |
| 1.2 | [Playground & Setup](stage-1/lesson-1-2/README.md) | *Type it. Run it. Read it.* | A pet card program | 20 min |
| | **Stage 2: Data, Models & Evaluation** | | | **50 min** |
| 2.1 | [Data, Scripts & Clean Code](stage-2/lesson-2-1/README.md) | *Bad data in, bad answers out.* | `report.json` | 25 min |
| 2.2 | [Running & Judging a Real Model](stage-2/lesson-2-2/README.md) | *Don't trust the Desert Forecaster.* | `metrics.json` and `summary.md` | 25 min |
| | **Stage 3: Serving, Testing & make ready** | | | **25 min** |
| 3.1 | [Serve It, Test It, make ready](stage-3/lesson-3-1/README.md) | *One order in, one answer out.* | A tested API | 25 min |

Setup time is separate. Tick each lesson off in [PROGRESS.md](PROGRESS.md).

## What you'll be able to do

| By the end, you can | You'll see | Not in this course |
|---|---|---|
| Rebuild a project's box with exact versions | Why 77% right can be useless | Saving a model (next, in DevOps) |
| Write a small, clean Python script | What an AI call costs | Containers and pipelines (DevOps) |
| Judge a model with F1 | FastAPI's test page | Putting it on the internet (Cloud) |
| Serve a model, and test it | | Live AI calls (LLMs) |

## Check your work

| Command | Windows, or no `make` | What it tells you |
|---|---|---|
| `make check` | `python course.py check` | Does the course work on this computer? |
| `make my-check` | `python course.py my-check` | A score for your own work, with hints |
| `make ready` | `python course.py ready` | Are you ready for the next course? |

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
| 4 | Cloud for AI/ML Systems | Coming soon |

It leads to Chapters 01 to 05 of [Zero to AI/ML Systems Engineering](https://github.com/Here2ServeU/zero-2-ai-systems-engineer),
and to Lessons 01 and 02 of the ARK Agent Platform.

## License

Code: MIT. Course text: © Emmanuel Naweji. See [LICENSE](LICENSE).

**Get every course with the T2S membership: [transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**
