# Course map

**Course 2 of 12** · Foundations 2 of 4 · 6 lessons · 120 minutes, labs included

**20 + 20 + 20 + 25 + 20 + 15 = 120 minutes.** Setup and the Terminal Bridge, in [START-HERE.md](START-HERE.md), are
outside the clock: about 15 minutes, plus the setup video.

## The one picture

The Pet Shelter Helper is an assembly line. Each lesson builds one station.

```text
 1               2                3               4                          5                  6
 write a card -> sort the cards -> read the list -> guess + check the meter -> open the counter -> pack it
 name, age       puppy or adult    1,000 pets       F1 0.455, cost of a call   /predict, tested    runs anywhere
```

## The lessons

| Lesson | Section | Time |
|---|---|:-:|
| **1 [Talk to the Computer](lesson-01-talk-to-the-computer/README.md)** | Say Your Name | 3 min |
|  | Labeled Boxes | 4 min |
|  | Text or Number? | 3 min |
|  | Build a Pet Card | 3 min |
|  | Break it, then fix it | 2 min |
|  | Lab and checkpoint | 5 min |
| **2 [Decide and Repeat](lesson-02-decide-and-repeat/README.md)** | Ask a Question | 4 min |
|  | Label the Facts | 3 min |
|  | Repeat It | 4 min |
|  | Count as You Go | 2 min |
|  | Break it, then fix it | 2 min |
|  | Lab and checkpoint | 5 min |
| **3 [Recipes and Files](lesson-03-recipes-and-files/README.md)** | Write a Recipe | 4 min |
|  | Read the List | 4 min |
|  | Save a Report | 3 min |
|  | Break it, then fix it | 3 min |
|  | Lab and checkpoint | 6 min |
| **4 [Guess, Then Judge Fairly](lesson-04-guess-then-judge-fairly/README.md)** | 77% Right and Useless | 4 min |
|  | Three Piles | 4 min |
|  | A Fair Score | 5 min |
|  | Check the Meter | 3 min |
|  | Break it, then fix it | 2 min |
|  | Lab and checkpoint | 7 min |
| **5 [Open the Counter](lesson-05-open-the-counter/README.md)** | Open the Counter | 4 min |
|  | Check Each Order | 3 min |
|  | Break it, then fix it | 2 min |
|  | Test the Promise | 3 min |
|  | Lab and checkpoint | 8 min |
| **6 [Pack It and Prove It](lesson-06-pack-it-and-prove-it/README.md)** | Look Inside Your Box | 2 min |
|  | Pin It | 2 min |
|  | Rebuild It | 4 min |
|  | Hide the Keys | 1 min |
|  | Break it, then fix it | 2 min |
|  | Lab, checkpoint and ready | 4 min |

## The promise, and what proves it

`python course.py ready` (or `make ready`) runs one check for each part.

| The promise | Lesson | What proves it |
|---|:-:|---|
| You store facts and print them | 1 | Your card changes when the boxes change |
| You choose and repeat with code | 2 | Your loop counts puppies in a list you haven't seen |
| You write a clean Python script | 3 | It works on a messy list you haven't seen, and with the file missing |
| You run and fairly judge a real model | 4 | F1 0.455 on the validation pile, the right winner, and a cost that adds up |
| You serve it with FastAPI and tests | 5 | Good orders work, bad ones get 422, and your tests catch a broken app |
| Your project runs on any computer | 6 | You're in a box, and every version matches the list |

## Not yet

This course teaches the Python that AI/ML systems work uses every day, not all of Python. These come later: classes in
depth, decorators, generators, async, deep pandas and NumPy, building a model's math from scratch, containers, pipelines
and the cloud.

## Where it leads

- **Next:** [DevOps for AI/ML Systems](https://github.com/Here2ServeU/devops-for-ai-ml-systems). It uses the same pets, the
  same model and the same score. FastAPI gets a first look here, and goes deeper there.
- **Later:** Chapters 01 to 05 of Zero to AI/ML Systems Engineering, and Lessons 01 and 02 of the ARK Agent Platform.
