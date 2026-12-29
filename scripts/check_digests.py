"""Check the weekly macro digests and the Macro Tracker before a pull request is merged.

Errors (exit 1): a missing field in data/digests.json, a missing translation, a notebook that is missing or not a
notebook, a Colab link that does not open the repository's notebook, a follow-up that points nowhere, a local link on a
hosted digest page that leads nowhere, or a tracker series without its data file.
Warnings (exit 0): an outside link that does not answer (some news sites turn away automated checks, so look at it by
hand), and tracker data that look stale. In GitHub Actions they show as annotations on the pull request.

    python3 scripts/check_digests.py            # everything that needs no network
    python3 scripts/check_digests.py --remote   # also request every outside link on the hosted digest pages
    python3 scripts/check_digests.py --today 2026-12-28   # judge freshness as of another day
"""
import argparse, concurrent.futures, csv, datetime, html, html.parser, json, os, re, sys, urllib.parse, urllib.request
from pathlib import Path

R = Path(__file__).resolve().parents[1]
p = argparse.ArgumentParser(); p.add_argument('--remote', action='store_true'); p.add_argument('--today')
a = p.parse_args()
TODAY = datetime.date.fromisoformat(a.today) if a.today else datetime.date.today()
GH = os.environ.get('GITHUB_ACTIONS') == 'true'
errors, warnings = [], []
COLAB = 'https://colab.research.google.com/github/quarcs-lab/macro102-hub/blob/main/'
ECONOMIES = ['World', 'U.S.', 'Japan', 'China', 'Bolivia', 'Chile']   # the biggest economies first, then the developing countries; Chile and China from 21 Dec 2026 (issues #15, #18 and #22)
VERDICTS = {'held', 'partly held', 'did not hold', 'too early to tell'}
DIGEST_FIELDS = ['id', 'week', 'title', 'summary', 'page', 'notebook', 'colab', 'cases']
CASE_FIELDS = ['economy', 'headline', 'chapters', 'model', 'model_says', 'takeaway', 'prediction', 'sources_checked', 'i18n']
INTL_FROM = '2027-01-04'   # every digest from this one on has the international economy section
INTL_TEXTS = ['headline', 'exchange_rates', 'balance_of_payments', 'model_says']
FOLLOWUP_FIELDS = ['of', 'economy', 'prediction', 'outcome', 'verdict', 'lesson', 'sources_checked']


def date_ok(value):
    try: return datetime.date.fromisoformat(value)
    except (TypeError, ValueError): return None


