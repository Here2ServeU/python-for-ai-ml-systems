# Lesson 1.2: Playground & Setup

**Stage 1: Foundations & Reproducible Python** · 20 minutes · free, on your own computer

> **Core idea:** Type it. Run it. Read it.

**Remember this?** What do you look for in your prompt before you run anything? *(`(.venv)`. Turn it on now.)*

## The story

Happy Paws Shelter has a stack of pet cards. You could read each one by hand.
Or you could teach the computer how to read **one** card, then let it do the rest.

## The three steps

| Step | What you use |
|---|---|
| **1. Store it** | Variables, lists and dictionaries |
| **2. Decide it** | `if` |
| **3. Repeat it** | Loops and functions |

## New words

| Word | Plain words |
|---|---|
| **Variable** | A name for a value |
| **List** | Values in order |
| **Dictionary** | Values with labels |
| **Function** | A named set of steps |

## Your 20 minutes

| Section | Time |
|---|:-:|
| 1. Set Up Your Tools | 4 min |
| 2. One Pet Card | 4 min |
| 3. Many Pet Cards | 5 min |
| 4. Lab and checkpoint | 7 min |

---

## 1. Set Up Your Tools (4 min)

You need Git, Python and VS Code. If one is missing, follow the video for your computer:
**[Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0)** · **[Windows](https://www.youtube.com/watch?v=f091sbQSv7I)**

**Open the course in VS Code:**

1. Choose **File → Open Folder**, and pick `python-for-ai-ml-systems`.
2. Choose **Terminal → New Terminal**. Turn on the box if you don't see `(.venv)`.
3. Make a new file, `my-work/hello.py`, and type this line:

```python
print("Hello, Happy Paws!")
```

4. Save it. Then run it:

```bash
python my-work/hello.py
```

**You should see:**

```text
Hello, Happy Paws!
```

You typed it, ran it and read it. That's the whole loop, and you'll use it all day.

## 2. One Pet Card (4 min)

**Store it.** A variable is a name for a value:

```python
name = "Pepper"
age = 2
```

`"Pepper"` has quotes because it's text. `2` has none because it's a number.

A pet has more than one detail. A **dictionary** keeps them together, each with a label:

```python
pet = {"name": "Pepper", "kind": "dog", "age": 2}
print(pet["name"])
```

You ask for a value by its label. `pet["name"]` gives you `Pepper`.

**Decide it.** `if` picks between two paths:

```python
if pet["age"] < 1:
    print("Group: baby")
else:
    print("Group: grown-up")
```

Read it out loud: "If the pet's age is less than 1, print baby. Otherwise, print grown-up."
Two small things matter here: the **colon** at the end of the line, and the **four spaces** under it.

**Guess first:** Pepper is 2. Which line will print? Then run it:

<!-- run -->
```bash
python stage-1/lesson-1-2/demo/one_card.py
```

**You should see:**

```text
Name: Pepper
Age: 2
Group: grown-up
```

**Why it works:** 2 is not less than 1, so Python takes the `else` path.

## 3. Many Pet Cards (5 min)

A **list** holds values in order. Ours holds three dictionaries, one per pet:

```python
pets = [
    {"name": "Pepper", "kind": "dog", "age": 2},
    {"name": "Luna", "kind": "cat", "age": 0},
    {"name": "Clover", "kind": "rabbit", "age": 5},
]
```

A **function** gives a name to a set of steps, so you write them once:

```python
def age_group(age):
    if age < 1:
        return "baby"
    else:
        return "grown-up"
```

`def` starts a function. `age` is what goes in. `return` is what comes out.

**Repeat it.** A loop does the same steps for every item in the list:

```python
for pet in pets:
    group = age_group(pet["age"])
    print(f"{pet['name']} the {pet['kind']}: {group}")
```

Read it out loud: "For each pet in pets, find its group, then print a line."
The `f` before the quotes lets you drop values into the text, inside `{ }`.

**Guess first:** how many lines will print?

<!-- run -->
```bash
python stage-1/lesson-1-2/demo/many_cards.py
```

**You should see:**

```text
Pepper the dog: grown-up
Luna the cat: baby
Clover the rabbit: grown-up
```

**Why it works:** you described one card. The loop did the rest. For 1,000 pets, the code stays the same size.

---

## Break it, then fix it

1. Open `stage-1/lesson-1-2/demo/one_card.py`.
2. Delete the colon at the end of the line that starts with `if`. Save, and run it.

**You should see** an error that ends like this:

```text
line 7
    if pet["age"] < 1
                     ^
SyntaxError: expected ':'
```

Python tells you the **line number**, points at the spot, and says what it wanted.
Read errors from the bottom up. Put the colon back, save, and run it again.

## Lab (7 min)

**Warm up.** Copy the half-done file, and fill in its two gaps:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp stage-1/lesson-1-2/practice/finish_me.py my-work/` | `Copy-Item stage-1/lesson-1-2/practice/finish_me.py my-work/` |

Run it with `python my-work/finish_me.py`. **You should see** `Milo`, then `Rosie`.

**Now you write it.** Make a new, blank file: `my-work/pet_card.py`.
It asks for a pet's name and age, then prints a tidy card. You need two new tools:

```python
name = input("Pet's name? ")
age = int(input("Pet's age in years? "))
```

`input` waits for the person to type. It always gives you text, so `int` turns `"3"` into the number 3.

Your checklist:

- [ ] Ask for the name, then the age.
- [ ] Print a card with the name and the age on it.
- [ ] Add one more line: `baby` if the pet is younger than 1, or `grown-up` if not.
- [ ] Bonus: put the baby or grown-up choice in a function.

Yours can look different. Here's one card, for a pet named Milo who is 3:

```text
----- PET CARD -----
Name:  Milo
Age:   3
Group: grown-up
--------------------
```

## Checkpoint

| Mac · Linux | Windows, or no `make` |
|---|---|
| `make my-check LESSON=1.2` | `python course.py my-check 1.2` |

**You should see:**

```text
Lesson 1.2 - Playground & Setup
  Score: 3 / 3
```

It runs your program with a few pets you haven't tried. If something's off, it gives you a hint.
`make my-check` on its own scores every lesson you've started.

## Stuck?

| You see | Do this |
|---|---|
| `NameError: name '____' is not defined` | A gap is still there. Replace the `____` |
| `IndentationError` | The lines under `if`, `else`, `for` or `def` need four spaces |
| `KeyError: 'Name'` | The label must match exactly. `"name"` and `"Name"` are different |
| `ValueError: invalid literal for int()` | You typed words for the age. Type a number, like 3 |
| `TypeError: '<' not supported` | The age is still text. Put `int( )` around the `input` |

## Self-check

1. When do you use a dictionary instead of a list?
2. What does a function save you from?

<details><summary>Answers</summary>

1. When each value needs a label.
2. Writing the same steps again and again.
</details>

## Teach it back

Explain the core idea to someone in 60 seconds. Use one real example, and one line from your program.
Learning with a friend? Swap programs, and read each other's `if` out loud.

## Your win

**You wrote a working program.**
Next: 1,000 real rows, and some are blank. Go to **[Lesson 2.1: Data, Scripts & Clean Code](../../stage-2/lesson-2-1/README.md)**.

---

📚 Part of **Python for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
