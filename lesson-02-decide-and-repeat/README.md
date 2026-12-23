# Lesson 2: Decide and Repeat

20 minutes · free, on your own computer

> **Core idea:** A loop repeats. A dictionary labels.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** What is a variable? *(A labeled box.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

You can print one card. The shelter has a whole room of dogs, and puppies go to a different corner.
You could sort them by hand. Or you could teach the computer to sort **one**, then let it do the rest.

**Your station:** the second one. You **sort the cards**.

```text
write a card -> [SORT THE CARDS] -> read the list -> guess + check the meter -> open the counter -> pack it
```

## Your 20 minutes

| Section | Time |
|---|:-:|
| 1. Ask a Question | 4 min |
| 2. Label the Facts | 3 min |
| 3. Repeat It | 4 min |
| 4. Count as You Go | 2 min |
| 5. Break it, then fix it | 2 min |
| 6. Lab and checkpoint | 5 min |

---

## 1. Ask a Question (4 min)

Python can answer a yes/no question. It says `True` or `False`:

| You type | The question |
|---|---|
| `age < 1` | Is the age less than 1? |
| `age >= 1` | Is the age 1 or more? |
| `age == 1` | Is the age exactly 1? Two equals signs ask. One puts a value in a box |

Then `if` picks a path:

```python
if age < 1:
    print("puppy")
else:
    print("adult")
```

Read it out loud: "If the age is less than 1, print puppy. Otherwise, print adult."
Two small things matter: the **colon** at the end of the line, and the **four spaces** under it.

**Guess first:** the age is 2. Which word will print?

<!-- run -->
```bash
python lesson-02-decide-and-repeat/demo/puppy_or_adult.py
```

**You should see:**

```text
False
adult
```

**Why it works:** 2 is not less than 1. The answer is `False`, so Python takes the `else` path.

## New words

| Word | Plain words |
|---|---|
| **Dictionary** | Many facts about one thing, each with a label |
| **List** | Many things in order |
| **Loop** | The same steps for every item in a list |

## 2. Label the Facts (3 min)

A pet has more than one fact. A **dictionary** keeps them together, each with a label:

```python
pet = {"name": "Pepper", "kind": "dog", "age": 2}
print(pet["name"])
```

You ask for a fact by its label. `pet["name"]` gives you `Pepper`.

**Guess first:** what will the Group line say?

<!-- run -->
```bash
python lesson-02-decide-and-repeat/demo/one_card.py
```

**You should see:**

```text
Name: Pepper
Age: 2
Group: adult
```

## 3. Repeat It (4 min)

A **list** holds many things in order, inside `[ ]`. This one holds three dictionaries, one per dog:

```python
pets = [
    {"name": "Pepper", "age": 2},
    {"name": "Luna", "age": 0},
    {"name": "Clover", "age": 5},
]
```

A **loop** does the same steps for each one:

```python
for pet in pets:
    print(pet["name"])
```

Read it out loud: "For each pet in pets, print its name."

The demo puts the `if` inside the loop. **Guess first:** how many lines will print?

<!-- run -->
```bash
python lesson-02-decide-and-repeat/demo/many_cards.py
```

**You should see:**

```text
Pepper: adult
Luna: puppy
Clover: adult
```

**Why it works:** you described one card, and the loop did the rest. For 1,000 pets, the loop stays the same size.

## 4. Count as You Go (2 min)

To count, start at 0. Add 1 each time you see what you want:

```python
adults = 0
for pet in pets:
    if pet["age"] >= 1:
        adults = adults + 1
```

The last line says: "Take what's in the box, add 1, and put it back."

**Guess first:** how many of the three dogs are adults?

<!-- run -->
```bash
python lesson-02-decide-and-repeat/demo/count_adults.py
```

**You should see:**

```text
adults: 2
```

---

## Break it, then fix it

1. Open `lesson-02-decide-and-repeat/demo/puppy_or_adult.py`.
2. Delete the colon at the end of the line that starts with `if`. Save it.
3. Run it: `python lesson-02-decide-and-repeat/demo/puppy_or_adult.py`

**You should see** an error that ends like this:

```text
line 6
    if age < 1
              ^
SyntaxError: expected ':'
```

The last line says what Python wanted. The arrow points at the spot. Put the colon back, save, and run it again.

## Lab (5 min)

Six new dogs came in today. **Count the puppies.** A puppy is younger than 1.

**Warm up (optional).** Open `practice/finish_me.py` in this lesson's folder, and fill its two gaps. Then run it:
`python lesson-02-decide-and-repeat/practice/finish_me.py`. **You should see** `Milo`, then `Rosie`.

**Now the real one.** Copy the half-done file:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-02-decide-and-repeat/practice/count_puppies.py my-work/` | `Copy-Item lesson-02-decide-and-repeat/practice/count_puppies.py my-work/` |

- [ ] Open `my-work/count_puppies.py`. Fill its four gaps marked `____`.
- [ ] Before you run it, count the puppies by eye.
- [ ] Run it: `python my-work/count_puppies.py`

**You should see** six names, then this line:

```text
puppies: 3
```

**Want more?** Close the file, and write the loop again in a blank file, from memory.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 2` | `make my-check LESSON=2` |

**You should see:**

```text
Lesson 2 - Decide and Repeat
  Score: 3 / 3
```

It also tries your loop on seven dogs you haven't met.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `NameError: name '____' is not defined` | A gap is still there | Replace the `____` |
| `IndentationError: expected an indented block` | A line should be pushed in | Put four spaces under `if`, `else` and `for` |
| `KeyError: '____'` or `KeyError: 'Name'` | No fact has that label | Match the label exactly. `"name"` and `"Name"` are different |
| `SyntaxError: expected ':'` | A colon is missing | Add `:` at the end of that line |
| `puppies: 1`, not 3 | The count starts over each time | Gap 4 needs the old count: `puppies + 1` |

## Self-check

1. When do you use a dictionary instead of a list?
2. What does a loop save you from?

<details><summary>Answers</summary>

1. When each fact needs a label.
2. Writing the same steps again and again.
</details>

## Teach it back

Say it to someone in one sentence, in your own words. Start with: "A loop repeats, and a dictionary labels..."

## Your win

**Your program makes choices, and does the boring part for you.**
Next: 1,000 real rows, and some have holes in them. Go to **[Lesson 3: Recipes and Files](../lesson-03-recipes-and-files/README.md)**.

---

📚 Part of **Python for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
