
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 1. Create Dataset
data = {
    "Name": ["Arun", "Priya", "Ravi", "Anu", "Kumar"],
    "Subject": ["Python", "Java", "Python", "Java", "Python"],
    "Marks": [85, 90, 75, 95, 80],
    "Age": [20, 21, 19, 22, 20]
}

df = pd.DataFrame(data)

# 2. Save Dataset
df.to_csv("student_data.csv", index=False)

# 3. Load Dataset
df = pd.read_csv("student_data.csv")

# 4. Data Cleaning
df = df.drop_duplicates()
df["Marks"] = df["Marks"].fillna(0)

# 5. Data Analysis
print("\nSTUDENT DATA ANALYSIS")
print("----------------------")
print("Total Students:", len(df))
print("Average Marks:", df["Marks"].mean())
print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())

top_student = df.loc[df["Marks"].idxmax(), "Name"]
print("Top Student:", top_student)

# 6. Data Visualization
plt.bar(df["Name"], df["Marks"])
plt.title("Student Marks Analysis")
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.savefig("student_chart.png")
plt.show()

# 7. Generate Report
report = f"""
STUDENT DATA ANALYSIS REPORT
----------------------------
Total Students: {len(df)}
Average Marks: {df['Marks'].mean()}
Highest Marks: {df['Marks'].max()}
Lowest Marks: {df['Marks'].min()}
Top Student: {top_student}
"""

with open("student_report.txt", "w") as file:
    file.write(report)

print("\nReport generated successfully!")
