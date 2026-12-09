# Code: I. The DSGE Model of Smets and Wouters

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/appI-the-dsge-model-of-smets-and-wouters.html

## Learning goals

## A map of the appendix

## I.1 From Chapter 15 to an estimated model

## I.2 Setup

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
import matplotlib.pyplot as plt             # charts
import yaml                                 # reads and writes model files
from IPython.display import HTML, display

sys.modules["cupy"] = None                  # no GPU library: Snowdrop uses the CPU
WORK = os.path.abspath("dsge")              # our work folder: model files and Snowdrop's output
os.makedirs(WORK, exist_ok=True)
os.environ["PLATFORM_OUTPUT_FOLDER"] = os.path.join(WORK, "output")

import snowdrop.src                         # importing Snowdrop moves Python into its own folder ...
from snowdrop.src import driver             # driver: importModel, run, ...
from snowdrop.src.numeric.solver.util import checkSolution
os.chdir(WORK)                              # ... so we move back to ours
print("Working in:", os.getcwd())
```

```python
# kind: model
SUPP = os.path.abspath(os.path.join(os.path.dirname(snowdrop.src.__file__), "..", "..", "supplements"))
SW_FILE = os.path.join(SUPP, "models", "COVID19", "sw_model.yaml")
shutil.copy(SW_FILE, WORK)
print("Copied:", SW_FILE)
print("Size:", os.path.getsize(SW_FILE), "bytes,", len(open(SW_FILE).read().splitlines()), "lines")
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
# @title Helper code: run Snowdrop quietly
ANSI = re.compile(r"\x1b\[[0-9;]*m")              # Snowdrop prints colored text; we strip the colors

