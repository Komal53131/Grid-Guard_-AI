import pandas as pd

file_path = "data/grid_data.csv"

df = pd.read_csv(file_path)

print("\n--- GridGuard AI Data ---")
print(df.head())

print("\n--- Dataset Information ---")
print(df.info())

print("\n--- Statistical Analysis ---")
print(df.describe())

print("\n--- Average Values ---")
print("Average Voltage:", round(df["voltage"].mean(), 2), "V")
print("Average Current:", round(df["current"].mean(), 2), "A")
print("Average Power:", round(df["power"].mean(), 2), "W")
print("Average Temperature:", round(df["temperature"].mean(), 2), "°C")
print("Average Frequency:", round(df["frequency"].mean(), 2), "Hz")