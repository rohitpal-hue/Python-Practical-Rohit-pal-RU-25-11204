# Name: Rohit Pal
# Roll No: RU-25-11204
# Unit: 4
# Question: 4.2

"""Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)"""
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

rows = [
    ("S01", "Aarav", "CSE", 88, "Pass"), ("S02", "Bhavna", "ECE", 74, "Pass"),
    ("S03", "Chirag", "CSE", 45, "Fail"), ("S04", "Divya", "MECH", 91, "Pass"),
    ("S05", "Esha", "ECE", 67, "Pass"), ("S06", "Farhan", "MECH", 38, "Fail"),
    ("S07", "Gauri", "CSE", 79, "Pass"), ("S08", "Harsh", "ECE", 82, "Pass"),
    ("S09", "Isha", "MECH", 55, "Pass"), ("S10", "Jay", "CSE", 93, "Pass"),
    ("S11", "Kiran", "ECE", 41, "Fail"), ("S12", "Lata", "MECH", 70, "Pass"),
]

# ---- create CSV
with open("students.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ID", "Name", "Branch", "Score", "Status"])
    w.writerows(rows)

# ---- read CSV
with open("students.csv", newline="") as f:
    records = [{**r, "Score": int(r["Score"])} for r in csv.DictReader(f)]

# ---- statistics
scores = [r["Score"] for r in records]
print(f"Count: {len(scores)} | Mean: {sum(scores)/len(scores):.2f} | Min: {min(scores)} | Max: {max(scores)}")
groups = defaultdict(list)
for r in records:
    groups[r["Branch"]].append(r["Score"])
print("\nPer-branch summary:")
for b, s in sorted(groups.items()):
    print(f"  {b:<5} count={len(s)} mean={sum(s)/len(s):.2f} min={min(s)} max={max(s)}")

# ---- filter (score >= 60)
THRESHOLD = 60
cleaned = [r for r in records if r["Score"] >= THRESHOLD]
print(f"\nRecords with Score >= {THRESHOLD}: {len(cleaned)}")

# ---- JSON
with open("students.json", "w") as f:
    json.dump(cleaned, f, indent=4)

# ---- XML
root = ET.Element("students")
for r in cleaned:
    st = ET.SubElement(root, "student", id=r["ID"])
    for key in ("Name", "Branch", "Score", "Status"):
        ET.SubElement(st, key.lower()).text = str(r[key])
ET.indent(root)
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

# ---- HTML
html = ["<!DOCTYPE html><html><head><meta charset='utf-8'><title>Student Report</title><style>",
        "body{font-family:Arial,sans-serif;margin:30px}table{border-collapse:collapse;width:70%}",
        "th{background:#2c3e50;color:#fff}th,td{border:1px solid #ccc;padding:8px;text-align:left}",
        "tr:nth-child(even){background:#f2f2f2}</style></head><body>",
        f"<h2>Student Report (Score &ge; {THRESHOLD})</h2><table><tr>"]
html += [f"<th>{h}</th>" for h in ("ID", "Name", "Branch", "Score", "Status")] + ["</tr>"]
for r in cleaned:
    html.append("<tr>" + "".join(f"<td>{r[k]}</td>" for k in ("ID", "Name", "Branch", "Score", "Status")) + "</tr>")
html.append("</table></body></html>")
with open("students.html", "w") as f:
    f.write("\n".join(html))

print("Files created: students.csv, students.json, students.xml, students.html")
