"""Build static, progressively enhanced pages from the checked-in resource manifest."""
import csv,json,math,re,html,hashlib
from urllib.parse import quote
from pathlib import Path
R=Path(__file__).resolve().parents[1]
# The look of the site (issue #32): one file per design idea in assets/look/, joined into assets/look.css and loaded last
# on every page. To drop an idea, delete its file (and revert its commit) and rebuild.
(R/'assets/look.css').write_text(''.join(f.read_text().rstrip()+'\n\n' for f in sorted((R/'assets/look').glob('*.css'))))
resources=json.loads((R/'data/resources.json').read_text()); esc=html.escape
BOOK='https://quarcs-lab.github.io/macro102-site/'
TUTORS='https://notebook.google.com/notebook/837887f1-e221-4181-b42f-ef2ae52378fa'   # the Gemini notebook explained on the AI Gemini Notebook page (tutors.html)
PWT=BOOK+'apps/pwt-snapshots.html'   # the book's interactive PWT Snapshots page: the long run (English only)
WEO=BOOK+'apps/weo-snapshots.html'   # its WEO Snapshots page: the short run and policy (English only)
GMD=BOOK+'apps/gmd-snapshots.html'   # its GMD Snapshots page: each economy's whole recorded history (English only)
BOLIVIA=BOOK+'apps/bolivia-data.html'   # its guide to Bolivia in every data chart (English only)
def versioned(path):
 return path+'?v='+hashlib.sha256((R/path).read_bytes()).hexdigest()[:12]
byid={r['id']:r for r in resources}
editorial=json.loads((R/'data/curriculum.json').read_text())
widgets=(R/'audio-player/players.html').read_text()
chunks=re.split(r'(?=<div class="podcast-widget" id=)',widgets)[1:]
widget_chunks={re.search(r'id="([^"]+)"',chunk).group(1):chunk for chunk in chunks}
english_podcasts=[r for r in resources if 'podcast' in r]
players={r['id']:widget_chunks[r['podcast']['id']] for r in english_podcasts}
players[english_podcasts[-1]['id']]=players[english_podcasts[-1]['id']][:-1]
player_assets='<link rel="stylesheet" href="audio-player/podcast-player.css"><script src="audio-player/podcast-player.js" defer></script>'
# The home page exists in English (index.html), Spanish (es/index.html) and Japanese (ja/index.html);
# so does the AI Gemini Notebook page (tutors.html, es/tutors.html, ja/tutors.html: scripts/build_tutors.py);
# every other page is English only. data/i18n/<lang>.json holds the home page's strings.
LANGS=('en','es','ja')
# Chapters whose video lecture is on YouTube: their home-page cards get a Video Overview button (assets/videos.js)
lectures=[v for v in json.loads((R/'data/videos.json').read_text())['videos'] if v['status']=='published'] if (R/'data/videos.json').is_file() else []
lecture_videos={v['id']:v['youtube_id'] for v in lectures}; lecture_seconds={v['id']:v['duration'] for v in lectures}
# The icons of the chapter buttons, drawn once per home page and reused by every card (<use href="#act-...">)
ICONS={
 'read':'<path d="M12 6.5C10.2 5 7.6 4.5 3.5 4.5v13.5c4.1 0 6.7.5 8.5 2 1.8-1.5 4.4-2 8.5-2V4.5c-4.1 0-6.7.5-8.5 2zM12 6.5V20"/>',
 'code':'<path d="m8 7.5-4.5 4.5L8 16.5M16 7.5l4.5 4.5-4.5 4.5M13.7 5l-3.4 14"/>',
 'video':'<path fill="currentColor" d="M8.5 5.8v12.4a.6.6 0 0 0 .9.5l9.8-6.2a.6.6 0 0 0 0-1L9.4 5.3a.6.6 0 0 0-.9.5z"/>',
 'podcast':'<path d="M4 15.5V12a8 8 0 0 1 16 0v3.5"/><rect x="3.5" y="13.5" width="4" height="6.5" rx="1.8" fill="currentColor"/><rect x="16.5" y="13.5" width="4" height="6.5" rx="1.8" fill="currentColor"/>',
 'data':'<path d="M3.5 20.5h17"/><g fill="currentColor"><rect x="5" y="12.5" width="3" height="5" rx=".6"/><rect x="10.5" y="8.5" width="3" height="9" rx=".6"/><rect x="16" y="4" width="3" height="13.5" rx=".6"/></g>',
 'figure':'<path d="M3.5 3.5v17h17"/><path d="M7 5.5c1.5 6 5 9.5 12 10.5M7 16c7-1 10.5-4.5 12-10.5"/>',
 'slides':'<path d="M3 4.5h18M4.5 4.5V15a1 1 0 0 0 1 1h13a1 1 0 0 0 1-1V4.5M12 16v2M8.5 20.5 12 18l3.5 2.5M8.5 12V9.5M12 12V8M15.5 12v-1.5"/>',
 'live':'<path d="M9.5 12.5V5.7a1.7 1.7 0 0 1 3.4 0v5l4.3.9a2 2 0 0 1 1.6 2.2l-.6 4.2a2.8 2.8 0 0 1-2.8 2.5h-2.7a3.5 3.5 0 0 1-2.7-1.3l-3.7-4.7a1.5 1.5 0 0 1 2.2-2z"/><path d="M6.8 7.5a4.5 4.5 0 0 1 8.8-1.8"/>',
 'quiz':'<circle cx="12" cy="12" r="8.5"/><path d="m8.3 12.3 2.5 2.5 5-5.3"/>',
 'full':'<path d="M4.5 9V4.5H9M15 4.5h4.5V9M19.5 15v4.5H15M9 19.5H4.5V15"/>',
 'open':'<path d="m6 9.5 6 6 6-6"/>'}
SPRITE='<svg class="act-sprite" width="0" height="0" aria-hidden="true">'+''.join(f'<symbol id="act-{n}" viewBox="0 0 24 24">{d}</symbol>' for n,d in ICONS.items())+'</svg>'
FONTS='family=Inter:wght@400;450;500;550;600;650;700;750;800&family=JetBrains+Mono:wght@400;500&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600'   # Google Fonts, every page
def page_fonts(name,lang,body):
 """Extra fonts for one page: on Japanese pages, Noto Serif JP with only the characters of the page's titles (a small file)."""
 if lang!='ja': return ''
 titles=''.join(re.sub(r'<[^>]+>','',html.unescape(t)) for t in re.findall(r'<(?:h1|h2|h3|strong)\b[^>]*>(.*?)</(?:h1|h2|h3|strong)>|<p class="(?:hero|podcast)-hook">(.*?)</p>',body,re.S) for t in t)
 chars=''.join(sorted({c for c in titles if ord(c)>0x2000}))
 return f'<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+JP:wght@600&text={quote(chars)}&display=swap" rel="stylesheet">'
I18N={lang:json.loads((R/f'data/i18n/{lang}.json').read_text()) for lang in LANGS}
HUB='https://quarcs-lab.github.io/macro102-hub/'
LIBRARY='https://quarcs-lab.github.io/pymacro102/'   # the website of the book's Python library
def relocate(s):
 """Make the relative links of a page written for the site root work one folder down (es/, ja/).
 index.html and tutors.html exist in every language, so links to them stay in the same folder; ../ is already relative."""
 return re.sub(r'(href|src|data-podcast)="(?!https?:|#|mailto:|data:|//|index\.html|tutors\.html|\.\./)([^"]*)"',r'\1="../\2"',s)
