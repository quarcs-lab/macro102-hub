"""Check the complete static publication and optionally its remote resource URLs."""
import argparse,concurrent.futures,hashlib,html.parser,json,re,sys,urllib.request,urllib.parse
from pathlib import Path
R=Path(__file__).resolve().parents[1]; p=argparse.ArgumentParser();p.add_argument('--remote',action='store_true');p.add_argument('--stamp-i18n',action='store_true',help='record that data/i18n/es.json and ja.json match the current English strings');a=p.parse_args(); errors=[]
class Page(html.parser.HTMLParser):
 def __init__(self,path):super().__init__();self.path=path;self.ids=set();self.links=[];self.audios=0;self.h1=0
 def handle_starttag(self,t,attrs):
  d=dict(attrs)
  if 'id' in d:
   if d['id'] in self.ids:errors.append(f'{self.path.name}: duplicate ID {d["id"]}')
   self.ids.add(d['id'])
  for attr in ['href','src','data-podcast']:
   if attr in d:self.links.append(d[attr])
  if t=='img' and 'alt' not in d:errors.append(f'{self.path.name}: image missing alt')
  if t=='audio':
   self.audios+=1
   if d.get('preload')!='none':errors.append('Audio preload must be none')
  if t=='h1':self.h1+=1
files=list(R.glob('*.html'))+list(R.glob('es/*.html'))+list(R.glob('ja/*.html'))+list((R/'audio-player/transcripts').glob('*.html'))
pages={}
for f in files:
 doc=Page(f);doc.feed(f.read_text());pages[f.resolve()]=doc
 if doc.h1!=1:errors.append(f'{f.name}: expected one h1, got {doc.h1}')
for f,doc in pages.items():
 for link in doc.links:
  u=urllib.parse.urlsplit(link)
  if u.scheme or u.netloc:continue
  dest=(f.parent/urllib.parse.unquote(u.path)).resolve() if u.path else f
  if dest.is_dir():dest=dest/'index.html'   # e.g. the language switcher's es/ and ../
  if not dest.is_file():errors.append(f'{f.name}: missing {link}')
  elif u.fragment and dest in pages and urllib.parse.unquote(u.fragment) not in pages[dest].ids:errors.append(f'{f.name}: broken anchor {link}')
resources=json.loads((R/'data/resources.json').read_text());config=json.loads((R/'player-config.json').read_text())
assert len(resources)==32
NEW={'appJ','appK'}   # new appendices without a mind map yet: the card shows a figure
assert sum(ep['id'].startswith('podcast-ch') for ep in config['episodes'])==21
ja_catalog=json.loads((R/'data/podcasts-ja.json').read_text())
ja_episodes=[item for item in ja_catalog['episodes'] if item.get('status') in ('publicly_verified','website_ready_spotify_pending')]
assert sum(ep['id'].startswith('podcast-ja-') for ep in config['episodes'])==len(ja_episodes)
assert pages[(R/'podcasts.html').resolve()].audios==21
japanese_page=(R/'podcasts-ja.html').read_text()
assert pages[(R/'podcasts-ja.html').resolve()].audios==len(ja_episodes)
for item in ja_episodes:
 assert f'data-podcast="audio-player/transcripts/{item["id"]}.json"' in japanese_page
 assert 'English Japanese transcript' in japanese_page
 assert f'href="{item["transcript_page"]}"' in japanese_page
 assert f'id="chapter-{item["chapter"]}"' in japanese_page
assert 'audio-player/podcast-player.js' in japanese_page
for lang in ('','es/','ja/'):
 assert pages[(R/lang/'index.html').resolve()].audios==21,lang
 page_=(R/lang/'index.html').read_text()
 assert page_.count('class="chapter-card resource"')==32 and page_.count('data-map-title=')==sum('mindmap' in r for r in resources) and page_.count('class="question-selector"')==6,lang
 assert f'<html lang="{lang[:2] or "en"}">' in page_,lang
