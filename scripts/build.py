#!/usr/bin/env python3
"""Euro area government bond yields by maturity, every business day since 6 September 2004, from the European Central Bank.

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
"""
import csv, gzip, io, re, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
MATS = ['3M', '1Y', '2Y', '3Y', '5Y', '7Y', '10Y', '15Y', '20Y', '30Y']
GROUPS = {'G_N_A': 'AAA-rated governments', 'G_N_C': 'All governments'}
URL = 'https://data-api.ecb.europa.eu/service/data/YC/B.U2.EUR.4F.' + '+'.join(GROUPS) + '.SV_C_YM.' + '+'.join('SR_' + m for m in MATS) + '?format=csvdata&detail=dataonly'
raw = ROOT / 'archive' / 'ecb-yield-curve.csv.gz'
if '--offline' not in sys.argv:
    req = urllib.request.Request(URL, headers={'User-Agent': 'DataHub (+https://datahub.io)'})
    for i in range(5):
        try: body = urllib.request.urlopen(req, timeout=300).read(); break
        except OSError as e:
            if i == 4 or 400 <= getattr(e, 'code', 500) < 500: raise
            time.sleep(10 * (i + 1))
    raw.write_bytes(gzip.compress(body, mtime=0))
table = {}
for r in csv.DictReader(io.StringIO(gzip.decompress(raw.read_bytes()).decode())):
    day, group, mat, v = r['TIME_PERIOD'], GROUPS[r['INSTRUMENT_FM']], r['DATA_TYPE_FM'][3:], r['OBS_VALUE']
    assert re.fullmatch(r'\d{4}-\d\d-\d\d', day) and (v == '' or -3 < float(v) < 15), r
    row = table.setdefault((day, group), {})
    assert mat not in row, r
    row[mat] = v   # as published, not rounded
days = {d for d, _ in table}
assert min(days) == '2004-09-06' and len(days) >= 5700 and len(table) == 2 * len(days), (min(days), len(days), len(table))
name = lambda m: 'yield_3_month' if m == '3M' else f'yield_{m[:-1]}_year'
with open(ROOT / 'data' / 'yields.csv', 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['date', 'bonds', *map(name, MATS)])
    for k in sorted(table): w.writerow([*k, *[table[k].get(m, '') for m in MATS]])
print('yields.csv', len(table), 'rows,', len(days), 'days, to', max(days), 'blank cells', sum(table[k].get(m, '') == '' for k in table for m in MATS))
