# Name: Krish Poddar | Roll No: RU-25-10698 | Unit: 5 | Question: 5.2
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(42)
subjects = ["Python", "Java", "Maths", "DSA", "AI"]
marks = rng.integers(30, 100, size=(25, 5))
df = pd.DataFrame(marks, columns=subjects)
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)
df["Grade"] = pd.cut(df["Percentage"], bins=[0,40,60,75,90,100],
                     labels=["F","D","C","B","A"], include_lowest=True)

subject_averages = df[subjects].mean()
grade_distribution = df["Grade"].value_counts().sort_index()

# 1. Bar chart: average marks by subject
plt.figure(figsize=(8, 5))
bars = plt.bar(subject_averages.index, subject_averages.values, label="Subject average")
plt.bar_label(bars, fmt="%.1f")
plt.title("Average Marks per Subject")
plt.ylabel("Average Marks")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("subject_averages.png", dpi=300)

# 2. Pie chart: grade distribution, with top slice exploded
plt.figure(figsize=(7, 7))
counts = grade_distribution[grade_distribution > 0]
explode = [0.1 if value == counts.max() else 0 for value in counts.values]
plt.pie(counts.values, labels=counts.index, autopct="%1.1f%%", explode=explode)
plt.title("Student Grade Distribution")
plt.legend()
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)

# 3. Histogram: percentage distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
plt.title("Overall Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)

df.to_csv("student_marks.csv", index=False)
print(df)
print("\nSubject averages:\n", subject_averages)
print("\nGrade distribution:\n", grade_distribution)
print("\nSaved subject_averages.png, grade_distribution.png, percentage_histogram.png")
