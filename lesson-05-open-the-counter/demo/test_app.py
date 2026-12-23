from app import app
from fastapi.testclient import TestClient

client = TestClient(app)
KITTEN = {"age_years": 0, "kind": "cat", "size": "small", "house_trained": "yes"}


def test_good_order_gets_an_answer():
    reply = client.post("/predict", json=KITTEN)
    assert reply.status_code == 200
    assert 0 <= reply.json()["chance"] <= 1


def test_bad_age_is_refused():
    bad = {"age_years": -5, "kind": "cat", "size": "small", "house_trained": "yes"}
    reply = client.post("/predict", json=bad)
    assert reply.status_code == 422
