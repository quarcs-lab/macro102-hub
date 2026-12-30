"""Build the AI-readable copy of the book for the "For AI" page, llms.txt and the MCP server.

usage:  python3 scripts/build_ai.py --book ../macro102-site [--banks ../macro102/.claude/skills/write-quiz/banks]

Reads the public companion book (src/*.qmd, podcasts/, slides/) and the quiz banks, and writes (committed, so that
the GitHub Actions build stays standard-library only):

  ai/md/<id>.md            one clean Markdown file per chapter and appendix (prose, math, labelled boxes, the model
                           functions; drawing, widget, website and helper code dropped), with section links
  ai/md/<id>-quiz.md       the quiz: the Practice set with answers and feedback, the Exam set without its key
  ai/md/<id>-podcast.md    the podcast transcript
  ai/md/<id>-slides.md     the text of the lecture deck (titles, bullets, speaker notes)
  ai/book.json             the structured index: parts, chapters, learning goals, the big idea, sections with URLs,
                           Key results, Check-your-understanding questions, notation, figures, data sources,
                           concluding remarks, resources and the curated topics of data/ai-topics.json
  ai/chunks.json           the search corpus: one entry per section (long sections split), with its URL
  ai/concepts.json         the concept index: every term the book defines in bold, the Key results, the notation
  ai/catalog.json          every file above with its size and SHA-256 (the MCP server checks them)
  ai/macro102-knowledge-pack.zip   the Markdown files, for NotebookLM, ChatGPT, Claude or Gemini projects
  llms.txt, llms-full.txt  the llmstxt.org map and the whole book in one file

Never reads the private Jones (2024) transcriptions: only the public companion and our own quiz banks.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import zipfile
from datetime import date
from pathlib import Path

R = Path(__file__).resolve().parents[1]
BOOK = 'https://quarcs-lab.github.io/macro102-site/'
HUB = 'https://quarcs-lab.github.io/macro102-hub/'
RAW = 'https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/'
DROP_KINDS = {'drawing', 'widget', 'website', 'helper', 'folded'}
PARTS = [('Preliminaries', ['ch01', 'ch02']), ('The Long Run', ['ch03', 'ch04', 'ch05', 'ch06', 'ch07', 'ch08']),
         ('The Short Run', ['ch09', 'ch10', 'ch11', 'ch12', 'ch13', 'ch14', 'ch15']),
         ('Applications', ['ch16', 'ch17', 'ch18', 'ch19', 'ch20', 'ch21']),
         ('Appendices', ['appA', 'appB', 'appC', 'appD', 'appE', 'appF', 'appG', 'appH', 'appI', 'appJ', 'appK'])]
PART_OF = {c: p for p, cs in PARTS for c in cs}
STOP = set('small large twice negative positive smooth own conditional log disposable inflationary higher lower more less '
           'fewer same different first second third last both every each never always only not real nominal growth '
           'rises falls up down stays rate level change slope total average actual expected faster slower steeper flatter '
           'india china japan korea bolivia argentina germany mexico brazil africa europe constant shifts shift today later '
           'before after above below percent points zero cumulative permanent temporary'.split())
MAX_CHUNK = 6000   # characters; longer sections are split at paragraph breaks


def slug(text: str) -> str:
    """Pandoc's automatic identifier (what Quarto puts on the HTML headings)."""
    t = re.sub(r'\$[^$]*\$', '', text)                       # math is dropped from ids
    t = re.sub(r'`([^`]*)`', r'\1', t)
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', t)
    t = re.sub(r'[*_]', '', t).lower()
    t = ''.join(ch for ch in t if ch.isalnum() or ch in ' -_.')
    t = re.sub(r'\s+', '-', t.strip())
    t = re.sub(r'^[^a-z]+', '', t)
    return t or 'section'


NUMBER = re.compile(r'^(?:\d+|[A-Z])(?:\.\d+)+ +')


