# Lesson 2.1: Data, Scripts & Clean Code

**Stage 2: Data, Models & Evaluation** · 25 minutes · free, on your own computer

> **Core idea:** Bad data in, bad answers out. Say so in one clear sentence.

**Remember this?** What does a loop do? *(The same steps for every item in a list.)*

## The story

You are making a guest list. Some cards have no phone number.
If you guess, you call the wrong person. If you skip them and say so, everyone knows what happened.

## The three steps

| Step | What you do |
|---|---|
| **1. Read it** | Open the file |
| **2. Check it** | Count what is blank or broken |
| **3. Report it** | Save the result for the next step |

This is station 1 of the assembly line: **read the list**.

## New words

| Word | Plain words |
|---|---|
| **CSV** | A table saved as plain text |
| **JSON** | Labeled data in text form |
| **JSONL** | One JSON record per line |
| **Type hint** | A note that says what kind of value to expect |

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. Three File Shapes | 4 min |
| 2. Clean the List | 5 min |
| 3. Clean Functions | 4 min |
| 4. Lab and checkpoint | 12 min |

---

## 1. Three File Shapes (4 min)

The same pet can be saved in three ways.

**Guess first:** which one looks most like a Python dictionary?

<!-- run -->
```bash
python stage-2/lesson-2-1/demo/three_shapes.py
```

**You should see:**

```text
CSV
name,kind,age_years
Pepper,dog,2

JSON
{
  "name": "Pepper",
  "kind": "dog",
  "age_years": 2
}

JSONL
{"name": "Pepper", "kind": "dog", "age_years": 2}
{"name": "Luna", "kind": "cat", "age_years": 0}
```

| Shape | Good for |
|---|---|
| **CSV** | Tables, like a spreadsheet. The labels are written once, at the top |
| **JSON** | One record or one report. It looks like a dictionary |
| **JSONL** | Long lists of records. You can read it one line at a time |

You'll meet all three in AI work. Tables are often CSV, settings are often JSON, and AI training examples are
often JSONL.

## 2. Clean the List (5 min)

Open `data/pets.csv` in VS Code. It's the shelter's real job: 1,000 pets, one per line. (The pets are made up.)

`csv.DictReader` turns each line into a dictionary, and the labels come from the top line:

```python
with open("data/pets.csv", encoding="utf-8") as file:
    pets = list(csv.DictReader(file))
```

`with` opens the file, and closes it when you're done.

Some ages are missing. In a CSV, a blank cell arrives as **empty text**, `""`. It does not arrive as 0.

```python
blank = 0
for pet in pets:
    if pet["age_years"] == "":
        blank = blank + 1
```

`==` asks "are these the same?" One `=` stores a value.

**Guess first:** out of 1,000 pets, how many ages are blank?

<!-- run -->
```bash
python stage-2/lesson-2-1/demo/count_blanks.py
```

**You should see:**

```text
rows: 1000
blank ages: 27
```

**What do we do with the 27?** We skip them, and we say so. A blank age is not age 0.
A 0 would tell the model that 27 unknown pets are newborns, and it would learn something false.

## 3. Clean Functions (4 min)

A clean function does **one** job, and says what it does. Here's the same count as a function:

```python
def count_blank_ages(pets: list) -> int:
    """Count the pets whose age is blank."""
    blank = 0
    for pet in pets:
        if pet["age_years"] == "":
            blank = blank + 1
    return blank
```

| Piece | What it says |
|---|---|
| `pets: list` | A type hint: a list goes in |
| `-> int` | A type hint: a whole number comes out |
| `"""Count ..."""` | One line that says what the function does |

Python doesn't enforce type hints. They're notes for people, and VS Code uses them to warn you.

`clean_pets.py` puts all three steps together. **Read it. Check it. Report it.**

<!-- run -->
```bash
python stage-2/lesson-2-1/demo/clean_pets.py
```

**You should see:**

```text
{'total_rows': 1000, 'blank_ages': 27, 'good_rows': 973}
saved my-work/demo_report.json
```

