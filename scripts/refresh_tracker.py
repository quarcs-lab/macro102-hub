"""Download the Macro Tracker series again and rewrite data/tracker/ (tracker.html is built from those files).

The series are listed in data/tracker/series.json. Each one is fetched from its public source with no API key:
  method "fred"       FRED, monthly; `opts` holds FRED options (fq/fam/transformation) and
                      `scale` divides the values (1e9 turns dollars into billions). With the environment variable
                      FRED_API_KEY set (a free key; in GitHub Actions the repository secret FRED_API_KEY) it uses FRED's
                      official API; without it, the CSV download (fredgraph.csv), which FRED may refuse from cloud machines
  method "worldbank"  the World Bank API (api.worldbank.org/v2), annual
  method "oecd"       the OECD Data API (sdmx.oecd.org), quarterly balance of payments; `flow` is the dataflow and `key` the
                      series key, its dimensions joined by dots. Series of one flow and unit share one request (see oecd())
  method "eurostat"   the Eurostat API; `code` is the dataset and `filters` its dimensions (one series)
  method "bigmac"     The Economist's open data on GitHub, twice a year: the raw Big Mac index against the dollar, in percent;
                      `code` is the economy. The prices behind it go to data/tracker/big_mac.csv, for the table of the page
  method "derived"    computed here from other series of the tracker, after the downloads: `calc` is
                      {"op": "difference", "a": ID, "b": ID} (a minus b), or {"op": "dollar_value", "of": ID, "base": YEAR}
                      (the dollar value of a currency quoted per dollar, its average in the base year = 100)
  method "manual"     typed in by hand from a named source (press reports of official data); never downloaded here.
                      Update its CSV and its `last_checked` date in series.json when the weekly digest finds new figures.
A FRED series with "percent_of": "GDP" is a quarterly flow shown as a percentage of the GDP of the same quarter.
A FRED series with "inverse": true is turned upside down (dollars per euro become euros per dollar).
The latest daily exchange rates (`daily` in series.json) go to data/tracker/fx_daily.json, about 13 months of them, so the
page and the weekly digest can say what moved in the last week.
A series may list `corrections`: single values its source has wrong, replaced from a better source (see corrected()).
A series that fails to download keeps its old file, and the script says so. It exits with an error only if every
download failed. Run it where those hosts can be reached, e.g. GitHub Actions (.github/workflows/tracker-refresh.yml):

    python3 scripts/refresh_tracker.py            # rewrite data/tracker/
    python3 scripts/refresh_tracker.py --out DIR  # write to DIR instead (a dry run)
"""
import argparse, csv, datetime, io, json, os, shutil, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

R = Path(__file__).resolve().parents[1]
UA = {'User-Agent': 'macro102-hub-tracker/1.0 (+https://quarcs-lab.github.io/macro102-hub/tracker.html)'}


def get(url, tries=3):
    for i in range(tries):   # a source that is slow or busy gets another chance; a refusal (HTTP 4xx) does not
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=45) as r:
                return r.read().decode('utf-8')
        except urllib.error.HTTPError as e:
            if e.code < 500 or i == tries - 1: raise
        except OSError:
            if i == tries - 1: raise
        time.sleep(3 * (i + 1))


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
    turn = (lambda v: 1 / v) if s.get('inverse') else (lambda v: v)
    when = lambda d: d if s.get('keep_day') else f'{d[:4]}-Q{(int(d[5:7]) + 2) // 3}' if s.get('frequency') == 'quarterly' else d[:7]   # monthly: keep YYYY-MM
    rows = [(when(d), round(turn(float(v)) / scale, 4)) for d, v in pairs if v.strip() not in ('', '.')]
    if s.get('percent_of'):   # a quarterly flow in US$ billion as a percentage of GDP, which FRED gives at an annual rate
        gdp = dict(fred({'code': s['percent_of'], 'frequency': 'quarterly'}, start))
        rows = [(d, round(400 * v / gdp[d], 4)) for d, v in rows if d in gdp]
    return rows


