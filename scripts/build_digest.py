# The Macro Digest page (digest.html) and the Snapshots page (snapshots.html). Run by build_site.py (exec, in its
# namespace: page, intro, esc, byid, BOOK, PWT, WEO, GMD, BOLIVIA, R, json). English only, like the other non-home pages.
# data/digests.json lists the weekly interactive macro digests, newest first: to add a week, put a new entry at the
# top and rebuild. Each digest is a static page hosted here at digests/<id>/ (copied from the Claude artifact, with a
# site bar) and a companion Colab notebook (user decision, 2026-12-21: host on the site instead of sharing the artifact).
import datetime
DIGESTS = json.loads((R / 'data/digests.json').read_text())['digests']
assert DIGESTS, 'data/digests.json lists no digest'
ECONOMIES = ['World', 'U.S.', 'Japan', 'China', 'Bolivia', 'Chile']   # the cases of every digest, in this order: the biggest economies first, then the developing countries (Chile and China from 21 Dec 2026, issues #15 and #18)
eco_class = {'World': 'world', 'U.S.': 'us', 'Japan': 'japan', 'China': 'china', 'Bolivia': 'bolivia', 'Chile': 'chile'}
REPO = 'https://github.com/quarcs-lab/macro102-hub/blob/main/'
COLAB_GITHUB = 'https://colab.research.google.com/github/quarcs-lab/macro102-hub/blob/main/'
LANG_NAMES = {'en': 'English', 'es': 'Español', 'ja': '日本語'}
# the summaries' own labels and the economies' names in each language (the rest of the page stays English)
SUMMARY_LABELS = {'en': ('What the model says', 'Takeaway', {'World': 'World', 'U.S.': 'U.S.', 'Japan': 'Japan', 'China': 'China', 'Bolivia': 'Bolivia', 'Chile': 'Chile'}),
                  'es': ('Lo que dice el modelo', 'Para recordar', {'World': 'Mundo', 'U.S.': 'EE. UU.', 'Japan': 'Japón', 'China': 'China', 'Bolivia': 'Bolivia', 'Chile': 'Chile'}),
                  'ja': ('モデルの見方', 'ポイント', {'World': '世界', 'U.S.': '米国', 'Japan': '日本', 'China': '中国', 'Bolivia': 'ボリビア', 'Chile': 'チリ'})}
# the international economy section of a digest (exchange rates and the balance of payments; required from 4 Jan 2027,
# scripts/international.py writes it into the digest's page): its labels in each language
INTL_LABELS = {'en': ('International economy', 'Exchange rates', 'Balance of payments', 'What the model says'),
               'es': ('Economía internacional', 'Tipos de cambio', 'Balanza de pagos', 'Lo que dice el modelo'),
               'ja': ('国際経済', '為替レート', '国際収支', 'モデルの見方')}
VERDICTS = {'held': 'positive', 'partly held': 'mixed', 'did not hold': 'negative', 'too early to tell': 'open'}
for d in DIGESTS:   # scripts/check_digests.py checks the same fields with clearer messages
    assert (R / d['page'] / 'index.html').is_file() and (R / d['notebook']).is_file(), d['id']
    assert d['colab'] == COLAB_GITHUB + d['notebook'], (d['id'], 'colab must open the notebook from GitHub')
    for c in d['cases']:
        assert c['economy'] in ECONOMIES, (d['id'], c['economy'])
        for ch in c['chapters']: assert ch in byid, (d['id'], ch)
    for f in d.get('followups', []): assert f['verdict'] in VERDICTS, (d['id'], f['verdict'])
