# Lesson 1: Talk to the Computer

20 minutes · free, on your own computer

> **Core idea:** A variable is a labeled box.

**Before you start:** finish [START-HERE.md](../START-HERE.md). Open the course in VS Code, then open its terminal.
In the terminal, look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

Happy Paws Shelter has 1,000 pets, and a stack of paper cards. You're going to build a helper for them.
Every helper starts small. Yours starts with one card.

**Your station:** the first one. You **write a card**.

```text
[WRITE A CARD] -> sort the cards -> read the list -> guess + check the meter -> open the counter -> pack it
```

## Your 20 minutes

| Section | Time |
|---|:-:|
| 1. Say Your Name | 3 min |
| 2. Labeled Boxes | 4 min |
| 3. Text or Number? | 3 min |
| 4. Build a Pet Card | 3 min |
| 5. Break it, then fix it | 2 min |
| 6. Lab and checkpoint | 5 min |

---

## 1. Say Your Name (3 min)

In VS Code, make a new file inside the `my-work` folder. Name it `hello.py`. Type this line, with **your** name:

```python
print("Hello, I'm Emmanuel!")
```

Save it: **Cmd + S** on a Mac, **Ctrl + S** on Windows.

**Guess first:** what will the computer say back? Now run it. Type this in the terminal, and press Enter:

```bash
python my-work/hello.py
```

**You should see** your own name:

```text
Hello, I'm Emmanuel!
```

You just wrote a program. `print` means "show this on the screen".
Type it, run it, read it. You'll do that all day.

> **Tip:** type the first few letters of a file name, then press **Tab**. The terminal finishes the name for you.

## New words

| Word | Plain words |
|---|---|
| **Variable** | A labeled box that holds one value |
| **String** | Text, inside quotes |
| **f-string** | Text with gaps that Python fills from your boxes |

## 2. Labeled Boxes (4 min)

Picture a box with a label on the front. You put something inside. Later, you ask for it by its label.
That's a **variable**:

```python
name = "Pepper"
age = 2
```

The label goes on the left. The value goes on the right. The `=` means "put this in the box".

Open `lesson-01-talk-to-the-computer/demo/boxes.py` in VS Code, and read it.

**Guess first:** will it show the word `name`, or what's inside the box?

<!-- run -->
```bash
python lesson-01-talk-to-the-computer/demo/boxes.py
```

**You should see:**

```text
Pepper
2
```

**Why it works:** `print(name)` has no quotes, so Python opens the box and shows what's inside.

## 3. Text or Number? (3 min)

Text goes inside quotes. Python calls it a **string**. A number has no quotes.
The quotes change what happens next:

```python
print(2 + 1)
print("2" + "1")
```

**Guess first:** will both lines show 3?

<!-- run -->
```bash
python lesson-01-talk-to-the-computer/demo/text_or_number.py
```

**You should see:**

```text
3
21
```

**Why it works:** Python adds numbers. It glues strings together.
So an age gets no quotes, because you may want to do math with it.

## 4. Build a Pet Card (3 min)

Now drop your boxes into a sentence. Put an `f` before the quotes, and a label inside `{ }`:

```python
print(f"Name: {name}")
print(f"Next year, {name} will be {age + 1}.")
```

That's an **f-string**. Python fills each gap from your boxes.

**Guess first:** Pepper is 2. What will the last line of the card say?

<!-- run -->
```bash
python lesson-01-talk-to-the-computer/demo/pet_card.py
```

**You should see:**

```text
----- PET CARD -----
Name: Pepper
Kind: dog
Age:  2
Next year, Pepper will be 3.
```

---

## Break it, then fix it

Everyone gets errors, every day. Let's make one on purpose (2 min).

1. Open `lesson-01-talk-to-the-computer/demo/boxes.py`.
2. Delete the quote mark **after** `Pepper`. Save the file.
3. Run it: `python lesson-01-talk-to-the-computer/demo/boxes.py`

**You should see** an error that ends like this:

```text
line 2
    name = "Pepper
           ^
SyntaxError: unterminated string literal (detected at line 2)
```

Read the **last line** first. "Unterminated string" means "this text never ends". The error also gives you the line: 2.
Put the quote back, save, and run it again. Fixed.

## Lab (5 min)

Make a card for a pet you **invent**. A dragon is fine.

**Warm up (optional).** Copy the half-done file, and fill in its two gaps:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-01-talk-to-the-computer/practice/finish_me.py my-work/` | `Copy-Item lesson-01-talk-to-the-computer/practice/finish_me.py my-work/` |

Run it with `python my-work/finish_me.py`. **You should see** `Name: Milo`, then `Next year: 5`.

**Now you write it.** Make a new, blank file: `my-work/my_card.py`

- [ ] Make three boxes: `name`, `kind` and `age`. The age is a number, so no quotes.
- [ ] Print a card that shows all three. Use an f-string for each line.
- [ ] Run it: `python my-work/my_card.py`
- [ ] Change the name in the box, and run it again. The card should change too.

**You should see** a card with at least three lines. Yours will look different from anyone else's.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 1` | `make my-check LESSON=1` |

**You should see:**

```text
Lesson 1 - Talk to the Computer
  Score: 3 / 3
```

The checker puts another pet in your boxes, and looks at whether the card changes. If something's off, you get a hint.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `can't open file ... No such file or directory` | Python can't find that file | Save the file in `my-work`, and check your spelling |
| `SyntaxError: unterminated string literal` | Some text never ends | Add the missing quote mark on that line |
| `NameError: name 'nmae' is not defined` | There's no box with that label | Spell the label the same way both times |
| `{name}` shows up on the card | Python didn't fill the gap | Put an `f` before the first quote |
| `command not found: python` | Your box is off | [Turn on your box](../START-HERE.md#turn-on-your-box) |

## Self-check

1. What does `print(name)` show: the word "name", or what's in the box?
2. Why does an age have no quotes?

<details><summary>Answers</summary>

1. What's in the box.
2. It's a number, so Python can do math with it.
</details>

## Teach it back

Say it to someone in one sentence, in your own words. Start with: "A variable is a labeled box..."

## Your win

**You wrote a program that prints a card, and you fixed your first error.**
Next: teach the computer to choose, and to repeat. Go to **[Lesson 2: Decide and Repeat](../lesson-02-decide-and-repeat/README.md)**.

---

📚 Part of **Python for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
