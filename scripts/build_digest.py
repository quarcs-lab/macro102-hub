# The Macro Digest page (digest.html) and the Snapshots page (snapshots.html). Run by build_site.py (exec, in its
# namespace: page, intro, esc, byid, BOOK, PWT, WEO, GMD, BOLIVIA, R, json). English only, like the other non-home pages.
# data/digests.json lists the weekly interactive macro digests, newest first: to add a week, put a new entry at the
# top and rebuild. Each digest is a static page hosted here at digests/<id>/ (copied from the Claude artifact, with a
# site bar) and a companion Colab notebook (user decision, 2026-12-21: host on the site instead of sharing the artifact).
import datetime
DIGESTS = json.loads((R / 'data/digests.json').read_text())['digests']
assert DIGESTS, 'data/digests.json lists no digest'
ECONOMIES = ['World', 'U.S.', 'Japan', 'Bolivia']   # the four cases of every digest, in this order
eco_class = {'World': 'world', 'U.S.': 'us', 'Japan': 'japan', 'Bolivia': 'bolivia'}
for d in DIGESTS:
    assert (R / d['page'] / 'index.html').is_file() and d['colab'].startswith('https://colab.research.google.com/'), d['id']
    for c in d['cases']:
        assert c['economy'] in ECONOMIES, (d['id'], c['economy'])
        for ch in c['chapters']: assert ch in byid, (d['id'], ch)
latest = DIGESTS[0]
used = sorted({ch for d in DIGESTS for c in d['cases'] for ch in c['chapters']})
ext = 'target="_blank" rel="noopener"'


def short(ch): return 'Ch. ' + str(int(ch[2:]))


def chapter_links(c):
    return ', '.join(f'<a href="{esc(byid[ch]["book"])}" {ext}>{short(ch)}</a>' for ch in c['chapters']) + f' · {esc(c["model"])}'


def tag(economy): return f'<span class="economy economy-{eco_class[economy]}">{esc(economy)}</span>'


def date_parts(d):
    day = datetime.date.fromisoformat(d['id'])
    return f'{day.day} {day.strftime("%b")}', str(day.year)


feature_cases = ''.join(f'<li>{tag(c["economy"])}<div><p>{esc(c["headline"])}</p><small>{short(c["chapters"][0])}'
                        + ''.join(f' and {short(ch)}' for ch in c['chapters'][1:]) + f' · {esc(c["model"])}</small></div></li>'
                        for c in latest['cases'])
n = len(DIGESTS)
hero = f'''<section class="digest-hero shell" aria-labelledby="page-title"><div class="digest-hero-copy"><p class="eyebrow"><span class="status-dot" aria-hidden="true"></span>Weekly · World · U.S. · Japan · Bolivia</p><h1 id="page-title">Macro <span>Digest</span></h1><p class="digest-hook">This week’s news.<br>Read through the book’s models.</p><p class="digest-description">Every week, four short case studies take a story from the world economy, the United States, Japan and Bolivia and explain it with a model from the book: what moved, which variable or parameter it touches, and what the model predicts. Move the sliders, look at the real data, and rerun it all in Python.</p><div class="actions"><a class="button primary" href="{esc(latest['page'])}">Open the latest digest <span aria-hidden="true">→</span></a><a class="text-link" href="#archive">All digests <span aria-hidden="true">↓</span></a></div><div class="digest-facts"><span><strong>{n}</strong> weekly digest{'s' if n != 1 else ''}</span><span><strong>4</strong> economies each week</span><span><strong>{len(used)}</strong> book chapters in use</span></div></div><figure class="digest-feature" aria-labelledby="latest-title"><div class="digest-feature-top"><span class="eyebrow">Latest digest</span><span>{esc(latest['week'])}</span></div><h2 id="latest-title">{esc(latest['title'])}</h2><ol class="feature-cases">{feature_cases}</ol><figcaption><a href="{esc(latest['page'])}"><span class="digest-launch-icon" aria-hidden="true">▶</span><span>Open the interactive digest<small>Model in brief, equations, sliders, real data, check questions</small></span><span class="digest-launch-arrow" aria-hidden="true">→</span></a><a class="digest-colab" href="{esc(latest['colab'])}" {ext}>Run this week’s notebook in Colab <span aria-hidden="true">↗</span></a></figcaption></figure></section>'''

