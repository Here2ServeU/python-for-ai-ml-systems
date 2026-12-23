"""Every command marked `<!-- run -->` in a lesson really prints what the lesson says."""
import re
import shlex
import shutil

import pytest

from tools.checks import ROOT, run

LESSONS = sorted(ROOT.glob("[1-9]-*/README.md"))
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


def lesson_text(number):
    return LESSONS[number - 1].read_text(encoding="utf-8")


def test_step_2_missing_colon(course):
    card = (ROOT / "solutions/step-2/pet_card.py").read_text(encoding="utf-8")
    (course / "my-work/pet_card.py").write_text(card.replace("if age < 1:", "if age < 1"), encoding="utf-8")
    last = run(["my-work/pet_card.py"], course).stderr.strip().splitlines()[-1]
    assert last == "SyntaxError: expected ':'" and last in lesson_text(2)


CODE = re.compile(r"<!-- code -->\n```python\n(.+?)```.*?```text\n(.*?)```", re.S)
BASICS = sorted((ROOT / "2-python-basics").glob("lesson-*.md"))


def typed_examples():
    for page in BASICS:
        for number, (code, wanted) in enumerate(CODE.findall(page.read_text(encoding="utf-8")), 1):
            yield pytest.param(code, wanted, id=f"{page.stem}: example {number}")


@pytest.mark.parametrize("code, wanted", list(typed_examples()))
def test_code_the_learner_types(course, code, wanted):
    (course / "my-work/try.py").write_text(code, encoding="utf-8")
    done = run(["my-work/try.py"], course)
    assert tidy(done.stdout) == tidy(wanted), done.stderr


def test_practice_prints_what_the_lesson_says(course):
    assert len(BASICS) == 6
    for number, page in enumerate(BASICS, 1):
        done = run([f"solutions/step-2/practice_{number}.py"], course)
        assert f"```text\n{tidy(done.stdout)}\n```" in page.read_text(encoding="utf-8"), page.name


def test_step_2_reads_an_error(course):
    text = BASICS[5].read_text(encoding="utf-8")
    code, shown = re.search(r"Put this in `try.py`:\n\n```python\n(.+?)```.*?```text\n(.*?)```", text, re.S).groups()
    (course / "my-work/try.py").write_text(code, encoding="utf-8")
    assert run(["my-work/try.py"], course).stderr.strip().splitlines()[-1] == shown.strip().splitlines()[-1]


def test_step_4_lost_file(course):
    shutil.copy(ROOT / "solutions/step-4/clean_pets.py", course / "my-work")
    data, lost = course / "data/pets_messy.csv", course / "data/lost.csv"
    data.rename(lost)
    message = run(["my-work/clean_pets.py"], course).stderr.strip()
    lost.rename(data)
    assert message.startswith("error:") and "Traceback" not in message and message in lesson_text(4)


def test_step_5_prints_what_the_lesson_says(course):
    shutil.copy(ROOT / "solutions/step-5/judge_model.py", course / "my-work")
    assert run(["my-work/judge_model.py"], course).stdout.replace("\r\n", "\n").strip() in lesson_text(5)


def test_the_journey_starts_with_a_win():
    first = lesson_text(1)
    assert first.index("python course.py demo") < first.index("ModuleNotFoundError")


def test_links_and_files_exist():
    for page in ROOT.rglob("*.md"):
        if {".venv", "catch-up"} & set(page.parts) or (page.parent.name == "my-work" and page.name != "README.md"):
            continue
        for link in re.findall(r"\]\((?!https?:|#|mailto:)([^)#]+)", page.read_text(encoding="utf-8")):
            assert (page.parent / link).exists(), f"{page.relative_to(ROOT)} links to {link}"


def test_step_times_add_up():
    total = 0
    front = (ROOT / "README.md").read_text(encoding="utf-8")
    for number, lesson in enumerate(LESSONS, 1):
        text = lesson.read_text(encoding="utf-8")
        promised = int(re.search(rf"Step {number} of 7\*\* · (\d+) minutes", text).group(1))
        assert sum(map(int, re.findall(r"^## .+\((\d+) min\)$", text, re.M))) == promised, lesson
        assert re.search(rf"\*\*{number}\*\* .+\| {promised} min \|", front), lesson
        total += promised
    assert len(LESSONS) == 7 and total == 240