home=(R/'index.html').read_text()
# One slides button per card, in the three languages: the class version of the deck. No link to AhaSlides (user decision, 2026-12-31).
for lang in ('','es/','ja/'):
 page_=(R/lang/'index.html').read_text()
 assert sorted(re.findall(r'act-slides" href="([^"]+)"',page_))==sorted(r['slides']+'?core' for r in resources),lang+' slides buttons'
for f in list(files)+[R/'llms.txt',R/'llms-full.txt',R/'ai/book.json',R/'ai/chunks.json',R/'data/resources.json']:
 if 'ahaslides.com/' in f.read_text():errors.append(f'{f.name}: a link to AhaSlides')
assert 'class="hero-art"' not in home
editorial=json.loads((R/'data/curriculum.json').read_text())
for resource in resources:
 assert resource['id'] in editorial
 assert resource.get('preview') and (R/resource['preview']).is_file(),resource['id']
 for kind in ('mindmap','slides'):
  assert resource.get(kind) or kind=='mindmap' and resource['id'] in NEW,f"{resource['id']} {kind}"
  if resource.get(kind): assert resource[kind] in home,f"{resource['id']} {kind}"
 if resource.get('quiz'): assert resource['quiz'] in home,resource['id']+' quiz'
 assert editorial[resource['id']]['question'] and editorial[resource['id']]['introduction']

for episode in config['episodes']:
 src=json.loads((R/episode['transcript']).read_text());out=json.loads((R/'audio-player/transcripts'/f'{episode["id"]}.json').read_text())
 assert src==out,episode['id']
 if episode.get('spotify_url'): assert re.match(r'https://open.spotify.com/episode/[A-Za-z0-9]{22}$',episode['spotify_url'])
 elif episode['id'].startswith('podcast-ch'): raise AssertionError(f'Missing Spotify link for English episode {episode["id"]}')
assert len(list((R/'assets/charts').glob('*.svg')))==18
# The Spanish and Japanese home pages: every string translated, and made from the current English
# (data/i18n/en.json and data/curriculum.json); after changing those, update es.json and ja.json, then --stamp-i18n.
def keys(d,prefix=''):
 return {prefix+k for k,v in d.items() if not isinstance(v,dict)}|{x for k,v in d.items() if isinstance(v,dict) for x in keys(v,prefix+k+'.')}
en=json.loads((R/'data/i18n/en.json').read_text())
source=hashlib.sha256((R/'data/i18n/en.json').read_bytes()+(R/'data/curriculum.json').read_bytes()).hexdigest()
for lang in ('es','ja'):
 path=R/f'data/i18n/{lang}.json';tr=json.loads(path.read_text())
 if a.stamp_i18n:tr['source_sha256']=source;path.write_text(json.dumps(tr,ensure_ascii=False,indent=1)+'\n')
 missing=keys(en)-keys(tr)
 if missing:errors.append(f'{lang}.json: missing {sorted(missing)}')
 for r in resources:
  if r['id'] not in tr['titles'] or r['id'] not in tr['curriculum'] or r['group'] not in tr['groups']:errors.append(f'{lang}.json: no translation for {r["id"]}')
 if len(tr['slides'])!=len(en['slides']) or len(tr['topic_labels'])!=len(en['topic_labels']):errors.append(f'{lang}.json: slides differ from en.json')
 if tr.get('source_sha256')!=source:errors.append(f'{lang}.json: the English home-page strings changed since it was translated; update data/i18n/{lang}.json, then run check_site.py --stamp-i18n')
 for c in ('growth','recessions','inflation','employment','policy','global'):
  if not (R/f'assets/charts/{c}-{lang}.svg').is_file():errors.append(f'missing assets/charts/{c}-{lang}.svg')
# For AI: every file of ai/catalog.json matches its size and SHA-256, the wheel and tools.json exist, and the page lists the tools
cat=json.loads((R/'ai/catalog.json').read_text())
for f in cat['files']:
 fp=R/f['path']
 if not fp.is_file() or fp.stat().st_size!=f['bytes'] or hashlib.sha256(fp.read_bytes()).hexdigest()!=f['sha256']:errors.append(f'ai/catalog.json: {f["path"]} is missing or changed; run scripts/build_ai.py')