inside_items = [
    ('The model in brief', 'A plain-language picture of the model before any equation, with a table of its variables and parameters, so the case works even before you read the chapter.'),
    ('Key equations', 'The book’s Key results in its own notation (a bar marks a parameter, a star a steady state), with the term this week’s news moves pointed out.'),
    ('Interactive model graphs', 'The book’s graphs redrawn for the case. Shift the curve the news shifts and watch the new equilibrium appear.'),
    ('Real data', 'Charts of the variables behind each story from public sources such as FRED and the World Bank, with the source and date under every chart.'),
    ('Check your understanding', 'A question at the end of each case to test the idea before you move on, in the style of the book’s own check questions.'),
    ('A runnable notebook', 'The same data and models in Python, ready to run, change and extend in Google Colab. No installation needed.'),
]
inside = ('<section class="digest-section shell" aria-labelledby="inside-title"><div class="digest-heading"><div><p class="eyebrow">What every digest holds</p>'
          '<h2 id="inside-title">One story. One model. <span>Real data.</span></h2></div><p>Each case follows the same path, so a reader new to the book can follow it and a reader who knows the book can go deeper.</p></div>'
          '<ol class="inside-grid">' + ''.join(f'<li><span class="inside-number" aria-hidden="true">{i:02}</span><h3>{t}</h3><p>{p}</p></li>' for i, (t, p) in enumerate(inside_items, 1)) + '</ol></section>')

layers = ('<section class="digest-layers" aria-labelledby="layers-title"><div class="shell layers-grid"><div><p class="eyebrow">How a case is written</p>'
          '<h2 id="layers-title">Three layers.<br>Always labelled.</h2><p>Every digest keeps apart what the book says, what this week’s news and data say, and the reasoning that connects them. When the news updates, extends or contradicts the book, the digest says so.</p></div>'
          '<ol class="layer-list"><li><span class="layer-mark layer-book" aria-hidden="true">1</span><div><h3>What the book says</h3><p>The chapter, the model and its Key results, with links to the sections they come from.</p></div></li>'
          '<li><span class="layer-mark layer-news" aria-hidden="true">2</span><div><h3>What the news and data say</h3><p>Every outside fact with its source and date, and a note on anything that could not be verified.</p></div></li>'
          '<li><span class="layer-mark layer-reading" aria-hidden="true">3</span><div><h3>Our reading</h3><p>Which variable or parameter the news moves, and what the model predicts. Marked as reasoning, so you can disagree with it.</p></div></li></ol></div></section>')

uses = [
    ('Students', 'Read a case, predict the result before you move a slider, answer the check question, then open the chapter to see the full model.', BOOK, 'Open the book'),
    ('Teachers', 'Use one case as a ten-minute opener or a homework prompt. Digests are free to use for teaching with attribution (CC BY-NC 4.0); data and news keep their sources’ terms.', '#archive', 'Pick a case'),
    ('With an AI assistant', 'Connect the book to your AI assistant and ask it to read next week’s news with the same models, chapters and notation.', 'for-ai.html', 'Connect the book'),
]
use = ('<section class="digest-section shell" aria-labelledby="use-title"><div class="digest-heading"><div><p class="eyebrow">How to use a digest</p>'
       '<h2 id="use-title">Read it. Move it. <span>Rerun it.</span></h2></div><p>The digests sit between the news and the book: short enough for a weekly habit, close enough to the models to build intuition.</p></div>'
       '<div class="use-grid">' + ''.join(f'<article><h3>{t}</h3><p>{p}</p><a class="text-link" href="{h}"' + (f' {ext}' if h.startswith('http') else '') + f'>{a} <span aria-hidden="true">{"↗" if h.startswith("http") else "→"}</span></a></article>' for t, p, h, a in uses) + '</div></section>')

entries = ''
for d in DIGESTS:
    day, year = date_parts(d)
    search = ' '.join([d['week'], d['title'], d['summary'], *[' '.join([c['economy'], c['headline'], c['model'], *[byid[ch]['label'] + ' ' + byid[ch]['title'] for ch in c['chapters']]]) for c in d['cases']]])
    cases = ''.join(f'<li data-economy="{esc(c["economy"])}" data-chapters="{" ".join(c["chapters"])}">{tag(c["economy"])}<span class="case-headline">{esc(c["headline"])}</span><span class="case-chapters">{chapter_links(c)}</span></li>' for c in d['cases'])
    entries += (f'<article class="digest-entry" id="digest-{esc(d["id"])}" aria-labelledby="digest-{esc(d["id"])}-title" data-search="{esc(search)}" '
                f'data-economies="{esc("|".join(c["economy"] for c in d["cases"]))}" data-chapters="{" ".join(sorted({ch for c in d["cases"] for ch in c["chapters"]}))}">'
                f'<div class="digest-date"><span>Week of</span><strong>{day}</strong><span>{year}</span></div><div class="digest-entry-body">'
                f'<h3 id="digest-{esc(d["id"])}-title">{esc(d["title"])}</h3><p>{esc(d["summary"])}</p><ul class="digest-cases">{cases}</ul>'
                f'<div class="digest-actions"><a class="button primary" href="{esc(d["page"])}">Open the digest <span aria-hidden="true">→</span></a>'
                f'<a class="text-link" href="{esc(d["colab"])}" {ext}>Run it in Colab <span aria-hidden="true">↗</span></a></div></div></article>')
