"""Run every code example of the Python Library page with pymacro102, and save what the library shows.

    git clone https://github.com/quarcs-lab/pymacro102 ../pymacro102     (or git pull there)
    python3 scripts/refresh_pymacro102.py --library ../pymacro102
    python3 scripts/build_site.py && python3 scripts/check_site.py

Some functions of pm.facts read files of the book from the internet. When GitHub answers "too many requests", give the script a copy
of the folder data/ of macro102-site: PYMACRO102_DATA=file:///path/to/macro102-site/data/ python3 scripts/refresh_pymacro102.py ...

It reads data/pymacro102/page.json (the words and the code, written by hand) and writes
  data/pymacro102/library.json   the version, the names, the numbers, and the lessons of the library
  assets/pymacro102/*.html       the live graphs, exactly as pm.save() writes them
An example that no longer runs, a graph without a description, or a model without an entry in page.json stops the script,
so the page cannot promise something that the library does not have. It needs NumPy and pandas. Plotly for Python is used by
the library only for pictures in print, so a stand-in is enough here when it is not installed.
"""
import argparse, html, json, os, re, subprocess, sys, tempfile, types
from pathlib import Path

R = Path(__file__).resolve().parents[1]
p = argparse.ArgumentParser()
p.add_argument('--library', default='../pymacro102', help='a clone of quarcs-lab/pymacro102')
LIB = Path(p.parse_args().library).resolve()
sys.path.insert(0, str(LIB / 'src'))
try:
    import plotly.graph_objects  # noqa: F401
except ImportError:
    sys.modules['plotly'] = types.ModuleType('plotly')
    sys.modules['plotly.graph_objects'] = sys.modules['plotly'].graph_objects = types.ModuleType('plotly.graph_objects')
    sys.modules['plotly.graph_objects'].Figure = object
import pymacro102 as pm

PAGE = json.loads((R / 'data/pymacro102/page.json').read_text())
OUT = R / 'assets/pymacro102'
OUT.mkdir(parents=True, exist_ok=True)
problems = []


def run(code, names=None):
    """Run the lines of a cell, and return the values of the lines that show something."""
    import ast
    names = {'pm': pm} if names is None else names
    shown = []
    for node in ast.parse(code).body:
        part = ast.unparse(node)
        if isinstance(node, ast.Expr):
            shown.append(eval(part, names))
        else:
            exec(part, names)
    return shown


def graph(value, name):
    """Save a live graph, and return what the page needs to show it."""
    pm.save(value, OUT / f'{name}.html')
    return {'file': f'assets/pymacro102/{name}.html', 'title': value.title, 'height': int(re.findall(r'height:(\d+)px', value._repr_html_()[-200:])[-1])}


def beside(graphs):
    """The live graphs of a section about data, with the numbers that the page says about them."""
    out = {}
    for g in graphs:
        value = run(g['code'])[-1]
        words = html.unescape(re.sub('<[^>]+>', '', str(value.text)))
        def said(pattern):
            found = re.search(pattern, words)
            if not found: raise SystemExit(f'{g["id"]}: the words below the graph no longer say "{pattern}"')
            return found[1]
        out[g['id']] = {**graph(value, g['id']), 'values': {k: f"{eval(v, {'pm': pm, 'said': said, 'float': float}):.{g['digits'] if isinstance(g['digits'], int) else g['digits'][k]}f}" for k, v in g['values'].items()}}
        if 'check' in g and not eval(g['check'], {'pm': pm}): problems.append(f'{g["id"]}: the sentence of the page is no longer true ({g["check"]})')
    return out


def numbers(economy):
    """The numbers of an economy as people read them: 14.7 and 0.98."""
    table = economy.table().data
    column = 'now' if 'now' in table else 'value' if 'value' in table else [c for c in table if c != 'meaning'][-1]
    return {i: f'{v:.3g}' for i, v in table[column].items()}


