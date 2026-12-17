import csv
from pathlib import Path


def load_pincodes(path: Path) -> dict[str, dict[str, str]]:
    db = {}
    with path.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            db[row["pincode"]] = row
    return db


pincode_db = load_pincodes(Path(__file__).parent / "pincodes.csv")
