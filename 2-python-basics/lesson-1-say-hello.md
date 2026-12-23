# Lesson 1: Say hello

**Step 2, lesson 1 of 6** · 15 minutes

**You'll make:** your first program, and a sentence that Python fills in for you.

## Your first program

1. In VS Code, choose **File → Open Folder**, and pick `python-for-ai-ml-systems`.
2. Choose **Terminal → New Terminal**. Turn on your box if you don't see `(.venv)`.
3. Make a new file in the `my-work` folder. Name it `try.py`, and type this:

<!-- code -->
```python
print("Hello, Happy Paws!")
```

4. Save it. Then run it:

```bash
python my-work/try.py
```

**You should see:**

```text
Hello, Happy Paws!
```

**You just wrote a program.** `print` shows whatever you put between the ( ).

From now on, use `try.py` for every example. Clear it, type the new code, save, and run the same command.
**Type it, don't paste it.** Your fingers learn too.

## Give values a name

A **variable** is a name for a value. Think of a label on a jar:

<!-- code -->
```python
name = "Pepper"
age = 2
print(name)
print(age + 1)
```

**You should see:**

```text
Pepper
3
```

The `=` means "store this". Now `age` stands for 2, so `age + 1` is 3.

## Python has kinds of values

| Kind | Example | Good to know |
|---|---|---|
| **Text** | `"Pepper"` | Always in quotes |
| **Whole number** | `2` | No quotes |
| **Decimal number** | `4.5` | Use a dot |
| **True or False** | `True` | Capital first letter, no quotes |

`"2"` with quotes is text. `2` is a number. They look alike, but Python can only do math with the number.

## Drop values into a sentence

Put an `f` before the quotes. Then anything inside `{ }` is filled in:

<!-- code -->
```python
name = "Pepper"
age = 2
print(f"{name} is {age} years old.")
```

**You should see:**

```text
Pepper is 2 years old.
```

Change the name and the age, and run it again.

## Your turn

Copy the practice files. You do this once, for all six lessons:

```bash
cp 2-python-basics/start/* my-work/
```

Open `my-work/practice_1.py`, and replace each `____`. Then run it:

```bash
python my-work/practice_1.py
```

**You should see:**

```text
Luna is 4 years old.
Next year: 5
```

### Next 👉 [Lesson 2: Make a choice](lesson-2-make-a-choice.md)
