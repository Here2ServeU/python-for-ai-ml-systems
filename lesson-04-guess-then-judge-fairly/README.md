# Lesson 4: Guess, Then Judge Fairly

25 minutes · free, on your own computer

> **Core idea:** Don't trust the Desert Forecaster.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** How many of the 1,000 pets have an age? *(973. The other 27 are blank.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

A forecaster in the desert says "no rain" every day. He is right almost all year.
On the one day you needed him, he was wrong. **How can someone be right so often, and still be useless?**

**Your station:** the fourth one. You **guess who gets adopted soon**, then **check the meter**.

```text
write a card -> sort the cards -> read the list -> [GUESS + CHECK THE METER] -> open the counter -> pack it
```

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. 77% Right and Useless | 4 min |
| 2. Three Piles | 4 min |
| 3. A Fair Score | 5 min |
| 4. Check the Meter | 3 min |
| 5. Break it, then fix it | 2 min |
| 6. Lab and checkpoint | 7 min |

---

## 1. 77% Right and Useless (4 min)

A **model** is a guesser that has studied old examples. Ours guesses which pets get adopted soon.

First, let's build a lazy one. It doesn't look at the pet. It always says "no, not adopted soon".

**Guess first:** how often will it be right?

<!-- run -->
```bash
python lesson-04-guess-then-judge-fairly/demo/always_no.py
```

The first run can take up to a minute. **You should see:**

```text
pets: 973
really adopted soon: 217
accuracy: 77.7%
F1: 0.000
```

**Accuracy** is how often the answer is right. This guesser is right 77% of the time.
But it never found one of the 217 pets who were adopted soon. That's the **77% trap**.

**Why?** Most pets wait. So "no" is usually right, even when nobody is thinking.

*(This script uses **pandas**, a tool for tables. You installed it in START-HERE.)*

## New words

| Word | Plain words |
|---|---|
| **Precision** | When it says yes, how often is it right? |
| **Recall** | Of all the real yeses, how many did it find? |
| **F1** | One score that needs both to be good. 0 is useless, and 1 is perfect |

## 2. Three Piles (4 min)

You wouldn't test a student with the same questions they studied. Models are the same. So we split the pets:

| Pile | Like | Used for |
|---|---|---|
| **Train** | Practice | The model studies it |
| **Validation** | The quiz | You check your work on it, as often as you like |
| **Test** | The final exam | You open it once, at the very end |

**The rule: never study from the exam.**

One line shuffles the pets and deals them out:

```python
rest, test = train_test_split(pets, test_size=0.2, random_state=42, stratify=pets["adopted_soon"])
```

| Piece | What it does |
|---|---|
| `test_size=0.2` | Puts 20% of the pets in the second pile |
| `random_state=42` | Makes the shuffle the same every time, on every computer |
| `stratify=...` | Gives each pile a fair share of the rare yeses |

You don't need to memorize that line. Just know what it does.

**Guess first:** if you run it twice, will the first pet change?

<!-- run -->
```bash
python lesson-04-guess-then-judge-fairly/demo/three_piles.py
```

**You should see:**

```text
train: 583
validation: 195
test: 195
first pet in the train pile: Bean
```

Run it again. It's Bean again. Same start, same shuffle.

## 3. A Fair Score (5 min)

Every model follows the same three steps: **fit, predict, score**. Study, take the quiz, get graded.

```python
model.fit(X_train, y_train)          # study the train pile
guesses = model.predict(X_val)       # guess on pets it has never seen
f1_score(y_val, guesses)             # grade the guesses
```

`X` holds the clues: age, kind, size and house-trained. `y` holds the true answers.

**Guess first:** will this model beat 77%?

<!-- run -->
```bash
python lesson-04-guess-then-judge-fairly/demo/fair_score.py
```

**You should see:**

```text
pets scored: 195
accuracy:  0.631
precision: 0.341
recall:    0.682
F1:        0.455
```

In this pile, 44 pets were really adopted soon. Now read the scores in plain words:

| Score | In plain words |
|---|---|
| **Recall 0.682** | It found 30 of those 44 pets |
| **Precision 0.341** | It said yes 88 times, and was right 30 times. Many false alarms |
| **F1 0.455** | One number for both |

