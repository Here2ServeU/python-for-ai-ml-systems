# Lesson 3: Recipes and Files

20 minutes · free, on your own computer

> **Core idea:** Bad data in, bad answers out. So say what's missing.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** What does a loop do? *(The same steps for every item in a list.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

You're making a guest list. Some cards have no phone number.
If you guess, you call the wrong person. If you skip them and say so, everyone knows what happened.

**Your station:** the third one. You **read the list**, all 1,000 pets.

```text
write a card -> sort the cards -> [READ THE LIST] -> guess + check the meter -> open the counter -> pack it
```

## Your 20 minutes

| Section | Time |
|---|:-:|
| 1. Write a Recipe | 4 min |
| 2. Read the List | 4 min |
| 3. Save a Report | 3 min |
| 4. Break it, then fix it | 3 min |
| 5. Lab and checkpoint | 6 min |

---

## 1. Write a Recipe (4 min)

A **function** is a recipe with a name. You write the steps once, and use them as often as you like:

```python
def age_group(age):
    if age < 1:
        return "puppy"
    else:
        return "adult"
```

| Piece | What it says |
|---|---|
| `def age_group` | "Here's a recipe called `age_group`" |
| `(age)` | What goes in |
| `return` | What comes out |

To use it, write its name, and put a value in the brackets: `age_group(0)`

**Guess first:** what comes out for a 0, and for a 5?

<!-- run -->
```bash
python lesson-03-recipes-and-files/demo/recipe.py
```

**You should see:**

```text
puppy
adult
```

## New words

| Word | Plain words |
|---|---|
| **Function** | A recipe with a name: something goes in, something comes out |
| **CSV** | A table saved as plain text |
| **JSON** | A dictionary saved to a file |

## 2. Read the List (4 min)

Open `data/pets.csv` in VS Code. It's the shelter's real job: 1,000 pets, one per line. (The pets are made up.)
A **CSV** is a table saved as plain text. The top line holds the labels.

Python can turn each line into a dictionary, just like the ones in Lesson 2:

```python
import csv

with open("data/pets.csv", encoding="utf-8") as file:
    pets = list(csv.DictReader(file))
```

`import csv` borrows a tool that comes with Python. `with open` opens the file, and closes it when you're done.

Some ages are missing. A blank cell arrives as **empty text**, `""`. It does not arrive as 0. So we can count them:

```python
if pet["age_years"] == "":
    blank = blank + 1
```

**Guess first:** out of 1,000 pets, how many ages are blank?

<!-- run -->
```bash
python lesson-03-recipes-and-files/demo/count_blanks.py
```

**You should see:**

```text
rows: 1000
blank ages: 27
```

**What do we do with the 27?** We skip them, and we say so. We never invent an age.
A 0 would tell the model that 27 unknown pets are newborns, and it would learn something false.

## 3. Save a Report (3 min)

Counts on a screen disappear. Save them in a file, so the next person can use them.
**JSON** is a dictionary saved to a file:

```python
with open(REPORT, "w", encoding="utf-8") as file:
    json.dump(report, file, indent=2)
```

`"w"` means write. `json.dump` puts the dictionary in the file.

The demo joins all the steps: read it, count it, report it. **Guess first:** 1,000 pets, 27 blanks. How many are good?

<!-- run -->
```bash
python lesson-03-recipes-and-files/demo/clean_pets.py
```

**You should see:**

```text
{'total_rows': 1000, 'blank_ages': 27, 'good_rows': 973}
saved my-work/demo_report.json
```

Open `my-work/demo_report.json`. It looks like a dictionary, because it is one.
Remember **973**. Those are the pets with an age. The model in Lesson 4 uses only them.

*(In the demo you'll see notes like `pets: list` and `-> int`. They tell people what goes in and what comes out.
Python runs the same without them.)*

---

## Break it, then fix it

Rename the data file, so the script can't find it:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `mv data/pets.csv data/lost.csv` | `Rename-Item data/pets.csv lost.csv` |

Run the first script: `python lesson-03-recipes-and-files/demo/count_blanks.py`

**You should see** several lines, and this one at the end:

```text
FileNotFoundError: [Errno 2] No such file or directory: 'data/pets.csv'
```

The last line names the file it wanted. So look in the box, and see what's really there:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `ls data` | `dir data` |

**You should see** `lost.csv`, and no `pets.csv`. Before you fix it, run `clean_pets.py` too:
`python lesson-03-recipes-and-files/demo/clean_pets.py`

```text
error: data/pets.csv not found. Run this from the course folder, and check the file name.
```

Same problem, but one clear sentence. That's a kind program. **Now put the name back:**

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `mv data/lost.csv data/pets.csv` | `Rename-Item data/lost.csv pets.csv` |

## Lab (6 min)

A second shelter sent its list, `data/pets_messy.csv`. It has 24 pets, and it's worse.
Some ages are blank. Others are **words**, like `two`. Open it and look.

Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-03-recipes-and-files/practice/clean_pets.py my-work/` | `Copy-Item lesson-03-recipes-and-files/practice/clean_pets.py my-work/` |

Two recipes are already written for you. `load_pets` reads a file. `is_number` tries to read some text as a number,
and says `True` or `False`.

- [ ] Fill the four gaps marked `____`.
- [ ] Run it: `python my-work/clean_pets.py`
- [ ] Open `my-work/report.json`, and check the counts by eye.

**You should see** four counts. Blank + bad + good must equal the total, which is 24.

**Want more?**

- Finish `practice/finish_me.py` in this lesson's folder, to see how `is_number` works.
- Write `clean_pets.py` again from a blank file, with the demo as your guide.
- Run `python lesson-03-recipes-and-files/demo/three_shapes.py`. It shows one pet as CSV, JSON and JSONL
  (one JSON record per line, used for AI training examples).

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 3` | `make my-check LESSON=3` |

**You should see:**

```text
Lesson 3 - Recipes and Files
  Score: 3 / 3
```

It also tries your script on a list you haven't seen, and with the file missing.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `NameError: name '____' is not defined` | A gap is still there | Replace the `____` |
| `KeyError: 'age'` | No column has that label | The label in this file is `age_years` |
| `error: ... not found` | The file name is wrong, or you're in the wrong folder | Check gap 4. It needs `"data/pets_messy.csv"`, with the quotes |
| `blank_ages` is 0 | You looked for the wrong thing | A blank is two quotes with nothing between them: `""` |
| `data/pets.csv not found` in a later lesson | The file still has its new name | Rename `lost.csv` back to `pets.csv` |

## Self-check

1. Why not fill a blank age with 0?
2. What is JSON?

<details><summary>Answers</summary>

1. Zero is a real age, so the model would learn something false.
2. A dictionary saved to a file.
</details>

## Teach it back

Say it to someone in one sentence, in your own words. Start with: "A function is a recipe..."

## Your win

**You read 1,000 records, and told the truth about the 27 with holes.**
Next: a model that looks right and is not. Go to **[Lesson 4: Guess, Then Judge Fairly](../lesson-04-guess-then-judge-fairly/README.md)**.

---

📚 Part of **Python for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
