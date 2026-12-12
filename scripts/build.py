"""Aggregates the Global Study of Everyday Norms (OSF sh4rb, gsn-situations-clean-long.csv) to
mean appropriateness by society and situated behaviour. Python 3, no dependencies.
python3 scripts/build.py <path to gsn-situations-clean-long.csv>

The source (367 MB, one row per rating) is not kept here; archive/PROVENANCE.md records its URL
and SHA-256. Only aggregates are published, no individual responses.
"""
import collections, csv, hashlib, sys

SRC = sys.argv[1]
EXPECTED_SHA256 = open('archive/source-sha256.txt').read().split()[0]
h = hashlib.sha256()
with open(SRC, 'rb') as f:
    for block in iter(lambda: f.read(1 << 20), b''):
        h.update(block)
assert h.hexdigest() == EXPECTED_SHA256

BEHAVIOUR = {'shout': 'shout', 'eat': 'eat', 'listen': 'listen to music on headphones', 'cry': 'cry',
             'readnewspaper': 'read a newspaper', 'talk': 'talk', 'laugh': 'laugh out loud', 'bargain': 'bargain',
             'argue': 'argue', 'curse': 'curse or swear', 'usemphone': 'use a mobile phone', 'rest': 'rest',
             'sing': 'sing', 'flirt': 'flirt', 'kiss': 'kiss'}
SITUATION = {'party': 'at a party', 'sidewalk': 'on the sidewalk', 'library': 'in a library', 'bus': 'on a bus',
             'funeral': 'at a funeral', 'restaurant': 'in a restaurant', 'movies': 'at the movies',
             'public_park': 'in a public park', 'workplace': 'at work', 'job_interview': 'in a job interview'}

MIN_RATINGS = 20
MIN_SHOWN = 5  # means of fewer ratings are left blank
acc = collections.defaultdict(lambda: [0, 0, 0])  # n, sum, n_appropriate
glob = collections.defaultdict(lambda: [0, 0, 0])
meta, respondents, scenario_text = {}, collections.defaultdict(set), {}
with open(SRC, newline='', encoding='utf-8') as f:
    for r in csv.DictReader(f):
        if r['rating'] == 'NA':
            continue
        v = int(r['rating'])
        assert 1 <= v <= 6
        key = (r['country'], r['behavior'], r['situation'])
        a = acc[key]
        a[0] += 1; a[1] += v; a[2] += v >= 4
        g = glob[(r['behavior'], r['situation'])]
        g[0] += 1; g[1] += v; g[2] += v >= 4
        meta[r['country']] = (r['code'], r['region'])
        respondents[r['country']].add(r['ResponseId'])
        scenario_text[(r['behavior'], r['situation'])] = r['scenario']

rows, exact = [], {}
for (country, b, s), (n, tot, ap) in sorted(acc.items()):
    exact[(country, b, s)] = tot / n
    shown = n >= MIN_SHOWN
    rows.append({'country': country, 'iso3': meta[country][0], 'region': meta[country][1],
                 'behaviour': BEHAVIOUR[b], 'situation': SITUATION[s], 'ratings': n,
                 'mean_rating': round(tot / n, 3) if shown else '',
                 'appropriate_percent': round(100 * ap / n, 1) if shown else ''})
with open('data/norms-by-country.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(rows)

# Every summary below uses only published cells (MIN_SHOWN ratings or more), so a blanked
# cell cannot be recovered by differencing a total against the published cells.
shown_keys = {k for k, (n, _, _) in acc.items() if n >= MIN_SHOWN}
g_rows = []
for (b, s) in sorted({(k[1], k[2]) for k in acc}):
    keys = [k for k in shown_keys if k[1] == b and k[2] == s]
    n = sum(acc[k][0] for k in keys); tot = sum(acc[k][1] for k in keys); ap = sum(acc[k][2] for k in keys)
    means = [exact[k] for k in keys]
    # Extremes only from societies with at least MIN_RATINGS ratings for this behaviour, so that
    # a handful of answers cannot set the range.
    solid = [k[0] for k in keys if acc[k][0] >= MIN_RATINGS]
    lo = min(solid, key=lambda c: exact[(c, b, s)]); hi = max(solid, key=lambda c: exact[(c, b, s)])
    g_rows.append({'behaviour': BEHAVIOUR[b], 'situation': SITUATION[s], 'scenario': scenario_text[(b, s)],
                   'label': f'{BEHAVIOUR[b].capitalize()} {SITUATION[s]}',
                   'ratings': n, 'societies': len(means), 'mean_rating': round(tot / n, 3),
                   'mean_of_society_means': round(sum(means) / len(means), 3),
                   'lowest_society': lo, 'lowest_society_mean': round(exact[(lo, b, s)], 3),
                   'highest_society': hi, 'highest_society_mean': round(exact[(hi, b, s)], 3),
                   'society_range': round(exact[(hi, b, s)] - exact[(lo, b, s)], 3),
                   'appropriate_percent': round(100 * ap / n, 1)})
g_rows.sort(key=lambda r: -r['mean_of_society_means'])
with open('data/norms-worldwide.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(g_rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(g_rows)

c_rows = []
for country, (code, region) in sorted(meta.items()):
    cr = [k for k in shown_keys if k[0] == country]
    c_rows.append({'country': country, 'iso3': code, 'region': region, 'respondents': len(respondents[country]),
                   'ratings': sum(acc[k][0] for k in cr),
                   'permissiveness': round(sum(exact[k] for k in cr) / len(cr), 3), 'situated_behaviours': len(cr)})
c_rows.sort(key=lambda r: -r['permissiveness'])
with open('data/societies.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(c_rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(c_rows)
print(len(rows), len(g_rows), len(c_rows), sum(c['respondents'] for c in c_rows))