Compare the two:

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
A token is a small piece of text, about 4 letters long. The meter ticks for the words you send **and** the words that
come back. So check the price **before** you make the call:

```text
cost = (tokens in x price in + tokens out x price out) / 1,000,000
```

We stay offline: the reply is already written, so nothing is sent and nothing is charged.

**Guess first:** will one call cost more than a penny?

<!-- run -->
```bash
python lesson-04-guess-then-judge-fairly/demo/meter.py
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

*(These are practice prices: $3 in and $15 out, per million tokens. Real prices change, so check your provider's
pricing page. The token count is an estimate too.)*

---

## Break it, then fix it

What if you mix up two piles?

1. Open `lesson-04-guess-then-judge-fairly/demo/fair_score.py`.
2. Find the line with `accuracy_score(y_val, guesses)`. Change `y_val` to `y_train`. Save it.
3. Run it: `python lesson-04-guess-then-judge-fairly/demo/fair_score.py`

**You should see** a long error. Skip to the end. The last line says:

```text
ValueError: Found input variables with inconsistent numbers of samples: [583, 195]
```

You know those numbers. 583 is the train pile, and 195 is the quiz. You graded one pile with the answers to another.
Change it back to `y_val`, save, and run it again.

## Lab (7 min)

**Judge a second model, and pick the winner with numbers.**
The new one is a decision tree. It asks yes/no questions about each pet, like the `if` lines you wrote.

Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-04-guess-then-judge-fairly/practice/judge_model.py my-work/` | `Copy-Item lesson-04-guess-then-judge-fairly/practice/judge_model.py my-work/` |

The first model is done for you. Use it as your guide, and fill the four gaps marked `____`:

- [ ] **Gap 1:** which two piles does the second model study, the clues and the answers?
- [ ] **Gap 2:** which pile does it guess on?
- [ ] **Gap 3:** which two scores decide the winner?
- [ ] **Gap 4:** the price of the words that come back.

**Guess first:** can a model with a higher accuracy still lose? Now run it:

```bash
python my-work/judge_model.py
```

**You should see:**

```text
first model:  accuracy 0.631, F1 0.455
second model: accuracy 0.800, F1 0.316
winner: first
cost of one AI call: $0.000633
saved my-work/metrics.json and my-work/summary.md
```

The second model is right more often, and it still loses. It mostly says "no". You've met that forecaster before.

Open `my-work/summary.md`. It's a note the manager can read.

**Want more?** Grade a model on the pile it studied. In the demo, change every `X_val` to `X_train`, and every `y_val`
to `y_train`. F1 jumps from 0.455 to 0.500. Did it get better? No. It has seen those answers. Change them back.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 4` | `make my-check LESSON=4` |

**You should see:**

```text
Lesson 4 - Guess, Then Judge Fairly
  Score: 3 / 3
```

It checks that both scores are fair, the winner is right, and the cost adds up.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `NameError: name '____' is not defined` | A gap is still there | Search the file for `____` |
| `ModuleNotFoundError: No module named 'pandas'` | Your box is off, or empty | [Turn on your box](../START-HERE.md#turn-on-your-box) |
| `inconsistent numbers of samples` | You mixed two piles | Use `X_train` with `y_train`, and `X_val` with `y_val` |
| `winner: second` | You compared the wrong scores | Gap 3 needs `f1` and `second_f1`, in that order |
| `data/pets.csv` not found | The file has another name | Rename `data/lost.csv` back to `pets.csv` |

## Self-check

1. Why touch the test pile only once?
2. What does low recall mean here?

<details><summary>Answers</summary>

1. If you keep checking on it, it stops being a fair exam.
2. The model missed many pets who were really adopted soon.
</details>

## Same skill, real world (optional)

Banks have the same problem, because most card payments are honest. Try [the fraud project](../projects/README.md).

## Teach it back

Say it to someone in one sentence, in your own words. Start with: "A model can be right 77% of the time and still..."

## Your win

**You can tell a good model from a lucky one.**
Next: let other programs ask it questions. Go to **[Lesson 5: Open the Counter](../lesson-05-open-the-counter/README.md)**.

---

📚 Part of **Python for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
