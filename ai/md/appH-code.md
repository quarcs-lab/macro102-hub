# Code: H. DSGE Modeling with Python

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/appH-dsge-modeling-with-python.html

## Learning goals

## A map of the appendix

## H.1 What a DSGE model is, and what estimating one means

### The ingredients

### From equations to numbers: the workflow

### Calibration versus estimation

### The toolboxes

## H.2 The Snowdrop paper

### Why Snowdrop exists

### What the package does

### The paper's three examples

### How the paper runs a model

### Reading research software with care

## H.3 Setup

### Installing Snowdrop

```python
# kind: model
# Snowdrop at the commit of 3 October 2026, without its old NumPy/SciPy pins, plus three small libraries
%pip install -q --no-deps "https://github.com/gumilevskij/Framework/archive/47a63b2b780e1876898229c09f7f1e8644462692.tar.gz"
%pip install -q --no-deps particles==0.4 "ruamel.yaml==0.17.21" ruamel.yaml.clib
```

### Libraries and the work folder

```python
# kind: model
# Libraries used in this appendix
import os, sys, io, re, shutil, contextlib
import numpy as np                          # numbers and arrays
import pandas as pd                         # data tables
import matplotlib.pyplot as plt             # Snowdrop's charts, and ours
from scipy import optimize, stats           # numerical solvers and probability distributions
from IPython.display import HTML, display

sys.modules["cupy"] = None                  # no GPU library: Snowdrop uses the CPU
WORK = os.path.abspath("dsge")              # our work folder: model files, data, Snowdrop's output
os.makedirs(WORK, exist_ok=True)
os.environ["PLATFORM_OUTPUT_FOLDER"] = os.path.join(WORK, "output")

import snowdrop.src                         # importing Snowdrop moves Python into its own folder ...
from snowdrop.src import driver             # driver: importModel, run, estimate, ...
from snowdrop.src.graphs.util import plot, plotDecomposition
os.chdir(WORK)                              # ... so we move back to ours
print("Working in:", os.getcwd())
```

```python
# kind: model
SUPP = os.path.join(os.path.dirname(snowdrop.src.__file__), "..", "..", "supplements")
SUPP = os.path.abspath(SUPP)                # Snowdrop's example models and data
print("Example models:", sorted(os.listdir(os.path.join(SUPP, "models", "TOY"))))

for name in ["JLMP98.yaml", "RBC.yaml", "RBC1.yaml", "Ireland2004.yaml"]:
    shutil.copy(os.path.join(SUPP, "models", "TOY", name), WORK)
shutil.copy(os.path.join(SUPP, "data", "gpr_1948.csv"), WORK)
print("Copied to the work folder:", sorted(os.listdir(WORK)))
```

### The book's chart style, in light and dark

```python
# kind: helper
# @title Helper code: the book's colors, and their versions for the dark theme
import math, base64, matplotlib, matplotlib.collections, matplotlib.patches
from matplotlib.colors import to_rgba, to_hex
BLUE, TEAL, GREEN, GRAY, ORANGE, RUST = "#16528c", "#008070", "#7fb23a", "#8a96a3", "#e0a33b", "#c4651a"
SERIES = [BLUE, "#5aa0d8", TEAL, GREEN, ORANGE, "#b04a5a", "#8e5ea2", GRAY, RUST, "#0b4f47"]
INK, GRID, AXIS, TOTAL, NAVY = "#2a3f5f", "#e3e9f1", "#b8c4d2", "#1b2733", "#06253e"
DARK = {"#16528c": "#5eb1f2", "#008070": "#3dd6c4", "#7fb23a": "#a6d85b", "#8a96a3": "#97a9bd",
        "#5aa0d8": "#a9d3f7", "#0b4f47": "#22a08d", "#e0a33b": "#f2c14e", "#c4651a": "#f08c4a",
        "#b04a5a": "#f07a8c", "#8e5ea2": "#c39be0", INK: "#d8e3ee", TOTAL: "#e6edf5",
        "#000000": "#e6edf5", "#ffffff": NAVY}

def _lin(v): return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
def _gam(v): return min(1.0, max(0.0, 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055))
def oklab(rgb):
    r, g, b = (_lin(x) for x in rgb[:3])
    l, m, s = [(u * r + v * g + w * b) ** (1 / 3) for u, v, w in ((0.4122214708, 0.5363325363, 0.0514459929),
               (0.2119034982, 0.6806995451, 0.1073969566), (0.0883024619, 0.2817188376, 0.6299787005))]
    return (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
            1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s)
def from_oklab(L, A, B):
    for k in np.arange(1.0, -0.01, -0.05):                     # lower the chroma until the color fits sRGB
        a, b = A * k, B * k
        l, m, s = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3, (L - 0.1055613458 * a - 0.0638541728 * b) ** 3, \
                  (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
        rgb = (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s, -1.2684380046 * l + 2.6097574011 * m
               - 0.3413193965 * s, -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)
        if k < 0.05 or all(-0.002 < v < 1.002 for v in rgb):
            return tuple(_gam(v) for v in rgb)
NAVY_LAB = oklab(to_rgba(NAVY))
def dark_color(c, role="ink"):
    """The dark-theme version of a color: the same rules as the website's Plotly charts."""
    r, g, b, a = to_rgba(c)
    if a == 0:
        return (r, g, b, a)
    L, A, B = oklab((r, g, b)); chroma = math.hypot(A, B); hexc = to_hex((r, g, b))
    if role == "rule" and chroma >= 0.035: role = "ink"
    if role == "ink" and hexc in DARK:
        return to_rgba(DARK[hexc], a * 0.85 if a < 1 else 1)
    if chroma < 0.035 or (role != "ink" and L > 0.6):          # neutrals: swap light and dark
        hi, lo = (0.78 if role == "rule" else 0.93), (NAVY_LAB[0] + 0.08 if role == "ink" and L < 0.985 else NAVY_LAB[0])
        L2 = hi - (hi - lo) * L; f = max(0.0, (1 - L2) / (1 - NAVY_LAB[0]))
        A, B = A * 0.6 + NAVY_LAB[1] * f, B * 0.6 + NAVY_LAB[2] * f
    else:
        L2 = 0.66 + L * 0.175 if (role == "ink" and L < 0.8) else L   # lift dark ink above the navy
    return (*from_oklab(L2, A, B), a * 0.85 if (role == "ink" and a < 1) else a)
```

