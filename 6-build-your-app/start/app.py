"""Your Pet Shelter Helper. Fill the 3 gaps marked ____ and run it."""
from typing import Literal

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from ready_made import chance_adopted_soon, make_page

app = FastAPI(title="Pet Shelter Helper")


class Pet(BaseModel):
    """The order form."""
    age_years: float = Field(ge=____, le=40)      # gap 1: the youngest age you accept
    kind: Literal["dog", "cat", "rabbit", "bird"]
    size: Literal["small", "medium", "large"]
    house_trained: Literal["yes", "no"]


@app.get("/", response_class=HTMLResponse)
def home():
    return make_page()


@app.post("____")                                 # gap 2: the name of the door
def predict(pet: Pet):
    chance = chance_adopted_soon(pet.model_dump())
    return {"adopted_soon": chance >= 0.5, "chance": ____}   # gap 3: the number to send back
