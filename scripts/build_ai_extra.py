"""The rest of the book's own materials for ai/ (called by build_ai.py). Everything here is our own work; the Jones (2024)
text, scans, transcriptions, its HTML edition, its audiobooks and its translations are never read:

  ai/md/preface.md                 the Preface (index.qmd)
  ai/md/<id>-code.md               every code cell of the notebook, the drawing, widget and website code included
  ai/md/<id>-notebook.md           the notebook edition with saved outputs and chart images (macro102/markdown-book)
  ai/img/<id>/*.webp               its chart images (our own charts, rendered from our code)
  ai/md/<id>-mindmap.md            the mind-map outline (macro102/mindmaps) and the image
  ai/md/<id>-activities.md         the interactive class activities (AhaSlides; macro102 write-ahaslides decks)
  ai/md/<id>-podcast-ja.md         the Japanese podcast transcript
  ai/md/<id>-lesson-ja.md          the Japanese lesson (N1 study page)
  ai/md/apps-*.md                  the PWT, WEO and GMD Snapshots and Bolivia data pages
  ai/data.json                     every data file of the book: path, raw URL, columns, rows, chapter, README
"""
from __future__ import annotations

import csv
import html
import io
import json
import re
import runpy
from pathlib import Path

NOT_JONES = ('original-scanned-book', 'original-html-book', 'original-audio-book', 'notebook_gemini', 'Jones2024')


def _guard(p: Path):
    assert not any(part.startswith(NOT_JONES) for part in p.parts), f'refusing to read Jones material: {p}'


def code_md(raw: str, title: str, page: str) -> str:
    """Every code cell, under its section heading, with its kind (model, drawing, widget, website, helper, folded)."""
    out = [f'# Code: {title}', '', f'Every code cell of the notebook, in order. The notebook: {page}', '']
    lines, i, fenced_head = raw.split('\n'), 0, None
    while i < len(lines):
        ln = lines[i]
        if re.match(r'^#{2,3} ', ln):
            out += [ln, '']
        m = re.match(r'^```\{?(\w+)', ln)
        if m and ln.strip() != '```':
            j = i + 1
            while j < len(lines) and not lines[j].startswith('```'):
                j += 1
            body = lines[i + 1:j]
            kind = next((b.split(':', 1)[1].strip() for b in body if b.startswith('#| kind:')), 'model')
            code = [b for b in body if not b.startswith('#|')]
            if any(c.strip() for c in code):
                out += [f'```{m.group(1)}', f'# kind: {kind}', *code, '```', '']
            i = j + 1
            continue
        i += 1
    return '\n'.join(out)


def notebook_md(src: Path, cid: str, hub: str, out: Path) -> str | None:
    """The notebook edition with saved outputs; its PNG charts become WebP files in ai/img/<id>/."""
    _guard(src)
    try:
        from PIL import Image
    except ImportError:
        Image = None
    text = src.read_text()
    imgdir = out / 'img' / cid
    imgdir.mkdir(parents=True, exist_ok=True)

    def img(m):
        alt, name = m.group(1), m.group(2)
        png = src.parent / name
        if not png.exists():
            return f'*[Figure: {alt}]*'
        webp = imgdir / (Path(name).stem + '.webp')
        if Image is not None:
            if not webp.exists() or webp.stat().st_mtime < png.stat().st_mtime:
                with Image.open(png) as im:
                    im.save(webp, 'WEBP', quality=80, method=6)
            return f'![{alt}]({hub}ai/img/{cid}/{webp.name})'
        return f'*[Figure: {alt}]*'
    return re.sub(r'!\[([^\]]*)\]\(([^)\s]+\.png)\)', img, text)