```python
# kind: helper
# @title Helper code: restyle a chart (Snowdrop's colors to the book's; light to dark)
def recolor(fig, fn):
    """Apply fn(color, role) to every color of a matplotlib figure; role is paper, rule or ink."""
    fig.patch.set_facecolor(fn(fig.patch.get_facecolor(), "paper"))
    for t in fig.texts: t.set_color(fn(t.get_color(), "ink"))
    for ax in fig.axes:
        ax.set_facecolor(fn(ax.get_facecolor(), "paper"))
        for sp in ax.spines.values(): sp.set_edgecolor(fn(sp.get_edgecolor(), "rule"))
        for axis in (ax.xaxis, ax.yaxis):
            for gl in axis.get_gridlines(): gl.set_color(fn(gl.get_color(), "rule"))
            for lab in axis.get_ticklabels(which="both"): lab.set_color(fn(lab.get_color(), "ink"))
            axis.label.set_color(fn(axis.label.get_color(), "ink"))
            axis.set_tick_params(which="both", color=fn(AXIS, "rule"))
        for t in [ax.title, ax._left_title, ax._right_title] + ax.texts: t.set_color(fn(t.get_color(), "ink"))
        for ln in ax.lines:
            role = "rule" if ln.get_gid() == "rule" else "ink"
            ln.set_color(fn(ln.get_color(), role))
            ln.set_markerfacecolor(fn(ln.get_markerfacecolor(), role)); ln.set_markeredgecolor(fn(ln.get_markeredgecolor(), role))
        for p in ax.patches:
            p.set_facecolor(fn(p.get_facecolor(), "ink")); p.set_edgecolor(fn(p.get_edgecolor(), "ink"))
        for col in ax.collections:
            col.set_facecolors([fn(c, "ink") for c in col.get_facecolors()])
            col.set_edgecolors([fn(c, "ink") for c in col.get_edgecolors()])
        leg = ax.get_legend()
        if leg is not None:
            leg.get_frame().set_facecolor(fn(leg.get_frame().get_facecolor(), "paper"))
            leg.get_frame().set_edgecolor(fn(leg.get_frame().get_edgecolor(), "rule"))
            for t in leg.get_texts(): t.set_color(fn(t.get_color(), "ink"))
            for h in leg.legend_handles:
                if isinstance(h, matplotlib.lines.Line2D):
                    h.set_color(fn(h.get_color(), "ink"))
                    h.set_markerfacecolor(fn(h.get_markerfacecolor(), "ink")); h.set_markeredgecolor(fn(h.get_markeredgecolor(), "ink"))
                elif isinstance(h, matplotlib.collections.Collection):
                    h.set_facecolors([fn(c, "ink") for c in h.get_facecolors()])
                    h.set_edgecolors([fn(c, "ink") for c in h.get_edgecolors()])
                elif isinstance(h, matplotlib.patches.Patch):
                    h.set_facecolor(fn(h.get_facecolor(), "ink")); h.set_edgecolor(fn(h.get_edgecolor(), "ink"))

```

```python
# kind: helper
# @title Helper code: Snowdrop's colors to the book's colors
def to_book_colors(fig):
    """Snowdrop's colors -> the book's: black lines stay dark, red data dots become rust, others follow SERIES."""
    seen = {}
    def book(c, role):
        r, g, b, a = to_rgba(c); L, A, B = oklab((r, g, b)); chroma = math.hypot(A, B)
        if role == "paper": return to_rgba("white")
        if role == "rule": return to_rgba(GRID if L > 0.7 else AXIS)
        if chroma < 0.035: return to_rgba(TOTAL if L < 0.3 else (INK if L < 0.6 else "white"), a)
        if r > 0.9 and g < 0.15 and b < 0.15: return to_rgba(RUST, a)
        key = to_hex((r, g, b))
        if key not in seen: seen[key] = SERIES[len(seen) % len(SERIES)]
        return to_rgba(seen[key], a)
    recolor(fig, book)
    for ax in fig.axes:
        ax.grid(True, color=GRID, linewidth=0.8); ax.set_axisbelow(True)
        for p in ax.patches: p.set_edgecolor("white"); p.set_linewidth(0.6)
        leg = ax.get_legend()
        if leg is not None:
            for h in leg.legend_handles:
                if isinstance(h, matplotlib.patches.Patch): h.set_edgecolor("white")
```

```python
# kind: helper
# @title Helper code: draw a chart in the book's style, and show it in both themes
BOOK_RC = {"figure.facecolor": "white", "axes.facecolor": "white", "axes.edgecolor": AXIS, "axes.labelcolor": INK,
           "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "axes.spines.top": False,
           "axes.spines.right": False, "xtick.color": INK, "ytick.color": INK, "text.color": INK,
           "axes.titlesize": 13, "axes.titleweight": "normal", "axes.labelsize": 11, "legend.frameon": False,
           "axes.prop_cycle": matplotlib.cycler(color=SERIES), "lines.linewidth": 2.2, "font.size": 11}

def book_figure(rows=1, cols=1, width=8.6, height=4.6):
    """A new matplotlib figure in the book's style (Snowdrop's plots change the global style, so reset it)."""
    plt.rcdefaults(); plt.rcParams.update(BOOK_RC)
    fig, axes = plt.subplots(rows, cols, figsize=(width, height), squeeze=False)
    return fig, (axes[0, 0] if rows * cols == 1 else axes.ravel())

def _png(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=110, facecolor=fig.get_facecolor(), bbox_inches="tight")
    return base64.b64encode(buf.getvalue()).decode()

def show(fig, alt, snowdrop=False):
    """Show a chart twice, light and dark; the website picks the one that matches its theme."""
    if snowdrop:
        to_book_colors(fig)
    light = _png(fig)
    recolor(fig, dark_color)
    dark = _png(fig)
    plt.close(fig)
    alt = alt.replace('"', "'")
    display(HTML(f'<div class="book-mpl"><img class="book-mpl-light" alt="{alt}" src="data:image/png;base64,{light}">'
                 f'<img class="book-mpl-dark" alt="{alt}" style="display:none" src="data:image/png;base64,{dark}"></div>'))
```

```python
# kind: helper
# @title Helper code: run Snowdrop quietly, change model values, read its estimation tables
import snowdrop.src.numeric.estimation.estimate as sd_estimate
os.chdir(WORK)                                    # this import also moves Python into Snowdrop's folder
ANSI = re.compile(r"\x1b\[[0-9;]*m")              # Snowdrop prints colored text; we strip the colors

def quietly(function, *args, **kwargs):
    """Call a Snowdrop function and keep its printout; return (result, text)."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        result = function(*args, **kwargs)
    return result, ANSI.sub("", buf.getvalue())

def load_model(file, verbose=False, **options):
    """Read a model file with importModel; print Snowdrop's report only if verbose."""
    model, text = quietly(driver.importModel, fname=os.path.join(WORK, file), **options)
    if verbose:
        print(text.strip())
    return model

def simulate(model, **options):
    """Solve and simulate a model with run(); return a table, one row per period, one column per variable."""
    (y, dates), text = quietly(driver.run, model=model, Plot=False, **options)
    y = np.asarray(y)
    return pd.DataFrame(y[:len(dates)], index=dates, columns=model.symbols["variables"])

def set_values(model, kind, values):
    """Change parameters or starting values: kind is 'parameters' or 'variables', values a dict name -> number."""
    names = model.symbols[kind]
    new = np.array(model.calibration[kind], dtype=float)  # Snowdrop's arrays are read-only: change a copy
    for name, value in values.items():
        new[names.index(name)] = value
    model.calibration[kind] = new

def estimate(model, **options):
    """Run Snowdrop's estimate() quietly; print its results table and return it as a DataFrame, with the output."""
    sd_estimate.est_shocks_names.clear()          # Snowdrop keeps a list here between runs; start afresh
    out, text = quietly(driver.estimate, model=model, Output=False, Plot=False, **options)
    start = text.find("Estimation\n+")
    print(text[text.rfind("\n", 0, start - 30) + 1: text.find("Estimation time")].strip())
    rows = re.findall(r"\|\s*(\w+)\s*\|\s*([-0-9.e]+)\s*\|\s*([-0-9.e]+)\s*\|\s*([-0-9.e]+)\s*\|", text)
    table = pd.DataFrame(rows, columns=["parameter", "start", "estimate", "std. error"]).set_index("parameter")
    table = table.astype(float)
    table.attrs["log value"] = float(re.findall(r"function value: ([-0-9.]+)", text)[-1])
    return table, out
```

