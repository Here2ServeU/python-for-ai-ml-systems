"""Every command marked `<!-- run -->` in a lesson really prints what the lesson says."""
import re
import shlex
import shutil

import pytest

from lab.checks import ROOT, run

LESSONS = sorted(ROOT.glob("stage-*/lesson-*/README.md"))
MARKED = re.compile(r"<!-- run -->\n```bash\n(.+?)\n```.*?```text\n(.*?)```", re.S)
HIDDEN = re.compile(r"<!-- run: (.+?) -->\n```text\n(.*?)```", re.S)


def examples():
    for lesson in LESSONS:
        text = lesson.read_text(encoding="utf-8")
        for command, wanted in MARKED.findall(text) + HIDDEN.findall(text):
            yield pytest.param(command, wanted, id=f"{lesson.parent.name}: {command}")


@pytest.fixture(scope="session")
def course(tmp_path_factory):
    """A throwaway copy, so a check never touches the learner's files."""
    folder = tmp_path_factory.mktemp("course") / "copy"
    shutil.copytree(ROOT, folder, ignore=shutil.ignore_patterns(".git", ".venv", "__pycache__", "my-work", "catch-up"))
    (folder / "my-work").mkdir()
    return folder


def tidy(text):
    return re.sub(r"in \d+\.\d+s", "in #s", text.replace("\r\n", "\n")).strip()


@pytest.mark.parametrize("command, wanted", list(examples()))
def test_you_should_see(course, command, wanted):
    program, *args = shlex.split(command)
    assert program == "python"
    done = run(args, course)
    assert done.returncode == 0, done.stderr
    assert tidy(done.stdout) == tidy(wanted)


def edited(course, path, changes):
    """Make the 'break it' edit in the copy, and hand back a way to undo it."""
    file = course / path
    before = file.read_text(encoding="utf-8")
    after = before
    for old, new in changes:
        assert old in after
        after = after.replace(old, new)
    file.write_text(after, encoding="utf-8")
    return lambda: file.write_text(before, encoding="utf-8")


def lesson_text(name):
    return next(p for p in LESSONS if p.parent.name == name).read_text(encoding="utf-8")


def test_break_1_1_no_box():
    done = run(["-S", "-c", "import pandas"], ROOT)
    assert "ModuleNotFoundError: No module named 'pandas'" in done.stderr


def test_break_1_2_missing_colon(course):
    undo = edited(course, "stage-1/lesson-1-2/demo/one_card.py", [('if pet["age"] < 1:', 'if pet["age"] < 1')])
    done = run(["stage-1/lesson-1-2/demo/one_card.py"], course)
    undo()
    shown = re.search(r"ends like this:\n\n```text\n(.*?)```", lesson_text("lesson-1-2"), re.S).group(1)
    assert shown.strip() in done.stderr


def test_break_2_1_lost_file(course):
    data, lost = course / "data/pets.csv", course / "data/lost.csv"
    data.rename(lost)
    long, short = (run([f"stage-2/lesson-2-1/demo/{n}.py"], course) for n in ("count_blanks", "clean_pets"))
    lost.rename(data)
    text = lesson_text("lesson-2-1")
    assert long.stderr.strip().splitlines()[-1] in text
    assert short.stderr.strip() in text and "Traceback" not in short.stderr


def test_break_2_2_graded_its_homework(course):
    undo = edited(course, "stage-2/lesson-2-2/demo/fair_score.py",
                  [("predict(X_val)", "predict(X_train)"), ("len(X_val)", "len(X_train)"), ("score(y_val", "score(y_train")])
    done = run(["stage-2/lesson-2-2/demo/fair_score.py"], course)
    undo()
    assert done.stdout.strip() in lesson_text("lesson-2-2")


def test_break_3_1_renamed_field(course):
    undo = edited(course, "stage-3/lesson-3-1/demo/app.py", [('"chance": chance}', '"score": chance}')])
    done = run(["-m", "pytest", "stage-3/lesson-3-1/demo", "-q", "-p", "no:cacheprovider"], course)
    undo()
    shown = re.search(r"lines that matter:\n\n```text\n(.*?)```", lesson_text("lesson-3-1"), re.S).group(1)
    for line in shown.strip().splitlines():
        assert line in done.stdout


def test_links_and_files_exist():
    for page in ROOT.rglob("*.md"):
        if {".venv", "catch-up"} & set(page.parts) or (page.parent.name == "my-work" and page.name != "README.md"):
            continue
        for link in re.findall(r"\]\((?!https?:|#|mailto:)([^)#]+)", page.read_text(encoding="utf-8")):
            assert (page.parent / link).exists(), f"{page.relative_to(ROOT)} links to {link}"


def test_section_times_add_up():
    total = 0
    for lesson in LESSONS:
        text = lesson.read_text(encoding="utf-8")
        promised = int(re.search(r"## Your (\d+) minutes", text).group(1))
        assert sum(map(int, re.findall(r"^\| \d\. .+ \| (\d+) min \|$", text, re.M))) == promised, lesson
        total += promised
    assert len(LESSONS) == 5 and total == 120