# 1. data/digests.json
chapters = {r['id'] for r in json.loads((R / 'data/resources.json').read_text())}
digests = json.loads((R / 'data/digests.json').read_text())['digests']
ids = [d.get('id') for d in digests]
if ids != sorted(ids, reverse=True): errors.append('data/digests.json: digests must be listed newest first')
if len(set(ids)) != len(ids): errors.append('data/digests.json: a digest id appears twice')
for d in digests:
    where = f'data/digests.json {d.get("id")}'
    for k in DIGEST_FIELDS:
        if not d.get(k): errors.append(f'{where}: missing {k}')
    if not date_ok(d.get('id')): errors.append(f'{where}: id must be a date, YYYY-MM-DD')
    if d.get('page') != f'digests/{d.get("id")}/': errors.append(f'{where}: page must be digests/{d.get("id")}/')
    page = R / d.get('page', '') / 'index.html'
    if not page.is_file(): errors.append(f'{where}: {d.get("page")}index.html is missing')
    elif 'assets/digest-page.css' not in page.read_text(): errors.append(f'{where}: {d["page"]}index.html lacks the site style; run python3 scripts/style_digest_page.py {d["page"]}index.html')
    nb = R / d.get('notebook', 'missing')
    if d.get('notebook') != f'digests/{d.get("id")}/notebook.ipynb': errors.append(f'{where}: notebook must be digests/{d.get("id")}/notebook.ipynb')
    elif not nb.is_file(): errors.append(f'{where}: {d["notebook"]} is missing')
    else:
        try:
            n = json.loads(nb.read_text())
            if n.get('nbformat') != 4 or not n.get('cells'): errors.append(f'{d["notebook"]}: not an nbformat 4 notebook with cells')
        except ValueError as e: errors.append(f'{d["notebook"]}: not valid JSON ({e})')
    if d.get('notebook') and d.get('colab') != COLAB + d['notebook']: errors.append(f'{where}: colab must be {COLAB}{d["notebook"]}')
    cases = d.get('cases', [])
    if [c.get('economy') for c in cases] != ECONOMIES: errors.append(f'{where}: cases must be {", ".join(ECONOMIES)}, in that order')
    for c in cases:
        cw = f'{where} {c.get("economy")}'
        for k in CASE_FIELDS:
            if not c.get(k): errors.append(f'{cw}: missing {k}')
        for ch in c.get('chapters', []):
            if ch not in chapters: errors.append(f'{cw}: unknown chapter {ch}')
        checked = date_ok(c.get('sources_checked'))
        if c.get('sources_checked') and not checked: errors.append(f'{cw}: sources_checked must be YYYY-MM-DD')
        elif checked and checked > TODAY: errors.append(f'{cw}: sources_checked is in the future')
        for lang in ('es', 'ja'):
            t = (c.get('i18n') or {}).get(lang, {})
            for k in ('headline', 'model_says', 'takeaway'):
                if not t.get(k): errors.append(f'{cw}: missing {lang} {k}')
            if lang == 'ja' and t.get('headline') and not re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', t['headline']): errors.append(f'{cw}: the ja headline has no Japanese text')
    # the international economy section: its fields, its translations, and its place in the digest's page
    x = d.get('international'); iw = f'{where} international'
    if not x and str(d.get('id')) >= INTL_FROM: errors.append(f'{where}: missing international (exchange rates and the balance of payments); see the schema and the README, "To add a week"')
    if x:
        for k in INTL_TEXTS + ['watch', 'chapters', 'sources', 'sources_checked', 'i18n']:
            if not x.get(k): errors.append(f'{iw}: missing {k}')
        for ch in x.get('chapters', []):
            if ch not in chapters: errors.append(f'{iw}: unknown chapter {ch}')
        if len(x.get('sources', [])) < 2 or any(not s.get('title') or not str(s.get('url', '')).startswith('https://') for s in x.get('sources', [])): errors.append(f'{iw}: sources needs at least two {{title, url}}, one for the exchange rates and one for the balance of payments')
        if not date_ok(x.get('sources_checked')): errors.append(f'{iw}: sources_checked must be YYYY-MM-DD')
        elif date_ok(x['sources_checked']) > TODAY: errors.append(f'{iw}: sources_checked is in the future')
        for lang in ('es', 'ja'):
            t = (x.get('i18n') or {}).get(lang, {})
            for k in INTL_TEXTS:
                if not t.get(k): errors.append(f'{iw}: missing {lang} {k}')
            if lang == 'ja' and t.get('headline') and not re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', t['headline']): errors.append(f'{iw}: the ja headline has no Japanese text')
        shown = page.read_text() if page.is_file() else ''
        if shown and (shown.count('id="international"') != 1 or 'href="#international"' not in shown): errors.append(f'{iw}: the page has no international section; run python3 scripts/international.py {d["page"]}index.html')
        elif shown and any(html.escape(str(x.get(k)), quote=True) not in shown for k in INTL_TEXTS + ['watch']): errors.append(f'{iw}: the page shows an older text; run python3 scripts/international.py {d["page"]}index.html again')
    for f in d.get('followups', []):
        fw = f'{where} follow-up {f.get("of")} {f.get("economy")}'
        for k in FOLLOWUP_FIELDS:
            if not f.get(k): errors.append(f'{fw}: missing {k}')
        earlier = next((x for x in digests if x.get('id') == f.get('of')), None)
        if not earlier or earlier['id'] >= d['id']: errors.append(f'{fw}: of must name an earlier digest')
        elif f.get('economy') not in [c.get('economy') for c in earlier.get('cases', [])]: errors.append(f'{fw}: that digest has no {f.get("economy")} case')
        if f.get('verdict') not in VERDICTS: errors.append(f'{fw}: verdict must be one of {sorted(VERDICTS)}')
        if f.get('sources_checked') and not date_ok(f['sources_checked']): errors.append(f'{fw}: sources_checked must be YYYY-MM-DD')

# 2. links on the hosted digest pages
class Links(html.parser.HTMLParser):
    def __init__(self): super().__init__(); self.links = set()
    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ('href', 'src') and v and '${' not in v: self.links.add(v)

outside = {}
for d in digests:
    page = R / d.get('page', '') / 'index.html'
    if not page.is_file(): continue
    parser = Links(); parser.feed(page.read_text())
    for link in parser.links:
        u = urllib.parse.urlsplit(link)
        if u.scheme in ('http', 'https'): outside.setdefault(link, set()).add(d['page']); continue
        if u.scheme or link.startswith('#') or link.startswith('//'): continue
        if not (page.parent / urllib.parse.unquote(u.path)).resolve().exists(): errors.append(f'{d["page"]}index.html: local link {link} leads nowhere')
    if '../../digest.html' not in parser.links: errors.append(f'{d["page"]}index.html: no link back to the Macro Digest page')
    if d.get('colab') and d['colab'] not in parser.links: warnings.append(f'{d["page"]}index.html: its Colab link is not {d["colab"]}')