## H.4 Rational expectations from small pieces

### A model with one equation

```python
# kind: model
a, b, rho = 0.9, 0.14, 0.8           # discount factor, slope, persistence of the cost shock
phi = b / (1 - a * rho)              # equation (H.3)
T = 30
z = np.zeros(T + 1)                  # periods 0, 1, ..., 30
z[1] = 1.0                           # a cost shock of 1 in period 1
for t in range(2, T + 1):
    z[t] = rho * z[t - 1]            # equation (H.2) with no new shocks
x = phi * z                          # the decision rule

residual = x[1:T] - a * x[2:T + 1] - b * z[1:T]  # equation (H.1), period by period
print(f"phi = b / (1 - a rho) = {phi:.3f}")
print(f"largest error in equation (H.1): {np.abs(residual).max():.1e}")
```

```python
# kind: model
fig, ax = book_figure()
ax.plot(range(T + 1), z, color=GRAY, linestyle="--", label="cost shock $z_t$")
ax.plot(range(T + 1), x, color=BLUE, marker="o", markersize=4, label="inflation $x_t = \\phi z_t$")
ax.set_title("A cost shock and the inflation it causes")
ax.set_xticks(range(0, T + 1, 5))
ax.set_xlabel("period")
ax.legend()
show(fig, "Inflation follows the cost shock at half its size and fades at the same rate")
```

### Why the solution is unique: stable and unstable paths

```python
# kind: model
fig, ax = book_figure()
gaps = [-0.1, -0.05, 0.0, 0.05, 0.1]          # how far inflation starts from the decision rule
for d in gaps:
    path = np.zeros(T + 1)
    path[1] = phi * z[1] + d
    for t in range(1, T):
        path[t + 1] = (path[t] - b * z[t]) / a  # equation (H.1) solved for next period's inflation
    if d == 0:
        ax.plot(range(1, T + 1), path[1:], color=BLUE, linewidth=3, label="the decision rule (gap 0)")
    else:
        ax.plot(range(1, T + 1), path[1:], color=GRAY, linewidth=1.3)
ax.plot([], [], color=GRAY, linewidth=1.3, label="starting gaps of ±0.05 and ±0.1")
ax.set_ylim(-1.5, 2.0)
ax.set_title("Only one path stays bounded: every other path explodes")
ax.set_xticks(range(0, T + 1, 5))
ax.set_xlabel("period")
ax.set_ylabel("inflation $x_t$")
ax.legend(loc="upper left")
show(fig, "Paths of inflation that start off the decision rule explode; only the rule stays bounded")
print(f"Unstable root 1/a = {1 / a:.3f} > 1, one jump variable: a unique stable solution.")
```

### Perfect foresight: the whole path as one system of equations

```python
# kind: model
T_long = 80                                     # a long horizon, so that x_81 = 0 does no harm
z_long = rho ** np.arange(T_long)               # the cost shock in periods 1, ..., 80

def residuals(x_path):
    """Equation (H.1) for t = 1, ..., 80, with the terminal condition x_81 = 0."""
    x_next = np.append(x_path[1:], 0.0)
    return x_path - a * x_next - b * z_long

J = np.eye(T_long) - a * np.eye(T_long, k=1)    # the Jacobian of the residuals
guess = np.zeros(T_long)                        # start from "nothing happens"
for step in range(1, 4):
    guess = guess - np.linalg.solve(J, residuals(guess))
    print(f"Newton step {step}: largest residual {np.abs(residuals(guess)).max():.1e}")

print(f"Largest gap to the decision rule in periods 1-{T}: {np.abs(guess[:T] - x[1:T + 1]).max():.1e}")
```

```python
# kind: model
a = 1.1
phi = b / (1 - a * rho)       # the decision rule changes too
print(f"1/a = {1 / a:.3f}, phi = {phi:.3f}")   # then rerun the cell that draws the five paths
```

```python
# kind: model
# Your turn: try it here

```

## H.5 Anatomy of a Snowdrop model file

### YAML in five minutes

```python
# kind: model
import yaml
text = """
name: A tiny example          # the model's name
symbols:
   variables: [x, z]
   parameters: [a, b, rho]
calibration:
   a: 0.9
   b: 0.14
"""
print(yaml.safe_load(text))
```

### The blocks of a model file

```python
# kind: model
print(open("JLMP98.yaml").read())
```

### Timing, shocks and exogenous variables

### From file to model object

```python
# kind: model
jlmp = load_model("JLMP98.yaml", verbose=True)
```

```python
# kind: model
print("Variables: ", jlmp.symbols["variables"])
print("Shocks:    ", jlmp.symbols["shocks"])
print("Exogenous: ", jlmp.symbols["exogenous"])
print("Parameters:", dict(zip(jlmp.symbols["parameters"], jlmp.calibration["parameters"])))
print("Options:   ", jlmp.options)
```

```python
# kind: model
roots, text = quietly(driver.findEigenValues, model=jlmp)
roots = np.sort(np.abs(roots))
print("Absolute values of the roots:", np.round(roots, 3))
print("Roots larger than 1:", int(np.sum(roots > 1)), "| forward-looking variables: 1")
```

## H.6 Your first model file: the AS/AD model of Chapter 13

### Writing the model file

```python
# kind: model
%%writefile asad.yaml
name: The AS/AD model of Chapter 13

symbols:
   variables: [Ytil, infl]           # output gap and inflation, in percent
   shocks: [a, o]                    # demand shock and inflation shock
   parameters: [b, m, nu, infl_bar]  # IS slope, policy response, Phillips slope, inflation target

equations:
   - Ytil = a - b*m*(infl - infl_bar)        # the AD curve (H.5)
   - infl = infl(-1) + nu*Ytil + o           # the AS curve (H.6)

calibration:
   b: 2.0
   m: 0.5
   nu: 1.0
   infl_bar: 2.0
   Ytil: 0.0                         # starting values: the steady state
   infl: 2.0

labels:
   Ytil: "Output gap, %"
   infl: "Inflation, %"

options:
   T: 20
   periods: [1]
   shock_values: [[0.0, 2.0]]        # Event 1: an inflation shock o = 2 in period 1
```

### Event 1: an inflation shock

```python
# kind: model
asad = load_model("asad.yaml", verbose=True)
event1 = simulate(asad)
event1.head(6).round(3)
```

```python
# kind: model
figs = plot(path_to_dir=WORK, data=event1.to_numpy(), variable_names=list(event1.columns),
            var_labels=asad.symbols["variables_labels"], header="Event 1: an inflation shock",
            sizes=(1, 2), figsize=(10, 4), show=False, save=False)
show(figs[0], "Snowdrop's chart of the inflation shock: inflation jumps to 3 percent and output falls 1 percent", snowdrop=True)
```

### Snowdrop and Chapter 13 agree

