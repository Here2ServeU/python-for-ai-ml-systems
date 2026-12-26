# Half done. Fill the 2 gaps marked ____ near the bottom.
"""The counter. Run: python -m uvicorn app:app --app-dir my-work --port 8000"""
from typing import Literal

import pandas as pd
from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, Field
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

WORDS = ["kind", "size", "house_trained"]
CLUES = ["age_years"] + WORDS


def train():
    """Lesson 4's model. It trains each time the app starts, because nothing is saved yet."""
    pets = pd.read_csv("data/pets.csv").dropna(subset=["age_years"])
    X, y = pd.get_dummies(pets[CLUES], columns=WORDS), pets["adopted_soon"]
    X_rest, _, y_rest, _ = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    X_train, _, y_train, _ = train_test_split(X_rest, y_rest, test_size=0.25, random_state=42, stratify=y_rest)
    return LogisticRegression(max_iter=1000, class_weight="balanced").fit(X_train, y_train)


model = train()


def chance_adopted_soon(pet):
    """One pet in, one number from 0 to 1 out."""
    row = pd.get_dummies(pd.DataFrame([pet]), columns=WORDS)
    row = row.reindex(columns=model.feature_names_in_, fill_value=0)
    return round(float(model.predict_proba(row)[0][1]), 3)


app = FastAPI(title="Pet Shelter Helper")


@app.get("/", include_in_schema=False)
def front_door():
    """The plain address has no page of its own, so send visitors to the test page."""
    return RedirectResponse("/docs")


class Pet(BaseModel):
    """The order form."""
    name: ____ = Field(min_length=1)               # gap 1: a name is text. Python calls text str
    age_years: float = Field(ge=0, le=40)
    kind: Literal["dog", "cat", "rabbit", "bird"]
    size: Literal["small", "medium", "large"]
    house_trained: Literal["yes", "no"]


@app.post("/predict")
def predict(pet: Pet):
    chance = chance_adopted_soon(pet.model_dump())
    # gap 2: send the name back too. The form is called pet, and its label is name
    return {"name": ____, "adopted_soon": chance >= 0.5, "chance": chance}