def quietly(function, *args, **kwargs):
    """Call a Snowdrop function and keep its printout; return (result, text)."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        result = function(*args, **kwargs)
    return result, ANSI.sub("", buf.getvalue())
```

## I.3 The model, equation by equation

### The parameters

### Demand: the resource constraint, consumption and investment

### Supply: production and capital

### Prices: the New Keynesian Phillips curve

### Wages: the wage Phillips curve

### Policy: a Taylor rule with an output gap

### Shocks

```python
# kind: model
# The estimates of Smets and Wouters (2007, Table 1): the posterior mode, in the file's names.
# Values from the mode file of the published replication (usmodel_mode.mat), rounded to 4 decimals.
SW_MODE = {
    "csadjcost": 5.4882, "csigma": 1.3952, "chabb": 0.7124, "cprobw": 0.7375, "csigl": 1.9199,
    "cprobp": 0.6563, "cindw": 0.5920, "cindp": 0.2284, "czcap": 0.5472, "cfc": 1.6150,
    "crpi": 2.0295, "crr": 0.8153, "cry": 0.0847, "crdy": 0.2229,
    "constepinf": 0.8180, "constebeta": 0.1607, "constelab": -0.1031, "ctrend": 0.4320, "calfa": 0.1928,
    # shock processes: persistence, moving-average terms, and the effect of TFP surprises on spending
    "crhoa": 0.9588, "crhob": 0.1824, "crhog": 0.9762, "crhoqs": 0.7096, "crhoms": 0.1271,
    "crhopinf": 0.9038, "crhow": 0.9719, "cmap": 0.7449, "cmaw": 0.8881, "cgy": 0.5261,
}
# The estimated standard deviations of the seven surprises (percent; inflation and the rate per quarter)
SW_SD = {"ea": 0.4518, "eb": 0.2425, "eg": 0.5200, "eqs": 0.4501, "em": 0.2398, "epinf": 0.1411, "ew": 0.2444}

# Two combinations that we will meet again: the habit weight c1 and the interest-rate weight c3 of (I.2)
gamma = 1 + SW_MODE["ctrend"] / 100
h, sigma_c = SW_MODE["chabb"], SW_MODE["csigma"]
c1 = (h / gamma) / (1 + h / gamma)
c3 = (1 - h / gamma) / (sigma_c * (1 + h / gamma))
print(f"gamma = {gamma:.4f}: trend growth of {4 * (gamma - 1) * 100:.2f} percent a year")
print(f"c1 = {c1:.3f}: weight of last quarter's consumption in (I.2)")
print(f"c3 = {c3:.3f}: response of consumption to a 1-point rise in the quarterly real rate")
print(f"Half-life of a TFP shock: {np.log(0.5) / np.log(SW_MODE['crhoa']):.1f} quarters")
```

```python
# kind: model
for h_try in [0.0, 0.71, 0.9]:
    c1_try = (h_try / gamma) / (1 + h_try / gamma)
    c3_try = (1 - h_try / gamma) / (sigma_c * (1 + h_try / gamma))
    print(f"h = {h_try}: c1 = {c1_try:.3f}, c3 = {c3_try:.3f}")
```

```python
# kind: model
# Your turn: try it here

```

## I.4 Reading the model file with care

```python
# kind: model
text = open(os.path.join(WORK, "sw_model.yaml"), newline="").read()
print("Line endings: Windows (\\r\\n)" if "\r\n" in text else "Line endings: Unix (\\n)")
text = text.replace("\r\n", "\n")                     # use one kind of line ending
print("\n".join(text.splitlines()[:44]))
```

### What the file changes, and what it leaves out

```python
# kind: model
model_dict = yaml.safe_load(text)                      # a model file is a dictionary of blocks
print("Blocks:", list(model_dict))
cal = model_dict["calibration"]
table = pd.DataFrame({"in the file": {k: cal.get(k) for k in SW_MODE}, "Smets-Wouters estimate": SW_MODE})
table["in the file"] = pd.to_numeric(table["in the file"])
table["differs"] = (table["in the file"] - table["Smets-Wouters estimate"]).abs() > 0.005
print(f"{table['differs'].sum()} of {len(table)} values differ from the published estimates")
table
```

```python
# kind: model
print("cbeta in the file:", cal["cbeta"], "  1/(1+constebeta/100) =", round(1 / (1 + cal["constebeta"] / 100), 4))
print("Starting values of the growth rates:", {k: cal[k] for k in ["dy", "dc", "dinve", "dw"]})
print("A line of the estimation block:", model_dict["estimated_parameters"][11])
```

### Our corrected copy

```python
# kind: model
FIX = [("cikbar*cgamma**2*csadjcost*qs", "cikbar*(1+cbetabar*cgamma)*cgamma**2*csadjcost*qs"),        # sticky economy
       ("(cikbar)*(cgamma**2*csadjcost)*qs", "(cikbar)*(1+cbetabar*cgamma)*(cgamma**2*csadjcost)*qs")]  # flexible economy

def write_sw(values=None, fixed=True, file="sw_ours.yaml"):
    """Write a Smets-Wouters model file: the published estimates, changed by `values`; return its path."""
    d = yaml.safe_load(text)
    d.pop("estimated_parameters")                      # not used, and Snowdrop cannot read it
    d["calibration"].update(SW_MODE)                   # the published estimates
    d["calibration"]["cbeta"] = "1/(1+constebeta/100)" # the discount factor follows constebeta
    for name in ["dy", "dc", "dinve", "dw"]:
        d["calibration"][name] = 0                     # deviations start at 0
    d["calibration"].update(values or {})              # our own changes, if any
    if fixed:                                          # restore the factor (1 + beta*gamma) of equation (I.6)
        eqs = "\n".join(d["equations"])
        for old, new in FIX:
            assert eqs.count(old) == 1, old            # stop if the file is not what we expect
            eqs = eqs.replace(old, new)
        d["equations"] = eqs.split("\n")
    path = os.path.join(WORK, file)
    with open(path, "w") as f:
        yaml.safe_dump(d, f, sort_keys=False, width=10_000)
    return path

def load_sw(values=None, fixed=True, solver="AndersonMoore", file="sw_ours.yaml"):
    """Write the model file and read it with Snowdrop (the linear solver is chosen here)."""
    model, report = quietly(driver.importModel, fname=write_sw(values, fixed, file), Solver=solver)
    return model

sw = load_sw()
P = dict(zip(sw.symbols["parameters"], sw.calibration["parameters"]))
print(f"{len(sw.symbols['variables'])} variables, {len(sw.symbols['shocks'])} shocks, "
      f"{len(sw.symbols['parameters'])} parameters")
print("Derived values:", {k: round(P[k], 4) for k in ["cbetabar", "ccy", "ciy", "crkky", "cikbar"]})
```

## I.5 Solving the model and the impulse response function

### An impulse response, in the textbook's units

```python
# kind: model
NAMES = {"y": "GDP", "c": "consumption", "inve": "investment", "lab": "hours", "w": "real wage",
         "pinf": "inflation", "r": "interest rate", "zcap": "utilization", "kp": "capital",
         "yf": "flexible-price GDP", "labf": "flexible-price hours"}
ANNUAL = ["pinf", "r"]                                  # quarterly rates: multiply by 4

def irf(model, shock, size, T=40):
    """Response to a shock of `size` in quarter 1, for T quarters, in the textbook's units."""
    shocks = model.symbols["shocks"]
    values = [0.0] * len(shocks)
    values[shocks.index(shock)] = size
    model.options["periods"] = [1]                     # the shock hits in period 1 only
    model.options["shock_values"] = [values]
    (y, dates), report = quietly(driver.run, model=model, Plot=False)
    table = pd.DataFrame(np.asarray(y)[1:T + 1], columns=model.symbols["variables"])
    for name in ANNUAL:
        table[name] = 4 * table[name]
    table = table[list(NAMES)].rename(columns=NAMES)
    table.index = range(1, T + 1)                       # quarter 1 is the quarter of the shock
    table.index.name = "quarter"
    return table

