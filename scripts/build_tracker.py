# The Macro Tracker page (tracker.html): the series the weekly macro digests keep using, drawn as static SVG charts
# from data/tracker/ (one CSV per series, described in data/tracker/series.json). Run by build_site.py (exec, in its
# namespace: page, intro, esc, R, json, BOOK). scripts/refresh_tracker.py downloads the data again; this file only draws.
import csv as _csv, datetime as _dt, math as _math
TRACKER = json.loads((R / 'data/tracker/series.json').read_text())
TSERIES = {s['id']: s for s in TRACKER['series']}
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()


def tk_rows(sid):
    with open(R / f'data/tracker/{sid}.csv') as f:
        return [(r['date'], float(r['value'])) for r in _csv.DictReader(f) if r['value'] not in ('', None)]


def tk_x(date):   # a date as a year with fraction: a month or a quarter (2026-Q3) at its middle, a year at mid-year
    if date[5:6] == 'Q': return int(date[:4]) + (int(date[6]) - .5) / 4
    return int(date[:4]) + ((int(date[5:7]) - .5) / 12 if len(date) > 4 else .5)


def tk_label(date): return f'{date[5:]} {date[:4]}' if date[5:6] == 'Q' else f'{MONTHS[int(date[5:7]) - 1]} {date[:4]}' if len(date) > 4 else date


def tk_fmt(v, unit):
    return f'{v:,.1f}' if abs(v) >= 100 else f'{v:.2f}'


def tk_ticks(lo, hi, n=5):
    step = 10 ** _math.floor(_math.log10((hi - lo) / n or 1))
    for m in (1, 2, 2.5, 5, 10):
        if (hi - lo) / (step * m) <= n: step *= m; break
    t = _math.floor(lo / step) * step; out = []
    while t <= hi + 1e-9: out.append(round(t, 6)); t += step
    return out


def tk_color(c, sid, i):
    """The color class of a line. Charts of the two international groups color by economy (tk-c-us ...), or by order when
    the lines are parts of one total (tk-p1 ...); the other charts keep the rules by chart id in assets/tracker.css."""
    if c['group'] not in ('fx', 'bop'): return ''
    return f' tk-p{i}' if c.get('palette') == 'parts' else f' tk-c-{TSERIES[sid]["economy"]}'


TK_CODES = {'us': 'U.S.', 'ea': 'Euro', 'jp': 'Japan', 'cn': 'China', 'cl': 'Chile', 'bo': 'Bolivia'}   # names at the end of a line


def tk_spread(ys, gap, lo, hi):
    """Move labels apart so that they do not touch: positions at least `gap` apart, inside lo..hi, in the same order."""
    order = sorted(range(len(ys)), key=lambda k: ys[k]); out = list(ys)
    for a, b in zip(order, order[1:]): out[b] = max(out[b], out[a] + gap)
    if order and out[order[-1]] > hi:
        out[order[-1]] = hi
        for a, b in zip(reversed(order[:-1]), reversed(order)): out[a] = min(out[a], out[b] - gap)
    return out


