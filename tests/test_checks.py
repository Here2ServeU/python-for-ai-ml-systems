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

import pytest

import course
from lab.checks import LESSONS, ROOT, folder_name, pins, installed, run, score

PETS_SHA = "a836d137de712aaa2b9e2d0d9d9b90bf87593eccab587ae1a532db46a9cf9997"


def points(result):
    return [bool(passed) for passed, _ in result]


@pytest.fixture
def desk(tmp_path):
    """A pretend my-work folder that holds every sample answer, already run."""
    work = tmp_path / "my-work"
    work.mkdir()
    shutil.copytree(ROOT / "data", tmp_path / "data")
    for number, (_, _, files, _) in LESSONS.items():
        for name in files:
            shutil.copy(ROOT / "solutions" / folder_name(number) / name, work / name)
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


@pytest.mark.parametrize("lesson", ["1", "2", "3", "4", "5"])
def test_samples_get_full_marks(desk, lesson):
    result = score(lesson, desk)
    assert points(result) == [True] * 3, result


def test_lesson_6(desk):
    in_a_box = sys.prefix != sys.base_prefix
    assert points(score("6", desk)) == [in_a_box, True, True]
    for unfinished in ("pandas\n", (ROOT / folder_name("6") / "practice/requirements.txt").read_text(encoding="utf-8")):
        (desk / "requirements.txt").write_text(unfinished)
        assert points(score("6", desk))[1] is False


@pytest.mark.parametrize("lesson", list(LESSONS))
def test_a_blank_desk_is_not_started(tmp_path, lesson):
    assert score(lesson, tmp_path) is None


@pytest.mark.parametrize("lesson", ["2", "3", "4", "5"])
def test_untouched_starters_fail(tmp_path, lesson):
    for name in LESSONS[lesson][2]:
        shutil.copy(ROOT / folder_name(lesson) / "practice" / name, tmp_path / name)
    assert not any(points(score(lesson, tmp_path)))


def gaps(path):
    return len(re.findall(r"____", re.sub(r"^#.*$", "", path.read_text(encoding="utf-8"), flags=re.M)))


def test_every_practice_file_can_be_finished(tmp_path):
    """Fill each warm-up's gaps with the answers from solutions/README.md, and run it."""
    answers = {"1": (["name", "age"], "Name: Milo\nNext year: 5"), "2": (["pets", "name"], "Milo\nRosie"), "3": (["text", "False"], "True\nFalse")}
    for lesson, (words, shown) in answers.items():
        text = (ROOT / folder_name(lesson) / "practice/finish_me.py").read_text(encoding="utf-8")
        head, text = text.split("\n", 1)
        assert text.count("____") == len(words)
        for word in words:
            text = text.replace("____", word, 1)
        assert run(["-c", text], tmp_path).stdout.replace("\r\n", "\n").strip() == shown
    for lesson in ("2", "3", "4", "5", "6"):
        for name in LESSONS[lesson][2]:
            starter = ROOT / folder_name(lesson) / "practice" / name
            assert gaps(starter) and not gaps(ROOT / "solutions" / folder_name(lesson) / name), starter


def test_card_that_ignores_its_boxes(desk):
    card = desk / "my_card.py"
    card.write_text('name = "Bo"\nkind = "cat"\nage = 3\nprint("Bo")\nprint("cat")\nprint("3")\n')
    assert points(score("1", desk)) == [True, True, False]
    card.write_text('name = "Bo"\nkind = "cat"\nage = "3"\nprint(f"{name}\\n{kind}\\n{age}")\n')
    assert points(score("1", desk)) == [True, False, False]
    card.write_text('print("Bo)\n')
    result = score("1", desk)
    assert points(result) == [False] * 3 and "unterminated string" in result[0][1]


def test_typed_in_puppies_fail(desk):
    change(desk / "count_puppies.py", ('print("puppies:", puppies)', 'print("puppies: 3")'))
    assert points(score("2", desk)) == [True, False, True]


def test_typed_in_counts_fail(desk):
    change(desk / "clean_pets.py", ("make_report(load_pets(DATA))",
           '(load_pets(DATA), {"total_rows": 24, "blank_ages": 4, "bad_ages": 3, "good_rows": 17})[1]'))
    assert points(score("3", desk)) == [True, False, True]


def test_long_error_fails(desk):
    change(desk / "clean_pets.py", ("except FileNotFoundError", "except ZeroDivisionError"))
    assert points(score("3", desk)) == [True, True, False]


def test_scoring_the_train_pile_fails(desk):
    change(desk / "judge_model.py", ("predict(X_val)", "predict(X_train)"), ("score(y_val", "score(y_train"))
    result = score("4", desk)
    assert points(result) == [False, True, False] and "train pile" in result[0][1]


