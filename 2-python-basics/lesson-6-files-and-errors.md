# Lesson 6: Files and errors

**Step 2, lesson 6 of 6** · 20 minutes

**You'll make:** a program that saves a file, reads it back, and spots what's missing.

## Save a file

When a program ends, its variables are gone. A file stays:

<!-- code -->
```python
with open("my-work/names.txt", "w", encoding="utf-8") as file:
    file.write("Pepper\n")
    file.write("Luna\n")
print("saved")
```

**You should see** `saved`, and a new file named `names.txt` in `my-work`. Open it.

```text
saved
```

- `"w"` means **write**. It replaces the file if there is one.
- `\n` means "new line".
- `with` closes the file for you.
- `encoding="utf-8"` lets it hold any letter, in any language.

## Read it back

<!-- code -->
```python
with open("my-work/names.txt", encoding="utf-8") as file:
    for line in file:
        print("pet:", line.strip())
```

**You should see:**

```text
pet: Pepper
pet: Luna
```

`strip` cuts off the new line at the end.

## Spot what's missing

Real data has holes in it. A missing value is often empty text: two quotes, with nothing inside.

<!-- code -->
```python
pets = [
    {"name": "Pepper", "age": "2"},
    {"name": "Bean", "age": ""},
]
for pet in pets:
    if pet["age"] == "":
        print(f"{pet['name']}: age is missing")
    else:
        print(f"{pet['name']}: {pet['age']}")
```

**You should see:**

```text
Pepper: 2
Bean: age is missing
```

## Errors are directions

Your code works. Now let's break it, so an error never scares you again. Put this in `try.py`:

```python
pet = {"name": "Pepper", "age": 2}
print(pet["Name"])
```

Run it. **You should see** something like this:

```text
Traceback (most recent call last):
  File "my-work/try.py", line 2, in <module>
    print(pet["Name"])
          ~~~^^^^^^^^
KeyError: 'Name'
```

It's a map to the problem. Read it from the **bottom up**:

1. **The last line says what went wrong.** `KeyError: 'Name'` means "there's no label called Name".
2. **The line number says where.** Line 2.
3. **Compare.** The label is `"name"`, with a small n. Fix it, and run it again.

Every programmer sees errors, every day. These are the ones you'll meet most:

| Last line | What it means |
|---|---|
| `SyntaxError` | A colon, a quote or a bracket is missing |
| `IndentationError` | The four spaces are wrong |
| `NameError` | Python doesn't know that name. Check the spelling |
| `KeyError` | The dictionary has no label like that |
| `TypeError` | You mixed kinds, like text and a number |
| `ValueError` | The value doesn't fit, like `int("two")` |

## Your turn

Open `my-work/practice_6.py`, and fill the gaps. Then run it:

```bash
python my-work/practice_6.py
```

**You should see:**

```text
Olive: age is missing
missing ages: 1
saved my-work/good_pets.txt
```

### Next 👉 [Now build your pet card](README.md#your-turn-the-pet-card-15-min)
