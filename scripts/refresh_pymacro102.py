"""Run every code example of the Python Library page with pymacro102, and save what the library shows.

    git clone https://github.com/quarcs-lab/pymacro102 ../pymacro102     (or git pull there)
    python3 scripts/refresh_pymacro102.py --library ../pymacro102
    python3 scripts/build_site.py && python3 scripts/check_site.py

It reads data/pymacro102/page.json (the words and the code, written by hand) and writes
  data/pymacro102/library.json   the version, the names, and the numbers of the library
  assets/pymacro102/*.html       the live graphs, exactly as pm.save() writes them
An example that no longer runs, a graph without a description, or a model without an entry in page.json stops the script,
so the page cannot promise something that the library does not have. It needs NumPy and pandas. Plotly for Python is used by
the library only for pictures in print, so a stand-in is enough here when it is not installed.
"""
import argparse, json, os, re, subprocess, sys, tempfile, types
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


def numbers(economy):
    """The numbers of an economy as people read them: 14.7 and 0.98."""
    table = economy.table().data
    column = 'now' if 'now' in table else 'value' if 'value' in table else [c for c in table if c != 'meaning'][-1]
    return {i: f'{v:.3g}' for i, v in table[column].items()}


git = lambda *a: subprocess.run(['git', '-C', str(LIB), *a], capture_output=True, text=True, check=True).stdout.strip()
tools = ('data', 'learn', 'save', 'table')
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
        # the four changes, each from the steady state
        library['changes'] = {}
        for c in PAGE['changes']:
            new = eval(f"pm.solow().change({c['change']})", {'pm': pm})
            now = numbers(new); raw = new.table().data['now']
            loss = (raw['d'] + raw.get('n', 0)) * raw['k']
            library['changes'][c['id']] = {**graph(new.plot(steps=True), c['id']), 'before': numbers(pm.solow()), 'now': now,
                                           'investment': f"{raw['s'] * raw['y']:.3g}", 'depreciation': f'{loss:.3g}', 'text': new.table().text}
        library['predict'] = run(PAGE['predict']['code'])[-1].text
        # the commands
        for code, _ in PAGE['commands']: run(code, names)
    finally:
        os.chdir(home)
# every model of the library has its card, with every graph
found = [n for n in pm.__all__ if n not in tools]
library['models'] = {}
for n in found:
    card = PAGE['models'].get(n)
    if not card: problems.append(f'pm.{n}() has no entry in "models" of data/pymacro102/page.json'); continue
    graphs = list(type(getattr(pm, n)()).graphs)
    for name in graphs:
        if name not in card['graphs']: problems.append(f'pm.{n}(): the graph "{name}" has no description')
    for name in card['graphs']:
        if name not in graphs: problems.append(f'pm.{n}(): the library has no graph "{name}"')
        else: getattr(pm, n)().plot(name)
    if not hasattr(pm.learn, n): problems.append(f'pm.learn.{n}() does not exist')
    for f in [f"notebooks/{card['notebook']}.ipynb", *(f'notebooks/reference/{r}.ipynb' for r in card['reference'])]:
        if not (LIB / f).is_file(): problems.append(f'pm.{n}(): {f} is not in the library')
    library['models'][n] = graphs
problems += [f'page.json describes pm.{n}(), and the library does not have it' for n in PAGE['models'] if n not in found]
if problems:
    print('\n'.join(problems)); sys.exit(1)
(R / 'data/pymacro102/library.json').write_text(json.dumps(library, ensure_ascii=False, indent=1) + '\n')
keep = {f"{PAGE['first']['id']}.html", *(f"{c['id']}.html" for c in PAGE['changes'])}
for f in OUT.glob('*.html'):
    if f.name not in keep: f.unlink()
print(f"pymacro102 {pm.__version__}: {len(found)} model(s), {len(keep)} live graphs, {len(PAGE['commands'])} commands; every example runs.")
