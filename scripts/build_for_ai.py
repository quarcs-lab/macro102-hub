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

steps = [('Ask', 'Your question in your own words, or a news story, a chart or a paper you want to understand.'),
         ('Frame', 'The book finds the chapters, models, key results and notation that fit, and what to read first.'),
         ('Fill', 'Your assistant adds outside evidence (web search, new data) and files each piece under a model, labelled as outside the book.'),
         ('Check', 'It closes with a check question, a practice problem or a quiz, and links to figures, slides and podcasts.')]


def img(name, alt, cls='', w=None, h=None, eager=False):
    size = f' width="{w}" height="{h}"' if w else ''
    return (f'<img class="{cls}" src="assets/ai/{name}.webp" alt="{esc(alt)}"{size} '
            f'{"fetchpriority=" + chr(34) + "high" + chr(34) if eager else "loading=" + chr(34) + "lazy" + chr(34)} decoding="async">')


def webp_size(path):
    """Width and height of a WebP file from its header (CI has only the standard library)."""
    b = path.read_bytes()[:40]
    kind = b[12:16]
    if kind == b'VP8X':
        return 1 + int.from_bytes(b[24:27], 'little'), 1 + int.from_bytes(b[27:30], 'little')
    if kind == b'VP8L':
        v = int.from_bytes(b[21:25], 'little')
        return 1 + (v & 0x3FFF), 1 + ((v >> 14) & 0x3FFF)
    return int.from_bytes(b[26:28], 'little') & 0x3FFF, int.from_bytes(b[28:30], 'little') & 0x3FFF


def shot(name, alt, caption, tall=False):
    """A real screenshot, if it has been taken (assets/ai/shots/<name>.webp)."""
    f = R / 'assets/ai/shots' / f'{name}.webp'
    if not f.is_file():
        return ''
    w, h = webp_size(f)
    return (f'<figure class="ai-shot{" tall" if tall else ""}"><div class="ai-shot-frame"><img src="assets/ai/shots/{name}.webp" alt="{esc(alt)}" '
            f'width="{w}" height="{h}" loading="lazy" decoding="async"></div><figcaption>{caption}</figcaption></figure>')


def details(title, sub, inner, did):
    return (f'<details class="ai-details" id="{did}"><summary><span><strong>{title}</strong><small>{sub}</small></span>'
            f'<span class="ai-chev" aria-hidden="true"></span></summary><div class="ai-details-body">{inner}</div></details>')


# ------------------------------------------------------------------------------------------------ hero
body = ('<section class="ai-hero"><div class="shell ai-hero-grid"><div class="ai-hero-copy">'
        '<p class="eyebrow">For AI · MCP connector · llms.txt · knowledge pack</p>'
        '<h1>Ask any AI.<br><span>Learn through the book.</span></h1>'
        '<p class="ai-hero-lead">Connect ChatGPT, Claude or any AI assistant to <em>Data Science and Macroeconomic Models</em>. '
        'Your questions are answered through the book’s chapters, models and data first, and news and web results are '
        'then sorted into that frame, so everything new lands in a structure you already know.</p>'
        '<div class="ai-hero-actions"><a class="button primary" href="#online">Connect in one minute <span aria-hidden="true">→</span></a>'
        '<a class="button ai-ghost" href="#how">See how it works</a>'
        '<a class="button ai-ghost ai-free" href="#muse"><span class="ai-free-tag">Free</span> with Meta Muse</a></div>'
        f'<ul class="ai-hero-facts"><li><b>{n_tools}</b> tools</li><li><b>{len(AI_BOOK["chapters"])}</b> chapters and appendices</li>'
        f'<li><b>{AI_BOOK["data"]["files"]}</b> data files</li><li><b>0</b> sign-ups</li></ul></div>'
        '<div class="ai-hero-art">' + img('hero', 'An open book with a glowing lens rising from it: scattered news, charts and data flow '
                                         'in on the left and come out sorted into neat rows of cards on the right.', w=1600, h=900, eager=True)
        + '</div></div></section>')

