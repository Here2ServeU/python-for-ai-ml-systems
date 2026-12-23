import json, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.grader import report_score

subprocess.run([sys.executable, "data/make_pets.py"], check=True)
subprocess.run([sys.executable, "module-01/stage-1-local/shelter_report.py"], check=True)
report = json.loads(Path("module-01/report.json").read_text(encoding="utf-8"))
passed = 0
if report.get("total_rows") == 1000: passed += 1
if report.get("blank_ages") == 27: passed += 1
if report.get("valid_ages") == 973: passed += 1
report_score("module-01", passed, 3)
