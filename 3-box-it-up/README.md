# Step 3: Box it up

**You are here: Step 3 of 7** · 20 minutes · turn on your box first

> **Big idea:** Box it, pin it, rebuild it. Then it runs anywhere.

**At the end of this step,** you can delete all your tools, and bring back the exact same ones with one command.

## The story

Your grandma's cake is perfect. You ask for the recipe, and she says, "Some flour, a bit of sugar."
You bake it at home, and it's a brick. **What was missing?**

Code has the same problem. It works on your computer on Friday. On Monday, a friend runs it, and it stops.
Nobody changed the code. But your friend has different tools, or none.

## New words

| Word | Plain words |
|---|---|
| **Package** | Code someone else wrote that you can use |
| **Virtual environment** | A private box for one project's tools. Ours is the folder `.venv` |
| **Pin** | Lock an exact version |

---

## 1. Look at your box (4 min)

You made a box in Step 1. Ask Python where it lives:

```bash
python -c "import sys; print(sys.prefix)"
```

**You should see** a path that ends in `.venv`. That's your project's own Python, with its own tools.

Another project can have its own box, with different tools. They never get in each other's way.

## 2. Read the recipe card (3 min)

Grandma's card needs exact amounts. So does yours. Open `requirements.txt`, and find this line:

```text
pandas==3.0.5
```

It says: get the package called pandas, and get **exactly** version 3.0.5. The two equals signs are the pin.
Without them, your friend might get a newer version, and a different result.

## 3. Write your own card (4 min)

See every package in your box, with its version:

```bash
python -m pip freeze
```

**You should see** a long list. Find `pandas==3.0.5` in it.

Now make a new file, `my-work/requirements.txt`. Type that one line in it, and save.
That's how every Python project starts its recipe card.

## 4. Throw the box away, and bring it back (7 min)

The box isn't precious. The card is. Let's prove it.

**Guess first:** what will you lose?

| | Mac · Linux | Windows |
|---|---|---|
| **1. Turn it off** | `deactivate` | `deactivate` |
| **2. Delete it** | `rm -rf .venv` | `Remove-Item -Recurse -Force .venv` |
| **3. Make a new one** | `python3 -m venv .venv` | `python -m venv .venv` |
| **4. Turn it on** | `source .venv/bin/activate` | `.venv\Scripts\Activate.ps1` |

⚠️ **Before you press Enter on line 2,** check that you typed `.venv`. It deletes the folder you name.

Now one command fills it again. This needs the internet, and can take a few minutes:

```bash
python -m pip install -r requirements.txt
```

Open the app from Step 1, to see that everything is back:

```bash
python course.py demo
```

You lost nothing. **That's the answer to the story:** grandma's card was missing exact amounts. Yours has them.

## Check your work (2 min)

```bash
python course.py my-check 3
```

**You should see:**

```text
Step 3 - Box it up
  Score: 3 / 3
```

## Good to know: what stays out of Git

**Git** keeps a history of your project, and GitHub shows it to the world. So two things never go in:

| Keep it out | Why |
|---|---|
| `.venv` | It's big, and anyone can rebuild it from your card |
| `.env` | It's where projects keep secret keys. This course needs none, but later ones do |

The file `.gitignore` lists what Git should skip. Try it. Make a pretend `.env`, then ask Git what it sees:

```bash
cp .env.example .env
git status
```

**You should see** `nothing to commit, working tree clean`. Git doesn't even mention `.env`. Your secret would be safe.

## Stuck?

| You see | Do this |
|---|---|
| `ModuleNotFoundError: No module named 'pandas'` | Your box is off, or empty. Turn it on, then run the install command |
| `No matching distribution found` | Your Python is too old or too new. Use 3.11, 3.12 or 3.13 |
| `Permission denied` when you delete `.venv` on Windows | Something is still using the box. Close VS Code's terminals, open a new one, and try again |

**Quick question:** what do you send a friend, `.venv` or `requirements.txt`?

<details><summary>Answer</summary>

`requirements.txt`. They can rebuild the box from it.
</details>

## Your win

**Your project runs on any computer.** Next time you hear "but it works on MY computer", you know the fix.

### Next 👉 [Step 4: Clean the list](../4-clean-the-list/README.md)

Your tools are ready. Now for real data: 1,000 pets, and some are missing details.

---

📚 Part of **Python for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
