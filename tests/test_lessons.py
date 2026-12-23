"""Every command marked `<!-- run -->` in a lesson really prints what the lesson says."""
import re
import shlex
import shutil

import pytest

from lab.checks import LESSONS as COURSE
from lab.checks import ROOT, folder_name, run

LESSONS = sorted(ROOT.glob("lesson-*/README.md"))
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


def lesson_text(number):
    return (ROOT / folder_name(number) / "README.md").read_text(encoding="utf-8")


def shown_after(number, words):
    """The text box that comes right after these words in a lesson."""
    return re.search(re.escape(words) + r"\n\n```text\n(.*?)```", lesson_text(number), re.S).group(1).strip()


def test_break_1_missing_quote(course):
    script = "lesson-01-talk-to-the-computer/demo/boxes.py"
    undo = edited(course, script, [('"Pepper"', '"Pepper')])
    done = run([script], course)
    undo()
    assert shown_after("1", "ends like this:") in done.stderr


def test_break_2_missing_colon(course):
    script = "lesson-02-decide-and-repeat/demo/puppy_or_adult.py"
    undo = edited(course, script, [("if age < 1:", "if age < 1")])
    done = run([script], course)
    undo()
    assert shown_after("2", "ends like this:") in done.stderr


def test_break_3_lost_file(course):
    data, lost = course / "data/pets.csv", course / "data/lost.csv"
    data.rename(lost)
    long, short = (run([f"lesson-03-recipes-and-files/demo/{n}.py"], course) for n in ("count_blanks", "clean_pets"))
    lost.rename(data)
    text = lesson_text("3")
    assert long.stderr.strip().splitlines()[-1] in text
    assert short.stderr.strip() in text and "Traceback" not in short.stderr


def test_break_4_mixed_piles(course):
    script = "lesson-04-guess-then-judge-fairly/demo/fair_score.py"
    undo = edited(course, script, [("accuracy_score(y_val", "accuracy_score(y_train")])
    done = run([script], course)
    undo()
    assert done.stderr.strip().splitlines()[-1] == shown_after("4", "The last line says:")


def test_lesson_4_graded_its_homework(course):
    script = "lesson-04-guess-then-judge-fairly/demo/fair_score.py"
    undo = edited(course, script,
                  [("predict(X_val)", "predict(X_train)"), ("len(X_val)", "len(X_train)"), ("score(y_val", "score(y_train")])
    done = run([script], course)
    undo()
    assert "F1:        0.500" in done.stdout and "0.500" in lesson_text("4")


def test_lesson_4_lab_shows_what_the_sample_prints(course):
    done = run([f"solutions/{folder_name('4')}/judge_model.py"], course)
    assert tidy(done.stdout) in lesson_text("4")


def test_lesson_5_renamed_field(course):
    folder = "lesson-05-open-the-counter/demo"
    undo = edited(course, f"{folder}/app.py", [('"chance": chance}', '"score": chance}')])
    done = run(["-m", "pytest", folder, "-q", "-p", "no:cacheprovider"], course)
    undo()
    for line in shown_after("5", "lines that matter:").splitlines():
        assert line in done.stdout


def test_break_6_no_box():
    done = run(["-S", "-c", "import pandas"], ROOT)
    assert done.stderr.strip().splitlines()[-1] == shown_after("6", "ends with this line:")


def test_folders_and_checkpoints_match_the_graders():
    assert [page.parent.name for page in LESSONS] == [folder_name(number) for number in COURSE]
    for number, (title, *_) in COURSE.items():
        assert f"Lesson {number} - {title}\n  Score: 3 / 3" in lesson_text(number)
        assert f"python course.py my-check {number}" in lesson_text(number)


def pages():
    for page in ROOT.rglob("*"):
        parts = set(page.relative_to(ROOT).parts)
        if page.is_file() and not {".venv", ".git", "catch-up", "my-work", "__pycache__", ".pytest_cache"} & parts:
            yield page


def test_no_old_names_left():
    old = re.compile(r"stage-[123]\b|lesson-[123]-[12]\b|\b[Ll]essons? [1-3]\.[1-3]\b|LESSON=\d\.|(?:my-check|catch-up) \d\.")
    for page in pages():
        if page.name not in ("CHANGELOG.md", "test_lessons.py") and page.suffix in {".md", ".py", ".sh", ".yml", ".json", ".txt", ""}:
            assert not old.search(page.read_text(encoding="utf-8", errors="ignore")), page.relative_to(ROOT)


def test_both_setup_videos_are_linked():
    for name in ("README.md", "START-HERE.md"):
        text = (ROOT / name).read_text(encoding="utf-8")
        assert "https://www.youtube.com/watch?v=8ZIiXg4XOY0" in text and "https://www.youtube.com/watch?v=f091sbQSv7I" in text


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
    assert len(LESSONS) == 6 and total == 120