git = lambda *a: subprocess.run(['git', '-C', str(LIB), *a], capture_output=True, text=True, check=True).stdout.strip()
tools = ('data', 'facts', 'learn', 'save', 'table')
sys.path.insert(0, str(LIB / 'tools'))   # the library's own lists: what the data do in each model, and its functions for data analysis
from true_data.glance import GLANCE
from studies import STUDIES
from facts_pages import FACTS, TOPIC   # the functions of pm.facts, and the data figures of the book that they draw
from figures import MORE, figures
library = {'about': 'Written by scripts/refresh_pymacro102.py. Do not edit.', 'version': pm.__version__, 'commit': git('log', '-1', '--format=%H', '--', 'src'),
           'names': sorted(pm.__all__), 'learn': sorted(n for n in dir(pm.learn) if not n.startswith('_') and callable(getattr(pm.learn, n)) and getattr(pm.learn, n).__module__ == 'pymacro102.learn')}
with tempfile.TemporaryDirectory() as folder:   # an example may save a file
    home = os.getcwd(); os.chdir(folder)
    try:
        # the first graph, and the two forms of the model
        library['first'] = graph(run(PAGE['first']['code'])[-1], PAGE['first']['id'])
        names = {'pm': pm}
        run(PAGE['simulate']['code'], names)
        steps, check, _ = run(PAGE['learn']['code'], names)
        one, typed = numbers(names['islandia']), numbers(names['mine'])
        library['start'], library['typed'] = one, typed
        library['steps'], library['check'] = steps._repr_latex_(), str(check).splitlines()
        for letter in ('y', 'Δk', 'k*'):
            if one[letter] != typed[letter]: problems.append(f'the two forms differ: {letter} is {one[letter]} and {typed[letter]}')
        if not all(line.startswith('✓') for line in library['check']): problems.append('mine.check() finds a mistake in the equations of the page')
        # the changes: the Solow model from its steady state, and other models with the numbers that they begin with
        library['changes'] = {}
        for c in PAGE['changes']:
            old = getattr(pm, c.get('model', 'solow'))()
            new = eval(f"old.change({c['change']})", {'old': old})
            found = {**graph(new.plot(steps=True), c['id']), 'before': numbers(old), 'now': numbers(new), 'text': new.table().text}
            raw = new.table().data['now']
            if 'model' not in c:
                loss = (raw['d'] + raw.get('n', 0)) * raw['k']
                found.update(investment=f"{raw['s'] * raw['y']:.3g}", depreciation=f'{loss:.3g}')
            if 'years' in c:   # a dynamic model: the numbers of some years
                path = new.simulate(years=max(c['years'])).data
                found['years'] = {str(y): {letter: f'{path[letter].loc[y]:.3g}' for letter, _ in c['rows']} for y in c['years']}
            library['changes'][c['id']] = found
        library['predict'] = run(PAGE['predict']['code'])[-1].text
        # the commands
        for code, _ in PAGE['commands']: run(code, names)
        # a real country in the models: three live graphs, the source of each number, and the ways to choose the data
        real = PAGE['real']
        for name, text in real['csv'].items(): Path(name).write_text(text)
        names = {'pm': pm}
        run(real['code'], names)
        library['real'] = {'countries': int((pm.data('countries').country.drop_duplicates() != 'Euro area').sum()), 'variables': len(pm.data('variables')), 'graphs': beside(real['graphs'])}
        table = run(real['sources'])[-1].data
        library['real']['sources'] = [[letter, row['meaning'], f"{row['value']:.3g}" if isinstance(row['value'], float) else str(row['value']), row['where it comes from']] for letter, row in table.iterrows()]
        for code, _ in real['ways']: run(code, names)
        library['studies'] = {}
        for n, s in PAGE['studies'].items(): library['studies'][n] = list(run(s['code'])[-1].graphs)
        # the data figures: two live graphs, the ways to change them, and one line for each function of pm.facts
        run(PAGE['figures']['code'], {'pm': pm})
        for code, _ in PAGE['figures']['ways']: run(code, {'pm': pm})
        drawn = [(f.number.partition('.')[0], f.call) for f in figures()] + [(place, f.call) for place, extra in MORE.items() for f in extra]
        library['figures'] = {'graphs': beside(PAGE['figures']['graphs']), 'book': sum(f.call.startswith('pm.facts.') for f in figures()), 'topics': {}}
        for n in pm.facts.__all__:
            getattr(pm.facts, n)().plot()   # the line that the page prints
            if not (LIB / f'notebooks/reference/facts-{n}.ipynb').is_file(): problems.append(f'pm.facts.{n}() has no notebook in the library')
            library['figures']['topics'].setdefault(TOPIC[n], []).append({'name': n, 'title': FACTS[n].title, 'question': FACTS[n].question,
                                                                          'places': list(dict.fromkeys(p for p, call in drawn if call.startswith(f'pm.facts.{n}(')))})
    finally:
        os.chdir(home)
