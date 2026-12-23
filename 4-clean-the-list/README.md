# Step 4: Clean the list

**You are here: Step 4 of 7** · 30 minutes · turn on your box first

> **Big idea:** Bad data in, bad answers out.

**At the end of this step,** you have a script that checks a messy list of pets, and saves an honest report.

## The story

You're planning a party, and some names on the guest list have no phone number.
If you make up a number, you call a stranger. If you skip those names **and say so**, everyone knows what happened.
The shelter's list has the same problem.

## New words

| Word | Plain words |
|---|---|
| **CSV** | A table saved as plain text, like a simple spreadsheet |
| **JSON** | Labeled data in text form. It looks like a Python dictionary |
| **Token** | A small piece of text. AI companies charge by the token |

---

## 1. Look at the list (5 min)

Open `data/pets.csv` in VS Code. There are 1,000 pets, one per line. The first line holds the labels:

```text
pet_id,name,kind,age_years,size,house_trained,adopted_soon
P0001,Pepper,dog,2,small,no,0
```

The last column is the answer: `1` means adopted soon, and `0` means still waiting.

These two lines read the whole file:

```python
with open("data/pets.csv", encoding="utf-8") as file:
    pets = list(csv.DictReader(file))
```

Now `pets` is a list of dictionaries. That's your stack of cards from Step 2, with 1,000 cards in it.
(`csv` is one of Python's own tools. You bring it in with `import csv`.)

## 2. Find the blanks (5 min)

Some ages are missing. A blank comes in as empty text, `""`. So we look for that, and count, just like in Step 2:

```python
blank = 0
for pet in pets:
    if pet["age_years"] == "":
        blank = blank + 1
```

**Guess first:** out of 1,000 pets, how many have no age?

<!-- run -->
```bash
python 4-clean-the-list/examples/count_blanks.py
```

**You should see:**

```text
rows: 1000
blank ages: 27
```

**Why not write 0 for those 27?** Because 0 means newborn. The app would learn that 27 grown pets are babies.
So we skip them, and we say so.

## 3. Save a report (4 min)

A good script does three things: **read it, check it, report it.** This one saves its counts as JSON:

<!-- run -->
```bash
python 4-clean-the-list/examples/clean_report.py
```

**You should see:**

```text
{'total_rows': 1000, 'blank_ages': 27, 'good_rows': 973}
saved my-work/example_report.json
```

Remember **973**. Those are the pets you can trust, and you use them in Step 5.

## 4. Check the meter (3 min)

A taxi has a meter. It ticks for every mile. AI companies have one too. It ticks for the words you send,
**and** for the words that come back. Each small piece of text is a **token**.

Say you want an AI to write an ad for every pet. What would it cost? This script only does the math.
It sends nothing, and costs nothing:

<!-- run -->
```bash
python 4-clean-the-list/examples/meter.py
```

**You should see:**

```text
tokens in:  25
tokens out: 41
one ad: $0.000690
1,000 pets, every day for 30 days: $20.70
```

One ad costs less than a penny. But small ticks add up, so check the meter **before** you build.
**Clean data saves money too.** Every bad row you send is a row you pay for.

*(These are practice prices: $3 in and $15 out, per million tokens. Real prices change.)*

## 5. Your turn (13 min)

A second shelter sent its list, `data/pets_messy.csv`. It has 24 pets, and it's messier.
Some ages are blank. Others are **words**, like `two`.

Copy the half-done script into your folder:

```bash
cp 4-clean-the-list/start/clean_pets.py my-work/
```

Open `my-work/clean_pets.py`, and fill the four gaps marked `____`:

- [ ] **Gap 1:** if the file is missing, say which one. Look at the name inside `load_pets( )`.
- [ ] **Gap 2:** `is_number` answers `True` for a number. What should it answer for a word?
- [ ] **Gap 3:** what does a blank cell look like? You saw it in part 2.
- [ ] **Gap 4:** count one more bad age. The lines above show you how.

Run it:

```bash
python my-work/clean_pets.py
```

**Check it by eye:** blank + bad + good must equal 24. Then check it with the course:

```bash
python course.py my-check 4
```

**You should see:**

```text
Step 4 - Clean the list
  Score: 3 / 3
```

It also tries your script on a list you haven't seen.

<details><summary>What do <code>try</code> and <code>except</code> do?</summary>

`try` runs a step that might fail. `except` says what to do if it does.
In `is_number`, Python tries to read the text as a number. If it can't, we answer instead of stopping.
</details>

<details><summary>Want more?</summary>

Close the file. Write the script again from a blank file, and check it the same way.
</details>

## Good to know: a kind message beats a long error

Hide the file, and run your script:

```bash
mv data/pets_messy.csv data/lost.csv
python my-work/clean_pets.py
```

**You should see:**

```text
error: data/pets_messy.csv not found. Check the file name.
```

One sentence, and anyone can fix it. You made that happen in gap 1. Now put the file back:

```bash
mv data/lost.csv data/pets_messy.csv
```

## Stuck?

| You see | Do this |
|---|---|
| `NameError: name '____' is not defined` | A gap is still there. Search for `____` |
| `KeyError: 'age'` | The label in this file is `age_years` |
| `blank_ages` is 0 | Gap 3 is two quotes with nothing between them, not even a space |

**Quick question:** why not fill a blank age with 0?

<details><summary>Answer</summary>

Zero is a real age. The app would learn something false.
</details>

## Your win

**Your data is clean, and you can prove it.** Everything your app learns starts here.

### Next 👉 [Step 5: Teach it to guess](../5-teach-it-to-guess/README.md)

Now the fun part. Your app learns.

---

📚 Part of **Python for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
