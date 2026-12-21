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


def tk_x(date):   # a date as a year with fraction: a month at its middle, a year at mid-year
    return int(date[:4]) + ((int(date[5:7]) - .5) / 12 if len(date) > 4 else .5)


def tk_label(date): return f'{MONTHS[int(date[5:7]) - 1]} {date[:4]}' if len(date) > 4 else date


def tk_fmt(v, unit):
    return f'{v:,.1f}' if abs(v) >= 100 else f'{v:.2f}'


def tk_ticks(lo, hi, n=5):
    step = 10 ** _math.floor(_math.log10((hi - lo) / n or 1))
    for m in (1, 2, 2.5, 5, 10):
        if (hi - lo) / (step * m) <= n: step *= m; break
    t = _math.floor(lo / step) * step; out = []
    while t <= hi + 1e-9: out.append(round(t, 6)); t += step
    return out


def tk_chart(c):
    W, H, L, Rm, T, B = 720, 300, 52, 18, 14, 30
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
    marks = ''
    for i, sid in enumerate(c['series'], 1):
        s, rows = TSERIES[sid], data[sid]
        pts = [(X(tk_x(d)), Y(v), d, v) for d, v in rows]
        tip = lambda d, v: f'<title>{esc(s["name"])}, {tk_label(d)}: {tk_fmt(v, c["unit"])}</title>'
        if bars:
            w = max(4, (X(1) - X(0)) * .62)
            marks += ''.join(f'<rect class="tk-bar tk-s{i}" x="{x - w / 2:.1f}" y="{min(y, Y(0)):.1f}" width="{w:.1f}" height="{abs(Y(0) - y):.1f}">{tip(d, v)}</rect>' for x, y, d, v in pts)
            continue
        dashed = s['frequency'] == 'annual' or s['method'] == 'manual'
        if len(pts) > 1:
            marks += f'<polyline class="tk-line tk-s{i}{" tk-dash" if dashed else ""}" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y, _, _ in pts)}"/>'
        marks += ''.join(f'<circle class="tk-pt tk-s{i}{" tk-dot" if dashed else ""}" cx="{x:.1f}" cy="{y:.1f}" r="{4 if dashed else 3}">{tip(d, v)}</circle>' for x, y, d, v in pts)
    latest = '; '.join(f'{TSERIES[sid]["name"]}: {tk_fmt(data[sid][-1][1], c["unit"])} in {tk_label(data[sid][-1][0])}' for sid in c['series'] if data[sid])
    svg = (f'<svg class="tk-svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="tk-{c["id"]}-t tk-{c["id"]}-d"><title id="tk-{c["id"]}-t">{esc(c["title"])}, {esc(c["unit"])}, {x0} to {tk_label(max((r[-1][0] for r in data.values() if r), key=tk_x))}</title>'
           f'<desc id="tk-{c["id"]}-d">Latest: {esc(latest)}.</desc>{g}<line class="tk-axis" x1="{L}" x2="{W - Rm}" y1="{H - B}" y2="{H - B}"/>{marks}</svg>')
    legend = ''
    for i, sid in enumerate(c['series'], 1):
        s, rows = TSERIES[sid], data[sid]
        tags = [s['frequency']] + (['typed in from press reports'] if s['method'] == 'manual' else [])
        legend += (f'<li><span class="tk-swatch tk-s{i}{" tk-dash" if (s["frequency"] == "annual" or s["method"] == "manual") and not bars else ""}" aria-hidden="true"></span><span class="tk-name">{esc(s["short"])}</span>'
                   f'<span class="tk-latest"><strong>{tk_fmt(rows[-1][1], c["unit"])}</strong> {tk_label(rows[-1][0])}</span><span class="tk-freq">{esc(", ".join(tags))}</span></li>')
    sources = ''.join(f'<li><a href="{esc(TSERIES[sid]["source_url"])}" target="_blank" rel="noopener">{esc(TSERIES[sid]["name"])}</a>: {esc(TSERIES[sid]["source"])}'
                      + (f' ({esc(TSERIES[sid]["code"])})' if TSERIES[sid].get('code') else '') + f'. Latest observation {tk_label(TSERIES[sid]["last_obs"])}, checked {tk_day(TSERIES[sid]["last_checked"])}. '
                      f'<a href="data/tracker/{sid}.csv" download>CSV</a></li>' for sid in c['series'])
    return (f'<article class="tk-card" id="{c["id"]}" aria-labelledby="{c["id"]}-title"><header><h2 id="{c["id"]}-title">{esc(c["title"])}</h2><p class="tk-unit">{esc(c["unit"])}</p></header>'
            f'<figure>{svg}<figcaption><ul class="tk-legend">{legend}</ul></figcaption></figure><p class="tk-why">{esc(c["digests"])}</p><p class="tk-note">{esc(c["note"])}</p>'
            f'<details class="tk-sources"><summary>Sources and data</summary><ul>{sources}</ul></details></article>')


def tk_day(iso):
    d = _dt.date.fromisoformat(iso); return f'{d.day} {MONTHS[d.month - 1]} {d.year}'


def tk_stat(sid, label):
    rows = tk_rows(sid); d, v = rows[-1]
    return f'<li><span>{esc(label)}</span><strong>{tk_fmt(v, "")}</strong><small>{tk_label(d)}</small></li>'


stats = ''.join(tk_stat(sid, label) for sid, label in [('FEDFUNDS', 'Fed funds, %'), ('ECBDFR', 'ECB deposit, %'), ('JPCALL', 'Japan call rate, %'), ('US_CPI', 'U.S. inflation, %'),
                                                       ('EA_HICP', 'Euro-area inflation, %'), ('JPY_USD', 'Yen per dollar'), ('BOL_INF_M', 'Bolivia inflation, %'), ('BOL_FX_REF', 'Bolivianos per dollar')])
toc = ''.join(f'<a href="#{c["id"]}">{esc(c["title"])}</a>' for c in TRACKER['charts'])
body = (intro('MACRO TRACKER · UPDATED WITH EACH DIGEST', 'The longer line<br>behind the news.',
              'The rates, prices and exchange rates that the weekly macro digests keep coming back to, for the U.S., the euro area, Japan and Bolivia. Each week’s news is one new point on these lines. Hover over a point to read its value.')
        + f'<section class="shell tk-page" aria-label="Macro Tracker"><ul class="tk-stats" aria-label="Latest readings">{stats}</ul>'
        + f'<nav class="tk-toc" aria-label="Charts on this page">{toc}</nav><div class="tk-grid">' + ''.join(tk_chart(c) for c in TRACKER['charts']) + '</div>'
        + f'<p class="resource-note">Data last refreshed {tk_day(TRACKER["refreshed"])}. FRED and World Bank series are downloaded again by <code>scripts/refresh_tracker.py</code>; series marked “typed in from press reports” come from official statistics as reported in the press and are updated by hand when a digest finds new figures. Dashed lines and dots mark annual or hand-entered data. '
        + '<a href="digest.html">Back to the Macro Digest</a> · <a href="https://github.com/quarcs-lab/macro102-hub/tree/main/data/tracker">All data files</a></p></section>')
page('tracker.html', 'Macro Tracker', 'The policy rates, inflation and exchange rates behind the weekly macro digests: the U.S., the euro area, Japan and Bolivia, with sources and the date of every series.', '<div class="apps-page">' + body + '</div>')
