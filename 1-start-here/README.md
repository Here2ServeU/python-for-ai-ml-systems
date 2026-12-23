# Step 1: See your app work

**You are here: Step 1 of 7** · 15 minutes, plus setup · free

> **Big idea:** See where you're going first.

![The finished Pet Shelter Helper app](finished-app.png)

**At the end of this step,** this app is open on your computer, with your name on it.
You don't need to understand the code yet. Today you see where you're going.

## The story

Happy Paws Shelter has 1,000 pets. Some find a home fast. Others wait a long time.
The team wants to know who may wait, so they can help those pets first. **You're going to build the helper.**

## Setup: do this once

### A. Install three tools

Watch one video and type along. It installs Git, Python and VS Code.

**[Mac video](https://www.youtube.com/watch?v=8ZIiXg4XOY0)** · **[Windows video](https://www.youtube.com/watch?v=f091sbQSv7I)**

<details><summary>Can't install anything? Use your browser</summary>

1. Sign in to GitHub. It's free, with a monthly limit on this feature.
2. On this course's GitHub page, choose **Code → Codespaces → Create codespace**.
3. The course is already there. Skip to part C, and use the Mac · Linux commands.
</details>

### B. Get the course

Open a **new** terminal. That's the window where you type commands. On Windows, use PowerShell.
Type these one at a time, and press Enter after each:

```bash
git clone https://github.com/Here2ServeU/python-for-ai-ml-systems
cd python-for-ai-ml-systems
```

You're now in the **course folder**. Run every command in this course from here.

Check your computer:

| Mac · Linux | Windows |
|---|---|
| `python3 course.py doctor` | `python course.py doctor` |

**You should see** three `[OK]` lines, then `All set.` If a line says `[FIX]`, it tells you what to do.

### C. Make your box

Your app needs a few tools. You'll keep them in a private box, so they don't mix with anything else.
Just follow along for now. Step 3 explains how it works.

**Windows only, one time:** first run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, and answer `Y` if it asks.
It lets PowerShell turn the box on.

| | Mac · Linux | Windows |
|---|---|---|
| **Make the box** | `python3 -m venv .venv` | `python -m venv .venv` |
| **Turn it on** | `source .venv/bin/activate` | `.venv\Scripts\Activate.ps1` |

**You should see** `(.venv)` at the start of the line. The box is on.

Now fill it. This can take a few minutes:

```bash
python -m pip install -r requirements.txt
```

**Setup is done.** From now on, `python` works on every computer.

---

## 1. Open the app (8 min)

```bash
python course.py demo
```

Type your first name when it asks. Then your browser opens.

**You should see** the Pet Shelter Helper, with your name at the bottom.

*(No browser window? Copy the address from the terminal, like `http://127.0.0.1:8000`, into your browser.)*

**Now play with it:**

1. Luna is a baby cat. Click **Ask the helper**. What are her chances?
2. Try a large dog who is 9, and not house-trained. **Guess first:** higher or lower than Luna?
3. Try a pet you know.

Luna gets **84%**. The older dog gets **3%**. That's a real model, and by Step 6 you'll know how it works.

**To close the app,** go back to the terminal and press **Ctrl + C**.

## 2. Turn the box off and on (5 min)

You'll do this every time you come back, so try it once now. Turn the box off:

```bash
deactivate
```

Now turn it on again, with the **Turn it on** command from part C. Look for `(.venv)`.

**Remember this one thing.** New terminal? Go to the course folder, and turn the box on.
If you forget, Python says a tool is missing, often with the word `ModuleNotFoundError`. Nothing is broken. The box is just off.

## Check your work (2 min)

```bash
python course.py my-check 1
```

**You should see:**

```text
Step 1 - See your app work
  Score: 3 / 3
```

## Stuck?

| You see | Do this |
|---|---|
| `running scripts is disabled on this system` | Do the "Windows only" line in part C |
| `Your box is off` | Turn on `.venv` |
| `No such file or directory`, or `can't open file` | You're in the wrong folder. Run `cd python-for-ai-ml-systems` |
| `ensurepip is not available` | On Ubuntu, run `sudo apt install python3-venv`. Then make the box again |
| `No matching distribution found` | Your Python is too old or too new. Use 3.11, 3.12 or 3.13 |

## Your win

**You ran a real AI app on your own computer.** Show someone, and tell them: "I'm building my own."

### Next 👉 [Step 2: Learn Python basics](../2-python-basics/README.md)

You'll write your first line of Python in the next five minutes. Already know some? Step 2 has a 2-minute check
that lets you skip ahead.

---

📚 Part of **Python for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
