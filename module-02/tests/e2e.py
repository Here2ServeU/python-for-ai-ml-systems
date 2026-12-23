import subprocess, sys
subprocess.run([sys.executable, "module-02/stage-1-local/adopt_model.py"], check=True)
print("Stage 2 e2e passed: module-02")