if a.remote:
    SKIP = ('fonts.googleapis.com', 'fonts.gstatic.com')   # preconnect hosts, not pages
    OWN = ('https://github.com/quarcs-lab/macro102-hub/blob/main/', COLAB, 'https://quarcs-lab.github.io/macro102-hub/')
    def check(url):
        if urllib.parse.urlsplit(url).hostname in SKIP: return None
        for prefix in OWN:   # this site's own files: check them here, since they may not be on main or live yet
            if url.startswith(prefix):
                path = urllib.parse.unquote(url[len(prefix):].split('#')[0]) or 'index.html'
                target = R / path
                return None if target.is_file() or (target / 'index.html').is_file() else f'{url}: no file {path} in this repository'
        for method in ('HEAD', 'GET'):
            try:
                req = urllib.request.Request(url, method=method, headers={'User-Agent': 'Mozilla/5.0 (macro102-hub link check)'})
                with urllib.request.urlopen(req, timeout=25) as r:
                    if r.status < 400: return None
            except Exception as e:
                err = e
        return f'{url} did not answer ({err}); used on {", ".join(sorted(outside[url]))}'
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        warnings += [x for x in pool.map(check, sorted(outside)) if x]
    print(f'Requested {len(outside)} outside links on {len(digests)} hosted digest page(s).')

# 3. the Macro Tracker data
meta = json.loads((R / 'data/tracker/series.json').read_text())
series = {s['id']: s for s in meta['series']}
STALE_DAYS = {'monthly': 75, 'quarterly': 140, 'twice a year': 270, 'annual': 550}   # how far behind today the last observation may be (the January 2026 Big Mac index came out at the end of March)
for c in meta['charts']:
    for sid in c['series']:
        if sid not in series: errors.append(f'data/tracker/series.json: chart {c["id"]} uses unknown series {sid}')
for s in meta['series']:
    f = R / f'data/tracker/{s["id"]}.csv'
    if not f.is_file(): errors.append(f'data/tracker/{s["id"]}.csv is missing'); continue
    rows = [r for r in csv.DictReader(f.open()) if r.get('value') not in (None, '')]
    if not rows: errors.append(f'data/tracker/{s["id"]}.csv has no data'); continue
    last = rows[-1]['date']
    if last != s.get('last_obs'): errors.append(f'data/tracker/series.json: {s["id"]} last_obs is {s.get("last_obs")} but the file ends {last}')
    end = datetime.date(int(last[:4]), 12 if len(last) == 4 else int(last[6]) * 3 if last[5] == 'Q' else int(last[5:7]), 28)   # 2026, 2026-Q3 or 2026-09
    behind = (TODAY - end).days
    if behind > s.get('stale_days', STALE_DAYS[s['frequency']]) and not s.get('ended'):   # 'ended': the source itself stopped (e.g. Chile's OECD CPI)
        warnings.append(f'Macro Tracker: {s["name"]} ends {last} ({behind} days ago)' + ('; it is typed in by hand, so update it from its source' if s['method'] == 'manual' else '; check whether the source has newer data'))
    checked = date_ok(s.get('last_checked'))
    if not checked: errors.append(f'data/tracker/series.json: {s["id"]} needs last_checked (YYYY-MM-DD)')
    elif (TODAY - checked).days > 30: warnings.append(f'Macro Tracker: {s["name"]} was last checked {s["last_checked"]}')
refreshed = date_ok(meta.get('refreshed'))
if not refreshed or (TODAY - refreshed).days > 14:
    warnings.append(f'Macro Tracker: data last refreshed {meta.get("refreshed")}; run scripts/refresh_tracker.py (or the "Refresh the Macro Tracker" workflow)')

for w in warnings: print(f'::warning::{w}' if GH else f'WARNING: {w}')
for e in errors: print(f'::error::{e}' if GH else f'ERROR: {e}')
if errors: sys.exit(1)
print(f'PASS: {len(digests)} digest(s), {sum(len(d["cases"]) for d in digests)} cases in three languages, '
      f'{sum(len(d.get("followups", [])) for d in digests)} follow-up(s), {len(series)} tracker series; {len(warnings)} warning(s).')
