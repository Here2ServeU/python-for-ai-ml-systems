# Small projects (optional)

Each one takes 20 to 40 minutes. Start from a blank file in `my-work/`, and compare with [solutions/projects](../solutions/projects) at the end.

## 1. Pet card printer (after Lesson 2)

- [ ] Make a list of three pets.
- [ ] Print each one inside a tidy box.
- [ ] Use one loop, not three copies.

**Check:** add a fourth pet to the list. A fourth card appears, and you changed nothing else.

## 2. Blank counter (after Lesson 3)

- [ ] Write `count_blank(rows, column)`, with type hints and a one-line note.
- [ ] Print the blanks in every column of `data/pets.csv`.

**Check:** `age_years` has 27. Every other column has 0.

## 3. Seed checker (after Lesson 4)

- [ ] Split the pets with seed 42, twice. Are the piles the same?
- [ ] Split them with seed 7. Are they still the same?

**Check:** same seed, same pile. New seed, new pile.

## 4. Token cost calculator (after Lesson 4)

- [ ] Write `cost(tokens_in, tokens_out)`. Use $3 in and $15 out, per million tokens.
- [ ] Price a short question with a long answer, then a long question with a short answer.

**Check:** 50 in and 500 out costs $0.007650. 500 in and 50 out costs $0.002250. The long answer costs more.

## 5. Same skill, real world: the fraud check (after Lesson 4)

First, make 5,000 pretend card payments: `python data/make_data.py`

- [ ] Read `data/transactions.csv`. The answers are in the `is_fraud` column.
- [ ] Score a model that always says "not fraud".

**Check:** it's 90.0% accurate, and its F1 is 0.000. It missed all 500 frauds. You've met this forecaster before.

## 6. Ask and print (after Lesson 3)

Let the person at the keyboard fill in the card. You need two new tools:

```python
name = input("Pet's name? ")
age = int(input("Pet's age in years? "))
```

`input` waits for someone to type. It always gives you text, so `int` turns `"3"` into the number 3.

- [ ] Ask for the name, then the age.
- [ ] Print a card with both on it.
- [ ] Add one more line: `baby` if the pet is younger than 1, or `grown-up` if not. Put that choice in a function.

**Check:** try an age of 0, then 7. Type a word for the age, and read the last line of the error: `ValueError`.