def tk_chart(c):
    W, H, L, Rm, T, B = 720, 300, 52, 70 if c.get('labels') else 18, 14, 30
    data = {sid: [(d, v) for d, v in tk_rows(sid) if int(d[:4]) >= int(c['from'])] for sid in c['series']}
    xs = [tk_x(d) for rows in data.values() for d, _ in rows]; ys = [v for rows in data.values() for _, v in rows]
    x0, x1 = max(int(c['from']), int(min(xs))), max(xs) + .25   # start at 'from', or later if the data start later
    bars = c.get('kind') == 'bars'
    lo, hi = min(ys + ([0] if bars or min(ys) < 0 else [])), max(ys)
    pad = (hi - lo) * .06 or 1; ticks = tk_ticks(lo - (0 if bars and lo == 0 else pad), hi + pad)
    y0, y1 = ticks[0], ticks[-1]
    X = lambda x: L + (x - x0) / (x1 - x0) * (W - L - Rm)
    Y = lambda y: T + (y1 - y) / (y1 - y0) * (H - T - B)
    g = ''.join(f'<line class="tk-gl{" tk-zero" if t == 0 else ""}" x1="{L}" x2="{W - Rm}" y1="{Y(t):.1f}" y2="{Y(t):.1f}"/><text class="tk-ylab" x="{L - 8}" y="{Y(t) + 4:.1f}">{t:g}</text>' for t in ticks)
    span = x1 - x0; every = 1 if span <= 8 else 2 if span <= 16 else 5
    g += ''.join(f'<text class="tk-xlab" x="{X(yr):.1f}" y="{H - 8}">{yr}</text><line class="tk-tick" x1="{X(yr):.1f}" x2="{X(yr):.1f}" y1="{H - B}" y2="{H - B + 4}"/>' for yr in range(x0, int(x1) + 1) if yr % every == 0)
    marks = ''; ends = []
    for i, sid in enumerate(c['series'], 1):
        s, rows = TSERIES[sid], data[sid]; col = tk_color(c, sid, i)
        pts = [(X(tk_x(d)), Y(v), d, v) for d, v in rows]
        tip = lambda d, v: f'<title>{esc(s["name"])}, {tk_label(d)}: {tk_fmt(v, c["unit"])}</title>'
        if bars:
            w = max(4, (X(1) - X(0)) * .62)
            marks += ''.join(f'<rect class="tk-bar tk-s{i}" x="{x - w / 2:.1f}" y="{min(y, Y(0)):.1f}" width="{w:.1f}" height="{abs(Y(0) - y):.1f}">{tip(d, v)}</rect>' for x, y, d, v in pts)
            continue
        dashed = s['frequency'] == 'annual' or s['method'] == 'manual'
        if len(pts) > 1:
            marks += f'<polyline class="tk-line tk-s{i}{col}{" tk-dash" if dashed else ""}" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y, _, _ in pts)}"/>'
        marks += ''.join(f'<circle class="tk-pt tk-s{i}{col}{" tk-dot" if dashed else ""}" cx="{x:.1f}" cy="{y:.1f}" r="{4 if dashed else 3}">{tip(d, v)}</circle>' for x, y, d, v in pts)
        if c.get('labels'): ends.append((pts[-1][1], TK_CODES[s['economy']]))
    if c.get('table') == 'big_mac': ends.append((Y(0), 'U.S.'))   # the zero line is the U.S. price
    if ends:   # each line's name at its end, so a reader never needs color alone
        for y, (_, name) in zip(tk_spread([y for y, _ in ends], 14, T + 6, H - B - 4), ends): marks += f'<text class="tk-end" x="{W - Rm + 6}" y="{y + 4:.1f}">{name}</text>'
    latest = '; '.join(f'{TSERIES[sid]["name"]}: {tk_fmt(data[sid][-1][1], c["unit"])} in {tk_label(data[sid][-1][0])}' for sid in c['series'] if data[sid])
    svg = (f'<svg class="tk-svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="tk-{c["id"]}-t tk-{c["id"]}-d"><title id="tk-{c["id"]}-t">{esc(c["title"])}, {esc(c["unit"])}, {x0} to {tk_label(max((r[-1][0] for r in data.values() if r), key=tk_x))}</title>'
           f'<desc id="tk-{c["id"]}-d">Latest: {esc(latest)}.</desc>{g}<line class="tk-axis" x1="{L}" x2="{W - Rm}" y1="{H - B}" y2="{H - B}"/>{marks}</svg>')
    legend = ''
    for i, sid in enumerate(c['series'], 1):
        s, rows = TSERIES[sid], data[sid]
        tags = [s['frequency']] + (['typed in by hand'] if s['method'] == 'manual' else [])
        same = c['group'] in ('fx', 'bop') and s['frequency'] == TSERIES[c['series'][0]]['frequency']   # said once, beside the unit
        freq = '' if same else f'<span class="tk-freq">{esc(", ".join(tags))}</span>'
        legend += (f'<li><span class="tk-swatch tk-s{i}{tk_color(c, sid, i)}{" tk-dash" if (s["frequency"] == "annual" or s["method"] == "manual") and not bars else ""}" aria-hidden="true"></span><span class="tk-name">{esc(s["short"])}</span>'
                   f'<span class="tk-latest"><strong>{tk_fmt(rows[-1][1], c["unit"])}</strong> {tk_label(rows[-1][0])}</span>{freq}</li>')
    sources = ''.join(f'<li><a href="{esc(TSERIES[sid]["source_url"])}" target="_blank" rel="noopener">{esc(TSERIES[sid]["name"])}</a>: {esc(TSERIES[sid]["source"])}'
                      + (f' ({esc(TSERIES[sid]["code"])})' if TSERIES[sid].get('code') else '') + f'. Latest observation {tk_label(TSERIES[sid]["last_obs"])}, checked {tk_day(TSERIES[sid]["last_checked"])}. '
                      f'<a href="data/tracker/{sid}.csv" download>CSV</a></li>' for sid in c['series'])
    side = tk_big_mac() if c.get('table') == 'big_mac' else ''
    return (f'<article class="tk-card{" tk-wide" if side else ""}" id="{c["id"]}" aria-labelledby="{c["id"]}-title"><header><div><h3 id="{c["id"]}-title">{esc(c["title"])}</h3><p class="tk-unit">{esc(c["unit"])}{" · " + TSERIES[c["series"][0]]["frequency"] if c["group"] in ("fx", "bop") and not any(w in c["unit"] for w in ("month", "quarter")) else ""}</p></div>'
            f'<button type="button" class="tk-csv" data-csv="{c["id"]}" hidden>Download CSV</button></header>'
            f'<figure><div class="tk-plot" id="plot-{c["id"]}">{svg}</div><figcaption><ul class="tk-legend">{legend}</ul></figcaption></figure>{side}<p class="tk-why">{esc(c["digests"])}</p><p class="tk-note">{esc(c["note"])}</p>{tk_book(c)}'
            f'<details class="tk-sources"><summary>Sources and data</summary><ul>{sources}</ul></details></article>')


