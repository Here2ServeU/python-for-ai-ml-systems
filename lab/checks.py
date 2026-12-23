"""Scores the learner's own files. Each check returns 3 (passed, hint) pairs. It never shows the answer."""
import ast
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
KITTEN = {"name": "Luna", "age_years": 0, "kind": "cat", "size": "small", "house_trained": "yes"}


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


BOX_TOOLS = ("pandas", "scikit-learn", "fastapi", "uvicorn", "httpx2", "pytest")


def check_box(work):
    mine = pins(work / "requirements.txt")
    off = [name for name in BOX_TOOLS if name not in mine or mine[name] != installed(name)]
    wrong = [n for n, v in pins(ROOT / "requirements.txt").items() if installed(n) != v]
    return [
        (sys.prefix != sys.base_prefix, "You're outside the box. Turn on .venv, then try again."),
        (not off, f"Look at these lines in my-work/requirements.txt: {', '.join(off)}. "
                  "Each one needs the name, two equals signs, and the version you have."),
        (not wrong, f"These tools are missing or a different version: {', '.join(wrong)}. "
                    "Run: python -m pip install -r requirements.txt"),
    ]


def read_boxes(path):
    """The top-level `label = value` lines in a script. Empty if Python can't read the file."""
    try:
        tree = ast.parse(path.read_text(encoding="utf-8-sig", errors="replace"))
    except SyntaxError:
        return None, {}
    return tree, {line.targets[0].id: line for line in tree.body
                  if isinstance(line, ast.Assign) and isinstance(line.targets[0], ast.Name)}


def with_new_values(path, **values):
    """The same script, with something else inside its labeled boxes."""
    tree, boxes = read_boxes(path)
    if tree is None:
        return ""
    for label, value in values.items():
        if label in boxes:
            boxes[label].value = ast.parse(repr(value), mode="eval").body
    return ast.unparse(tree)


def check_card(work):
    folder = throwaway(work, "my_card.py")
    try:
        file = folder / "my-work" / "my_card.py"
        done = run(["my-work/my_card.py"], folder)
        tree, boxes = read_boxes(file)
        held = {label: getattr(boxes[label].value, "value", None) for label in ("name", "kind", "age") if label in boxes}
        f_string = tree is not None and any(isinstance(node, ast.JoinedStr) for node in ast.walk(tree))
        file.write_text(with_new_values(file, name="Zuzu", kind="otter", age=13), encoding="utf-8")
        other = run(["my-work/my_card.py"], folder)
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    ran = done.returncode == 0
    why = f" Python said: {last_line(done)}" if not ran else ""
    filled = len(held) == 3 and type(held["age"]) in (int, float) and all(str(v) in done.stdout for v in held.values())
    follows = f_string and other.returncode == 0 and all(word in other.stdout for word in ("Zuzu", "otter", "13"))
    return [
        (ran and len(done.stdout.strip().splitlines()) >= 3,
         f"Your card should run without an error and print at least 3 lines.{why}"),
        (ran and filled, "Make three boxes named name, kind and age, and print all three. The age is a number, so no quotes."),
        (ran and filled and follows, "I put a new pet in your boxes, and the card didn't change. "
                                     "Print the boxes with an f-string, like {name}. Don't type the pet twice."),
    ]


OTHER_DOGS = [{"name": "Zuzu", "age": 3}, {"name": "Koda", "age": 0}, {"name": "Fig", "age": 1},
              {"name": "Dot", "age": 0}, {"name": "Ollie", "age": 0}, {"name": "Tank", "age": 0}, {"name": "Bea", "age": 12}]