def page(name,title,description,body,lang='en'):
 S=I18N[lang]; C=S['chrome']; home=name=='index.html'; book=BOOK if lang=='en' else BOOK+lang+'/'
 urls=['index.html',book,'videos.html','podcasts.html','tutors.html','for-ai.html','data-apps.html','figure-apps.html','snapshots.html','digest.html','pymacro102.html',LIBRARY]   # the PWT, WEO and GMD Snapshots share one tab (snapshots.html)
 if lang=='ja': urls[3]='podcasts-ja.html'   # Japanese pages open the Japanese podcasts
 # The menu (assets/look/10-menu.css): Home, Book, Python Library (the website of pymacro102; the hub's own page about it is
 # in the second group), three groups and Macro Digest. Each group is a button that opens a small
 # panel on wide screens; in the phone menu its name is a heading and its links always show.
 link=[f'<a href="{url}"'+(' aria-current="page"' if url==name else '')+f'>{label}</a>' for label,url in zip(C['nav'],urls)]
 def group(key,label,items):
  current=' is-current' if any(urls[i]==name for i in items) else ''
  return f'<div class="nav-group{current}"><button type="button" class="nav-group-button" aria-expanded="false" aria-controls="menu-{key}">{label}<span class="nav-chevron" aria-hidden="true"></span></button><div class="nav-panel" id="menu-{key}" role="group" aria-label="{label}"><span class="nav-panel-label" aria-hidden="true">{label}</span>{"".join(link[i] for i in items)}</div></div>'
 watch,explore,learn=C['nav_groups']
 links=link[0]+link[1]+link[11]+group('watch',watch,(2,3))+group('data',explore,(6,7,10,8))+group('ai',learn,(4,5))+link[9]
 extra=('<link rel="stylesheet" href="'+versioned('assets/home.css')+'"><link rel="stylesheet" href="'+versioned('assets/videos.css')+'"><script src="'+versioned('assets/videos.js')+'" defer></script><script src="'+versioned('assets/hero-chart.js')+'" defer></script>') if home else ''   # videos.*: the Video Overview buttons' full-screen player
 if name in ('data-apps.html','figure-apps.html','snapshots.html'): extra='<link rel="stylesheet" href="'+versioned('assets/apps.css')+'">'
 if name=='podcasts.html': extra=player_assets+'<link rel="stylesheet" href="'+versioned('assets/podcasts.css')+'"><script src="'+versioned('assets/podcasts.js')+'" defer></script>'
 if name=='podcasts-ja.html': extra=player_assets+'<link rel="stylesheet" href="'+versioned('assets/podcasts.css')+'">'
 if name=='videos.html': extra='<link rel="stylesheet" href="'+versioned('assets/podcasts.css')+'"><link rel="stylesheet" href="'+versioned('assets/videos.css')+'"><script src="'+versioned('assets/videos.js')+'" defer></script>'   # the AI Videos page reuses the AI Podcasts layout
 if name=='tracker.html': extra='<link rel="stylesheet" href="'+versioned('assets/apps.css')+'"><link rel="stylesheet" href="'+versioned('assets/tracker.css')+'"><script src="'+versioned('assets/tracker.js')+'" defer></script>'
 if name=='digest.html': extra='<link rel="stylesheet" href="'+versioned('assets/digest.css')+'"><script src="'+versioned('assets/digest.js')+'" defer></script>'
 if name=='tutors.html': extra='<link rel="stylesheet" href="'+versioned('assets/ai.css')+'"><link rel="stylesheet" href="'+versioned('assets/tutors.css')+'"><script src="'+versioned('assets/ai.js')+'" defer></script>'
 if name=='for-ai.html': extra='<link rel="stylesheet" href="'+versioned('assets/ai.css')+'"><script src="'+versioned('assets/ai.js')+'" defer></script><link rel="alternate" type="text/plain" title="llms.txt" href="llms.txt">'
 if name=='pymacro102.html': extra='<link rel="stylesheet" href="'+versioned('assets/ai.css')+'"><link rel="stylesheet" href="'+versioned('assets/pymacro102.css')+'"><script src="'+versioned('assets/ai.js')+'" defer></script><script src="'+versioned('assets/pymacro102.js')+'" defer></script>'
 multi=home or name=='tutors.html'   # pages that exist in English, Spanish and Japanese
 folder=lambda l:'' if l=='en' else l+'/'
 canonical=HUB+folder(lang)+('' if home else name) if multi else HUB+name
 if name=='tutors.html':
  extra=''.join(f'<link rel="alternate" hreflang="{l}" href="{HUB}{folder(l)}tutors.html">' for l in LANGS)+f'<link rel="alternate" hreflang="x-default" href="{HUB}tutors.html">'+extra
 if home:
  # The language versions, the redirect/switcher script and, on es/ja, the strings for site.js and the player
  extra=''.join(f'<link rel="alternate" hreflang="{l}" href="{HUB}{"" if l=="en" else l+"/"}">' for l in LANGS)+f'<link rel="alternate" hreflang="x-default" href="{HUB}">'+extra
  extra='<script src="'+versioned('assets/i18n.js')+'"></script>'+extra
  if lang!='en': extra='<script>window.SITE_I18N='+json.dumps(S['js'],ensure_ascii=False)+';</script>'+extra   # before i18n.js
 bt=S['brand_title']
 # English · Español · 日本語 in the header, after the theme button (home and AI Gemini Notebook pages). On the home
 # pages the hrefs are relative to the site root and relocate() adjusts them on es/ja; on the AI Gemini Notebook pages
 # they are written relative to the page's own folder. Narrow screens show EN · ES · JA (assets/site.css).
 up='' if lang=='en' else '../'
 targets=[('en','English','./'),('es','Español','es/'),('ja','日本語','ja/')] if home else [(l,n,(up if l=='en' else up+l+'/')+'tutors.html' if l!=lang else 'tutors.html') for l,n in [('en','English'),('es','Español'),('ja','日本語')]]
 switcher='' if not multi else '<div class="lang-switch" role="group" aria-label="Language" translate="no">'+'<span class="lang-sep" aria-hidden="true">·</span>'.join(f'<a href="{href}" lang="{l}" hreflang="{l}" data-lang="{l}" title="{name}"'+(' aria-current="true"' if l==lang else '')+f'><span class="lang-long">{name}</span><span class="lang-short" aria-hidden="true">{l.upper()}</span></a>' for l,name,href in targets)+'</div>'
 s=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)} | {bt}</title><meta name="description" content="{esc(description)}"><meta name="theme-color" content="#0b1425"><meta property="og:title" content="{esc(title)} — {bt}"><meta property="og:description" content="{esc(description)}"><meta property="og:image" content="https://quarcs-lab.github.io/macro102-hub/assets/economic-world.jpg"><meta property="og:type" content="website"><link rel="canonical" href="{canonical}"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><script src="assets/theme.js"></script><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?{FONTS}&display=swap" rel="stylesheet">{page_fonts(name,lang,body)}<link rel="stylesheet" href="{versioned('assets/site.css')}"><script src="{versioned('assets/site.js')}" defer></script><script src="{versioned('assets/motion.js')}" defer></script>{extra}<link rel="stylesheet" href="{versioned('assets/look.css')}"></head><body><a class="skip" href="#main">{C['skip']}</a><header class="header"><div class="nav-shell"><a class="brand" href="index.html"><span class="brand-mark" aria-hidden="true">m<span>↗</span></span><span>{C['brand_html']}</span></a><nav id="navigation" aria-label="{C['nav_aria']}">{links}</nav><button class="icon-button" id="theme-toggle" aria-label="{C['theme_aria']}" title="{C['theme_title']}">☼</button>{switcher}<button class="menu-button" aria-controls="navigation" aria-expanded="false">{C['menu']}</button></div></header><main id="main">{body}</main><footer><div class="shell footer-inner"><div><a class="brand" href="index.html">{bt}</a><p>{C['footer_tagline']}</p><p>{C['footer_by']} <a href="https://carlos-mendez.org/">Carlos Mendez</a> · <a href="{book}">{C['read_book']}</a></p></div><div class="footer-meta"><a href="https://github.com/quarcs-lab/macro102-hub">{C['source_github']}</a><a href="https://github.com/quarcs-lab/macro102-hub/issues">{C['report_issue']}</a><p>© 2026 Carlos Mendez · <a href="{C['license']}">CC BY-NC 4.0</a></p></div></div><div class="shell credit">{C['credit_html']}</div></footer></body></html>'''
 if lang=='en' or name=='podcasts-ja.html': (R/name).write_text(s)
 else: (R/lang).mkdir(exist_ok=True); (R/lang/name).write_text(relocate(s))