def tk_big_mac():   # the table of the latest release, beside the chart, and Japan as a worked example of equation (2) of Chapter 20
    t, x = INTL.big_mac_table(R), INTL.big_mac_example(R)
    return (f'<section class="tk-side" aria-labelledby="big-mac-table"><h4 id="big-mac-table">Latest release: {t["date"]}</h4><div class="tk-scroll" tabindex="0" role="region" aria-labelledby="big-mac-table">{INTL.table_html(t)}</div>'
            f'<p class="tk-note">Index: the price in dollars against the U.S. price. Income-adjusted: the same gap after allowing for GDP per person, because a Big Mac tends to cost less in poorer countries. <a href="data/tracker/big_mac.csv" download>All releases (CSV)</a></p>'
            f'<div class="tk-example"><p><strong>Read it with the law of one price.</strong> In {x["date"]} a Big Mac cost {x["yen"]} in Japan and {x["usd"]} dollars in the United States.</p>'
            f'<p>For the two prices to be equal, a dollar would have to buy {x["yen"].split()[0]} ÷ {x["usd"]} = <strong>{x["ppp"]} yen</strong>. It bought <strong>{x["market"]} yen</strong>, so the Big Mac was {x["gap"]}% {"cheaper" if x["cheaper"] else "dearer"} in Japan.</p></div></section>')


def tk_book(c):   # the sections of the book that the chart belongs to
    links = ' · '.join(f'<a href="{esc(b["url"])}" target="_blank" rel="noopener">{esc(b["label"])}</a>' for b in c.get('book', []))
    return f'<p class="tk-book"><span>In the book</span> {links}</p>' if links else ''


def tk_day(iso):
    d = _dt.date.fromisoformat(iso); return f'{d.day} {MONTHS[d.month - 1]} {d.year}'


def tk_stat(sid, label):
    rows = tk_rows(sid); d, v = rows[-1]
    return f'<li><span>{esc(label)}</span><strong>{tk_fmt(v, "")}</strong><small>{tk_label(d)}</small></li>'


def tk_art(name):   # an illustration from assets/art/ (made with OpenAI image generation, issue #10), if present
    return (R / f'assets/art/{name}.jpg').is_file()


# "What moved": the latest day of each exchange rate against a week, a month and a year earlier (fx_daily.json), and the
# latest current account against the quarter before. The weekly digest shows the same two tables (scripts/international.py).
from importlib import util as _util
_spec = _util.spec_from_file_location('international', R / 'scripts/international.py'); INTL = _util.module_from_spec(_spec); _spec.loader.exec_module(INTL)


def tk_moved(kind):
    t = INTL.fx_table(R) if kind == 'fx' else INTL.bop_table(R)
    title, text = (('What moved: exchange rates', 'Units of each currency per U.S. dollar. A higher number is a weaker currency. The changes show how much value the currency gained (+) or lost (−) against the dollar.') if kind == 'fx' else
                   ('Latest release: current accounts', 'Percent of GDP, seasonally adjusted. The next quarter comes out about three months after it ends.'))
    return f'<section class="tk-moved" aria-labelledby="moved-{kind}"><h3 id="moved-{kind}">{title}</h3><p>{text}</p><div class="tk-scroll" tabindex="0" role="region" aria-labelledby="moved-{kind}">{INTL.table_html(t)}</div></section>'


