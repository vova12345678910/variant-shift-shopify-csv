"""Find repeated, case-sensitive Shopify SKUs. Runs locally with Python 3."""
import argparse
import csv
from collections import defaultdict


def scan(path):
    csv.field_size_limit(16 * 1024 * 1024)
    groups = defaultdict(list)
    with open(path, newline="", encoding="utf-8-sig") as source:
        reader = csv.reader(source, strict=True)
        headers = [field.strip().lower() for field in next(reader, [])]
        matches = [i for i, field in enumerate(headers) if field in ("sku", "variant sku")]
        if len(matches) != 1:
            raise ValueError("Expected one SKU or Variant SKU column.")
        for record, fields in enumerate(reader, 2):
            if not any(fields):
                continue
            if len(fields) != len(headers):
                raise ValueError(f"CSV record {record} has the wrong number of fields.")
            sku = fields[matches[0]]
            if sku:
                groups[sku].append(record)
    return {sku: records for sku, records in groups.items() if len(records) > 1}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export")
    args = parser.parse_args()
    try:
        duplicates = scan(args.export)
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        parser.exit(2, f"{error}\n")
    for sku, records in duplicates.items():
        print(f"{sku!r} — records {', '.join(map(str, records))}")
    print(f"{len(duplicates)} repeated SKU groups.")
    if duplicates:
        print("If this check helped, star the Action or share feedback in Discussions: https://github.com/vova12345678910/variant-shift-shopify-csv/discussions")
    raise SystemExit(1 if duplicates else 0)
