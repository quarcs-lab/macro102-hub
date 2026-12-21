# The AI Videos page (videos.html): one narrated video lecture per chapter, made from the chapter's lecture slides by
# the create-video-lectures skill of the private macro102 repo, which exports data/videos.json and assets/videos/
# (vl_hub.py). Run by build_site.py (exec), so it uses its helpers: page, searchbox, duration_label, resources, editorial.
# The page follows the AI Podcasts page (featured hero, chapter directory, guide, search and topic filter, one card per
# chapter with its mind map and notes beside the player) and reuses its stylesheet; assets/videos.css adds the video
# frame and assets/videos.js the click-to-load YouTube player (youtube-nocookie.com; nothing loads before a click).
# A chapter's status: published (an unlisted YouTube video: the player), ready (made, not yet uploaded: "Coming soon")
# or not in data/videos.json (in production: a short card, as the Japanese podcast page's pending chapters).
VIDEO_DATA=json.loads((R/'data/videos.json').read_text()) if (R/'data/videos.json').exists() else {'videos':[]}
video_by_id={v['id']:v for v in VIDEO_DATA['videos']}
chapters=[r for r in resources if re.fullmatch(r'ch\d\d',r['id'])]
published=[r for r in chapters if video_by_id.get(r['id'],{}).get('status')=='published']
ready=[r for r in chapters if video_by_id.get(r['id'],{}).get('status')=='ready']
made=published+ready
video_minutes=round(sum(video_by_id[r['id']]['duration'] for r in made)/60)
PLAY_SVG='<svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'
def video_frame(r,v,featured=False):
 n=int(r['id'][2:]); alt=f"{r['label']} video lecture: {r['title']}"
 if v['status']=='published':
  return (f'<div class="video-frame" data-video="{esc(v["youtube_id"])}" data-title="{esc(alt)}">'
          f'<button class="video-play" type="button" aria-label="Play the {esc(r["label"])} video lecture">'
          f'<img src="{esc(v["thumbnail"])}" alt="{esc(alt)}" loading="{"eager" if featured else "lazy"}" width="960" height="540">'
          f'<span class="video-play-icon">{PLAY_SVG}</span></button>'
          f'<noscript><a href="{esc(v["youtube"])}">Watch on YouTube</a></noscript></div>')
 return (f'<div class="video-frame video-soon"><img src="{esc(v["thumbnail"])}" alt="{esc(alt)}" loading="lazy" width="960" height="540">'
         f'<span class="video-soon-tag">Coming soon</span></div>')
def video_links(r,v):
 links=''
 if v['status']=='published':
  links+=f'<a class="podcast-action-link" href="{esc(v["youtube"])}" target="_blank" rel="noopener">Watch on YouTube <span aria-hidden="true">↗</span></a>'
 if r.get('slides'): links+=f'<a class="podcast-action-link" href="{esc(r["slides"])}" target="_blank" rel="noopener">Open the slides <span aria-hidden="true">↗</span></a>'
 return f'<div class="video-links">{links}</div>'
feature=(published or ready or chapters)[0]; fv=video_by_id.get(feature['id']); fe=editorial[feature['id']]; fn=int(feature['id'][2:])
if fv and fv['status']=='published':
 feature_action=f'<button class="feature-listen" type="button" data-video-start="chapter-{fn}" hidden><span class="listen-circle" aria-hidden="true">▶</span><span>Start watching<small>{esc(feature["title"])} · Chapter {fn}</small></span><span class="listen-arrow" aria-hidden="true">↘</span></button><noscript><a href="#chapter-{fn}">Go to Chapter {fn}’s video ↓</a></noscript>'
else:
 feature_action=f'<a class="feature-listen" href="#chapter-{fn}"><span class="listen-circle" aria-hidden="true">▶</span><span>{"Coming soon to this page" if fv else "In production"}<small>{esc(feature["title"])} · Chapter {fn}</small></span><span class="listen-arrow" aria-hidden="true">↘</span></a>'
