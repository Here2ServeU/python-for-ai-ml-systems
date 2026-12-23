"""The Pet Shelter Helper: a web page, and a model that answers it."""
from typing import Literal

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from ready_made import chance_adopted_soon, make_page

app = FastAPI(title="Pet Shelter Helper")


class Pet(BaseModel):
    """The order form."""
    age_years: float = Field(ge=0, le=40)
    kind: Literal["dog", "cat", "rabbit", "bird"]
    size: Literal["small", "medium", "large"]
    house_trained: Literal["yes", "no"]


@app.get("/", response_class=HTMLResponse)
def home():
    return make_page()


@app.post("/predict")
def predict(pet: Pet):
    chance = chance_adopted_soon(pet.model_dump())
    return {"adopted_soon": chance >= 0.5, "chance": chance}
