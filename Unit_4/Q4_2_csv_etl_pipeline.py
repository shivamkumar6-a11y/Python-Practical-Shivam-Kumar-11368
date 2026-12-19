# Name: <Shivam Kumar> | Roll No: <11368> | Unit: 4 | Question: 4.2
# Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)
import csv
import json
import os
import xml.etree.ElementTree as ET
from xml.dom import minidom

BASE = os.path.dirname(os.path.abspath(__file__))
path = lambda name: os.path.join(BASE, name)

DATA = [
    (1, "Aarav", "CSE", 82, "Pass"), (2, "Diya", "ECE", 74, "Pass"),
    (3, "Kabir", "CSE", 45, "Fail"), (4, "Meera", "ME", 91, "Pass"),
    (5, "Rohan", "ECE", 38, "Fail"), (6, "Sara", "ME", 67, "Pass"),
    (7, "Vikram", "CSE", 58, "Pass"), (8, "Anaya", "ECE", 88, "Pass"),
    (9, "Dev", "ME", 52, "Pass"), (10, "Tina", "CSE", 95, "Pass"),
    (11, "Yash", "ECE", 41, "Fail"), (12, "Zoya", "ME", 79, "Pass"),
]
THRESHOLD = 60


def create_csv():
    with open(path("students.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(DATA)


def read_csv():
    with open(path("students.csv"), newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["ID"], r["Score"] = int(r["ID"]), float(r["Score"])
    return rows


def statistics(rows):
    scores = [r["Score"] for r in rows]
    stats = {"count": len(scores), "mean": round(sum(scores) / len(scores), 2),
             "min": min(scores), "max": max(scores), "per_branch_count": {}}
    for r in rows:
        stats["per_branch_count"][r["Branch"]] = stats["per_branch_count"].get(r["Branch"], 0) + 1
    return stats


def export_json(rows, stats):
    with open(path("output.json"), "w") as f:
        json.dump({"summary": stats, "records": rows}, f, indent=4)


def export_xml(rows):
    root = ET.Element("students")
    for r in rows:
        s = ET.SubElement(root, "student", id=str(r["ID"]))
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, key.lower()).text = str(r[key])
    pretty = minidom.parseString(ET.tostring(root)).toprettyxml(indent="  ")
    with open(path("output.xml"), "w") as f:
        f.write(pretty)


def export_html(rows, stats):
    head = "".join(f"<th>{h}</th>" for h in ("ID", "Name", "Branch", "Score", "Status"))
    body = "".join(
        "<tr>" + "".join(f"<td>{r[k]}</td>" for k in ("ID", "Name", "Branch", "Score", "Status")) + "</tr>"
        for r in rows)
    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>
body{{font-family:Arial,sans-serif;margin:30px}}
table{{border-collapse:collapse;width:70%}}
th,td{{border:1px solid #999;padding:8px;text-align:center}}
th{{background:#2c3e50;color:#fff}} tr:nth-child(even){{background:#f2f2f2}}
</style></head><body>
<h2>Students scoring &ge; {THRESHOLD}</h2>
<p>Mean: {stats['mean']} | Min: {stats['min']} | Max: {stats['max']} | Count: {stats['count']}</p>
<table><tr>{head}</tr>{body}</table></body></html>"""
    with open(path("report.html"), "w") as f:
        f.write(html)


if __name__ == "__main__":
    create_csv()
    all_rows = read_csv()
    print("Overall statistics:", statistics(all_rows))
    filtered = [r for r in all_rows if r["Score"] >= THRESHOLD]
    fstats = statistics(filtered)
    print(f"Filtered (score >= {THRESHOLD}):", fstats)
    export_json(filtered, fstats)
    export_xml(filtered)
    export_html(filtered, fstats)
    print("Created: students.csv, output.json, output.xml, report.html")