```python
# kind: model
def ch13_path(a_list, o_list, infl_start=2.0, infl_bar=2.0, b=2.0, m=0.5, nu=1.0):
    """Chapter 13's solution of (H.5)-(H.6), one period at a time; period 0 is the starting point."""
    rows = [(0.0, infl_start)]
    for t in range(len(a_list)):
        infl_prev = rows[-1][1]
        Y = (a_list[t] - b * m * (infl_prev + o_list[t] - infl_bar)) / (1 + b * m * nu)
        rows.append((Y, infl_prev + nu * Y + o_list[t]))
    return pd.DataFrame(rows, columns=["Ytil", "infl"])

no_shock = [0.0] * 20
check1 = ch13_path(no_shock, [2.0] + [0.0] * 19)
gap = event1.to_numpy() - check1.iloc[:len(event1)].to_numpy()   # same periods
print(f"Largest difference between Snowdrop and Chapter 13: {np.abs(gap).max():.1e}")
```

### Event 2: disinflation

```python
# kind: model
asad = load_model("asad.yaml")
set_values(asad, "variables", {"infl": 4.0})          # inflation starts at the old target
asad.options["shock_values"] = [[0.0, 0.0]]           # no shock
event2 = simulate(asad)
figs = plot(path_to_dir=WORK, data=event2.to_numpy(), variable_names=list(event2.columns),
            var_labels=asad.symbols["variables_labels"], header="Event 2: disinflation from 4 to 2 percent",
            sizes=(1, 2), figsize=(10, 4), show=False, save=False)
show(figs[0], "Disinflation: a recession of 1 percent brings inflation from 4 down to 2 percent", snowdrop=True)

check2 = ch13_path(no_shock, no_shock, infl_start=4.0)
print(f"Largest difference to Chapter 13: {np.abs(event2.to_numpy() - check2.iloc[:len(event2)].to_numpy()).max():.1e}")
```

### Event 3: a positive demand shock

```python
# kind: model
asad = load_model("asad.yaml")
asad.options["periods"] = list(range(1, 10))          # periods 1, 2, ..., 9
asad.options["shock_values"] = [[2.0, 0.0]] * 9      # a = 2 and o = 0 in each of them
event3 = simulate(asad)
figs = plot(path_to_dir=WORK, data=event3.to_numpy(), variable_names=list(event3.columns),
            var_labels=asad.symbols["variables_labels"], header="Event 3: a demand shock in periods 1-9",
            sizes=(1, 2), figsize=(10, 4), show=False, save=False)
show(figs[0], "A demand shock: output booms, inflation climbs toward 4 percent, then a recession follows", snowdrop=True)

check3 = ch13_path([2.0] * 9 + [0.0] * 11, no_shock)
print(f"Largest difference to Chapter 13: {np.abs(event3.to_numpy() - check3.iloc[:len(event3)].to_numpy()).max():.1e}")
```

```python
# kind: model
asad = load_model("asad.yaml")
set_values(asad, "parameters", {"m": 1.0})
simulate(asad).head(5).round(3)
```

```python
# kind: model
# Your turn: try it here

```

## H.7 The paper's example: a monetary policy model with expectations

### The model, read as economics

```python
# kind: model
g = 0.049
y_gap = np.linspace(-0.04, 0.03, 141)
fig, ax = book_figure()
ax.plot(100 * y_gap, 100 * y_gap, color=GRAY, linestyle="--", label="a linear Phillips curve: $y$")
ax.plot(100 * y_gap, 100 * (g**2 / (g - y_gap) - g), color=BLUE, label="the paper's term: $g^2/(g-y)-g$")
ax.set_title("The output gap enters the Phillips curve in a convex way")
ax.set_xlabel("output gap $y$, percent")
ax.set_ylabel("effect on inflation, before $p_2$")
ax.legend(loc="upper left")
show(fig, "The convex term equals the gap near zero but rises much faster for large positive gaps")
```

### The paper's listing and the package's file

### Solving with Newton's method

```python
# kind: model
paths = {}
for method in ["LBJ", "ABLR"]:
    jlmp = load_model("JLMP98.yaml", Solver=method)
    jlmp.options["periods"] = [1]
    jlmp.options["shock_values"] = [0.02]             # ey = 0.02: a 2 percent output shock in period 1
    (y, dates), text = quietly(driver.run, model=jlmp, Plot=False)
    paths[method] = np.asarray(y)
    print(method, "|", " | ".join(text.strip().splitlines()[-2:]))

print(f"Largest difference between the two methods: {np.abs(paths['LBJ'] - paths['ABLR']).max():.1e}")
```

### Replicating the paper's Fig. 1

```python
# kind: model
from snowdrop.src.utils.util import getExogenousSeries

jlmp = load_model("JLMP98.yaml", Solver="LBJ")
jlmp.options["periods"] = [1]
jlmp.options["shock_values"] = [0.02]                 # the 2 percent output shock in period 1
jlmp.symbolic.exog_data = {"exo": pd.Series([0.03, 0.0], index=[4, 5])}
jlmp.calibration["exogenous"] = getExogenousSeries(jlmp)
fig1 = simulate(jlmp)
(100 * fig1.iloc[:9]).round(2)                       # in percent, periods 0 to 8
```

```python
# kind: model
from snowdrop.src.numeric.solver.util import checkSolution

errors = checkSolution(jlmp, periods=jlmp.options["periods"], y=fig1.to_numpy())
print(f"LBJ: largest residual of the four equations: {np.abs(errors).max():.1e}")

jlmp_ablr = load_model("JLMP98.yaml", Solver="ABLR")
jlmp_ablr.options["periods"] = [1]
jlmp_ablr.options["shock_values"] = [0.02]
jlmp_ablr.symbolic.exog_data = {"exo": pd.Series([0.03, 0.0], index=[4, 5])}
jlmp_ablr.calibration["exogenous"] = getExogenousSeries(jlmp_ablr)
path_ablr = simulate(jlmp_ablr)
errors = checkSolution(jlmp_ablr, periods=jlmp_ablr.options["periods"], y=path_ablr.to_numpy())
print(f"ABLR: largest residual of the four equations: {np.abs(errors).max():.1e}")
```

```python
# kind: model
figs = plotDecomposition(path_to_dir=WORK, model=jlmp, y=fig1.to_numpy(), variables_names=list(fig1.columns),
                         decomp_variables=["PDOT", "RR", "RS", "Y"], periods=jlmp.options["periods"],
                         header="Shock to Output and Revision of Nominal Interest Rate", bPercent=True,
                         show=False, save=False)
show(figs[0], "Replication of Fig. 1 of the Snowdrop paper: contributions to inflation, the real and policy "
     "interest rates and the output gap", snowdrop=True)
```

### Reading a contribution chart

```python
# kind: model
from snowdrop.src.numeric.solver.util import decompose

T_fig = len(fig1)
parts, names = decompose(jlmp, fig1.to_numpy(), list(fig1.columns), "PDOT", T_fig, jlmp.options["periods"], False)
parts = 100 * pd.DataFrame(parts, index=fig1.index)  # in percent
parts["sum of the terms"] = parts.sum(axis=1)
parts["inflation"] = 100 * fig1["PDOT"]
parts.iloc[1:7].round(3)
```

```python
# kind: model
for shock in [0.02, -0.02]:
    jlmp = load_model("JLMP98.yaml")
    jlmp.options["periods"] = [1]
    jlmp.options["shock_values"] = [shock]
    path = simulate(jlmp)
    print(f"shock {shock:+.2f}: largest move of inflation {100 * path['PDOT'].abs().max():.3f} percent")
```

