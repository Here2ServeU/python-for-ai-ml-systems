# Lesson 6: Pack It and Prove It

15 minutes · free, on your own computer

> **Core idea:** Box it, pin it, rebuild it.

**Before you start:** look for `(.venv)` at the start of your prompt. Not there? [Turn on your box](../START-HERE.md#turn-on-your-box).
**Remember this?** What does the code 422 mean? *(The order breaks a rule, so it's refused.)*
Every command works on Mac and Windows, typed exactly as written, from the course folder.

## The story

On Friday at 5 p.m., the code works on your laptop.
On Monday at 9 a.m., a teammate runs the same code and gets an error. Nobody changed the code. **So what broke?**

**Your station:** the last one. You **pack it**, so the whole line runs anywhere.

```text
write a card -> sort the cards -> read the list -> guess + check the meter -> open the counter -> [PACK IT]
```

## Your 15 minutes

| Section | Time |
|---|:-:|
| 1. Look Inside Your Box | 2 min |
| 2. Pin It | 2 min |
| 3. Rebuild It | 4 min |
| 4. Hide the Keys | 1 min |
| 5. Break it, then fix it | 2 min |
| 6. Lab, checkpoint and ready | 4 min |

---

## 1. Look Inside Your Box (2 min)

You made a box in START-HERE. Now you'll see what it does. It's a folder named `.venv`, and it holds this project's
tools, kept apart from every other project's.

**Guess first:** which folder is your Python running from?

```bash
python -c "import sys; print(sys.prefix)"
```

**You should see** a path that ends in `.venv`. That's the box's own Python.

## New words

| Word | Plain words |
|---|---|
| **venv** | A private box for one project's tools. Its full name is virtual environment |
| **Package** | A tool someone else wrote, like pandas |
| **Pin** | Lock an exact version, like `pandas==3.0.5` |

## 2. Pin It (2 min)

Tools change. If your teammate gets a newer pandas, the same code can act differently. So write down exact versions.

Open [requirements.txt](../requirements.txt), in the course folder. It's the **recipe card** for your box.
The two equals signs mean "this version, and no other".

**Guess first:** will your box have more tools than the card lists?

```bash
python -m pip freeze
```

**You should see** a list of every package in your box, with its version. This is one of the lines:

```text
pandas==3.0.5
```

It's longer than the card, because each tool brings the smaller tools it needs.

## 3. Rebuild It (4 min)

The box isn't precious. The recipe card is. Prove it: throw the box away, and bring it back.

**Guess first:** what will you lose?

| Step | Mac · Linux | Windows (PowerShell) |
|---|---|---|
| Turn it off | `deactivate` | `deactivate` |
| Delete it | `rm -rf .venv` | `Remove-Item -Recurse -Force .venv` |
| Make it | `python3 -m venv .venv` | `python -m venv .venv` |
| Turn it on | `source .venv/bin/activate` | `.venv\Scripts\Activate.ps1` |

⚠️ Check that you typed `.venv` before you press Enter. The delete command removes the folder you name.
Did you need a special command to make your box in START-HERE, like `python3.13`? Use that one again.

Now one command fills the box:

```bash
python -m pip install -r requirements.txt
```

It takes about a minute, or longer on slow internet. Read Section 4 while it works. Then run Friday's script:

```bash
python lesson-06-pack-it-and-prove-it/demo/friday.py
```

**You should see:**

<!-- run: python lesson-06-pack-it-and-prove-it/demo/friday.py -->
```text
pandas 3.0.5
pets on the list: 1000
```

You lost nothing, because the card had everything.

## 4. Hide the Keys (1 min)

**The rule: keys live in environment variables, never in code, and never in Git.**

A key is a password for a program. An environment variable is a labeled box that lives on your computer, outside your code.
This course needs no keys. Look at [.env.example](../.env.example) to see how the next courses list them, with no real key inside.

---

## Break it, then fix it

Now be the teammate on Monday.

1. Turn your box off: `deactivate`
2. Run Friday's script with the computer's own Python:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `python3 lesson-06-pack-it-and-prove-it/demo/friday.py` | `python lesson-06-pack-it-and-prove-it/demo/friday.py` |

**You should see** an error that ends with this line:

```text
ModuleNotFoundError: No module named 'pandas'
```

So what broke on Monday? The setup, not the code. The tools were in Friday's box, and Monday had no box.

3. Fix it. Turn your box back on, with the "Turn it on" line in Section 3.

When Python can't find a module, look for `(.venv)` in your prompt first.

*(No error? Then pandas is already on your computer, outside the box. The lesson is the same.)*

## Lab (4 min)

Your own files need six tools. Write **their** recipe card.

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `cp lesson-06-pack-it-and-prove-it/practice/requirements.txt my-work/` | `Copy-Item lesson-06-pack-it-and-prove-it/practice/requirements.txt my-work/` |

- [ ] Run `python -m pip freeze`. Find the version of each of the six tools.
- [ ] Open `my-work/requirements.txt`. Replace each `____` with that version.
- [ ] Try your card: `python -m pip install -r my-work/requirements.txt`

**You should see** `Requirement already satisfied` for each tool. That means your card matches your box.

## Checkpoint

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py my-check 6` | `make my-check LESSON=6` |

**You should see:**

```text
Lesson 6 - Pack It and Prove It
  Score: 3 / 3
```

**Now the finish line for the whole course.** This runs all your work again, inside the box you rebuilt:

| Mac and Windows | Shortcut, if you have `make` |
|---|---|
| `python course.py ready` | `make ready` |

**You should see**, after up to a minute:

```text
Ready for DevOps for AI/ML Systems?

  [OK]   1  store facts in boxes and print them
  [OK]   2  make choices, and repeat with a loop
  [OK]   3  clean data and report it
  [OK]   4  judge two models fairly, and price a call
  [OK]   5  serve a model with FastAPI and tests
  [OK]   6  rebuild a box with exact versions

GREEN: you're ready for DevOps for AI/ML Systems.
```

A `[TODO]` line tells you which lesson to finish.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `running scripts is disabled on this system` | Windows blocks scripts at first | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then turn the box on again |
| `No module named 'pandas'` | Your box is off, or empty | Turn it on, then run `python -m pip install -r requirements.txt` |
| `No matching distribution found` | A version has a typo, or your Python is too new or too old | Check the card first. Then see [Wrong Python version?](../START-HERE.md#wrong-python-version) |
| `Invalid requirement: 'pandas==____'` | A gap is still there | Replace the `____` with a version |
| Windows can't delete `.venv` | Something is still using it | Close your other terminals, then try again |

## Self-check

1. What goes in Git: `.venv` or `requirements.txt`?
2. Where do keys live?

<details><summary>Answers</summary>

1. `requirements.txt`. Anyone can rebuild the box from it.
2. In environment variables. Never in code, and never in Git.
</details>

## Teach it back

Say it to someone in one sentence, in your own words. Start with: "Box it, pin it, rebuild it..."

## Your win

**You finished. Your helper reads, guesses, answers, and runs on any computer.**

One thing is still missing. The app trains the model again each time it starts, because the model is never saved.
That's where the next course begins: **[DevOps for AI/ML Systems](https://github.com/Here2ServeU/devops-for-ai-ml-systems)**.
You'll save this model, test it, and pack it so it runs anywhere.

---

📚 Part of **Python for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