def scene(name): return f'<img class="page-scene-art" src="assets/heroes/{name}.webp" alt="" width="1280" height="720" fetchpriority="high">'   # the opening picture of a page (assets/look/05-page-pictures.css)
def intro(kicker,title,desc,picture=''): return f'<section class="page-intro{" page-scene" if picture else ""} shell">{scene(picture) if picture else ""}<p class="eyebrow">{kicker}</p><h1>{title}</h1><p class="lead">{desc}</p></section>'
def searchbox(label): return f'<div class="filter-bar"><label>Search {label}<input type="search" id="resource-search" placeholder="Try growth, inflation, or Chapter 7…"></label><label>Topic<select id="topic-filter"><option value="">All topics</option>'+''.join(f'<option>{esc(g)}</option>' for g in dict.fromkeys(r['group'] for r in resources))+'</select></label><p id="result-count" role="status"></p></div>'
# The Japanese home page's cards play the Japanese episodes: {chapter id: episode of data/podcasts-ja.json that is on the website}
JAPANESE_CATALOG=json.loads((R/'data/podcasts-ja.json').read_text())
JAPANESE_EPISODES=[item for item in JAPANESE_CATALOG['episodes'] if item.get('status') in ('publicly_verified','website_ready_spotify_pending')]
JAPANESE_OF={f"ch{item['chapter']:02d}":item for item in JAPANESE_EPISODES}
def localize_player(chunk,lang,r,label,title,item=None):
 """Translate the visible labels of a podcast widget. item: the Japanese episode on a Japanese card, whose buttons then also
 open the study page (Japanese and English side by side) and the chapter's English episode; without it the audio stays English."""
 P=I18N[lang]['player']; short=r['label'].replace(' 0',' ')   # "Chapter 1", as the widget writes it
 if item:
  link=lambda url,text,out: f'<a class="podcast-action-link" href="{esc(url)}"'+(f' target="_blank" rel="noopener" aria-label="{text} (opens in a new tab)"' if out else '')+f'>{text}</a>'
  more='\n    '+link(item['transcript_page'],P['own_study'],True)+'\n    '+link(f"podcasts.html#chapter-{item['chapter']}",P['own_english'],False)+'\n  '
  chunk,placed=re.subn(r'\s*(</div>\s*<div id="[^"]+-transcript")',lambda m:more+m.group(1),chunk,count=1); assert placed==1,item['id']
  chunk=chunk.replace(' AI podcast · ',P['own_eyebrow'])
 chunk=chunk.replace(f"{short} · {r['title']}",P['episode'].format(label=label,title=title))
 chunk=chunk.replace(f"{short} mind map",P['mind_map_of'].format(label=label))
 chunk=re.sub(r'<noscript>.*?</noscript>','',chunk,count=1,flags=re.S)
 for english,translated in P['labels'].items(): chunk=chunk.replace(english,translated)
 return chunk
HERO_NOTEBOOK='https://colab.research.google.com/github/quarcs-lab/macro102-hub/blob/main/notebooks/why-are-some-countries-richer.ipynb'   # rebuilds the chart step by step (English only)
HERO_COUNTRIES=('USA','JPN','CHL','CHN','IND','BOL'); HERO_ADDED=('CHL','BOL')   # in the order of 2022 incomes; the visitor adds Chile and Bolivia
def hero_chart(lang):
 """The chart that opens the home page (assets/look/02-opening-chart.css): GDP per person, 1950 to 2022, from data/hero-income.csv.
 The page holds the finished chart; assets/hero-chart.js then reads any year (pointer, touch, year slider), in the takeaway line too, adds Bolivia and Chile,
 and switches to the ratio scale of Chapter 3, whose grid is already here, hidden."""
 S=I18N[lang]; T=S['hero_chart']; W,H,left,top,right,bottom=900,620,56,40,150,54
 X=lambda year:left+(year-1950)/72*(W-left-right); Y=lambda v:H-bottom-v/80000*(H-top-bottom)
 panel={iso:[] for iso in HERO_COUNTRIES}
 with open(R/'data/hero-income.csv',encoding='utf-8') as f:
  for r in csv.DictReader(f): panel[r['iso3']].append(int(r['gdppc']))
 assert all(len(v)==73 and max(v)<80000 for v in panel.values())   # every year from 1950 to 2022, inside the axis
 value={iso:T['value'].replace('{n}',f'{v[-1]/1000:.0f}') for iso,v in panel.items()}
 money=lambda v:T['money'].replace('{v}',f'{round(v,-2):,}'.replace(',',T['thousands']))
 grid=lambda y,label:f'<line class="grid" x1="{left}" x2="{W-right}" y1="{y:.1f}" y2="{y:.1f}"/><text class="tick" x="{left-12}" y="{y+4:.1f}" text-anchor="end">{label}</text>'
 ratio=lambda v:H-bottom-math.log(v)/math.log(80)*(H-top-bottom)   # the ratio scale runs from 1 to 80 thousand dollars; hero-chart.js uses the same rule
 svg='<g class="scale-level">'+''.join(grid(Y(v*1000),v) for v in (0,20,40,60,80))+'</g><g class="scale-ratio">'+''.join(grid(ratio(v),v) for v in (1,2,4,8,16,32,64))+'</g>'
 svg+=''.join(f'<text class="tick" x="{X(year):.1f}" y="{H-bottom+28}" text-anchor="middle">{year}</text>' for year in (1950,1970,1990,2010,2022))
 for iso in reversed(HERO_COUNTRIES):
  line='M'+'L'.join(f'{X(1950+i):.1f} {Y(v):.1f}' for i,v in enumerate(panel[iso])); x,y=X(2022),Y(panel[iso][-1])
  area=f'<path class="area" d="{line}L{x:.1f} {Y(0):.1f}L{X(1950):.1f} {Y(0):.1f}Z"/>' if iso=='USA' else ''
  svg+=f'<g class="country-{iso.lower()}{" is-off" if iso in HERO_ADDED else ""}" data-country="{iso}">{area}<path class="glow" d="{line}"/><path class="line" pathLength="1" d="{line}"/><circle class="end" cx="{x:.1f}" cy="{y:.1f}" r="6"/><g class="label"><text class="name" x="{x+16:.1f}" y="{y-1:.1f}">{T["countries"][iso]}</text><text class="value" x="{x+16:.1f}" y="{y+18:.1f}">{value[iso]}</text></g></g>'
 svg+=f'<line class="cursor" x1="0" x2="0" y1="{top}" y2="{H-bottom}"/>'
 alt=esc(T['alt'].format(**value))
 times=f"{panel['USA'][-1]/panel['IND'][-1]:.1f}".replace('.',T['decimal'])   # how many times the income of India, in 2022
 rows=''.join(f'<li class="country-{iso.lower()}{" is-off" if iso in HERO_ADDED else ""}" data-country="{iso}"><span>{T["countries"][iso]}</span><b>{money(panel[iso][-1])}</b></li>' for iso in HERO_COUNTRIES)
 add=''.join(f'<button type="button" class="country-{iso.lower()}" data-add="{iso}" aria-pressed="false">{T["countries"][iso]}</button>' for iso in reversed(HERO_ADDED))
 data=json.dumps({'x':[left,W-right],'y':[H-bottom,top],'top':80000,'incomes':panel,'money':T['money'],'thousands':T['thousands'],'decimal':T['decimal']},ensure_ascii=False,separators=(',',':'))
 return f'''<figure class="hero-data"><figcaption><strong>{T["title"]}</strong><em>{T["takeaway"].replace("{year}","<time>2022</time>").replace("{x}",f"<b>{times}</b>")}</em><span class="hero-unit"><span class="scale-level">{T["unit"]}</span><span class="scale-ratio">{T["scale_unit"]}</span></span></figcaption><div class="hero-plot"><svg viewBox="0 0 {W} {H}" role="img" aria-label="{alt}">{svg}</svg><div class="hero-year"><input type="range" min="1950" max="2022" value="2022" step="1" aria-label="{T["year"]}"><output aria-hidden="true">2022</output></div><div class="hero-straight scale-ratio" aria-hidden="true">{T["scale_note"]}</div><div class="hero-reading" aria-hidden="true"><strong>2022</strong><ul>{rows}</ul></div></div><div class="hero-controls"><div class="hero-add" role="group" aria-label="{T["add"]}"><span aria-hidden="true">{T["add"]}</span>{add}</div><button type="button" class="hero-scale" role="switch" aria-checked="false" aria-label="{T["scale"]}"><span>{T["scale_button"]}</span></button></div><div class="hero-notebook"><a class="button" href="{HERO_NOTEBOOK}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#act-code"/></svg><span>{S["card"]["open_notebook"]}</span> <span aria-hidden="true">↗</span></a><span>{T["notebook"]}</span></div><p>{T["source"]} · <a href="{byid["ch03"]["book"]}">{S["explore_chapter"].format(n=3)} <span aria-hidden="true">↗</span></a></p><script type="application/json">{data}</script></figure>'''