# ------------------------------------------------------------------------------------------------ route chooser
routes = [('student', 'I am a student', 'Ask questions, get explanations in the book’s notation, quiz yourself.',
           'No paid plan? Connect for free with Meta Muse', '#muse'),
          ('instructor', 'I teach', 'Turn news into class activities, map a course, write new problems from the book’s data.',
           'Start with the instructor prompts', '#prompts'),
          ('developer', 'I build things', 'Plain files, an open index and an MCP server you can run, test or extend.',
           'Go to the developer details', '#developers')]
body += ('<section class="shell ai-routes" aria-label="Choose your route">' + ''.join(
    f'<a class="ai-route" href="{href}">{img("icon-" + k, "", "ai-route-icon", 240, 240)}<span class="ai-route-text">'
    f'<strong>{t}</strong><span>{d}</span><em>{cta} <span aria-hidden="true">→</span></em></span></a>'
    for k, t, d, cta, href in routes) + '</section>')

# ------------------------------------------------------------------------------------------------ how it works
body += section('how', '01', 'HOW IT WORKS', 'Book first, the world second.',
                'The book gives every answer a frame: a model, its equations, the running example of Islandia and the data behind '
                'its figures. Outside information is then filed into that frame instead of piling up beside it.',
                '<figure class="ai-flow">' + img('workflow', 'Four connected islands: a student asking a question at a desk, an open book '
                                                 'selecting the right chapter, a globe and newspapers filed into a drawer, and a '
                                                 'checklist with a shield.', w=1600, h=508)
                + '<ol class="ai-flow-steps">' + ''.join(f'<li><span class="ai-step-n">{i}</span><h3>{t}</h3><p>{d}</p></li>'
                                                         for i, (t, d) in enumerate(steps, 1)) + '</ol></figure>'
                + '<div class="ai-answer"><div class="ai-answer-copy"><p class="eyebrow">Every answer in three labelled layers</p>'
                  '<h3>“Will AI raise productivity growth?”</h3>'
                  '<div class="ai-layer l1"><strong>1 · What the book says</strong><span>The Romer model of Chapter 6: ideas drive '
                  'long-run growth, so AI that helps research lifts the level of income for good and growth for a while.</span></div>'
                  '<div class="ai-layer l2"><strong>2 · What is new or outside</strong><span>Recent studies and surveys, each with '
                  'its source and date: gains so far are real at the firm level and small in aggregate productivity.</span></div>'
                  '<div class="ai-layer l3"><strong>3 · How they fit</strong><span>The evidence matches the model’s timing; a lasting '
                  'rise in growth would need AI to scale up the production of ideas itself.</span></div></div>'
                + shot('claude-answer', 'A real answer in claude.ai using the macro102 connector to the question “Will AI raise '
                       'productivity growth?”: the book’s answer from the Romer model of Chapter 6, outside evidence from 2026 with '
                       'sources, and how they fit.', 'A real answer in claude.ai with the connector on. Scroll inside the frame to read it all.', tall=True)
                + shot('claude-code-answer', 'Claude Code answering the same question with the online macro102 server: what the book says '
                       '(Romer model, Chapter 6), what outside sources say (2025–26) and how they fit, with sources.',
                       'The same question in Claude Code, connected to the online server: its real output, redrawn from the terminal text.', tall=True)
                + '</div>')

# ------------------------------------------------------------------------------------------------ ways in
ways = [('online', 'Online connector', 'Recommended · nothing to install', 'Claude (web, desktop, phone), ChatGPT, Claude Code and any client that takes an MCP address.', '#online'),
        ('local', 'On your computer', 'Fast · works offline once cached', 'Run the same server locally in Claude Code, Claude Desktop, Cursor or VS Code.', '#local'),
        ('chat', 'Any chat AI', 'No connector needed', 'Point Gemini, NotebookLM or any assistant to llms.txt and the book-first instructions.', '#chat'),
        ('pack', 'Knowledge pack', f'One zip · {mb("ai/macro102-knowledge-pack.zip")}', 'Upload everything to a Claude or ChatGPT Project, a Gemini Gem or NotebookLM.', '#chat')]
