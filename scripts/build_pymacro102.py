# The Python Library page (pymacro102.html): how to use pymacro102, the book's Python library. English only, like the library.
# Run by build_site.py (exec, in its namespace: page, esc, BOOK, HUB, R, byid, editorial, json, re, math).
# data/pymacro102/page.json holds the words and the code, and data/pymacro102/library.json holds what the library answered
# (scripts/refresh_pymacro102.py runs the code). So every number and every graph on the page comes from the library itself.
PM = json.loads((R / 'data/pymacro102/page.json').read_text())
PMLIB = json.loads((R / 'data/pymacro102/library.json').read_text())
PMSITE = 'https://quarcs-lab.github.io/pymacro102/'
PMREPO = 'https://github.com/quarcs-lab/pymacro102'
PMCOLAB = 'https://colab.research.google.com/github/quarcs-lab/pymacro102/blob/main/notebooks/'
PMINSTALL = 'git+' + PMREPO
pm_out = lambda url: f'href="{url}" target="_blank" rel="noopener"'
PM_ARROW = '<span aria-hidden="true">↗</span>'


def pm_color(code):
    """Python with colors for comments, words in quotation marks, and numbers."""
    out = []
    inside = False   # between the triple quotation marks, only comments and numbers have a color
    for line in code.split('\n'):
        text, _, note = line.partition('#')
        text = esc(text, quote=False)
        if '"""' in text: inside = not inside
        elif not inside: text = re.sub(r'"[^"]*"', lambda m: f'<i class="s">{m[0]}</i>', text)
        text = re.sub(r'(?<![\w.">/^(=])(\d+(?:\.\d+)?)(?![\w"])|(?<==)(\d+(?:\.\d+)?)', lambda m: f'<i class="n">{m[0]}</i>', text)
        text = re.sub(r'^(import|from)\b|\b(as)\b(?= pm)', lambda m: f'<i class="k">{m[0]}</i>', text)
        out.append(text + (f'<i class="c">#{esc(note, quote=False)}</i>' if note else ''))
    return '\n'.join(out)


def pm_code(label, code, note=''):
    return (f'<div class="ai-code pm-code"><div class="ai-code-head"><span>{label}</span>{f"<small>{note}</small>" if note else ""}'
            f'<button type="button" class="ai-copy" data-copy="{esc(code)}">Copy</button></div><pre tabindex="0"><code>{pm_color(code)}</code></pre></div>')


def pm_graph(g, what):
    """A live graph: a page that the library saved. The browser loads it only when the reader comes near it."""
    return (f'<div class="pm-sheet"><iframe class="pm-graph" src="{versioned(g["file"])}" title="{esc(what)}" loading="lazy" '
            f'style="height:{g["height"]}px"></iframe></div>')


def pm_section(sid, n, kicker, title, lead, inner):
    return (f'<section class="ai-section shell" id="{sid}" aria-labelledby="{sid}-title"><p class="eyebrow">{n} · {kicker}</p>'
            f'<h2 id="{sid}-title">{title}</h2><p class="ai-lead">{lead}</p>{inner}</section>')


def pm_diagram():
    """The Solow diagram of the opening code, drawn from the numbers of the library."""
    v = {k: float(x) for k, x in PMLIB['start'].items()}
    W, H, x0, y0, top, wide = 560, 330, 44, 286, 1.3, 13
    X = lambda k: x0 + k / wide * (W - x0 - 116); Y = lambda i: y0 - i / top * (y0 - 24)
    invest = lambda k: v['s'] * v['A'] * k ** (1 / 3); wear = lambda k: v['d'] * k
    curve = 'M' + 'L'.join(f'{X(i / 10):.1f} {Y(invest(i / 10)):.1f}' for i in range(0, wide * 10 + 1, 2))
    k, rest = v['k'], v['k*']
    return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="The Solow diagram of Islandia: investment is a curve, depreciation is a straight line, and they cross in the steady state, where capital per person is {PMLIB["start"]["k*"]}.">'
            f'<path class="axis" d="M{x0} 18V{y0}H{W - 104}"/><path class="line wear" pathLength="1" d="M{X(0):.1f} {Y(0):.1f}L{X(wide):.1f} {Y(wear(wide)):.1f}"/><path class="line invest" pathLength="1" d="{curve}"/>'
            f'<path class="rest" d="M{X(rest):.1f} {Y(wear(rest)):.1f}V{y0}"/><path class="gap" d="M{X(k):.1f} {Y(wear(k)):.1f}V{Y(invest(k)):.1f}"/>'
            f'<circle class="now" cx="{X(k):.1f}" cy="{Y(invest(k)):.1f}" r="6"/><circle class="goal" cx="{X(rest):.1f}" cy="{Y(wear(rest)):.1f}" r="6"/>'
            f'<text class="invest" x="{X(wide) + 8:.1f}" y="{Y(invest(wide)) + 5:.1f}">investment</text><text class="wear" x="{X(wide) + 8:.1f}" y="{Y(wear(wide)) + 5:.1f}">depreciation</text>'
            f'<text class="tick" x="{X(rest):.1f}" y="{y0 + 22}" text-anchor="middle">k* = {PMLIB["start"]["k*"]}</text><text class="tick" x="{X(k):.1f}" y="{y0 + 22}" text-anchor="middle">k₀ = {PMLIB["start"]["k"]}</text></svg>')