mp = irf(sw, "em", 0.25)
mp.iloc[[0, 1, 2, 3, 7, 19], :9].round(3)      # the first nine columns
```

### Checking the solution

```python
# kind: model
def max_residual(model, shock, size):
    """The largest equation residual along a simulated path."""
    shocks = model.symbols["shocks"]
    values = [0.0] * len(shocks); values[shocks.index(shock)] = size
    model.options["periods"] = [1]; model.options["shock_values"] = [values]
    (y, dates), report = quietly(driver.run, model=model, Plot=False)
    errors = checkSolution(model, periods=model.options["periods"], y=np.asarray(y))
    return float(np.max(np.abs(np.asarray(errors))))

sw_klein = load_sw(solver="Klein", file="sw_klein.yaml")
check = pd.DataFrame({
    "largest residual": [max_residual(sw, "em", 0.25), max_residual(sw_klein, "em", 0.25)],
    "consumption, quarter 4": [irf(sw, "em", 0.25)["consumption"][4], irf(sw_klein, "em", 0.25)["consumption"][4]],
}, index=["Anderson-Moore", "Klein"])
check
```

## I.6 A monetary policy shock

### Fig. 1: The response of GDP to a monetary policy shock

```python
# kind: model
fig, ax = book_figure(width=8.0, height=4.4)
gdp = mp["GDP"].iloc[:20]
ax.plot(gdp.index, gdp, color=BLUE)
ax.axhline(0, color=AXIS, linewidth=1, linestyle="--", gid="rule")
low = gdp.idxmin()
ax.plot([1, low], [gdp[1], gdp[low]], "o", color=BLUE)
ax.annotate(f"quarter 1: {gdp[1]:.2f}", (1, gdp[1]), xytext=(2.2, gdp[1] - 0.02), color=INK)
ax.annotate(f"largest fall, quarter {low}: {gdp[low]:.2f}", (low, gdp[low]), xytext=(low + 1.2, gdp[low] - 0.02), color=INK)
ax.set_xlim(0, 20.5); ax.set_ylim(-0.45, 0.05); ax.set_xticks([1, 4, 8, 12, 16, 20])
ax.set_title(f"After a 1-point rise in the funds rate, GDP falls most in quarter {low}, by {abs(gdp[low]):.2f} percent")
ax.set_xlabel("quarters after the shock"); ax.set_ylabel("percent change in GDP")
show(fig, "Impulse response of GDP to a 1 percentage point monetary policy shock in the Smets-Wouters model: "
     "GDP falls about 0.2 percent at once and most in quarter 4, then recovers over five years")
```

```python
# kind: model
compare = pd.DataFrame({
    "Jones (2024)": ["about -0.2", "about -0.33", "3 to 4", "mostly gone"],
    "this model": [f"{gdp[1]:.2f}", f"{gdp.min():.2f}", f"{gdp.idxmin()}", f"{gdp[20]:.2f} (quarter 20)"],
}, index=["GDP in quarter 1 (%)", "largest fall (%)", "quarter of the largest fall", "after 5 years"])
compare
```

### Fig. 2: The dynamic effects of a monetary policy shock

```python
# kind: model
PANELS = [("GDP", "GDP"), ("consumption", "Consumption"), ("hours", "Hours worked"), ("inflation", "Inflation")]

