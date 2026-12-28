import csv
from pathlib import Path

file_path = Path(__file__).parent / "data" / "sample_data.csv"
with file_path.open(newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

scores = [int(row["quiz_score"]) for row in rows]
minutes = [int(row["practice_minutes"]) for row in rows]
print("Number of records:", len(rows))
print("Average quiz score:", round(sum(scores) / len(scores), 2))
print("Highest quiz score:", max(scores))
print("Average practice minutes:", round(sum(minutes) / len(minutes), 2))
print("Note: this is synthetic sample data for practising CSV reading, not real student data.")
