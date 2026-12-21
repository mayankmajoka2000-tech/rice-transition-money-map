# Checks the data and one worked example against figures from the source tables.
import collections, csv, json, os, re
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base = json.load(open(root + '/data/base.json'))
rows = {r['state']: r for r in csv.DictReader(open(root + '/data/state_context.csv'))}
page = open(root + '/index.html').read()
s = base['schemes']
assert len(s) == 122 and sum(x['i'][0] == 'C' for x in s) == 27
assert collections.Counter(x['q'] for x in s) == {'o': 81, 'v': 38, 'n': 2, 'x': 1}
assert len(rows) == 36 and set(rows) == set(base['states'])
assert sum(bool(r['rice_area_mha']) for r in rows.values()) == 13
assert float(rows['Punjab']['groundwater_extraction_pct_2025']) == 156.36
assert float(rows['Haryana']['rice_irrigated_pct_2023_24']) == 99.1
# Punjab: 10% of irrigated rice by year 3, Rs 1,500 an acre plus Rs 500 a hectare
area = 32.3e5 * .10 * (1 + 2 + 3) / 3
cost = area * (1500 * 2.471 + 500)
tonnes = area * .85 * 120 * 29.8 / 1000 * .45 * .89 * .85
assert round(cost / 1e7, 2) == 271.74 and round(tonnes) == 668452
for part in ('id="policyv"', 'id="verifyv"', 'EF=[.45*.89,.6,1.3]', 'MSP=2441'):
    assert part in page, part
assert re.search(r'"ctx":\{', page)
print('All checks passed')
