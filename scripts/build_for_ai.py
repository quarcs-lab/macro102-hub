# The For AI page (for-ai.html). Run by build_site.py (exec, in its namespace: page, intro, esc, BOOK, HUB, R, json).
# It reads ai/book.json and ai/catalog.json (scripts/build_ai.py) and mcp-dist/tools.json (the MCP server describes
# itself), so the page cannot drift from the files or the server. English only, like the other non-home pages.
AI_BOOK = json.loads((R / 'ai/book.json').read_text())
AI_CAT = json.loads((R / 'ai/catalog.json').read_text())
TOOLS = json.loads((R / 'mcp-dist/tools.json').read_text())
WHEEL = f'macro102_mcp-{TOOLS["version"]}-py3-none-any.whl'
WHEEL_URL = f'{HUB}mcp/{WHEEL}'
assert (R / 'mcp-dist' / WHEEL).is_file(), f'mcp-dist/{WHEEL} is missing: build the wheel (mcp/README.md)'
n_tools = sum(len(g['tools']) for g in TOOLS['groups'])
size = {f['path']: f['bytes'] for f in AI_CAT['files']}
mb = lambda p: f'{size[p] / 1e6:.1f} MB'


def code_block(label, text, note=''):
    return (f'<div class="ai-code"><div class="ai-code-head"><span>{esc(label)}</span>{f"<small>{esc(note)}</small>" if note else ""}'
            f'<button type="button" class="ai-copy" data-copy="{esc(text)}">Copy</button></div><pre><code>{esc(text)}</code></pre></div>')


def section(sid, n, kicker, title, lead, inner):
    return (f'<section class="ai-section shell" id="{sid}" aria-labelledby="{sid}-title"><p class="eyebrow">{n} · {kicker}</p>'
            f'<h2 id="{sid}-title">{title}</h2><p class="ai-lead">{lead}</p>{inner}</section>')


REMOTE = 'https://macro102-mcp.vercel.app/mcp'
claude_code = f'claude mcp add macro102 -- uvx --from {WHEEL_URL} macro102-mcp'
desktop = json.dumps({'mcpServers': {'macro102': {'command': 'uvx', 'args': ['--from', WHEEL_URL, 'macro102-mcp']}}}, indent=2)
vscode = json.dumps({'servers': {'macro102': {'type': 'stdio', 'command': 'uvx', 'args': ['--from', WHEEL_URL, 'macro102-mcp']}}}, indent=2)
custom = ('You are a study partner for the book "Data Science and Macroeconomic Models: An AI-powered Python companion to '
          'intermediate macroeconomics" by Carlos Mendez (https://quarcs-lab.github.io/macro102-site/). Its text is in the '
          f'attached knowledge files (or at {HUB}llms-full.txt).\n\n'
          + '\n'.join(f'- {r}' for r in AI_BOOK['how_to_use'])
          + f'\n- {AI_BOOK["islandia"]}')

prompts = [
    ('Students', 'Learning a chapter, preparing for an exam, or checking your understanding.', [
        ('Explain with the book', 'mcp', 'Using the macro102 book, explain why a higher investment rate raises income per person only for a while. Start from the Solow model and Islandia, then show the key equation, then give me one check question.'),
        ('Study session', 'mcp', 'Run a study session on Chapter 12 (monetary policy): one idea at a time, ask me a Check-your-understanding question after each, and link each section you use.'),
        ('Quiz me', 'mcp', 'Quiz me with 5 Practice questions from the Chapter 13 quiz, one at a time. Give the feedback after each answer and tell me what to reread.'),
        ('Plan my reading', 'mcp', 'I want to understand the AS/AD model. Which chapters should I read first, in what order, and which math from Appendix C do I need?'),
        ('Without the server', 'web', 'Read https://quarcs-lab.github.io/macro102-hub/llms.txt and the chapter it links on the Phillips curve. Explain Okun\'s law in the book\'s notation and give me two practice questions.'),
    ]),
    ('Readers of the news', 'Using the book as a filter for what you read.', [
        ('File today\'s news', 'mcp', 'Search the web for this week\'s central bank decision in Japan. Then file each finding under the book\'s models (map_outside_info) and tell me what the IS/MP and AS/AD models predict next. Label what is from the book and what is from the web.'),
        ('Brief on a topic', 'mcp', 'Write a one-page brief on tariffs and the trade deficit, organised by the book\'s chapters and models, not by source. Use recent data from the web, with sources and dates, and list what the book\'s models leave out.'),
        ('Check a claim', 'mcp', 'Someone says "printing money always causes inflation". What does the book say (quantity theory, Chapter 8), where does the claim hold, and where do recent data (2020–2024) complicate it?'),
    ]),
    ('Instructors', 'Preparing classes, problems and discussions.', [
        ('A lesson from the news', 'mcp', 'Build a 20-minute class activity that uses a recent news story about government debt to teach the debt-to-GDP dynamics of Chapter 18. Use the chapter\'s Key results and one of its practice problems, and add three discussion questions.'),
        ('Map a course', 'mcp', 'Map a 10-week short-run macroeconomics module onto the book: chapters, Key results, figures with Model Apps, quizzes and podcasts for each week.'),
        ('New problems', 'mcp', 'Write two new data-based problems for Chapter 5 in the style of the book\'s practice problems, using its Penn World Table files (get_data), with hints and solutions.'),
    ]),
]

