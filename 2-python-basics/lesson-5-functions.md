# Lesson 5: Functions

**Step 2, lesson 5 of 6** · 20 minutes

**You'll make:** your own tool, that you can use again and again.

## Name your steps

A coffee machine has one button. You press it, and it does ten steps for you.
A **function** is that button. You write the steps once, and give them a name:

<!-- code -->
```python
def greet(name):
    print(f"Welcome, {name}!")

greet("Pepper")
greet("Luna")
```

**You should see:**

```text
Welcome, Pepper!
Welcome, Luna!
```

- `def` means "define". It makes the button, but doesn't press it.
- `name` is what goes **in**.
- `greet("Pepper")` presses the button.

## Send an answer back

Most functions don't print. They work something out, and `return` the answer, so you can use it:

<!-- code -->
```python
def age_group(age):
    if age < 1:
        return "baby"
    else:
        return "grown-up"

group = age_group(0)
print(group)
print(age_group(7))
```

**You should see:**

```text
baby
grown-up
```

One thing goes in, and one answer comes out. **The app you build in Step 6 works the same way.**

## Leave a note

A clean function does **one** job. One line in triple quotes says what the job is:

<!-- code -->
```python
def count_babies(ages):
    """Count the pets younger than 1."""
    babies = 0
    for age in ages:
        if age < 1:
            babies = babies + 1
    return babies

print(count_babies([2, 0, 5, 0]))
print(count_babies([3, 4]))
```

**You should see:**

```text
2
0
```

Look closely at `return`. It lines up with `for`, so it runs **after** the loop. If you move it right, it stops at the first pet.

## Your turn

Open `my-work/practice_5.py`, and fill the gaps. Then run it:

```bash
python my-work/practice_5.py
```

**You should see:**

```text
dog years: 14
seniors: 2
```

### Next 👉 [Lesson 6: Files and errors](lesson-6-files-and-errors.md)