filters = ('<div class="filter-bar digest-filters"><label>Search digests<input type="search" id="digest-search" placeholder="Try inflation, BoJ, or exchange rate…"></label>'
           '<label>Economy<select id="digest-economy"><option value="">All economies</option>' + ''.join(f'<option>{esc(e)}</option>' for e in ECONOMIES) + '</select></label>'
           '<label>Chapter<select id="digest-chapter"><option value="">All chapters</option>' + ''.join(f'<option value="{ch}">{esc(byid[ch]["label"])} · {esc(byid[ch]["title"])}</option>' for ch in used) + '</select></label>'
           '<p id="digest-count" role="status"></p></div>')
archive = (f'<section class="digest-archive shell" id="archive" aria-labelledby="archive-title"><div class="digest-heading"><div><p class="eyebrow">Archive</p>'
           f'<h2 id="archive-title">All digests <span>newest first</span></h2></div><p>A new digest is added every week. Filter by economy or chapter to find the case that fits a lecture.</p></div>'
           f'{filters}<div class="digest-list">{entries}</div><p class="empty" hidden>No digest matches. Try another search, economy or chapter.</p>'
           '<p class="resource-note">The digests are written with AI assistance from public news and data. Each one lists its sources and anything it could not verify; check important facts against those sources before you rely on them. Each digest opens on this site, with no account needed; the notebooks open in Google Colab.</p>'
           f'<div class="digest-close"><p class="eyebrow">Keep the question going</p><h2>Found a model you want to see whole?</h2><p>Every case links to its chapter. Work through the full model, its data and its figures in the book.</p><a class="button primary" href="{BOOK}">Open the book <span aria-hidden="true">↗</span></a></div></section>')
page('digest.html', 'Macro Digest', 'A weekly interactive macro digest: news from the world, the U.S., Japan and Bolivia read through the book’s models, with equations, interactive graphs, real data and a Colab notebook.',
     '<div class="digest-page">' + hero + inside + layers + use + archive + '</div>')

# The Snapshots page: the book's three country-snapshot collections and its Bolivia data guide, in one navigation
# tab (user decision, 2026-12-21: the navigation bar was running out of room).
snaps = [
    ('PWT Snapshots', 'The long run', PWT, '185 countries · 1950–2023', 'Penn World Table 11.0', 'Income per person, growth and its sources: capital, people and productivity.'),
    ('WEO Snapshots', 'The short run and policy', WEO, '197 countries and 12 groups · 1980–2031', 'IMF World Economic Outlook, October 2026, with projections', 'Business cycles, inflation, unemployment, government budgets and debt, and the external accounts.'),
    ('GMD Snapshots', 'The whole recorded history', GMD, '239 countries · 1210–2031', 'Global Macro Database, release 2026_09, with projections', 'Output and growth, prices, interest rates and money, exchange rates, trade, budgets and debt, and house prices.'),
]
cards = ''.join(f'<article class="snap-card"><p class="eyebrow">{esc(kicker)}</p><h2>{esc(name)}</h2><p class="snap-scope">{esc(scope)}</p><p>{esc(desc)}</p><p class="snap-source">{esc(source)}</p><a class="button primary" href="{url}" {ext}>Open {esc(name)} <span aria-hidden="true">↗</span></a></article>' for name, kicker, url, scope, source, desc in snaps)
body = (intro('COUNTRY SNAPSHOTS · LEARN BY EXPLORING', 'Every economy.<br>On one page.', 'Interactive one-page summaries of every country, built from three public databases. Hover over a chart to read its values, compare up to five countries, change the years, and open the Python code behind any chart in Google Colab.')
        + f'<section class="shell snap-section" aria-label="Snapshot collections"><div class="snap-grid">{cards}</div>'
        + f'<aside class="snap-bolivia"><div><p class="eyebrow">For readers in Bolivia</p><h2>Bolivia in every chart</h2><p>Bolivia is in the data of almost every chart, but never drawn by default. The guide opens each Snapshot with Bolivia and its neighbours already drawn.</p></div><a class="button primary" href="{BOLIVIA}" {ext}>Open the Bolivia data guide <span aria-hidden="true">↗</span></a></aside>'
        + '<p class="resource-note">The Snapshots live in the book. Third-party datasets keep their source terms.</p></section>')
page('snapshots.html', 'Country Snapshots', 'Interactive one-page summaries of every economy: the long run (PWT), the short run and policy (WEO) and the whole recorded history (GMD), plus a guide to Bolivia in every chart.', '<div class="apps-page">' + body + '</div>')