for qf in (R/'ai/quiz').glob('*.json'):   # the Exam set is published without its key
 for q in json.loads(qf.read_text())['exam']:
  if set(q)-{'id','type','concept','stem','options'} or any(set(o)!={'text'} for o in q['options']):errors.append(f'{qf.name}: exam item {q.get("id")} carries more than its question')
tools=json.loads((R/'mcp-dist/tools.json').read_text())
fa=(R/'for-ai.html').read_text()
if 'https://macro102-mcp.vercel.app/mcp' not in fa:errors.append('for-ai.html: the remote MCP address is missing')
if 'Jones' in fa.split('class="ai-page"',1)[-1].split('<footer',1)[0]:errors.append('for-ai.html: the page mentions Jones')
if 'id="muse"' not in fa or 'shots/muse-answer.webp' not in fa:errors.append('for-ai.html: the Meta Muse section or its answer screenshot is missing')
for m in re.finditer(r'<img [^>]*src="(assets/ai/[^"]+)"[^>]*>',fa):
 if not (R/m.group(1)).is_file():errors.append(f'for-ai.html: missing image {m.group(1)}')
 if 'alt=' not in m.group(0):errors.append(f'for-ai.html: no alt text on {m.group(1)}')
if not (R/f'mcp-dist/macro102_mcp-{tools["version"]}-py3-none-any.whl').is_file():errors.append('mcp-dist: the wheel is missing')
forai=(R/'for-ai.html').read_text()
for g in tools['groups']:
 for t in g['tools']:
  if f'<code>{t["name"]}</code>' not in forai:errors.append(f'for-ai.html: tool {t["name"]} missing')
for lang in ('','es/','ja/'):
 if 'for-ai.html"' not in (R/lang/'index.html').read_text():errors.append(f'{lang}index.html: no For AI link')
# The Macro Digest page lists every digest of data/digests.json, and every page's navigation has the Snapshots and
# Macro Digest tabs (scripts/build_digest.py)
dg=(R/'digest.html').read_text()
for d in json.loads((R/'data/digests.json').read_text())['digests']:
 for key in ('page','colab'):
  if f'href="{d[key]}"' not in dg:errors.append(f'digest.html: {d["id"]} {key} link missing')
 hosted=R/d['page']/'index.html'
 if not hosted.is_file():errors.append(f'{d["page"]}: the hosted digest is missing')
 elif 'href="../../digest.html"' not in hosted.read_text():errors.append(f'{d["page"]}: no link back to the Macro Digest page')
 if f'id="digest-{d["id"]}"' not in dg:errors.append(f'digest.html: no entry for {d["id"]}')
if 'href="tracker.html"' not in dg:errors.append('digest.html: no link to the Macro Tracker')
if not (R/'tracker.html').is_file():errors.append('tracker.html is missing')
sn=(R/'snapshots.html').read_text()
for s in ('pwt-snapshots.html','weo-snapshots.html','gmd-snapshots.html','bolivia-data.html'):
 if s not in sn:errors.append(f'snapshots.html: no link to {s}')
for f in [*R.glob('*.html'),*(R/l/n for l in ('es','ja') for n in ('index.html','tutors.html'))]:
 nav=re.search(r'<nav id="navigation".*?</nav>',f.read_text(),re.S)
 if not nav or 'snapshots.html"' not in nav.group(0) or 'digest.html"' not in nav.group(0):errors.append(f'{f.name}: navigation lacks the Snapshots or Macro Digest tab')
