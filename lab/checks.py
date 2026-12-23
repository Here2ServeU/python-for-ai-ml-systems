"""Scores the learner's own files. Each check returns 3 (passed, hint) pairs. It never shows the answer."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KITTEN = {"age_years": 0, "kind": "cat", "size": "small", "house_trained": "yes"}


def run(args, cwd, stdin=""):
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    try:
        return subprocess.run([sys.executable, *args], cwd=cwd, input=stdin, env=env, encoding="utf-8",
                              errors="replace", capture_output=True, timeout=120)
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(args, 1, "", "TimeoutError: it ran for 2 minutes and never finished")


def last_line(done):
    lines = [line for line in done.stderr.strip().splitlines() if line.strip()]
    return lines[-1].strip() if lines else "no message"


def throwaway(work, *files):
    """A new folder with the data and copies of the learner's files. Their own folder is never touched."""
    folder = Path(tempfile.mkdtemp(prefix="t2s-"))
    (folder / "my-work").mkdir()
    shutil.copytree(ROOT / "data", folder / "data")
    for name in files:
        shutil.copy(work / name, folder / "my-work" / name)
    return folder


def read_json(path):
    try:
        found = json.loads(path.read_text(encoding="utf-8"))
        return found if isinstance(found, dict) else {}
    except (OSError, ValueError):
        return {}


def installed(name):
    try:
        return version(name)
    except PackageNotFoundError:
        return None


def pins(path):
    """The name==version lines in a requirements file."""
    text = path.read_text(encoding="utf-8-sig", errors="replace").replace("\x00", "")
    return dict(re.findall(r"^\s*([\w.-]+)\s*==\s*([\w.]+)", text, re.M))


def check_box(work):
    mine = pins(work / "requirements.txt")
    wrong = [n for n, v in pins(ROOT / "requirements.txt").items() if installed(n) != v]
    return [
        (sys.prefix != sys.base_prefix, "You're outside the box. Turn on .venv, then try again."),
        ("pandas" in mine and mine["pandas"] == installed("pandas"),
         "my-work/requirements.txt needs one line for pandas: the name, two equals signs, and the version you have."),
        (not wrong, f"These tools are missing or a different version: {', '.join(wrong)}. "
                    "Run: pip install -r requirements.txt"),
    ]


def check_card(work):
    folder = throwaway(work, "pet_card.py")
    try:
        def card(name, age):
            return run(["my-work/pet_card.py"], folder, f"{name}\n{age}\n")
        first, second, baby = card("Biscuit", 7), card("Waffles", 12), card("Biscuit", 0)
        ran = first.returncode == 0 and second.returncode == 0 and baby.returncode == 0
        shows = "Biscuit" in first.stdout and "7" in first.stdout \
            and "Waffles" in second.stdout and "12" in second.stdout
        group = "baby" in baby.stdout.lower() and "baby" not in first.stdout.lower()
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    broken = next((d for d in (first, second, baby) if d.returncode), None)
    why = f" Python said: {last_line(broken)}" if broken else ""
    return [
        (ran, f"It should ask for a name, then an age, and finish without an error.{why}"),
        (ran and shows, "The card should show the name and age that the person typed, for any pet."),
        (ran and group, "A pet younger than 1 should say baby. An older pet should not."),
    ]


def count_ages(path):
    import csv
    with open(path, encoding="utf-8") as file:
        ages = [row["age_years"] for row in csv.DictReader(file)]
    blank = sum(age == "" for age in ages)
    good = sum(age.replace(".", "", 1).isdigit() for age in ages)
    return {"total_rows": len(ages), "blank_ages": blank, "bad_ages": len(ages) - blank - good, "good_rows": good}


OTHER_LIST = ("pet_id,name,kind,age_years,size,house_trained\n"
              "X1,Ada,dog,3,small,yes\nX2,Bo,cat,,small,no\nX3,Cy,dog,old,large,no\n"
              "X4,Di,cat,new,small,yes\nX5,Ed,dog,0,large,no\nX6,Fi,bird,,small,no\nX7,Gus,dog,,small,no\n")


def check_clean(work):
    want = count_ages(ROOT / "data" / "pets_messy.csv")
    mine = read_json(work / "report.json")
    wrong = [key for key in want if mine.get(key) != want[key]]
    folder = throwaway(work, "clean_pets.py")
    try:
        messy, report = folder / "data" / "pets_messy.csv", folder / "my-work" / "report.json"
        messy.write_text(OTHER_LIST, encoding="utf-8")
        done = run(["my-work/clean_pets.py"], folder)
        found, other_want = read_json(report), count_ages(messy)
        other = all(found.get(key) == other_want[key] for key in other_want)
        messy.unlink()
        lost = run(["my-work/clean_pets.py"], folder)
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    message = (lost.stderr + lost.stdout).strip()
    why = f" Python said: {last_line(done)}" if done.returncode else ""
    return [
        (not wrong, "my-work/report.json is missing, or these counts don't match the data: "
                    f"{', '.join(wrong)}. Run your script again, then look at the ages by eye."),
        (other, f"I tried your script on a different list, and the counts were wrong. Count, don't type the numbers.{why}"),
        ("Traceback" not in message and "pets_messy.csv" in message and len(message.splitlines()) <= 2,
         "When the data file is missing, print one clear sentence that names the file."),
    ]


