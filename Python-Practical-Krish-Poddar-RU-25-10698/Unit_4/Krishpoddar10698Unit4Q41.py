# Name: Krish Poddar | Roll No: RU-25-10698 | Unit: 4 | Question: 4.1
from collections import Counter
from datetime import datetime
import re

sample_lines = [
    f"2026-12-19 09:{i:02d}:00 {['INFO', 'WARNING', 'ERROR'][i % 3]} Server event number {i} completed"
    for i in range(20)
]
with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(sample_lines) + "\n")

with open("server.log", "r", encoding="utf-8") as file:
    content = file.read()

lines = content.splitlines()
words = re.findall(r"\b[\w]+\b", content.lower())
severity_counts = Counter(re.findall(r"\b(INFO|WARNING|ERROR)\b", content))
top_words = Counter(words).most_common(5)

report = (
    f"Total lines: {len(lines)}\n"
    f"Total words: {len(words)}\n"
    f"Total characters: {len(content)}\n"
    f"Severity counts: {dict(severity_counts)}\n"
    f"Top 5 frequent words: {top_words}\n"
)
with open("report.txt", "w", encoding="utf-8") as file:
    file.write(report)
with open("audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Analyzer executed at {datetime.now()}\n")

print(report)
print("Generated server.log, report.txt and appended audit.txt")
