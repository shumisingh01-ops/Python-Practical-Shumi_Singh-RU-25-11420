# Name: YOUR NAME
# Roll Number: YOUR ROLL NUMBER
# Unit: 4 | Question: 4.2
# Structured data ETL pipeline: CSV to JSON, XML and HTML

import csv
import json
import xml.etree.ElementTree as ET
from statistics import mean

records = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aarav", "CSE", 88, "Pass"],
    [2, "Riya", "ECE", 76, "Pass"],
    [3, "Kabir", "CSE", 92, "Pass"],
    [4, "Meera", "IT", 67, "Pass"],
    [5, "Dev", "ECE", 45, "Fail"],
    [6, "Anaya", "IT", 81, "Pass"],
    [7, "Ishaan", "CSE", 59, "Pass"],
    [8, "Sara", "ECE", 72, "Pass"],
    [9, "Arjun", "IT", 38, "Fail"],
    [10, "Tara", "CSE", 95, "Pass"]
]

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(records)

students = []
with open("students.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = int(row["Score"])
        students.append(row)

scores = [s["Score"] for s in students]
print("Total students:", len(students))
print("Mean score:", round(mean(scores), 2))
print("Minimum score:", min(scores))
print("Maximum score:", max(scores))

print("\nBranch-wise average:")
for branch in sorted(set(s["Branch"] for s in students)):
    branch_scores = [s["Score"] for s in students if s["Branch"] == branch]
    print(branch, "mean:", round(mean(branch_scores), 2),
          "count:", len(branch_scores))

# Keep records with score 60 or above
filtered = [s for s in students if s["Score"] >= 60]

with open("students.json", "w", encoding="utf-8") as file:
    json.dump(filtered, file, indent=4)

root = ET.Element("Students")
for student in filtered:
    student_element = ET.SubElement(root, "Student")
    for key, value in student.items():
        ET.SubElement(student_element, key).text = str(value)

ET.ElementTree(root).write("students.xml", encoding="unicode")

html = """<html>
<head><title>Student Report</title>
<style>
body {font-family: Arial; margin: 30px;}
table {border-collapse: collapse; width: 70%;}
th, td {border: 1px solid #555; padding: 8px; text-align: left;}
th {background: #dce8f5;}
</style></head><body>
<h2>Students Scoring 60 or Above</h2><table><tr>
<th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
"""
for s in filtered:
    html += "<tr>" + "".join(f"<td>{s[k]}</td>" for k in ["ID", "Name", "Branch", "Score", "Status"]) + "</tr>"
html += "</table></body></html>"

with open("students.html", "w", encoding="utf-8") as file:
    file.write(html)

print("\nExported filtered records to students.json, students.xml and students.html")