steps = [('1', 'Ask', 'A question in your own words, or a news story, a chart or a paper you want to understand.'),
         ('2', 'Frame', 'The server finds the chapters, models, Key results, notation and sections of the book that fit, and the chapters to read first.'),
         ('3', 'Fill', 'Your assistant adds outside information (web search, new data) and files each piece under a model and a variable, labelled as outside the book.'),
         ('4', 'Check', 'It ends with a Check-your-understanding question, a practice problem or the quiz, and links to the figures, slides and podcast.')]

body = intro('FOR AI · MCP SERVER · LLMS.TXT · KNOWLEDGE PACK',
             'The book as a<br><span>learning filter</span> for AI.',
             'Connect your AI assistant to the book. It answers your macroeconomics questions through the book’s chapters, '
             'models and notation first, and then fits news, web results and new data into that frame, so new information '
             'lands in a structure you already know.')
body += ('<div class="shell ai-quick"><a class="button primary" href="#mcp">Connect the MCP server <span aria-hidden="true">↓</span></a>'
         '<a class="button secondary" href="#chat">Use it in any chat AI <span aria-hidden="true">↓</span></a>'
         f'<a class="text-link" href="llms.txt">llms.txt</a><a class="text-link" href="llms-full.txt">llms-full.txt</a>'
         f'<a class="text-link" href="ai/macro102-knowledge-pack.zip">Knowledge pack (zip)</a></div>')
body += section('filter', '01', 'HOW IT WORKS', 'Book first, the world second.',
                'The book gives every answer a frame: a model, its equations, its running example Islandia, and the data behind '
                'its figures. Outside information is then sorted into that frame instead of piling up beside it.',
                '<ol class="ai-steps">' + ''.join(f'<li><span class="ai-step-n">{n}</span><h3>{t}</h3><p>{d}</p></li>' for n, t, d in steps) + '</ol>'
                + '<div class="ai-layers"><p class="eyebrow">EVERY ANSWER IN THREE LABELLED LAYERS</p><div><strong>What the book says</strong><span>the model, notation and Islandia, with links to the sections</span></div>'
                  '<div><strong>What is new or outside</strong><span>news, web results and data, each with its source and date</span></div>'
                  '<div><strong>How they fit</strong><span>where the outside facts confirm, update or challenge the model</span></div></div>')
groups = ''.join(f'<div class="ai-card"><p class="eyebrow">{esc(g["group"])}</p><dl>' + ''.join(
    f'<dt><code>{esc(t["name"])}</code><span>({esc(", ".join(k if k in t["required"] else k + "?" for k in t["parameters"]))})</span></dt><dd>{esc(t["description"].split(". ")[0].rstrip(".") + ".")}</dd>'
    for t in g['tools']) + '</dl></div>' for g in TOOLS['groups'])
