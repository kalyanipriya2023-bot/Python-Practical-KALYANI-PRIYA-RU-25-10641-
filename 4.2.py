import csv
import json
from pathlib import Path
import xml.etree.ElementTree as ET

BASE_DIR = Path(__file__).parent
CSV_FILE = BASE_DIR / "students.csv"
JSON_FILE = BASE_DIR / "cleaned_students.json"
XML_FILE = BASE_DIR / "cleaned_students.xml"
HTML_FILE = BASE_DIR / "report.html"


def run_etl(threshold: float = 75.0) -> None:
    records = []
    with open(CSV_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["Score"] = float(row["Score"])
            records.append(row)

    scores = [r["Score"] for r in records]
    summary = {
        "count": len(records),
        "mean": round(sum(scores) / len(scores), 2),
        "min": min(scores),
        "max": max(scores),
    }

    cleaned = [r for r in records if r["Score"] >= threshold]

    with open(JSON_FILE, "w", encoding="utf-8") as jf:
        json.dump({"summary": summary, "records": cleaned}, jf, indent=2)

    root = ET.Element("Students")
    for r in cleaned:
        item = ET.SubElement(root, "Student")
        for k, v in r.items():
            ET.SubElement(item, k).text = str(v)
    ET.ElementTree(root).write(XML_FILE, encoding="utf-8", xml_declaration=True)

    rows_html = "".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td><td>{r['Score']}</td></tr>"
        for r in cleaned
    )
    with open(HTML_FILE, "w", encoding="utf-8") as hf:
        hf.write(f"<table border='1'><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th></tr>{rows_html}</table>")

    print("Summary:", summary)
    print(f"Exported {len(cleaned)} records to JSON, XML, and HTML.")


if __name__ == "__main__":
    run_etl()