# every model of the library has its card, with every graph
found = [n for n in pm.__all__ if n not in tools and n not in STUDIES]
problems += [f'pm.{n}() has no entry in "studies" of data/pymacro102/page.json' for n in STUDIES if n not in PAGE['studies']]
library['glance'] = {n: list(words) for n, words in GLANCE.items()}
library['models'] = {}
for n in found:
    card = PAGE['models'].get(n)
    if not card: problems.append(f'pm.{n}() has no entry in "models" of data/pymacro102/page.json'); continue
    graphs = list(type(getattr(pm, n)()).graphs)
    if n in GLANCE:   # the graph "data" has the words of the library, and an example of the page
        if 'real' not in card: problems.append(f'pm.{n}() accepts real data, and page.json has no "real" for it'); continue
        run(card['real'])
        graphs = [g for g in graphs if g != 'data']
    for name in graphs:
        if name not in card['graphs']: problems.append(f'pm.{n}(): the graph "{name}" has no description')
    for name in card['graphs']:
        if name not in graphs: problems.append(f'pm.{n}(): the library has no graph "{name}"')
        else: getattr(pm, n)().plot(name)
    eval(f"pm.{n}({card.get('start', '')}).change({card['change']}).plot(steps=True)", {'pm': pm})   # the change to try
    if not hasattr(pm.learn, n): problems.append(f'pm.learn.{n}() does not exist')
    for f in [f"notebooks/{card['notebook']}.ipynb", f'notebooks/reference/{n}.ipynb', f'notebooks/reference/learn-{n}.ipynb']:
        if not (LIB / f).is_file(): problems.append(f'pm.{n}(): {f} is not in the library')
    library['models'][n] = graphs + ['data'] * ('data' in type(getattr(pm, n)()).graphs)   # a few models take numbers from the data and have no such graph
# the lessons of the library's website: the title, the words of the card, and the models of each one
import importlib.util
spec = importlib.util.spec_from_file_location('pm_lessons', LIB / 'tools/lessons.py')
sys.modules['pm_lessons'] = lessons = importlib.util.module_from_spec(spec); spec.loader.exec_module(lessons)
story = {s.name: s for s in lessons.STORIES}
library['lessons'] = [{'group': g.name, 'words': g.words, 'lessons': [{'name': n, 'title': story[n].title, 'card': story[n].card, 'models': story[n].models} for n in g.lessons]} for g in lessons.GROUPS]
for n, s in story.items():
    if not (LIB / f'notebooks/lessons/{n}.ipynb').is_file(): problems.append(f'the lesson {n} has no notebook in the library')
    if not any(n in g.lessons for g in lessons.GROUPS): problems.append(f'the lesson {n} is in no group')
    problems += [f'the lesson {n} uses pm.{m}(), and the library does not have it' for m in s.models if m not in found]
problems += [f'page.json describes pm.{n}(), and the library does not have it' for n in PAGE['models'] if n not in found]
if problems:
    print('\n'.join(problems)); sys.exit(1)
(R / 'data/pymacro102/library.json').write_text(json.dumps(library, ensure_ascii=False, indent=1) + '\n')
keep = {f"{PAGE['first']['id']}.html", *(f"{c['id']}.html" for c in PAGE['changes'] + PAGE['real']['graphs'] + PAGE['figures']['graphs'])}
for f in OUT.glob('*.html'):
    if f.name not in keep: f.unlink()
print(f"pymacro102 {pm.__version__}: {len(found)} model(s), {len(pm.facts.__all__)} functions for data figures, {len(keep)} live graphs, {len(PAGE['commands'])} commands; every example runs.")