body += section('mcp', '02', 'THE MCP SERVER', 'Connect your assistant.',
                f'A <a href="https://modelcontextprotocol.io">Model Context Protocol</a> server that gives '
                f'an AI assistant {n_tools} read-only tools over the whole book and all its materials: text, code, outputs, data, quizzes, slides, podcasts and lessons. Use it two ways: online, with nothing to install (any device, also the phone), or on your own computer. '
                f'Locally it needs <a href="https://docs.astral.sh/uv/">uv</a>; on first use it downloads the book’s AI files from this site (about {mb("ai/chunks.json")} for the search index), checks '
                'each against its published SHA-256, and caches it in <code>~/.cache/macro102/</code>. It sends nothing anywhere else.',
                '<h3 class="ai-h3">Online <small>nothing to install: the web, the desktop apps and the phone</small></h3>'
                + code_block('The server address', REMOTE, 'streamable HTTP, read-only, no login')
                + '<ul class="ai-note"><li><strong>Claude</strong> (claude.ai, Desktop, phone): Settings → Connectors → '
                  '<em>Add custom connector</em>, name it macro102 and paste the address. Connectors added on the web also appear '
                  'in the phone app.</li><li><strong>ChatGPT</strong>: Settings → Apps &amp; Connectors → Advanced → turn on '
                  '<em>Developer mode</em>, then <em>Create</em> a connector with the address, no authentication.</li>'
                  '<li><strong>Claude Code</strong>: <code>claude mcp add --transport http macro102 ' + REMOTE + '</code></li>'
                  '<li>Any other client that takes an MCP URL. The first question after a quiet spell can take a few seconds.</li></ul>'
                + '<h3 class="ai-h3">On your computer <small>faster, works offline once cached</small></h3>'
                + code_block('Claude Code', claude_code, 'one command in a terminal')
                + code_block('Claude Desktop, Cursor and other clients', desktop, 'claude_desktop_config.json · .cursor/mcp.json')
                + code_block('VS Code', vscode, '.vscode/mcp.json')
                + '<p class="ai-note">Then ask, for example: <em>“Use macro102 to explain why the Fed raised rates in 2022.”</em> '
                  'Your assistant calls <code>frame_question</code> first and answers through the book. Where an assistant takes no '
                  'MCP connector (Gemini, NotebookLM), use <a href="#chat">llms.txt or the knowledge pack</a>.</p>'
                + f'<h3 class="ai-h3">The tools <small>read from the server itself, version {esc(TOOLS["version"])}</small></h3><div class="ai-grid">{groups}</div>'
                + '<p class="ai-note">Prompts (ready-made workflows in clients that show them): '
                + ', '.join(f'<code>{esc(p["name"])}</code> ({esc(p["description"].rstrip("."))})' for p in TOOLS['prompts'])
                + '. Resources: ' + ', '.join(f'<code>{esc(r["uri"])}</code>' for r in TOOLS['resources']) + '.</p>'
                + f'<p class="ai-note">Source code, tests and changelog: <a href="https://github.com/quarcs-lab/macro102-hub/tree/main/mcp">github.com/quarcs-lab/macro102-hub/mcp</a> · the wheel: <a href="{WHEEL_URL}">{WHEEL}</a></p>')
files = [('llms.txt', 'A short map of the book for AI (llmstxt.org format): how to use it, every chapter with its question and links.'),
         ('llms-full.txt', f'The whole book in one file ({mb("llms-full.txt")}): every chapter and appendix as Markdown.'),
         ('ai/macro102-knowledge-pack.zip', f'All Markdown files in one zip ({mb("ai/macro102-knowledge-pack.zip")}): chapters, quizzes, podcast transcripts and slides, to upload as project knowledge.')]
body += section('chat', '03', 'NO INSTALL', 'Use it in any chat AI.',
                'Paste a link or upload the files in ChatGPT, Claude, Gemini or NotebookLM. Add the instructions below to a '
                'ChatGPT Project, a Claude Project or a Gemini Gem, so that every answer uses the book as its frame.',
                '<ul class="ai-files">' + ''.join(f'<li><a href="{f}">{HUB}{f}</a><span>{esc(d)}</span><button type="button" class="ai-copy" data-copy="{HUB}{f}">Copy link</button></li>' for f, d in files) + '</ul>'
                + code_block('Custom instructions for a project or a Gem', custom, 'paste, then upload the knowledge pack')
                + '<p class="ai-note"><strong>NotebookLM:</strong> unzip the knowledge pack and add the chapters you study as sources; ask it to answer “through the book’s models, then with outside information labelled as such”.</p>')