def worldbank(s, start):
    q = {'format': 'json', 'per_page': 200, 'date': f'{start[:4]}:{datetime.date.today().year}'}
    data = json.loads(get(f'https://api.worldbank.org/v2/country/{s["country"]}/indicator/{s["code"]}?' + urllib.parse.urlencode(q)))
    scale = s.get('scale', 1)
    return sorted((row['date'], round(row['value'] / scale, 4)) for row in data[1] if row['value'] is not None)


OECD_DIMS = ['REF_AREA', 'COUNTERPART_AREA', 'MEASURE', 'ACCOUNTING_ENTRY', 'FS_ENTRY', 'FREQ', 'UNIT_MEASURE', 'ADJUSTMENT']
_oecd = {}


def oecd(s, start):
    """One request serves every series with the same flow, unit and adjustment (the OECD limits how many requests an
    address may make in an hour), then the rows of this series are picked out."""
    group = lambda x: (x['flow'], tuple(x['key'].split('.')[3:]))
    if group(s) not in _oecd:
        keys = [x['key'].split('.') for x in META['series'] if x['method'] == 'oecd' and group(x) == group(s)]
        key = '.'.join('+'.join(sorted({k[i] for k in keys})) for i in range(len(OECD_DIMS)))
        q = {'startPeriod': f'{start[:4]}-Q1', 'dimensionAtObservation': 'AllDimensions', 'format': 'csvfile'}
        text = get(f'https://sdmx.oecd.org/public/rest/data/{s["flow"]}/{key}?' + urllib.parse.urlencode(q))
        _oecd[group(s)] = list(csv.DictReader(io.StringIO(text.lstrip('\ufeff'))))
    want = dict(zip(OECD_DIMS, s['key'].split('.')))
    scale = s.get('scale', 1)
    # OBS_VALUE comes in the unit multiplier of the source (millions for amounts), which `scale` takes into account
    return sorted((r['TIME_PERIOD'], round(float(r['OBS_VALUE']) / scale, 4)) for r in _oecd[group(s)]
                  if r['OBS_VALUE'] and all(r[d] == v for d, v in want.items()))


def eurostat(s, start):
    q = {'format': 'JSON', 'lang': 'en', 'sinceTimePeriod': f'{start[:4]}-Q1', **s['filters']}
    data = json.loads(get(f'https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/{s["code"]}?' + urllib.parse.urlencode(q)))
    size = dict(zip(data['id'], data['size']))
    if any(n != 1 for d, n in size.items() if d != 'time'): raise ValueError(f'the filters leave more than one series: {size}')
    times = {i: t for t, i in data['dimension']['time']['category']['index'].items()}
    return sorted((times[int(i)], round(v / s.get('scale', 1), 4)) for i, v in data['value'].items() if v is not None)


BIG_MAC = 'https://raw.githubusercontent.com/TheEconomist/big-mac-data/master/output-data/big-mac-full-index.csv'
_big_mac = []


def big_mac_rows():
    """The Economist's file, downloaded once: one row per release and economy."""
    if not _big_mac:
        rows = list(csv.DictReader(io.StringIO(get(BIG_MAC).lstrip('\ufeff'))))
        lost = {'date', 'iso_a3', 'local_price', 'dollar_price', 'USD_raw', 'USD_adjusted'} - set(rows[0] if rows else {})
        if lost: raise ValueError(f'the file has no column {", ".join(sorted(lost))}')
        _big_mac.extend(sorted(rows, key=lambda r: r['date']))
    return _big_mac


def bigmac(s, start):
    return [(r['date'][:7], round(100 * float(r['USD_raw']), 4)) for r in big_mac_rows() if r['iso_a3'] == s['code'] and r['USD_raw'] and r['date'] >= start]


