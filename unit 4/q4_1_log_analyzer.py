# Name: Rohit Pal
# Roll No: RU-25-11204
# Unit: 4
# Question: 4.1

"""Multi-File Log Analyzer & Report Generator"""
import random
from collections import Counter
from datetime import datetime, timedelta

random.seed(7)
LEVELS = ["INFO", "WARNING", "ERROR"]
MESSAGES = {
    "INFO": ["User login successful", "Request completed", "Cache refreshed", "Service started"],
    "WARNING": ["Disk usage high", "Slow response detected", "Retry attempt made"],
    "ERROR": ["Database connection failed", "Request timeout", "Null pointer exception"],
}

# ---- write mode: generate the log
start = datetime(2026, 12, 1, 9, 0, 0)
with open("server.log", "w") as f:
    for i in range(25):
        lvl = random.choices(LEVELS, weights=[6, 3, 2])[0]
        ts = (start + timedelta(minutes=7 * i)).strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{ts} {lvl} {random.choice(MESSAGES[lvl])}\n")

# ---- read mode: analyse
lines = words = chars = 0
severity = Counter()
word_freq = Counter()
with open("server.log", "r") as f:
    for line in f:
        lines += 1
        chars += len(line)
        tokens = line.split()
        words += len(tokens)
        severity[tokens[2]] += 1
        word_freq.update(w.lower() for w in tokens[3:])      # message words only

top5 = word_freq.most_common(5)

# ---- write mode: report
with open("report.txt", "w") as r:
    r.write("SERVER LOG ANALYSIS REPORT\n" + "=" * 30 + "\n")
    r.write(f"Total lines      : {lines}\nTotal words      : {words}\nTotal characters : {chars}\n\n")
    r.write("Severity counts:\n")
    for lvl in LEVELS:
        r.write(f"  {lvl:<8}: {severity[lvl]}\n")
    r.write("\nTop 5 frequent words:\n")
    for i, (w, c) in enumerate(top5, 1):
        r.write(f"  {i}. {w:<12} {c}\n")

# ---- append mode: audit trail
with open("audit.txt", "a") as a:
    a.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} - report.txt generated from server.log\n")

with open("report.txt") as r:
    print(r.read())
print("Files written: server.log, report.txt, audit.txt")
