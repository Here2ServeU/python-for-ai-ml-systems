# Lesson 3: Lists and loops

**Step 2, lesson 3 of 6** · 20 minutes

**You'll make:** a program that goes through a whole list, and counts.

## A list holds many values

Think of a shopping list. The values are in order, inside `[ ]`:

<!-- code -->
```python
pets = ["Pepper", "Luna", "Clover"]
print(pets[0])
print(len(pets))
```

**You should see:**

```text
Pepper
3
```

**Python counts from 0.** So the first pet is `pets[0]`, and the second is `pets[1]`.
`len` tells you how many there are.

You can add to the end of a list:

<!-- code -->
```python
pets = ["Pepper", "Luna"]
pets.append("Milo")
print(pets)
```

**You should see:**

```text
['Pepper', 'Luna', 'Milo']
```

## A loop does the same thing for each one

<!-- code -->
```python
pets = ["Pepper", "Luna", "Clover"]
for pet in pets:
    print(f"Good morning, {pet}!")
print("Everyone is awake.")
```

**Guess first:** how many lines will print?

**You should see:**

```text
Good morning, Pepper!
Good morning, Luna!
Good morning, Clover!
Everyone is awake.
```

Read it out loud: "For each pet in pets, print good morning."
The lines with four spaces repeat. The last line has none, so it runs once, at the end.

Three pets or 1,000 pets, the code stays the same size. **That's the power of a loop.**

## Count as you go

This is the most useful pattern in the course. You'll use it on 1,000 real rows in Step 4:

<!-- code -->
```python
ages = [2, 0, 5, 0]
babies = 0
for age in ages:
    if age < 1:
        babies = babies + 1
print("babies:", babies)
```

**You should see:**

```text
babies: 2
```

1. Start the count at 0.
2. Look at each one.
3. If it fits, add 1.

## Your turn

Open `my-work/practice_3.py`, and fill the gaps. Then run it:

```bash
python my-work/practice_3.py
```

**You should see:**

```text
pets: 5
seniors: 2
```

### Next 👉 [Lesson 4: Dictionaries](lesson-4-dictionaries.md)
