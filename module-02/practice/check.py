import json, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.grader import report_score

subprocess.run([sys.executable, "data/make_pets.py"], check=True)
subprocess.run([sys.executable, "module-02/stage-1-local/adopt_model.py"], check=True)
metrics = json.loads(Path("module-02/metrics.json").read_text(encoding="utf-8"))
passed = 0
if metrics.get("seed") == 42: passed += 1
if metrics.get("metric") == "f1": passed += 1
if metrics.get("f1_score", 0) >= 0.8: passed += 1
report_score("module-02", passed, 3)
