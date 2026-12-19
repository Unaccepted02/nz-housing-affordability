"""Build the public census benchmark using SQLite and Python's standard library."""
import argparse
import csv
import json
import sqlite3
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("input", type=Path, help="Local normalized census JSON")
parser.add_argument("output", type=Path, help="Directory for derived CSV and JSON")
args = parser.parse_args()
root = Path(__file__).resolve().parent

with sqlite3.connect(":memory:") as db:
    db.executescript((root / "model.sql").read_text(encoding="utf-8"))
    for series in ("rent", "income"):
        records = json.loads((args.input / f"{series}.json").read_text(encoding="utf-8"))
        db.executemany(
            f"INSERT INTO {series} VALUES (:geo, :year, :nzd)", records
        )
        if not records:
            raise ValueError(f"No {series} observations")
    for left, right in (("rent", "income"), ("income", "rent")):
        unmatched = db.execute(f"SELECT geo, year FROM {left} EXCEPT SELECT geo, year FROM {right}").fetchall()
        if unmatched:
            raise ValueError(f"Unmatched keys in {left}: {unmatched}")
    db.row_factory = sqlite3.Row
    rows = [dict(row) for row in db.execute("SELECT * FROM affordability ORDER BY geo, year")]

args.output.mkdir(parents=True, exist_ok=True)
with (args.output / "affordability.csv").open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
(args.output / "affordability.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
