# Start here

You do this once. It costs nothing. Setup time is not part of the lesson time.

## 1. Watch one video

It shows how to install Git, Python and VS Code. Pause when you need to, and type along.

| Your computer | Video |
|---|---|
| **Mac** | [Install Git, Python and VS Code on a Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0) |
| **Windows** | [Install Git, Python and VS Code on Windows](https://www.youtube.com/watch?v=f091sbQSv7I) |

**Can't install anything?** Use your browser instead. On this repo's GitHub page, choose **Code → Codespaces → Create**.
You need a GitHub account, and the free plan has a monthly limit. Skip to step 3, and use the Mac · Linux commands.

## 2. Check it

Open a **new** terminal. On Windows, use PowerShell.

| Mac · Linux | Windows |
|---|---|
| `git version` | `git version` |
| `python3 -V` | `python -V` |

**You should see:** a version number from each one. Python should be **3.11, 3.12 or 3.13**.

## 3. Get the course

In Codespaces, the course is already there. Skip the first two lines.

```bash
git clone https://github.com/Here2ServeU/python-for-ai-ml-systems
cd python-for-ai-ml-systems
```

Then check your computer:

| Mac · Linux | Windows |
|---|---|
| `python3 setup/doctor.py` | `python setup/doctor.py` |

**You should see:** `[OK]` on every line. A `[FIX]` line tells you what to do.

## 4. Start

Open **[Lesson 1.1: Python That Runs Anywhere](stage-1/lesson-1-1/README.md)**. You'll build your box there.

## Good to know

- **Run every command from the course folder**, `python-for-ai-ml-systems`.
- **`make` is a shortcut.** Windows doesn't have it, so every lesson also shows the `python` command.
- **Stuck for 15 minutes?** Read the last line of the error, then the "Stuck?" table in your lesson.
- **Joining late?** `python course.py catch-up 2.2` copies the finished work from the lessons before 2.2.
  It goes in a new folder, so yours stays the same.
