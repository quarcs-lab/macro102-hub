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
pm_chapters = [int(m['chapter'][2:]) for m in pm_models.values()]
pm_listed = ', '.join(f'{byid[m["chapter"]]["title"]} (Chapter {int(m["chapter"][2:])})' for m in pm_models.values())
pm_first = next(iter(pm_models.values())); pm_notebook = PMCOLAB + pm_first['notebook'] + '.ipynb'
pm_graphs = sum(len(g) for g in PMLIB['models'].values())
one = PMLIB['start']

# ---------------------------------------------------------------- hero
body = ('<section class="ai-hero"><div class="shell ai-hero-grid"><div class="ai-hero-copy">'
        '<p class="eyebrow">Python library · pymacro102</p>'
        '<h1>One line of Python.<br><span>A whole economy to explore.</span></h1>'
        '<p class="ai-hero-lead"><em>pymacro102</em> is the Python library of this book. It turns the models of the book into '
        'interactive graphs with a slider for each parameter. You can call a model in one line, or type its equations yourself.</p>'
        f'<div class="ai-hero-actions"><a class="button primary" {pm_out(pm_notebook)}>Open in Colab {PM_ARROW}</a>'
        '<a class="button ai-ghost" href="#first">See the first graph <span aria-hidden="true">↓</span></a></div>'
        f'<ul class="ai-hero-facts"><li>Version <b>{PMLIB["version"]}</b></li><li><b>{pm_n}</b> model{"s" if pm_n > 1 else ""} so far</li>'
        f'<li><b>{pm_graphs}</b> interactive graphs</li><li>Free and open source</li></ul></div>'
        f'<div class="pm-window"><div class="pm-window-bar"><i></i><i></i><i></i><span>Islandia in one line</span></div><pre><code>{pm_color(PM["first"]["code"])}</code></pre>{pm_diagram()}</div>'
        '</div></section>')

# ---------------------------------------------------------------- 01 start
start = ('<div class="pm-two">'
         '<div class="ai-card pm-pick"><p class="eyebrow">Recommended · nothing to install</p><h3>In Google Colab</h3><ol class="ai-howto">'
         f'<li><strong>Open the notebook</strong> of <a {pm_out(pm_notebook)}>Chapter {pm_chapters[0]}</a>. You need a Google account to run it.</li>'
         '<li><strong>Run the first cell.</strong> It loads a fixed version of the library, so your graphs keep their numbers.</li>'
         '<li><strong>Go down cell by cell.</strong> Read each question and make a prediction before you run the code.</li></ol>'
         + pm_code('In a notebook of your own', f'%pip install -q {PMINSTALL}\n\nimport pymacro102 as pm', 'first cell')
         + '</div><div class="ai-card"><p class="eyebrow">Jupyter, VS Code, or a script</p><h3>On your own computer</h3><ol class="ai-howto">'
         '<li><strong>Check Python.</strong> You need version 3.11 or newer, and Git.</li>'
         '<li><strong>Install the library</strong> with the command below.</li>'
         '<li><strong>Work in Jupyter or VS Code</strong>, where graphs appear below the cell. In a script, <code>.show()</code> opens a graph in your browser.</li></ol>'
         + pm_code('Terminal', f'pip install {PMINSTALL}') + '</div></div>')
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
def pm_fill(text, c):
    return re.sub(r'\{(investment|depreciation)\}', lambda m: f'<b>{c[m[1]]}</b>', esc(text))
tabs = '<div class="ai-tabs" role="tablist" aria-label="Choose a change">'
panels = ''
for i, c in enumerate(PM['changes']):
    r = PMLIB['changes'][c['id']]
    tabs += f'<button type="button" role="tab" class="ai-tab" id="tab-{c["id"]}" aria-controls="{c["id"]}" aria-selected="{str(i == 0).lower()}">{c["tab"]}</button>'
    rows = ''.join(f'<tr><th scope="row"><i>{letter}</i> {word}</th><td>{r["before"][letter]}</td><td><b>{r["now"][letter]}</b></td></tr>'
                   for letter, word in (('k*', 'capital per person'), ('y*', 'output per person'), ('c*', 'consumption per person')))
    panels += (f'<div class="ai-tabpanel" role="tabpanel" id="{c["id"]}" aria-labelledby="tab-{c["id"]}"{"" if i == 0 else " hidden"}>'
               f'<h3 class="pm-change">{esc(c["title"])}</h3>' + pm_code('Before and after', f'pm.solow().change({c["change"]}).plot(steps=True)')
               + f'<p class="pm-ask"><strong>Predict first.</strong> {esc(c["ask"])} Then press <b>Next</b> below the graph.</p>'
               + pm_graph(r, f'Live graph: {c["title"]}')
               + '<details class="ai-details"><summary><span><strong>What happened?</strong><small>The steady state before and after</small></span><span class="ai-chev" aria-hidden="true"></span></summary><div class="ai-details-body">'
               f'<p class="ai-note">{pm_fill(c["answer"], r)}</p><div class="ai-table pm-table"><table><thead><tr><th scope="col">In the steady state</th><th scope="col">Before</th><th scope="col">After</th></tr></thead><tbody>{rows}</tbody></table></div></div></details></div>')