def big_mac_table(meta, out):
    """The prices behind the index, every release of the economies of the page (data/tracker/big_mac.csv)."""
    try:
        who = {x['code']: x for x in meta['big_mac']}; pct = lambda v: round(100 * float(v), 2) if v else ''
        rows = [[r['date'][:7], who[r['iso_a3']]['economy'], who[r['iso_a3']]['currency'], round(float(r['local_price']), 2), round(float(r['dollar_price']), 4), pct(r['USD_raw']), pct(r['USD_adjusted'])]
                for r in big_mac_rows() if r['iso_a3'] in who and r['date'] >= meta['start']]
        if not rows: raise ValueError('no observations')
    except Exception as e:
        print(f'WARNING Big Mac prices: download failed, kept the old file ({e})'); return
    with open(out / 'big_mac.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['date', 'economy', 'currency', 'local_price', 'dollar_price', 'index_percent', 'adjusted_index_percent']); w.writerows(rows)
    print(f'Big Mac prices: {len(rows)} rows, last {rows[-1][0]}')


def saved(folder, sid):
    with open(folder / f'{sid}.csv') as f: return [(r['date'], float(r['value'])) for r in csv.DictReader(f) if r['value']]


def derived(s, folder):
    c = s['calc']
    if c['op'] == 'difference':
        b = dict(saved(folder, c['b']))
        return [(d, round(v - b[d], 4)) for d, v in saved(folder, c['a']) if d in b]
    if c['op'] == 'dollar_value':
        rows = [(d, 1 / v) for d, v in saved(folder, c['of'])]
        base = [v for d, v in rows if d.startswith(str(c['base']))]
        return [(d, round(100 * v * len(base) / sum(base), 4)) for d, v in rows]
    raise ValueError(f'unknown calculation {c["op"]}')


def daily_rates(meta, out):
    """The last 13 months of daily exchange rates, for "what moved this week" (data/tracker/fx_daily.json)."""
    start = (datetime.date.today() - datetime.timedelta(days=400)).isoformat(); file = out / 'fx_daily.json'
    old = json.loads(file.read_text())['rates'] if file.is_file() else {}
    rates = {}
    for r in meta.get('daily', []):
        try:
            rows = fred({**r, 'keep_day': True}, start)
            if not rows: raise ValueError('no observations')
            rates[r['id']] = rows; print(f'daily {r["id"]}: {len(rows)} days, last {rows[-1][0]} = {rows[-1][1]}')
        except Exception as e:
            print(f'WARNING daily {r["id"]}: download failed, kept the old values ({e})')
            if r['id'] in old: rates[r['id']] = old[r['id']]
    if rates: file.write_text(json.dumps({'about': 'Daily exchange rates per U.S. dollar, last 13 months: noon buying rates in New York (Federal Reserve, release H.10, via FRED). Written by scripts/refresh_tracker.py.', 'rates': rates}, separators=(',', ':')) + '\n')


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
    global META
    META = meta = json.loads((src / 'series.json').read_text())
    today = datetime.date.today().isoformat(); ok = failed = 0
    for s in sorted(meta['series'], key=lambda x: x['method'] == 'derived'):   # derived series last: they need the others
        if s['method'] == 'manual': continue
        try:
            if s['method'] == 'derived': rows = derived(s, out)
            else: rows = {'fred': fred, 'worldbank': worldbank, 'oecd': oecd, 'eurostat': eurostat, 'bigmac': bigmac}[s['method']](s, meta['start'])
            if not rows: raise ValueError('no observations')
            rows = corrected(s, rows)
        except Exception as e:
            print(f'WARNING {s["id"]}: download failed, kept the old file ({e})'); failed += 1; continue
        with open(out / f'{s["id"]}.csv', 'w', newline='') as f:
            w = csv.writer(f); w.writerow(['date', 'value']); w.writerows(rows)
        s['last_obs'] = rows[-1][0]; s['last_checked'] = today; ok += 1
        print(f'{s["id"]}: {len(rows)} observations, last {rows[-1][0]} = {rows[-1][1]}')
    daily_rates(meta, out)
    big_mac_table(meta, out)
    if ok: meta['refreshed'] = today
    (out / 'series.json').write_text(json.dumps(meta, ensure_ascii=False, indent=1) + '\n')
    print(f'{ok} series refreshed, {failed} failed.')
    sys.exit(1 if failed and not ok else 0)


if __name__ == '__main__':
    main()