def test_picking_the_wrong_winner_fails(desk):
    change(desk / "judge_model.py", ("if f1 > second_f1", "if accuracy > second_accuracy"))
    assert points(score("4", desk)) == [True, True, False]


def test_one_price_for_both_fails(desk):
    change(desk / "judge_model.py", ("tokens_out * PRICE_OUT", "tokens_out * PRICE_IN"))
    assert points(score("4", desk)) == [True, False, True]


def test_a_form_with_no_rule_fails(desk):
    change(desk / "app.py", (" = Field(ge=0, le=40)", ""))
    assert points(score("5", desk)) == [True, False, False]


def test_tests_that_promise_nothing_fail(desk):
    (desk / "test_app.py").write_text("def test_nothing():\n    assert True\n")
    assert points(score("5", desk)) == [True, True, False]


def test_catch_up_copies_only_the_lessons_before(tmp_path, monkeypatch):
    shutil.copytree(ROOT / "solutions", tmp_path / "solutions")
    monkeypatch.setattr(course, "ROOT", tmp_path)
    course.catch_up("4")
    copied = sorted(p.name for p in (tmp_path / "catch-up/before-lesson-4").iterdir())
    assert copied == ["clean_pets.py", "count_puppies.py", "my_card.py"]
    for bad in ("4", "1", "9", ""):
        with pytest.raises(SystemExit):
            course.catch_up(bad)


def test_ready(desk, capsys):
    if sys.prefix != sys.base_prefix:
        course.ready(desk)
        shown = capsys.readouterr().out.strip()
        assert shown in (ROOT / folder_name("6") / "README.md").read_text(encoding="utf-8")
    (desk / "app.py").unlink()
    with pytest.raises(SystemExit):
        course.ready(desk)


def test_messy_list_has_what_the_lesson_says():
    with open(ROOT / "data/pets_messy.csv", encoding="utf-8") as file:
        ages = [row["age_years"] for row in csv.DictReader(file)]
    assert (len(ages), ages.count(""), sum(a.isalpha() for a in ages)) == (24, 4, 3)


def test_projects_match_their_checks(desk):
    run(["data/make_data.py"], desk.parent)
    page = (ROOT / "projects/README.md").read_text(encoding="utf-8")
    shown = {p.stem: run([str(p)], desk.parent, "Milo\n0\n") for p in (ROOT / "solutions/projects").glob("*.py")}
    assert len(shown) == 6 and all(done.returncode == 0 for done in shown.values())
    assert "Name:  Milo" in shown["ask_and_print"].stdout and "Group: baby" in shown["ask_and_print"].stdout
    assert "age_years 27" in shown["blank_counter"].stdout
    for number in re.findall(r"\$0\.\d+", shown["token_cost"].stdout)[1:]:
        assert number in page
    assert "fraud: 500\naccuracy: 90.0%\nF1: 0.000" in shown["fraud_check"].stdout
    assert "twice: True" in shown["seed_checker"].stdout and "False" in shown["seed_checker"].stdout


@pytest.mark.parametrize("folder", ["lesson-05-open-the-counter/demo", "solutions/lesson-05-open-the-counter"])
def test_the_plain_address_leads_to_the_test_page(folder):
    script = ("from app import app; from fastapi.testclient import TestClient; "
              "reply = TestClient(app).get('/'); print(reply.status_code, reply.url.path, list(app.openapi()['paths']))")
    done = run(["-c", f"import sys; sys.path.insert(0, {folder!r}); {script}"], ROOT)
    assert done.stdout.strip() == "200 /docs ['/predict']", done.stderr


def test_the_counter_answers_a_real_customer():
    """Start the demo on a free port, and run ask.py against it."""
    with socket.socket() as spare:
        spare.bind(("127.0.0.1", 0))
        port = str(spare.getsockname()[1])
    demo = ROOT / "lesson-05-open-the-counter/demo"
    server = subprocess.Popen([sys.executable, "-m", "uvicorn", "app:app", "--app-dir", str(demo), "--port", port],
                              cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        script = (demo / "ask.py").read_text(encoding="utf-8").replace(":8000", f":{port}")
        for _ in range(60):
            done = run(["-c", script], ROOT)
            if done.returncode == 0:
                break
            assert "the counter is closed" in done.stderr
            time.sleep(1)
    finally:
        server.terminate()
        server.wait(timeout=20)
    page = (ROOT / "lesson-05-open-the-counter/README.md").read_text(encoding="utf-8")
    assert done.stdout.count("\n") == 4 and done.stdout.replace("\r\n", "\n").strip() in page
