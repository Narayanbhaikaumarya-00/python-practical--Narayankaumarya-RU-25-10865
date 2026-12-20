# Name: Piyush Kumar | Roll No: RU-25-10964 | Unit: 5 | Question: 5.2
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(1)
subjects = ["Math", "Physics", "CS", "English", "AI"]
df = pd.DataFrame(np.random.randint(35, 100, size=(20, 5)), columns=subjects)
df["Total"] = df[subjects].sum(axis=1)
df["Pct"] = df["Total"] / 5

def grade(p):
    if p >= 85: return "A"
    if p >= 70: return "B"
    if p >= 55: return "C"
    if p >= 40: return "D"
    return "F"

df["Grade"] = df["Pct"].apply(grade)

avgs = df[subjects].mean()
gc = df["Grade"].value_counts()

print("Student Data:\n", df)
print("\nSubject Averages:\n", avgs)
print("\nGrade Counts:\n", gc)

# 1. Bar Chart
plt.figure(figsize=(6, 4))
bars = plt.bar(subjects, avgs, color=["#4c72b0", "#55a868", "#c44e52", "#8172b2", "#ccb974"], label="Average Marks")
for b in bars:
    plt.text(b.get_x() + b.get_width() / 2, b.get_height() + 1, f"{b.get_height():.1f}", ha="center")
plt.title("Average Marks per Subject")
plt.ylabel("Average Marks")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("subject_averages.png", dpi=150)
plt.show()
plt.close()

# 2. Pie Chart
explode = [0.1 if i == 0 else 0 for i in range(len(gc))]
plt.figure(figsize=(5, 5))
plt.pie(gc, labels=gc.index, autopct="%1.1f%%", explode=explode, startangle=90)
plt.title("Grade Distribution")
plt.legend(gc.index, title="Grades", loc="best")
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=150)
plt.show()
plt.close()

# 3. Histogram
plt.figure(figsize=(6, 4))
plt.hist(df["Pct"], bins=6, color="#4c72b0", edgecolor="black", label="Students")
plt.title("Overall Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=150)
plt.show()
plt.close()
