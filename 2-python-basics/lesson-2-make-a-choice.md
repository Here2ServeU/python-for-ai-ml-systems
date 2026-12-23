# Lesson 2: Make a choice

**Step 2, lesson 2 of 6** · 15 minutes

**You'll make:** a program that decides if a pet is a baby.

## If this, do that

You make choices all day. **If** it's raining, take an umbrella. Python can choose too:

<!-- code -->
```python
age = 2
if age < 1:
    print("baby")
else:
    print("grown-up")
```

**Guess first:** what will it print?

**You should see:**

```text
grown-up
```

Read it out loud: "If age is less than 1, print baby. If not, print grown-up."

Two small things matter:

- The **colon** `:` at the end of the `if` and `else` lines.
- The **four spaces** under them. They tell Python which lines belong to the choice.

Change the age to `0`, and run it again. Now it prints `baby`.

## Ways to compare

| You type | It asks |
|---|---|
| `age < 1` | Is it less than 1? |
| `age > 8` | Is it more than 8? |
| `age >= 8` | Is it 8 or more? |
| `kind == "cat"` | Are they the same? |
| `kind != "cat"` | Are they different? |

One `=` **stores** a value. Two, `==`, **ask** a question. Everyone mixes these up at first.

## More than two choices

`elif` means "or else, if". Python goes from the top, and stops at the first one that fits:

<!-- code -->
```python
age = 9
if age < 1:
    print("baby")
elif age < 8:
    print("grown-up")
else:
    print("senior")
```

**You should see:**

```text
senior
```

## Your turn

Open `my-work/practice_2.py`, and fill the gaps. Then run it:

```bash
python my-work/practice_2.py
```

**You should see:**

```text
Moose is a senior.
Moose needs a big bed.
```

### Next 👉 [Lesson 3: Lists and loops](lesson-3-lists-and-loops.md)