pm_models = PM['models']; pm_n = len(pm_models)
pm_place = lambda ch: f'Chapter {int(ch[2:])}' if ch.startswith('ch') else f'Appendix {ch[3:]}'
pm_first = pm_models['solow']; pm_notebook = PMCOLAB + pm_first['notebook'] + '.ipynb'   # the page teaches with the Solow model
pm_notebooks = len({m['notebook'] for m in pm_models.values()})
pm_graphs = sum(len(g) for g in [*PMLIB['models'].values(), *PMLIB['studies'].values()])
pm_real = PMLIB['real']
pm_facts = [f for fs in PMLIB['figures']['topics'].values() for f in fs]
one = PMLIB['start']
pm_lessons = [l for g in PMLIB['lessons'] for l in g['lessons']]; pm_easy = pm_lessons[0]   # the first one is for students who are new to Python
pm_lesson = lambda l: PMSITE + 'lessons/' + l['name'] + '.html'

# ---------------------------------------------------------------- hero
body = ('<section class="ai-hero"><div class="shell ai-hero-grid"><div class="ai-hero-copy">'
        '<p class="eyebrow">Python library · pymacro102</p>'
        '<h1>One line of Python.<br><span>A whole economy to explore.</span></h1>'
        '<p class="ai-hero-lead"><em>pymacro102</em> is the Python library of this book. It turns the models of the book into '
        'interactive graphs with a slider for each parameter. You can call a model in one line, type its equations yourself, or give it the data of a real country. It also draws the data figures of the book.</p>'
        f'<div class="ai-hero-actions"><a class="button primary" {pm_out(pm_notebook)}>Open in Colab {PM_ARROW}</a>'
        '<a class="button ai-ghost" href="#models">Find your model <span aria-hidden="true">↓</span></a></div>'
        f'<ul class="ai-hero-facts"><li>Version <b>{PMLIB["version"]}</b></li><li><b>{pm_n}</b> models</li>'
        f'<li><b>{pm_graphs}</b> interactive graphs</li><li>Real data for <b>{pm_real["countries"]}</b> countries</li><li><b>{len(pm_facts)}</b> functions for data figures</li><li><b>{len(pm_lessons)}</b> lessons</li><li><b>{pm_notebooks}</b> chapter notebooks</li><li>Free and open source</li></ul></div>'
        f'<div class="pm-window"><div class="pm-window-bar"><i></i><i></i><i></i><span>Islandia in one line</span></div><pre><code>{pm_color(PM["first"]["code"])}</code></pre>{pm_diagram()}</div>'
        '</div></section>')

# ---------------------------------------------------------------- 01 start
start = ('<div class="pm-two">'
         '<div class="ai-card pm-pick"><p class="eyebrow">Recommended · nothing to install</p><h3>In Google Colab</h3><ol class="ai-howto">'
         f'<li><strong>Open the notebook</strong> of <a {pm_out(pm_notebook)}>{pm_place(pm_first["chapter"])}</a>, or <a href="#models">find another model</a>. You need a Google account to run it.</li>'
         '<li><strong>Run the first cell.</strong> It loads a fixed version of the library, so your graphs keep their numbers.</li>'
         '<li><strong>Go down cell by cell.</strong> Read each question and make a prediction before you run the code.</li></ol>'
         + pm_code('In a notebook of your own', f'%pip install -q {PMINSTALL}\n\nimport pymacro102 as pm', 'first cell')
         + '</div><div class="ai-card"><p class="eyebrow">Jupyter, VS Code, or a script</p><h3>On your own computer</h3><ol class="ai-howto">'
         '<li><strong>Check Python.</strong> You need version 3.11 or newer, and Git.</li>'
         '<li><strong>Install the library</strong> with the command below.</li>'
         '<li><strong>Work in Jupyter or VS Code</strong>, where graphs appear below the cell. In a script, <code>.show()</code> opens a graph in your browser.</li></ol>'
         + pm_code('Terminal', f'pip install {PMINSTALL}') + '</div></div>'
         f'<p class="ai-note pm-new"><strong>New to Python?</strong> Begin with the lesson <a {pm_out(pm_lesson(pm_easy))}>{esc(pm_easy["title"])}</a>. It teaches the five commands that you need. You find <a href="#lessons">all lessons</a> below.</p>')
