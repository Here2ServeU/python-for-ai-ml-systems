# Step 5: Teach it to guess

**You are here: Step 5 of 7** · 25 minutes · turn on your box first

> **Big idea:** Anyone can guess. A good model earns a fair score.

**At the end of this step,** you have a model that learned from real examples, and an honest score for it.

## The story

A weather forecaster in the desert says "no rain" every single day. He's right almost all year.
Then one day it pours, and nobody has an umbrella. We call him the **Desert Forecaster**.
**How can someone be right so often, and still be no help?**

## New words

| Word | Plain words |
|---|---|
| **Model** | A recipe the computer writes for itself, by studying examples |
| **Accuracy** | How often the answer is right |
| **F1** | A fair score. 0 is useless, and 1 is perfect |

---

## 1. Watch it learn (5 min)

You learned what a dog is by seeing many dogs. A model learns the same way.
This script shows it 973 pets **and** what happened to each one. Then it asks about two new pets.

**Guess first:** who has the better chance, a kitten or an older big dog?

<!-- run -->
```bash
python 5-teach-it-to-guess/examples/guess_two_pets.py
```

**You should see:**

```text
kitten:        84% chance of a home soon
older big dog: 3% chance of a home soon
```

Nobody wrote a rule that says "kittens go fast". The model found it in the list. Learning takes one line:

```python
model.fit(clues, answers)
```

The **clues** are age, kind, size and house-trained. The **answers** are what really happened.

## 2. Meet the Desert Forecaster (4 min)

Is our model any good? First, meet a bad one. This one never looks at the pet. It always says "no home soon".

**Guess first:** how often will it be right?

<!-- run -->
```bash
python 5-teach-it-to-guess/examples/always_no.py
```

**You should see:**

```text
pets: 973
really adopted soon: 217
found by saying no: 0
right: 77.7%
F1: 0.000
```

It's 77% right, and it found **none** of the 217 pets.
Most pets wait, so "no" is usually right, even when nobody is thinking. That's the answer to the story.

F1 isn't fooled. It asks: did you find the ones that matter, without too many false alarms? This one gets **zero**.

## 3. Give your model a fair quiz (6 min)

A teacher doesn't put the homework answers on the quiz. So we split the pets into three piles:

| Pile | Like | What it's for |
|---|---|---|
| **Train** | Homework | The model studies it |
| **Quiz** | A practice quiz | You score the model on it. Many people call it the **validation** pile |
| **Test** | The final exam | You open it once, at the very end |

<!-- run -->
```bash
python 5-teach-it-to-guess/examples/fair_score.py
```

**You should see:**

```text
pets in the quiz: 195
really adopted soon: 44
found by the model: 30
false alarms: 58
right: 63.1%
F1: 0.455
```

Now compare them:

| | Right | Pets found | F1 |
|---|:-:|:-:|:-:|
| Always says no | 77.7% | none | 0.000 |
| **Your model** | 63.1% | **30 of 44** | **0.455** |

The model that's right **less** often is the only one that helps.
It isn't perfect. It raised 58 false alarms. But 0.455 is an honest start.

<details><summary>Peek under the hood (optional)</summary>

- `random_state=42` makes the shuffle the same every time, so you and I get the same score.
- `get_dummies` turns words into yes/no columns, because models only read numbers.
- `class_weight="balanced"` tells the model to care about the rare answer, "yes".
- **Recall** is how many real yeses it found: 30 of 44, or 0.682.
- **Precision** is how often its "yes" was right: 30 of 88, or 0.341. F1 balances the two.
</details>

## 4. Your turn (10 min)

Copy the half-done script:

```bash
cp 5-teach-it-to-guess/start/judge_model.py my-work/
```

Open `my-work/judge_model.py`. It's long, but you only fill the four gaps marked `____`:

- [ ] **Gap 1:** what does the model study? Two piles: the train clues, `X_train`, and the train answers, `y_train`.
- [ ] **Gap 2:** which clues does it guess on? The quiz.
- [ ] **Gap 3:** the true quiz answers first, then the guesses.
- [ ] **Gap 4:** the price of the words that come back. You met the meter in Step 4.

```bash
python my-work/judge_model.py
```

**You should see:**

```text
F1: 0.455
cost of one AI call: $0.000633
saved my-work/metrics.json and my-work/summary.md
```

Open `my-work/summary.md`. It's a note a shelter manager can read. Then check your work:

```bash
python course.py my-check 5
```

**You should see:**

```text
Step 5 - Teach it to guess
  Score: 3 / 3
```

## Good to know: a score can fool you

What if you graded the model on its own homework? **Guess first:** will the score go up or down?

<!-- run -->
```bash
python 5-teach-it-to-guess/examples/homework_score.py
```

**You should see:**

```text
F1 on the homework: 0.500
F1 on the quiz:     0.455
```

The model didn't get better. It has already seen the homework answers. The honest score is **0.455**.

## Stuck?

| You see | Do this |
|---|---|
| `NameError: name '____' is not defined` | A gap is still there. Search for `____` |
| `No module named 'sklearn'` | Your box is off. Turn on `.venv` |
| `inconsistent numbers of samples` | You mixed two piles. Use `X_quiz` with `y_quiz` |

**Quick question:** a friend says, "My AI is 95% right!" What do you ask?

<details><summary>Answer</summary>

"How often would it be right if it always said no?" Then ask for the F1.
</details>

## Your win

**You can tell a good model from a lucky one.** Tell a friend the desert story. They'll remember it.

### Next 👉 [Step 6: Build your app](../6-build-your-app/README.md)

Your model works. Now give it a front door, so anyone can use it.

---

📚 Part of **Python for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