def activities_md(path: Path, title: str) -> str:
    """The AhaSlides activities of a deck as Markdown: prompt, options, the answer and the teaching notes."""
    _guard(path)
    ns = runpy.run_path(str(path))
    out = [f'# Class activities: {title}', '',
           'The interactive layer of the chapter\'s AhaSlides deck (polls, quizzes, categorise, match pairs, ...): each '
           'activity with its answer and the instructor\'s notes.', '']
    if ns.get('GOALS'):
        out += ['## Learning goals of the session', ''] + [f'- {g}' for g in ns['GOALS']] + ['']
    out += ['## Activities', '']
    for a in ns.get('ACTIVITIES', []):
        head = f'### {a.get("id")} · {a.get("kind")} · {a.get("tier", "")}'.rstrip(' ·')
        out += [head, '']
        if a.get('prompt'):
            out.append(f'**Prompt:** {a["prompt"]}')
        def fmt(x):
            if isinstance(x, dict):
                return ', '.join(f'{k}: {fmt(v)}' for k, v in x.items())
            if isinstance(x, (list, tuple)):
                return ' → '.join(fmt(v) for v in x)
            return str(x)
        if 'lo' in a and 'hi' in a:
            out.append(f'**Accepted range:** {a["lo"]} to {a["hi"]}{" " + a["unit"] if a.get("unit") else ""}')
        for key in ('passage', 'options', 'items', 'statements', 'pairs', 'categories', 'labels', 'questions', 'answer', 'answers', 'correct'):
            if key in a:
                v = a[key]
                if key == 'questions' and isinstance(v, list):
                    out.append('**Questions:**')
                    out += [f'- {fmt(q)}' for q in v]
                    continue
                if isinstance(v, dict):
                    out.append(f'**{key.capitalize()}:** ' + '; '.join(f'{k}: {", ".join(map(str, x)) if isinstance(x, (list, tuple)) else x}' for k, x in v.items()))
                elif isinstance(v, (list, tuple)):
                    out.append(f'**{key.capitalize()}:** ' + '; '.join(fmt(x) for x in v))
                else:
                    out.append(f'**{key.capitalize()}:** {v}')
        if a.get('notes'):
            out.append(f'**Notes for the instructor:** {a["notes"]}')
        if a.get('source'):
            out.append(f'*Source: {a["source"]}*')
        out.append('')
    return '\n'.join(out)


def lesson_md(path: Path) -> str:
    """The text of a Japanese lesson page (HTML), headings kept."""
    t = path.read_text()
    t = re.sub(r'<(script|style)\b.*?</\1>', '', t, flags=re.S)
    t = re.sub(r'<rt>.*?</rt>', '', t, flags=re.S)                    # furigana readings: keep the base text
    t = re.sub(r'<h([1-4])[^>]*>(.*?)</h\1>', lambda m: '\n' + '#' * int(m.group(1)) + ' ' + re.sub('<[^>]+>', '', m.group(2)) + '\n', t, flags=re.S)
    t = re.sub(r'<(br|/p|/li|/div|/tr|/section)\b[^>]*>', '\n', t)
    t = re.sub(r'<li[^>]*>', '- ', t)
    t = re.sub(r'<[^>]+>', '', t)
    t = html.unescape(t)
    t = re.sub(r'[ \t]+', ' ', t)
    return re.sub(r'\n\s*\n+', '\n\n', t).strip() + '\n'


def app_page_md(path: Path, url: str) -> str:
    t = path.read_text()
    t = re.sub(r'^---\n.*?\n---\n', '', t, flags=re.S)
    t = re.sub(r'```.*?```', '', t, flags=re.S)
    t = re.sub(r'<[^>\n]+>', '', t)
    t = re.sub(r'^:::+.*$', '', t, flags=re.M)
    return f'<!-- {url} -->\n\n' + re.sub(r'\n{3,}', '\n\n', t).strip() + '\n'


def data_catalog(book: Path, raw: str) -> list[dict]:
    files = []
    for p in sorted((book / 'data').rglob('*')):
        if not p.is_file() or p.suffix.lower() not in ('.csv', '.json', '.md', '.txt', '.py'):
            continue
        rel = p.relative_to(book).as_posix()
        e = {'path': rel, 'folder': rel.split('/')[1], 'url': raw + rel, 'bytes': p.stat().st_size}
        if p.suffix.lower() == '.csv':
            with p.open(newline='', encoding='utf-8', errors='replace') as f:
                r = csv.reader(f)
                head = next(r, [])
                n = sum(1 for _ in r)
            e.update(columns=head, rows=n)
        files.append(e)
    return files


