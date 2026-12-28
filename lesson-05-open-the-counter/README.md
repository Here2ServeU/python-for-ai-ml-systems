# Lesson 5: Open the Counter

20 minutes · free, on your own computer

> **Core idea:** One order in, one answer out. Test it before anyone else does.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** Which score catches a model that always says no? *(F1.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

A bakery has no front counter. People walk into the kitchen and grab things.
Then someone adds a counter with a menu, and wrong orders stop at the door.

Your model is still in the kitchen. Only you can use it, by running a script.

**Your station:** the fifth one. You **open the counter**.

```text
write a card -> sort the cards -> read the list -> guess + check the meter -> [OPEN THE COUNTER] -> pack it
```

## Your 20 minutes

| Section | Time |
|---|:-:|
| 1. Open the Counter | 4 min |
| 2. Check Each Order | 3 min |
| 3. Break it, then fix it | 2 min |
| 4. Test the Promise | 3 min |
| 5. Lab and checkpoint | 8 min |

---

## 1. Open the Counter (4 min)

An **API** is a counter for programs: one order in, one answer out. **FastAPI** is the tool that builds it.

**Step 1: start the counter.** Copy this whole line into your terminal, and press Enter:

```bash
python -m uvicorn app:app --app-dir lesson-05-open-the-counter/demo --port 8000
```

**You should see**, after a few seconds:

```text
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

Does it look stuck? It isn't. The counter is open, and it's waiting for orders. **Leave this terminal alone.**

`uvicorn` keeps the counter open. `127.0.0.1` means "this computer", so nobody else can reach it.

**Step 2: open the test page.** Go to your browser, and open this address:

**<http://127.0.0.1:8000/docs>**

**You should see** a page called **Pet Shelter Helper**, with one green bar: **POST /predict**. FastAPI built this page for you.

| Address | What's there |
|---|---|
| `http://127.0.0.1:8000` | The front door. It sends you to `/docs` |
| `http://127.0.0.1:8000/docs` | The test page. **You work here** |
| `http://127.0.0.1:8000/predict` | The order window. It takes orders, but it has no page to look at |

**Do you see `{"detail":"Not Found"}`?** Your counter works. You're just at a door that doesn't exist.
Add `/docs` to the end of the address.

**Step 3: place an order.**

1. Click **POST /predict**, then **Try it out**.
2. Delete what's in the box, and paste this kitten:

```json
{"age_years": 0, "kind": "cat", "size": "small", "house_trained": "yes"}
```

3. **Guess first:** will the model say it gets adopted soon? Click **Execute**.

**You should see**, under **Response body**:

```json
{
  "adopted_soon": true,
  "chance": 0.844
}
```

The model gives this kitten a chance of 0.844. (1 would be certain.)

**Now look at the code that did it.** It's at the bottom of `lesson-05-open-the-counter/demo/app.py`:

```python
@app.post("/predict")
def predict(pet: Pet):
    chance = chance_adopted_soon(pet.model_dump())
    return {"adopted_soon": chance >= 0.5, "chance": chance}
```

It's a function, like the ones in Lesson 3. The line above it says: "When an order comes to the `/predict` door, use
this recipe."

`pet.model_dump()` turns the order form into a dictionary, like the ones you know. The last line sends the answer back.

## New words

| Word | Plain words |
|---|---|
| **API** | A counter for programs: one order in, one answer out |
| **FastAPI** | The tool that builds the counter |
| **Test** | A small check that a promise is kept |

## 2. Check Each Order (3 min)

What if someone sends an age of -5? No pet is -5. So an **order form** checks every order first:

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
| `Field(ge=0, le=40)` | The age must be 0 or more, and 40 or less |
| `Literal["dog", ...]` | Only these exact words |

You don't have to know how `class` works yet. Read it as "here's a form, and here are its lines".

---

## Break it, then fix it (section 3, 2 min)

Send a bad order on purpose. Every answer comes with a code:

| Code | In plain words |
|:-:|---|
| `200` | "OK, here's your answer" |
| `422` | "I can read your order, but it breaks a rule" |

1. Go back to the test page, <http://127.0.0.1:8000/docs>. The counter should still be open.
2. Change the age to `-5`. **Guess first:** which code will you see, `200` or `422`? Click **Execute**.

**You should see** the code **422**, and this message inside the response:

```text
Input should be greater than or equal to 0
```

Read the message, and fix the order: change the age back to `0`, and click **Execute**. You're back to `200`.
The model never saw the bad order. The form stopped it at the door.

Now close the counter. Go to its terminal, and press **Ctrl + C** (on a Mac too).

**You should see** your normal prompt again. The counter is closed.

<details><summary>Send the same orders from a script (optional)</summary>

Start the counter again. Open a **second** terminal, turn on your box, and run
`python lesson-05-open-the-counter/demo/ask.py`

```text
Good order: a kitten
200 {'adopted_soon': True, 'chance': 0.844}
Bad order: an age below zero
422 age_years: Input should be greater than or equal to 0
```

Press **Ctrl + C** in the first terminal when you're done.
</details>

## 4. Test the Promise (3 min)

You just checked two orders by hand. Will you do that after every change? A **test** does it for you.

```python
def test_bad_age_is_refused():
    bad = {"age_years": -5, "kind": "cat", "size": "small", "house_trained": "yes"}
    reply = client.post("/predict", json=bad)
    assert reply.status_code == 422
```

`assert` means "this must be true". `client` is a pretend customer, so you don't need to open the counter.

Open `lesson-05-open-the-counter/demo/test_app.py`. One test sends a good order. The other sends a bad one.

**Guess first:** will both pass?

<!-- run -->
```bash
python -m pytest lesson-05-open-the-counter/demo -q
```

**You should see** this. Your time will differ:

```text
..                                                                       [100%]
2 passed in 1.26s
```

Each dot is one kept promise.

## Lab (8 min)

The shelter wants the pet's **name** on every order. Add one field, and test it.

Copy the two half-done files:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-05-open-the-counter/practice/*.py my-work/` | `Copy-Item lesson-05-open-the-counter/practice/*.py my-work/` |

**Part 1: the app.** Open `my-work/app.py`, and go to the bottom:

- [ ] **Gap 1:** what kind of value is a name? Python's word for text is `str`.
- [ ] **Gap 2:** send the name back in the answer.

**Part 2: the tests.** Open `my-work/test_app.py`:

- [ ] **Gap 1:** the new field that the answer promises.
- [ ] **Gap 2:** an empty name. You saw empty text in Lesson 3.
- [ ] **Gap 3:** the code that means "refused".

Run your tests:

```bash
python -m pytest my-work -q
```

**You should see:** `3 passed`

**Want more?**

- Open your own counter: `python -m uvicorn app:app --app-dir my-work --port 8000`. Order with a name on the
  `/docs` page, then press **Ctrl + C**.
- Write a fourth test: an unknown kind, like `dragon`, must be refused.
- In the demo's `app.py`, change `"chance": chance` in the last line to `"score": chance`. Run the demo's tests again.
  These are the lines that matter:

```text
>       assert 0 <= reply.json()["chance"] <= 1
E       KeyError: 'chance'
1 failed, 1 passed
```

  Other programs count on the name `chance`. The test caught the change before they did. Change it back.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 5` | `make my-check LESSON=5` |

**You should see:**

```text
Lesson 5 - Open the Counter
  Score: 3 / 3
```

It also tests your tests. They must pass on your app, and fail on a broken one.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `{"detail":"Not Found"}` in the browser | The counter works, but that door doesn't exist | Open <http://127.0.0.1:8000/docs> |
| `{"detail":"Method Not Allowed"}` in the browser | You opened `/predict`. It takes orders, not visits | Open <http://127.0.0.1:8000/docs> |
| The browser says it can't connect | The counter is closed | Run the Step 1 command again, and leave that terminal open |
| `address already in use` | A counter is still open somewhere | Press **Ctrl + C** there. Or use `--port 8001`, and open <http://127.0.0.1:8001/docs> |
| `Could not import module "app"` | You're in the wrong folder | Run it from the course folder, `python-for-ai-ml-systems` |
| `No module named 'fastapi'` | Your box is off in this terminal | [Turn on your box](../START-HERE.md#turn-on-your-box) |
| `NameError: name '____' is not defined` | A gap is still there | Look in both files for `____` |
| `NameError: name 'name' is not defined` | The name is on the form, not in its own box | Gap 2 in the app is `pet.name` |
| `FileNotFoundError: ... data/pets.csv` | You're in the wrong folder | Run it from the course folder, `python-for-ai-ml-systems` |

## Self-check

1. Who sees a bad order first: the form or the model?
2. Why test the bad order too?

<details><summary>Answers</summary>

1. The form. The model never sees it.
2. Real people send bad orders.
</details>

## Teach it back

Say it to someone in one sentence, in your own words. Start with: "An API is a counter..."

## Your win

**Your model answers questions, and refuses bad orders.**
Next: pack it so it runs on any computer. Go to **[Lesson 6: Pack It and Prove It](../lesson-06-pack-it-and-prove-it/README.md)**.

---

📚 Part of **Python for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