# The book's parts: the color name (assets/look/03-part-colors.css) and the banner picture of each
PARTS={'Foundations':('foundations','assets/art/digest-hero.jpg'),'Long-run growth':('growth','assets/scenes/growth.jpg'),'Labor & inflation':('labor','assets/scenes/employment.jpg'),
 'Business cycles & policy':('cycles','assets/scenes/policy.jpg'),'Decisions & the global economy':('global','assets/scenes/global.jpg')}
def home(lang):
 S=I18N[lang]; K=S['card']; en=lang=='en'
 titles=S.get('titles',{}); groups=S.get('groups',{}); text=S.get('curriculum',editorial)
 def title_of(r): return r['title'] if en else titles[r['id']]
 def group_of(r): return r['group'] if en else groups[r['group']]
 def label_of(r): return K['chapter_label'].format(n=r['id'][2:] if en else int(r['id'][2:])) if r['id'].startswith('ch') else K['appendix_label'].format(n=r['id'][-1])
 slide_html=''
 for i,sl in enumerate(S['slides']):
  id=sl['id']; chart=f'assets/charts/{id}.svg' if en else f'assets/charts/{id}-{lang}.svg'
  slide_html+=f'<article class="question-slide" data-slide="{i}" aria-label="{S["slide_aria"].format(n=i+1,topic=sl["topic"])}"'+(' hidden' if i else '')+f'><img class="scene-art" src="assets/scenes/{id}.jpg" alt="" aria-hidden="true" width="1200" height="800" loading="lazy" decoding="async"><div class="slide-intro"><p class="eyebrow">{sl["topic"]}</p><h2>{sl["question"]}</h2></div><img class="chart" src="{versioned(chart)}" alt="{sl["alt"]}" width="640" height="360"><div class="slide-caption"><p>{sl["description"]}</p><div class="chart-meta">{sl["source"]}</div><a href="{byid[sl["chapter"]]["book"]}">{S["explore_chapter"].format(n=int(sl["chapter"][2:]))} <span aria-hidden="true">↗</span></a></div></article>'
 selectors=''.join(f'<button class="question-selector" data-go="{i}" aria-label="{S["show_question"].format(n=i+1,label=label)}" aria-pressed="{str(i==0).lower()}">{label}</button>' for i,label in enumerate(S['topic_labels']))
 hero=S['hero_html'].replace('{chart}',hero_chart(lang)).replace('{ch1}',byid['ch01']['book']).replace('{slides}',slide_html).replace('{selectors}',selectors)
 chapters=[r['id'] for r in resources if r['id'].startswith('ch')]
 assert set(lecture_videos)==set(chapters)=={r['id'] for r in english_podcasts}==set(JAPANESE_OF)   # the strip below the opening: one video and one podcast per chapter, in both languages
 for name,n in (('chapters',len(chapters)),('appendices',len(resources)-len(chapters)),('videos',len(lecture_videos)),('podcasts',len(JAPANESE_OF))): hero=hero.replace('{'+name+'}',str(n))
 hero=hero.replace('{minutes}',str(round(lecture_seconds['ch01']/60))).replace('{ch1_video}',lecture_videos['ch01']).replace('{ch1_title}',esc(label_of(byid['ch01'])+': '+title_of(byid['ch01'])))
 def card(r):
  e=text[r['id']]; chapter=r['id'].startswith('ch'); number=r['id'][2:] if chapter else r['id'][-1]
  anchor=f"chapter-{int(number)}" if chapter else f"appendix-{number.lower()}"
  label=label_of(r); title=title_of(r)
  # The card's buttons, in three rows (assets/home.css): read or run the chapter; watch or listen; the study tools.
  # Every button has its own icon (ICONS) and color (its act-* class).
  icon=lambda n:f'<svg class="act-icon" viewBox="0 0 24 24" aria-hidden="true"><use href="#act-{n}"/></svg>'
  minutes=lambda seconds:K['minutes'].format(n=round(seconds/60))
  def action(kind,name,text_,url,extra='',mark='',row='tool'):
   opens=extra or 'target="_blank" rel="noopener"'
   return f'<a class="chapter-action act-{row} act-{kind}" href="{esc(url)}" {opens}><span class="act-chip">{icon(name)}</span><span class="act-text">{text_}</span>{mark}</a>'
  arrow='<span class="act-mark" aria-hidden="true">↗</span>'
  main=action('read','read',K['read_chapter'] if chapter else K['read_appendix'],r['book'],mark=arrow,row='main')+action('code','code',K['open_notebook'],r['colab'],mark=arrow,row='main')
  media=''
  if r['id'] in lecture_videos:   # plays here in full screen; without JavaScript it opens the lecture's card on AI Videos
   media+=action('video','video',f'{K["video"]}<small>{minutes(lecture_seconds[r["id"]])}</small>',f'videos.html#{anchor}',f'data-video="{esc(lecture_videos[r["id"]])}" data-title="{esc(label+": "+title)}" aria-haspopup="dialog"',f'<span class="act-mark">{icon("full")}</span>','media')
  item=JAPANESE_OF.get(r['id']) if lang=='ja' else None   # the Japanese episode, where there is one
  player=players.get(r['id'],'') if not item else widget_chunks[item['id']]
  length=K['minutes'].format(n=round(r['podcast']['duration']/60)) if player and not item else K['minutes_own'].format(n=round(item['duration']/60)) if item else ''
  if player:   # opens the player below the buttons: podcast-player.js looks for this button inside the .podcast-widget
   controls=re.search(r'data-podcast-toggle aria-expanded="false" aria-controls="[^"]+"',player).group(0)
   media+=f'<button type="button" class="chapter-action act-media act-podcast" {controls}><span class="act-chip">{icon("podcast")}</span><span class="act-text">{S["listen"]}<small>{length}</small></span><span class="act-mark">{icon("open")}</span></button>'
  tools=[action(kind,kind,K[key],r['apps'][app]['url']) for app,kind,key in [('data','data','data_apps'),('model','figure','figure_apps')] if app in r['apps']]
  # one slides button (user decision, 2026-12-31): the class version of the deck (?core); its title slide has the buttons to the
  # class notebook and to the full deck. The hub does not link to AhaSlides.
  if r.get('slides'): tools.append(action('slides','slides',K['slides'],r['slides']+'?core'))
  if r.get('quiz'): tools.append(action('quiz','quiz',K['quiz'],r['quiz']))   # the chapter quiz (/write-quiz)
  links=f'<div class="chapter-actions"><div class="act-row">{main}</div>'+(f'<div class="act-row">{media}</div>' if media else '')+(f'<div class="act-tools act-tools-{len(tools)}">{"".join(tools)}</div>' if tools else '')+'</div>'
  if player:
   player,placed=re.subn(r'<div class="podcast-launch-row">.*?</div>',lambda m:links,player,count=1,flags=re.S); assert placed==1,r['id']
   links=''
   if not en: player=localize_player(player,lang,r,label,title,item)
  tag=f'<span class="chapter-tag">{K["start_here"]}</span>' if r['id']=='ch01' else ''
  search=label+' '+title+' '+e['question']+' '+group_of(r)
  if not en: search=r['label']+' '+search+' '+r['title']   # English chapter numbers and titles match too
  # The picture of the card: the mind map, which opens in the viewer. A new appendix has no map yet: its card shows one of its
  # own figures and opens the page of the appendix.
  if r.get('mindmap'): picture=f'''<a class="chapter-thumb" href="{esc(r['mindmap'])}" data-map-title="{esc(label+': '+title)}" aria-label="{esc(K['enlarge'].format(label=label))}" target="_blank" rel="noopener"><img src="{r['preview']}" alt="{esc(K['map_alt'].format(label=label,title=title))}" loading="lazy" width="900" height="506"><span class="art-caption">{K['map_caption']} <span aria-hidden="true">↗</span></span></a>'''
  else: picture=f'''<a class="chapter-thumb no-map" href="{esc(r['book'])}" target="_blank" rel="noopener"><img src="{r['preview']}" alt="{esc(K['figure_alt'].format(label=label,title=title))}" loading="lazy" width="900" height="506"><span class="art-caption">{K['figure_caption']} <span aria-hidden="true">↗</span></span></a>'''
  return f'''<article id="{anchor}" class="chapter-card resource" data-topic="{esc(group_of(r))}" data-search="{esc(search)}" aria-labelledby="title-{r['id']}"><div class="chapter-top"><span class="chapter-number">{number}</span><span class="chapter-method">{esc(title)}</span>{tag}</div><div class="chapter-story"><h3 id="title-{r['id']}">{esc(e['question'])}</h3><p>{esc(e['introduction'])}</p></div>{picture}{links}{player}</article>'''
 search=f'<div class="filter-bar"><label>{S["search_label"].format(label=S["search_target"])}<input type="search" id="resource-search" placeholder="{S["search_placeholder"]}"></label><label>{S["topic_label"]}<select id="topic-filter"><option value="">{S["all_topics"]}</option>'+''.join(f'<option>{esc(g)}</option>' for g in dict.fromkeys(group_of(r) for r in resources))+'</select></label><p id="result-count" role="status"></p></div>'
 directory='<section class="home-curriculum" id="curriculum" aria-labelledby="curriculum-title"><div class="shell"><span id="chapters" class="anchor-alias"></span><div class="section-heading curriculum-heading"><div>'+S['curriculum_heading_html']+'</div>'+search+player_assets+SPRITE
 for group in dict.fromkeys(r['group'] for r in resources if r['id'].startswith('ch')):
  name=group if en else groups[group]
  members=[r for r in resources if r['group']==group]; part,scene=PARTS[group]
  span=S['parts']['range'].format(a=int(members[0]['id'][2:]),b=int(members[-1]['id'][2:]))
  directory+=f'<section class="curriculum-group part-{part}" aria-label="{esc(name)}"><div class="part-banner"><img src="{scene}" alt="" loading="lazy" decoding="async" width="1200" height="800"><div><p class="part-chapters">{span}</p><h3 class="group-title">{esc(name)}</h3><p class="part-text">{esc(S["parts"]["text"][group])}</p></div></div><div class="chapter-grid">'+''.join(card(r) for r in resources if r['group']==group)+'</div></section>'
 directory+='<details class="appendices part-appendices" id="appendices"><summary><span>'+S['appendices_summary_html']+'</span><span class="overview-toggle" aria-hidden="true">+</span></summary><div class="chapter-grid">'+''.join(card(r) for r in resources if r['id'].startswith('app'))+f'</div></details><p class="empty" hidden>{S["empty"]}</p><p class="curriculum-credit">{S["curriculum_credit"]}</p></div></section>'
 page('index.html',S['page_title'],S['page_description'],hero+S['pillars_html']+directory+S['viewer_html'],lang)