by_digest = {d['id']: d for d in DIGESTS}
latest = DIGESTS[0]
used = sorted({ch for d in DIGESTS for c in d['cases'] + ([d['international']] if d.get('international') else []) for ch in c['chapters']})
ext = 'target="_blank" rel="noopener"'
# Illustrations from assets/art/ (made with OpenAI image generation, issue #10): a banner on the latest digest and one
# picture per economy. Each is used only if its file is there, so the page builds without them.
ART_ALT = {'digest-hero': 'Illustration: four island cities at night, a port, a central bank, Tokyo and La Paz, joined by arcs of light',
           'world': 'Illustration: gas tanks and a tanker at a harbour at night', 'us': 'Illustration: a petrol station and a shop on a quiet street at dusk',
           'japan': 'Illustration: the Bank of Japan building by a river at dusk', 'bolivia': 'Illustration: cable cars over La Paz at night, Illimani behind',
           'chile': 'Illustration: Santiago at dusk, its towers lit and the snow-capped Andes behind',
           'china': 'Illustration: a container ship under tall cranes at dusk, a city skyline across the water'}
def art(name): return (R / f'assets/art/{name}.jpg').is_file()
def art_img(name, cls, path='assets/art/'): return f'<img class="{cls}" src="{path}{name}.jpg" alt="{esc(ART_ALT[name])}" loading="lazy" decoding="async">'


def short(ch): return 'Ch. ' + str(int(ch[2:]))


def chapter_links(c):
    return ', '.join(f'<a href="{esc(byid[ch]["book"])}" {ext}>{short(ch)}</a>' for ch in c['chapters']) + f' · {esc(c["model"])}'


def tag(economy): return f'<span class="economy economy-{eco_class[economy]}">{esc(economy)}</span>'


def day_label(iso):
    day = datetime.date.fromisoformat(iso); return f'{day.day} {day.strftime("%b")} {day.year}'


def summaries(d, open_):
    """Each case in a few lines, in English, Spanish and Japanese. assets/digest.js shows the language the reader picked
    on the site (the home pages' saved choice); without JavaScript all three show."""
    tabs = ''.join(f'<button type="button" data-lang="{l}" lang="{l}" aria-pressed="false">{n}</button>' for l, n in LANG_NAMES.items())
    panels = ''
    for l in LANG_NAMES:
        says, take, names = SUMMARY_LABELS[l]
        items = ''
        for c in d['cases']:
            t = c if l == 'en' else c['i18n'][l]
            items += (f'<li><span class="economy economy-{eco_class[c["economy"]]}">{esc(names[c["economy"]])}</span><div><p class="summary-headline">{esc(t["headline"])}</p>'
                      f'<p><strong>{says}:</strong> {esc(t["model_says"])}</p><p><strong>{take}:</strong> {esc(t["takeaway"])}</p></div></li>')
        if d.get('international'):
            t = d['international'] if l == 'en' else d['international']['i18n'][l]; name, fx, bop, model = INTL_LABELS[l]
            items += (f'<li class="summary-intl"><span class="economy economy-intl">{name}</span><div><p class="summary-headline">{esc(t["headline"])}</p><p><strong>{fx}:</strong> {esc(t["exchange_rates"])}</p>'
                      f'<p><strong>{bop}:</strong> {esc(t["balance_of_payments"])}</p><p><strong>{model}:</strong> {esc(t["model_says"])}</p></div></li>')
        panels += f'<div class="summary-panel" data-lang="{l}" lang="{l}"><ul>{items}</ul></div>'
    return (f'<details class="digest-summaries"{" open" if open_ else ""}><summary><span>Case summaries</span><span class="summary-langs" lang="en">English · Español · 日本語</span></summary>'
            f'<div class="summary-switch" role="group" aria-label="Language of the case summaries" hidden>{tabs}</div>{panels}</details>')