```python
# kind: model
# Your turn: try it here

```

## H.8 A real business cycle model

### The model

```python
# kind: model
print(open("RBC.yaml").read())
```

### The steady state by hand

```python
# kind: model
beta, gamma, delta, a_level = 0.99, 0.5, 0.03, 0.1
r_star = 1 / beta - 1
KY = gamma / (r_star + delta)
Y_star = a_level * KY ** (gamma / (1 - gamma))
K_star = KY * Y_star
C_star = Y_star - delta * K_star
steady = {"K": K_star, "r": r_star, "A": a_level, "Y": Y_star, "C": C_star}
pd.Series(steady).round(5)
```

```python
# kind: model
rbc = load_model("RBC.yaml")
(ss, growth), text = quietly(driver.findSteadyStateSolution, model=rbc)
comparison = pd.DataFrame({"by hand": pd.Series(steady), "Snowdrop": pd.Series(ss, index=rbc.symbols["variables"])})
comparison["difference, %"] = 100 * (comparison["Snowdrop"] / comparison["by hand"] - 1)
comparison.round(5)
```

```python
# kind: model
rbc = load_model("RBC.yaml")
set_values(rbc, "variables", steady)
(ss, growth), text = quietly(driver.findSteadyStateSolution, model=rbc)
print("Snowdrop's steady state, starting from the formula:", np.round(ss, 5))

rbc.options["shock_values"] = [[0.0]]                 # no shock
calm = simulate(rbc)
print(f"With no shock, the largest move away from the steady state: {np.abs(calm - calm.iloc[0]).to_numpy().max():.1e}")
```

### A technology shock under perfect foresight

```python
# kind: model
rbc = load_model("RBC.yaml")
set_values(rbc, "variables", steady)                  # start from the exact steady state
tfp = simulate(rbc)                                   # the file's shock: 0.1 in period 1
rbc_labels = {"K": "Capital", "r": "Interest rate (quarterly)", "A": "Technology", "Y": "Output", "C": "Consumption"}
figs = plot(path_to_dir=WORK, data=tfp.iloc[:61].to_numpy(), variable_names=list(tfp.columns), var_labels=rbc_labels,
            header="A technology shock in the RBC model (60 quarters)", sizes=(2, 3), figsize=(12, 6.5),
            show=False, save=False)
show(figs[0], "Snowdrop's chart of the RBC model after a technology shock: capital, the interest rate, "
     "technology, output and consumption", snowdrop=True)
```

```python
# kind: model
irf = 100 * (tfp / pd.Series(steady) - 1)            # percent deviations from the steady state
irf["r"] = 400 * (tfp["r"] - r_star)                 # percentage points, annual rate
irf = irf[["A", "Y", "C", "K", "r"]]
irf.iloc[[1, 2, 4, 8, 16, 40]].round(2)
```

```python
# kind: model
fig, ax = book_figure()
labels = {"Y": "output", "C": "consumption", "K": "capital", "A": "technology"}
colors = {"Y": BLUE, "C": TEAL, "K": GREEN, "A": GRAY}
for name in ["A", "Y", "C", "K"]:
    style = "--" if name == "A" else "-"
    ax.plot(irf.index[:41], irf[name].iloc[:41], color=colors[name], linestyle=style, label=labels[name])
ax.axhline(0, color=AXIS, linewidth=1, gid="rule")
ax.set_title("Impulse responses to a technology shock of 10 percent")
ax.set_xlabel("quarters after the shock")
ax.set_ylabel("percent deviation from the steady state")
ax.legend()
show(fig, "Output jumps with technology; consumption rises little but stays up; capital builds up slowly")
```

### How nonlinear is the model?

```python
# kind: model
fig, ax = book_figure()
sizes = [0.01, 0.1, 0.3, -0.3]
colors = [GRAY, BLUE, TEAL, RUST]
for k in range(len(sizes)):
    rbc = load_model("RBC.yaml")
    set_values(rbc, "variables", steady)
    rbc.options["shock_values"] = [[sizes[k]]]
    path = simulate(rbc)
    per_unit = 100 * (path["Y"] / Y_star - 1) / (100 * sizes[k])   # % response per 1% shock
    ax.plot(per_unit.index[:41], per_unit.iloc[:41], color=colors[k], label=f"shock of {100 * sizes[k]:+.0f}%")
ax.set_title("Output response per 1 percent of shock, for four shock sizes")
ax.set_xlabel("quarters after the shock")
ax.set_ylabel("percent per percent of shock")
ax.legend()
show(fig, "The responses to small shocks coincide; large positive and negative shocks give different responses per unit")
```

### Random shocks: one model, many histories

```python
# kind: model
text = open("RBC1.yaml").read().replace("mean: [-0.05,0.05]", "mean: [0.0, 0.0]")
open("RBC1_zero.yaml", "w").write(text)
print(text[text.find("options"):])
```

```python
# kind: model
rbc1 = load_model("RBC1_zero.yaml", anticipate=False)
set_values(rbc1, "variables", steady)
np.random.seed(2026)
(y, dates), text = quietly(driver.run, model=rbc1, Plot=False, anticipate=False)
print("Shape of the result (paths, periods, variables):", np.shape(y))
figs = plot(path_to_dir=WORK, data=np.asarray(y), variable_names=rbc1.symbols["variables"], Npaths=10,
            var_labels=rbc_labels, header="Ten histories of the RBC model with random shocks", sizes=(2, 3), figsize=(12, 6.5),
            show=False, save=False)
show(figs[0], "Ten simulated histories of output, consumption, capital, the interest rate and technology", snowdrop=True)
```

```python
# kind: model
rbc = load_model("RBC.yaml")
set_values(rbc, "parameters", {"rho": 0.95})
set_values(rbc, "variables", steady)          # the steady state does not depend on rho
path = simulate(rbc)
(100 * (path / pd.Series(steady) - 1))[["A", "Y", "C", "K"]].iloc[[1, 4, 8, 20]].round(2)
```

```python
# kind: model
# Your turn: try it here

```

## H.9 From model to data: state space and the Kalman filter

### The solved model is a state-space model

### A Kalman filter for one variable

```python
# kind: model
rho_true, sig_e, sig_u = 0.9, 1.0, 1.0
T_data = 200
rng = np.random.default_rng(2026)
s_true = np.zeros(T_data)
y_obs = np.zeros(T_data)
s_prev = 0.0
for t in range(T_data):
    s_true[t] = rho_true * s_prev + sig_e * rng.normal()    # equation (H.17)
    y_obs[t] = s_true[t] + sig_u * rng.normal()             # equation (H.18)
    s_prev = s_true[t]
print(f"Standard deviation of the state: {s_true.std():.2f}, of the data: {y_obs.std():.2f}")
```