for lang in LANGS: home(lang)
# App collections share chapter questions and mind maps with the listening page.
for kind,name,label,hook,desc,featured_id in [
 ('data','data-apps.html','Data Apps','Find the facts.<br>Ask better questions.','Explore the evidence behind the book. Compare economies, trace changes over time, and discover the patterns that macroeconomic models aim to explain.','ch03'),
 ('model','figure-apps.html','Model Apps','Change an assumption.<br>See the economy respond.','Put the book’s models to work. Explore interactive figures, change parameters, and follow the mechanisms connecting growth, employment, inflation, and policy.','ch05')]:
 available=[r for r in resources if kind in r['apps']]
 featured=byid[featured_id]; fe=editorial[featured_id]
 noun='data' if kind=='data' else 'model'
 feature_caption='Trace living standards across countries and centuries.' if kind=='data' else 'Explore saving, capital accumulation, and the steady state.'
 # the Data Apps page also points to the book's WEO Snapshots page (every country's short run and policy),
 # its GMD Snapshots page (every country's whole recorded history; 2026-12-02)
 # and to its Bolivia data guide (user decision, 2026-11-18: for the author's students in Bolivia)
 snapshot_links=(f'<a class="text-link" href="{WEO}">Explore WEO Snapshots <span aria-hidden="true">↗</span></a>'
                 f'<a class="text-link" href="{GMD}">Explore GMD Snapshots <span aria-hidden="true">↗</span></a>'
                 f'<a class="text-link" href="{BOLIVIA}">Bolivia data guide <span aria-hidden="true">↗</span></a>') if kind=='data' else ''
 body=f'''<div class="apps-page"><section class="apps-hero page-scene shell" aria-labelledby="page-title">{scene(name[:-5])}<div class="apps-hero-copy"><p class="eyebrow"><span class="status-dot" aria-hidden="true"></span>{len(available)} CHAPTER COLLECTIONS. LEARN BY DOING.</p><h1 id="page-title">{label.split()[0]} <span>Apps</span></h1><p class="apps-hook">{hook}</p><p class="apps-description">{desc}</p><div class="actions"><a class="button primary" href="#app-collections">Explore {label} <span aria-hidden="true">↓</span></a>{snapshot_links}</div><p class="apps-hero-note">Start with a question. Open a chapter. Explore the {noun}.</p><div class="apps-facts"><span><strong>{len(available)}</strong> chapter collections</span><span><strong>Interactive</strong> exploration</span><span>From the book · Organized by chapter</span></div></div><figure class="apps-feature"><div class="apps-feature-top"><p class="eyebrow">FEATURED CHAPTER</p><span>{esc(featured['label'])}</span></div><a class="apps-feature-map" href="{esc(featured['mindmap'])}" target="_blank" rel="noopener" aria-label="Enlarge {esc(featured['label'])} mind map"><img src="{featured['preview']}" alt="{esc(featured['title'])} mind map" width="900" height="506" fetchpriority="high"><span>Explore the mind map <span aria-hidden="true">↗</span></span></a><p class="apps-feature-title">{esc(featured['title'])}</p><h2>{esc(fe['question'])}</h2><p class="apps-feature-description">{feature_caption}</p><figcaption><a href="{esc(featured['apps'][kind]['url'])}"><span class="apps-launch-icon" aria-hidden="true">↗</span><span>Open {label}<small>{esc(featured['label'])} collection</small></span><span class="apps-launch-arrow" aria-hidden="true">→</span></a></figcaption></figure></section><section class="apps-collection" id="app-collections" aria-labelledby="collection-title"><div class="shell"><div class="apps-collection-heading"><div><p class="eyebrow">EXPLORE BY CHAPTER</p><h2 id="collection-title">One question.<br><span>A way to explore it.</span></h2></div><p>Choose a chapter below. Use its mind map to see the big picture, then open the apps to investigate the details.</p></div>'''+searchbox('chapter collections')+'<div class="apps-chapter-grid">'
 for r in available:
  e=editorial[r['id']]; app=r['apps'][kind]
  searchable=' '.join([r['label'],r['title'],e['question'],r['group'],*[html.unescape(t) for t in app['topics']]])
  body+=f'''<article id="chapter-{int(r['id'][2:])}" class="apps-chapter-card resource" data-topic="{esc(r['group'])}" data-search="{esc(searchable)}" aria-labelledby="question-{r['id']}"><div class="apps-chapter-header"><span class="apps-chapter-number" aria-hidden="true">{r['id'][2:]}</span><div><p class="eyebrow">{esc(r['label'])} · {esc(r['group'])}</p><p class="apps-chapter-title">{esc(r['title'])}</p></div></div><h3 id="question-{r['id']}">{esc(e['question'])}</h3><p class="apps-chapter-description">{esc(e['introduction'])}</p><a class="apps-chapter-map" href="{esc(r['mindmap'])}" target="_blank" rel="noopener" aria-label="Enlarge {esc(r['label'])} mind map"><img src="{r['preview']}" alt="{esc(r['title'])} mind map" loading="lazy" width="900" height="506"><span>Explore the chapter map <span aria-hidden="true">↗</span></span></a><div class="apps-chapter-actions"><a class="button primary" href="{esc(app['url'])}">Open {label} <span aria-hidden="true">↗</span></a><a class="text-link" href="{esc(r['book'])}">Read chapter <span aria-hidden="true">↗</span></a></div></article>'''
 body+='</div><p class="empty" hidden>No matching chapter collections. Try another search or topic.</p>'
 body+='</div></section></div>'
 page(name,label,desc,body)
