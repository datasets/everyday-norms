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
             'argue': 'argue', 'curse': 'curse or swear', 'usemphone': 'use a mobile phone', 'rest': 'rest or sleep',
             'sing': 'sing', 'flirt': 'flirt', 'kiss': 'kiss'}
SITUATION = {'party': 'at a party', 'sidewalk': 'on the sidewalk', 'library': 'in a library', 'bus': 'on a bus',
             'funeral': 'at a funeral', 'restaurant': 'in a restaurant', 'movies': 'at the movies',
             'public_park': 'in a public park', 'workplace': 'at work', 'job_interview': 'in a job interview'}

MIN_RATINGS = 20
acc = collections.defaultdict(lambda: [0, 0, 0, 0, 0])  # n, sum, n_appropriate, n_passed, sum_passed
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
        if r['att_check'] == '1':
            a[3] += 1; a[4] += v
        g = glob[(r['behavior'], r['situation'])]
        g[0] += 1; g[1] += v; g[2] += v >= 4
        meta[r['country']] = (r['code'], r['region'])
        respondents[r['country']].add(r['ResponseId'])
        scenario_text[(r['behavior'], r['situation'])] = r['scenario']

rows = []
for (country, b, s), (n, tot, ap, npass, tpass) in sorted(acc.items()):
    rows.append({'country': country, 'iso3': meta[country][0], 'region': meta[country][1],
                 'behaviour': BEHAVIOUR[b], 'situation': SITUATION[s],
                 'ratings': n, 'mean_rating': round(tot / n, 3), 'appropriate_percent': round(100 * ap / n, 1),
                 'ratings_attention_passed': npass, 'mean_rating_attention_passed': round(tpass / npass, 3) if npass else ''})
with open('data/norms-by-country.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(rows)

g_rows = []
for (b, s), (n, tot, ap) in glob.items():
    cells = [x for x in rows if x['behaviour'] == BEHAVIOUR[b] and x['situation'] == SITUATION[s]]
    means = [x['mean_rating'] for x in cells]
    # Extremes only from societies with at least MIN_RATINGS ratings for this behaviour, so that
    # a handful of answers cannot set the range.
    solid = [x for x in cells if x['ratings'] >= MIN_RATINGS]
    lo = min(solid, key=lambda x: x['mean_rating']); hi = max(solid, key=lambda x: x['mean_rating'])
    g_rows.append({'behaviour': BEHAVIOUR[b], 'situation': SITUATION[s], 'scenario': scenario_text[(b, s)],
                   'label': f'{BEHAVIOUR[b].capitalize()} {SITUATION[s]}',
                   'ratings': n, 'societies': len(means), 'mean_rating': round(tot / n, 3),
                   'mean_of_society_means': round(sum(means) / len(means), 3),
                   'lowest_society': lo['country'], 'lowest_society_mean': lo['mean_rating'],
                   'highest_society': hi['country'], 'highest_society_mean': hi['mean_rating'],
                   'society_range': round(hi['mean_rating'] - lo['mean_rating'], 3),
                   'appropriate_percent': round(100 * ap / n, 1)})
g_rows.sort(key=lambda r: -r['mean_of_society_means'])
with open('data/norms-worldwide.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(g_rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(g_rows)

c_rows = []
for country, (code, region) in sorted(meta.items()):
    cr = [x for x in rows if x['country'] == country]
    c_rows.append({'country': country, 'iso3': code, 'region': region, 'respondents': len(respondents[country]),
                   'ratings': sum(x['ratings'] for x in cr),
                   'permissiveness': round(sum(x['mean_rating'] for x in cr) / len(cr), 3), 'situated_behaviours': len(cr)})
c_rows.sort(key=lambda r: -r['permissiveness'])
with open('data/societies.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(c_rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(c_rows)
print(len(rows), len(g_rows), len(c_rows), sum(c['respondents'] for c in c_rows))