def page_anchors(notebook: Path) -> dict:
    """{heading title without its number: anchor on the web page}, read from the notebook that the page is made of.

    The build numbers the headings of the notebooks. In a chapter the number leaves no trace in the anchor
    ('5.1 Model overview' -> model-overview); in an appendix the letter keeps it ('C.4 Logarithms' -> c.4-logarithms)."""
    out, seen = {}, {}
    for cell in json.loads(notebook.read_text())['cells']:
        if cell['cell_type'] != 'markdown':
            continue
        text = re.sub(r'^```.*?^```', '', ''.join(cell['source']), flags=re.S | re.M)
        for title in re.findall(r'^#{2,6} +(.+?) *(?:\{[^}]*\})?$', text, flags=re.M):
            i = slug(title)
            n = seen[i] = seen.get(i, -1) + 1
            out.setdefault(NUMBER.sub('', title), i if n == 0 else f'{i}-{n}')
    return out


def plain(md: str) -> str:
    """A one-line plain version of a Markdown snippet (for titles and lists)."""
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', md)
    t = re.sub(r'\*\*([^*]*)\*\*', r'\1', t)
    t = re.sub(r'(?<![\w*])\*([^*]+)\*(?![\w*])', r'\1', t)
    return re.sub(r'\s+', ' ', t).strip()


def links_absolute(md: str, page: str = '') -> str:
    """Make the book's relative links absolute (the corpus is read outside the website)."""
    def fix(m):
        url = m.group(2)
        if url.startswith('#') and page:
            return f'{m.group(1)}({page}{url})'
        if re.match(r'(https?:|mailto:|#)', url):
            return m.group(0)
        url = url.lstrip('./')
        if url.startswith('data/') or url.startswith('images/'):
            return f'{m.group(1)}({RAW}{url})'
        url = re.sub(r'^(notebooks/[^#]+)\.ipynb(?=#|$)', r'\1.html', url)      # the website serves the rendered page
        return f'{m.group(1)}({BOOK}{url})'
    return re.sub(r'(\[[^\]]*\])\(([^)\s]+)\)', fix, md)


# ---------------------------------------------------------------------------------------------- chapter parsing
def clean_chapter(text: str, page_url: str) -> str:
    """The chapter source as clean Markdown: no badges, mind-map HTML, plotting code or folds; boxes labelled."""
    text = re.sub(r'<!-- BEGIN slides.*?<!-- END slides -->', '', text, flags=re.S)
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    out, lines, i = [], text.split('\n'), 0
    fence_stack: list[str] = []          # 'keep' | 'drop' for each open ::: block
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('[![Open'):                                          # the badge row
            i += 1
            continue
        m = re.match(r'^```\{?(\w+)', ln)
        if m and not ln.strip() == '```':                                     # a code cell
            j = i + 1
            while j < len(lines) and not lines[j].startswith('```'):
                j += 1
            body = lines[i + 1:j]
            kind = next((b.split(':', 1)[1].strip() for b in body if b.startswith('#| kind:')), '')
            dropping = 'drop' in fence_stack
            title = next((b for b in body if b.startswith('# @title')), '')
            if not dropping and kind not in DROP_KINDS and 'Your turn' not in ''.join(body[:2]) \
                    and not re.search(r'@title (Helper|Website version|Drawing)', title):
                code = [b for b in body if not b.startswith('#|')]
                if any(c.strip() for c in code):
                    out += ['```' + (m.group(1) if m.group(1) != 'python' else 'python')] + code + ['```']
            i = j + 1
            continue
        fm = re.match(r'^:::+\s*\{([^}]*)\}', ln)
        if fm:
            attrs = fm.group(1)
            title = re.search(r'title="([^"]*)"', attrs)
            if 'mic-fold' in attrs or 'drop' in fence_stack:
                fence_stack.append('drop')
            else:
                fence_stack.append('keep')
                label = title.group(1) if title else ('Takeaway' if 'mo-takeaway' in attrs else '')
                if label:
                    out.append(f'**[{label}]**')
                    out.append('')
            i += 1
            continue
        if re.match(r'^:::+\s*$', ln):
            if fence_stack:
                fence_stack.pop()
            out.append('')
            i += 1
            continue
        if 'drop' in fence_stack:
            i += 1
            continue
        if ln.strip() == '**Your answer:**':
            i += 1
            continue
        s = re.sub(r'<details><summary>([^<]*)</summary>', r'**\1.**', ln)
        s = s.replace('</details>', '')
        if re.match(r'^\s*<(/?)(div|iframe|img|a|span|figure|p|br)\b', s) and not s.strip().startswith('<details'):
            i += 1
            continue
        out.append(s)
        i += 1
    md = '\n'.join(out)
    md = re.sub(r'\n{3,}', '\n\n', md).strip() + '\n'
    return links_absolute(md, page_url)


