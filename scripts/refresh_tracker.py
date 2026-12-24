"""Download the Macro Tracker series again and rewrite data/tracker/ (tracker.html is built from those files).

The series are listed in data/tracker/series.json. Each one is fetched from its public source with no API key:
  method "fred"       FRED, monthly; `opts` holds FRED options (fq/fam/transformation) and
                      `scale` divides the values (1e9 turns dollars into billions). With the environment variable
                      FRED_API_KEY set (a free key; in GitHub Actions the repository secret FRED_API_KEY) it uses FRED's
                      official API; without it, the CSV download (fredgraph.csv), which FRED may refuse from cloud machines
  method "worldbank"  the World Bank API (api.worldbank.org/v2), annual
  method "manual"     typed in by hand from a named source (press reports of official data); never downloaded here.
                      Update its CSV and its `last_checked` date in series.json when the weekly digest finds new figures.
A series may list `corrections`: single values its source has wrong, replaced from a better source (see corrected()).
A series that fails to download keeps its old file, and the script says so. It exits with an error only if every
download failed. Run it where those two hosts can be reached, e.g. GitHub Actions (.github/workflows/tracker-refresh.yml):

    python3 scripts/refresh_tracker.py            # rewrite data/tracker/
    python3 scripts/refresh_tracker.py --out DIR  # write to DIR instead (a dry run)
"""
import argparse, csv, datetime, io, json, os, shutil, sys, urllib.parse, urllib.request
from pathlib import Path

R = Path(__file__).resolve().parents[1]
UA = {'User-Agent': 'macro102-hub-tracker/1.0 (+https://quarcs-lab.github.io/macro102-hub/tracker.html)'}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read().decode('utf-8')


def fred(s, start):
    opts = s.get('opts', {})
    key = os.environ.get('FRED_API_KEY')
    if key:   # FRED's official API (free key: https://fred.stlouisfed.org/docs/api/api_key.html)
        q = {'series_id': s['code'], 'api_key': key, 'file_type': 'json', 'observation_start': start}
        if opts.get('fq') == 'Monthly': q['frequency'] = 'm'
        if opts.get('fam'): q['aggregation_method'] = opts['fam']
        if opts.get('transformation'): q['units'] = opts['transformation']
        obs = json.loads(get('https://api.stlouisfed.org/fred/series/observations?' + urllib.parse.urlencode(q)))['observations']
        pairs = [(o['date'], o['value']) for o in obs]
    else:     # FRED's CSV download, no key; FRED may turn this away from cloud machines (HTTP 403)
        q = {'id': s['code'], 'cosd': start, **opts}
        rows = list(csv.reader(io.StringIO(get('https://fred.stlouisfed.org/graph/fredgraph.csv?' + urllib.parse.urlencode(q)))))
        pairs = [(r[0], r[1]) for r in rows[1:] if len(r) >= 2]
    scale = s.get('scale', 1)
    return [(d[:7], round(float(v) / scale, 4)) for d, v in pairs if v.strip() not in ('', '.')]   # monthly: keep YYYY-MM


def worldbank(s, start):
    q = {'format': 'json', 'per_page': 200, 'date': f'{start[:4]}:{datetime.date.today().year}'}
    data = json.loads(get(f'https://api.worldbank.org/v2/country/{s["country"]}/indicator/{s["code"]}?' + urllib.parse.urlencode(q)))
    scale = s.get('scale', 1)
    return sorted((row['date'], round(row['value'] / scale, 4)) for row in data[1] if row['value'] is not None)


def corrected(s, rows):
    """Apply the series' `corrections`: values its source is known to have wrong, replaced from a better source. Each one
    holds the wrong value; once the source publishes something else, its own value is kept and the script says so."""
    fix = {c['date']: c for c in s.get('corrections', [])}
    out = []
    for d, v in rows:
        c = fix.get(d)
        if c and abs(v - c['wrong']) < 5e-4: v = c['value']; print(f'{s["id"]}: {d} set to {v} ({c["source"]})')
        elif c: print(f'WARNING {s["id"]}: the source now gives {v} for {d}, not {c["wrong"]}; check it and drop the correction in series.json')
        out.append((d, v))
    return out


def main():
    p = argparse.ArgumentParser(); p.add_argument('--out', help='write here instead of data/tracker/'); a = p.parse_args()
    src = R / 'data/tracker'; out = Path(a.out) if a.out else src
    if out != src:
        shutil.copytree(src, out, dirs_exist_ok=True)
    meta = json.loads((src / 'series.json').read_text())
    today = datetime.date.today().isoformat(); ok = failed = 0
    for s in meta['series']:
        if s['method'] == 'manual': continue
        try:
            rows = {'fred': fred, 'worldbank': worldbank}[s['method']](s, meta['start'])
            if not rows: raise ValueError('no observations')
            rows = corrected(s, rows)
        except Exception as e:
            print(f'WARNING {s["id"]}: download failed, kept the old file ({e})'); failed += 1; continue
        with open(out / f'{s["id"]}.csv', 'w', newline='') as f:
            w = csv.writer(f); w.writerow(['date', 'value']); w.writerows(rows)
        s['last_obs'] = rows[-1][0]; s['last_checked'] = today; ok += 1
        print(f'{s["id"]}: {len(rows)} observations, last {rows[-1][0]} = {rows[-1][1]}')
    if ok: meta['refreshed'] = today
    (out / 'series.json').write_text(json.dumps(meta, ensure_ascii=False, indent=1) + '\n')
    print(f'{ok} series refreshed, {failed} failed.')
    sys.exit(1 if failed and not ok else 0)


if __name__ == '__main__':
    main()
