"""Test the graders: full marks for the samples, and not for unfinished or wrong work."""
import csv
import hashlib
import json
import re
import shutil
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request

import pytest

import course
from tools.checks import FINISHED_APP, ROOT, STEPS, installed, pins, practice, run, score

PETS_SHA = "a836d137de712aaa2b9e2d0d9d9b90bf87593eccab587ae1a532db46a9cf9997"


def points(result):
    return [bool(passed) for passed, _ in result]


@pytest.fixture
def desk(tmp_path):
    """A pretend my-work folder that holds every sample answer, already run."""
    work = tmp_path / "my-work"
    work.mkdir()
    shutil.copytree(ROOT / "data", tmp_path / "data")
    (work / "name.txt").write_text("Ada\n", encoding="utf-8")
    for number in "23456":
        for name in STEPS[number].files:
            shutil.copy(STEPS[number].sample / name, work / name)
    for script in ("clean_pets.py", "judge_model.py"):
        assert run([f"my-work/{script}"], tmp_path).returncode == 0
    return work


def change(file, *pairs):
    text = file.read_text(encoding="utf-8")
    for old, new in pairs:
        assert old in text, old
        text = text.replace(old, new)
    file.write_text(text, encoding="utf-8")


def test_the_box_matches_the_recipe_card():
    wrong = {n: installed(n) for n, v in pins(ROOT / "requirements.txt").items() if installed(n) != v}
    assert not wrong, f"run: pip install -r requirements.txt ({wrong})"


def test_the_data_is_the_same_as_in_devops():
    assert hashlib.sha256((ROOT / "data/pets.csv").read_bytes()).hexdigest() == PETS_SHA


@pytest.mark.parametrize("step", list("2456"))
def test_samples_get_full_marks(desk, step):
    result = score(step, desk)
    assert points(result) == [True] * 3, result


def test_step_1(desk):
    in_a_box = sys.prefix != sys.base_prefix
    assert points(score("1", desk)) == [in_a_box, True, True]
    (desk / "name.txt").write_text(" \n")
    assert points(score("1", desk))[2] is False


@pytest.mark.parametrize("step", list(STEPS))
def test_a_blank_desk_is_not_started(tmp_path, step):
    assert score(step, tmp_path) is None


@pytest.mark.parametrize("step", list("456"))
def test_untouched_starters_fail(tmp_path, step):
    for file in (ROOT / STEPS[step].folder / "start").iterdir():
        shutil.copy(file, tmp_path / file.name)
    assert not any(points(score(step, tmp_path)))


def test_step_3(desk):
    in_a_box = sys.prefix != sys.base_prefix
    assert points(score("3", desk)) == [in_a_box, True, True]
    (desk / "requirements.txt").write_text("pandas\n")
    assert points(score("3", desk)) == [in_a_box, True, False]


def test_practice_files(desk):
    assert practice(desk) is None
    for file in (ROOT / "2-python-basics/start").iterdir():
        shutil.copy(file, desk)
    assert not any(practice(desk).values())
    for file in (ROOT / "solutions/step-2").glob("practice_*.py"):
        shutil.copy(file, desk)
    assert all(practice(desk).values()) and len(practice(desk)) == 6


def filled(step, name, *answers):
    """The starter file, with its gaps filled the way the lesson says."""
    text = (ROOT / STEPS[step].folder / "start" / name).read_text(encoding="utf-8").replace("marked ____", "")
    assert text.count("____") == len(answers), name
    for answer in answers:
        text = text.replace("____", answer, 1)
    return text


def test_filled_starters_get_full_marks(desk):
    (desk / "clean_pets.py").write_text(filled("4", "clean_pets.py", "path", "False", '""', "bad + 1"), encoding="utf-8")
    (desk / "judge_model.py").write_text(filled("5", "judge_model.py", "X_train", "y_train", "X_quiz", "y_quiz", "guesses",
                                                "PRICE_OUT"), encoding="utf-8")
    (desk / "app.py").write_text(filled("6", "app.py", "0", "/predict", "chance"), encoding="utf-8")
    (desk / "test_app.py").write_text(filled("6", "test_app.py", "200", "chance", "422"), encoding="utf-8")
    for step in "456":
        assert points(score(step, desk)) == [True] * 3, step


def test_the_starter_has_the_same_ready_made_parts():
    for name in ("ready_made.py", "page.html"):
        assert (ROOT / "6-build-your-app/start" / name).read_bytes() == (FINISHED_APP / name).read_bytes()


def test_card_that_always_prints_the_same_pet(desk):
    (desk / "pet_card.py").write_text('input()\ninput()\nprint("Biscuit 7 grown-up")\n')
    assert points(score("2", desk)) == [True, False, False]


