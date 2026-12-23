# Lesson 1.1: Python That Runs Anywhere

**Stage 1: Foundations & Reproducible Python** · 25 minutes · free, on your own computer

> **Core idea:** Same inputs, same model. Box it, pin it, rebuild it.

**Before you start:** do [START-HERE.md](../../START-HERE.md). It has the setup video and downloads the course.
You don't need to know Python yet. You'll run a small script here, and write your own in Lesson 1.2.

## The story

On Friday at 5 p.m., the code works on your laptop.
On Monday at 9 a.m., a teammate runs the same code and gets `ModuleNotFoundError`.
Nobody changed the code. **So what broke?**

## The three steps

| Step | What you do |
|---|---|
| **1. Box it** | Make a private `.venv` |
| **2. Pin it** | Save exact versions in `requirements.txt` |
| **3. Rebuild it** | Make the same box again with one command |

## New words

| Word | Plain words |
|---|---|
| **Package** | Code someone else wrote that you can use |
| **Virtual environment** | A private box for one project's tools. Ours is a folder named `.venv` |
| **Pin** | Lock an exact version |

## Your 25 minutes

| Section | Time |
|---|:-:|
| 1. Friday vs. Monday | 4 min |
| 2. Box It | 5 min |
| 3. Pin It | 4 min |
| 4. Rebuild It | 4 min |
| 5. Lab and checkpoint | 8 min |

---

## 1. Friday vs. Monday (4 min)

Be the teammate. Run Friday's script on a computer that has never seen this project.

**Guess first:** will it work?

| Mac · Linux | Windows |
|---|---|
| `python3 stage-1/lesson-1-1/demo/friday.py` | `python stage-1/lesson-1-1/demo/friday.py` |

**You should see** a few lines that end with this one:

```text
ModuleNotFoundError: No module named 'pandas'
```

*(You see two lines about pets instead? Then pandas is already on your computer, outside any box. Keep going.)*

**What it means:** the script needs a package called pandas. This Python doesn't have it.

**So what broke?** The setup, not the code. There were two causes:

- **Shared tools.** Every project used the same pile of packages. One change touched them all.
- **No versions.** Nobody wrote down which packages the project needs.

## 2. Box It (5 min)

A virtual environment is a private box. What you install inside it stays inside it.

**Try it.** Make the box, then turn it on:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `python3 -m venv .venv` | `python -m venv .venv` |
| `source .venv/bin/activate` | `.venv\Scripts\Activate.ps1` |

**You should see:** your prompt now starts with `(.venv)`. You're inside the box.

> **From now on, type `python` on every computer.** Inside the box, `python` works on Mac, Linux and Windows.

**Check which Python is running:**

```bash
python -c "import sys; print(sys.prefix)"
```

**You should see:** a path that ends in `.venv`. That's the box's own Python.

**Why it works:** turning on the box tells your terminal to look inside `.venv` first.

## 3. Pin It (4 min)

**Try it.** Install one package. The two equals signs ask for one exact version:

```bash
python -m pip install pandas==3.0.5
python -m pip freeze
```

**You should see:** a short list, with this line in it. The other lines are tools that pandas needs.

```text
pandas==3.0.5
```

`pip freeze` lists every package in the box, with its version.

**Write it down.** In VS Code, make a new file: `my-work/requirements.txt`. Type one line in it, then save:

```text
pandas==3.0.5
```

That file is your **recipe card**. A dish tastes the same in every kitchen only if the card lists exact amounts.

## 4. Rebuild It (4 min)

The box isn't precious. The recipe card is. Prove it: throw the box away, and bring it back.

**Guess first:** what will you lose?

| Step | Mac · Linux | Windows (PowerShell) |
|---|---|---|
| Turn it off | `deactivate` | `deactivate` |
| Delete it | `rm -rf .venv` | `Remove-Item -Recurse -Force .venv` |
| Make it | `python3 -m venv .venv` | `python -m venv .venv` |
| Turn it on | `source .venv/bin/activate` | `.venv\Scripts\Activate.ps1` |

⚠️ Check that you typed `.venv` before you press Enter. That command deletes the folder you name.

Now the one command that fills the box again:

```bash
python -m pip install -r my-work/requirements.txt
python stage-1/lesson-1-1/demo/friday.py
```

**You should see**, after some download lines:

<!-- run: python stage-1/lesson-1-1/demo/friday.py -->
```text
pandas 3.0.5
pets on the list: 1000
```

**Why it works:** `-r` means "read the list". You lost nothing, because the card had everything.

---

## Break it, then fix it

1. Turn the box off: `deactivate`
2. Run the script again, the way you did in Section 1. Read the last line: `ModuleNotFoundError`.
3. Turn the box back on, with the "Turn it on" line above.
4. Run `python stage-1/lesson-1-1/demo/friday.py`. It works.

Remember this one. When Python can't find a module, first look for `(.venv)` in your prompt.

## Lab (8 min)

The course has its own recipe card: [requirements.txt](../../requirements.txt). It lists nine pinned packages.
Rebuild your box from that one. Do it from memory first, then check Section 4.

- [ ] Turn off the box and delete it.
- [ ] Make a new `.venv` and turn it on.
- [ ] Run `python -m pip install -r requirements.txt`. It can take a few minutes.
- [ ] Keep `my-work/requirements.txt` with your own pandas line.

## Checkpoint

Run the course's own check inside your rebuilt box:

| Mac · Linux | Windows, or no `make` |
|---|---|
| `make check` | `python course.py check` |

**You should see**, after 1 to 3 minutes, on the last line:

```text
GREEN: the course works in this box.
```

Then score your own work: `make my-check LESSON=1.1`, or `python course.py my-check 1.1`

```text
Lesson 1.1 - Python That Runs Anywhere
  Score: 3 / 3
```

## Stuck?

| You see | Do this |
|---|---|
| `running scripts is disabled on this system` | In PowerShell, once: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. Then turn the box on again |
| `ensurepip is not available` | On Ubuntu: `sudo apt install python3-venv`. Then make the box again |
| `No such file or directory` | You're in the wrong folder. Run `cd python-for-ai-ml-systems` |
| `No matching distribution found` | Your Python is too old or too new for the pinned tools. Use 3.11, 3.12 or 3.13 |

## Self-check

Answer from memory, then open the answers.

1. What goes in Git: `.venv` or `requirements.txt`?
2. Why write `==` and a version number?

<details><summary>Answers</summary>

1. `requirements.txt`. Anyone can rebuild the box from it.
2. So everyone gets the same version.
</details>

## Teach it back

Explain the core idea to someone in 60 seconds. Use one real example, and one command from the lab.
Learning with a friend? Let them type, and ask: "What would you lose if you deleted this folder?"

## Your win

**Your project now runs on any computer.**
Next: write your first lines of Python. Go to **[Lesson 1.2: Playground & Setup](../lesson-1-2/README.md)**.

---

📚 Part of **Python for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
