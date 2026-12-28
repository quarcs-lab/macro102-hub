"""The international economy in the Macro Tracker and in the weekly digest: two small tables made from data/tracker/.

  fx_table(root)   the latest day of each exchange rate, and how much value the currency gained or lost against the dollar in
                   a week, a month and a year (fx_daily.json; the Chilean peso from its monthly average and
                   the boliviano from the central bank's reference rate)
  bop_table(root)  the latest current account of each economy, the quarter before and the same quarter a year earlier
  table_html(t)    either one as an HTML table

scripts/build_tracker.py shows both on tracker.html. For a digest, write the week's reading in data/digests.json (the field
`international`, described in its schema) and put the section into the digest's page, after the Chile case:

    python3 scripts/international.py digests/2027-01-04/index.html

The numbers of the tables are written into the page and stay as they were that week. Running it again replaces the section.
Needs only Python's standard library.
"""
import csv, datetime, html, json, re, sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
CURRENCIES = [('EUR_USD', 'Euro', 4), ('JPY_USD', 'Japanese yen', 2), ('CN_FX', 'Chinese yuan', 4)]   # in fx_daily.json
MONTHLY = [('CL_FX', 'Chilean peso', 1)]   # no free daily source: the monthly average
ACCOUNTS = [('CA_US', 'United States'), ('CA_EA', 'Euro area'), ('CA_JP', 'Japan'), ('CA_CN', 'China'), ('CA_CL', 'Chile'), ('CA_BO', 'Bolivia')]
MARK = ('<!-- INTERNATIONAL: scripts/international.py -->', '<!-- /INTERNATIONAL -->')
esc = lambda s: html.escape(str(s), quote=True)


def rows(root, sid):
    with open(root / f'data/tracker/{sid}.csv') as f: return [(r['date'], float(r['value'])) for r in csv.DictReader(f) if r['value']]


def label(d):
    if len(d) == 10: return f'{int(d[8:])} {MONTHS[int(d[5:7]) - 1]} {d[:4]}'
    if d[5:6] == 'Q': return f'{d[5:]} {d[:4]}'
    return f'{MONTHS[int(d[5:7]) - 1]} {d[:4]}' if len(d) == 7 else d


def gain(now, then):   # the change of the currency's own value in dollars: +1% is a stronger currency
    return None if then is None else 100 * (then / now - 1)


def signed(v, digits=1, unit='%'):
    if v is None: return '–'
    v = round(v, digits)
    return f'{"+" if v > 0 else "−" if v < 0 else ""}{abs(v):.{digits}f}{unit}'


def back(series, day):   # the last value on or before a day
    old = [v for d, v in series if d <= day]
    return old[-1] if old else None


def month_shift(d, n):
    k = int(d[:4]) * 12 + int(d[5:7]) - 1 + n; return f'{k // 12}-{k % 12 + 1:02d}'


def fx_table(root=R):
    daily = json.loads((root / 'data/tracker/fx_daily.json').read_text())['rates']; body = []
    for sid, name, digits in CURRENCIES:
        s = daily[sid]; day, now = s[-1]; D = datetime.date.fromisoformat(day)
        then = [back(s, (D - datetime.timedelta(days=n)).isoformat()) for n in (7, 30, 365)]
        body.append([name, f'{now:,.{digits}f}', label(day)] + [signed(gain(now, x)) for x in then])
    for sid, name, digits in MONTHLY:
        s = dict(rows(root, sid)); m = max(s); now = s[m]
        body.append([name, f'{now:,.{digits}f}', f'{label(m)} average', '–', signed(gain(now, s.get(month_shift(m, -1)))), signed(gain(now, s.get(month_shift(m, -12))))])
    ref = rows(root, 'BOL_FX_REF'); m, now = ref[-1]; seen = dict(ref); peg = dict(rows(root, 'BOL_FX'))   # the reference rate is typed in; a year ago it was the peg
    body.append(['Boliviano (official)', f'{now:,.2f}', label(m), '–', signed(gain(now, seen.get(month_shift(m, -1)))), signed(gain(now, seen.get(month_shift(m, -12), peg.get(str(int(m[:4]) - 1)))))])
    return {'head': ['Currency', 'Per dollar', 'Date', '1 week', '1 month', '1 year'], 'body': body, 'signs': (3, 4, 5)}


def bop_table(root=R):
    body = []
    for sid, name in ACCOUNTS:
        s = rows(root, sid); d, now = s[-1]; back_year = 1 if len(d) == 4 else 4
        body.append([name, signed(now, 1, ''), label(d), signed(s[-2][1], 1, '') if len(d) > 4 else '–', signed(s[-1 - back_year][1], 1, '')])
    return {'head': ['Economy', 'Current account', 'Period', 'Quarter before', 'Year before'], 'body': body, 'signs': ()}


def table_html(t):
    def cell(i, v):
        cls = 'num' + (' up' if i in t['signs'] and v[0] == '+' else ' down' if i in t['signs'] and v[0] == '−' else '')
        return f'<th scope="row">{esc(v)}</th>' if i == 0 else f'<td class="{cls}" data-l="{esc(t["head"][i])}">{esc(v)}</td>'
    return ('<table class="intl-table"><thead><tr>' + ''.join(f'<th scope="col">{esc(h)}</th>' for h in t['head']) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(cell(i, v) for i, v in enumerate(r)) + '</tr>' for r in t['body']) + '</tbody></table>')
