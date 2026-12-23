# Course map

**Course 2 of 12** · Foundations 2 of 4 · 120 minutes · 3 stages, 5 lessons, in sections of 3 to 5 minutes, plus a lab

## The one picture

The Pet Shelter Helper is an assembly line: **read the list, guess who is next, check the meter.**

```text
 1.1 + 1.2            2.1                2.2                  2.2              3.1
 your box      ->  read the list  ->  guess who is next -> check the meter -> the counter
 and Python        1,000 pets         F1 0.455              cost of a call     /predict, tested
```

## Stage 1: Foundations & Reproducible Python (45 min)

**Goal:** set up your workspace, and build a Python environment that runs anywhere.

| Lesson | Section | Time |
|---|---|:-:|
| **[1.1 Python That Runs Anywhere](stage-1/lesson-1-1/README.md)** | Friday vs. Monday | 4 min |
| | Box It | 5 min |
| | Pin It | 4 min |
| | Rebuild It | 4 min |
| | Lab and checkpoint | 8 min |
| **[1.2 Playground & Setup](stage-1/lesson-1-2/README.md)** | Set Up Your Tools | 4 min |
| | One Pet Card | 4 min |
| | Many Pet Cards | 5 min |
| | Lab and checkpoint | 7 min |

## Stage 2: Data, Models & Evaluation (50 min)

**Goal:** clean real data, run a model offline, and judge its results fairly.

| Lesson | Section | Time |
|---|---|:-:|
| **[2.1 Data, Scripts & Clean Code](stage-2/lesson-2-1/README.md)** | Three File Shapes | 4 min |
| | Clean the List | 5 min |
| | Clean Functions | 4 min |
| | Lab and checkpoint | 12 min |
| **[2.2 Running & Judging a Real Model](stage-2/lesson-2-2/README.md)** | 77% Right and Useless | 4 min |
| | Three Piles | 4 min |
| | A Fair Score | 5 min |
| | Check the Meter | 3 min |
| | Lab and checkpoint | 9 min |

## Stage 3: Serving, Testing & make ready (25 min)

**Goal:** turn your model into a tested API, and prove you are ready for DevOps.

| Lesson | Section | Time |
|---|---|:-:|
| **[3.1 Serve It, Test It, make ready](stage-3/lesson-3-1/README.md)** | Open the Counter | 4 min |
| | Refuse Bad Orders | 4 min |
| | Test Before You Ship | 4 min |
| | Lab and checkpoint | 13 min |

## The promise, and what proves it

`make ready` runs one check for each part.

| The promise | Lesson | What proves it |
|---|:-:|---|
| Your project runs on any computer | 1.1 | You're in a box, and every version matches the list |
| You write a clean Python script | 1.2, 2.1 | Your scripts work on pets and lists you haven't seen |
| You run and fairly judge a real model | 2.2 | F1 0.455 on the validation pile, and the cost adds up |
| You serve it with FastAPI and tests | 3.1 | Good orders work, bad ones get 422, and your tests catch a broken app |

## Where it leads

- **Next:** [DevOps for AI/ML Systems](https://github.com/Here2ServeU/devops-for-ai-ml-systems). It uses the same pets, the
  same model and the same score. FastAPI gets a first look here, and goes deeper there.
- **Later:** Chapters 01 to 05 of Zero to AI/ML Systems Engineering, and Lessons 01 and 02 of the ARK Agent Platform.