cards = ''.join(f'<a class="ai-way" href="{href}">{img("icon-" + k, "", "ai-way-icon", 240, 240)}<span class="ai-way-tag">{tag}</span>'
                f'<strong>{t}</strong><span>{d}</span></a>' for k, t, tag, d, href in ways)
online = ('<div class="ai-online" id="online"><div class="ai-online-copy"><p class="eyebrow">Online connector · recommended</p>'
          '<h3>Paste one address. That is all.</h3>'
          + code_block('The server address', REMOTE, 'read-only · no login · free')
          + '<ol class="ai-howto">'
            '<li><strong>Claude</strong> (claude.ai, desktop app, phone): <em>Settings → Connectors → Add custom connector</em>. '
            'Name it <code>macro102</code>, paste the address and add it. It then appears in the phone app too.</li>'
            '<li><strong>ChatGPT</strong>: <em>Settings → Apps &amp; Connectors → Advanced</em>, turn on <em>Developer mode</em>, '
            'then <em>Create</em> a connector with the address and no authentication.</li>'
            f'<li><strong>Claude Code</strong>: <code>claude mcp add --transport http macro102 {REMOTE}</code></li>'
            '<li>Then ask: <em>“Using macro102, will AI raise productivity growth?”</em> The first question after a quiet spell '
            'can take a few seconds.</li></ol></div>'
          + shot('claude-connector', 'The connectors menu of a claude.ai chat, with the macro102-mcp connector switched on.',
                 'Once added, the connector appears in every chat: <em>+ → Plugins → Connectors</em>. Leave it switched on.')
          + '</div>')
local = details('On your computer', f'Install with uv · the same {n_tools} tools, cached in ~/.cache/macro102',
                '<p class="ai-note">It needs <a href="https://docs.astral.sh/uv/">uv</a>. On first use it downloads the book’s AI files '
                f'from this site (about {mb("ai/chunks.json")} for the search index), checks each against its published SHA-256, '
                'and caches them. It sends nothing anywhere else.</p>'
                + code_block('Claude Code', claude_code, 'one command in a terminal')
                + code_block('Claude Desktop, Cursor and other clients', desktop, 'claude_desktop_config.json · .cursor/mcp.json')
                + code_block('VS Code', vscode, '.vscode/mcp.json'), 'local')
files = [('llms.txt', 'A short map of the book for AI: how to use it, every chapter with its question and links.'),
         ('llms-full.txt', f'The whole book in one file ({mb("llms-full.txt")}), as Markdown.'),
         ('ai/macro102-knowledge-pack.zip', f'Every Markdown file in one zip ({mb("ai/macro102-knowledge-pack.zip")}): chapters, code, outputs, quizzes, podcasts, slides.')]
chat = ('<div class="ai-chat" id="chat"><div><p class="eyebrow">Any chat AI · knowledge pack</p><h3>No connector? Give it the book.</h3>'
        '<p class="ai-note">Paste a link or upload the pack in ChatGPT, Claude, Gemini or NotebookLM. Add the instructions to a '
        'Project or a Gem so that every answer uses the book as its frame.</p>'
        '<ul class="ai-files">' + ''.join(f'<li><a href="{f}">{f}</a><span>{esc(d)}</span><button type="button" class="ai-copy" data-copy="{HUB}{f}">Copy link</button></li>' for f, d in files) + '</ul></div>'
        '<div>' + code_block('Book-first instructions for a Project or a Gem', custom, 'paste, then upload the knowledge pack')
        + '<p class="ai-note"><strong>NotebookLM:</strong> unzip the pack, add the chapters you study as sources, and ask it to answer '
          '“through the book’s models, then with outside information labelled as such”.</p></div></div>')