def four_panels(runs, title, alt, T=20, panels=PANELS, legend=True):
    """Draw 2x2 impulse responses. runs: list of (label, table, color, linestyle)."""
    many = legend and len(runs) > 1
    fig, axes = book_figure(2, 2, width=10.0, height=7.0 if many else 6.6)
    for ax, (column, name) in zip(axes, panels):
        for label, table, color, style in runs:
            ax.plot(table.index[:T], table[column].iloc[:T], color=color, linestyle=style, label=label)
        ax.axhline(0, color=AXIS, linewidth=1, linestyle="--", gid="rule")
        low, high = ax.get_ylim()                       # keep the zero line off the edges
        pad = 0.08 * (high - low)
        ax.set_ylim(min(low, -pad), max(high, pad))
        ax.set_title(name)
        ax.set_xlim(0, T + 0.5)
        ax.set_ylabel("percentage points, annual rate" if column in ("inflation", "interest rate")
                      else "percent change", fontsize=9.5)
    for ax in axes[2:]:
        ax.set_xlabel("quarters after the shock")
    fig.suptitle(title, fontsize=13, color=INK)
    if many:                                            # one legend, in a strip under the title
        fig.tight_layout(rect=[0, 0, 1, 0.92])
        strip = fig.add_axes([0.0, 0.905, 1.0, 0.04])
        strip.axis("off")
        strip.legend(*axes[0].get_legend_handles_labels(), loc="center", ncol=min(len(runs), 4), fontsize=9.5)
    else:
        fig.tight_layout()
    show(fig, alt)

four_panels([("monetary policy shock", mp, BLUE, "-")],
            "A 1-point rise in the funds rate lowers GDP, consumption, hours and inflation",
            "Four impulse responses to a monetary policy shock: GDP, consumption and hours fall, with a trough "
            "after about a year; inflation falls by about 0.2 points")
```

```python
# kind: model
peak = mp.iloc[:20].min()
print(f"Largest fall: GDP {peak['GDP']:.2f}%, consumption {peak['consumption']:.2f}%, "
      f"hours {peak['hours']:.2f}%, inflation {peak['inflation']:.2f} points")
print(f"Quarters in which inflation is below -0.15 points: {(mp['inflation'] < -0.15).sum()}")
print(f"The funds rate itself rises by {mp['interest rate'][1]:.2f} points in quarter 1, "
      f"{mp['interest rate'][3]:.2f} in quarter 3")
```

```python
# kind: model
sw_persistent = load_sw({"crhoms": 0.5})
gdp_p = irf(sw_persistent, "em", 0.25)["GDP"].iloc[:20]
print(f"Largest fall {gdp_p.min():.2f}% in quarter {gdp_p.idxmin()}")
```

```python
# kind: model
# Your turn: try it here

```

## I.7 A TFP shock

### Fig. 3: The dynamic effects of a TFP shock

```python
# kind: model
tfp = irf(sw, "ea", 1.0)
four_panels([("TFP shock", tfp, BLUE, "-")],
            "A 1 percent rise in TFP raises GDP by more than 1 percent, but hours fall at first",
            "Four impulse responses to a TFP shock: GDP rises to about 1.5 percent after two years, consumption "
            "less; hours fall at first and turn positive after about 6 quarters; inflation falls")
```

```python
# kind: model
first_positive = tfp.index[(tfp["hours"] > 0)][0]
print(f"GDP: {tfp['GDP'][1]:.2f}% at once, largest {tfp['GDP'].max():.2f}% in quarter {tfp['GDP'].idxmax()}")
print(f"Consumption: {tfp['consumption'][1]:.2f}% at once, largest {tfp['consumption'].max():.2f}%")
print(f"Hours: {tfp['hours'][1]:.2f}% at once; first above zero in quarter {first_positive}")
print(f"Inflation: {tfp['inflation'][1]:.2f} points at once")
```

### Fig. 4: Ten years after a TFP shock

```python
# kind: model
long_panels = [("GDP", "GDP"), ("consumption", "Consumption"), ("investment", "Investment"), ("capital", "Capital stock")]
four_panels([("TFP shock", tfp, BLUE, "-")],
            "Over ten years, capital builds up and keeps GDP high while TFP returns to normal",
            "Impulse responses to a TFP shock over 40 quarters: GDP, consumption, investment and the capital stock",
            T=40, panels=long_panels)