predict = ('<div class="ai-card pm-predict"><h3>Put your prediction beside the model</h3><p class="ai-note"><code>.predict()</code> asks you to commit to an answer first. Here, the investment rate rises to 60 percent, and a student expects an output per person of 3.</p>'
           + pm_code('Your prediction', PM['predict']['code']) + f'<p class="pm-said">{esc(PMLIB["predict"])}</p></div>')
body += pm_section('change', '04', 'CHANGE ONE THING', 'Trace a change from before to after.',
                   '<code>.change()</code> makes a copy of the economy with one new parameter and keeps the old one in the graph. Choose a change, predict, and follow the steps.', tabs + '</div>' + panels + predict)

# ---------------------------------------------------------------- 05 what is in the library
cards = ''
for name, m in pm_models.items():
    ch = byid[m['chapter']]; n = int(m['chapter'][2:])
    items = ''.join(f'<li><code>{esc(".plot()" if i == 0 else f".plot({chr(34)}{g}{chr(34)})")}</code><span>{esc(m["graphs"][g])}</span></li>' for i, g in enumerate(PMLIB['models'][name]))
    cards += (f'<article class="ai-card pm-model" id="model-{name}"><p class="eyebrow">Chapter {n}</p><h3>{esc(ch["title"])}</h3><p class="pm-question">{esc(editorial[m["chapter"]]["question"])}</p><p class="ai-note">{esc(m["idea"])}</p>'
              f'<p class="pm-calls"><code>pm.{name}()</code> <code>pm.learn.{name}()</code></p><ul class="pm-graphs">{items}</ul>'
              f'<div class="pm-links"><a class="button primary" {pm_out(PMCOLAB + m["notebook"] + ".ipynb")}>Open in Colab {PM_ARROW}</a><a class="button ai-ghost" {pm_out(ch["book"])}>Read Chapter {n} {PM_ARROW}</a><a class="button ai-ghost" {pm_out(PMSITE + m["page"])}>All live graphs {PM_ARROW}</a></div></article>')
commands = ''.join(f'<tr><td><code>{pm_color(c)}</code></td><td>{esc(w)}</td></tr>' for c, w in PM['commands'])
library_ = (f'<div class="pm-models">{cards}</div><p class="ai-note pm-status"><strong>The library is growing.</strong> Version {PMLIB["version"]} holds {pm_n} model{"s" if pm_n > 1 else ""}: {pm_listed}. Models of other chapters will follow, and names can still change. '
            f'The <a {pm_out(PMSITE + "changelog.html")}>changelog</a> lists what is new.</p>'
            '<details class="ai-details" id="commands"><summary><span><strong>The commands of every model</strong><small>Tables, simulations, comparisons, and files</small></span><span class="ai-chev" aria-hidden="true"></span></summary><div class="ai-details-body">'
            f'<p class="ai-note">These lines use <code>islandia = pm.solow(k0=2.7)</code> from above.</p><div class="ai-table pm-commands"><table><thead><tr><th scope="col">Code</th><th scope="col">What it does</th></tr></thead><tbody>{commands}</tbody></table></div></div></details>')
body += pm_section('models', '05', 'WHAT IT HOLDS', 'The models of the book, one by one.', 'Each model carries the name that it has in the book, and its graphs follow the figures of the chapter.', library_)

# ---------------------------------------------------------------- 06 where next
ref = PMCOLAB + 'reference/'
apps_url = byid[pm_first['chapter']]['apps']['model']['url']
nexts = [('Read the chapter', byid[pm_first['chapter']]['book'], 'The story, the equations, and the figures behind the first model.'),
         ('Practice with one function', ref + pm_first['reference'][0] + '.ipynb', 'A short Colab notebook on pm.solow() alone.'),
         ('Type a model in Colab', ref + pm_first['reference'][1] + '.ipynb', 'A short Colab notebook on pm.learn.solow().'),
         ('Learn to write equations', PMSITE + 'equations.html', 'The few rules for typing mathematics, also for a model of your own.'),
         ('Look up graphs and tables', PMSITE + 'graphs-and-tables.html', 'Every argument of .plot() and .table(), with examples.'),
         ('Explore without code', apps_url, 'The Model Apps of the same chapter, in your browser.')]
next_ = ('<div class="pm-next">' + ''.join(f'<a class="ai-card" {pm_out(u)}><strong>{esc(t)} {PM_ARROW}</strong><span>{esc(d)}</span></a>' for t, u, d in nexts) + '</div>'
         f'<p class="ai-note">The library has <a {pm_out(PMSITE)}>its own website</a> with all functions, and its <a {pm_out(PMREPO)}>source code</a> is on GitHub under the MIT license. '
         f'If you use it in your work, please <a {pm_out(PMREPO + "/blob/main/CITATION.cff")}>cite it</a>. Something does not work? <a {pm_out(PMREPO + "/issues")}>Tell us on GitHub</a>.</p>')
body += pm_section('next', '06', 'WHERE NEXT', 'Keep going.', 'Take the model to the book, to a notebook, or to an economy of your own.', next_)

page('pymacro102.html', 'Python Library', 'pymacro102, the Python library of the book: open it in Colab, draw the first interactive graph, type the equations of a model, and trace a change from before to after.',
     '<div class="ai-page pm-page">' + body + '</div>')