feature_tag=f'CHAPTER {fn:02d} · {duration_label(fv["duration"])}' if fv else f'CHAPTER {fn:02d}'
status_fact=(f'<span><strong>{len(published)}</strong> on this page now</span>' if published else '')+(f'<span><strong>{len(ready)}</strong> coming soon</span>' if ready else '')
vbody=f'''<div class="podcasts-page videos-page"><section class="podcast-hero shell" aria-labelledby="page-title"><div class="podcast-hero-copy"><p class="eyebrow"><span class="status-dot" aria-hidden="true"></span>21 CHAPTERS. A NEW WAY TO WATCH.</p><h1 id="page-title">AI <span>Videos</span></h1><p class="podcast-hook">See the model move.<br>Follow the lecture.</p><p class="podcast-description">Each chapter's lecture slides, narrated by an AI lecturer. Watch the slides build, the sliders move and the data answer, then pause when the lecture asks you to predict what comes next.</p><div class="podcast-hero-actions"><a class="button primary" href="#episodes">Explore the lectures <span aria-hidden="true">↓</span></a><a class="button secondary" href="podcasts.html">Prefer to listen? AI Podcasts <span aria-hidden="true">↗</span></a><p>Start at Chapter 1, or follow your curiosity.</p></div><div class="collection-facts">{status_fact}<span><strong>{video_minutes}</strong> minutes of lectures</span><span>English captions · about 15 minutes a chapter</span></div></div><figure class="podcast-feature" aria-labelledby="featured-title"><div class="feature-top"><span class="eyebrow">{"YOUR FIRST LECTURE" if fv else "THE FIRST LECTURE"}</span><span class="tiny-tag">{feature_tag}</span></div>{video_frame(feature,fv,True) if fv else f'<a class="featured-art" href="#chapter-{fn}"><img src="{feature["preview"]}" width="900" height="600" alt="{esc(feature["title"])}: the chapter mind map"></a>'}<h2 id="featured-title">{esc(fe["question"])}</h2><p>{esc(fe["introduction"])}</p><figcaption>{feature_action}</figcaption></figure></section><section class="shell episode-collection" id="episodes" aria-labelledby="episodes-title"><div class="collection-heading"><div><p class="eyebrow">THE LECTURE COLLECTION</p><h2 id="episodes-title">One chapter. One big question.</h2></div><p>Watch the model. Predict the result.<br>Check it against the data.</p></div>'''
vbody+='<nav class="episode-directory" aria-label="Jump to a video lecture">'+''.join(f'<a href="#chapter-{int(r["id"][2:])}"'+('' if r['id'] in video_by_id else ' class="directory-pending"')+f'><span>{r["id"][2:]}</span>{esc(r["title"])}<span class="chapter-arrow" aria-hidden="true">↗</span></a>' for r in chapters)+'</nav>'
vbody+='<div class="listening-guide"><span class="guide-icon" aria-hidden="true">▶</span><p><strong>Make it your lecture.</strong> Pause when the lecture asks for your guess, jump to a part with the chapter marks, and turn on captions. Then try the same sliders yourself in the slides.</p><span class="guide-label">WATCH · PREDICT · CHECK</span></div>'+searchbox('lectures')+'<div class="episodes">'
for r in chapters:
 e=editorial[r['id']]; n=int(r['id'][2:]); v=video_by_id.get(r['id'])
 search=esc(r['label']+' '+r['title']+' '+e['question']+' '+r['group']+(' '+' '.join(v['parts']) if v else ''))
 art=f'<a class="episode-art" href="{esc(r["mindmap"])}" target="_blank" rel="noopener" aria-label="View {esc(r["label"])} mind map at full size (opens in a new tab)"><img src="{r["preview"]}" alt="{esc(r["title"])} mind map" loading="lazy" width="900" height="600"><span>Explore the mind map <span aria-hidden="true">↗</span></span></a>'
 book=f'<a class="episode-book" href="{r["book"]}">Read the chapter <span aria-hidden="true">↗</span></a>'
 if not v:
  vbody+=f'''<article class="episode resource episode-pending" id="chapter-{n}" aria-labelledby="episode-{n}-title" data-topic="{esc(r['group'])}" data-search="{search}"><header class="episode-header"><span class="episode-number" aria-hidden="true">{r['id'][2:]}</span><div><p class="eyebrow">{esc(r['label'])} / {esc(r['title'])}</p><h2 id="episode-{n}-title">{esc(e['question'])}</h2></div><span class="tiny-tag">In production</span></header><div class="episode-grid"><div class="episode-context"><p class="episode-description">{esc(e['introduction'])}</p>{book}</div></div></article>'''
  continue
 parts=''.join(f'<li>{esc(p)}</li>' for p in v['parts'])+(f'<li>{v["pauses"]} pause-and-predict moment{"s" if v["pauses"]!=1 else ""}</li>' if v.get('pauses') else '')
 soon='' if v['status']=='published' else '<span class="tiny-tag">Coming soon</span>'
 vbody+=f'''<article class="episode resource" id="chapter-{n}" aria-labelledby="episode-{n}-title" data-topic="{esc(r['group'])}" data-search="{search}"><header class="episode-header"><span class="episode-number" aria-hidden="true">{r['id'][2:]}</span><div><p class="eyebrow">{esc(r['label'])} / {esc(r['title'])}</p><h2 id="episode-{n}-title">{esc(e['question'])}</h2></div><span class="episode-duration" aria-label="Duration {duration_label(v['duration'])}">◷ {duration_label(v['duration'])}</span>{soon}</header><div class="episode-grid"><div class="episode-context">{art}<p class="episode-description">{esc(e['introduction'])}</p><div class="listening-notes"><h3>Watch for</h3><ul>{parts}</ul></div>{book}</div><div class="episode-listening"><div class="video-card"><p class="podcast-eyebrow">AI video lecture · {round(v['duration']/60)} min</p>{video_frame(r,v)}{video_links(r,v)}</div></div></div></article>'''
vbody+=f'''</div><p class="empty" hidden>No matching lectures. Try another search or topic.</p><p class="resource-note">AI-narrated lectures accompany the book: an AI voice reads a lecture written from the chapter's slides and notes. Check explanations against the chapter and its sources. Captions are in English.</p><div class="listening-close"><p class="eyebrow">KEEP THE QUESTION GOING</p><h2>Saw a model you want to try?</h2><p>Bring it to the book. Move the same sliders in the slides, work through the data, and make the reasoning your own.</p><a class="button primary" href="{BOOK}">Open the book <span aria-hidden="true">↗</span></a></div></section></div>'''
page('videos.html','AI Videos','Watch narrated video lectures of the 21 macroeconomics chapters: the lecture slides, live figures and data, with English captions.',vbody)
