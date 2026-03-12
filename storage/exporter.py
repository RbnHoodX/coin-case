import json
import csv
import sys

from config import SUPPORTED_EXPORT_FORMATS
from storage.serializer import case_to_dict


def export_text(case, stream=None):
    if stream is None:
        stream = sys.stdout
    coins = case.coins()
    stream.write(f"Coin Collection ({len(coins)} coins)\n")
    stream.write("=" * 40 + "\n")
    for coin in coins:
        parent_name = coin.parent.name if coin.parent else "-"
        stream.write(f"  #{coin.id}: {coin.name} (parent: {parent_name})\n")
    stream.write("\n")


def export_csv(case, filepath):
    coins = case.coins()
    with open(filepath, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "name", "parent_id"])
        for coin in coins:
            parent_id = coin.parent.id if coin.parent else ""
            writer.writerow([coin.id, coin.name, parent_id])


def export_json(case, filepath):
    data = case_to_dict(case)
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)


def summary(case):
    coins = case.coins()
    roots = case.roots()
    max_depth = 0
    for coin in coins:
        d = 0
        current = coin.parent
        while current is not None:
            d += 1
            current = current.parent
        if d > max_depth:
            max_depth = d
    return {
        "total": len(coins),
        "roots": len(roots),
        "max_depth": max_depth,
    }


def validate_format(fmt):
    if fmt not in SUPPORTED_EXPORT_FORMATS:
        raise ValueError(
            f"unsupported format: {fmt}. "
            f"Supported: {', '.join(SUPPORTED_EXPORT_FORMATS)}"
        )
    return fmt
