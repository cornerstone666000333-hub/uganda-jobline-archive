"""Build public, lazy-loaded JSON shards; never modify the input archive."""
import json, sys, hashlib
from collections import Counter, defaultdict
from pathlib import Path
source = Path(sys.argv[1] if len(sys.argv) > 1 else '/mnt/documents/ugandan-jobline-full-archive.json')
original_hash = hashlib.sha256(source.read_bytes()).hexdigest()
data = json.loads(source.read_text())
jobs = sorted(data['jobs'], key=lambda j: (j['published_at_utc'], j['id']), reverse=True)
assert len(jobs) == 88434 and len({j['id'] for j in jobs}) == len(jobs)
root = Path('public/data/jobs')
(root / 'lists').mkdir(parents=True, exist_ok=True)
(root / 'details').mkdir(exist_ok=True)
categories = sorted({c for j in jobs for c in j['categories']})
cat_ids = {c:i for i,c in enumerate(categories)}
years, details = defaultdict(list), defaultdict(dict)
counts = Counter()
locations = Counter()
def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, separators=(',', ':')))
for j in jobs:
    year = j['published_at_utc'][:4]
    years[year].append([j['id'],j['title'],j['organization'] or '',j['duty_station'] or '',j['published_at_utc'][:10],[cat_ids[c] for c in j['categories']]])
    details[str(j['id']//500)][str(j['id'])] = j
    counts.update(j['categories'])
    location = (j['duty_station'] or '').split(',')[0].strip()
    if location and len(location) < 45:
        locations[location] += 1
for y, rows in years.items(): write(root / 'lists' / f'{y}.json', rows)
for key, records in details.items(): write(root / 'details' / f'{key}.json', records)
write(root / 'manifest.json', {'total':len(jobs), 'years':[{'year':y,'count':len(rows)} for y,rows in sorted(years.items(),reverse=True)], 'categories':[{'id':cat_ids[c],'name':c,'count':counts[c]} for c in categories], 'locations':[{'name':n,'count':c} for n,c in locations.most_common(60)], 'firstDate':jobs[-1]['published_at_utc'][:10], 'lastDate':jobs[0]['published_at_utc'][:10], 'source':'https://theugandanjobline.com', 'detailBucketSize':500})
assert hashlib.sha256(source.read_bytes()).hexdigest() == original_hash
assert sum(len(json.loads(p.read_text())) for p in (root/'lists').glob('*.json')) == len(jobs)
assert sum(len(json.loads(p.read_text())) for p in (root/'details').glob('*.json')) == len(jobs)
print(f'Validated {len(jobs):,} unique jobs in {len(years)} year shards and {len(details)} detail shards. Original unchanged.')
print('Largest shard:',max(p.stat().st_size for p in root.rglob('*.json')))