def split_long(text: str) -> list[str]:
    """A section's text in pieces of at most MAX_CHUNK characters, split at paragraph breaks."""
    pieces, buf = [], ''
    for para in re.split(r'\n\n(?=[^\s])', text):
        if len(buf) + len(para) > MAX_CHUNK and buf:
            pieces.append(buf)
            buf = ''
        buf += ('\n\n' if buf else '') + para
    if buf:
        pieces.append(buf)
    return pieces


def sections_of(md: str):
    """Split clean Markdown into (level, title, body) at ## and ### headings; level 1 is the chapter intro."""
    parts, cur, fenced = [], [1, '', []], False
    for ln in md.split('\n'):
        if ln.startswith('```'):
            fenced = not fenced
        m = None if fenced or ln.startswith('```') else re.match(r'^(#{1,3}) (.+)$', ln)
        if m and len(m.group(1)) >= 2:
            parts.append(cur)
            cur = [len(m.group(1)), m.group(2).strip(), []]
        elif m and len(m.group(1)) == 1:
            cur[1] = m.group(2).strip()
        else:
            cur[2].append(ln)
    parts.append(cur)
    return [(lv, t, '\n'.join(b).strip()) for lv, t, b in parts]


def boxes(md: str, label_re: str):
    """The labelled boxes (**[Label]** ... blank-line-separated until the next box or heading)."""
    found = []
    for m in re.finditer(r'\*\*\[(' + label_re + r')\]\*\*\n\n(.*?)(?=\n\*\*\[|\n#{1,4} |\Z)', md, flags=re.S):
        found.append((m.group(1), m.group(2).strip()))
    return found


def bullets(body: str) -> list[str]:
    items, cur = [], None
    for ln in body.split('\n'):
        if re.match(r'^\s*[-*] ', ln) and not ln.startswith('    '):
            if cur:
                items.append(cur)
            cur = re.sub(r'^\s*[-*] ', '', ln).strip()
        elif cur is not None and ln.startswith('  ') and ln.strip():
            cur += ' ' + ln.strip()
        elif cur is not None and not ln.strip():
            items.append(cur)
            cur = None
    if cur:
        items.append(cur)
    return items


