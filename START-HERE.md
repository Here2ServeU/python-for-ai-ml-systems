# Start Here: Set Up Your Computer (10 Minutes)

Before you write your first line of Python, watch the setup video for your computer. Follow along, pause when you need to, and type each step yourself.

## 1. Watch your setup video (Git, Python, and VS Code)
- **Mac:** [How To Install Git, Python and Visual Studio Code on Mac Computers](http://www.youtube.com/watch?v=8ZIiXg4XOY0) (16m 05s)
- **Windows:** [How to Install Git, Python and Visual Studio Code on Windows Computers](http://www.youtube.com/watch?v=f091sbQSv7I) (27m 57s)
- **Channel hub:** [youtube.com/@BuildWithEmmanuelN](https://www.youtube.com/@BuildWithEmmanuelN)

*(No-install option: Open this repo in **GitHub Codespaces** with a free GitHub account. Codespaces includes a free monthly limit.)*

## 2. Check that your tools are installed
| Mac · Linux · Git Bash | Windows · PowerShell |
| --- | --- |
| `python3 --version` | `py --version` |
| `git --version` | `git --version` |
| `code --version` | `code --version` |

**You should see:** a version number for each tool (`Python 3.11` or newer).

## 3. Turn on your safe box (`.venv`) and install packages
| Mac · Linux · Git Bash | Windows · PowerShell |
| --- | --- |
| `git clone https://github.com/Here2ServeU/python-for-ai-ml-systems` | `git clone https://github.com/Here2ServeU/python-for-ai-ml-systems` |
| `cd python-for-ai-ml-systems` | `cd python-for-ai-ml-systems` |
| `python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt` | `py -m venv .venv; .venv\Scripts\Activate.ps1; pip install -r requirements.txt` |
| `cp .env.example .env` | `Copy-Item .env.example .env` |

**You should see:** your prompt starts with `(.venv)`. Leave `OFFLINE=true` in `.env` so the core path stays free.

## 4. Build the sample data and check your machine
```bash
python3 data/make_pets.py && python3 data/make_data.py
bash setup/doctor.sh
```
*(On Windows PowerShell, use `py` instead of `python3`.)*

When every line says `[OK]`, open **[Module 00](module-00/README.md)**.