def followup_html(f):
    earlier = by_digest.get(f['of'])
    case = next(c for c in earlier['cases'] if c['economy'] == f['economy'])
    src = ''.join(f'<li><a href="{esc(x["url"])}" {ext}>{esc(x["title"])}</a></li>' for x in f.get('sources', []))
    return (f'<article class="followup"><div class="followup-top">{tag(f["economy"])}<span class="verdict verdict-{VERDICTS[f["verdict"]]}">{esc(f["verdict"].capitalize())}</span></div>'
            f'<h3>{esc(case["headline"])}</h3><p class="followup-from">From the digest of <a href="{esc(earlier["page"])}">{day_label(earlier["id"])}</a> · {chapter_links(case)}</p>'
            f'<dl><dt>The model predicted</dt><dd>{esc(f["prediction"])}</dd><dt>What happened</dt><dd>{esc(f["outcome"])}</dd><dt>What it tells us</dt><dd>{esc(f["lesson"])}</dd></dl>'
            f'<p class="case-checked">Sources checked on {day_label(f["sources_checked"])}</p>' + (f'<ul class="followup-sources">{src}</ul>' if src else '') + '</article>')


def strip(d):   # the economies' pictures, one per case, in the archive entry
    pics = [c['economy'] for c in d['cases'] if art(eco_class[c['economy']])]
    if not pics: return ''
    return f'<div class="digest-strip" style="--n:{len(pics)}" aria-hidden="true">' + ''.join(f'<span>{art_img(eco_class[e], "")}<em>{esc(e)}</em></span>' for e in pics) + '</div>'


def date_parts(d):
    day = datetime.date.fromisoformat(d['id'])
    return f'{day.day} {day.strftime("%b")}', str(day.year)


feature_cases = ''.join(f'<li>{tag(c["economy"])}<div><p>{esc(c["headline"])}</p><small>{short(c["chapters"][0])}'
                        + ''.join(f' and {short(ch)}' for ch in c['chapters'][1:]) + f' · {esc(c["model"])}</small></div></li>'
                        for c in latest['cases'])
n = len(DIGESTS)
hero = f'''<section class="digest-hero shell" aria-labelledby="page-title"><div class="digest-hero-copy"><p class="eyebrow"><span class="status-dot" aria-hidden="true"></span>Weekly · World · U.S. · Japan · China · Bolivia · Chile</p><h1 id="page-title">Macro <span>Digest</span></h1><p class="digest-hook">This week’s news.<br>Read through the book’s models.</p><p class="digest-description">Every week, six short case studies take a story from the world economy, the United States, Japan, China, Bolivia and Chile and explain it with a model from the book: what moved, which variable or parameter it touches, and what the model predicts. Move the sliders, look at the real data, and rerun it all in Python.</p><div class="actions"><a class="button primary" href="{esc(latest['page'])}">Open the latest digest <span aria-hidden="true">→</span></a><a class="text-link" href="tracker.html">Macro Tracker <span aria-hidden="true">→</span></a><a class="text-link" href="#archive">All digests <span aria-hidden="true">↓</span></a></div><div class="digest-facts"><span><strong>{n}</strong> weekly digest{'s' if n != 1 else ''}</span><span><strong>{len(ECONOMIES)}</strong> economies each week</span><span><strong>{len(used)}</strong> book chapters in use</span></div></div><figure class="digest-feature{' has-art' if art('digest-hero') else ''}" aria-labelledby="latest-title">{art_img('digest-hero', 'digest-feature-art') if art('digest-hero') else ''}<div class="digest-feature-top"><span class="eyebrow">Latest digest</span><span>{esc(latest['week'])}</span></div><h2 id="latest-title">{esc(latest['title'])}</h2><ol class="feature-cases">{feature_cases}</ol><figcaption><a href="{esc(latest['page'])}"><span class="digest-launch-icon" aria-hidden="true">▶</span><span>Open the interactive digest<small>Model in brief, equations, sliders, real data, check questions</small></span><span class="digest-launch-arrow" aria-hidden="true">→</span></a><a class="digest-colab" href="{esc(latest['colab'])}" {ext}>Run this week’s notebook in Colab <span aria-hidden="true">↗</span></a></figcaption></figure></section>'''

