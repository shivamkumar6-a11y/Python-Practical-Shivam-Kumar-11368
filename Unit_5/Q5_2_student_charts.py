# Name: <Shivam Kumar> | Roll No: <11368> | Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "CS"]

rng = np.random.default_rng(7)
df = pd.DataFrame(rng.integers(35, 100, size=(24, 5)), columns=SUBJECTS)
df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, 25)])

df["Total"] = df[SUBJECTS].sum(axis=1)
df["Percentage"] = df["Total"] / (len(SUBJECTS) * 100) * 100
df["Grade"] = pd.cut(df["Percentage"], bins=[0, 40, 50, 65, 80, 101],
                     labels=["F", "D", "C", "B", "A"], right=False)

averages = df[SUBJECTS].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).fillna(0).astype(int)
print(df.head(), "\n\nSubject averages:\n", averages.round(2), "\n\nGrades:\n", grade_counts)

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
colors = ["#4c72b0", "#dd8452", "#55a868", "#c44e52", "#8172b3"]
bars = ax.bar(SUBJECTS, averages, color=colors, label="Average marks")
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8, f"{b.get_height():.1f}",
            ha="center", fontweight="bold")
ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Average Marks", ylim=(0, 100))
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend()
fig.savefig(os.path.join(BASE, "bar_chart.png"), dpi=300, bbox_inches="tight")
plt.close(fig)

# (b) Pie chart with exploded top slice
nonzero = grade_counts[grade_counts > 0]
explode = [0.1 if g == nonzero.idxmax() else 0 for g in nonzero.index]
fig, ax = plt.subplots(figsize=(6, 6))
ax.pie(nonzero, labels=nonzero.index, autopct="%1.1f%%", explode=explode, shadow=True, startangle=90)
ax.set_title("Grade Distribution")
ax.legend(title="Grade", loc="upper left", bbox_to_anchor=(1, 1))
fig.savefig(os.path.join(BASE, "pie_chart.png"), dpi=300, bbox_inches="tight")
plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#4c72b0", edgecolor="black", label="Students")
ax.set(title="Distribution of Overall Percentages", xlabel="Percentage", ylabel="Number of Students")
ax.grid(True, linestyle="--", alpha=0.6)
ax.legend()
fig.savefig(os.path.join(BASE, "histogram.png"), dpi=300, bbox_inches="tight")
plt.close(fig)

print("\nSaved bar_chart.png, pie_chart.png, histogram.png")
