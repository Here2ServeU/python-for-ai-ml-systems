# Sample answers

Try each lab first. One hint from `make my-check` teaches more than a page of answers.
Yours can look different and still be right.

| Lesson | Sample |
|:-:|---|
| 1.1 | [requirements.txt](lesson-1-1/requirements.txt) |
| 1.2 | [pet_card.py](lesson-1-2/pet_card.py) |
| 2.1 | [clean_pets.py](lesson-2-1/clean_pets.py) |
| 2.2 | [judge_model.py](lesson-2-2/judge_model.py) |
| 3.1 | [app.py](lesson-3-1/app.py) and [test_app.py](lesson-3-1/test_app.py) |
| Projects | [projects/](projects) |

**Warm-ups.** Lesson 1.2: `pets`, then `name`. Lesson 2.1: `text`, then `False`.

**The bonus test in Lesson 3.1:**

```python
def test_unknown_kind_is_refused():
    dragon = {"age_years": 2, "kind": "dragon", "size": "small", "house_trained": "yes"}
    assert client.post("/predict", json=dragon).status_code == 422
```
