import pandas as pd

# Load dataset
df = pd.read_csv("hospital_wait_times.csv")

# First look
print("First 5 rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nMissing values:")
print(df.isnull().sum())

# Basic summary
print("\nSummary statistics:")
print(df.describe())

# Average total wait time
print("\nAverage total wait time:")
print(df["total_wait_time_min"].mean())

# Average wait time by department
print("\nAverage wait time by department:")
print(df.groupby("department")["total_wait_time_min"].mean().sort_values(ascending=False))

# Average wait time by staffing level
print("\nAverage wait time by staffing level:")
print(df.groupby("staffing_level")["total_wait_time_min"].mean().sort_values(ascending=False))

# Average wait time by day of week
print("\nAverage wait time by day of week:")
print(df.groupby("day_of_week")["total_wait_time_min"].mean().sort_values(ascending=False))

import matplotlib.pyplot as plt

# Plot wait time by day
df.groupby("day_of_week")["total_wait_time_min"].mean().sort_values().plot(kind="bar")

plt.title("Average Wait Time by Day of Week")
plt.xlabel("Day")
plt.ylabel("Wait Time (minutes)")
plt.show()