# One illustration per box (issue #12), from assets/art/inside/, in the order of inside_items; decorative, so alt="".
INSIDE_ART = ['model-brief', 'equations', 'model-graphs', 'real-data', 'check', 'notebook', 'languages', 'what-next']
def inside_art(i):
    name = INSIDE_ART[i - 1]
    if not (R / f'assets/art/inside/{name}.jpg').is_file(): return '', ''
    return ' class="has-art"', f'<img class="inside-art" src="assets/art/inside/{name}.jpg" alt="" loading="lazy" decoding="async" width="800" height="450">'


inside_items = [
    ('The model in brief', 'A plain-language picture of the model before any equation, with a table of its variables and parameters, so the case works even before you read the chapter.'),
    ('Key equations', 'The book’s Key results in its own notation (a bar marks a parameter, a star a steady state), with the term this week’s news moves pointed out.'),
    ('Interactive model graphs', 'The book’s graphs redrawn for the case. Shift the curve the news shifts and watch the new equilibrium appear.'),
    ('Real data', 'Charts of the variables behind each story from public sources such as FRED and the World Bank, with the source and date under every chart.'),
    ('Check your understanding', 'A question at the end of each case to test the idea before you move on, in the style of the book’s own check questions.'),
    ('A runnable notebook', 'The same data and models in Python, kept on GitHub next to the page and ready to run, change and extend in Google Colab. No installation needed.'),
    ('Summaries in three languages', 'Each case in a few lines, with what the model says and one takeaway, in English, Spanish and Japanese.'),
    ('What happened next', 'A few weeks later, a digest checks an earlier case: did the model’s prediction hold? Models are tested, not just applied.'),
]
inside = ('<section class="digest-section shell" aria-labelledby="inside-title"><div class="digest-heading"><div><p class="eyebrow">What every digest holds</p>'
          '<h2 id="inside-title">One story. One model. <span>Real data.</span></h2></div><p>Each case follows the same path, so a reader new to the book can follow it and a reader who knows the book can go deeper.</p></div>'
          '<ol class="inside-grid">' + ''.join(f'<li{inside_art(i)[0]}>{inside_art(i)[1]}<span class="inside-number" aria-hidden="true">{i:02}</span><h3>{t}</h3><p>{p}</p></li>' for i, (t, p) in enumerate(inside_items, 1)) + '</ol></section>')

layers = ('<section class="digest-layers" aria-labelledby="layers-title"><div class="shell layers-grid"><div><p class="eyebrow">How a case is written</p>'
          '<h2 id="layers-title">Three layers.<br>Always labelled.</h2><p>Every digest keeps apart what the book says, what this week’s news and data say, and the reasoning that connects them. When the news updates, extends or contradicts the book, the digest says so.</p></div>'
          '<ol class="layer-list"><li><span class="layer-mark layer-book" aria-hidden="true">1</span><div><h3>What the book says</h3><p>The chapter, the model and its Key results, with links to the sections they come from.</p></div></li>'
          '<li><span class="layer-mark layer-news" aria-hidden="true">2</span><div><h3>What the news and data say</h3><p>Every outside fact with its source and date, and a note on anything that could not be verified.</p></div></li>'
          '<li><span class="layer-mark layer-reading" aria-hidden="true">3</span><div><h3>Our reading</h3><p>Which variable or parameter the news moves, and what the model predicts. Marked as reasoning, so you can disagree with it.</p></div></li></ol></div></section>')

followups = [f for d in DIGESTS for f in d.get('followups', [])]
first = DIGESTS[-1]
if followups:
    fu_body = '<div class="followup-list">' + ''.join(followup_html(f) for f in followups) + '</div>'
else:
    fu_body = (f'<p class="followup-empty">The first follow-up will revisit the cases of the <a href="{esc(first["page"])}">{day_label(first["id"])}</a> digest a few weeks from now. '
               'Each case already states its prediction:</p><ul class="followup-predictions">'
               + ''.join(f'<li>{tag(c["economy"])}<p>{esc(c["prediction"])}</p></li>' for c in first['cases']) + '</ul>')