def check_puppies(work):
    folder = throwaway(work, "count_puppies.py")
    try:
        file = folder / "my-work" / "count_puppies.py"
        done = run(["my-work/count_puppies.py"], folder)
        file.write_text(with_new_values(file, pets=OTHER_DOGS), encoding="utf-8")
        other = run(["my-work/count_puppies.py"], folder)
    finally:
        shutil.rmtree(folder, ignore_errors=True)

    def says(result, count):
        return result.returncode == 0 and re.search(rf"^puppies: {count}\s*$", result.stdout, re.M) is not None
    why = f" Python said: {last_line(done)}" if done.returncode else ""
    return [
        (says(done, 3), f"The last line should be puppies: and the right count. Count the zeros in the list by eye.{why}"),
        (says(other, 4), "I tried your script on seven other dogs, and the count was wrong. Let the loop do the counting."),
        (other.returncode == 0 and all(dog["name"] in other.stdout for dog in OTHER_DOGS),
         "Print every dog's name inside the loop, so any list works."),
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


SCORES = {"accuracy": 0.631, "precision": 0.341, "recall": 0.682, "f1": 0.455,
          "second_accuracy": 0.8, "second_f1": 0.316}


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
    elif close("f1", 0.5, 0.0011) or close("second_f1", 0.197, 0.0011):
        hint = "That F1 comes from the train pile. The model has already seen those pets, so it isn't a fair test."
    tokens = [metrics.get("tokens_in"), metrics.get("tokens_out")]
    counted = all(isinstance(n, int) and n > 0 for n in tokens)
    priced = counted and close("cost_usd", (tokens[0] * 3 + tokens[1] * 15) / 1_000_000, 1e-6)
    saved = (work / "metrics.json").exists() and (work / "summary.md").exists()
    return [
        (fair, hint),
        (priced, "The cost is off. Tokens in and tokens out have different prices. Add both, then divide by 1,000,000."),
        (saved and fair and metrics.get("winner") == "first" and "0.455" in summary and "$" in summary,
         "The winner is the model with the higher F1. Fix gap 3, then run your script so it saves "
         "my-work/metrics.json and my-work/summary.md."),
    ]


PROBE = """
import json, sys
sys.path.insert(0, "my-work")
from fastapi.testclient import TestClient
from app import app
client = TestClient(app)
good = {good!r}
answers = [client.post("/predict", json=good)]
answers += [client.post("/predict", json=dict(good, **change)) for change in ({{"age_years": -5}}, {{"kind": "dragon"}}, {{"name": ""}})]
body = answers[0].json()
print(json.dumps({{"codes": [a.status_code for a in answers],
                   "fields": answers[0].status_code == 200 and body.get("adopted_soon") is True
                             and body.get("name") == good["name"]
                             and isinstance(body.get("chance"), float) and abs(body["chance"] - 0.844) < 0.002}}))
"""

BROKEN_APP = """
from fastapi import FastAPI
from pydantic import BaseModel, Field
app = FastAPI()
class Pet(BaseModel):
    name: str{name_rule}
    age_years: float{age_rule}
    kind: str
    size: str
    house_trained: str
@app.post("/predict")
def predict(pet: Pet):
    return {{"{name}": pet.name, "adopted_soon": True, "{chance}": 0.844}}
"""


def check_serve(work):
    folder = throwaway(work, "app.py", "test_app.py")
    try:
        done = run(["-c", PROBE.format(good=KITTEN)], folder)
        try:
            seen = json.loads(done.stdout.strip().splitlines()[-1])
        except (IndexError, ValueError):
            seen = {"codes": [0, 0, 0, 0], "fields": False}

        def tests_pass():
            return run(["-m", "pytest", "my-work", "-q", "-p", "no:cacheprovider"], folder).returncode
        own = tests_pass()
        caught = []
        fine = {"name_rule": " = Field(min_length=1)", "age_rule": " = Field(ge=0)", "name": "name", "chance": "chance"}
        for broken in ({}, {"chance": "score"}, {"name": "pet"}, {"age_rule": ""}, {"name_rule": ""}):
            (folder / "my-work" / "app.py").write_text(BROKEN_APP.format(**{**fine, **broken}), encoding="utf-8")
            caught.append(tests_pass())
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    why = f" Python said: {last_line(done)}" if done.returncode else ""
    return [
        (seen["codes"][0] == 200 and seen["fields"],
         f"A good order to /predict should come back with name, adopted_soon and chance.{why}"),
        (seen["codes"][1:] == [422, 422, 422],
         "A bad age, an unknown kind and an empty name should all be refused with 422."),
        (own == 0 and caught == [0, 1, 1, 1, 1],
         "Your tests should pass on your app. They should fail if name or chance goes missing "
         "from the answer, and fail if a bad age or an empty name gets in."),
    ]


LESSONS = {
    "1": ("Talk to the Computer", "store facts in boxes and print them", ["my_card.py"], check_card),
    "2": ("Decide and Repeat", "make choices, and repeat with a loop", ["count_puppies.py"], check_puppies),
    "3": ("Recipes and Files", "clean data and report it", ["clean_pets.py"], check_clean),
    "4": ("Guess, Then Judge Fairly", "judge two models fairly, and price a call", ["judge_model.py"], check_judge),
    "5": ("Open the Counter", "serve a model with FastAPI and tests", ["app.py", "test_app.py"], check_serve),
    "6": ("Pack It and Prove It", "rebuild a box with exact versions", ["requirements.txt"], check_box),
}


def folder_name(lesson):
    """Lesson 1 lives in lesson-01-talk-to-the-computer, here and in solutions/."""
    words = re.findall(r"[a-z]+", LESSONS[lesson][0].lower())
    return f"lesson-{int(lesson):02d}-{'-'.join(words)}"


def score(lesson, work):
    """None if the lesson isn't started. Otherwise a list of 3 (passed, hint) pairs."""
    *_, files, check = LESSONS[lesson]
    if not all((work / name).exists() for name in files):
        return None
    return check(work)