pr = ''
for aud, lead, items in prompts:
    pr += f'<h3 class="ai-h3">{esc(aud)} <small>{esc(lead)}</small></h3><div class="ai-prompts">'
    for t, need, text in items:
        tag = '<span class="ai-tag">MCP</span>' if need == 'mcp' else '<span class="ai-tag web">any AI</span>'
        pr += f'<div class="ai-prompt"><div><strong>{esc(t)}</strong>{tag}<button type="button" class="ai-copy" data-copy="{esc(text)}">Copy</button></div><p>{esc(text)}</p></div>'
    pr += '</div>'
body += section('prompts', '04', 'EXAMPLE PROMPTS', 'Start with one of these.',
                'Those marked MCP need the server; the others work in any assistant that can read a web page.', pr)
SHORT = {'chapter text': 'text', 'quiz': 'quiz', 'podcast transcript': 'podcast', 'lecture slides': 'slides', 'code': 'code',
         'notebook edition (saved outputs and charts)': 'notebook', 'mind map outline': 'mind map',
         'class activities (AhaSlides)': 'activities', 'podcast transcript (Japanese)': 'podcast (ja)',
         'Japanese lesson (N1 study page)': 'lesson (ja)'}
ORDER = list(SHORT)
rows = ''.join(
    f'<tr><td><a href="{c["url"]}">{esc(c["title"])}</a></td><td>' + ' · '.join(
        f'<a href="{c["materials"][k].replace(HUB, "")}">{SHORT[k]}</a>' for k in ORDER if k in c.get('materials', {})) + '</td></tr>'
    for c in AI_BOOK['chapters'])
idx = [('ai/book.json', 'The structured index: parts, chapters, learning goals, the big idea, sections with links, Key results, check questions, notation, figures, data sources, resources and the topic map.'),
       ('ai/chunks.json', 'The search corpus: every section of the book, its practice problems and podcast transcripts, with links.'),
       ('ai/concepts.json', 'Every term the book defines, and where.'),
       ('ai/data.json', f'Every data file of the book ({AI_BOOK["data"]["files"]} files): columns, rows and download link.'),
       ('ai/md/preface.md', 'The Preface.'),
       ('ai/catalog.json', 'Every file with its size and SHA-256.')]
body += section('index', '05', 'MACHINE-READABLE', 'Every file, open to any tool.',
                f'Static files on this site: plain GET requests, no key. Rebuilt from the book on {esc(AI_BOOK["built"])}. '
                'Everything of the book’s own is here: the text, every line of code, the saved outputs and charts, the data, '
                'mind maps, quizzes, class activities, slides, and the podcasts and lessons in English and Japanese. Not '
                'included: the text, scans, transcriptions, audio and translations of Jones (2024), which are not ours to share. '
                'The Exam set of each quiz is published without its key on purpose.',
                '<ul class="ai-files">' + ''.join(f'<li><a href="{f}">{f}</a><span>{esc(d)}</span></li>' for f, d in idx) + '</ul>'
                + f'<div class="ai-table"><table><thead><tr><th>Chapter or appendix</th><th>Everything of the chapter, as Markdown</th></tr></thead><tbody>{rows}</tbody></table></div>')
cite = ('Mendez, C. (2026). Data Science and Macroeconomic Models: An AI-powered Python companion to intermediate '
        'macroeconomics. https://quarcs-lab.github.io/macro102-site/')
body += section('cite', '06', 'CITE AND REUSE', 'Credit the book.',
                'The book, its code and these files are CC BY-NC 4.0: free to use, share and adapt for non-commercial purposes, '
                'with credit. An AI answer that uses the book should link the sections it used. The book follows the structure '
                'of Jones, <em>Macroeconomics</em>, 6th edition (2024); it is original text, not affiliated with the textbook, and '
                'these files contain no textbook text.',
                code_block('Citation', cite))
page('for-ai.html', 'For AI', 'Use the book Data Science and Macroeconomic Models with AI: a local MCP server that makes the book a learning filter, llms.txt, a knowledge pack and example prompts.',
     '<div class="ai-page">' + body + '</div>')
