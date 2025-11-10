#!/usr/bin/env python3
from __future__ import annotations

import csv
import re
import sys
from typing import Optional

def extract_id_from_url(url: str) -> Optional[str]:
    if not url:
        return None
    # Remove trailing .html if present
    base = url[:-5] if url.endswith('.html') else url
    # Get the numeric ID after the last hyphen
    parts = base.rsplit('-', 1)
    if len(parts) == 2:
        candidate = parts[1]
        if candidate.isdigit():
            return candidate
    return None

def process_csv(input_path: str, output_path: str) -> None:
    with open(input_path, mode='r', newline='', encoding='utf-8') as infile:
        reader = csv.DictReader(infile)
        fieldnames = reader.fieldnames or []
        rows = []
        for row in reader:
            url = (row.get('url') or '').strip()
            id_num = extract_id_from_url(url)
            if id_num:
                row['picture'] = f'https://fimgs.net/mdimg/perfume-thumbs/375x500.{id_num}.avif'
            rows.append(row)

    with open(output_path, mode='w', newline='', encoding='utf-8') as outfile:
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

if __name__ == '__main__':
    input_path = sys.argv[1] if len(sys.argv) > 1 else 'source.csv'
    output_path = sys.argv[2] if len(sys.argv) > 2 else 'source_processed.csv'
    process_csv(input_path, output_path)

