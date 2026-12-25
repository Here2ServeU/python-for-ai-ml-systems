# Start here

You do this once. It costs nothing, and it's **not part of the 120 lesson minutes**.
Plan about 15 minutes, plus the video. Go slowly. You can't break your computer with anything on this page.

## 1. Watch one video

It shows how to install Git, Python and VS Code. Watch only the video for your computer. Pause when you need to, and type along.

| Your computer | Video |
|---|---|
| **Mac** | [Install Git, Python and VS Code on a Mac](https://www.youtube.com/watch?v=8ZIiXg4XOY0) <!-- TODO: swap in Emmanuel's own T2S Mac video --> |
| **Windows** | [Install Git, Python and VS Code on Windows](https://www.youtube.com/watch?v=f091sbQSv7I) <!-- TODO: swap in Emmanuel's own T2S Windows video --> |

⚠️ **Pick Python 3.13.** The big download button may offer a newer one, and this course's tools need 3.11, 3.12 or 3.13.
Get it from [python.org/downloads](https://www.python.org/downloads/): scroll down to the list, and choose a 3.13 version.
On Windows, tick **Add python.exe to PATH** on the first screen.

**Can't install anything?** Use your browser instead. On this repo's GitHub page, choose **Code → Codespaces → Create**.
You need a GitHub account, and the free plan has a monthly limit. Read step 2, skip step 3, and use the Mac · Linux commands.

## 2. The Terminal Bridge

**The terminal is how you talk to the computer by typing. The mouse points. The terminal speaks.**

*(Finished Course 1, Linux for AI/ML Systems? Skim this part.)*

### Open it

| Mac | Windows |
|---|---|
| Press **Cmd + Space**, type `Terminal`, press Enter | Press the **Windows** key, type `PowerShell`, press Enter |

### Four words

| Word | Plain words |
|---|---|
| **Folder** | A box |
| **File** | A paper in the box |
| **Command** | A sentence you type |
| **Prompt** | The computer asking "what next?" |

The prompt is the short text at the start of the line. On a Mac it ends in `%` or `$`. On Windows it ends in `>`.
Type after it, then press **Enter**. Nothing happens until you do.

### Five commands

Try each one, in this order. Before you press Enter, guess what it will say.

| What you want | Mac · Linux | Windows | You should see |
|---|---|---|---|
| Where am I? | `pwd` | `pwd` | The name of the folder you're in, like `/Users/rosa` or `C:\Users\rosa` |
| What is here? | `ls` | `dir` | A list of folders and files. `Downloads` is one of them |
| Walk into a box | `cd Downloads` | `cd Downloads` | No message. The prompt now says `Downloads` |
| Walk back out | `cd ..` | `cd ..` | No message. `Downloads` is gone from the prompt |
| Stop! | **Ctrl + C** | **Ctrl + C** | A fresh, empty prompt |

- `cd ..` has a **space** before the two dots.
- To try **Ctrl + C**, type `banana` and don't press Enter. Hold **Ctrl** and press **C**. It's Ctrl on a Mac too, not Cmd.
- **No message is good news.** The terminal speaks up when something is wrong.
- **Made a typo?** You'll see `command not found` or `not recognized`. Nothing broke. Type it again.

That's all the terminal you need for this course.

## 3. Check what you installed

Close the terminal, and open a **new** one. It only notices new programs when it starts.

| Mac · Linux | Windows |
|---|---|
| `git --version` | `git --version` |
| `python3 --version` | `python --version` |

**You should see:** a version number from each one. Python should say **3.11, 3.12 or 3.13**.
Something else? See [Wrong Python version?](#wrong-python-version) below.

*(On a Mac, the first `git` command may open a window that offers "command line developer tools". Click **Install**, wait
until it's done, and try again. It can take 10 minutes.)*

## 4. Get the course

In Codespaces, the course is already there. Skip to the doctor.

"Clone" means "download a copy". Type one line at a time:

```bash
git clone https://github.com/Here2ServeU/python-for-ai-ml-systems
cd python-for-ai-ml-systems
```

**You should see** a few lines that end in `done.` Then your prompt says `python-for-ai-ml-systems`.
That's **the course folder**. Run every command in this course from here.

Now the doctor checks your computer:

| Mac · Linux | Windows |
|---|---|
| `python3 setup/doctor.py` | `python setup/doctor.py` |

**You should see:** `[OK]` on every line. A `[FIX]` line tells you what to do.

## 5. Build your box

The course needs a few tools, like pandas and FastAPI. They go in a private **box**, a folder named `.venv`, so they
don't mix with anything else on your computer. Just type along for now. Lesson 6 explains it, and you'll rebuild it yourself.

**Make it.** You do this once:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `python3 -m venv .venv` | `python -m venv .venv` |

It takes a few seconds, and says nothing.

### Turn on your box

You do this **every time you open a new terminal**:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `source .venv/bin/activate` | `.venv\Scripts\Activate.ps1` |

**You should see:** your prompt now starts with `(.venv)`.

*(Windows says `running scripts is disabled`? Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, type `Y` if
it asks, and turn the box on again.)*

### Fill it

```bash
python -m pip install -r requirements.txt
```

**You should see** a lot of lines, for a minute or more. Wait for one that starts with `Successfully installed`.
A `notice` about a new pip is fine. Ignore it.

**From now on, type `python` on every computer**, Mac included. Inside the box, it always works.

## 6. Open the course in VS Code

1. Open VS Code. Choose **File → Open Folder**, and pick `python-for-ai-ml-systems`. It's in the folder `pwd` showed you first.
2. If it asks whether you trust the authors, choose **Yes**.
3. Choose **Terminal → New Terminal**. A terminal opens at the bottom, already in the course folder.
4. No `(.venv)` in the prompt? [Turn on your box](#turn-on-your-box).

You'll write in the top half, and run in the bottom half.

**You're ready.** Go to **[Lesson 1: Talk to the Computer](lesson-01-talk-to-the-computer/README.md)**.

## Stuck?

| You see | What it means | Do this |
|---|---|---|
| `command not found: python` (Mac) | Your box is off | [Turn on your box](#turn-on-your-box) |
| Windows opens the Microsoft Store | Windows can't find your Python | Run the Python installer again, and tick **Add python.exe to PATH**. Then open a new terminal |
| `git` is not recognized | Git isn't installed, or this terminal is old | Open a new terminal. Still there? Go back to the video |
| `destination path ... already exists` | You already downloaded it | Skip the clone line, and run `cd python-for-ai-ml-systems` |
| `No such file or directory: requirements.txt` | You're outside the course folder | Run `cd python-for-ai-ml-systems` |
| `ensurepip is not available` | Ubuntu Linux keeps one piece apart | Run `sudo apt install python3-venv`, then make the box again |

### Wrong Python version?

Is yours 3.14 or newer, or older than 3.11? Install 3.13 from [python.org/downloads](https://www.python.org/downloads/).
You can keep the other one. Open a new terminal, go to the course folder, and use this line to make your box:

| Mac · Linux | Windows (PowerShell) |
|---|---|
| `python3.13 -m venv .venv` | `py -3.13 -m venv .venv` |

Did you already make a box with the wrong one? Lesson 6, Section 3 shows how to delete it. Then turn on the new box and fill it.

## Keep three Pythons on one computer

**This part is optional.** You only need 3.13 for this course. Other projects may ask for 3.11 or 3.12.
You can keep all three, because each one has its own name.

### On a Mac

**1. Install all three** with Homebrew:

```bash
brew install python@3.11 python@3.12 python@3.13
```

If you see `command not found: brew`, use [python.org/downloads](https://www.python.org/downloads/) instead. Run the macOS
installer for one 3.11, one 3.12 and one 3.13 version. Some later 3.11 and 3.12 releases have no Mac installer, so choose
one whose page lists a **macOS installer**.

**2. Open a new terminal, and check them:**

```bash
python3.11 --version
python3.12 --version
python3.13 --version
```

**You should see:** each line shows its own number.

**3. Choose one when you build a box.** Go to your project's folder first. The version you type here is the one the box keeps:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python --version
```

**You should see:** `Python 3.13` and another number. For a project that needs 3.12, type `python3.12` in the first line instead.

### On Windows

**1. Install all three** in PowerShell, one line at a time:

```powershell
winget install -e --id Python.Python.3.11
winget install -e --id Python.Python.3.12
winget install -e --id Python.Python.3.13
```

If you see `winget is not recognized`, use [python.org/downloads](https://www.python.org/downloads/) instead. Run the Windows
installer for one 3.11, one 3.12 and one 3.13 version. Some later 3.11 and 3.12 releases have no Windows installer, so choose
one whose page lists a **Windows installer (64-bit)**.

**2. Open a new PowerShell, and check them.** On Windows, `py` picks the version for you:

```powershell
py -3.11 --version
py -3.12 --version
py -3.13 --version
```

**You should see:** each line shows its own number.

**3. Choose one when you build a box.** Go to your project's folder first. The version you type here is the one the box keeps:

```powershell
py -3.13 -m venv .venv
.venv\Scripts\Activate.ps1
python --version
```

**You should see:** `Python 3.13` and another number. For a project that needs 3.12, type `py -3.12` in the first line instead.
Does it say `running scripts is disabled`? See [Turn on your box](#turn-on-your-box).

### The simple rule

| Your box | Mac | Windows (PowerShell) |
|---|---|---|
| **Off** | Type the full name, like `python3.13`. Plain `python3` may open a different one, like 3.14 | Type `py` and the number, like `py -3.13`. Plain `python` may open a different one, like 3.14 |
| **On** | Type `python`. It uses the version you built the box with | Type `python`. It uses the version you built the box with |

### Did you build the box with the wrong one?

Is there already a `.venv` in this folder, made with 3.14? If your box is on, type `deactivate` first. Then delete it:

| Mac | Windows (PowerShell) |
|---|---|
| `rm -rf .venv` | `Remove-Item -Recurse -Force .venv` |

⚠️ Check that you typed `.venv` before you press Enter. The delete command removes the folder you name.

Build it again with step 3 above. When you see `(.venv)` in your prompt, fill it and check it:

```bash
python -m pip install -r requirements.txt
python setup/doctor.py
```

**You should see:** `[OK]` on every line from the doctor.

## Good to know

- **`make` is a shortcut.** Windows doesn't have it, so every lesson shows the `python` command first.
- **Stuck for 15 minutes?** Read the last line of the error, then the "Stuck?" table in your lesson.
- **Joining late?** `python course.py catch-up 4` copies the finished work from the lessons before 4.
  It goes in a new folder, so yours stays the same.
