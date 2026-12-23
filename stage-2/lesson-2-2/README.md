# Lesson 2.2: Running & Judging a Real Model

**Stage 2: Data, Models & Evaluation** · 25 minutes · free and offline, on your own computer

> **Core idea:** Don't trust the Desert Forecaster.

**Remember this?** How many of the 1,000 pets have a usable age? *(973. The other 27 are blank.)*

## The story

A forecaster in the desert says "no rain" every day. He is right almost all year.
On the one day you needed him, he was wrong.
**How can someone be right so often, and still be useless?**

## The three steps

| Step | What you do |
|---|---|
| **1. Split it** | Make train, validation and test piles |
| **2. Score it** | Look past accuracy to F1 |
| **3. Price it** | Count tokens and time |

These are stations 2 and 3 of the assembly line: **guess who is next**, then **check the meter**.

## New words

| Word | Plain words |
|---|---|
| **Accuracy** | How often the answer is right |
| **Precision** | When it says yes, how often it is right |
| **Recall** | How many real yeses it found |
| **F1** | One score that balances both. 0 is useless, and 1 is perfect |
| **Token** | A small piece of text that AI models count |

A **model** is a recipe the computer writes for itself by studying examples. Ours guesses which pets get adopted soon.

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. 77% Right and Useless | 4 min |
| 2. Three Piles | 4 min |
| 3. A Fair Score | 5 min |
| 4. Check the Meter | 3 min |
| 5. Lab and checkpoint | 9 min |

---

## 1. 77% Right and Useless (4 min)

Let's build a Desert Forecaster for pets. It doesn't look at the pet. It always says "no, not adopted soon".

**Guess first:** what accuracy will it get?

<!-- run -->
```bash
python stage-2/lesson-2-2/demo/always_no.py
```

**You should see:**

```text
pets: 973
really adopted soon: 217
accuracy: 77.7%
F1: 0.000
```

It's 77% right, and it never found one of the 217 pets who were adopted soon.

**Why?** Most pets wait. So "no" is the right answer most of the time, even when nobody is thinking.
That's the answer to the story. When yes is rare, accuracy rewards a model for saying no.

*(The script uses **pandas**, a package for tables. `dropna` drops the rows with a blank age.
It's Lesson 2.1's rule in one line.)*

## 2. Three Piles (4 min)

You wouldn't test a student with the same questions they studied. Models are the same. So we split the pets:

| Pile | Like | Used for |
|---|---|---|
| **Train** | The textbook | The model studies it |
| **Validation** | The practice quiz | You check your changes on it, as often as you like |
| **Test** | The final exam | You open it once, at the very end |

`train_test_split` shuffles the pets and deals them out:

```python
rest, test = train_test_split(pets, test_size=0.2, random_state=42, stratify=pets["adopted_soon"])
```

| Piece | What it does |
|---|---|
| `test_size=0.2` | Puts 20% of the pets in the second pile |
| `random_state=42` | **Pins the seed.** The shuffle is the same every time, on every computer |
| `stratify=...` | Gives each pile a fair share of the rare yeses |

**Guess first:** if you run it twice, will the first pet change?

<!-- run -->
```bash
python stage-2/lesson-2-2/demo/three_piles.py
```

**You should see:**

```text
train: 583
validation: 195
test: 195
first pet in the train pile: Bean
```

Run it again. It's Bean again. Same seed, same shuffle. That's "same inputs, same model" from Lesson 1.1.

## 3. A Fair Score (5 min)

Every model follows the same three verbs: **fit, predict, score**. Study, take the quiz, get graded.

```python
model.fit(X_train, y_train)          # study the train pile
guesses = model.predict(X_val)       # guess on pets it has never seen
f1_score(y_val, guesses)             # grade the guesses
```

`X` holds the clues: age, kind, size and house-trained. `y` holds the true answers.

<!-- run -->
```bash
python stage-2/lesson-2-2/demo/fair_score.py
```

**You should see:**

```text
pets scored: 195
accuracy:  0.631
precision: 0.341
recall:    0.682
F1:        0.455
```

Now read it like a skeptic. In this pile, 44 pets were really adopted soon.

| Score | In plain words |
|---|---|
| **Recall 0.682** | It found 30 of those 44 pets |
| **Precision 0.341** | It said yes 88 times, and was right 30 times. Many false alarms |
| **F1 0.455** | One number for both |

Compare the two models:

| Model | Accuracy | F1 | Pets found |
|---|:-:|:-:|:-:|
| Always no | about 77% | 0.000 | none |
| Ours | 63.1% | **0.455** | 30 of 44 |