body += pm_section('start', '01', 'GET STARTED', 'Ready in one minute.', 'Colab is the easiest way, also on a school computer. Everything runs in your browser.', start)

# ---------------------------------------------------------------- 02 first graph
first = (pm_code('Your first graph', PM['first']['code'], 'Chapter 5')
         + f'<p class="pm-ask"><strong>Predict first.</strong> Islandia starts with a capital per person of {one["k"]}. Will it grow forever, or stop somewhere? Then press <b>Play</b>.</p>'
         + pm_graph(PMLIB['first'], 'Live graph: the Solow diagram of Islandia, with sliders')
         + f'<details class="ai-details"><summary><span><strong>What happened?</strong><small>Read this after you press Play</small></span><span class="ai-chev" aria-hidden="true"></span></summary><div class="ai-details-body">'
         f'<p class="ai-note">Capital per person grows while investment is larger than depreciation. It stops at <b>k* = {one["k*"]}</b>, the steady state, where output per person is <b>y* = {one["y*"]}</b>. '
         'Now move <b>s</b>, the investment rate, and press <b>Play</b> again. The steady state moves, but growth still ends there.</p></div></details>'
         + '<ul class="pm-tips"><li><strong>Sliders</strong><span>Move one, or type an exact number beside it.</span></li><li><strong>Play</strong><span>Lets the years pass.</span></li>'
         '<li><strong>Step by step</strong><span>Explains a change one move at a time.</span></li><li><strong>View values</strong><span>Shows the points of the graph as a table.</span></li></ul>')
body += pm_section('first', '02', 'YOUR FIRST GRAPH', 'Draw an economy and let it grow.', 'Islandia is the imaginary island country of the book. This graph is the real output of the code above it, so you can try it here.', first)

# ---------------------------------------------------------------- 03 the two forms
bar = lambda x: f'{x}\u0304'   # the bar over a parameter, as in the book
frac = '<span class="pm-frac"><span>{}</span><span>{}</span></span>'
steps_ = [(f'y<sub>t</sub> = {bar("A")} k<sub>t</sub><sup>1/3</sup>', f'{one["A"]} × {one["k"]}<sup>1/3</sup>', one['y'], 'output per person'),
          (f'Δk<sub>t+1</sub> = {bar("s")} y<sub>t</sub> − {bar("d")} k<sub>t</sub>', f'{one["s"]} × {one["y"]} − {one["d"]} × {one["k"]}', one['Δk'], 'net investment'),
          (f'k* = ({frac.format(bar("s") + " " + bar("A"), bar("d"))})<sup>3/2</sup>', f'({frac.format(one["s"] + " × " + one["A"], one["d"])})<sup>3/2</sup>', one['k*'], 'capital per person in the steady state')]
forms = ('<div class="pm-two pm-forms">'
         '<div class="ai-card"><p class="eyebrow">Simulate</p><h3>One line</h3><p class="ai-note">Use it when you want the result: for a class, an exercise, or a quick question. Each argument is a parameter of the book.</p>'
         + pm_code('One line', PM['simulate']['code'])
         + '<dl class="pm-args"><div><dt>s</dt><dd>investment rate</dd></div><div><dt>d</dt><dd>depreciation rate</dd></div><div><dt>A</dt><dd>productivity</dd></div><div><dt>k0</dt><dd>capital per person in year 0</dd></div><div><dt>n</dt><dd>population growth rate</dd></div></dl></div>'
         '<div class="ai-card"><p class="eyebrow">Learn</p><h3>Type the equations</h3><p class="ai-note">Use it when you want to understand the model. A space means times, ^ is a power, and Δ is a change.</p>'
         + pm_code('Your own equations', PM['learn']['code'], 'words after # say what a letter means') + '</div></div>'
         '<div class="ai-card pm-steps"><h3><code>mine.steps()</code> writes each equation with its numbers</h3><ol>'
         + ''.join(f'<li><span class="pm-eq">{a} <span class="pm-num">= {b} = <b>{c}</b></span></span><span>{d}</span></li>' for a, b, c, d in steps_) + '</ol>'
         f'<p class="ai-note">Both forms give the same numbers and the same graph. <code>mine.check()</code> compares each of your lines with the library: <em>{esc(PMLIB["check"][0])}</em></p></div>')