# The AI Videos page (scripts/build_videos.py, data/videos.json): a card for each of the 21 chapters, each lecture of
# data/videos.json with its thumbnail, three key points, part times and, once on YouTube, its player on the page (no links to YouTube); every page's navigation has the tab, before AI Podcasts
vp=(R/'videos.html').read_text() if (R/'videos.html').is_file() else ''
if not vp:errors.append('videos.html is missing')
elif vp.count('<article class="episode resource')!=21:errors.append('videos.html: not 21 chapter cards')
if re.search(r'href="https?://(www\.)?(youtu\.be|youtube\.com)',vp):errors.append('videos.html: links to YouTube (the lectures play on the page)')
VN=json.loads((R/'data/video-notes.json').read_text())['notes']
for v in json.loads((R/'data/videos.json').read_text())['videos'] if (R/'data/videos.json').is_file() else []:
 if not (R/v['thumbnail']).is_file():errors.append(f'data/videos.json: {v["id"]} thumbnail {v["thumbnail"]} missing')
 if v['status']=='published' and f'data-video="{v["youtube_id"]}"' not in vp:errors.append(f'videos.html: no player for {v["id"]}')
 if len(VN.get(v['id'],[]))!=3:errors.append(f'data/video-notes.json: {v["id"]} does not have three key points')
 if len(v.get('starts',[]))!=len(v['parts']) or v.get('starts')!=sorted(v.get('starts',[])) or v['starts'][-1]>=v['duration']:errors.append(f'data/videos.json: {v["id"]} part times do not fit its parts')
 if v['status'] not in ('published','ready'):errors.append(f'data/videos.json: {v["id"]} has an unknown status')
for f in [*R.glob('*.html'),*(R/l/n for l in ('es','ja') for n in ('index.html','tutors.html'))]:
 nav=re.search(r'<nav id="navigation".*?</nav>',f.read_text(),re.S)
 if not nav or not re.search(r'href="(\.\./)?videos\.html"[^<]*>[^<]*</a><a href="(\.\./)?podcasts(-ja)?\.html"',nav.group(0)):errors.append(f'{f.name}: navigation lacks the AI Videos tab before AI Podcasts')
# A chapter card must not change column or width when its podcast opens: a right-hand card would jump to the next row
if re.search(r'\.chapter-card:has\([^{]*podcast-player[^{]*\{[^}]*grid-column',(R/'assets/home.css').read_text()):errors.append('assets/home.css: an open podcast moves its chapter card')
# The home pages: a Video Overview button on the card of every published lecture's chapter (it plays that lecture on the
# page, assets/videos.js), and on no other card; no links to YouTube
lectures={v['id']:v['youtube_id'] for v in json.loads((R/'data/videos.json').read_text())['videos'] if v['status']=='published'} if (R/'data/videos.json').is_file() else {}
for lang in ('','es/','ja/'):
 hp=(R/lang/'index.html').read_text()
 found={m[1]:re.findall(r'href="(?:\.\./)?videos\.html#chapter-(\d+)" data-video="([^"]+)"',m[0]) for m in re.finditer(r'<article id="chapter-(\d+)".*?</article>',hp,re.S)}
 for n,buttons in found.items():
  if buttons!=([(n,lectures[f'ch{int(n):02d}'])] if f'ch{int(n):02d}' in lectures else []):errors.append(f'{lang}index.html: the Video Overview button of Chapter {n} is missing or opens another lecture')
 for m in re.finditer(r'<article id="((?:chapter|appendix)-\w+)".*?</article>',hp,re.S):   # every card has its button rows, with the podcast button on the chapters
  if m[0].count('<div class="chapter-actions">')!=1 or m[0].count('data-podcast-toggle')!=m[1].startswith('chapter') or 'act-read' not in m[0] or 'act-code' not in m[0]:errors.append(f'{lang}index.html: the buttons of {m[1]} are incomplete')
 for icon in set(re.findall(r'<use href="#(act-\w+)"',hp)):
  if hp.count(f'<symbol id="{icon}"')!=1:errors.append(f'{lang}index.html: button icon {icon} is missing')
 # the podcast button plays the Japanese episode on the Japanese page (with a link to the English one) and the English episode elsewhere
 for m in re.finditer(r'<article id="chapter-(\d+)".*?</article>',hp,re.S):
  ja_item=next((e for e in ja_episodes if e['chapter']==int(m[1])),None) if lang=='ja/' else None
  want=f'transcripts/{ja_item["id"]}.json' if ja_item else f'transcripts/podcast-ch{int(m[1]):02d}-'
  if want not in m[0]:errors.append(f'{lang}index.html: the podcast button of Chapter {m[1]} opens another episode')
  if ja_item and (ja_item['audio'] not in m[0] or f'href="../podcasts.html#chapter-{m[1]}"' not in m[0] or ja_item['transcript_page'] not in m[0]):errors.append(f'{lang}index.html: Chapter {m[1]} lacks its Japanese audio, study page or English episode')
 if re.search(r'Figure Apps|Apps de figuras|図表アプリ',hp):errors.append(f'{lang}index.html: an old name (the book says Model Apps)')
 shown=len(re.findall(r'<a class="chapter-action[^>]* data-video="',hp))
 opening=re.findall(r'<a class="button hero-video"[^>]* data-video="([^"]+)"',hp)   # the button beside "Start with Chapter 1"
 if opening!=[lectures['ch01']] or hp.count('data-video="')!=shown+1:errors.append(f'{lang}index.html: the opening must have one video button, for the Chapter 1 lecture')
 if shown!=len(lectures):errors.append(f'{lang}index.html: {shown} Video Overview buttons for {len(lectures)} published lectures')
 if re.search(r'href="https?://(www\.)?(youtu\.be|youtube\.com)',hp):errors.append(f'{lang}index.html: links to YouTube (the lectures play on the page)')
