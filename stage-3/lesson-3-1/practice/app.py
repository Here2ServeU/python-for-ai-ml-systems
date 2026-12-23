# Half done. Fill the gaps marked ____ in 3 places near the bottom.
"""The counter. Run: uvicorn app:app --app-dir my-work --port 8000"""
from typing import Literal

import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

WORDS = ["kind", "size", "house_trained"]
CLUES = ["age_years"] + WORDS


def train():
    """Lesson 2.2's model. It trains each time the app starts, because nothing is saved yet."""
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


class Pet(BaseModel):
    """The order form."""
    age_years: float = Field(ge=____, le=____)      # gap 1: the lowest and highest age you accept
    kind: Literal["dog", "cat", "rabbit", "bird"]
    size: Literal["small", "medium", "large"]
    house_trained: Literal["yes", "no"]


@app.post("____")                                 # gap 2: the name of the door
def predict(pet: Pet):
    chance = chance_adopted_soon(pet.model_dump())
    return {"adopted_soon": chance >= 0.5, "chance": ____}   # gap 3: the number to send back
