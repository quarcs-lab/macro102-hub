"""The international economy in the Macro Tracker and in the weekly digest: two small tables made from data/tracker/.

  fx_table(root)   the latest day of each exchange rate, and how much value the currency gained or lost against the dollar in
                   a week, a month and a year (fx_daily.json; the Chilean peso from its monthly average and
                   the boliviano from the central bank's reference rate)
  bop_table(root)  the latest current account of each economy, the quarter before and the same quarter a year earlier
  big_mac_table(root)    the latest release of the Big Mac index (big_mac.csv), for tracker.html only
  big_mac_example(root)  the same release as a worked example of the law of one price: yen per dollar
  table_html(t)    any of them as an HTML table

scripts/build_tracker.py shows both on tracker.html. For a digest, write the week's reading in data/digests.json (the field
`international`, described in its schema) and put the section into the digest's page, after the Chile case:

    python3 scripts/international.py --tables                        # print this week's numbers, to write from
    python3 scripts/international.py digests/2027-01-04/index.html   # write the section into the page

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
        body.append([name, f'{now:,.{digits}f}', f'{label(m)} avg.', '–', signed(gain(now, s.get(month_shift(m, -1)))), signed(gain(now, s.get(month_shift(m, -12))))])
    ref = rows(root, 'BOL_FX_REF'); m, now = ref[-1]; seen = dict(ref); peg = dict(rows(root, 'BOL_FX'))   # the reference rate is typed in; a year ago it was the peg
    body.append(['Boliviano (official)', f'{now:,.2f}', label(m), '–', signed(gain(now, seen.get(month_shift(m, -1)))), signed(gain(now, seen.get(month_shift(m, -12), peg.get(str(int(m[:4]) - 1)))))])
    return {'head': ['Currency', 'Per dollar', 'Date', '1 week', '1 month', '1 year'], 'body': body, 'signs': (3, 4, 5)}


def bop_table(root=R):
    body = []
    for sid, name in ACCOUNTS:
        s = rows(root, sid); d, now = s[-1]; back_year = 1 if len(d) == 4 else 4
        body.append([name, signed(now, 1, ''), label(d), signed(s[-2][1], 1, '') if len(d) > 4 else '–', signed(s[-1 - back_year][1], 1, '')])
    return {'head': ['Economy', 'Current account', 'Period', 'Quarter before', 'Year before'], 'body': body, 'signs': ()}


def big_mac(root):   # the releases of big_mac.csv: {date: {economy: row}}
    out = {}
    with open(root / 'data/tracker/big_mac.csv') as f:
        for r in csv.DictReader(f): out.setdefault(r['date'], {})[r['economy']] = r
    return out


def month_name(m): return datetime.date(int(m[:4]), int(m[5:7]), 1).strftime('%B %Y')


def price(r): v = float(r['local_price']); return f'{v:,.0f} {r["currency"]}' if r['currency'] in ('yen', 'pesos') else f'{v:,.2f} {r["currency"]}'


def big_mac_table(root=R):
    all_ = big_mac(root); m = max(all_); old = all_.get(month_shift(m, -12), {}); pct = lambda r, k: signed(float(r[k])) if r and r[k] else '–'
    body = [[e, price(r), f'{float(r["dollar_price"]):.2f}'] + (['base'] * 3 if e == 'United States' else [pct(r, 'index_percent'), pct(old.get(e), 'index_percent'), pct(r, 'adjusted_index_percent')])
            for e, r in all_[m].items()]
    order = [e for e in ('United States', 'Euro area', 'Japan', 'China', 'Chile') if e in all_[m]]
    body.sort(key=lambda r: order.index(r[0]))
    return {'head': ['Economy', 'Price', 'In dollars', 'Index', 'Year before', 'Income-adjusted'], 'body': body, 'signs': (), 'date': month_name(m)}


def big_mac_example(root=R):
    all_ = big_mac(root); m = max(all_); us, jp = all_[m]['United States'], all_[m]['Japan']
    local, usd = float(jp['local_price']), float(us['local_price']); gap = float(jp['index_percent'])
    return {'date': month_name(m), 'yen': price(jp), 'usd': f'{usd:.2f}', 'ppp': f'{local / usd:.1f}', 'market': f'{local / float(jp["dollar_price"]):.1f}', 'gap': f'{abs(gap):.1f}', 'cheaper': gap < 0}


def table_html(t):
    def cell(i, v):
        cls = 'num' + (' up' if i in t['signs'] and v[0] == '+' else ' down' if i in t['signs'] and v[0] == '−' else '')
        return f'<th scope="row">{esc(v)}</th>' if i == 0 else f'<td class="{cls}" data-l="{esc(t["head"][i])}">{esc(v)}</td>'
    return ('<table class="intl-table intl-' + str(len(t['head']) - 1) + '"><thead><tr>' + ''.join(f'<th scope="col">{esc(h)}</th>' for h in t['head']) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(cell(i, v) for i, v in enumerate(r)) + '</tr>' for r in t['body']) + '</tbody></table>')


def section_html(d, root=R):
    """The international section of one digest: its entry in data/digests.json, with the two tables as they stand today."""
    x = d['international']; book = 'https://quarcs-lab.github.io/macro102-site/notebooks/'
    c19, c20 = book + 'ch19-international-trade.html', book + 'ch20-exchange-rates-and-international-finance.html'
    src = '; '.join(f'<a href="{esc(s["url"])}">{esc(s["title"])}</a>' for s in x['sources'])
    D = datetime.date.fromisoformat(x['sources_checked'])
    return f'''{MARK[0]}
<section class="band intl" id="international">
<div class="in">
<div class="case-head"><div class="kicker">International economy · Chapters 19 and 20 · every week</div>
<h2>{esc(x["headline"])}</h2></div>
<div class="grid2">
<div><h3>Exchange rates: what moved</h3><p>{esc(x["exchange_rates"])}</p>
{table_html(fx_table(root))}
<p class="note">Units of each currency per U.S. dollar, so a higher number is a weaker currency. The changes show how much value the currency gained (+) or lost (−) against the dollar.</p></div>
<div><h3>Balance of payments: latest releases</h3><p>{esc(x["balance_of_payments"])}</p>
{table_html(bop_table(root))}
<p class="note">Current account, percent of GDP, seasonally adjusted. Above zero, the country lends to the rest of the world; below zero, it borrows.</p></div>
</div>
<div class="layers">
<div class="layer"><h4>What the book says</h4><p>In the short run a currency follows interest rates and expectations: see <a href="{c20}#exchange-rates-in-the-short-run-uncovered-interest-parity">uncovered interest parity</a>. The current account is net exports plus the income on foreign assets, and it equals net lending: see <a href="{c19}#net-foreign-assets-and-the-intertemporal-budget-constraint">net foreign assets</a>.</p></div>
<div class="layer r"><h4>Our reading</h4><p>{esc(x["model_says"])}</p></div>
<div class="layer d"><h4>What to watch</h4><p>{esc(x["watch"])}</p></div>
</div>
<p class="src">Charts of every series: <a href="../../tracker.html#international">Macro Tracker, international economy</a>. Tables: Federal Reserve, BEA, OECD, Eurostat, World Bank and Banco Central de Bolivia, from the tracker. News: {src}. Sources checked on {D.day} {MONTHS[D.month - 1]} {D.year}.</p>
</div>
</section>
{MARK[1]}
'''


def put(page, d, root=R):
    """The digest's page with the section after the Chile case (or where the section already stands), and its menu link."""
    new = section_html(d, root)
    if MARK[0] in page: page = page[:page.index(MARK[0])] + new.rstrip('\n') + page[page.index(MARK[1]) + len(MARK[1]):]
    else:
        i = page.find('<section', page.find('id="chile"')); assert i > 0, 'no section after the Chile case'
        cut = page.rfind('</section>', 0, i) + len('</section>'); page = page[:cut] + '\n\n' + new + page[cut:]
    if 'href="#international"' not in page:
        page, n = re.subn(r'(<a href="#chile">.*?</a>)', r'\1<a href="#international">International economy</a>', page, count=1); assert n, 'no menu link to the Chile case'
    return page


if __name__ == '__main__':
    if '--tables' in sys.argv:   # the two tables as text, to write from
        for t in (fx_table(), bop_table()): print('\n'.join(' | '.join(r) for r in [t['head']] + t['body']) + '\n')
        sys.exit()
    entries = {d['id']: d for d in json.loads((R / 'data/digests.json').read_text())['digests']}
    for f in map(Path, sys.argv[1:]):
        d = entries.get(f.resolve().parent.name)
        if not d or not d.get('international'): sys.exit(f'{f}: write the field international of this digest in data/digests.json first')
        f.write_text(put(f.read_text(), d)); print('international section written in', f)
