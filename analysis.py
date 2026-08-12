import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/student_data.csv")

# Show basic information
print("First 5 Students:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nAverage Marks:")
print(df["Final_Marks"].mean())

# Graph 1: Study Hours vs Final Marks
plt.scatter(df["Study_Hours"], df["Final_Marks"])
plt.xlabel("Study Hours")
plt.ylabel("Final Marks")
plt.title("Study Hours vs Final Marks")
plt.show()

# Graph 2: Attendance vs Final Marks
plt.scatter(df["Attendance"], df["Final_Marks"])
plt.xlabel("Attendance")
plt.ylabel("Final Marks")
plt.title("Attendance vs Final Marks")
plt.show()