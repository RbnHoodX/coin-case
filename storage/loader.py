import json
import csv
import os

from storage.serializer import case_from_dict
from case import Case


def load_json(filepath):
    if not os.path.isfile(filepath):
        raise FileNotFoundError(f"file not found: {filepath}")
    with open(filepath, "r") as f:
        data = json.load(f)
    return case_from_dict(data)


def load_csv(filepath):
    if not os.path.isfile(filepath):
        raise FileNotFoundError(f"file not found: {filepath}")
    case = Case()
    with open(filepath, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row.get("name", "Unnamed")
            parent_id = row.get("parent_id", "")
            pid = int(parent_id) if parent_id else None
            case.create(name, parent_id=pid)
    return case


def _parse_row(row):
    return {
        "name": row.get("name", "").strip(),
        "parent_id": row.get("parent_id", "").strip() or None,
    }