def test_typed_in_counts_fail(desk):
    change(desk / "clean_pets.py", ('report = {"total_rows": len(pets), "blank_ages": blank, "bad_ages": bad, "good_rows": good}',
           'report = {"total_rows": 24, "blank_ages": 4, "bad_ages": 3, "good_rows": 17}'))
    assert points(score("4", desk)) == [True, False, True]


def test_long_error_fails(desk):
    change(desk / "clean_pets.py", ("except FileNotFoundError", "except ZeroDivisionError"))
    assert points(score("4", desk)) == [True, True, False]


def test_scoring_the_train_pile_fails(desk):
    change(desk / "judge_model.py", ("predict(X_quiz)", "predict(X_train)"), ("score(y_quiz", "score(y_train"))
    result = score("5", desk)
    assert points(result) == [False, True, False] and "train pile" in result[0][1]


def test_one_price_for_both_fails(desk):
    change(desk / "judge_model.py", ("tokens_out * PRICE_OUT", "tokens_out * PRICE_IN"))
    assert points(score("5", desk)) == [True, False, True]


def test_a_form_with_no_rule_fails(desk):
    change(desk / "app.py", (" = Field(ge=0, le=40)", ""))
    assert points(score("6", desk)) == [True, False, False]


def test_tests_that_promise_nothing_fail(desk):
    (desk / "test_app.py").write_text("def test_nothing():\n    assert True\n")
    assert points(score("6", desk)) == [True, True, False]


def test_ready(desk, capsys):
    if sys.prefix != sys.base_prefix:
        course.ready(desk)
        shown = capsys.readouterr().out.strip()
        assert shown in (ROOT / "7-share-it/README.md").read_text(encoding="utf-8")
    (desk / "app.py").unlink()
    with pytest.raises(SystemExit):
        course.ready(desk)


def test_messy_list_has_what_the_lesson_says():
    with open(ROOT / "data/pets_messy.csv", encoding="utf-8") as file:
        ages = [row["age_years"] for row in csv.DictReader(file)]
    assert (len(ages), ages.count(""), sum(a.isalpha() for a in ages)) == (24, 4, 3)


def test_projects_match_their_checks(desk):
    run(["data/make_data.py"], desk.parent)
    page = (ROOT / "7-share-it/small-projects.md").read_text(encoding="utf-8")
    shown = {p.stem: run([str(p)], desk.parent) for p in (ROOT / "solutions/projects").glob("*.py")}
    assert len(shown) == 5 and all(done.returncode == 0 for done in shown.values())
    assert "age_years 27" in shown["blank_counter"].stdout
    for number in re.findall(r"\$0\.\d+", shown["token_cost"].stdout)[1:]:
        assert number in page
    assert "fraud: 500\naccuracy: 90.0%\nF1: 0.000" in shown["fraud_check"].stdout
    assert "twice: True" in shown["seed_checker"].stdout and "False" in shown["seed_checker"].stdout


def test_the_app_answers_a_real_customer(desk):
    """Start the finished app on a free port, then open the page and place three orders."""
    with socket.socket() as spare:
        spare.bind(("127.0.0.1", 0))
        address = f"http://127.0.0.1:{spare.getsockname()[1]}"
    (desk / "name.txt").write_text("<b>Ada</b>", encoding="utf-8")

    def ask(path, order=None):
        data = json.dumps(order).encode() if order else None
        request = urllib.request.Request(address + path, data, {"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(request, timeout=20) as reply:
                return reply.status, reply.read().decode()
        except urllib.error.HTTPError as refused:
            return refused.code, refused.read().decode()
    server = subprocess.Popen([sys.executable, "-m", "uvicorn", "app:app", "--app-dir", str(FINISHED_APP),
                               "--port", address.rsplit(":", 1)[1]],
                              cwd=desk.parent, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(60):
            try:
                status, page = ask("/")
                break
            except urllib.error.URLError:
                time.sleep(1)
        assert status == 200 and "by &lt;b&gt;Ada" in page and "BUILDER_NAME" not in page
        kitten = {"age_years": 0, "kind": "cat", "size": "small", "house_trained": "yes"}
        old_dog = {"age_years": 9, "kind": "dog", "size": "large", "house_trained": "no"}
        assert round(json.loads(ask("/predict", kitten)[1])["chance"] * 100) == 84
        assert round(json.loads(ask("/predict", old_dog)[1])["chance"] * 100) == 3
        assert ask("/predict", dict(kitten, age_years=-3))[0] == 422
        assert ask("/predict")[0] == 405 and ask("/favicon.ico")[0] == 404
    finally:
        server.terminate()
        server.wait(timeout=20)


def test_the_journey_finds_the_next_step(desk, capsys, monkeypatch):
    monkeypatch.setattr(course, "WORK", desk)
    if sys.prefix != sys.base_prefix:
        course.journey()
        assert "Next: open 7-share-it/README.md" in capsys.readouterr().out
        (desk / "clean_pets.py").unlink()
        course.journey()
        assert "Next: open 4-clean-the-list/README.md" in capsys.readouterr().out
