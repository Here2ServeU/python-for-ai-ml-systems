# Sample answers

Try each lab first. One hint from `python course.py my-check` teaches more than a page of answers.
Yours can look different and still be right.

| Lesson | Sample |
|:-:|---|
| 1 | [my_card.py](lesson-01-talk-to-the-computer/my_card.py) |
| 2 | [count_puppies.py](lesson-02-decide-and-repeat/count_puppies.py) |
| 3 | [clean_pets.py](lesson-03-recipes-and-files/clean_pets.py) |
| 4 | [judge_model.py](lesson-04-guess-then-judge-fairly/judge_model.py) |
| 5 | [app.py](lesson-05-open-the-counter/app.py) and [test_app.py](lesson-05-open-the-counter/test_app.py) |
| 6 | [requirements.txt](lesson-06-pack-it-and-prove-it/requirements.txt) |
| Projects | [projects/](projects) |

**Warm-ups.** Lesson 1: `name`, then `age`. Lesson 2: `pets`, then `name`. Lesson 3: `text`, then `False`.

**The bonus test in Lesson 5:**

```python
def test_unknown_kind_is_refused():
    dragon = {"name": "Smokey", "age_years": 2, "kind": "dragon", "size": "small", "house_trained": "yes"}
    assert client.post("/predict", json=dragon).status_code == 422
```