body += section('ways', '02', 'FOUR WAYS IN', 'Pick the way that suits you.',
                'All four reach the same content. The online connector is the easiest: one address, any device, no install.',
                f'<div class="ai-ways">{cards}</div>' + online + local + chat)

# ------------------------------------------------------------------------------------------------ free option: Meta Muse
MUSE_ASK = f'Create a custom connector called macro102 for the remote MCP server at {REMOTE} (public, no sign-in or API key).'
MUSE_Q = ('Will AI raise productivity growth? Answer through the macro102 book: frame it with the book first, '
          'then outside evidence, then how they fit. Keep it short.')
muse = ('<div class="ai-online ai-muse"><div class="ai-online-copy">'
        + img('icon-muse', '', 'ai-muse-icon', 240, 240)
        + '<p class="eyebrow">Meta Muse · free account</p><h3>Ask Muse to connect the book.</h3>'
          '<p class="ai-note">Muse, Meta’s personal AI assistant, is free to use up to a weekly usage limit (we tested on a free account). It has no form for '
          'connectors you add yourself: you ask for one in a chat, and Muse sets it up.</p>'
          '<ol class="ai-howto">'
          '<li><strong>Open Muse</strong> at <a href="https://muse.ai/">muse.ai</a> (or the Muse app) and sign in with a '
          'Meta account. A <em>side chat</em> keeps the setup apart from your main chat.</li>'
          '<li><strong>Send this request:</strong>' + code_block('Paste into Muse', MUSE_ASK, 'one message') + '</li>'
          '<li><strong>Say OK.</strong> Muse explains what it will set up and waits. When it asks to share information with '
          '<code>macro102-mcp.vercel.app</code>, choose <em>Allow once</em>, or <em>Always allow this site</em> so it '
          'stops asking.</li>'
          '<li><strong>Ask your question.</strong> Muse lists the server’s ' + str(n_tools) + ' read-only tools, tests one, '
          'and from then on uses the book in any chat:' + code_block('Try it', MUSE_Q, 'same question as above') + '</li></ol>'
          '<p class="ai-note"><strong>On your phone:</strong> the connector belongs to your Muse account, so once it is set up '
          'the Muse app uses it too, with no extra step. We tested both: the setup on the web and questions in the phone app.</p>'
          '<p class="ai-note">Meta does not review custom connectors. This one only reads the book: it asks for no login, '
          'stores no key and receives only the questions Muse sends it.</p></div>'
        + shot('muse-connector', 'A Muse side chat: the request to create the macro102 custom connector, and Muse replying '
               'that macro102 is set up and verified, with 22 read-only tools.', 'Muse sets up the connector and checks it '
               'on its own. (The user’s name is blurred.)')
        + '</div><div class="ai-answer ai-muse-answer">'
        + shot('muse-allow', 'Muse asking: Allow Muse to share information with macro102-mcp.vercel.app? with the buttons '
               'Allow once, Always allow this site and Deny.', 'The one permission Muse asks for.')
        + shot('muse-answer', 'Muse answering “Will AI raise productivity growth?” through the macro102 book: the Romer '
               'model of Chapter 6 with its equations first, then outside evidence, then how they fit.',
               'A real Muse answer with the connector: the book first, then the evidence, then how they fit.', tall=True)
        + '</div>')
body += section('muse', '03', 'FREE OPTION', 'Free option: Meta Muse',
                'No paid plan? Muse, Meta’s personal AI assistant, has a generous free account and can use the book’s '
                'online server. Connecting it takes one message.', muse)

