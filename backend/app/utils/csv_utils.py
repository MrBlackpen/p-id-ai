# backend/app/utils/csv_utils.py
import csv

def parse_csv_to_text(csv_path: str):
    lines = []

    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            line = ", ".join(f"{k}: {v}" for k, v in row.items())
            lines.append(line)

    return "\n".join(lines)
