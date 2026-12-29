import json
import os

DATA_FILE = 'data.json'

def load_records():
    if not os.path.exists(DATA_FILE):
        return []

    if os.path.getsize(DATA_FILE) == 0:
        return []

    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_review(review):
    records = load_records()
    record = {
    'filename': review.filename,
    'posted_date': review.posted_date.isoformat(),
    'remind_days': [day.isoformat() for day in review.remind_day],
    'stage': review.stage,
    }
    records.append(record)

    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

def save_records(records):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(records, f, ensure_ascii=False, indent=2)