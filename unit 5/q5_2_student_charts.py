# Name: Rohit Pal
# Roll No: RU-25-11204
# Unit: 5
# Question: 5.2

"""Multi-Chart Student Performance Report"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")            # remove this line if you want plt.show() windows
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
df = pd.DataFrame(rng.integers(30, 100, size=(24, 5)), columns=subjects)
df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, 25)])

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100
df["Grade"] = pd.cut(df["Percentage"], bins=[0, 40, 50, 60, 75, 100.01],
                     labels=["F", "D", "C", "B", "A"], right=False)
avgs = df[subjects].mean()
grade_counts = df["Grade"].value_counts()
grade_counts = grade_counts[grade_counts > 0]
print(df.head(), "\n\nSubject averages:\n", avgs.round(2), "\n\nGrades:\n", grade_counts)

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
colors = plt.cm.viridis(np.linspace(0.2, 0.9, len(subjects)))
bars = ax.bar(subjects, avgs, color=colors, label="Average marks")
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8, f"{b.get_height():.1f}", ha="center", fontweight="bold")
ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Average Marks", ylim=(0, 100))
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.savefig("bar_chart.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# (b) Pie chart
fig, ax = plt.subplots(figsize=(7, 7))
explode = [0.12 if g == grade_counts.idxmax() else 0 for g in grade_counts.index]
ax.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%", explode=explode,
       shadow=True, startangle=90, colors=plt.cm.Set2.colors)
ax.set_title("Grade Distribution")
ax.legend(title="Grade", loc="upper left", bbox_to_anchor=(1, 1))
fig.savefig("pie_chart.png", dpi=300, bbox_inches="tight")
plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#3498db", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set(title="Distribution of Overall Percentage", xlabel="Percentage", ylabel="Number of Students")
ax.grid(alpha=0.4)
ax.legend()
fig.savefig("histogram.png", dpi=300, bbox_inches="tight")
plt.close(fig)
print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")