def parse_chapter(path: Path, podcasts: dict, curriculum: dict, topics: dict):
    stem = path.stem
    cid = stem.split('-')[0]
    raw = path.read_text()
    page = f'{BOOK}notebooks/{stem}.html'
    title_line = raw.split('\n', 1)[0].lstrip('# ').strip()
    resources = {'chapter page': page}
    for lab, url in re.findall(r'\[!\[Open ([^\]]+)\]\([^)]*\)\]\(([^)]+)\)', raw):
        resources[lab] = url
    mm = re.search(r'href="([^"]+mindmaps/[^"]+\.png)"', raw)
    if mm:
        resources['Mind map'] = mm.group(1)
    md = clean_chapter(raw, page)
    secs = sections_of(md)
    # the structured pieces
    chapter = {'id': cid, 'stem': stem, 'title': title_line, 'part': PART_OF.get(cid, ''), 'url': page,
               'markdown': f'{HUB}ai/md/{cid}.md', 'resources': resources}
    goals = next((b for lv, t, b in secs if t == 'Learning goals'), '')
    chapter['learning_goals'] = [plain(x) for x in bullets(goals)]
    big = re.search(r'\*\*\[The big idea\]\*\*\n\n(.*?)(?=\n\*\*\[|\n#{2,4} |\Z)', md, flags=re.S)
    if big:
        b = big.group(1)
        q = re.search(r'\*\*The question\.\*\*\s*(.+)', b)
        a = re.search(r'\*\*The answer in one sentence\.\*\*\s*(.+)', b)
        chapter['question'] = plain(q.group(1)) if q else ''
        chapter['answer'] = plain(a.group(1)) if a else ''
        chapter['notation'] = [dict(symbol=r[0].strip(), meaning=plain(r[1]), type=r[2].strip())
                               for r in re.findall(r'^\| *(\$[^|]+) *\| *([^|]+) *\| *([^|]+) *\|$', b, flags=re.M)]
    else:
        chapter['question'] = chapter['answer'] = ''
        chapter['notation'] = []
    cur = curriculum.get(stem) or curriculum.get(cid) or {}
    if cur.get('question') and not chapter['question']:
        chapter['question'] = cur['question']
    chapter['hub_question'] = cur.get('question', '')
    chapter['key_results'] = [dict(title=t.replace('Key result: ', '').replace('Key result', '').strip(' :') or 'Key result',
                                   body=b, equations=re.findall(r'\$\$(.+?)\$\$', b, flags=re.S))
                              for t, b in boxes(md, r'Key result[^\]]*')]
    checks = []
    for _, b in boxes(md, r'Check your understanding'):
        for m in re.finditer(r'\*\*(\d+)\.\*\*\s*(.*?)\n\n\*\*Answer\.\*\*\s*(.*?)(?=\n\*\*\d+\.\*\*|\Z)', b, flags=re.S):
            checks.append(dict(question=m.group(2).strip(), answer=m.group(3).strip()))
    chapter['check_questions'] = checks
    concl = next((b for lv, t, b in secs if t == 'Concluding remarks'), '')
    chapter['summary'] = [x for x in bullets(concl)]
    # sections, figures and the data sources
    sections, figures, sources, chunks = [], [], [], []
    h2 = ''
    anchors = page_anchors(path.parents[1] / 'notebooks' / f'{stem}.ipynb')
    for lv, t, body in secs:
        if lv == 1:
            continue
        sid = slug(t)
        anchor = anchors.get(NUMBER.sub('', t), sid)
        if lv == 2:
            h2 = t
        url = f'{page}#{anchor}'
        kind = ('practice' if h2 == 'Practice problems' else 'code' if h2 == 'Model in code' else
                'overview' if h2 == 'Model overview' else 'goals' if t == 'Learning goals' else
                'summary' if t == 'Concluding remarks' else 'figure' if t.startswith('Fig.') else 'text')
        sections.append(dict(id=sid, title=t, level=lv, parent=h2 if lv == 3 else '', url=url, kind=kind))
        if t.startswith('Fig.'):
            goal = re.search(r'\*\*Goal\.\*\*\s*(.+)', body)
            figures.append(dict(title=t, url=url, goal=plain(goal.group(1)) if goal else '', section=h2))
        for s in re.findall(r'\*\*Sources\.\*\*\s*(.+)', body):
            sources.append(dict(figure=t, section=h2, url=url, note=s.strip(),
                                files=sorted(set(re.findall(r'\((https://github\.com/quarcs-lab/macro102-site/blob/main/(data/[^)]+))\)', s)))))
        text = f'## {t}\n\n{body}' if body else f'## {t}'
        pieces = split_long(text)
        for k, p in enumerate(pieces):
            chunks.append(dict(id=f'{cid}/{sid}' + (f'/{k + 1}' if len(pieces) > 1 else ''), chapter=cid,
                               chapter_title=title_line, section=t, parent=h2 if lv == 3 else '', kind=kind,
                               url=url, text=p))
    for f in sources:
        f['files'] = [dict(path=p, csv=RAW + p, github=g) for g, p in f['files']]
    chapter['sections'] = sections
    chapter['figures'] = figures
    chapter['data_sources'] = sources
    ddir = path.parents[1] / 'data' / cid
    chapter['data_files'] = [dict(path=f'data/{cid}/{f.name}', csv=f'{RAW}data/{cid}/{f.name}',
                                  github=f'https://github.com/quarcs-lab/macro102-site/blob/main/data/{cid}/{f.name}')
                             for f in sorted(ddir.glob('*.csv'))] if ddir.exists() else []
    if (ddir / 'README.md').exists():
        chapter['data_readme'] = f'https://github.com/quarcs-lab/macro102-site/blob/main/data/{cid}/README.md'
    chapter['topics'] = topics.get(cid, {})
    pod = podcasts.get(stem)
    if pod:
        resources['AI Podcast'] = f'{BOOK}{pod["src"]}'
        if pod.get('spotify_url'):
            resources['Spotify'] = pod['spotify_url']
    # concepts: the terms the chapter defines in bold, with the section that defines them
    concepts = []
    for c in chunks:
        if c['kind'] in ('practice', 'code', 'goals'):
            continue
        for term in re.findall(r'\*\*([^*\n]{3,60})\*\*', c['text']):
            t = plain(term).strip(' .:,;')
            if not t or t[0].isdigit() or re.match(r'^(Step|Problem|Goal|Sources|Answer|Hint|Solution|The question|The answer|What goes|Road map|Notation|Explore|Read|Try|Note|Data|Your|Part|Rule|In words|Check)', t) \
                    or t.endswith('.') or len(t.split()) > 6 or '$' in t or t.startswith('[') \
                    or (t[0].isupper() and len(t.split()) >= 3) \
                    or (len(t.split()) == 1 and (len(t) < 5 or t.lower() in STOP)):
                continue
            concepts.append(dict(term=t, chapter=cid, section=c['section'], url=c['url']))
    for kr in chapter['key_results']:
        concepts.append(dict(term=kr['title'], chapter=cid, section='Key result',
                             url=f"{page}#{anchors.get('Model overview', 'model-overview')}"))
    return chapter, md, chunks, concepts