# ------------------------------------------------------------------------------------------------ what the AI can read
chs = AI_BOOK['chapters']
have = lambda k: sum(1 for c in chs if k in c.get('materials', {}))
mats = [('📖', 'Chapter text', f'{len(chs)} chapters and appendices, with math and the Islandia example', 'blue'),
        ('🧮', 'Every line of code', f'{have("code")} notebooks, model and chart code', 'lavender'),
        ('📊', 'Outputs and charts', f'{have("notebook edition (saved outputs and charts)")} notebooks with saved results', 'green'),
        ('🗂️', 'Data files', f'{AI_BOOK["data"]["files"]} files with columns and links', 'gold'),
        ('🧠', 'Mind maps', f'{have("mind map outline")} outlines with key numbers', 'blue'),
        ('✅', 'Quizzes and practice', f'{have("quiz")} quizzes plus practice problems', 'green'),
        ('🎙️', 'Podcasts', f'{have("podcast transcript")} English and {have("podcast transcript (Japanese)")} Japanese transcripts', 'lavender'),
        ('🖥️', 'Slides and activities', f'{have("lecture slides")} decks, {have("class activities (AhaSlides)")} interactive class sets', 'gold'),
        ('🗾', 'Japanese lessons', f'{have("Japanese lesson (N1 study page)")} study pages', 'blue')]
body += section('content', '04', 'WHAT YOUR AI CAN READ', 'The whole book, not just the text.',
                'Every material of the book is open to the server and the files, chapter by chapter.',
                '<ul class="ai-mats">' + ''.join(f'<li class="{c}"><span class="ai-mat-ic" aria-hidden="true">{e}</span><strong>{t}</strong><span>{d}</span></li>'
                                                for e, t, d, c in mats) + '</ul>'
                + '<p class="ai-note">The Exam set of each quiz is shared without its answer key, so it stays useful for self-testing.</p>')

# ------------------------------------------------------------------------------------------------ prompts
pr = '<div class="ai-tabs" role="tablist">' + ''.join(
    f'<button type="button" role="tab" class="ai-tab" aria-selected="{"true" if i == 0 else "false"}" aria-controls="pr-{i}" id="tab-{i}">{esc(aud)}</button>'
    for i, (aud, _, _) in enumerate(prompts)) + '</div>'
for i, (aud, lead, items) in enumerate(prompts):
    pr += f'<div class="ai-tabpanel" role="tabpanel" id="pr-{i}" aria-labelledby="tab-{i}"{"" if i == 0 else " hidden"}><p class="ai-note">{esc(lead)}</p><div class="ai-prompts">'
    for t, need, text in items:
        tag = '<span class="ai-tag">connector</span>' if need == 'mcp' else '<span class="ai-tag web">any AI</span>'
        pr += f'<div class="ai-prompt"><div><strong>{esc(t)}</strong>{tag}<button type="button" class="ai-copy" data-copy="{esc(text)}">Copy</button></div><p>{esc(text)}</p></div>'
    pr += '</div></div>'
body += section('prompts', '05', 'EXAMPLE PROMPTS', 'Start with one of these.',
                'Copy a prompt into your assistant. Those marked “connector” use the server; the others work in any assistant that can read a web page.', pr)

# ------------------------------------------------------------------------------------------------ developers
groups = ''.join(f'<div class="ai-card"><p class="eyebrow">{esc(g["group"])}</p><dl>' + ''.join(
    f'<dt><code>{esc(t["name"])}</code><span>({esc(", ".join(k if k in t["required"] else k + "?" for k in t["parameters"]))})</span></dt><dd>{esc(t["description"].split(". ")[0].rstrip(".") + ".")}</dd>'
    for t in g['tools']) + '</dl></div>' for g in TOOLS['groups'])
SHORT = {'chapter text': 'text', 'quiz': 'quiz', 'podcast transcript': 'podcast', 'lecture slides': 'slides', 'code': 'code',
         'notebook edition (saved outputs and charts)': 'notebook', 'mind map outline': 'mind map',
         'class activities (AhaSlides)': 'activities', 'podcast transcript (Japanese)': 'podcast (ja)',
         'Japanese lesson (N1 study page)': 'lesson (ja)'}
