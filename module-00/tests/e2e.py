import subprocess, sys
subprocess.run([sys.executable, "module-00/stage-1-local/pet_cards.py"], check=True)
print("Stage 2 e2e passed: module-00")