```python
# kind: model
def kalman_filter(y, rho, sig_e, sig_u):
    """Equations (H.19)-(H.21) for the model (H.17)-(H.18); returns the filtered states and log L of (H.22)."""
    s_hat = 0.0                                    # the state's mean before any data
    P = sig_e**2 / (1 - rho**2)                    # and its long-run variance
    filtered = np.zeros(len(y))
    loglik = 0.0
    for t in range(len(y)):
        s_pred = rho * s_hat                       # 1. predict
        P_pred = rho**2 * P + sig_e**2
        v = y[t] - s_pred                          # 2. compare: forecast error and its variance
        F = P_pred + sig_u**2
        K = P_pred / F                             # 3. update with the Kalman gain
        s_hat = s_pred + K * v
        P = (1 - K) * P_pred
        filtered[t] = s_hat
        loglik = loglik - 0.5 * (np.log(2 * np.pi) + np.log(F) + v**2 / F)
    return filtered, loglik

filtered, loglik = kalman_filter(y_obs, rho_true, sig_e, sig_u)
print(f"Log-likelihood at the true parameters: {loglik:.2f}")
print(f"Typical error: data {np.std(y_obs - s_true):.2f}, filtered state {np.std(filtered - s_true):.2f}")
```

```python
# kind: model
fig, ax = book_figure()
periods = np.arange(1, 81)
ax.plot(periods, y_obs[:80], color=GRAY, linestyle="none", marker="o", markersize=3.5, label="data $y_t$")
ax.plot(periods, s_true[:80], color=TEAL, linewidth=1.6, label="true state $s_t$")
ax.plot(periods, filtered[:80], color=BLUE, linewidth=2.4, label="filtered state $\\hat{s}_{t|t}$")
ax.set_title("The Kalman filter recovers the state from noisy data (first 80 periods)")
ax.set_xlabel("period")
ax.legend(loc="upper left")
show(fig, "The filtered state follows the true state much more closely than the noisy data do")
```

```python
# kind: model
sig_u = 3.0
y_noisy = s_true + sig_u * np.random.default_rng(7).normal(size=T_data)
filtered_noisy, ll = kalman_filter(y_noisy, rho_true, sig_e, sig_u)
P = sig_e**2 / (1 - rho_true**2)
for t in range(T_data):                       # the gain does not depend on the data, only on the variances
    P_pred = rho_true**2 * P + sig_e**2
    K = P_pred / (P_pred + sig_u**2)
    P = (1 - K) * P_pred
print(f"Kalman gain with sig_u = 3: {K:.2f}")
sig_u = 1.0                                   # back to the baseline
```

```python
# kind: model
# Your turn: try it here

```

## H.10 Maximum likelihood from small pieces

### The likelihood of one parameter

```python
# kind: model
rho_grid = np.linspace(0.5, 0.99, 99)
loglik_grid = np.zeros(len(rho_grid))
for k in range(len(rho_grid)):
    filtered_k, loglik_grid[k] = kalman_filter(y_obs, rho_grid[k], sig_e, sig_u)
rho_best = rho_grid[np.argmax(loglik_grid)]

fig, ax = book_figure()
ax.plot(rho_grid, loglik_grid, color=BLUE)
ax.axvline(rho_true, color=GRAY, linestyle="--", label=f"true value {rho_true}")
ax.axvline(rho_best, color=RUST, label=f"maximum at {rho_best:.3f}")
ax.set_ylim(loglik_grid.max() - 40, loglik_grid.max() + 4)
ax.set_title("The log-likelihood of the persistence parameter")
ax.set_xlabel("$\\rho$")
ax.set_ylabel("log-likelihood")
ax.legend(loc="lower center")
show(fig, "The log-likelihood is highest near the true persistence of 0.9")
```

### Curvature and the standard error

```python
# kind: model
def negative_loglik_rho(rho):
    """Minus the log-likelihood (H.22) as a function of rho alone (the two sigmas stay at their true values)."""
    filtered_k, ll = kalman_filter(y_obs, rho, sig_e, sig_u)
    return -ll

result = optimize.minimize_scalar(negative_loglik_rho, bounds=(0.01, 0.999), method="bounded")
rho_hat = result.x
h = 1e-4
curvature = -(negative_loglik_rho(rho_hat + h) - 2 * negative_loglik_rho(rho_hat)
              + negative_loglik_rho(rho_hat - h)) / h**2
se = 1 / np.sqrt(-curvature)
print(f"Estimate {rho_hat:.4f}, standard error {se:.4f}")
print(f"95 percent interval: {rho_hat - 1.96 * se:.3f} to {rho_hat + 1.96 * se:.3f} (true value {rho_true})")
```

### All parameters at once, with a numerical optimizer

```python
# kind: model
def negative_loglik(theta):
    """Minus the log-likelihood (H.22) of theta = (rho, sig_e, sig_u)."""
    filtered_k, ll = kalman_filter(y_obs, theta[0], theta[1], theta[2])
    return -ll

result = optimize.minimize(negative_loglik, x0=[0.5, 0.5, 0.5], method="L-BFGS-B",
                           bounds=[(0.01, 0.999), (0.01, 10.0), (0.01, 10.0)])

def hessian(f, x, h=1e-4):
    """The matrix of second derivatives of f at x, by central differences."""
    n = len(x)
    H = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            e_i, e_j = np.eye(n)[i] * h, np.eye(n)[j] * h
            H[i, j] = (f(x + e_i + e_j) - f(x + e_i - e_j) - f(x - e_i + e_j) + f(x - e_i - e_j)) / (4 * h * h)
    return H

std_errors = np.sqrt(np.diag(np.linalg.inv(hessian(negative_loglik, result.x))))
pd.DataFrame({"true": [rho_true, sig_e, sig_u], "estimate": result.x, "std. error": std_errors},
             index=["rho", "sigma_e", "sigma_u"]).round(3)
```

```python
# kind: model
def negative_loglik_short(rho):
    """Minus the log-likelihood of the first 50 observations."""
    filtered_k, ll = kalman_filter(y_obs[:50], rho, sig_e, sig_u)
    return -ll
rho_short = optimize.minimize_scalar(negative_loglik_short, bounds=(0.01, 0.999), method="bounded").x
h = 1e-4
curv = -(negative_loglik_short(rho_short + h) - 2 * negative_loglik_short(rho_short) + negative_loglik_short(rho_short - h)) / h**2
print(f"Estimate {rho_short:.3f}, standard error {1 / np.sqrt(-curv):.3f}")
```

```python
# kind: model
# Your turn: try it here

```

## H.11 Estimating Ireland (2004) by maximum likelihood

### The model

### The data

```python
# kind: model
data = pd.read_csv("gpr_1948.csv", index_col=0, parse_dates=True)
print(data.index[0].date(), "to", data.index[-1].date(), "-", len(data), "quarters")
print("Averages at annual rates (percent):", (400 * data[["obsg", "obspie", "obsr"]].mean()).round(2).to_dict())
data.head()
```

```python
# kind: model
fig, axes = book_figure(1, 3, width=12, height=3.6)
series = [("obsg", "Output growth"), ("obspie", "Inflation"), ("obsr", "Interest rate")]
for k in range(3):
    column, title = series[k]
    axes[k].plot(data.index, 400 * data[column], color=SERIES[k * 2], linewidth=1.4)
    axes[k].set_title(title + ", % per year")
fig.suptitle("Ireland's data: the United States, 1948-2002", y=1.04)
show(fig, "U.S. output growth, inflation and the Treasury bill rate from 1948 to 2002")
```

### The model file

```python
# kind: model
text = open("Ireland2004.yaml").read()
print(text[text.find("measurement_equations"):text.find("labels")])
```

