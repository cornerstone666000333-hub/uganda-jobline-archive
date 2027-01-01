"""Enrich existing static shards by ID without replacing the archive or its dates."""
import json
import sys
from pathlib import Path

ENRICHMENT_FIELDS = (
    'closing_date', 'open_status', 'closing_date_check_result',
    'closing_date_evidence', 'datePosted', 'validThrough',
    'closing_date_source_url', 'closing_date_checked_at_utc',
)


def merge_record(original, incoming):
    if original['id'] != incoming['id']:
        raise ValueError('Job IDs must match')
    result = dict(original)
    for key in ENRICHMENT_FIELDS:
        if key in incoming:
            result[key] = incoming[key]
    for key in ('organization', 'duty_station', 'excerpt', 'application_method',
                'application_url', 'application_email'):
        if incoming.get(key):
            result[key] = incoming[key]
    # Conflicting/unreadable dates must not become confirmed deadlines.
    if result.get('closing_date_check_result') != 'verified':
        result['closing_date'] = None
        result['open_status'] = 'unknown'
    return result


def merge_shards(upload, root):
    incoming = {str(j['id']): j for j in upload['jobs']}
    if len(incoming) != len(upload['jobs']):
        raise ValueError('Duplicate uploaded job IDs')
    buckets = {}
    for id_, job in incoming.items():
        path = root / 'details' / f"{job['id'] // 500}.json"
        if path not in buckets:
            buckets[path] = json.loads(path.read_text())
        if id_ not in buckets[path]:
            raise ValueError(f'Uploaded job {id_} is not in the archive')
        buckets[path][id_] = merge_record(buckets[path][id_], job)
    lists = {}
    found = set()
    for path in (root / 'lists').glob('*.json'):
        rows = json.loads(path.read_text())
        changed = False
        for row in rows:
            id_ = str(row[0])
            if id_ in incoming:
                record = buckets[root / 'details' / f'{row[0] // 500}.json'][id_]
                row[2], row[3] = record.get('organization') or '', record.get('duty_station') or ''
                row[:] = row[:6] + [record.get('closing_date')]
                changed = True
                found.add(id_)
        if changed:
            lists[path] = rows
    if found != set(incoming):
        raise ValueError('Some uploaded IDs are absent from listing shards')
    for path, records in {**buckets, **lists}.items():
        path.write_text(json.dumps(records, ensure_ascii=False, separators=(',', ':')))
    print(f'Merged {len(incoming)} matching jobs; {sum(j.get("closing_date_check_result") == "verified" for j in incoming.values())} verified deadlines. Original posting dates and archive count preserved.')


if __name__ == '__main__':
    merge_shards(json.loads(Path(sys.argv[1]).read_text()), Path('public/data/jobs'))