ORDER = list(SHORT)
rows = ''.join(
    f'<tr><td><a href="{c["url"]}">{esc(c["title"])}</a></td><td>' + ' · '.join(
        f'<a href="{c["materials"][k].replace(HUB, "")}">{SHORT[k]}</a>' for k in ORDER if k in c.get('materials', {})) + '</td></tr>'
    for c in chs)
idx = [('llms.txt', 'The map of the book for AI (llmstxt.org format).'),
       ('llms-full.txt', 'The whole book in one file.'),
       ('ai/book.json', 'The structured index: parts, chapters, learning goals, sections with links, key results, check questions, notation, figures, data sources, resources and the topic map.'),
       ('ai/chunks.json', 'The search corpus: every section, practice problem and podcast transcript, with links.'),
       ('ai/concepts.json', 'Every term the book defines, and where.'),
       ('ai/data.json', f'Every data file of the book ({AI_BOOK["data"]["files"]} files): columns, rows and download link.'),
       ('ai/md/preface.md', 'The Preface.'),
       ('ai/catalog.json', 'Every file with its size and SHA-256.')]
dev = (details(f'The {n_tools} tools of the server', f'read from the server itself, version {esc(TOOLS["version"])}',
               f'<div class="ai-grid">{groups}</div><p class="ai-note">Prompts: '
               + ', '.join(f'<code>{esc(p["name"])}</code> ({esc(p["description"].rstrip("."))})' for p in TOOLS['prompts'])
               + '. Resources: ' + ', '.join(f'<code>{esc(r["uri"])}</code>' for r in TOOLS['resources']) + '.</p>', 'tools')
       + details('Machine-readable files', f'static files, plain GET, no key · rebuilt {esc(AI_BOOK["built"])}',
                 '<ul class="ai-files">' + ''.join(f'<li><a href="{f}">{f}</a><span>{esc(d)}</span></li>' for f, d in idx) + '</ul>', 'files')
       + details('Every chapter as Markdown', 'text, code, notebook outputs, mind map, quiz, podcasts, slides, activities, lessons',
                 f'<div class="ai-table"><table><thead><tr><th>Chapter or appendix</th><th>Materials</th></tr></thead><tbody>{rows}</tbody></table></div>', 'markdown')
       + details('Source code and hosting', 'open source, tested, CC BY-NC 4.0',
                 '<p class="ai-note">The server (Python, <a href="https://modelcontextprotocol.io">Model Context Protocol</a>) with its '
                 'tests and changelog: <a href="https://github.com/quarcs-lab/macro102-hub/tree/main/mcp">github.com/quarcs-lab/macro102-hub/mcp</a>. '
                 f'The package: <a href="{WHEEL_URL}">{WHEEL}</a>. The online server runs the same package over streamable HTTP '
                 '(stateless, read-only, rate-limited) and rereads the book every hour.</p>', 'source'))
body += section('developers', '06', 'FOR DEVELOPERS', 'Everything, open to any tool.',
                'The details behind the connector: the tools, the files and the code. Open a panel to see it.', dev)

# ------------------------------------------------------------------------------------------------ cite
cite = ('Mendez, C. (2026). Data Science and Macroeconomic Models: An AI-powered Python companion to intermediate '
        'macroeconomics. https://quarcs-lab.github.io/macro102-site/')
body += section('cite', '07', 'CITE AND REUSE', 'Credit the book.',
                'The book, its code and these files are CC BY-NC 4.0: free to use, share and adapt for non-commercial purposes, '
                'with credit. An AI answer that uses the book should link the sections it used.',
                code_block('Citation', cite))
page('for-ai.html', 'For AI', 'Use the book Data Science and Macroeconomic Models with AI: an online MCP connector for Claude and ChatGPT, a local server, llms.txt, a knowledge pack and example prompts.',
     '<div class="ai-page">' + body + '</div>')
