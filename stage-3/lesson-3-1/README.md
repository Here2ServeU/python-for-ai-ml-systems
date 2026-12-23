# Lesson 3.1: Serve It, Test It, make ready

**Stage 3: Serving, Testing & make ready** · 25 minutes · free, on your own computer

> **Core idea:** One order in, one answer out. Test it before anyone else does.

**Remember this?** Which score can't be fooled by a model that always says no? *(F1.)*

## The story

A bakery has no front counter. People walk into the kitchen and grab things.
Then someone adds a counter with a menu, and wrong orders stop at the door.

Your model is still in the kitchen. Only you can use it, by running a script. **Let's open the counter.**

## The three steps

| Step | What you use |
|---|---|
| **1. Open the counter** | One FastAPI endpoint |
| **2. Check each order** | Pydantic rules |
| **3. Test the promise** | pytest |

## New words

| Word | Plain words |
|---|---|
| **API** | A way for one program to ask another |
| **Endpoint** | One door of an API |
| **Pydantic** | A tool that checks the shape of data |
| **Unit test** | A small check of one promise |

**FastAPI** is the package that builds the counter. **pytest** is the package that runs the tests.

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. Open the Counter | 4 min |
| 2. Refuse Bad Orders | 4 min |
| 3. Test Before You Ship | 4 min |
| 4. Lab and checkpoint | 13 min |

---

## 1. Open the Counter (4 min)

You have a function that takes one pet and returns a chance from 0 to 1. A few lines turn it into an endpoint:

```python
@app.post("/predict")
def predict(pet: Pet):
    chance = chance_adopted_soon(pet.model_dump())
    return {"adopted_soon": chance >= 0.5, "chance": chance}
```

| Piece | What it says |
|---|---|
| `@app.post("/predict")` | "When an order comes to the `/predict` door, run the function below" |
| `pet: Pet` | The order must fit the `Pet` form. That's Section 2 |
| `pet.model_dump()` | Turns the form into a plain dictionary |
| `return {...}` | The answer, sent back as JSON |

**Start it.** It keeps running, so this terminal stays busy:

```bash
uvicorn app:app --app-dir stage-3/lesson-3-1/demo --port 8000
```

**You should see**, after a few seconds:

```text
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

`uvicorn` is the program that keeps the counter open. `127.0.0.1` means "this computer", so nobody else can reach it.

**Place an order.** Open <http://127.0.0.1:8000/docs> in your browser. FastAPI built this page for you.
Click **POST /predict**, then **Try it out**. Paste this order and click **Execute**:

```json
{"age_years": 0, "kind": "cat", "size": "small", "house_trained": "yes"}
```

**You should see**, under **Response body**:

```json
{
  "adopted_soon": true,
  "chance": 0.844
}
```

One order in, one answer out. The model gives this kitten a chance of 0.844.

## 2. Refuse Bad Orders (4 min)

What if someone sends an age of -3? The model would still answer, and the answer would mean nothing.
So the **order form** checks every order first:

```python
class Pet(BaseModel):
    """The order form."""
    age_years: float = Field(ge=0, le=40)
    kind: Literal["dog", "cat", "rabbit", "bird"]
    size: Literal["small", "medium", "large"]
    house_trained: Literal["yes", "no"]
```

| Rule | What it says |
|---|---|
| `Field(ge=0, le=40)` | The age must be **g**reater than or **e**qual to 0, and **l**ess than or **e**qual to 40 |
| `Literal["dog", ...]` | Only these exact words |

A `class` is a pattern for making things. This one is a pattern for an order.

**Try it.** Open a **second** terminal and turn on the box. This script sends a good order, then a bad one:

```bash
python stage-3/lesson-3-1/demo/ask.py
```

**You should see:**

```text
Good order: a kitten
200 {'adopted_soon': True, 'chance': 0.844}
Bad order: an age below zero
422 age_years: Input should be greater than or equal to 0
```

**Why it works:** Pydantic checks the form before your function runs. The model never sees the bad order.

| Number | Means |
|:-:|---|
| `200` | OK |
| `422` | I can read your order, but it breaks a rule |

Go back to the first terminal, and press **Ctrl + C** to close the counter.

## 3. Test Before You Ship (4 min)

You just checked two orders by hand. Will you do that after every change? A test does it for you.

```python
def test_bad_age_is_refused():
    bad = {"age_years": -3, "kind": "cat", "size": "small", "house_trained": "yes"}
    reply = client.post("/predict", json=bad)
    assert reply.status_code == 422