```

```python
# kind: model
tfp_perm = irf(load_sw({"crhoa": 0.99}), "ea", 1.0)
tfp_perm[["GDP", "consumption", "hours"]].iloc[[0, 3, 7, 19]].round(2)
```

```python
# kind: model
# Your turn: try it here

```

## I.8 A rise in government purchases

### Fig. 5: The dynamic effects of a rise in government purchases

```python
# kind: model
gov = irf(sw, "eg", 1.0)
four_panels([("government purchases shock", gov, BLUE, "-")],
            "Purchases of 1 percent of GDP raise GDP and hours and crowd out consumption",
            "Four impulse responses to a government purchases shock: GDP rises about 1 percent and hours about "
            "0.65 percent; consumption falls slowly to about -0.5 percent; inflation barely moves")
```

```python
# kind: model
g_path = SW_MODE["crhog"] ** np.arange(40)             # purchases: 1, rho_g, rho_g^2, ... percent of GDP
for quarters in [1, 4, 8, 20]:
    cumulative = gov["GDP"].iloc[:quarters].sum() / g_path[:quarters].sum()
    print(f"Multiplier over {quarters:2d} quarters: {cumulative:.2f}")
print(f"Consumption: {gov['consumption'][1]:.2f}% at once, {gov['consumption'].iloc[:20].min():.2f}% at its lowest")
print(f"Inflation: at most {gov['inflation'].iloc[:20].abs().max():.2f} points")
```

```python
# kind: model
gov_short = irf(load_sw({"crhog": 0.5}), "eg", 1.0)
gov_short[["GDP", "consumption", "hours"]].iloc[[0, 1, 3, 7]].round(2)
```

```python
# kind: model
# Your turn: try it here

```

## I.9 A financial friction shock

### Fig. 6: The dynamic effects of a financial friction shock

```python
# kind: model
risk_book = irf(sw, "eb", -0.25)                       # a shock of 0.25 to the file's b: the textbook's chart
risk_1pt = irf(sw, "eb", -0.25 * c3)                   # a wedge of 1 point at an annual rate
print(f"The solid line is a wedge of {0.25 / c3:.2f} points per quarter ({4 * 0.25 / c3:.1f} at an annual rate)")
four_panels([("b = -0.25 in the file's units (the textbook's chart)", risk_book, BLUE, "-"),
             ("a wedge of 1 point at an annual rate", risk_1pt, TEAL, "--")],
            "A higher risk premium lowers consumption most",
            "Four impulse responses to a risk premium shock, in two sizes: GDP, consumption and hours fall at once "
            "and recover within about three years; consumption falls most; inflation falls a little")
```

```python
# kind: model
compare = pd.DataFrame({"Jones (2024), read off the chart": [-0.47, -0.55, -0.31, -0.12],
                        "b = -0.25": risk_book.iloc[0][["GDP", "consumption", "hours", "inflation"]].round(2).values,
                        "1-point wedge": risk_1pt.iloc[0][["GDP", "consumption", "hours", "inflation"]].round(2).values},
                       index=["GDP (%)", "consumption (%)", "hours (%)", "inflation (points)"])
compare
```

```python
# kind: model
risk_long = irf(load_sw({"crhob": 0.7}), "eb", -0.25 * c3)
print(f"Largest fall in GDP: {risk_long['GDP'].min():.2f}% in quarter {risk_long['GDP'].idxmin()}")
```

```python
# kind: model
# Your turn: try it here

```

## I.10 The shocks that Chapter 15 does not show

### Fig. 7: An investment-specific technology shock

```python
# kind: model
inv = irf(sw, "eqs", SW_SD["eqs"])
inv_panels = [("GDP", "GDP"), ("investment", "Investment"), ("consumption", "Consumption"), ("inflation", "Inflation")]
four_panels([("investment-specific shock", inv, BLUE, "-")],
            "More efficient investment raises investment and GDP; consumption follows later",
            "Impulse responses to an investment-specific technology shock: investment rises about 3 percent, GDP "
            "about 0.6 percent; consumption rises slowly; inflation rises a little",
            panels=inv_panels)
