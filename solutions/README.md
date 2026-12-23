# Sample answers

Try each step first. One hint from `python course.py my-check` teaches more than a page of answers.
Yours can look different and still be right.

| Step | Sample |
|:-:|---|
| 2 | [pet_card.py](step-2/pet_card.py), and [the six practice files](step-2) |
| 3 | [requirements.txt](step-3/requirements.txt) |
| 4 | [clean_pets.py](step-4/clean_pets.py) |
| 5 | [judge_model.py](step-5/judge_model.py) |
| 6 | [app.py](../6-build-your-app/finished-app/app.py) and [test_app.py](../6-build-your-app/finished-app/test_app.py) |
| Small projects | [projects](projects) |

**The extra test in Step 6:**

```python
def test_unknown_kind_is_refused():
    dragon = {"age_years": 2, "kind": "dragon", "size": "small", "house_trained": "yes"}
    assert client.post("/predict", json=dragon).status_code == 422
```

**Joining late?** `python course.py catch-up 5` copies the finished work from the steps before Step 5 into a new folder.
Your own files stay the same.