# The listening page adapts generated widgets; managed player files stay untouched.
episodes=[r for r in resources if 'podcast' in r]
config=json.loads((R/'player-config.json').read_text())
episode_config={r['id']:ep for r,ep in zip(episodes,config['episodes'])}
for ep in config['episodes']:
 if ep['id'] not in episode_config:
  episode_config[ep['id']]=ep
  players[ep['id']]=widget_chunks[ep['id']]
JAPANESE_IN_PRODUCTION=[item for item in JAPANESE_CATALOG['episodes'] if item.get('status')=='audio_review_in_progress']
JAPANESE_LISTING=sorted(JAPANESE_EPISODES+JAPANESE_IN_PRODUCTION,key=lambda item:item['chapter'])
def duration_label(seconds):
 seconds=int(seconds)
 return f'{seconds//60:02d}:{seconds%60:02d}'
def listening_player(r):
 chunk=players[r['id']]
 chunk=re.sub(r'<div class="podcast-launch-row">.*?</div>', '', chunk, count=1, flags=re.S)
 chunk=re.sub(r'<noscript>.*?</noscript>', '', chunk, count=1, flags=re.S)
 chunk=re.sub(r'<a class="podcast-mindmap".*?</a>', '', chunk, count=1, flags=re.S)
 # Keep the runtime's disclosure hooks in the DOM, but show controls immediately here.
 ep=episode_config[r['id']]
 hook=f'<button hidden data-podcast-toggle aria-expanded="true" aria-controls="{ep["id"]}-player" type="button">Open audio player</button>'
 chunk=chunk.replace('<section ',hook+'<section ',1)
 chunk=chunk.replace('class="podcast-player"','class="podcast-player episode-player"',1)
 chunk=re.sub(r'(<section[^>]+) hidden>',r'\1 tabindex="-1">',chunk,count=1)
 chunk=chunk.replace('class="podcast-close"','hidden class="podcast-close"',1)
 if r['id'].startswith('podcast-ja-'):
  transcript_link=f'<a class="podcast-action-link" href="{esc(ep["study_url"])}" target="_blank" rel="noopener" aria-label="English Japanese transcript (opens in a new tab)"><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M14 3h7v7m0-7L10 14"/><path d="M10 3H3v18h18v-7"/></svg>English Japanese transcript</a>\n    '
  spotify_anchor=r'(?=\s*<a class="podcast-action-link" href="https://open\.spotify\.com/episode/)'
  target=spotify_anchor if re.search(spotify_anchor,chunk) else r'(?=\s*<a class="podcast-action-link" href="audio-player/transcripts/)'
  chunk=re.sub(target, '\n    '+transcript_link, chunk, count=1)
  for english, japanese in {
   'Chapter 1 · Macroeconomics': '第1章 · マクロ経済学入門',
   '第1章 · マクロ経済学入門': '第1章 · マクロ経済学入門',
   'AI podcast · ': '日本語版 AI音声 · ',
   'Now: Opening': '再生中：はじめに',
   'Close the podcast player': 'プレーヤーを閉じる',
   'Your browser does not support audio playback. You can read the transcript below.': 'お使いのブラウザーは音声再生に対応していません。下のトランスクリプトをお読みください。',
   'Seek in podcast': 'ポッドキャストの再生位置',
   'Back 15 seconds': '15秒戻る',
   'Play podcast': 'ポッドキャストを再生',
   'Forward 30 seconds': '30秒進む',
   'Playback speed: 1×. Click to change': '再生速度：1×。クリックで変更',
   'Episode sections': 'エピソードのセクション',
   '<span>Read along</span>': '<span>文字を追う</span>',
   'Open Transcript': '日本語トランスクリプト',
   'Listen on Spotify': 'Spotifyで聴く',
   ' (opens in a new tab)': '（新しいタブで開きます）',
   'Timed transcript. Select a passage to seek.': '時間付きトランスクリプト。段落を選ぶとその位置へ移動します。',
   '> Follow audio<': '> 音声に合わせて移動<',
   ' podcast study player"': 'の日本語ポッドキャスト・プレーヤー"',
   ' podcast">': 'の日本語ポッドキャスト">',
  }.items():
   if english != japanese: chunk=chunk.replace(english,japanese)
 return '\n'.join(line.rstrip() for line in chunk.replace('<h5>','<h3>').replace('</h5>','</h3>').splitlines())+'\n'