# ---------------------------------------------------------------------------------------------- the other materials
def quiz_md(bank: dict, cid: str, title: str) -> str:
    out = [f'# Quiz: {title}', '', f'Interactive version: {BOOK}quizzes/{cid}.html', '',
           'Two sets. The **Practice** set below comes with the correct answers and the feedback on every option. '
           'The **Exam** set gives the questions only: its key stays in the interactive quiz (shown at 80 percent).', '']
    for setname in ('practice', 'exam'):
        items = bank.get(setname, [])
        out += [f'## {setname.capitalize()} set ({len(items)} questions)', '']
        for q in items:
            kind = {'single': 'one answer', 'multi': 'select all that apply', 'tf': 'true or false'}.get(q.get('type'), q.get('type', ''))
            out += [f'### {q["id"]}. {q.get("concept", "")}', '', f'{q["stem"]} ({kind})', '']
            for k, o in enumerate(q.get('options', [])):
                letter = 'ABCDEFGH'[k]
                if setname == 'practice':
                    mark = ' **(correct)**' if o.get('correct') else ''
                    out.append(f'- {letter}. {o["text"]}{mark} — {o.get("feedback", "")}')
                else:
                    out.append(f'- {letter}. {o["text"]}')
            out.append('')
    return '\n'.join(out)


def quiz_json(bank: dict) -> dict:
    """The quiz for the MCP server: the Practice set whole, the Exam set without the key or the feedback."""
    keep = ('id', 'type', 'concept', 'stem')          # an allowlist: no explanation, key or feedback ever leaves
    exam = [{**{k: q[k] for k in keep if k in q}, 'options': [{'text': o['text']} for o in q.get('options', [])]}
            for q in bank.get('exam', [])]
    for q in exam:
        assert set(q) <= {*keep, 'options'} and all(set(o) == {'text'} for o in q['options']), q.get('id')
    return {'meta': bank.get('meta', {}), 'practice': bank.get('practice', []), 'exam': exam}