track = ('<section class="digest-section shell" id="what-next" aria-labelledby="next-title"><div class="digest-heading"><div><p class="eyebrow">Follow the story</p>'
         '<h2 id="next-title">What happened next. <span>And the longer line.</span></h2></div><p>Every case ends with a prediction from its model. A few weeks later, a digest goes back to one of them and checks it against what happened: held, partly held, did not hold, or too early to tell.</p></div>'
         + fu_body +
         '<a class="tracker-teaser" href="tracker.html"><span class="eyebrow">Macro Tracker</span><strong>The rates, prices, exchange rates and balances of payments behind every digest, on one page</strong>'
         '<span>Fed, ECB and Bank of Japan policy rates, inflation in the U.S., the euro area and Japan, exchange rates, current accounts, trade balances and net foreign assets, China’s growth, lending rate, inflation, trade and saving, Bolivia’s reserves, inflation and exchange rate, and Chile’s policy rate, inflation, peso and copper price, with sources and dates.</span>'
         '<span class="digest-launch-arrow" aria-hidden="true">→</span></a></section>')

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
    search = ' '.join([d['week'], d['title'], d['summary'], *[' '.join([c['economy'], c['headline'], c['model'], c['model_says'], c['takeaway'], *[c['i18n'][l][k] for l in ('es', 'ja') for k in ('headline', 'model_says', 'takeaway')], *[byid[ch]['label'] + ' ' + byid[ch]['title'] for ch in c['chapters']]]) for c in d['cases']]])
    cases = ''.join(f'<li data-economy="{esc(c["economy"])}" data-chapters="{" ".join(c["chapters"])}">{tag(c["economy"])}<span class="case-headline">{esc(c["headline"])}</span><span class="case-chapters">{chapter_links(c)}<span class="case-checked"> · Sources checked on {day_label(c["sources_checked"])}</span></span></li>' for c in d['cases'])
    if d.get('international'):
        x = d['international']; links = ', '.join(f'<a href="{esc(byid[ch]["book"])}" {ext}>{short(ch)}</a>' for ch in x['chapters'])
        cases += (f'<li class="case-intl" data-economy="International economy" data-chapters="{" ".join(x["chapters"])}"><span class="economy economy-intl">International economy</span><span class="case-headline">{esc(x["headline"])}</span><span class="case-chapters">{links} · exchange rates and the balance of payments'
                  f'<span class="case-checked"> · Sources checked on {day_label(x["sources_checked"])}</span></span></li>')
        search += ' ' + ' '.join([INTL_LABELS['en'][0], *[t[k] for t in (x, x['i18n']['es'], x['i18n']['ja']) for k in ('headline', 'exchange_rates', 'balance_of_payments', 'model_says')]])
    fus = ''.join(followup_html(f) for f in d.get('followups', []))
    entries += (f'<article class="digest-entry" id="digest-{esc(d["id"])}" aria-labelledby="digest-{esc(d["id"])}-title" data-search="{esc(search)}" '
                f'data-economies="{esc("|".join(c["economy"] for c in d["cases"]))}" data-chapters="{" ".join(sorted({ch for c in d["cases"] for ch in c["chapters"]}))}">'
                f'<div class="digest-date"><span>Week of</span><strong>{day}</strong><span>{year}</span></div><div class="digest-entry-body">'
                f'<h3 id="digest-{esc(d["id"])}-title">{esc(d["title"])}</h3><p>{esc(d["summary"])}</p>' + strip(d) + f'<ul class="digest-cases">{cases}</ul>{summaries(d, d is latest)}'
                + (f'<div class="entry-followups"><p class="eyebrow">What happened next</p>{fus}</div>' if fus else '') +
                f'<div class="digest-actions"><a class="button primary" href="{esc(d["page"])}">Open the digest <span aria-hidden="true">→</span></a>'
                f'<a class="text-link" href="{esc(d["colab"])}" {ext}>Run it in Colab <span aria-hidden="true">↗</span></a>'
                f'<a class="text-link" href="{REPO}{esc(d["notebook"])}" {ext}>Notebook on GitHub <span aria-hidden="true">↗</span></a></div></div></article>')
