#!/usr/bin/env python3
"""Score validated editorial ideas from data/ideas.csv; standard library only."""
import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WEIGHTS = {
    'demand': 20,
    'commercial_fit': 25,
    'editorial_gap': 15,
    'channel_fit': 15,
    'production_feasibility': 10,
    'evidence_quality': 15,
}
REQUIRED = ['idea_id', 'channel_id', 'topic', 'language', 'status', 'evidence_count']

def score(row):
    if row.get('status', '').strip().lower() != 'validated':
        return None, 'NEEDS_RESEARCH'
    try:
        evidence_count = int(row.get('evidence_count', '0'))
    except ValueError:
        return None, 'INVALID_EVIDENCE_COUNT'
    if evidence_count < 3:
        return None, 'NEEDS_MORE_EVIDENCE'
    values = {}
    for key in WEIGHTS:
        raw = (row.get(key) or '').strip()
        if raw == '':
            return None, f'MISSING_{key.upper()}'
        try:
            value = int(raw)
        except ValueError:
            return None, f'INVALID_{key.upper()}'
        if not 0 <= value <= 5:
            return None, f'OUT_OF_RANGE_{key.upper()}'
        values[key] = value
    total = sum(values[key] / 5 * weight for key, weight in WEIGHTS.items())
    return round(total, 1), 'SCORED'

def main():
    parser = argparse.ArgumentParser(description='Evidence-gated Dark Factory idea scoring')
    parser.add_argument('csv_path', nargs='?', default='data/ideas.csv')
    args = parser.parse_args()
    path = Path(args.csv_path)
    if not path.is_absolute():
        path = ROOT / path
    if not path.exists():
        raise SystemExit(f'File not found: {path}')
    with path.open(newline='', encoding='utf-8-sig') as handle:
        reader = csv.DictReader(handle)
        missing = [field for field in REQUIRED if field not in (reader.fieldnames or [])]
        if missing:
            raise SystemExit('Missing CSV columns: ' + ', '.join(missing))
        rows = list(reader)
    results = []
    for row in rows:
        value, status = score(row)
        results.append((value, status, row))
    results.sort(key=lambda item: (item[0] is not None, item[0] or -1), reverse=True)
    print('ID       CHANNEL          SCORE   STATUS               TOPIC')
    print('-' * 100)
    for value, status, row in results:
        score_text = f'{value:5.1f}' if value is not None else '  ---'
        print(f"{row.get('idea_id',''):<8} {row.get('channel_id',''):<16} {score_text:>5}   {status:<20} {row.get('topic','')}")
    print()
    print(f'{len(rows)} ideas reviewed; {sum(1 for value, _, _ in results if value is not None)} scored; {sum(1 for _, status, _ in results if status != "SCORED")} need research or correction.')

if __name__ == '__main__':
    main()