def build(book: Path, macro102: Path, out: Path, hub: str, raw: str, chapters: list, chunks: list, MAX_CHUNK: int,
          md_writer, sections_of, clean_chapter, slug, split_long):
    md = out / 'md'
    by = {c['id']: c for c in chapters}
    # the Preface
    pref = clean_chapter((book / 'index.qmd').read_text(), f'{hub.replace("macro102-hub", "macro102-site")}')
    pref = re.sub(r'^---\n.*?\n---\n', '', pref, flags=re.S)
    (md / 'preface.md').write_text(pref)
    for lv, t, body in sections_of(pref):
        if body.strip():
            pieces = split_long((f'## {t}\n\n' if t else '') + body)
            for k, p in enumerate(pieces):
                chunks.append(dict(id=f'preface/{slug(t or "preface")}' + (f'/{k + 1}' if len(pieces) > 1 else ''), chapter='preface',
                                   chapter_title='Preface', section=t or 'Preface', parent='', kind='preface',
                                   url='https://quarcs-lab.github.io/macro102-site/', text=p))
    for c in chapters:
        cid, mats = c['id'], c.setdefault('materials', {})
        src = book / 'src' / f'{c["stem"]}.qmd'
        (md / f'{cid}-code.md').write_text(code_md(src.read_text(), c['title'], c['url']))
        mats['code'] = f'{hub}ai/md/{cid}-code.md'
        nb = macro102 / 'markdown-book' / 'current' / f'{c["stem"]}.md'
        if nb.exists():
            (md / f'{cid}-notebook.md').write_text(notebook_md(nb, cid, hub, out))
            mats['notebook edition (saved outputs and charts)'] = f'{hub}ai/md/{cid}-notebook.md'
        mm = macro102 / 'mindmaps' / f'{c["stem"]}.md'
        if mm.exists():
            _guard(mm)
            text = re.sub(r'^Sources:.*?\n\n', '', mm.read_text(), flags=re.S | re.M)   # its private source paths
            img = c['resources'].get('Mind map', '')
            (md / f'{cid}-mindmap.md').write_text(text + (f'\n\nThe drawn mind map: {img}\n' if img else ''))
            mats['mind map outline'] = f'{hub}ai/md/{cid}-mindmap.md'
        act = macro102 / '.claude/skills/write-ahaslides/decks' / cid / 'activities.py'
        if act.exists():
            (md / f'{cid}-activities.md').write_text(activities_md(act, c['title']))
            mats['class activities (AhaSlides)'] = f'{hub}ai/md/{cid}-activities.md'
        n = cid[2:] if cid.startswith('ch') else None
        if n:
            ja = book / 'podcasts/ja/transcripts' / f'chapter-{n}.ja.md'
            if ja.exists():
                (md / f'{cid}-podcast-ja.md').write_text(ja.read_text())
                mats['podcast transcript (Japanese)'] = f'{hub}ai/md/{cid}-podcast-ja.md'
            les = book / 'podcasts/ja/study' / f'chapter-{n}.html'
            if les.exists():
                (md / f'{cid}-lesson-ja.md').write_text(lesson_md(les))
                mats['Japanese lesson (N1 study page)'] = f'{hub}ai/md/{cid}-lesson-ja.md'
        if c.get('quiz'):
            mats['quiz'] = c['quiz']['markdown']
        if c.get('podcast'):
            mats['podcast transcript'] = c['podcast']['markdown']
        if c.get('slides'):
            mats['lecture slides'] = c['slides']['markdown']
        mats['chapter text'] = c['markdown']
    apps = {}
    for p in sorted((book / 'apps').glob('*.qmd')):
        url = f'https://quarcs-lab.github.io/macro102-site/apps/{p.stem}.html'
        (md / f'apps-{p.stem}.md').write_text(app_page_md(p, url))
        apps[p.stem] = {'page': url, 'markdown': f'{hub}ai/md/apps-{p.stem}.md'}
    data = data_catalog(book, raw)
    (out / 'data.json').write_text(json.dumps({'note': 'Every data file of the book (public GitHub repository '
                                               'quarcs-lab/macro102-site); read a CSV from its url.', 'files': data},
                                              ensure_ascii=False, indent=1))
    return apps, len(data)