body += pm_section('forms', '03', 'TWO FORMS', 'Call the model, or build it yourself.', 'Every model comes in both forms. In the code, a parameter has a short name such as <code>s</code>. In a displayed equation, it has the bar of the book.', forms)

# ---------------------------------------------------------------- 04 change a parameter
minus = lambda x: x.replace('-', '−')
def pm_fill(text, c):
    """Put the numbers of the library in the place of {investment}, {now.R}, {before.R}, {2.π} (year 2), and {now.R|abs}."""
    def number(m):
        word, _, how = m[1].partition('|'); when, _, letter = word.partition('.')
        value = c[word] if not letter else (c['years'][when] if when.isdigit() else c[when])[letter]
        return f'<b>{minus(value.lstrip("-") if how == "abs" else value)}</b>'
    return re.sub(r'\{([^{}]+)\}', number, esc(text))
pm_letter = lambda x: f'<i>{"Ỹ" if x == "Y_tilde" else x}</i>'
tabs = '<div class="ai-tabs" role="tablist" aria-label="Choose a change">'
panels = ''
for i, c in enumerate(PM['changes']):
    r = PMLIB['changes'][c['id']]
    tabs += f'<button type="button" role="tab" class="ai-tab" id="tab-{c["id"]}" aria-controls="{c["id"]}" aria-selected="{str(i == 0).lower()}">{c["tab"]}</button>'
    called = c.get('model', 'solow'); place = pm_place(pm_models[called]['chapter'])
    letters = c.get('rows') or [('k*', 'capital per person'), ('y*', 'output per person'), ('c*', 'consumption per person')]
    if 'years' in c:
        about, heads = 'Year by year', ['Year', *(f'{w[0].upper()}{w[1:]}' for _, w in letters)]
        rows = ''.join(f'<tr><th scope="row">{y}</th>' + ''.join(f'<td>{minus(r["years"][str(y)][x])}</td>' for x, _ in letters) + '</tr>' for y in c['years'])
    else:
        about, heads = ('Before and after', ['In this year', 'Before', 'After']) if 'model' in c else ('The steady state before and after', ['In the steady state', 'Before', 'After'])
        rows = ''.join(f'<tr><th scope="row">{pm_letter(x)} {w}</th><td>{minus(r["before"][x])}</td><td><b>{minus(r["now"][x])}</b></td></tr>' for x, w in letters)
    panels += (f'<div class="ai-tabpanel" role="tabpanel" id="{c["id"]}" aria-labelledby="tab-{c["id"]}"{"" if i == 0 else " hidden"}>'
               f'<h3 class="pm-change">{esc(c["title"])}</h3>' + pm_code('Before and after', f'pm.{called}().change({c["change"]}).plot(steps=True)', place)
               + f'<p class="pm-ask"><strong>Predict first.</strong> {esc(c["ask"])} Then press <b>Next</b> below the graph.</p>'
               + pm_graph(r, f'Live graph: {c["title"]}')
               + f'<details class="ai-details"><summary><span><strong>What happened?</strong><small>{about}</small></span><span class="ai-chev" aria-hidden="true"></span></summary><div class="ai-details-body">'
               f'<p class="ai-note">{pm_fill(c["answer"], r)}</p><div class="ai-table pm-table"><table><thead><tr>{"".join(f'<th scope="col">{h}</th>' for h in heads)}</tr></thead><tbody>{rows}</tbody></table></div></div></details></div>')
predict = ('<div class="ai-card pm-predict"><h3>Put your prediction beside the model</h3><p class="ai-note"><code>.predict()</code> asks you to commit to an answer first. Here, the investment rate rises to 60 percent, and a student expects an output per person of 3.</p>'
           + pm_code('Your prediction', PM['predict']['code']) + f'<p class="pm-said">{esc(PMLIB["predict"])}</p></div>')
body += pm_section('change', '04', 'CHANGE ONE THING', 'Trace a change from before to after.',
                   '<code>.change()</code> makes a copy of the economy with one new parameter and keeps the old one in the graph. The first four changes move the Solow model, the next two move the short run, and the last one ends a fixed exchange rate. Choose one, predict, and follow the steps.', tabs + '</div>' + panels + predict)

