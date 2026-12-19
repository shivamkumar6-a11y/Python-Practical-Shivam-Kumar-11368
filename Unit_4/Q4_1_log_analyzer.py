# Name: <Shivam Kumar> | Roll No: <11368> | Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator
import os
import random
import re
from collections import Counter
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
LOG, REPORT, AUDIT = (os.path.join(BASE, f) for f in ("server.log", "report.txt", "audit.txt"))

MESSAGES = {
    "INFO": ["User login successful", "Request processed", "Cache refreshed", "Backup completed"],
    "WARNING": ["Disk usage high", "Slow response detected", "Memory usage high"],
    "ERROR": ["Database connection failed", "Request timeout", "Service crashed"],
}


def generate_log(lines=25):
    random.seed(42)
    t = datetime(2026, 1, 15, 9, 0, 0)
    with open(LOG, "w") as f:                                  # write mode
        for _ in range(lines):
            level = random.choices(["INFO", "WARNING", "ERROR"], weights=[6, 3, 2])[0]
            f.write(f"{t:%Y-%m-%d %H:%M:%S} {level} {random.choice(MESSAGES[level])}\n")
            t += timedelta(minutes=random.randint(1, 20))


def analyze():
    total_lines = total_words = total_chars = 0
    levels, words = Counter(), Counter()
    with open(LOG, "r") as f:                                  # read mode
        for line in f:
            total_lines += 1
            total_chars += len(line)
            parts = line.split()
            total_words += len(parts)
            levels[parts[2]] += 1
            words.update(w.lower() for w in re.findall(r"[A-Za-z]+", " ".join(parts[3:])))
    top5 = words.most_common(5)

    with open(REPORT, "w") as r:                               # write mode
        r.write("SERVER LOG REPORT\n" + "=" * 30 + "\n")
        r.write(f"Total lines     : {total_lines}\nTotal words     : {total_words}\n"
                f"Total characters: {total_chars}\n\nSeverity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            r.write(f"  {lvl:<8}: {levels[lvl]}\n")
        r.write("\nTop 5 frequent words:\n")
        for w, c in top5:
            r.write(f"  {w:<12}: {c}\n")

    with open(AUDIT, "a") as a:                                # append mode
        a.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

    with open(REPORT) as r:
        print(r.read())


if __name__ == "__main__":
    generate_log()
    analyze()
    print("Files created: server.log, report.txt, audit.txt")
