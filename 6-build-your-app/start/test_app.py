# Half done. Fill the 3 gaps marked ____ and run: python -m pytest my-work -q
from app import app
from fastapi.testclient import TestClient

client = TestClient(app)
KITTEN = {"age_years": 0, "kind": "cat", "size": "small", "house_trained": "yes"}


def test_good_order_gets_an_answer():
    reply = client.post("/predict", json=KITTEN)
    assert reply.status_code == ____              # gap 1: the number that means "OK"
    assert 0 <= reply.json()["____"] <= 1         # gap 2: the field your app promises


def test_bad_age_is_refused():
    bad = {"age_years": -3, "kind": "cat", "size": "small", "house_trained": "yes"}
    reply = client.post("/predict", json=bad)
    assert reply.status_code == ____              # gap 3: the number that means "bad order"
