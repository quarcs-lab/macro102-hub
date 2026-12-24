# The AI Gemini Notebook page (tutors.html, es/tutors.html, ja/tutors.html): how to study with the book's Gemini notebook.
# Run by build_site.py (exec, in its namespace: page, esc, BOOK, HUB, R, TUTORS, LANGS, json). Every visible string is
# in data/tutors/<lang>.json, so the three pages share this one template. The page reuses the For AI page's
# components (assets/ai.css, assets/ai.js for the Copy buttons) plus assets/tutors.css. Images: assets/tutors/hero.webp
# (Codex illustration) and assets/tutors/shots/*.webp (real screenshots of the notebook, English interface).


def nb_webp_size(path):
    """Width and height of a WebP file from its header (CI has only the standard library)."""
    b = path.read_bytes()[:40]
    kind = b[12:16]
    if kind == b'VP8X':
        return 1 + int.from_bytes(b[24:27], 'little'), 1 + int.from_bytes(b[27:30], 'little')
    if kind == b'VP8L':
        v = int.from_bytes(b[21:25], 'little')
        return 1 + (v & 0x3FFF), 1 + ((v >> 14) & 0x3FFF)
    return int.from_bytes(b[26:28], 'little') & 0x3FFF, int.from_bytes(b[28:30], 'little') & 0x3FFF