def replace_div_contents(document, opening_tag, content):
 start=document.index(opening_tag)
 content_start=start+len(opening_tag)
 tags=re.finditer(r'</?div\b[^>]*>',document[content_start:])
 depth=1
 for match in tags:
  token=match.group(0)
  depth += -1 if token.startswith('</') else 1
  if depth==0:
   closing_start=content_start+match.start()
   return document[:content_start]+content+document[closing_start:]
 raise ValueError(f'Unclosed integration wrapper: {opening_tag}')
first=episodes[0]; first_ep=episode_config[first['id']]
total_minutes=round(sum(r['podcast']['duration'] for r in episodes)/60)
body=f'''<div class="podcasts-page"><section class="podcast-hero page-scene shell" aria-labelledby="page-title">{scene("podcasts")}<div class="podcast-hero-copy"><p class="eyebrow"><span class="status-dot" aria-hidden="true"></span>21 CHAPTERS. A NEW WAY TO LISTEN.</p><h1 id="page-title">AI <span>Podcasts</span></h1><p class="podcast-hook">Hear the question.<br>Follow the reasoning.</p><p class="podcast-description">From rising living standards to recessions and inflation, explore the ideas behind the whole economy. Listen at your own pace, jump to a section, or follow the conversation word by word.</p><div class="podcast-hero-actions"><a class="button primary" href="#episodes">Explore the episodes <span aria-hidden="true">↓</span></a><a class="button secondary" href="podcasts-ja.html" lang="ja" hreflang="ja">Explore the episodes in Japanese <span aria-hidden="true">↗</span></a><p>Start at Chapter 1, or follow your curiosity.</p></div><div class="collection-facts"><span><strong>21</strong> English episodes</span><span><strong>{total_minutes}</strong> minutes of listening</span><span>Read along as you listen</span></div></div><figure class="podcast-feature" aria-labelledby="featured-title"><div class="feature-top"><span class="eyebrow">YOUR FIRST LISTEN</span><span class="tiny-tag">CHAPTER 01 · {duration_label(first['podcast']['duration'])}</span></div><a class="featured-art" href="#chapter-1" aria-label="Explore Chapter 1: Introduction to Macroeconomics"><img src="{first['preview']}" width="900" height="506" alt="Introduction to Macroeconomics: the chapter mind map" fetchpriority="high"></a><h2 id="featured-title">What can we learn by looking at the whole economy?</h2><p>Income. Jobs. Prices.<br>Start with the questions that connect them.</p><figcaption><button class="feature-listen" type="button" data-podcast-start="{first_ep['id']}-player" hidden><span class="listen-circle" aria-hidden="true">▶</span><span>Start listening<small>Introduction to Macroeconomics · Chapter 1</small></span><span class="listen-arrow" aria-hidden="true">↘</span></button><noscript><a href="#chapter-1">Go to Chapter 1’s audio player ↓</a></noscript></figcaption></figure></section><section class="shell episode-collection" id="episodes" aria-labelledby="episodes-title"><div class="collection-heading"><div><p class="eyebrow">THE LISTENING COLLECTION</p><h2 id="episodes-title">One chapter. One big question.</h2></div><p>Explore the facts. Follow the model.<br>Connect the reasoning to the real world.</p></div>'''
body+='<nav class="episode-directory" aria-label="Jump to a podcast chapter">'+''.join(f'<a href="#chapter-{int(r["id"][2:])}"><span>{r["id"][2:]}</span>{esc(r["title"])}<span class="chapter-arrow" aria-hidden="true">↗</span></a>' for r in episodes)+'</nav>'
body+='<div class="listening-guide"><span class="guide-icon" aria-hidden="true">♫</span><p><strong>Make it your conversation.</strong> Change the speed, revisit a section, or select <strong>Read along</strong> to follow the transcript. Each episode also opens on Spotify.</p><span class="guide-label">LISTEN · PAUSE · REFLECT</span></div>'+searchbox('episodes')+'<div class="episodes">'
for r in episodes:
 e=editorial[r['id']]; ep=episode_config[r['id']]; n=int(r['id'][2:])
 transcript=json.loads((R/ep['transcript']).read_text())
 notes=''.join(f'<li>{esc(section["title"])}</li>' for section in transcript['sections'][1:-1])
 body+=f'''<article class="episode resource" id="chapter-{n}" aria-labelledby="episode-{n}-title" data-topic="{esc(r['group'])}" data-search="{esc(r['label']+' '+r['title']+' '+e['question']+' '+r['group'])}"><header class="episode-header"><span class="episode-number" aria-hidden="true">{r['id'][2:]}</span><div><p class="eyebrow">{esc(r['label'])} / {esc(r['title'])}</p><h2 id="episode-{n}-title">{esc(e['question'])}</h2></div><span class="episode-duration" aria-label="Duration {duration_label(r['podcast']['duration'])}">◷ {duration_label(r['podcast']['duration'])}</span></header><div class="episode-grid"><div class="episode-context"><a class="episode-art" href="{esc(r['mindmap'])}" target="_blank" rel="noopener" aria-label="View {esc(r['label'])} mind map at full size (opens in a new tab)"><img src="{r['preview']}" alt="{esc(r['title'])} mind map" loading="lazy" width="900" height="506"><span>Explore the mind map <span aria-hidden="true">↗</span></span></a><p class="episode-description">{esc(e['introduction'])}</p><div class="listening-notes"><h3>Listen for</h3><ul>{notes}</ul></div><a class="episode-book" href="{r['book']}">Read the chapter <span aria-hidden="true">↗</span></a></div><div class="episode-listening">{listening_player(r)}</div></div></article>'''