def slides_md(path: Path, title: str, url: str) -> str:
    text = path.read_text()
    text = re.sub(r'^---\n.*?\n---\n', '', text, flags=re.S)
    text = re.sub(r'```.*?```', '', text, flags=re.S)
    text = re.sub(r'<[^>\n]+>', '', text)
    text = re.sub(r'^:::+.*$', '', text, flags=re.M)
    text = re.sub(r'^\. \. \.$', '', text, flags=re.M)
    text = re.sub(r' ?\{(?:[.#]|[a-z-]+=")[^}\n]*\}', '', text)     # attributes: {.core minutes="2"}, {minutes="2" sec="1.1"}
    text = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', text)
    text = re.sub(r'\n{3,}', '\n\n', text).strip()
    return f'# Lecture slides: {title}\n\nThe deck: {url}\n\n{links_absolute(text)}\n'


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


# ---------------------------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--book', default=str(R.parent / 'macro102-site'))
    ap.add_argument('--banks', default=str(R.parent / 'macro102/.claude/skills/write-quiz/banks'))
    ap.add_argument('--macro102', default=str(R.parent / 'macro102'), help='the private repo: only our own materials are read')
    a = ap.parse_args()
    book, banks = Path(a.book), Path(a.banks)
    out = R / 'ai'
    (out / 'md').mkdir(parents=True, exist_ok=True)
    for f in (out / 'md').glob('*.md'):
        f.unlink()
    podcasts = json.loads((book / 'podcasts/podcasts.json').read_text())
    cur = json.loads((R / 'data/curriculum.json').read_text())
    curriculum = {}
    for k, v in (cur.items() if isinstance(cur, dict) else enumerate(cur)):
        if isinstance(v, dict):
            curriculum[v.get('id', k)] = v
    topics = json.loads((R / 'data/ai-topics.json').read_text())
    chapters, all_chunks, all_concepts, full = [], [], [], []
    order = [c for _, cs in PARTS for c in cs]
    for path in sorted((book / 'src').glob('*.qmd'), key=lambda q: order.index(q.stem.split('-')[0])):
        ch, md, chunks, concepts = parse_chapter(path, podcasts, curriculum, topics.get('chapters', {}))
        cid = ch['id']
        header = (f'<!-- {ch["title"]} — from "Intermediate Macroeconomics: An Interactive Python Approach" by Carlos Mendez, '
                  f'{BOOK} (CC BY-NC 4.0). Web page: {ch["url"]} -->\n\n')
        (out / 'md' / f'{cid}.md').write_text(header + md)
        full.append(f'\n\n---\n\n<!-- source: {ch["url"]} -->\n\n' + md)
        bankf = banks / f'{cid}.json'
        if bankf.exists():
            bank = json.loads(bankf.read_text())
            (out / 'md' / f'{cid}-quiz.md').write_text(quiz_md(bank, cid, ch['title']))
            (out / 'quiz').mkdir(exist_ok=True)
            (out / 'quiz' / f'{cid}.json').write_text(json.dumps(quiz_json(bank), ensure_ascii=False, indent=1))
            ch['resources'].setdefault('Quiz', f'{BOOK}quizzes/{cid}.html')
            ch['quiz'] = {'practice': len(bank.get('practice', [])), 'exam': len(bank.get('exam', [])),
                          'markdown': f'{HUB}ai/md/{cid}-quiz.md'}
        pod = podcasts.get(ch['stem'])
        if pod and (book / pod['md']).exists():
            ptext = (book / pod['md']).read_text()
            (out / 'md' / f'{cid}-podcast.md').write_text(ptext)
            ch['podcast'] = {'title': pod['title'], 'minutes': round(pod['duration'] / 60, 1), 'audio': f'{BOOK}{pod["src"]}',
                             'markdown': f'{HUB}ai/md/{cid}-podcast.md', 'parts': [p['title'] for p in pod.get('parts', [])]}
            for k, part in enumerate(re.split(r'\n(?=## )', ptext)):
                t = re.match(r'#+ (.+)', part)
                all_chunks.append(dict(id=f'{cid}/podcast/{k}', chapter=cid, chapter_title=ch['title'],
                                       section=f'Podcast: {t.group(1) if t else "Opening"}', parent='', kind='podcast',
                                       url=f'{HUB}ai/md/{cid}-podcast.md', text=part[:MAX_CHUNK]))
        sl = book / 'slides' / cid / 'slides.qmd'
        if sl.exists():
            (out / 'md' / f'{cid}-slides.md').write_text(slides_md(sl, ch['title'], f'{BOOK}slides/{cid}/'))
            ch['slides'] = {'deck': f'{BOOK}slides/{cid}/', 'markdown': f'{HUB}ai/md/{cid}-slides.md'}
        chapters.append(ch)
        all_chunks += chunks
        all_concepts += concepts
    # the rest of our own materials (never the Jones text): Preface, full code, notebook edition, mind maps, activities,
    # Japanese podcasts and lessons, app pages, the data catalogue
    import sys
    sys.path.insert(0, str(R / 'scripts'))
    import build_ai_extra
    apps, n_data = build_ai_extra.build(book, Path(a.macro102), out, HUB, RAW, chapters, all_chunks, MAX_CHUNK, None,
                                        sections_of, clean_chapter, slug, split_long)
    for ch in chapters:
        intro = curriculum.get(ch['id'], {}).get('introduction')
        if intro:
            ch['introduction'] = intro
    # concepts: merge by term (case-insensitive), first definition first
    merged: dict[str, dict] = {}
    for c in all_concepts:
        k = c['term'].lower()
        e = merged.setdefault(k, {'term': c['term'], 'where': []})
        if not any(w['chapter'] == c['chapter'] and w['section'] == c['section'] for w in e['where']):
            e['where'].append({k2: c[k2] for k2 in ('chapter', 'section', 'url')})
    for ch in chapters:
        overview = next((c['url'] for c in ch['sections'] if c['title'] == 'Model overview'), ch['url'])
        for n in ch['notation']:
            merged.setdefault('sym:' + n['symbol'], {'term': n['symbol'], 'meaning': n['meaning'], 'where': []})['where'].append(
                {'chapter': ch['id'], 'section': 'Notation', 'url': overview})
    concepts = sorted(merged.values(), key=lambda e: e['term'].lower())
    book_json = {
        'title': 'Intermediate Macroeconomics',
        'subtitle': 'An Interactive Python Approach',
        'author': 'Carlos Mendez', 'license': 'CC BY-NC 4.0', 'url': BOOK, 'hub': HUB, 'built': date.today().isoformat(),
        'follows': 'Charles I. Jones, Macroeconomics, 6th edition (2024); the companion is original text, not affiliated with the textbook',
        'islandia': topics.get('islandia', ''),
        'how_to_use': topics.get('how_to_use', []),
        'parts': [{'title': p, 'chapters': cs} for p, cs in PARTS],
        'tools': topics.get('tools', {}),
        'chapters': chapters,
        'preface': f'{HUB}ai/md/preface.md',
        'apps': apps,
        'data': {'catalog': f'{HUB}ai/data.json', 'files': n_data, 'repository': 'https://github.com/quarcs-lab/macro102-site/tree/main/data'},
        'not_included': 'The text, scans, transcriptions, audio and translations of Jones (2024), Macroeconomics: copyrighted, not ours to share.',
    }
    (out / 'book.json').write_text(json.dumps(book_json, ensure_ascii=False, indent=1))
    (out / 'chunks.json').write_text(json.dumps(all_chunks, ensure_ascii=False))
    (out / 'concepts.json').write_text(json.dumps(concepts, ensure_ascii=False, indent=1))
    # llms-full.txt and llms.txt
    intro = llms_intro(book_json)
    (R / 'llms-full.txt').write_text(intro + ''.join(full))
    (R / 'llms.txt').write_text(llms_map(book_json, intro))
    # the knowledge pack
    zp = out / 'macro102-knowledge-pack.zip'
    with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('README.md', intro + '\nOne file per chapter and appendix (<id>.md), and its materials: quiz (-quiz), podcast '
                   'transcript (-podcast, -podcast-ja), lecture slides (-slides), every code cell (-code), the notebook edition with '
                   'saved outputs (-notebook; its chart images are online at ' + HUB + 'ai/img/), mind-map outline (-mindmap), class '
                   'activities (-activities) and Japanese lesson (-lesson-ja). Also preface.md and the app pages (apps-*).\n')
        for f in sorted((out / 'md').glob('*.md')):
            z.write(f, f.name)
    files = sorted([p for p in out.rglob('*') if p.is_file() and p.name != 'catalog.json'])
    files += [R / 'llms.txt', R / 'llms-full.txt']
    catalog = {'version': date.today().isoformat(), 'base': HUB,
               'files': [{'path': str(p.relative_to(R)), 'bytes': p.stat().st_size, 'sha256': sha(p)} for p in files]}
    (out / 'catalog.json').write_text(json.dumps(catalog, indent=1))
    n_md = len(list((out / 'md').glob('*.md')))
    print(f'ai/: {len(chapters)} chapters, {n_md} Markdown files, {len(all_chunks)} chunks, {len(concepts)} concepts; '
          f'llms-full.txt {round((R / "llms-full.txt").stat().st_size / 1e6, 1)} MB; pack {round(zp.stat().st_size / 1e6, 1)} MB')