# The notebook of the opening chart: one button on each home page opens it in Colab, and every data file it loads from this
# repository is here, with the columns its code uses (data/income/README.md)
NOTEBOOK='notebooks/why-are-some-countries-richer.ipynb'; nb=(R/NOTEBOOK).read_text()
if any(c.get('outputs') for c in json.loads(nb)['cells']):errors.append(f'{NOTEBOOK}: clear its outputs')
for ref,path in sorted(set(re.findall(r'https://raw\.githubusercontent\.com/quarcs-lab/macro102-hub/([^/]+)/([^"\\)\s]+)',nb))):
 if ref!='main':errors.append(f'{NOTEBOOK}: loads {path} from {ref}, not from main')
 if not (R/path).is_file() or not (R/path).read_text().startswith('iso3,country,region,year,gdppc\n'):errors.append(f'{NOTEBOOK}: {path} is missing or has other columns')
for lang in ('','es/','ja/'):
 hp=(R/lang/'index.html').read_text()
 if hp.count(f'href="https://colab.research.google.com/github/quarcs-lab/macro102-hub/blob/main/{NOTEBOOK}"')!=1:errors.append(f'{lang}index.html: the opening chart must have one button for its notebook')
# The AI Gemini Notebook page (scripts/build_tutors.py, data/tutors/*.json) exists in English, Spanish and Japanese: each
# version's nav tab stays on the notebook pages, every image is there (the hero and screenshots with alt text), and only its buttons
# and text open the Gemini notebook itself
for lang in ('','es/','ja/'):
 f=R/lang/'tutors.html'
 if not f.is_file():errors.append(f'{lang}tutors.html is missing');continue
 t=f.read_text(); nav=re.search(r'<nav id="navigation".*?</nav>',t,re.S)
 if not nav or 'href="tutors.html"' not in nav.group(0) or 'notebook.google.com' in nav.group(0):errors.append(f'{lang}tutors.html: the nav tab does not open the AI Gemini Notebook page')
 if t.count('hreflang=')<4:errors.append(f'{lang}tutors.html: hreflang alternates missing')
 for m in re.finditer(r'<img [^>]*src="([^"]+)"[^>]*>',t):
  if not (f.parent/m.group(1)).resolve().is_file():errors.append(f'{lang}tutors.html: missing image {m.group(1)}')
  if 'alt="' not in m.group(0) or 'alt=""' in m.group(0) and '/tutors/' in m.group(1):errors.append(f'{lang}tutors.html: no alt text on {m.group(1)}')
 if 'notebook.google.com/notebook/' not in t:errors.append(f'{lang}tutors.html: no link to the notebook')
