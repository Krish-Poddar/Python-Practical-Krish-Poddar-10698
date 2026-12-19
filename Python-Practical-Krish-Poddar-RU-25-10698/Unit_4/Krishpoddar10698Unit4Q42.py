# Name: Krish Poddar | Roll No: RU-25-10698 | Unit: 4 | Question: 4.2
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

records = [
    {"ID": i, "Name": f"Student{i}", "Branch": "AI" if i % 2 == 0 else "CSE",
     "Score": 45 + i * 5, "Status": "Pass" if 45 + i * 5 >= 50 else "Fail"}
    for i in range(1, 11)
]
with open("records.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=records[0].keys())
    writer.writeheader()
    writer.writerows(records)

with open("records.csv", newline="", encoding="utf-8") as file:
    loaded = list(csv.DictReader(file))
cleaned = [row for row in loaded if int(row["Score"]) >= 60]

group_scores = defaultdict(list)
for row in loaded:
    group_scores[row["Branch"]].append(int(row["Score"]))
print("Group statistics:")
for group, scores in group_scores.items():
    print(group, "mean:", sum(scores) / len(scores), "min:", min(scores),
          "max:", max(scores), "count:", len(scores))

with open("cleaned.json", "w", encoding="utf-8") as file:
    json.dump(cleaned, file, indent=4)

root = ET.Element("Records")
for row in cleaned:
    record_element = ET.SubElement(root, "Record")
    for key, value in row.items():
        ET.SubElement(record_element, key).text = str(value)
ET.ElementTree(root).write("cleaned.xml", encoding="utf-8", xml_declaration=True)

html = """<!DOCTYPE html><html><head><style>
table{border-collapse:collapse;width:80%;font-family:Arial}
th,td{border:1px solid #777;padding:8px}th{background:#24476b;color:white}
tr:nth-child(even){background:#eee}
</style></head><body><h2>Filtered Student Records</h2><table><tr>
<th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"""
for row in cleaned:
    html += "<tr>" + "".join(f"<td>{row[k]}</td>" for k in row) + "</tr>"
html += "</table></body></html>"
with open("report.html", "w", encoding="utf-8") as file:
    file.write(html)

print(f"Loaded {len(loaded)} records; exported {len(cleaned)} qualifying records.")