def nb_page(lang):
    T = json.loads((R / f'data/tutors/{lang}.json').read_text())
    nb = f'{TUTORS}?hl={lang}'   # the notebook, its interface in the page's language where Google offers it
    book = BOOK if lang == 'en' else BOOK + lang + '/'
    ext = f' href="{nb}" target="_blank" rel="noopener"'

    def shot(name, cls=''):
        s = T['shots'][name]
        f = R / 'assets/tutors/shots' / f'{name}.webp'
        w, h = nb_webp_size(f)
        return (f'<figure class="ai-shot{cls}"><div class="ai-shot-frame"><img src="assets/tutors/shots/{name}.webp" '
                f'alt="{esc(s["alt"])}" width="{w}" height="{h}" loading="lazy" decoding="async"></div>'
                f'<figcaption>{s["caption"]}</figcaption></figure>')

    def section(sid, n, S, inner):
        return (f'<section class="ai-section shell" id="{sid}" aria-labelledby="{sid}-title"><p class="eyebrow">{n} · {S["kicker"]}</p>'
                f'<h2 id="{sid}-title">{S["title"]}</h2><p class="ai-lead">{S["lead"]}</p>{inner}</section>')

    def copy_button(text):
        return (f'<button type="button" class="ai-copy" data-copy="{esc(text)}" data-copied="{esc(T["copied"])}" '
                f'data-failed="{esc(T["copy_failed"])}">{esc(T["copy"])}</button>')

    H = T['hero']
    body = ('<section class="ai-hero"><div class="shell ai-hero-grid"><div class="ai-hero-copy">'
            f'<p class="eyebrow">{H["eyebrow"]}</p><h1>{H["title"]}</h1><p class="ai-hero-lead">{H["lead"]}</p>'
            f'<div class="ai-hero-actions"><a class="button primary"{ext}>{H["open"]} <span aria-hidden="true">↗</span></a>'
            f'<a class="button ai-ghost" href="#start">{H["start"]} <span aria-hidden="true">↓</span></a></div>'
            '<ul class="ai-hero-facts">' + ''.join(f'<li>{f}</li>' for f in H['facts']) + '</ul></div>'
            f'<div class="ai-hero-art"><img src="assets/tutors/hero.webp" alt="{esc(H["alt"])}" width="1600" height="900" '
            'fetchpriority="high" decoding="async"></div></div></section>')

    body += (f'<section class="shell ai-routes" aria-label="{esc(T["routes_label"])}">' + ''.join(
        f'<a class="ai-route" href="#{r["id"]}"><img class="ai-route-icon" src="assets/ai/icon-{r["icon"]}.webp" alt="" '
        f'width="240" height="240" loading="lazy" decoding="async"><span class="ai-route-text"><strong>{r["title"]}</strong>'
        f'<span>{r["text"]}</span><em>{r["link"]} →</em></span></a>' for r in T['routes']) + '</section>')

    # 01 · open it and ask
    S = T['start']
    inner = ('<div class="ai-online"><div class="ai-online-copy">'
             f'<h3>{S["steps_title"]}</h3><ol class="ai-howto">' + ''.join(f'<li>{s}</li>' for s in S['steps']) + '</ol>'
             f'<p class="ai-note">{S["note"]}</p>'
             f'<p><a class="button primary"{ext}>{H["open"]} <span aria-hidden="true">↗</span></a></p></div>'
             + shot('sources') + '</div>'
             + '<div class="nb-wide">' + shot('overview') + '</div>')
    body += section('start', '01', S, inner)

    # 02 · ask through the book
    S = T['ask']
    inner = ('<div class="nb-pair">' + shot('answer', ' tall') + '<div class="nb-side">' + shot('citation')
             + f'<div class="ai-answer-copy"><h3>{S["habits_title"]}</h3><ul class="nb-list">'
             + ''.join(f'<li>{h}</li>' for h in S['habits']) + '</ul></div></div></div>'
             + f'<h3 class="nb-h3">{S["prompts_title"]}</h3><p class="ai-note">{S["prompts_lead"]}</p><div class="ai-prompts">'
             + ''.join(f'<div class="ai-prompt"><div><strong>{esc(p["title"])}</strong>{copy_button(p["text"])}</div><p>{esc(p["text"])}</p></div>'
                       for p in S['prompts']) + '</div>')
    body += section('ask', '02', S, inner)

    # 03 · Studio
    S = T['studio']
    inner = ('<div class="ai-grid nb-two">'
             f'<div class="ai-card"><p class="eyebrow">{S["ready_kicker"]}</p><h3>{S["ready_title"]}</h3><p>{S["ready"]}</p></div>'
             f'<div class="ai-card"><p class="eyebrow">{S["copy_kicker"]}</p><h3>{S["copy_title"]}</h3><ol class="ai-howto">'
             + ''.join(f'<li>{s}</li>' for s in S['copy_steps']) + '</ol></div></div>'
             + f'<div class="ai-table"><table><thead><tr><th>{S["th_tool"]}</th><th>{S["th_use"]}</th></tr></thead><tbody>'
             + ''.join(f'<tr><td><strong>{t}</strong></td><td>{u}</td></tr>' for t, u in S['tools']) + '</tbody></table></div>'
             + f'<p class="ai-note">{S["limits"]}</p>'
             + '<div class="nb-pair nb-even">' + shot('quiz-options') + shot('quiz') + '</div>')
    body += section('studio', '03', S, inner)

    # 04 · with the rest of the site
    S = T['site']
    inner = '<div class="ai-grid nb-cards">' + ''.join(
        f'<a class="ai-card nb-card" href="{c["href"]}"><strong>{c["title"]} <span aria-hidden="true">→</span></strong><span>{c["text"]}</span></a>'
        for c in S['cards']) + '</div>'
    body += section('site', '04', S, inner)

    # 05 · instructors
    S = T['teach']
    inner = ('<div class="ai-grid nb-cards">' + ''.join(
        f'<div class="ai-card"><strong>{a["title"]}</strong><p>{a["text"]}</p></div>' for a in S['activities']) + '</div>'
        + f'<div class="ai-answer-copy nb-box"><h3>{S["setup_title"]}</h3><ul class="nb-list">'
        + ''.join(f'<li>{s}</li>' for s in S['setup']) + '</ul></div>')
    body += section('teach', '05', S, inner)

    # 06 · good practice and limits
    S = T['limits']
    inner = ('<ul class="nb-rules">' + ''.join(f'<li><strong>{r["title"]}</strong><span>{r["text"]}</span></li>' for r in S['rules']) + '</ul>'
             + f'<p class="ai-note nb-fine">{S["fine"]}</p>'
             + f'<div class="nb-close"><a class="button primary"{ext}>{H["open"]} <span aria-hidden="true">↗</span></a>'
             + f'<a class="button ai-ghost" href="{book}" target="_blank" rel="noopener">{T["read_book"]} <span aria-hidden="true">↗</span></a></div>')
    body += section('limits', '06', S, inner)

    page('tutors.html', T['page_title'], T['page_description'], '<div class="ai-page nb-page">' + body + '</div>', lang)


for nb_lang in LANGS:
    nb_page(nb_lang)