# ---------------------------------------------------------------- 05 a real country in the model
pm_ticks = lambda x: re.sub(r'`([^`]+)`', r'<code>\1</code>', esc(x, quote=False))
def pm_beside(graphs, found, label, head, place):
    """A row of tabs, each with the code, a question, the live graph, and what the data say."""
    tabs, panels = f'<div class="ai-tabs" role="tablist" aria-label="{label}">', ''
    for i, g in enumerate(graphs):
        r = found[g['id']]
        tabs += f'<button type="button" role="tab" class="ai-tab" id="tab-{g["id"]}" aria-controls="{g["id"]}" aria-selected="{str(i == 0).lower()}">{g["tab"]}</button>'
        panels += (f'<div class="ai-tabpanel" role="tabpanel" id="{g["id"]}" aria-labelledby="tab-{g["id"]}"{"" if i == 0 else " hidden"}>'
                   f'<h3 class="pm-change">{esc(g["title"])}</h3>' + pm_code(head, g['code'], place(g))
                   + f'<p class="pm-ask"><strong>Predict first.</strong> {esc(g["ask"])}</p>' + pm_graph(r, f'Live graph: {g["title"]}')
                   + '<details class="ai-details"><summary><span><strong>What do the data say?</strong><small>Read this after you look at the graph</small></span><span class="ai-chev" aria-hidden="true"></span></summary><div class="ai-details-body">'
                   f'<p class="ai-note">{pm_fill(g["answer"], r["values"])}</p></div></details></div>')
    return tabs + '</div>' + panels
sources = ''.join(f'<tr><th scope="row">{pm_letter(a)} {esc(b)}</th><td>{esc(c)}</td><td>{esc(d)}</td></tr>' for a, b, c, d in pm_real['sources'])
ways = ''.join(f'<tr><td><code>{pm_color(c)}</code></td><td>{esc(w)}</td></tr>' for c, w in PM['real']['ways'])
studies = ''.join(f'<div class="ai-card pm-study"><h4>{esc(s["title"])}</h4><p>{esc(s["words"])}</p><code>{pm_color(s["code"]).replace("(", "(<wbr>")}</code>'
                  f'<p class="pm-study-links"><a {pm_out(PMSITE + "models/" + n + ".html")}>Live graphs {PM_ARROW}</a><a {pm_out(PMCOLAB + "reference/" + n + ".ipynb")}>Open in Colab {PM_ARROW}</a></p></div>' for n, s in PM['studies'].items())
real_ = (pm_code('A real country', PM['real']['code'], 'after import pymacro102 as pm') + pm_beside(PM['real']['graphs'], pm_real['graphs'], 'Choose a country', 'The model beside the data', lambda g: pm_place(pm_models[g['model']]['chapter']))
         + '<div class="ai-card pm-origin"><h3><code>bolivia.sources()</code> says where each number comes from</h3>'
         f'<div class="ai-table"><table><thead><tr><th scope="col">Number</th><th scope="col">Value</th><th scope="col">Where it comes from</th></tr></thead><tbody>{sources}</tbody></table></div>'
         '<p class="ai-note">Only two numbers are measured in Bolivia: the investment rate and the growth of the population. No statistic measures the productivity <b>A</b> of this model, so it keeps the value of the book. The depreciation rate of 5 percent is the one that the book uses for real countries.</p></div>'
         f'<h3 class="pm-change">Choose the country, the years, or your own table</h3><div class="ai-table pm-commands pm-ways"><table><thead><tr><th scope="col">Code</th><th scope="col">What it does</th></tr></thead><tbody>{ways}</tbody></table></div>'
         f'<h3 class="pm-change">Look at the data before you use a model</h3><p class="pm-under">These three functions have no equations. They describe the data of any country.</p><div class="pm-studies">{studies}</div>'
         f'<div class="pm-links pm-under"><a class="button primary" {pm_out(PMSITE + "data.html")}>Real data in the models {PM_ARROW}</a><a class="button ai-ghost" {pm_out(PMSITE + "models-with-data.html")}>Models with real data {PM_ARROW}</a></div>'
         '<p class="ai-note pm-under">The data come from the Penn World Table, the World Bank, the International Monetary Fund, the OECD, and the Bank for International Settlements. The last line of each graph names its source. '
         f'Commercial reuse of the data of the International Monetary Fund needs its permission. <a {pm_out(PMSITE + "data.html#sources")}>Sources and licenses</a> has the details.</p>')
body += pm_section('data', '05', 'REAL DATA', 'Put a real country into the model.',
                   f'Islandia is imaginary. With <code>country=</code>, some numbers of the model come from real data, and all others keep the value of the book. The data for {pm_real["countries"]} countries are inside the library. Choose an example, predict, and look at the model beside the data.', real_)

