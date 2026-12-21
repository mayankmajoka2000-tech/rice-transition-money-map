# Checks the data and one worked example against figures from the source tables.
import collections, csv, json, os, re
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base = json.load(open(root + '/data/base.json'))
rows = {r['state']: r for r in csv.DictReader(open(root + '/data/state_context.csv'))}
page = open(root + '/index.html').read()
s = base['schemes']
assert len(s) == 122 and sum(x['i'][0] == 'C' for x in s) == 27
assert collections.Counter(x['q'] for x in s) == {'o': 81, 'v': 38, 'n': 2, 'x': 1}  # workbook, before updates.json
assert len(rows) == 36 and set(rows) == set(base['states'])
assert sum(bool(r['rice_area_mha']) for r in rows.values()) == 13
assert float(rows['Punjab']['groundwater_extraction_pct_2025']) == 156.36
assert float(rows['Haryana']['rice_irrigated_pct_2023_24']) == 99.1
# Punjab: 10% of irrigated rice by year 3, Rs 1,500 an acre
area = 32.3e5 * .10 * (1 + 2 + 3) / 3
cost = area * 1500 * 2.471
tonnes = area * .85 * 112 * 29.8 / 1000 * .45 * .89 * .85
assert round(cost / 1e7, 2) == 239.44 and round(tonnes) == 623889
for part in ('id="policyv"', 'id="verifyv"', 'EF=[.45*.89,.6,1.3]', 'MSP=2441'):
    assert part in page, part
assert re.search(r'"ctx":\{', page)
ev = {r['id']: r for r in csv.DictReader(open(root + '/data/evidence.csv'))}
assert len(ev) == 17 and all(r['url'].startswith('https://') for r in ev.values())
# Singh 2024, table 4: income after paid-out costs, organic against conventional paddy
assert round(((39297 - 28477) + (57849 - 46484)) / 2, 1) == 11092.5 and 'LOSS=11093' in page
assert [round((a / b - 1) * 100, 1) for a, b in ((28477, 39297), (46484, 57849))] == [-27.5, -19.6]
assert round((28.2 / 24.4 - 1) * 100, 1) == float(ev['eyhorn']['low'])
assert round((16224.35 / 12730.54 - 1) * 100, 1) == float(ev['manisha']['low'])
assert 'FX=92.3532' in page and '.85*112*29.8' in page
for old in ('illustrative', '*85*', '15,000 first-year', 'my own'):
    assert old not in page, old
print('All checks passed')