SCORES = {"accuracy": 0.631, "precision": 0.341, "recall": 0.682, "f1": 0.455}


def check_judge(work):
    folder = throwaway(work, "judge_model.py")
    try:
        done = run(["my-work/judge_model.py"], folder)
        metrics = read_json(folder / "my-work" / "metrics.json")
        summary_file = folder / "my-work" / "summary.md"
        summary = summary_file.read_text(encoding="utf-8", errors="replace") if summary_file.exists() else ""
    finally:
        shutil.rmtree(folder, ignore_errors=True)

    def close(key, want, room):
        return isinstance(metrics.get(key), (int, float)) and abs(metrics[key] - want) <= room
    fair = all(close(key, want, 0.0011) for key, want in SCORES.items())
    hint = "The scores aren't the fair ones. Study the train pile, and score on the validation pile."
    if done.returncode:
        hint = f"The script stopped early. Python said: {last_line(done)}"
    elif close("f1", 0.5, 0.0011):
        hint = "That F1 comes from the train pile. The model has already seen those pets, so it isn't a fair test."
    tokens = [metrics.get("tokens_in"), metrics.get("tokens_out")]
    counted = all(isinstance(n, int) and n > 0 for n in tokens)
    priced = counted and close("cost_usd", (tokens[0] * 3 + tokens[1] * 15) / 1_000_000, 1e-6)
    saved = (work / "metrics.json").exists() and (work / "summary.md").exists()
    return [
        (fair, hint),
        (priced, "The cost is off. Tokens in and tokens out have different prices. Add both, then divide by 1,000,000."),
        (saved and fair and "0.455" in summary and "$" in summary,
         "Run your script so it saves my-work/metrics.json and my-work/summary.md, with the F1 and the cost inside."),
    ]


PROBE = """
import json, sys
sys.path.insert(0, "my-work")
from fastapi.testclient import TestClient
from app import app
client = TestClient(app)
good = {good!r}
answers = [client.post("/predict", json=good)]
answers += [client.post("/predict", json=dict(good, **change)) for change in ({{"age_years": -3}}, {{"kind": "dragon"}})]
body = answers[0].json()
print(json.dumps({{"codes": [a.status_code for a in answers],
                   "fields": answers[0].status_code == 200 and body.get("adopted_soon") is True
                             and isinstance(body.get("chance"), float) and abs(body["chance"] - 0.844) < 0.002}}))
"""

BROKEN_APP = """
from fastapi import FastAPI
from pydantic import BaseModel, Field
app = FastAPI()
class Pet(BaseModel):
    age_years: float{rule}
    kind: str
    size: str
    house_trained: str
@app.post("/predict")
def predict(pet: Pet):
    return {{"adopted_soon": True, "{field}": 0.844}}
"""


def check_serve(work):
    folder = throwaway(work, "app.py", "test_app.py")
    try:
        done = run(["-c", PROBE.format(good=KITTEN)], folder)
        try:
            seen = json.loads(done.stdout.strip().splitlines()[-1])
        except (IndexError, ValueError):
            seen = {"codes": [0, 0, 0], "fields": False}

        def tests_pass():
            return run(["-m", "pytest", "my-work", "-q", "-p", "no:cacheprovider"], folder).returncode
        own = tests_pass()
        caught = []
        for rule, field in ((" = Field(ge=0)", "chance"), (" = Field(ge=0)", "score"), ("", "chance")):
            (folder / "my-work" / "app.py").write_text(BROKEN_APP.format(rule=rule, field=field), encoding="utf-8")
            caught.append(tests_pass())
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    why = f" Python said: {last_line(done)}" if done.returncode else ""
    return [
        (seen["codes"][0] == 200 and seen["fields"],
         f"A good order to /predict should come back with adopted_soon and chance.{why}"),
        (seen["codes"][1:] == [422, 422], "An age below zero and an unknown kind should both be refused with 422."),
        (own == 0 and caught == [0, 1, 1],
         "Your tests should pass on your app. They should fail if the field chance is renamed, "
         "and fail if a bad age gets in."),
    ]


LESSONS = {
    "1.1": ("Python That Runs Anywhere", "rebuild a box with exact versions", ["requirements.txt"], check_box),
    "1.2": ("Playground & Setup", "write a small Python program", ["pet_card.py"], check_card),
    "2.1": ("Data, Scripts & Clean Code", "clean data and report it", ["clean_pets.py"], check_clean),
    "2.2": ("Running & Judging a Real Model", "judge a model fairly, and price a call", ["judge_model.py"], check_judge),
    "3.1": ("Serve It, Test It, make ready", "serve a model with FastAPI and tests", ["app.py", "test_app.py"], check_serve),
}


def score(lesson, work):
    """None if the lesson isn't started. Otherwise a list of 3 (passed, hint) pairs."""
    *_, files, check = LESSONS[lesson]
    if not all((work / name).exists() for name in files):
        return None
    return check(work)
