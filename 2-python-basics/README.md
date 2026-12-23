# Step 2: Learn Python basics

**You are here: Step 2 of 7** · 120 minutes, in 6 short lessons and a project · turn on your box first

> **Big idea:** Type it. Run it. Read it.

**At the end of this step,** you can write your own Python. You'll make a program that asks about a pet, then prints this:

```text
----- PET CARD -----
Name:  Milo
Age:   3
Group: grown-up
--------------------
```

## The story

Every pet at the shelter has a card on its cage: name, kind, age.
Before the app can guess about a pet, Python has to know what a pet **is**. So you'll learn to make a card.

**Never coded before? You're in the right place.** Start at Lesson 1. Take a break after any lesson.

## Already know some Python?

Answer these three questions. Two minutes, no looking it up:

1. What does `pets[0]` give you?
2. How do you get the name out of `{"name": "Pepper", "age": 2}`, if it's stored in `pet`?
3. What's the difference between `print` and `return`?

<details><summary>Answers, and where to go</summary>

1. The first item in the list.
2. `pet["name"]`
3. `print` shows a value on the screen. `return` sends it back, so the rest of the program can use it.

**Got all three?** Skip the lessons, and do the pet card below. **Missed one?** Start at Lesson 1. It goes fast.
</details>

## New words

| Word | Plain words |
|---|---|
| **Variable** | A name for a value |
| **List** | Values in order, like a stack of cards |
| **Loop** | The same steps for every item |
| **Dictionary** | Values with labels, like a pet card |
| **Function** | A named set of steps |

---

## Do the lessons in order (105 min)

| Lesson | You learn to | Time |
|:-:|---|:-:|
| 1 | [**Say hello**](lesson-1-say-hello.md): print, name a value, and build a sentence | 15 min |
| 2 | [**Make a choice**](lesson-2-make-a-choice.md): if this, do that | 15 min |
| 3 | [**Lists and loops**](lesson-3-lists-and-loops.md): do it for every pet, and count | 20 min |
| 4 | [**Dictionaries**](lesson-4-dictionaries.md): give every value a label | 15 min |
| 5 | [**Functions**](lesson-5-functions.md): build your own tools | 20 min |
| 6 | [**Files and errors**](lesson-6-files-and-errors.md): save your work, and read an error calmly | 20 min |

Each lesson ends with a tiny practice file. See how many you've finished with `python course.py my-check 2`.

## Your turn: the pet card (15 min)

Make a new, blank file: `my-work/pet_card.py`. It asks for a pet's name and age, then prints a card.
You need one new tool. `input` asks a question, and waits for an answer:

```python
name = input("Pet's name? ")
age = int(input("Pet's age in years? "))
```

`input` always gives you text. `int` turns the text `"3"` into the number 3.

- [ ] Ask for the name, then the age.
- [ ] Print the name and the age.
- [ ] Print `baby` if the pet is younger than 1. If not, print `grown-up`.

Your card can look any way you like. Run it with `python my-work/pet_card.py`.

**Check your work:**

```bash
python course.py my-check 2
```

**You should see:**

```text
Step 2 - Learn Python basics
  Practice: 6 of 6 done
  Score: 3 / 3
```

If something is off, you get a hint. Fix it, and check again.

## Good to know: `import`

Python comes with extra tools, and you bring one in with `import`. For example, `import csv` lets you read tables.
You'll see `import` at the top of every script from Step 4 on. It just means "I need this tool".

## Stuck?

| You see | Do this |
|---|---|
| `can't open file` | Save the file in `my-work`, and run the command from the course folder |
| `NameError: name '____' is not defined` | A gap is still there. Search for `____` |
| `SyntaxError: expected ':'` | Add a colon at the end of the `if`, `else`, `for` or `def` line |
| `ValueError: invalid literal for int()` | You typed a word for the age. Type a number, like 3 |
| `TypeError: '<' not supported` | The age is still text. Put `int( )` around the `input` |

## Your win

**You can write Python.** You started from zero, and you wrote a working program from a blank file.
Let a friend type in their own pet.

### Next 👉 [Step 3: Box it up](../3-box-it-up/README.md)

Your code works on your computer. Will it work on your friend's?

---

📚 Part of **Python for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