body+=f'''</div><p class="empty" hidden>No matching episodes. Try another search or topic.</p><p class="resource-note">AI-generated discussions accompany the book. Check explanations against the chapter and its sources. Transcript timing is approximate.</p><div class="listening-close"><p class="eyebrow">KEEP THE QUESTION GOING</p><h2>Heard an idea you want to explore?</h2><p>Bring it to the book. Work through the data, experiment with a model, and make the reasoning your own.</p><a class="button primary" href="{BOOK}">Open the book <span aria-hidden="true">↗</span></a></div></section></div>'''
page('podcasts.html','AI Podcasts','Listen to all 21 macroeconomics chapters with timed transcripts, section navigation, and Spotify links.',body)
# Japanese episodes are driven by the website-ready catalog and share the English player runtime.
ja_episodes=sorted(JAPANESE_EPISODES,key=lambda item:item['chapter'])
if not ja_episodes: raise SystemExit('Japanese catalog has no website-ready episodes.')
first_ja=ja_episodes[0]
show_url=JAPANESE_CATALOG['show']['spotify_url']
ja_directory=''.join(f'<a href="#chapter-{item["chapter"]}"><span>{item["chapter"]:02}</span>{esc(item["title"])}<span class="chapter-arrow" aria-hidden="true">↗</span></a>' for item in JAPANESE_LISTING)
ja_cards=[]
for item in JAPANESE_LISTING:
 if item.get('status')=='audio_review_in_progress':
  topics=''.join(f'<li>{esc(topic)}</li>' for topic in item['topics'])
  search=esc(' '.join([item['title'],item['question'],item['description'],*item['topics']]))
  ja_cards.append(f'''<article class="episode resource episode-pending" id="chapter-{item["chapter"]}" aria-labelledby="episode-{item["chapter"]}-title" data-topic="制作中" data-search="{search}"><header class="episode-header"><span class="episode-number" aria-hidden="true">{item["chapter"]:02}</span><div><p class="eyebrow">第{item["chapter"]}章 · {esc(item["title"])}</p><h2 id="episode-{item["chapter"]}-title">{esc(item["question"])}</h2></div><span class="tiny-tag">音声を確認中</span></header><div class="episode-grid"><div class="episode-context"><p class="episode-description">{esc(item["description"])}</p><div class="listening-notes"><h3>この章で扱う内容</h3><ul>{topics}</ul></div><a class="episode-book" href="{esc(item["book_url"])}" target="_blank" rel="noopener">本書の第{item["chapter"]}章を読む <span aria-hidden="true">↗</span></a></div></div></article>''')
  continue
 r={'id':item['id'],'title':f'第{item["chapter"]}章 · {item["title"]}','label':f'第{item["chapter"]}章'}
 topics=''.join(f'<li>{esc(topic)}</li>' for topic in item['topics'])
 search=esc(' '.join([r['title'],item['question'],item['description'],*item['topics']]))
 player=listening_player(r)
 release_badge='' if item.get('status')=='publicly_verified' else '<span class="tiny-tag">Spotify公開準備中</span>'
 ja_cards.append(f'''<article class="episode resource" id="chapter-{item["chapter"]}" aria-labelledby="episode-{item["chapter"]}-title" data-topic="基礎" data-search="{search}"><header class="episode-header"><span class="episode-number" aria-hidden="true">{item["chapter"]:02}</span><div><p class="eyebrow">{r["title"]}</p><h2 id="episode-{item["chapter"]}-title">{esc(item["question"])}</h2></div><span class="episode-duration" aria-label="再生時間 {duration_label(item["duration"])}">◷ {duration_label(item["duration"])}</span>{release_badge}</header><div class="episode-grid"><div class="episode-context"><a class="episode-art" href="{esc(item["artwork"])}" target="_blank" rel="noopener" aria-label="第{item["chapter"]}章のマインドマップを拡大表示"><img src="{esc(item["artwork"])}" alt="第{item["chapter"]}章のマインドマップ" loading="lazy" width="320" height="320"><span>マインドマップを見る <span aria-hidden="true">↗</span></span></a><p class="episode-description">{esc(item["description"])}</p><div class="listening-notes"><h3>このエピソードで扱う内容</h3><ul>{topics}</ul></div><a class="episode-book" href="{esc(item["book_url"])}" target="_blank" rel="noopener">本書の第{item["chapter"]}章を読む <span aria-hidden="true">↗</span></a></div><div class="episode-listening">{player}</div></div></article>''')
first_duration=duration_label(first_ja['duration'])
production_fact=(f'第{JAPANESE_IN_PRODUCTION[0]["chapter"]}章は音声を確認中' if JAPANESE_IN_PRODUCTION else f'第{ja_episodes[-1]["chapter"]+1}章以降は制作中' if ja_episodes[-1]['chapter']<len(english_podcasts) else '本書の全章に対応')
# Mention per-chapter status labels only while some chapter is not yet public.
pending_note='公開準備中の章は、状況を表示しています。' if any(e.get('status')!='publicly_verified' for e in ja_episodes) else ''
ja_body=f'''<div class="podcasts-page"><section class="podcast-hero page-scene shell" aria-labelledby="page-title">{scene("podcasts")}<div class="podcast-hero-copy"><p class="eyebrow"><span class="status-dot" aria-hidden="true"></span>日本語版 · {len(ja_episodes)}章の音声を公開中</p><h1 id="page-title">AI <span>ポッドキャスト</span></h1><p class="podcast-hook">問いを聞き、<br>考え方をたどる。</p><p class="podcast-description">マクロ経済学の問いや、経済学者が答えを考えるために使うモデルを、日本語の会話で紹介します。音声を聞きながら、英語との対訳、ふりがな、用語集も利用できます。</p><div class="podcast-hero-actions"><a class="button primary" href="#episodes">日本語版のエピソードを聴く <span aria-hidden="true">↓</span></a><a class="button secondary" href="{esc(show_url)}" target="_blank" rel="noopener">Spotifyで番組を開く <span aria-hidden="true">↗</span></a></div><div class="collection-facts"><span><strong>{len(ja_episodes)}</strong> 章の音声を再生可能</span><span>{esc(production_fact)}</span><span>対訳・ふりがな付き</span></div></div><figure class="podcast-feature" aria-labelledby="featured-title"><div class="feature-top"><span class="eyebrow">最初に聴くエピソード</span><span class="tiny-tag">第{first_ja["chapter"]}章 · {first_duration}</span></div><a class="featured-art" href="#chapter-{first_ja["chapter"]}" aria-label="第{first_ja["chapter"]}章 {esc(first_ja["title"])}"><img src="{esc(first_ja["artwork"])}" width="320" height="320" alt="第{first_ja["chapter"]}章のマインドマップ" fetchpriority="high"></a><h2 id="featured-title">{esc(first_ja["question"])}</h2><p>{esc(first_ja["description"])}</p><figcaption><a class="feature-listen" href="#chapter-{first_ja["chapter"]}"><span class="listen-circle" aria-hidden="true">↓</span><span>第{first_ja["chapter"]}章を聴く<small>{esc(first_ja["title"])}</small></span><span class="listen-arrow" aria-hidden="true">↘</span></a></figcaption></figure></section><section class="shell episode-collection" id="episodes" aria-labelledby="episodes-title"><div class="collection-heading"><div><p class="eyebrow">日本語版のエピソード</p><h2 id="episodes-title">エピソード一覧</h2></div><p>音声を聞き、対訳で内容を確認し、用語集で専門用語を復習できます。{pending_note}</p></div><nav class="episode-directory" aria-label="日本語ポッドキャストの章">{ja_directory}</nav><div class="listening-guide"><span class="guide-icon" aria-hidden="true">♫</span><p><strong>聞きながら学ぶ。</strong>プレーヤーの「English Japanese transcript」から英日対訳を確認できます。Spotifyへのリンクは番組で配信中の章に表示されます。</p><span class="guide-label">聴く · 止める · 振り返る</span></div><div class="episodes">{"".join(ja_cards)}</div><p class="resource-note">日本語版の音声はAIによるナレーションです。教科書 Charles I. Jones, <i>Macroeconomics</i>, 第6版（2024年）に基づく独立した学習用コンテンツであり、著者・出版社による承認や提携を示すものではありません。</p><div class="listening-close"><p class="eyebrow">次の問いへ</p><h2>聞いた内容を、本書で確かめる。</h2><p>データを見て、モデルを動かし、経済の考え方を自分で試してみましょう。</p><a class="button primary" href="https://quarcs-lab.github.io/macro102-site/ja/">日本語版の本を開く <span aria-hidden="true">↗</span></a></div></section></div>'''
page('podcasts-ja.html','日本語版 AIポッドキャスト','マクロ経済学の日本語AIポッドキャスト。音声、英日対訳、ふりがな、用語集を利用できます。',ja_body,'ja')
exec((R/'scripts/build_tutors.py').read_text())   # the AI Gemini Notebook page (tutors.html, es/tutors.html, ja/tutors.html)
exec((R/'scripts/build_for_ai.py').read_text())   # the For AI page (for-ai.html)
exec((R/'scripts/build_pymacro102.py').read_text())   # the Python Library page (pymacro102.html), from data/pymacro102/
exec((R/'scripts/build_digest.py').read_text())   # the Macro Digest (digest.html) and Snapshots (snapshots.html) pages
exec((R/'scripts/build_tracker.py').read_text())   # the Macro Tracker (tracker.html), linked from the Macro Digest page
exec((R/'scripts/build_videos.py').read_text())   # the AI Videos page (videos.html), from data/videos.json
print('Built eleven static pages.')
