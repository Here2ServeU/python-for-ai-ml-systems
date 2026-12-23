import subprocess, sys
subprocess.run([sys.executable, "module-03/stage-1-local/shelter_summary.py"], check=True)
print("Stage 2 e2e passed: module-03")
