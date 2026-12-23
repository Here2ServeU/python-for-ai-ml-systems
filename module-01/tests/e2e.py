import subprocess, sys
subprocess.run([sys.executable, "module-01/stage-1-local/shelter_report.py"], check=True)
print("Stage 2 e2e passed: module-01")