```

`assert` means "this must be true". If it isn't, the test fails, and tells you where.
`client` is a pretend customer. It places orders without starting a server.

Open `demo/test_app.py`. It has one test for a good order, and one for a bad order. Run both:

<!-- run -->
```bash
python -m pytest stage-3/lesson-3-1/demo -q
```

**You should see** this. Your time will differ:

```text
..                                                                       [100%]
2 passed in 1.26s
```

Each dot is one kept promise.

---

## Break it, then fix it

Other programs count on the field name `chance`. What happens if someone renames it?

1. Open `stage-3/lesson-3-1/demo/app.py`.
2. In the last line, change `"chance": chance` to `"score": chance`. Save, and run the tests again.

**You should see** a longer message. These are the lines that matter:

```text
>       assert 0 <= reply.json()["chance"] <= 1
E       KeyError: 'chance'
1 failed, 1 passed
```

The app still runs, and it still answers. But every program that reads `chance` would break.
The test caught it before they did. Change it back, and run the tests until you see `2 passed`.

## Lab (13 min)

Build your own counter, then test it. Copy the two half-done files:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp stage-3/lesson-3-1/practice/*.py my-work/` | `Copy-Item stage-3/lesson-3-1/practice/*.py my-work/` |

**Part 1: the app.** Open `my-work/app.py`, and go to the bottom:

- [ ] **Gap 1:** the lowest and highest age you accept.
- [ ] **Gap 2:** the name of the door.
- [ ] **Gap 3:** the number to send back.

**Part 2: run it and call it.** Start it, then run `ask.py` from a second terminal:

```bash
uvicorn app:app --app-dir my-work --port 8000
```

You should see the same four lines as in Section 2. Then press **Ctrl + C**.

**Part 3: the tests.** Open `my-work/test_app.py`, and fill its three gaps. Then run them:

```bash
python -m pytest my-work -q
```

**You should see:** `2 passed`

**Want more?** Write a third test: an unknown kind, like `dragon`, must be refused.

## Checkpoint

First, this lesson:

| Mac · Linux | Windows, or no `make` |
|---|---|
| `make my-check LESSON=3.1` | `python course.py my-check 3.1` |

```text
Lesson 3.1 - Serve It, Test It, make ready
  Score: 3 / 3
```

It also tests your tests. They must pass on your app, and fail on a broken one.

**Now the finish line for the whole course:**

| Mac · Linux | Windows, or no `make` |
|---|---|
| `make ready` | `python course.py ready` |

**You should see:**

```text
Ready for DevOps for AI/ML Systems?

  [OK]   1.1  rebuild a box with exact versions
  [OK]   1.2  write a small Python program
  [OK]   2.1  clean data and report it
  [OK]   2.2  judge a model fairly, and price a call
  [OK]   3.1  serve a model with FastAPI and tests

GREEN: you're ready for DevOps for AI/ML Systems.
```

A `[TODO]` line tells you which lesson to finish.

## Stuck?

| You see | Do this |
|---|---|
| `address already in use` | The counter is still open somewhere. Press **Ctrl + C** there, or use `--port 8001` |
| `the counter is closed` | Start the app in the other terminal first |
| `{"detail":"Not Found"}` | Check gap 2. The door is `/predict`, with the slash |
| `No module named 'fastapi'` | You're outside the box. Each new terminal needs `.venv` turned on |
| `FileNotFoundError: data/pets.csv` | Run it from the course folder |

## Self-check

1. Who catches a wrong order first?
2. Why test the bad order too?

<details><summary>Answers</summary>

1. Pydantic, before your model sees it.
2. Real users send bad data.
</details>

## Teach it back

Explain the core idea to someone in 60 seconds. Use the bakery, one real order, and one command from the lab.
Learning with a friend? Let them play the customer and send you strange orders.

## Your win

**Your model answers questions.** You built all five pieces, from an empty box to a tested API.

One thing is still missing. The app trains the model again each time it starts, because the model is never saved.
That's where the next course begins: **[DevOps for AI/ML Systems](https://github.com/Here2ServeU/devops-for-ai-ml-systems)**.
You'll save this model, test it, and pack it so it runs anywhere.

---

📚 Part of **Python for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
