import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lab.grader import report_score

import importlib.util
spec = importlib.util.spec_from_file_location("pet_cards", "module-00/stage-1-local/pet_cards.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

passed = 0
if "vaccinated" in mod.describe_pet({"name": "Milo", "species": "dog", "age": 2, "vaccinated": True}):
    passed += 1
if "needs shots" in mod.describe_pet({"name": "Luna", "species": "cat", "age": 4, "vaccinated": False}):
    passed += 1
if "Milo" in mod.describe_pet({"name": "Milo", "species": "dog", "age": 2, "vaccinated": True}):
    passed += 1
report_score("module-00", passed, 3)