# ---------------------------------------------------------------- 06 the data figures of the book: two live graphs, the ways to change them, and a finder for all functions
pm_figures = PMLIB['figures']
PMFACTS = PMSITE + 'facts/'
def pm_where(places):
    """The chapters whose figures a function draws: Chapters 1, 3, and 21 · Appendix E."""
    out = []
    for word, words, here in (('Chapter', 'Chapters', [p for p in places if p.isdigit()]), ('Appendix', 'Appendices', [p for p in places if not p.isdigit()])):
        if len(here) == 1: out.append(f'{word} {here[0]}')
        elif here: out.append(f'{words} ' + (' and '.join(here) if len(here) == 2 else ', '.join(here[:-1]) + ', and ' + here[-1]))
    return ' · '.join(out)
def pm_fact(f, topic):
    words = ' '.join([f['name'], f['name'].replace('_', ' '), f['title'], f['question'], topic, *(f'chapter {p}' if p.isdigit() else f'appendix {p}' for p in f['places'])]).lower()
    return (f'<li class="pm-fact" data-words="{esc(words)}"><div><a {pm_out(PMFACTS + f["name"] + ".html")}>{esc(f["title"])}</a><span>{esc(f["question"])}</span></div>'
            f'<div><code>pm.facts.{f["name"].replace("_", "_<wbr>")}()</code><small>{pm_where(f["places"])}</small></div></li>')
topics = ''.join(f'<details class="ai-details pm-topic"><summary><span><strong>{esc(t)} <em data-all="{len(fs)}">{len(fs)} functions</em></strong></span><span class="ai-chev" aria-hidden="true"></span></summary>'
                 f'<div class="ai-details-body"><ul class="pm-facts">{"".join(pm_fact(f, t) for f in fs)}</ul></div></details>' for t, fs in pm_figures['topics'].items())
ways = ''.join(f'<tr><td><code>{pm_color(c)}</code></td><td>{esc(w)}</td></tr>' for c, w in PM['figures']['ways'])
figures_ = (pm_code('Two lines, two figures', PM['figures']['code'], 'after import pymacro102 as pm')
            + pm_beside(PM['figures']['graphs'], pm_figures['graphs'], 'Choose a figure', 'One line', lambda g: g['place'])
            + f'<h3 class="pm-change">Choose countries, years, and the form of the numbers</h3><p class="pm-under">Most functions share the same few words, so you learn them only once.</p><div class="ai-table pm-commands pm-ways"><table><thead><tr><th scope="col">Code</th><th scope="col">What it does</th></tr></thead><tbody>{ways}</tbody></table></div>'
            f'<div class="pm-links pm-under"><a class="button primary" {pm_out(PMFACTS + "gallery.html")}>Gallery of data figures {PM_ARROW}</a><a class="button ai-ghost" {pm_out(PMSITE + "choose-data.html")}>Countries, years, and forms {PM_ARROW}</a></div>'
            f'<h3 class="pm-change" id="find-figure">Find a data figure</h3><p class="pm-under">Each name is the topic of the figure. Search for a word or a chapter, or open a group. A title leads to the page of the function, with its figure and a notebook.</p>'
            f'<div class="pm-finder pm-factfinder" hidden><label>Search the data figures<input type="search" id="pm-fact-search" placeholder="Try debt, wages, or Chapter 8" autocomplete="off"></label><p role="status">{len(pm_facts)} of {len(pm_facts)} functions</p></div>'
            f'<div class="pm-topics">{topics}<p class="pm-nofact" hidden>No data figure has these words. Try a shorter word, such as <b>price</b> or <b>trade</b>.</p></div>'
            '<p class="ai-note pm-under">The last line of each graph names its source. Some owners do not allow a copy of their numbers, or do not say so. The function then reads them from the internet.</p>')
body += pm_section('figures', '06', 'DATA FIGURES', 'Draw the data figures of the book.',
                   f'The library has {len(pm_facts)} functions for data, one for each topic. Without an argument, almost every function draws a figure of the book. With arguments, it draws your countries and your years.', figures_)

# ---------------------------------------------------------------- 07 what is in the library: one closed row for each model, by part of the book
def pm_with_data(name, m):
    """The example with a real country, and the words of the library: which numbers the data set, and what the graph shows."""
    sets, shows = PMLIB['glance'][name]
    sets = f'Numbers from the data: {sets}.' if not sets.startswith('none, ') else f'No number of the model comes from the data, {sets[6:]}.'
    beside = 'data' in PMLIB['models'][name]   # a few models take their numbers from the data and have no graph of the data
    shows = f'The graph shows {shows}.' if beside else re.sub(r'^none\. ', '', shows) + '.'
    return '<h4>With real data</h4>' + pm_code('A real country', m['real'], 'the model beside the data' if beside else 'the model with real numbers') + f'<p class="ai-note">{pm_ticks(shows)} {pm_ticks(sets)}</p>'
