"""Ready-made parts for the app. You don't need to change this file.

chance_adopted_soon  the model from Step 5, wrapped in one function
make_page            the web page, with your name on it
"""
from html import escape
from pathlib import Path

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

WORDS = ["kind", "size", "house_trained"]
CLUES = ["age_years"] + WORDS


def train():
    """Step 5's model. It studies again each time the app starts, because nothing is saved yet."""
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


def make_page():
    """Read page.html, and put the builder's name on it."""
    page = Path(__file__).with_name("page.html").read_text(encoding="utf-8")
    saved = Path("my-work/name.txt")
    name = saved.read_text(encoding="utf-8-sig", errors="replace").strip()[:40] if saved.exists() else ""
    return page.replace("BUILDER_NAME", escape(name or "a new Python builder"))