filters = ('<div class="filter-bar digest-filters"><label>Search digests<input type="search" id="digest-search" placeholder="Try inflation, BoJ, or exchange rate…"></label>'
           '<label>Economy<select id="digest-economy"><option value="">All economies</option>' + ''.join(f'<option>{esc(e)}</option>' for e in ECONOMIES) + '</select></label>'
           '<label>Chapter<select id="digest-chapter"><option value="">All chapters</option>' + ''.join(f'<option value="{ch}">{esc(byid[ch]["label"])} · {esc(byid[ch]["title"])}</option>' for ch in used) + '</select></label>'
           '<p id="digest-count" role="status"></p></div>')
archive = (f'<section class="digest-archive shell" id="archive" aria-labelledby="archive-title"><div class="digest-heading"><div><p class="eyebrow">Archive</p>'
           f'<h2 id="archive-title">All digests <span>newest first</span></h2></div><p>A new digest is added every week. Filter by economy or chapter to find the case that fits a lecture.</p></div>'
           f'{filters}<div class="digest-list">{entries}</div><p class="empty" hidden>No digest matches. Try another search, economy or chapter.</p>'
           '<p class="resource-note">The digests are written with AI assistance from public news and data. Each one lists its sources and anything it could not verify; check important facts against those sources before you rely on them. Each digest opens on this site, with no account needed; the notebooks are kept in the <a href="https://github.com/quarcs-lab/macro102-hub/tree/main/digests">site’s repository</a> and open in Google Colab. The Spanish and Japanese summaries are translated with AI assistance.</p>'
           f'<div class="digest-close"><p class="eyebrow">Keep the question going</p><h2>Found a model you want to see whole?</h2><p>Every case links to its chapter. Work through the full model, its data and its figures in the book.</p><a class="button primary" href="{BOOK}">Open the book <span aria-hidden="true">↗</span></a></div></section>')
page('digest.html', 'Macro Digest', 'A weekly interactive macro digest: news from the world, the U.S., Japan, China, Bolivia and Chile read through the book’s models, with equations, interactive graphs, real data and a Colab notebook.',
     '<div class="digest-page">' + hero + inside + layers + track + use + archive + '</div>')

# The Snapshots page: the book's three country-snapshot collections and its Bolivia data guide, in one navigation
# tab (user decision, 2026-12-21: the navigation bar was running out of room).
snaps = [
    ('PWT Snapshots', 'The long run', PWT, '185 countries · 1950–2023', 'Penn World Table 11.0', 'Income per person, growth and its sources: capital, people and productivity.'),
    ('WEO Snapshots', 'The short run and policy', WEO, '197 countries and 12 groups · 1980–2031', 'IMF World Economic Outlook, October 2026, with projections', 'Business cycles, inflation, unemployment, government budgets and debt, and the external accounts.'),
    ('GMD Snapshots', 'The whole recorded history', GMD, '239 countries · 1210–2031', 'Global Macro Database, release 2026_09, with projections', 'Output and growth, prices, interest rates and money, exchange rates, trade, budgets and debt, and house prices.'),
]
# One illustration per Snapshot collection (issue #13), from assets/art/snapshots/; the Bolivia box uses assets/art/bolivia.jpg.
# The China and Chile boxes (issues #19 and #16) open each Snapshot with that economy and a few others drawn: the Snapshots read #c=ISO3,... from the address.
SNAP_ART = {'PWT Snapshots': 'pwt', 'WEO Snapshots': 'weo', 'GMD Snapshots': 'gmd'}
def snap_art(name):
    f = f'assets/art/snapshots/{SNAP_ART[name]}.jpg'
    return (f'<img class="snap-art" src="{f}" alt="" loading="lazy" decoding="async" width="800" height="450">', ' has-art') if (R / f).is_file() else ('', '')
