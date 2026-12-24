# The AI Videos page (videos.html): one narrated video lecture per chapter, made from the chapter's lecture slides by
# the create-video-lectures skill of the private macro102 repo, which exports data/videos.json and assets/videos/
# (vl_hub.py). Run by build_site.py (exec), so it uses its helpers: page, searchbox, duration_label, resources, editorial.
# The page follows the AI Podcasts page (featured hero, chapter directory, guide, search and topic filter) and reuses its
# stylesheet. Each chapter's card has its words (the question, its introduction, three key points from
# data/video-notes.json, the lecture's parts with their times) beside the video's picture, the
# chapter's mind map; the sides alternate down the page, starting with the video on the right. assets/videos.js
# plays a lecture in full screen on this page when its picture or one of its parts is clicked (youtube-nocookie.com;
# nothing loads before a click), so the page has no links to YouTube. assets/videos.css styles both.
# A chapter's status: published (an unlisted YouTube video: the player), ready (made, not yet uploaded: "Coming soon")
# or not in data/videos.json (in production: a short card, as the Japanese podcast page's pending chapters).
VIDEO_DATA=json.loads((R/'data/videos.json').read_text()) if (R/'data/videos.json').exists() else {'videos':[]}
video_by_id={v['id']:v for v in VIDEO_DATA['videos']}
video_notes=json.loads((R/'data/video-notes.json').read_text())['notes']
chapters=[r for r in resources if re.fullmatch(r'ch\d\d',r['id'])]
published=[r for r in chapters if video_by_id.get(r['id'],{}).get('status')=='published']
ready=[r for r in chapters if video_by_id.get(r['id'],{}).get('status')=='ready']
made=published+ready
video_minutes=round(sum(video_by_id[r['id']]['duration'] for r in made)/60)
PLAY_SVG='<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'
def clock(sec): return f'{int(sec)//60}:{int(sec)%60:02d}'
def video_frame(r,v,featured=False):
 n=int(r['id'][2:]); alt=f"{r['label']} video lecture: {r['title']}"
 if v['status']=='published':
  return (f'<div class="video-frame" data-video="{esc(v["youtube_id"])}" data-title="{esc(r["label"]+": "+r["title"])}">'
          f'<button class="video-play" type="button" aria-label="Play the {esc(r["label"])} video lecture in full screen">'
          f'<img src="{esc(v["thumbnail"])}" alt="{esc(alt)}, shown by its mind map" loading="{"eager" if featured else "lazy"}" width="1280" height="720">'
          +('' if featured else f'<span class="video-play-bar" aria-hidden="true"><span class="video-play-icon">{PLAY_SVG}</span><span>Watch full screen</span><span class="video-play-time">{duration_label(v["duration"])}</span></span>')+'</button>'
          f'<noscript><a class="video-noscript" href="https://www.youtube-nocookie.com/embed/{esc(v["youtube_id"])}">Play the video</a></noscript></div>')
 return (f'<div class="video-frame video-soon"><img src="{esc(v["thumbnail"])}" alt="{esc(alt)}" loading="lazy" width="1280" height="720">'
         f'<span class="video-soon-tag">Coming soon</span></div>')
def video_parts(r,v):
 """The lecture's parts, each a button that plays the video from there (plain lines until it is on YouTube)."""
 rows=''
 for name,start in zip(v['parts'],v['starts'],strict=True):
  inner=f'<span class="part-time">{clock(start)}</span><span>{esc(name)}</span>'
  rows+='<li>'+(f'<button type="button" class="video-part" data-start="{start}" aria-label="Play from {clock(start)}: {esc(name)}">{inner}</button>' if v['status']=='published' else f'<span class="video-part">{inner}</span>')+'</li>'
 n=v.get('pauses')
 note=f'<p class="video-pauses">With {n} pause{"s" if n!=1 else ""} to make your own prediction.</p>' if n else ''
 return f'<div class="video-parts"><h3>In this lecture</h3><ol>{rows}</ol>{note}</div>'
def video_links(r):
 links=f'<a href="{esc(r["book"])}">Read the chapter <span aria-hidden="true">↗</span></a>'
 if r.get('slides'): links+=f'<a href="{esc(r["slides"])}" target="_blank" rel="noopener">Open the slides <span aria-hidden="true">↗</span></a>'
 if r.get('mindmap'): links+=f'<a href="{esc(r["mindmap"])}" target="_blank" rel="noopener">See the mind map <span aria-hidden="true">↗</span></a>'
 return f'<p class="video-links">{links}</p>'
feature=(published or ready or chapters)[0]; fv=video_by_id.get(feature['id']); fe=editorial[feature['id']]; fn=int(feature['id'][2:])
if fv and fv['status']=='published':
 feature_action=f'<button class="feature-listen" type="button" data-video-start="chapter-{fn}" hidden><span class="listen-circle" aria-hidden="true">▶</span><span>Start watching<small>{esc(feature["title"])} · Chapter {fn}</small></span><span class="listen-arrow" aria-hidden="true">↘</span></button><noscript><a href="#chapter-{fn}">Go to Chapter {fn}’s video ↓</a></noscript>'
else:
 feature_action=f'<a class="feature-listen" href="#chapter-{fn}"><span class="listen-circle" aria-hidden="true">▶</span><span>{"Coming soon to this page" if fv else "In production"}<small>{esc(feature["title"])} · Chapter {fn}</small></span><span class="listen-arrow" aria-hidden="true">↘</span></a>'