# The Python Library page (scripts/build_pymacro102.py): it shows the version of data/pymacro102/library.json, every live graph and
# every lesson is there, every pm. name on it exists in the library, and every page's menu has it after Model Apps
pm_page=(R/'pymacro102.html').read_text() if (R/'pymacro102.html').is_file() else ''
pm_lib=json.loads((R/'data/pymacro102/library.json').read_text())
if f'Version <b>{pm_lib["version"]}</b>' not in pm_page:errors.append('pymacro102.html: does not show the version of data/pymacro102/library.json')
pm_frames=re.findall(r'<iframe class="pm-graph" src="([^"?]+)',pm_page)
if sorted(pm_frames)!=sorted([pm_lib['first']['file'],*(c['file'] for c in [*pm_lib['changes'].values(),*pm_lib['real']['graphs'].values(),*pm_lib['figures']['graphs'].values()])]):errors.append('pymacro102.html: its live graphs are not those of data/pymacro102/library.json; run scripts/refresh_pymacro102.py')
pm_rows=re.findall(r'<details class="ai-details pm-model" id="model-(\w+)"',pm_page)
if sorted(pm_rows)!=sorted(pm_lib['models']):errors.append('pymacro102.html: its list of models is not the one of data/pymacro102/library.json')
pm_said=set(re.findall(r'pymacro102/lessons/([\w-]+)\.html"',pm_page)); pm_have={l['name'] for g in pm_lib['lessons'] for l in g['lessons']}
if pm_said!=pm_have:errors.append(f'pymacro102.html: its lessons are not those of data/pymacro102/library.json ({", ".join(sorted(pm_said^pm_have))})')
pm_text=re.sub(r'<[^>]+>','',pm_page)
for x in re.findall(r'\{[^{}]*\}',pm_text):errors.append(f'pymacro102.html: {x} has no number')
for n in set(re.findall(r'\bpm\.(?!learn\b)(\w+)',pm_text)):
 if n not in pm_lib['names']:errors.append(f'pymacro102.html: the library has no pm.{n}')
for n in set(re.findall(r'\bpm\.learn\.(\w+)',pm_text)):
 if n not in pm_lib['learn']:errors.append(f'pymacro102.html: the library has no pm.learn.{n}')
pm_facts={f['name'] for fs in pm_lib['figures']['topics'].values() for f in fs}
if set(re.findall(r'pymacro102/facts/(\w+)\.html"',pm_page))-{'gallery'}!=pm_facts:errors.append('pymacro102.html: its data figures are not those of data/pymacro102/library.json')
for n in set(re.findall(r'\bpm\.facts\.(\w+)',pm_text))-pm_facts:errors.append(f'pymacro102.html: the library has no pm.facts.{n}')
for f in [*R.glob('*.html'),*(R/l/n for l in ('es','ja') for n in ('index.html','tutors.html'))]:
 nav=re.search(r'<nav id="navigation".*?</nav>',f.read_text(),re.S)
 if not nav or not re.search(r'href="(\.\./)?figure-apps\.html"[^<]*>[^<]*</a><a href="(\.\./)?pymacro102\.html"',nav.group(0)):errors.append(f'{f.name}: the menu lacks the Python Library page after Model Apps')
 if not nav or not re.search(r'href="https://quarcs-lab\.github\.io/macro102-site/[^"]*"[^<]*>[^<]*</a><a href="https://quarcs-lab\.github\.io/pymacro102/"',nav.group(0)):errors.append(f'{f.name}: the menu lacks the Python library website after Book')
if a.remote:
 urls={r[key] for r in resources for key in ('book','slides','mindmap') if r.get(key)}|{app['url'] for r in resources for app in r['apps'].values()}|{ep['audio_sources'][0]['src'] for ep in config['episodes']}
 def check(url):
  try:
   req=urllib.request.Request(url,method='HEAD',headers={'User-Agent':'macro102-hub-link-check/1.0'})
   with urllib.request.urlopen(req,timeout=25) as r:
    return None if r.status==200 else f'{r.status}: {url}'
  except Exception as e:return f'{url}: {e}'
 with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:errors += [x for x in pool.map(check,sorted(urls)) if x]
 print(f'Checked {len(urls)} live book/app/audio destinations.')
if errors:print('\n'.join(errors));sys.exit(1)
print(f'PASS: {len(pages)} HTML pages; local assets, anchors, IDs, 21 English and {len(ja_episodes)} Japanese timed transcripts, episode mappings, 18 charts (en/es/ja), and the translated home pages.')