def llms_intro(b: dict) -> str:
    rules = '\n'.join(f'- {r}' for r in b['how_to_use'])
    return (f'# {b["title"]}\n\n> {b["subtitle"]}, by {b["author"]}. Twenty-one chapters and eleven appendices that take '
            'intermediate macroeconomics from data to stylized facts to models, with live data, interactive figures and '
            f'runnable Python in Google Colab. It follows the structure of {b["follows"]}. Website: {b["url"]}. '
            f'Licence: {b["license"]}.\n\nHow an AI assistant should use this book:\n\n{rules}\n')


def llms_map(b: dict, intro: str) -> str:
    out = [intro, '## Start here', '',
           f'- [For AI](https://quarcs-lab.github.io/macro102-hub/for-ai.html): the MCP server, the knowledge pack and example prompts',
           f'- [The whole book in one file]({HUB}llms-full.txt): every chapter and appendix as Markdown',
           f'- [Book index (JSON)]({HUB}ai/book.json): chapters, learning goals, sections with links, Key results, '
           'check questions, notation, figures, data sources, resources',
           f'- [Concept index (JSON)]({HUB}ai/concepts.json): every term the book defines, with where',
           f'- [Knowledge pack (zip)]({HUB}ai/macro102-knowledge-pack.zip): all Markdown files, for NotebookLM, ChatGPT, Claude or Gemini projects',
           f'- [Preface]({HUB}ai/md/preface.md): why the book exists, how it works, the resources for learning',
           f'- [Data catalogue (JSON)]({HUB}ai/data.json): every data file of the book with its columns, rows and raw URL',
           '- Learning materials on the companion site: '
           + ', '.join(f'[{k}]({v})' for k, v in b['tools'].get('learning_materials', {}).items()),
           '- Snapshot and data pages: ' + ', '.join(f'[{k}]({v["markdown"]})' for k, v in b.get('apps', {}).items()),
           '- Not included: the text, scans, transcriptions, audio and translations of Jones (2024), which are not ours to share.',
           '']
    for part in b['parts']:
        out += [f'## {part["title"]}', '']
        for cid in part['chapters']:
            ch = next(c for c in b['chapters'] if c['id'] == cid)
            q = f' {ch["question"]}' if ch.get('question') else ''
            extra = []
            if ch.get('quiz'):
                extra.append(f'[quiz]({ch["quiz"]["markdown"]})')
            if ch.get('podcast'):
                extra.append(f'[podcast transcript]({ch["podcast"]["markdown"]})')
            if ch.get('slides'):
                extra.append(f'[slides]({ch["slides"]["markdown"]})')
            mats = ', '.join(f'[{k}]({v})' for k, v in ch.get('materials', {}).items() if v != ch['markdown'])
            video = ch['resources'].get('Video Overview')
            out.append(f'- [{ch["title"]}]({ch["markdown"]}):{q} Web page: {ch["url"]}' + (f'. Video overview: {video}' if video else '')
                       + (f'. Also: {mats}' if mats else ''))
        out.append('')
    return '\n'.join(out)


if __name__ == '__main__':
    main()