```python
# kind: model
fixes = {"a": "Preference shock", "a(-1)": "Lag of the preference shock", "e": "Cost-push shock",
         "e(-1)": "Lag of the cost-push shock", "epsa": "Innovation to preferences",
         "epse": "Innovation to the cost-push shock", "epsz": "Technology shock", "epsr": "Monetary policy shock"}
for key in fixes:
    pattern = r'(\n\s*' + re.escape(key) + r':\s*)"[^"]*"'
    text = re.sub(pattern, r'\g<1>"' + fixes[key] + '"', text, count=1)
open("ireland.yaml", "w").write(text)
print(text[text.find("labels"):text.find("options")])
```

### A first run

```python
# kind: model
DATA = os.path.join(WORK, "gpr_1948.csv")
ireland = load_model("ireland.yaml", Solver="Klein", Filter="Durbin_Koopman", Smoother="Durbin_Koopman",
                     Prior="Equilibrium", measurement_file_path=DATA)
first_try, out = estimate(ireland, estimate_ML=True)
print(f"\nLog-likelihood at the estimates: {first_try.attrs['log value']:.2f}")
```

### Starting from Ireland's estimates

```python
# kind: model
ireland_published = {"omega": 0.0617, "alphax": 0.0836, "alphapie": 0.0001, "rhopie": 0.3597,
                     "rhog": 0.2536, "rhox": 0.0347, "rhoa": 0.9470, "rhoe": 0.9625,
                     "std_epsa": 0.0405, "std_epse": 0.0012, "std_epsz": 0.0109, "std_epsr": 0.0031}
text = open("ireland.yaml").read()
for name in ireland_published:
    pattern = r"(\n\s*-\s*" + name + r",\s*)[0-9.e+-]+"
    text = re.sub(pattern, r"\g<1>" + str(ireland_published[name]), text, count=1)
open("ireland_start.yaml", "w").write(text)
print(text[text.find("estimated_parameters"):text.find("labels")])
```

```python
# kind: model
ireland = load_model("ireland_start.yaml", Solver="Klein", Filter="Durbin_Koopman", Smoother="Durbin_Koopman",
                     Prior="Equilibrium", measurement_file_path=DATA)
ml, out_ml = estimate(ireland, estimate_ML=True)
print(f"\nLog-likelihood at the estimates: {ml.attrs['log value']:.2f}")
print(f"Log-likelihood of the first run:  {first_try.attrs['log value']:.2f}")
```

### Our estimates next to Ireland's

```python
# kind: model
ireland_se = {"omega": 0.0634, "alphax": 0.1139, "alphapie": 0.0737, "rhopie": 0.0469, "rhog": 0.0391,
              "rhox": 0.0152, "rhoa": 0.0250, "rhoe": 0.0248, "std_epsa": 0.0157, "std_epse": 0.0003,
              "std_epsz": 0.0028, "std_epsr": 0.0003}
compare = pd.DataFrame({"Ireland (2004)": pd.Series(ireland_published), "his s.e.": pd.Series(ireland_se),
                        "ours": ml["estimate"], "our s.e.": ml["std. error"], "first run": first_try["estimate"]})
compare.round(4)
```

```python
# kind: model
names = list(ireland_published)
greek = {"omega": "$\\omega$", "alphax": "$\\alpha_x$", "alphapie": "$\\alpha_\\pi$", "rhopie": "$\\rho_\\pi$",
         "rhog": "$\\rho_g$", "rhox": "$\\rho_x$", "rhoa": "$\\rho_a$", "rhoe": "$\\rho_e$",
         "std_epsa": "$\\sigma_a$", "std_epse": "$\\sigma_e$", "std_epsz": "$\\sigma_z$", "std_epsr": "$\\sigma_r$"}
fig, axes = book_figure(1, 2, width=12, height=4.6)
groups = [names[:8], names[8:]]
scales = [1, 100]                                   # shock standard deviations in percent
for k in range(2):
    pos = np.arange(len(groups[k]))
    est = scales[k] * compare.loc[groups[k], "ours"]
    err = scales[k] * 1.96 * compare.loc[groups[k], "our s.e."]
    axes[k].errorbar(pos - 0.12, est, yerr=err, fmt="o", color=BLUE, capsize=3, label="ours, ±1.96 s.e.")
    axes[k].plot(pos + 0.12, scales[k] * compare.loc[groups[k], "Ireland (2004)"], "D", color=RUST, label="Ireland (2004)")
    axes[k].set_xticks(pos)
    axes[k].set_xticklabels([greek[n] for n in groups[k]])
axes[0].set_title("Coefficients")
axes[1].set_title("Shock standard deviations, %")
axes[0].legend(loc="upper left")
show(fig, "Our maximum likelihood estimates with 95 percent intervals, next to Ireland's estimates")
```

### Why the two runs differ: a flat likelihood

### What the estimated model says

```python
# kind: model
smoothed = np.asarray(out_ml[0])[1]                 # [0] holds the filtered values, [1] the smoothed ones
dates = list(out_ml[1])
measured = data[["obs_g", "obs_pie", "obs_r"]]
labels = {"y": "Output", "x": "Output gap", "r": "Interest rate", "g": "Output growth", "pie": "Inflation",
          "a": "Preference shock", "e": "Cost-push shock"}
figs = plot(path_to_dir=WORK, data=smoothed[1:], variable_names=ireland.symbols["variables"], meas_values=measured,
            meas_variables=list(measured.columns), output_variables=["g", "pie", "r", "x", "a", "e"],
            var_labels=labels, rng=dates, rng_meas=list(measured.index), sizes=(3, 2), figsize=(12, 9),
            header="Ireland (2004) estimated: data (dots) and smoothed variables", show=False, save=False)
show(figs[0], "The smoothed output gap, preference shock and cost-push shock over 1948-2002, with the observed "
     "series", snowdrop=True)
```

## H.12 Bayesian estimation: priors and the posterior mode

### Bayes' rule with one parameter

```python
# kind: model
y_short = y_obs[:40]
m_prior, s_prior = 0.5, 0.15
k = m_prior * (1 - m_prior) / s_prior**2 - 1
a_prior, b_prior = m_prior * k, (1 - m_prior) * k

rho_grid = np.linspace(0.01, 0.99, 197)
log_prior = stats.beta.logpdf(rho_grid, a_prior, b_prior)
log_lik = np.zeros(len(rho_grid))
for j in range(len(rho_grid)):
    filtered_j, log_lik[j] = kalman_filter(y_short, rho_grid[j], sig_e, sig_u)
log_post = log_lik + log_prior                       # equation (H.30)

def density(log_values):
    """Turn log values on the grid into a density that integrates to one."""
    values = np.exp(log_values - log_values.max())
    return values / (values.sum() * (rho_grid[1] - rho_grid[0]))

print(f"Prior mean {m_prior}, maximum likelihood {rho_grid[log_lik.argmax()]:.3f}, "
      f"posterior mode {rho_grid[log_post.argmax()]:.3f}")
```

```python
# kind: model
fig, ax = book_figure()
ax.plot(rho_grid, density(log_prior), color=GRAY, linestyle="--", label="prior")
ax.plot(rho_grid, density(log_lik), color=TEAL, label="likelihood (scaled)")
ax.plot(rho_grid, density(log_post), color=BLUE, linewidth=3, label="posterior")
ax.axvline(rho_true, color=AXIS, linewidth=1, gid="rule")
ax.set_title("Prior, likelihood and posterior of the persistence parameter (40 observations)")
ax.set_xlabel("$\\rho$ (the thin line is the true value, 0.9)")
ax.set_ylabel("density")
ax.legend(loc="upper left")
show(fig, "The posterior lies between the prior and the likelihood, closer to the more precise of the two")
```

