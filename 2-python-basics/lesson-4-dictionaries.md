# Lesson 4: Dictionaries

**Step 2, lesson 4 of 6** · 15 minutes

**You'll make:** a pet that Python can read, and a stack of them.

## A dictionary has labels

A list is fine for names. But look at this: `["Pepper", "dog", 2]`. Is 2 the age, or the cage number?

A **dictionary** gives every value a label. It works like the card on a pet's cage:

<!-- code -->
```python
pet = {"name": "Pepper", "kind": "dog", "age": 2}
print(pet["name"])
print(pet["age"])
```

**You should see:**

```text
Pepper
2
```

Ask for a value by its **label**, not by its place.

You can change a value, or add a new one, the same way:

<!-- code -->
```python
pet = {"name": "Pepper", "kind": "dog", "age": 2}
pet["age"] = 3
pet["size"] = "small"
print(pet)
```

**You should see:**

```text
{'name': 'Pepper', 'kind': 'dog', 'age': 3, 'size': 'small'}
```

## A stack of cards

Put dictionaries in a list, and you have a stack of pet cards. Then loop through it:

<!-- code -->
```python
pets = [
    {"name": "Pepper", "kind": "dog", "age": 2},
    {"name": "Luna", "kind": "cat", "age": 0},
    {"name": "Clover", "kind": "rabbit", "age": 5},
]
for pet in pets:
    print(f"{pet['name']} is a {pet['kind']}.")
```

**You should see:**

```text
Pepper is a dog.
Luna is a cat.
Clover is a rabbit.
```

*(Inside an f-string that uses double quotes, use single quotes for the label.)*

**This shape is everywhere in AI.** The shelter's 1,000 pets will look just like this.

| Use a list when | Use a dictionary when |
|---|---|
| You have many of the same thing | One thing has many details |

## Your turn

Open `my-work/practice_4.py`, and fill the gaps. Then run it:

```bash
python my-work/practice_4.py
```

**You should see:**

```text
Milo, age 0
Rosie, age 4
cats: 1
```

### Next 👉 [Lesson 5: Functions](lesson-5-functions.md)