def pm_row(name, m):
    ch, place = byid[m['chapter']], pm_place(m['chapter'])
    items = ''.join(f'<li><code>{esc(".plot()" if i == 0 else f".plot({chr(34)}{g}{chr(34)})")}</code><span>{esc(m["graphs"][g])}</span></li>' for i, g in enumerate(PMLIB['models'][name]) if g in m['graphs'])
    real = pm_with_data(name, m) if name in PMLIB['glance'] else ''
    lessons = ''.join(f'<li><a {pm_out(pm_lesson(l))}>{esc(l["title"])}</a></li>' for l in pm_lessons if name in l['models'])
    code = f'pm.{name}({m.get("start", "")}).change({m["change"]}).plot(steps=True)'
    words = ' '.join([name, name.replace('_', ' '), m['title'], m['question'], m['idea'], place, ch['title'], m['words'], *m['graphs'].values()]).lower()
    return (f'<details class="ai-details pm-model" id="model-{name}" data-part="{esc(ch["group"])}" data-words="{esc(words)}"><summary><span class="pm-place">{place}</span>'
            f'<span class="pm-name"><strong>{esc(m["title"])}</strong><small>{esc(m["question"])}</small></span><code>pm.{name}()</code><span class="ai-chev" aria-hidden="true"></span></summary>'
            f'<div class="ai-details-body"><p class="ai-note">{esc(m["idea"])}</p><p class="pm-ask"><strong>Predict first.</strong> {esc(m["ask"])}</p>' + pm_code('Then run this', code, 'one change, step by step')
            + f'<h4>Its graphs</h4><ul class="pm-graphs">{items}</ul>' + real + (f'<h4>Lessons that use it</h4><ul class="pm-uses">{lessons}</ul>' if lessons else '') +
            f'<div class="pm-links"><a class="button primary" {pm_out(PMCOLAB + m["notebook"] + ".ipynb")}>{place} in Colab {PM_ARROW}</a><a class="button ai-ghost" {pm_out(PMCOLAB + "reference/" + name + ".ipynb")}>Only this function {PM_ARROW}</a>'
            f'<a class="button ai-ghost" {pm_out(PMSITE + "models/" + name + ".html")}>Live graphs {PM_ARROW}</a><a class="button ai-ghost" {pm_out(ch["book"])}>Read {place} {PM_ARROW}</a></div></div></details>')
parts = list(dict.fromkeys(byid[m['chapter']]['group'] for m in pm_models.values()))
finder = ('<div class="pm-finder" hidden><label>Search the models<input type="search" id="pm-search" placeholder="Try inflation, saving, or Chapter 13" autocomplete="off"></label>'
          '<label>Part of the book<select id="pm-part"><option value="">All parts</option>' + ''.join(f'<option>{esc(g)}</option>' for g in parts) + '</select></label>'
          f'<p id="pm-count" role="status">{pm_n} of {pm_n} models</p></div>')
cards = ''
for g in parts:
    here = [(n, m) for n, m in pm_models.items() if byid[m['chapter']]['group'] == g]
    places = list(dict.fromkeys(m['chapter'] for _, m in here))
    first, last = (pm_place(p).split()[1] for p in (places[0], places[-1]))
    span = f'{first} {"to" if len(places) > 2 else "and"} {last}' if len(places) > 1 else first
    if places[0].startswith('app'):   # not every appendix has a model: D to G, J, and K
        letters = [pm_place(p).split()[1] for p in places]; run = 1
        while run < len(letters) and ord(letters[run]) == ord(letters[run - 1]) + 1: run += 1
        rest = letters[run:]
        span = ', '.join([f'{letters[0]} to {letters[run - 1]}' if run > 2 else ', '.join(letters[:run]), *rest[:-1]]) + (f', and {rest[-1]}' if rest else '')
    if places[0].startswith('ch'): span = ('Chapters ' if len(places) > 1 else 'Chapter ') + span
    cards += (f'<section class="pm-part" data-part="{esc(g)}" aria-label="{esc(g)}"><h3>{esc(g)} <small>{span}</small></h3>' + ''.join(pm_row(n, m) for n, m in here) + '</section>')