### The posterior mode of Ireland's model, with the file's priors

```python
# kind: model
ireland = load_model("ireland_start.yaml", Solver="Klein", Filter="Durbin_Koopman", Smoother="Durbin_Koopman",
                     Prior="Equilibrium", measurement_file_path=DATA)
file_priors = ireland.priors                        # name -> distribution and its parameters
post_file, out_post = estimate(ireland, estimate_Posterior=True)
print(f"\nLog-likelihood plus log-prior at the mode: {post_file.attrs['log value']:.2f}")
```

```python
# kind: helper
# @title Helper code: prior densities and the prior-versus-estimates charts
from snowdrop.src.utils.distributions import pdf, getHyperParameters

def prior_density(prior, x):
    """Snowdrop's prior density of one parameter at the points x, as estimate() evaluates it."""
    distribution = prior["distribution"]
    pars = np.array(prior["parameters"], dtype=float)
    if not distribution.endswith("_hp"):
        pars[3], pars[4] = getHyperParameters(distr=distribution, mean=pars[3], std=pars[4])
    values = np.zeros(len(x))
    for i in range(len(x)):
        values[i] = pdf(distribution, x[i], pars)[0]
    return values

def prior_panels(priors, estimates, title):
    """One panel per parameter: the prior density and vertical lines for the estimates {label: Series}."""
    fig, axes = book_figure(3, 4, width=13, height=8.4)
    styles = [("--", RUST), ("-", BLUE), ("-", TEAL)]
    for k in range(len(names)):
        name, ax = names[k], axes[k]
        lower, upper, mean, sd = [float(v) for v in priors[name]["parameters"][1:5]]
        values = [float(est[name]) for est in estimates.values()]
        lo = max(lower, min(mean - 3 * sd, min(values) * 0.7))
        hi = min(upper, max(mean + 3 * sd, max(values) * 1.3), 5 * max(max(values), mean))
        x = np.linspace(lo, hi, 300)
        ax.fill_between(x, prior_density(priors[name], x), color=GRAY, alpha=0.35, linewidth=0)
        j = 0
        for label, est in estimates.items():
            ax.axvline(float(est[name]), linestyle=styles[j][0], color=styles[j][1], label=label)
            j += 1
        ax.set_title(greek[name] + "  (" + priors[name]["distribution"].replace("_pdf", "") + ")", fontsize=11)
        ax.set_yticks([])
        ax.tick_params(axis="x", labelsize=8)
    axes[0].legend(fontsize=8, loc="upper left")
    fig.tight_layout(h_pad=2.6)
    fig.suptitle(title, y=1.02)
    return fig
```

```python
# kind: model
fig = prior_panels(file_priors, {"maximum likelihood": ml["estimate"], "posterior mode": post_file["estimate"]},
                   "The file's normal priors (shaded), the ML estimates and the posterior modes")
show(fig, "Twelve panels: each parameter's prior density with its maximum likelihood estimate and posterior mode")
```

```python
# kind: model
compare = pd.DataFrame({"prior mean": [float(file_priors[n]["parameters"][3]) for n in names],
                        "prior s.d.": [float(file_priors[n]["parameters"][4]) for n in names],
                        "max. likelihood": ml["estimate"], "posterior mode": post_file["estimate"],
                        "posterior s.e.": post_file["std. error"]}, index=names)
compare.round(4)
```

### A conventional set of priors

```python
# kind: model
conventional = """estimated_parameters:
    - omega,    0.0617, 1.e-7, 1,      beta_pdf,       0.20,  0.10
    - alphax,   0.0836, 1.e-7, 1,      beta_pdf,       0.10,  0.05
    - alphapie, 0.05,   1.e-7, 1,      beta_pdf,       0.10,  0.05
    - rhopie,   0.3597, 1.e-7, 1,      gamma_pdf,      0.30,  0.10
    - rhog,     0.2536, 1.e-7, 1,      gamma_pdf,      0.30,  0.10
    - rhox,     0.0347, 1.e-7, 1,      gamma_pdf,      0.10,  0.05
    - rhoa,     0.9470, 1.e-7, 0.9999, beta_pdf,       0.85,  0.10
    - rhoe,     0.9625, 1.e-7, 0.9999, beta_pdf,       0.85,  0.10
    - std_epsa, 0.0405, 1.e-7, 0.2,    inv_gamma1_pdf, 0.03,  0.03
    - std_epse, 0.0012, 1.e-7, 0.02,   inv_gamma1_pdf, 0.002, 0.002
    - std_epsz, 0.0109, 1.e-7, 0.1,    inv_gamma1_pdf, 0.01,  0.01
    - std_epsr, 0.0031, 1.e-7, 0.05,   inv_gamma1_pdf, 0.003, 0.003

"""
text = open("ireland.yaml").read()
text = text[:text.find("estimated_parameters:")] + conventional + text[text.find("labels:"):]
open("ireland_conventional.yaml", "w").write(text)
```

```python
# kind: model
ireland = load_model("ireland_conventional.yaml", Solver="Klein", Filter="Durbin_Koopman",
                     Smoother="Durbin_Koopman", Prior="Equilibrium", measurement_file_path=DATA)
conv_priors = ireland.priors
post_conv, out_conv = estimate(ireland, estimate_Posterior=True)
print(f"\nLog-likelihood plus log-prior at the mode: {post_conv.attrs['log value']:.2f}")
```

```python
# kind: model
fig = prior_panels(conv_priors, {"maximum likelihood": ml["estimate"], "posterior mode": post_conv["estimate"]},
                   "Conventional priors (shaded), the ML estimates and the posterior modes")
show(fig, "Twelve panels: the beta, gamma and inverse gamma priors with the ML estimates and posterior modes")
```

### How the posterior mode moves

```python
# kind: model
summary = pd.DataFrame({"max. likelihood": ml["estimate"], "posterior, file's priors": post_file["estimate"],
                        "posterior, conventional": post_conv["estimate"],
                        "prior s.d.": [float(conv_priors[n]["parameters"][4]) for n in names],
                        "posterior s.e.": post_conv["std. error"]}, index=names)
summary["s.e. / prior s.d."] = summary["posterior s.e."] / summary["prior s.d."]
summary.round(4)
```

```python
# kind: model
text = open("ireland_conventional.yaml").read()
text = text.replace("rhopie,   0.3597, 1.e-7, 1,      gamma_pdf,      0.30,  0.10",
                    "rhopie,   0.3597, 1.e-7, 1,      gamma_pdf,      0.50,  0.05")
open("ireland_tight.yaml", "w").write(text)
ireland = load_model("ireland_tight.yaml", Solver="Klein", Filter="Durbin_Koopman", Smoother="Durbin_Koopman",
                     Prior="Equilibrium", measurement_file_path=DATA)
post_tight, out_tight = estimate(ireland, estimate_Posterior=True)
```

```python
# kind: model
# Your turn: try it here

```

## H.13 Going further

### Sampling the whole posterior

### The Kalman smoother and historical decompositions

### The paper's epidemic model, and the Smets–Wouters model

### Your own data

### Other model files and other tools

### Common errors and how to fix them

### Where to learn more

## Concluding remarks