GROUPS = {'global': ('Central banks and prices', 'The Fed, the ECB and the Bank of Japan, and the inflation they react to.', 'world',
                     'A European port city at dusk with a gas terminal and a tanker'),
          'fx': ('Exchange rates', 'What currencies are worth, in dollars and in goods, and the interest rate gaps that move them: purchasing power parity and uncovered interest parity from Chapter 20, in data.', '', ''),
          'bop': ('The balance of payments', 'Who sells more than it buys, who lends and who borrows, and what countries owe each other: net exports, the current account and net foreign assets from Chapter 19, in data.', '', ''),
          'china': ('China: growth, trade and a high saving rate', 'The world’s second-largest economy, which saves more than it invests and sells the difference abroad: the IS curve of Chapter 11 and the saving and investment identity of Chapter 19, in data.', 'china',
                    'A container ship under tall cranes at dusk, with a city skyline across the water'),
          'bolivia': ('Bolivia after the float', 'Reserves, inflation and the exchange rate of an economy that gave up its peg in 2026: the trilemma and purchasing power parity of Chapter 20, in data.', 'bolivia',
                      'La Paz at dusk, with cable cars and the Illimani mountain behind'),
          'chile': ('Chile: copper, the peso and an inflation target', 'An open, copper-exporting economy with an inflation-targeting central bank and a floating peso: the policy rule of Chapter 13 and the exchange rates of Chapter 20, in data.', 'chile',
                    'Santiago at dusk, with its towers lit and the snow-capped Andes behind')}
GROUP_EYEBROW = {'global': 'The world economy', 'fx': 'International economy', 'bop': 'International economy', 'china': 'China', 'bolivia': 'Bolivia', 'chile': 'Chile'}
stats = ''.join(tk_stat(sid, label) for sid, label in [('FEDFUNDS', 'Fed funds, %'), ('ECB_DEC', 'ECB deposit, %'), ('BOJ_DEC', 'Bank of Japan, %'), ('US_CPI', 'U.S. inflation, %'),
                                                       ('EA_HICP', 'Euro-area inflation, %'), ('EUR_USD', 'Euros per dollar'), ('JPY_USD', 'Yen per dollar'), ('CA_US', 'U.S. current account, % of GDP'), ('CA_JP', 'Japan current account, % of GDP'), ('CA_CN', 'China current account, % of GDP'), ('CN_GDP_Q', 'China GDP growth, %'), ('CN_INF_M', 'China inflation, %'), ('BOL_INF_M', 'Bolivia inflation, %'), ('BOL_FX_REF', 'Bolivianos per dollar'),
                                                       ('CL_TPM', 'Chile policy rate, %'), ('CL_INF_M', 'Chile inflation, %')])
hero_img = (f'<img class="tk-hero-img" src="assets/art/tracker-hero.jpg" alt="A miniature night city where glowing line charts rise from the rooftops like ribbons of light" width="1600" height="1067" fetchpriority="high">'
            if tk_art('tracker-hero') else '')
hero = (f'<section class="apps-hero tk-hero shell" aria-labelledby="page-title"><div class="apps-hero-copy"><p class="eyebrow"><span class="status-dot" aria-hidden="true"></span>Updated with each digest · U.S. · Euro area · Japan · China · Bolivia · Chile</p>'
        f'<h1 id="page-title">Macro <span>Tracker</span></h1><p class="apps-hook">The longer line<br>behind the news.</p>'
        f'<p class="apps-description">The rates, prices, exchange rates and balances of payments that the weekly macro digests keep coming back to. Each week’s news is one new point on these lines. Hover to read a value, drag to zoom, pick a time range, switch economies on and off, and download any chart as a picture or as data.</p>'
        f'<div class="actions"><a class="button primary" href="#charts">Explore the charts <span aria-hidden="true">↓</span></a><a class="text-link" href="#international">International economy <span aria-hidden="true">↓</span></a><a class="text-link" href="digest.html">Macro Digest <span aria-hidden="true">→</span></a></div>'
        f'<div class="apps-facts"><span><strong>{len(TRACKER["series"])}</strong> series</span><span><strong>6</strong> economies</span><span><strong>{len(TRACKER["charts"])}</strong> interactive charts</span><span>From FRED, the OECD, Eurostat, the World Bank, The Economist and official statistics · Updated {tk_day(TRACKER["refreshed"])}</span></div></div>'
        f'<figure class="apps-feature tk-feature"><div class="apps-feature-top"><p class="eyebrow">Latest readings</p><span>{tk_day(TRACKER["refreshed"])}</span></div>{hero_img}'
        f'<ul class="tk-stats" aria-label="Latest readings">{stats}</ul></figure></section>')
