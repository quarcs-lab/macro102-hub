"""Download the Macro Tracker series again and rewrite data/tracker/ (tracker.html is built from those files).

The series are listed in data/tracker/series.json. Each one is fetched from its public source with no API key:
  method "fred"       FRED's CSV download (fredgraph.csv), monthly; `opts` adds FRED options such as fq/fam/transformation
  method "worldbank"  the World Bank API (api.worldbank.org/v2), annual
  method "manual"     typed in by hand from a named source (press reports of official data); never downloaded here.
                      Update its CSV and its `last_checked` date in series.json when the weekly digest finds new figures.
A series that fails to download keeps its old file, and the script says so. It exits with an error only if every
download failed. Run it where those two hosts can be reached, e.g. GitHub Actions (.github/workflows/tracker-refresh.yml):

    python3 scripts/refresh_tracker.py            # rewrite data/tracker/
    python3 scripts/refresh_tracker.py --out DIR  # write to DIR instead (a dry run)
"""
import argparse, csv, datetime, io, json, shutil, sys, urllib.parse, urllib.request
from pathlib import Path

R = Path(__file__).resolve().parents[1]
UA = {'User-Agent': 'macro102-hub-tracker/1.0 (+https://quarcs-lab.github.io/macro102-hub/tracker.html)'}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read().decode('utf-8')


def fred(s, start):
    q = {'id': s['code'], 'cosd': start, **s.get('opts', {})}
    text = get('https://fred.stlouisfed.org/graph/fredgraph.csv?' + urllib.parse.urlencode(q))
    rows = list(csv.reader(io.StringIO(text)))
    out = []
    for row in rows[1:]:
        if len(row) < 2 or row[1].strip() in ('', '.'): continue
        out.append((row[0][:7], round(float(row[1]), 4)))   # monthly: keep YYYY-MM
    return out


def worldbank(s, start):
    q = {'format': 'json', 'per_page': 200, 'date': f'{start[:4]}:{datetime.date.today().year}'}
    data = json.loads(get(f'https://api.worldbank.org/v2/country/{s["country"]}/indicator/{s["code"]}?' + urllib.parse.urlencode(q)))
    scale = s.get('scale', 1)
    return sorted((row['date'], round(row['value'] / scale, 4)) for row in data[1] if row['value'] is not None)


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