cards += '<p class="pm-none" hidden>No model has these words. Try a shorter word, such as <b>tax</b> or <b>debt</b>.</p>'
commands = ''.join(f'<tr><td><code>{pm_color(c)}</code></td><td>{esc(w)}</td></tr>' for c, w in PM['commands'])
library_ = (f'{finder}<div class="pm-models">{cards}</div><p class="ai-note pm-status"><strong>Version {PMLIB["version"]}</strong> covers every chapter of the book that has a model. Chapters 1, 10, and 21 have none. Names can still change. '
            'In a few places, the library goes further than the book or uses newer data, and its graphs and pages say so. '
            f'The <a {pm_out(PMSITE + "changelog.html")}>changelog</a> lists what is new.</p>'
            '<details class="ai-details" id="commands"><summary><span><strong>The commands of every model</strong><small>Tables, simulations, comparisons, and files</small></span><span class="ai-chev" aria-hidden="true"></span></summary><div class="ai-details-body">'
            f'<p class="ai-note">These lines use <code>islandia = pm.solow(k0=2.7)</code> from above.</p><div class="ai-table pm-commands"><table><thead><tr><th scope="col">Code</th><th scope="col">What it does</th></tr></thead><tbody>{commands}</tbody></table></div></div></details>')
body += pm_section('models', '07', 'WHAT IT HOLDS', 'Find the model for your question.', f'The library has {pm_n} models, in the order of the book. Search for a word or a chapter, and open a model to see what it can show you.', library_)

# ---------------------------------------------------------------- 08 the lessons of the library's website, by group
def pm_story(l, main=False):
    colab = PMCOLAB + 'lessons/' + l['name'] + '.ipynb'
    return (f'<li><div><strong>{esc(l["title"])}</strong><span>{esc(l["card"])}</span></div><p class="pm-links"><a class="button {"primary" if main else "ai-ghost"}" {pm_out(pm_lesson(l))}>Read the lesson {PM_ARROW}</a>'
            f'<a class="button ai-ghost" {pm_out(colab)}>Open in Colab {PM_ARROW}</a></p></li>')
stories = f'<ul class="pm-stories pm-stories-first">{pm_story(pm_easy, True)}</ul>'
for g in PMLIB['lessons']:
    rest = [l for l in g['lessons'] if l is not pm_easy]
    if rest:
        stories += (f'<details class="ai-details pm-lessons"><summary><span><strong>{esc(g["group"])} <em>{len(rest)} lessons</em></strong><small>{esc(g["words"])}</small></span><span class="ai-chev" aria-hidden="true"></span></summary>'
                    f'<div class="ai-details-body"><ul class="pm-stories">{"".join(pm_story(l) for l in rest)}</ul></div></details>')
body += pm_section('lessons', '08', 'LESSONS', 'Begin with a question.', 'A chapter notebook follows one chapter of the book. A lesson follows one question through the models of several chapters: you predict, you move a graph, and then you explain. Each lesson has its own notebook.', stories)

# ---------------------------------------------------------------- 09 where next
ref = PMCOLAB + 'reference/'
apps_url = byid[pm_first['chapter']]['apps']['model']['url']
nexts = [('Read the chapter', byid[pm_first['chapter']]['book'], 'The story, the equations, and the figures behind the Solow model.'),
         ('Practice with one function', ref + 'solow.ipynb', 'A short Colab notebook on pm.solow() alone.'),
         ('Type a model in Colab', ref + 'learn-solow.ipynb', 'A short Colab notebook on pm.learn.solow().'),
         ('Learn to write equations', PMSITE + 'equations.html', 'The few rules for typing mathematics, also for a model of your own.'),
         ('Look up graphs and tables', PMSITE + 'graphs-and-tables.html', 'Every argument of .plot() and .table(), with examples.'),
         ('Explore without code', apps_url, 'The Model Apps of the same chapter, in your browser.')]
next_ = ('<div class="pm-next">' + ''.join(f'<a class="ai-card" {pm_out(u)}><strong>{esc(t)} {PM_ARROW}</strong><span>{esc(d)}</span></a>' for t, u, d in nexts) + '</div>'
         f'<p class="ai-note">The library has <a {pm_out(PMSITE)}>its own website</a> with all functions, and its <a {pm_out(PMREPO)}>source code</a> is on GitHub under the MIT license. '
         f'If you use it in your work, please <a {pm_out(PMREPO + "/blob/main/CITATION.cff")}>cite it</a>. Something does not work? <a {pm_out(PMREPO + "/issues")}>Tell us on GitHub</a>.</p>')
body += pm_section('next', '09', 'WHERE NEXT', 'Keep going.', 'Take the model to the book, to a notebook, or to an economy of your own.', next_)

page('pymacro102.html', 'Python Library Guide', 'pymacro102, the Python library of the book: open it in Colab, draw the first interactive graph, type the equations of a model, trace a change from before to after, compare a model with the data of a real country, and draw the data figures of the book.',
     '<div class="ai-page pm-page">' + body + '</div>')
