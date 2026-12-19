# Name: YOUR NAME
# Roll Number: YOUR ROLL NUMBER
# Unit: 5 | Question: 5.2
# Student performance report using Pandas and Matplotlib

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["Aarav", "Riya", "Kabir", "Meera", "Dev", "Sara", "Ishaan", "Tara",
             "Anaya", "Arjun", "Nisha", "Rahul", "Pooja", "Karan", "Diya",
             "Aman", "Sana", "Vikram", "Neha", "Yash"],
    "Python": [85, 92, 76, 65, 48, 88, 73, 95, 81, 52, 69, 78, 90, 58, 84, 71, 63, 87, 94, 55],
    "Maths":  [78, 89, 80, 70, 45, 91, 68, 96, 82, 50, 72, 75, 88, 60, 86, 74, 66, 83, 90, 57],
    "AI":     [88, 94, 79, 68, 42, 90, 75, 97, 85, 49, 71, 80, 92, 56, 89, 73, 65, 86, 95, 53],
    "DBMS":   [80, 87, 74, 72, 50, 85, 70, 93, 79, 54, 68, 77, 89, 62, 82, 76, 64, 84, 91, 59],
    "English":[90, 86, 82, 75, 55, 92, 78, 94, 88, 60, 74, 81, 91, 65, 87, 79, 70, 89, 93, 62]
}

df = pd.DataFrame(data)
subjects = ["Python", "Maths", "AI", "DBMS", "English"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100

def grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)
print("--- STUDENT RESULT ---")
print(df)
print("\nSubject averages:")
print(df[subjects].mean())

# 1. Bar chart: average marks by subject
averages = df[subjects].mean()
plt.figure(figsize=(8, 5))
bars = plt.bar(averages.index, averages.values, label="Average marks")
plt.title("Average Marks per Subject")
plt.ylabel("Average marks")
plt.ylim(0, 100)
plt.grid(axis="y", alpha=0.3)
plt.legend()
for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
             f"{bar.get_height():.1f}", ha="center")
plt.tight_layout()
plt.savefig("subject_average_bar.png", dpi=300)
plt.close()

# 2. Pie chart: grade distribution
grade_counts = df["Grade"].value_counts()
plt.figure(figsize=(7, 6))
plt.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
        explode=[0.08] + [0] * (len(grade_counts) - 1), startangle=90)
plt.title("Student Grade Distribution")
plt.legend(title="Grades")
plt.tight_layout()
plt.savefig("grade_distribution_pie.png", dpi=300)
plt.close()

# 3. Histogram: percentage distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
plt.title("Distribution of Student Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of students")
plt.grid(axis="y", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

df.to_csv("student_results.csv", index=False)
print("\nSaved three chart PNG files and student_results.csv")