Remember **973**. Those are the pets with an age, and the model in Lesson 2.2 learns from them.

---

## Break it, then fix it

Rename the data file, so the scripts can't find it:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `mv data/pets.csv data/lost.csv` | `Rename-Item data/pets.csv lost.csv` |

Run the first script: `python stage-2/lesson-2-1/demo/count_blanks.py`

**You should see** several lines, and this one at the end:

```text
FileNotFoundError: [Errno 2] No such file or directory: 'data/pets.csv'
```

That helps a programmer. It doesn't help the shelter manager. Now run `clean_pets.py` the same way:

```text
error: data/pets.csv not found. Run this from the course folder, and check the file name.
```

One sentence: what's wrong, and what to do. This is the part that does it:

```python
    try:
        with open(path, encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        sys.exit(f"error: {path} not found. Run this from the course folder, and check the file name.")
```

`try` runs the risky step. `except` says what to do if that one error happens. `sys.exit` stops with your message.

**Fix it.** Give the file its name back:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `mv data/lost.csv data/pets.csv` | `Rename-Item data/lost.csv pets.csv` |

## Lab (12 min)

A second shelter sent its list, `data/pets_messy.csv`. It has 24 pets, and it's worse.
Some ages are blank. Others are **words**, like `two`.

**Warm up.** How do you spot a word? Try to read it as a number. Copy the half-done file, and fill in its two gaps:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp stage-2/lesson-2-1/practice/finish_me.py my-work/` | `Copy-Item stage-2/lesson-2-1/practice/finish_me.py my-work/` |

Run it with `python my-work/finish_me.py`. **You should see** `True`, then `False`.

**Now you write it.** Make a new, blank file: `my-work/clean_pets.py`. Use the demo as your guide.

- [ ] Read `data/pets_messy.csv`.
- [ ] Count the blank ages, the bad ages (words), and the good rows.
- [ ] Save the counts to `my-work/report.json`, with these four labels:

| Label | What it counts |
|---|---|
| `total_rows` | Every pet |
| `blank_ages` | The age is empty |
| `bad_ages` | There's text, but it isn't a number |
| `good_rows` | The age is a number |

- [ ] If the file is missing, print one clear sentence that names it.
- [ ] Give each function type hints and a one-line note.

To save the report, use `json.dump`:

```python
with open("my-work/report.json", "w", encoding="utf-8") as file:
    json.dump(report, file, indent=2)
```

`"w"` means write. Don't forget `import csv`, `import json` and `import sys` at the top.

**Check by eye:** blank + bad + good must equal the total.

## Checkpoint

Run your script first, so the report exists: `python my-work/clean_pets.py`

| Mac · Linux | Windows, or no `make` |
|---|---|
| `make my-check LESSON=2.1` | `python course.py my-check 2.1` |

**You should see:**

```text
Lesson 2.1 - Data, Scripts & Clean Code
  Score: 3 / 3
```

It also tries your script on a list you haven't seen, and with the file missing.

## Stuck?

| You see | Do this |
|---|---|
| `ValueError: could not convert string to float` | A blank or a word reached `float( )`. Check for `""` first, and put `float` inside a `try` |
| `KeyError: 'age'` | The label in this file is `age_years` |
| `NameError: name 'json' is not defined` | Add `import json` at the top |
| All the counts are 0 | Is `return` too far to the right? Inside the loop, it stops at the first pet |

## Self-check

1. Why not fill a blank age with 0?
2. Which format suits one record per line?

<details><summary>Answers</summary>

1. Zero is a real number, so the model would learn something false.
2. JSONL.
</details>

## Teach it back

Explain the core idea to someone in 60 seconds. Use the guest list, and one command from the lab.
Learning with a friend? Ask them: "What would you do with the word `puppy`?"

## Your win

**Your data is clean and counted.**
Next: a model that looks right and is not. Go to **[Lesson 2.2: Running & Judging a Real Model](../lesson-2-2/README.md)**.

---

📚 Part of **Python for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