The model with the **lower** accuracy is the only one that helps. And 0.455 is a start, not a finish.

<details><summary>Peek under the hood (optional)</summary>

- `get_dummies` turns words into yes/no columns, because models only read numbers. `kind` becomes `kind_dog`,
  `kind_cat` and so on.
- `LogisticRegression` is a small, fast model that gives each clue a weight.
- `class_weight="balanced"` tells it to care about the rare yeses. Without that, it drifts toward "no".
</details>

## 4. Check the Meter (3 min)

Now you want an AI to explain that score to the shelter manager. AI companies charge by the **token**.
A taxi meter ticks for every mile. An AI meter ticks for the words you send **and** the words that come back.

```text
cost = (tokens in x price in + tokens out x price out) / 1,000,000
```

We run offline: the reply is already written, so nothing is sent and nothing is charged.

<!-- run -->
```bash
python stage-2/lesson-2-2/demo/meter.py
```

**You should see:**

```text
tokens in:  34
tokens out: 37
one call:   $0.000657
10,000 calls a day for 30 days: $197.10
wait: 0.0 seconds (offline, so nothing was sent)
```

One call costs less than a penny. Ten thousand a day is a real bill.

**Three things to write down for every AI call:** tokens in, tokens out and wait time.
A real call sends your words to another computer, so the wait is longer than 0.0.

*(These are practice prices: $3 in and $15 out, per million tokens. Real prices change, so check your provider's
pricing page. The token count is an estimate too: about 4 letters each.)*

---

## Break it, then fix it

What if you grade the model on the pile it studied?

1. Open `stage-2/lesson-2-2/demo/fair_score.py`.
2. In the last part, change every `X_val` to `X_train`, and every `y_val` to `y_train`. Save, and run it.

**You should see:**

```text
pets scored: 583
accuracy:  0.654
precision: 0.369
recall:    0.777
F1:        0.500
```

F1 jumps from 0.455 to 0.500. Did the model get better? **No.** It has already seen these pets and their answers.
You're grading its homework, not its exam.

Change them back to `X_val` and `y_val`. The honest score is 0.455.

## Lab (9 min)

Run the model offline, then print its score and the cost of one AI call.

Copy the half-done script:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp stage-2/lesson-2-2/practice/judge_model.py my-work/` | `Copy-Item stage-2/lesson-2-2/practice/judge_model.py my-work/` |

Open `my-work/judge_model.py`, and fill the four gaps marked `____`:

- [ ] **Gap 1:** which two piles does the model study, the clues and the answers?
- [ ] **Gap 2:** which pile does it guess on?
- [ ] **Gap 3:** the true answers first, then the guesses.
- [ ] **Gap 4:** the price of the words that come back.

```bash
python my-work/judge_model.py
```

**You should see:**

```text
F1: 0.455
cost of one AI call: $0.000633
saved my-work/metrics.json and my-work/summary.md
```

Open `my-work/summary.md`. It's a note the manager can read, with its cost written down.

**Want more?** Close the file and write the fit, predict and score lines again, from memory.

## Checkpoint

| Mac · Linux | Windows, or no `make` |
|---|---|
| `make my-check LESSON=2.2` | `python course.py my-check 2.2` |

**You should see:**

```text
Lesson 2.2 - Running & Judging a Real Model
  Score: 3 / 3
```

It checks that `metrics.json` and `summary.md` are made, the score is fair, and the cost adds up.

## Stuck?

| You see | Do this |
|---|---|
| `NameError: name '____' is not defined` | A gap is still there. Search the file for `____` |
| `No module named 'sklearn'` | You're outside the box. Turn on `.venv` |
| F1 is 0.500 | You scored the train pile. Look at gaps 2 and 3 |
| `inconsistent numbers of samples` | You mixed two piles. Use `X_val` with `y_val` |

## Self-check

1. Why touch the test pile only once?
2. What does low recall mean here?

<details><summary>Answers</summary>

1. If you keep tuning on it, it stops being a fair test.
2. The model missed many real yeses.
</details>

## Same skill, real world (optional)

Banks have the same problem, because most card payments are honest. Try [the fraud project](../../projects/README.md).

## Teach it back

Explain the core idea to someone in 60 seconds. Use the desert, one real number, and one command from the lab.
Learning with a friend? Ask them: "Would you pick the 77% model or the 63% one? Why?"

## Your win

**You can tell a good model from a lucky one.**
Next: let other programs ask it questions. Go to **[Lesson 3.1: Serve It, Test It, make ready](../../stage-3/lesson-3-1/README.md)**.

---

📚 Part of **Python for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