bol_art = (R / 'assets/art/bolivia.jpg').is_file()
cl_art = (R / 'assets/art/chile.jpg').is_file()
cn_art = (R / 'assets/art/china.jpg').is_file()
CHILE_SET = 'CHL,PER,ARG,BOL,BRA'
CHINA_SET = 'CHN,USA,JPN,KOR,IND'
cards = ''.join(f'<article class="snap-card{snap_art(name)[1]}">{snap_art(name)[0]}<p class="eyebrow">{esc(kicker)}</p><h2>{esc(name)}</h2><p class="snap-scope">{esc(scope)}</p><p>{esc(desc)}</p><p class="snap-source">{esc(source)}</p><a class="button primary" href="{url}" {ext}>Open {esc(name)} <span aria-hidden="true">↗</span></a></article>' for name, kicker, url, scope, source, desc in snaps)
body = (intro('COUNTRY SNAPSHOTS · LEARN BY EXPLORING', 'Every economy.<br>On one page.', 'Interactive one-page summaries of every country, built from three public databases. Hover over a chart to read its values, compare up to five countries, change the years, and open the Python code behind any chart in Google Colab.', 'snapshots')
        + f'<section class="shell snap-section" aria-label="Snapshot collections"><div class="snap-grid">{cards}</div>'
        + f'<aside class="snap-country snap-china{" has-art" if cn_art else ""}">' + ('<img class="snap-country-art" src="assets/art/china.jpg" alt="" loading="lazy" decoding="async" width="1200" height="800">' if cn_art else '') + '<div><p class="eyebrow">China in the Macro Digest</p><h2>China in every Snapshot</h2><p>China has the largest GDP in the world at purchasing power parity and a case in every weekly digest. Open each Snapshot with China, the United States, Japan, South Korea and India already drawn: how it grew, how much it saves and invests, and its whole recorded history.</p></div>'
        + '<div class="snap-country-links">' + ''.join(f'<a class="button{" primary" if i == 0 else ""}" href="{url}#c={CHINA_SET}" {ext}>{esc(name.split()[0])} <span aria-hidden="true">↗</span></a>' for i, (name, _, url, *_r) in enumerate(snaps)) + '</div></aside>'
        + f'<aside class="snap-country snap-bolivia{" has-art" if bol_art else ""}">' + ('<img class="snap-country-art" src="assets/art/bolivia.jpg" alt="" loading="lazy" decoding="async" width="1200" height="800">' if bol_art else '') + f'<div><p class="eyebrow">For readers in Bolivia</p><h2>Bolivia in every chart</h2><p>Bolivia is in the data of almost every chart, but never drawn by default. The guide opens each Snapshot with Bolivia and its neighbours already drawn.</p></div><a class="button primary" href="{BOLIVIA}" {ext}>Open the Bolivia data guide <span aria-hidden="true">↗</span></a></aside>'
        + f'<aside class="snap-country snap-chile{" has-art" if cl_art else ""}">' + ('<img class="snap-country-art" src="assets/art/chile.jpg" alt="" loading="lazy" decoding="async" width="1200" height="800">' if cl_art else '') + '<div><p class="eyebrow">Chile in the Macro Digest</p><h2>Chile in every Snapshot</h2><p>Chile has a case in every weekly digest. Open each Snapshot with Chile and its neighbours, Peru, Argentina, Bolivia and Brazil, already drawn: the long run, the short run and policy, and the whole recorded history.</p></div>'
        + '<div class="snap-country-links">' + ''.join(f'<a class="button{" primary" if i == 0 else ""}" href="{url}#c={CHILE_SET}" {ext}>{esc(name.split()[0])} <span aria-hidden="true">↗</span></a>' for i, (name, _, url, *_r) in enumerate(snaps)) + '</div></aside>'
        + '<p class="resource-note">The Snapshots live in the book. Third-party datasets keep their source terms.</p></section>')
page('snapshots.html', 'Country Snapshots', 'Interactive one-page summaries of every economy: the long run (PWT), the short run and policy (WEO) and the whole recorded history (GMD), plus a guide to Bolivia in every chart.', '<div class="apps-page">' + body + '</div>')
