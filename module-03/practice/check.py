import json, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.grader import report_score

subprocess.run([sys.executable, "module-03/stage-1-local/shelter_summary.py"], check=True)
card = json.loads(Path("model/card.json").read_text(encoding="utf-8"))
passed = 0
if Path("module-03/summary.md").exists(): passed += 1
if card.get("target_service") == "pet-service": passed += 1
if card.get("next_course") == "devops-for-ai-ml-systems": passed += 1
report_score("module-03", passed, 3)
