
import random
import time
import csv
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

file_path = DATA_DIR / "grid_data.csv"

print("\n⚡ GRID GUARD AI - IoT SENSOR SIMULATOR")
print("---------------------------------------")
print("1. NORMAL MODE")
print("2. FAULT MODE")

choice = input("Select mode (1 or 2): ").strip()

if choice not in ["1", "2"]:
    print("Invalid choice!")
    raise SystemExit

mode = "NORMAL" if choice == "1" else "FAULT"

print(f"\nStarting {mode} sensor simulation...\n")

file_exists = file_path.exists() and file_path.stat().st_size > 0

with open(file_path, "a", newline="") as file:
    writer = csv.writer(file)

    if not file_exists:
        writer.writerow([
            "timestamp", "voltage", "current",
            "power", "temperature", "frequency"
        ])

    for i in range(10):

        if mode == "NORMAL":
            voltage = round(random.uniform(220, 240), 2)
            current = round(random.uniform(5, 15), 2)
            temperature = round(random.uniform(25, 40), 2)
            frequency = round(random.uniform(49.8, 50.2), 2)

        else:
            voltage = round(random.uniform(280, 300), 2)
            current = round(random.uniform(25, 35), 2)
            temperature = round(random.uniform(70, 90), 2)
            frequency = round(random.uniform(53, 56), 2)

        power = round(voltage * current, 2)

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        writer.writerow([
            timestamp, voltage, current,
            power, temperature, frequency
        ])

        file.flush()

        print(
            f"{timestamp} | {mode} | "
            f"Voltage: {voltage} V | "
            f"Current: {current} A | "
            f"Power: {power} W | "
            f"Temperature: {temperature} C | "
            f"Frequency: {frequency} Hz"
        )

        time.sleep(2)

print("\nSensor simulation completed!")