feature_tag=f'CHAPTER {fn:02d} · {duration_label(fv["duration"])}' if fv else f'CHAPTER {fn:02d}'
status_fact=(f'<span><strong>{len(published)}</strong> lectures to watch here</span>' if published else '')+(f'<span><strong>{len(ready)}</strong> coming soon</span>' if ready else '')
vbody=f'''<div class="podcasts-page videos-page"><section class="podcast-hero page-scene shell" aria-labelledby="page-title">{scene("videos")}<div class="podcast-hero-copy"><p class="eyebrow"><span class="status-dot" aria-hidden="true"></span>21 CHAPTERS. A NEW WAY TO WATCH.</p><h1 id="page-title">AI <span>Videos</span></h1><p class="podcast-hook">See the model move.<br>Follow the lecture.</p><p class="podcast-description">Each chapter's lecture slides, narrated by an AI lecturer. Watch the slides build, the sliders move and the data answer, then pause when the lecture asks you to predict what comes next.</p><div class="podcast-hero-actions"><a class="button primary" href="#episodes">Explore the lectures <span aria-hidden="true">↓</span></a><a class="button secondary" href="podcasts.html">Prefer to listen? AI Podcasts <span aria-hidden="true">↗</span></a><p>Start at Chapter 1, or follow your curiosity.</p></div><div class="collection-facts">{status_fact}<span><strong>{video_minutes}</strong> minutes of lectures</span><span>English captions · about 15 minutes a chapter</span></div></div><figure class="podcast-feature" aria-labelledby="featured-title"><div class="feature-top"><span class="eyebrow">{"YOUR FIRST LECTURE" if fv else "THE FIRST LECTURE"}</span><span class="tiny-tag">{feature_tag}</span></div>{video_frame(feature,fv,True) if fv else f'<a class="featured-art" href="#chapter-{fn}"><img src="{feature["preview"]}" width="900" height="506" alt="{esc(feature["title"])}: the chapter mind map"></a>'}<h2 id="featured-title">{esc(fe["question"])}</h2><p>{esc(fe["introduction"])}</p><figcaption>{feature_action}</figcaption></figure></section><section class="shell episode-collection" id="episodes" aria-labelledby="episodes-title"><div class="collection-heading"><div><p class="eyebrow">THE LECTURE COLLECTION</p><h2 id="episodes-title">One chapter. One big question.</h2></div><p>Watch the model. Predict the result.<br>Check it against the data.</p></div>'''
vbody+='<nav class="episode-directory" aria-label="Jump to a video lecture">'+''.join(f'<a href="#chapter-{int(r["id"][2:])}"'+('' if r['id'] in video_by_id else ' class="directory-pending"')+f'><span>{r["id"][2:]}</span>{esc(r["title"])}<span class="chapter-arrow" aria-hidden="true">↗</span></a>' for r in chapters)+'</nav>'
vbody+='<div class="listening-guide"><span class="guide-icon" aria-hidden="true">▶</span><p><strong>Make it your lecture.</strong> Pause when the lecture asks for your guess, jump to any part of the lecture, and press Esc to come back to this page. Then try the same sliders yourself in the slides.</p><span class="guide-label">WATCH · PREDICT · CHECK</span></div>'+searchbox('lectures')+'<div class="episodes">'
for r in chapters:
 e=editorial[r['id']]; n=int(r['id'][2:]); v=video_by_id.get(r['id'])
 search=esc(r['label']+' '+r['title']+' '+e['question']+' '+r['group']+(' '+' '.join(v['parts']+video_notes[r['id']]) if v else ''))
 if not v:
  vbody+=f'''<article class="episode resource episode-pending" id="chapter-{n}" aria-labelledby="episode-{n}-title" data-topic="{esc(r['group'])}" data-search="{search}"><header class="episode-header"><span class="episode-number" aria-hidden="true">{r['id'][2:]}</span><div><p class="eyebrow">{esc(r['label'])} / {esc(r['title'])}</p><h2 id="episode-{n}-title">{esc(e['question'])}</h2></div><span class="tiny-tag">In production</span></header><div class="episode-grid"><div class="episode-context"><p class="episode-description">{esc(e['introduction'])}</p>{video_links(r)}</div></div></article>'''
  continue
 points=''.join(f'<li>{esc(p)}</li>' for p in video_notes[r['id']])
 soon='' if v['status']=='published' else '<span class="tiny-tag">Coming soon</span>'
 vbody+=f'''<article class="episode resource" id="chapter-{n}" aria-labelledby="episode-{n}-title" data-topic="{esc(r['group'])}" data-search="{search}"><div class="episode-grid"><div class="episode-context"><header class="episode-header"><span class="episode-number" aria-hidden="true">{r['id'][2:]}</span><div><p class="eyebrow">{esc(r['label'])} / {esc(r['title'])}</p><h2 id="episode-{n}-title">{esc(e['question'])}</h2></div>{soon}</header><p class="episode-description">{esc(e['introduction'])}</p><div class="listening-notes"><h3>Key points</h3><ul>{points}</ul></div>{video_parts(r,v)}{video_links(r)}</div><div class="episode-listening">{video_frame(r,v)}</div></div></article>'''
vbody+=f'''</div><p class="empty" hidden>No matching lectures. Try another search or topic.</p><p class="resource-note">AI-narrated lectures accompany the book: an AI voice reads a lecture written from the chapter's slides and notes. Check explanations against the chapter and its sources. Captions are in English.</p><div class="listening-close"><p class="eyebrow">KEEP THE QUESTION GOING</p><h2>Saw a model you want to try?</h2><p>Bring it to the book. Move the same sliders in the slides, work through the data, and make the reasoning your own.</p><a class="button primary" href="{BOOK}">Open the book <span aria-hidden="true">↗</span></a></div></section></div>'''
page('videos.html','AI Videos','Watch narrated video lectures of the 21 macroeconomics chapters: the lecture slides, live figures and data, with English captions.',vbody)
