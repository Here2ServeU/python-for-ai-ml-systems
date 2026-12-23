# Half done. Fill the 3 gaps marked ____ and run: python -m pytest my-work -q
from app import app
from fastapi.testclient import TestClient

client = TestClient(app)
KITTEN = {"name": "Luna", "age_years": 0, "kind": "cat", "size": "small", "house_trained": "yes"}


def test_good_order_gets_an_answer():
    reply = client.post("/predict", json=KITTEN)
    assert reply.status_code == 200
    assert 0 <= reply.json()["chance"] <= 1
    assert reply.json()["____"] == "Luna"         # gap 1: the new field


def test_bad_age_is_refused():
    bad = {"name": "Luna", "age_years": -5, "kind": "cat", "size": "small", "house_trained": "yes"}
    reply = client.post("/predict", json=bad)
    assert reply.status_code == 422


def test_blank_name_is_refused():
    blank = {"name": ____, "age_years": 0, "kind": "cat", "size": "small", "house_trained": "yes"}  # gap 2: an empty name
    reply = client.post("/predict", json=blank)
    assert reply.status_code == ____              # gap 3: the number that means "refused"
