
from pathlib import Path
import subprocess
import sys

BASE_DIR = Path(__file__).resolve().parent

print("\n======================================")
print("          GRIDGUARD AI SYSTEM")
print("======================================")
print("AI + ML + IoT + Data Science + Cyber Security")

modules = [
    ("IoT Sensor Simulator", "iot/Sensor_Simulator.py"),
    ("Data Science Analysis", "data_science/Analysis.py"),
    ("AI/ML Prediction", "AI_ML/predict.py"),
    ("Cyber Security", "Cybersecurity/security_check.py")
]
for name, file_name in modules:

    file_path = BASE_DIR / file_name

    print(f"\n\n========== {name} ==========")

    if not file_path.exists():
        print("File not found:", file_path)
        continue

    result = subprocess.run(
        [sys.executable, str(file_path)],
        cwd=BASE_DIR
    )

    if result.returncode == 0:
        print(name, "Completed Successfully")
    else:
        print(name, "Execution Failed")

print("\n======================================")
print("     GRIDGUARD AI EXECUTION FINISHED")
print("======================================")

input("\nPress Enter to Exit...")