```

### Fig. 8: Price and wage markup shocks

```python
# kind: model
price = irf(sw, "epinf", SW_SD["epinf"])
wage = irf(sw, "ew", SW_SD["ew"])
markup_panels = [("GDP", "GDP"), ("inflation", "Inflation"), ("real wage", "Real wage"), ("hours", "Hours worked")]
four_panels([("price markup shock", price, BLUE, "-"), ("wage markup shock", wage, TEAL, "-")],
            "Markup shocks raise inflation and lower output: the cost shocks of Chapter 13",
            "Impulse responses to typical price and wage markup shocks: inflation rises and GDP and hours fall; "
            "the real wage falls after a price markup shock and rises after a wage markup shock",
            T=40, panels=markup_panels)
```

```python
# kind: model
for rpi in [1.5, 3.0]:
    p = irf(load_sw({"crpi": rpi}), "epinf", SW_SD["epinf"])
    print(f"r_pi = {rpi}: inflation in quarter 1 {p['inflation'][1]:.2f}, "
          f"largest fall in GDP {p['GDP'].min():.2f}%")
```

```python
# kind: model
# Your turn: try it here

```

## I.11 Which frictions matter? Experiments

```python
# kind: model
def experiment(parameter, values, shock, size):
    """Impulse responses to one shock for several values of one parameter; returns a list of runs."""
    colors, runs = [BLUE, TEAL, GREEN, GRAY], []
    for j, value in enumerate(values):
        model = load_sw({parameter: value}, file="sw_experiment.yaml")
        label = f"{parameter} = {value}" + (" (estimate)" if abs(value - SW_MODE[parameter]) < 0.01 else "")
        runs.append((label, irf(model, shock, size), colors[j], "-" if j == 0 else "--"))
    return runs

def peaks(runs, columns, T=20):
    """The largest response (in absolute value) of each column within T quarters, for each run."""
    rows = {}
    for label, table, color, style in runs:
        part = table[columns].iloc[:T]
        rows[label] = [part[c][part[c].abs().idxmax()] for c in columns]
    return pd.DataFrame(rows, index=[f"largest {c}" for c in columns]).T.round(2)
```

### Fig. 9: Sticky prices and the fall in hours after a TFP shock

```python
# kind: model
runs = experiment("cprobp", [0.6563, 0.5, 0.3, 0.1], "ea", 1.0)
panels = [("GDP", "GDP"), ("hours", "Hours worked"), ("inflation", "Inflation"), ("real wage", "Real wage")]
four_panels(runs, "Less sticky prices raise GDP faster after a TFP shock, but hours still fall at first",
            "Impulse responses to a TFP shock for four values of the Calvo price parameter: GDP rises faster and "
            "inflation falls more when prices are less sticky; hours fall at first in every case", panels=panels)

# The flexible economy is part of every solution: its GDP and hours are the columns "flexible-price ..."
flex = tfp.copy()
flex["GDP"], flex["hours"] = tfp["flexible-price GDP"], tfp["flexible-price hours"]
table = peaks(runs + [("flexible prices and wages", flex, RUST, ":")], ["GDP", "hours"])
table["hours in quarter 1"] = [run[1]["hours"][1] for run in runs] + [flex["hours"][1]]
table.round(2)
```

```python
# kind: model
no_frictions = {"cprobp": 0.1, "cprobw": 0.3, "chabb": 0.1, "csadjcost": 2.0}
runs_real = [("estimated model", tfp, BLUE, "-"),
             ("flexible prices and wages", irf(load_sw({"cprobp": 0.1, "cprobw": 0.3}), "ea", 1.0), TEAL, "--"),
             ("... and weak habits and adjustment costs", irf(load_sw(no_frictions), "ea", 1.0), GREEN, "--")]
table = peaks(runs_real, ["GDP", "hours"])
table["hours in quarter 1"] = [run[1]["hours"][1] for run in runs_real]
table["hours in quarter 2"] = [run[1]["hours"][2] for run in runs_real]
table.round(2)
```

### Fig. 10: Sticky wages and the real wage after a monetary shock

```python
# kind: model
runs = experiment("cprobw", [0.7375, 0.5, 0.3], "em", 0.25)
panels = [("GDP", "GDP"), ("hours", "Hours worked"), ("inflation", "Inflation"), ("real wage", "Real wage")]
four_panels(runs, "With more flexible wages, a monetary tightening lowers inflation and the real wage more",
            "Impulse responses to a monetary policy shock for three values of the Calvo wage parameter: "
            "with more flexible wages inflation and the real wage fall more, and GDP and hours a little less",
            panels=panels)