picker = ('<div class="tk-picker" role="group" aria-label="Economies to show on the charts" hidden><span>Compare</span>'
          + ''.join(f'<button type="button" data-economy="{e}" aria-pressed="true"><span class="tk-dot tk-{e}" aria-hidden="true"></span>{n}</button>' for e, n in [('us', 'U.S.'), ('ea', 'Euro area'), ('jp', 'Japan'), ('cn', 'China'), ('cl', 'Chile'), ('bo', 'Bolivia')]) + '</div>')
GROUP_ID = {'fx': 'international', 'bop': 'balance-of-payments'}   # the address of each section: tracker.html#international
GROUP_SHORT = {'global': 'Central banks', 'fx': 'Exchange rates', 'bop': 'Balance of payments', 'china': 'China', 'bolivia': 'Bolivia', 'chile': 'Chile'}
toc = ''.join(f'<a href="#{GROUP_ID.get(g, "section-" + g)}">{GROUP_SHORT[g]}</a>' for g in GROUPS)
sections = ''
for g, (title, text, art, alt) in GROUPS.items():
    charts = [c for c in TRACKER['charts'] if c['group'] == g]
    inside = '<nav class="tk-inside" aria-label="Charts in this section">' + ''.join(f'<a href="#{c["id"]}">{esc(c["title"])}</a>' for c in charts) + '</nav>'
    img = f'<img src="assets/art/{art}.jpg" alt="{esc(alt)}" width="1200" height="800" loading="lazy" decoding="async">' if art and tk_art(art) else ''
    sections += (f'<section class="tk-group tk-group-{g}" id="{GROUP_ID.get(g, "section-" + g)}" aria-labelledby="group-{g}"><div class="tk-banner{" has-art" if img else ""}">{img}<div><p class="eyebrow">{GROUP_EYEBROW[g]}</p>'
                 f'<h2 id="group-{g}">{esc(title)}</h2><p>{esc(text)}</p></div></div>{inside}{tk_moved(g) if g in ("fx", "bop") else ""}<div class="tk-grid">' + ''.join(tk_chart(c) for c in charts) + '</div></section>')
# the page's data for assets/tracker.js: every observation of every series, with what the charts need to know
payload = {'charts': [{k: c.get(k) for k in ('id', 'title', 'unit', 'from', 'kind', 'series', 'palette', 'labels', 'group', 'table')} for c in TRACKER['charts']],
           'series': [{k: s.get(k) for k in ('id', 'name', 'short', 'economy', 'frequency', 'method', 'source', 'extends')} for s in TRACKER['series']],
           'data': {s['id']: [[d, v] for d, v in tk_rows(s['id'])] for s in TRACKER['series']}}
data_tag = '<script type="application/json" id="tracker-data">' + json.dumps(payload, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>'
body = (hero + f'<div class="shell tk-page" id="charts"><div class="tk-controls">{picker}<nav class="tk-toc" aria-label="Sections of this page">{toc}</nav></div>'
        + '<p class="tk-js-note" hidden>The interactive charts could not load, so the page shows static charts.</p>' + sections
        + f'<p class="resource-note">Data last refreshed {tk_day(TRACKER["refreshed"])}. The series from FRED, the OECD, Eurostat, the World Bank and The Economist are downloaded again every Monday by <code>scripts/refresh_tracker.py</code>; series marked “typed in by hand” come from official statistics, read at their source or as reported in the press, and are updated by hand when a digest finds new figures. Dashed lines and dots mark annual, quarterly or hand-entered data. '
        + '<a href="digest.html">Back to the Macro Digest</a> · <a href="https://github.com/quarcs-lab/macro102-hub/tree/main/data/tracker">All data files</a></p></div>' + data_tag)
page('tracker.html', 'Macro Tracker', 'The policy rates, inflation, exchange rates and balances of payments behind the weekly macro digests: the U.S., the euro area, Japan, China, Bolivia and Chile, in interactive charts with sources and the date of every series.', '<div class="apps-page tk-root">' + body + '</div>')