peaks(runs, ["GDP", "hours", "inflation", "real wage"])
```

### Fig. 11: Habits, investment costs and consumption after a monetary shock

```python
# kind: model
runs_phi = experiment("csadjcost", [5.4882, 2.0, 10.0], "em", 0.25)
runs_h = experiment("chabb", [0.7124, 0.4, 0.1], "em", 0.25)
panels = [("GDP", "GDP"), ("consumption", "Consumption"), ("investment", "Investment"), ("hours", "Hours worked")]
four_panels(runs_h, "Weaker habits make consumption fall more, and sooner, after a monetary tightening",
            "Impulse responses to a monetary policy shock for three values of the habit parameter: with weaker "
            "habits consumption and GDP fall more at once", panels=panels)
pd.concat([peaks(runs_phi, ["GDP", "consumption", "investment"]), peaks(runs_h, ["GDP", "consumption", "investment"])])
```

### Fig. 12: The Taylor rule

```python
# kind: model
runs_pi = experiment("crpi", [2.0295, 1.5, 3.0], "em", 0.25)
runs_rho = experiment("crr", [0.8153, 0.5, 0.0], "em", 0.25)
panels = [("GDP", "GDP"), ("inflation", "Inflation"), ("interest rate", "Interest rate"), ("consumption", "Consumption")]
four_panels(runs_rho, "Without interest-rate smoothing, a policy surprise is over in a quarter",
            "Impulse responses to a monetary policy shock for three values of the smoothing parameter: with less "
            "smoothing the rate falls back at once and GDP, consumption and inflation barely move", panels=panels)
pd.concat([peaks(runs_pi, ["GDP", "inflation"]), peaks(runs_rho, ["GDP", "inflation"])])
```

```python
# kind: model
for change in [{"cprobp": 0.1}, {"chabb": 0.1}, {"csadjcost": 2.0}]:
    hours = irf(load_sw(change), "ea", 1.0)["hours"]
    print(change, f"hours in quarter 1: {hours[1]:.2f}%, quarter 4: {hours[4]:.2f}%")
```

```python
# kind: model
# Your turn: try it here

```

## I.12 The file's own numbers, and the corrected equation

```python
# kind: model
def load_file_calibration(fixed):
    """The file as shipped (its own calibration), without the estimation block."""
    d = yaml.safe_load(text); d.pop("estimated_parameters")
    if fixed:
        eqs = "\n".join(d["equations"])
        for old, new in FIX:
            eqs = eqs.replace(old, new)
        d["equations"] = eqs.split("\n")
    path = os.path.join(WORK, "sw_file.yaml")
    with open(path, "w") as f:
        yaml.safe_dump(d, f, sort_keys=False, width=10_000)
    model, report = quietly(driver.importModel, fname=path, Solver="AndersonMoore")
    return model

versions = {"estimates, corrected (I.6)": sw,
            "estimates, as published": load_sw(fixed=False, file="sw_published.yaml"),
            "file's calibration, corrected": load_file_calibration(True)}
rows = {}
for name, model in versions.items():
    m_irf, i_irf = irf(model, "em", 0.25), irf(model, "eqs", SW_SD["eqs"])
    rows[name] = {"GDP after monetary shock": m_irf["GDP"].iloc[:20].min(),
                  "inflation after monetary shock": m_irf["inflation"].iloc[:20].min(),
                  "GDP after investment shock": i_irf["GDP"].iloc[:20].max(),
                  "investment after investment shock": i_irf["investment"].iloc[:20].max()}
pd.DataFrame(rows).T.round(3)
```

```python
# kind: model
file_mp = irf(versions["file's calibration, corrected"], "em", 0.25)
four_panels([("published estimates", mp, BLUE, "-"), ("the file's own calibration", file_mp, TEAL, "--")],
            "The file's calibration makes a monetary shock almost twice as strong",
            "Impulse responses to a monetary policy shock with the published estimates and with the file's own "
            "calibration: the falls in GDP, consumption, hours and inflation are much larger with the file's values")
```

## I.13 Go further

### Estimating the model

### Where the equations come from

### Common errors and how to fix them

## Concluding remarks

## References
