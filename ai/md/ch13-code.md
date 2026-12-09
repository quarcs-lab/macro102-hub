# Code: 13. Stabilization Policy and the AS/AD Framework

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch13-stabilization-policy-and-the-as-ad-framework.html

## Learning goals

## Model overview

### The policy rule and the AD curve

### The Phillips curve as the AS curve

### The AS/AD model: steady state and dynamics

### The rule for the nominal interest rate, and richer rules

### Expectations and credibility

## Model in code

### Setup

```python
# kind: folded
# @title Setup: libraries, chart colors and the data location
# Text after a "#" is a comment: Python ignores it, it is there for human readers.

# Step 1: load the libraries. `import` loads a library, a toolbox written by
# other people, and `as np` gives it a short nickname, so the code stays short.
import numpy as np                              # numbers and arrays
import pandas as pd                             # data tables
import plotly.express as px                     # quick charts from data tables
import plotly.graph_objects as go               # charts built piece by piece
import plotly.io as pio                         # settings shared by every chart
from plotly.subplots import make_subplots       # several panels in one figure
# sliders, buttons and menus for the interactive figures
from ipywidgets import interact, fixed, FloatSlider, IntSlider, ToggleButtons, Dropdown, SelectMultiple

# Step 2: one light blue/green look for every chart
BLUE, TEAL, GREEN, GRAY = "#16528c", "#008070", "#7fb23a", "#8a96a3"
pio.templates.default = "plotly_white"
# the same chart size in Colab and on the website
pio.templates["plotly_white"].layout.update(width=860, height=480)
px.defaults.color_discrete_sequence = [BLUE, TEAL, GREEN, "#5aa0d8", "#0b4f47"]
WIDE = {"description_width": "initial"}         # show the full slider labels

# Step 3, Colab only: let Plotly charts appear inside the interactive widgets.
# `try` runs the indented lines; if the import fails (we are not in Colab),
# `except` skips them.
try:
    import google.colab
    google.colab.output.enable_custom_widget_manager()
except ImportError:
    pass                                        # not running in Colab: nothing to do

# Step 4: the data files of this chapter live in the book's GitHub repository
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch13/"
```

```python
# kind: folded
# @title Helper for the website versions (run this cell; you do not need to read it)
def slider_figure(make_figure, name, values, start, label=None):
    """Join precomputed versions of a figure with one slider (the website cannot run Python).

    Arguments
        make_figure : the function that draws the figure, e.g. a function of Fig. 1
        name        : the argument the slider moves, e.g. "m"
        values      : the values of that argument to precompute
        start       : the value shown first
        label       : the slider's label (the argument name if None)
    Returns
        one Plotly figure with all versions and a slider that shows one at a time
    """
    # Step 1: draw the figure once for every value
    figures = [make_figure(**{name: v}) for v in values]
    first = values.index(start)
    # Step 2: copy every curve into one figure; only the start value's are visible
    fig = go.Figure(layout=figures[first].layout)
    owner = []                          # which precomputed figure each trace is from
    for i, f in enumerate(figures):
        for trace in f.data:
            trace.visible = (i == first)
            fig.add_trace(trace)
            owner.append(i)
    # Step 3: one slider step per value: its curves, title, labels and shapes
    steps = []
    for i, f in enumerate(figures):
        layout = {"title": f.layout.title.to_plotly_json(),
                  "annotations": [a.to_plotly_json() for a in f.layout.annotations],
                  "shapes": [s.to_plotly_json() for s in f.layout.shapes]}
        visible = [o == i for o in owner]
        steps.append(dict(method="update", label=str(values[i]), args=[{"visible": visible}, layout]))
    fig.update_layout(sliders=[dict(active=first, steps=steps, pad=dict(t=60),
                                    currentvalue=dict(prefix=(label or name) + " = "))])
    return fig

```

### The model as functions

```python
# kind: model
# Step 1: Islandia's baseline numbers.
# target pi-bar = 2%, policy response m-bar = 1/2, b-bar = 2, Phillips slope nu-bar = 1
PI_BAR, M_BAR, B_BAR, NU_BAR = 2.0, 0.5, 2.0, 1.0
PI_OLD = 4.0            # the inflation target before the disinflation
A_LAST = 9              # the demand shock lasts from period 1 to period 9
T_MAX = 20              # number of periods simulated after each event


# Step 2: the AD curve.
# `def` creates a function. Its inputs are the arguments in parentheses.
# `m=M_BAR` gives m a default value, used whenever we do not pass one.
# The text in triple quotes describes the function.
def ad_output(pi, pi_bar=PI_BAR, m=M_BAR, a=0.0, b=B_BAR):
    """Output on the AD curve at a given rate of inflation.

    Equation (2):  Y~ = a - b m (pi - pi_bar), in percent

    Arguments
        pi     : inflation, in percent (one number or a whole array)
        pi_bar : the inflation target, pi-bar
        m      : the policy response, m-bar
        a      : the aggregate demand shock, a-bar
        b      : the interest sensitivity of spending, b-bar
    Returns
        short-run output Y~, in percent
    """
    # `return` gives back the result
    return a - b * m * (pi - pi_bar)


# Step 3: the AS curve
def as_inflation(Y, pi_e=PI_BAR, nu=NU_BAR, o=0.0):
    """Inflation on the AS curve at a given level of output.

    Equations (3) and (11):  pi = pi_e + nu Y~ + o, with expected inflation pi_e
    (pi_e = pi_{t-1}, last period's inflation, in equation (3))

    Arguments
        Y    : short-run output Y~, in percent (one number or a whole array)
        pi_e : expected inflation, in percent
        nu   : the slope of the Phillips curve, nu-bar
        o    : the inflation shock, o-bar
    Returns
        inflation pi, in percent
    """
    # the height of the curve at Y~ = 0 is expected inflation plus the shock
    return pi_e + nu * Y + o


# Step 4: the solution for one period, where the two curves cross
def solve_asad(pi_e, a=0.0, o=0.0, pi_bar=PI_BAR, m=M_BAR, nu=NU_BAR):
    """Output and inflation in one period: the point where the AD and AS curves cross.

    Equations (5) and (6), with expected inflation pi_e in place of pi_{t-1}:
    Y~ = (a - b m (pi_e + o - pi_bar)) / (1 + b m nu), and pi from the AS curve

    Arguments
        pi_e   : expected inflation, in percent
        a, o   : the demand shock a-bar and the inflation shock o-bar
        pi_bar : the inflation target, pi-bar
        m      : the policy response, m-bar
        nu     : the slope of the Phillips curve, nu-bar
    Returns
        two numbers: output Y~ and inflation pi, in percent
    """
    # equation (5): output where the curves cross (b-bar is always B_BAR here)
    Y = (a - B_BAR * m * (pi_e + o - pi_bar)) / (1 + B_BAR * m * nu)
    # put that output into the AS curve; a comma returns two results at once
    return Y, as_inflation(Y, pi_e, nu, o)
```

```python
# kind: model
def shock_list(size, last):
    """A list of shocks, one per period: `size` in periods 1 to `last`, zero afterwards.

    The shocks of the chapter's events: o-bar for one period from Fig. 6 on,
    a-bar for nine periods from Fig. 12 on.

    Arguments
        size : the size of the shock, in percentage points
        last : the last period with the shock (0: no shock at all)
    Returns
        a list of T_MAX numbers, one for each period 1, 2, ..., T_MAX
    """
    # Step 1: start with an empty list
    values = []
    # Step 2: `range(1, T_MAX + 1)` counts 1, 2, ..., T_MAX, so the `for` loop runs its
    # indented lines once per period t. `if` runs its lines only when its condition
    # is true, and `else` runs the others otherwise.
    for t in range(1, T_MAX + 1):
        if t <= last:
            # `values.append(x)` adds x at the end of the list `values`
            values.append(size)
        else:
            values.append(0.0)
    return values


NO_SHOCK = shock_list(0.0, 0)                   # T_MAX zeros
```

```python
# kind: model
def simulate(a_list, o_list, pi_start=PI_BAR, pi_bar=PI_BAR, m=M_BAR, nu=NU_BAR):
    """Solve the AS/AD model period by period, with adaptive expectations.

    Each period t, firms expect pi_{t-1}; equations (5) and (6) then give Y~ and pi.
    Period 0 is the old steady state, with inflation pi_start.

    Arguments
        a_list   : the demand shock a-bar in periods 1, 2, ... (a list, e.g. from shock_list)
        o_list   : the inflation shock o-bar in the same periods (a list)
        pi_start : inflation in period 0, in percent
        pi_bar   : the inflation target from period 1 on, pi-bar
        m        : the policy response, m-bar
        nu       : the slope of the Phillips curve, nu-bar
    Returns
        a table with one row per period and the columns period, a, o, target, pi_e, Y, pi
    """
    # Step 1: period 0. `dict(period=0, Y=0.0, ...)` is a dictionary: a set of named
    # values. `rows` is a list of dictionaries, one per period.
    rows = [dict(period=0, a=0.0, o=0.0, target=pi_start, pi_e=pi_start, Y=0.0, pi=pi_start)]
    # Step 2: one pass of the loop per period
    for t in range(1, len(a_list) + 1):
        # adaptive expectations: `rows[-1]` is the last element of the list, and
        # `rows[-1]["pi"]` its value named "pi", last period's inflation
        pi_e = rows[-1]["pi"]
        # `Y, pi = ...` unpacks the two results into two variables. The shocks of
        # period t sit at position t - 1, because Python counts from 0.
        Y, pi = solve_asad(pi_e, a_list[t - 1], o_list[t - 1], pi_bar, m, nu)
        rows.append(dict(period=t, a=a_list[t - 1], o=o_list[t - 1], target=pi_bar, pi_e=pi_e, Y=Y, pi=pi))
    # Step 3: `pd.DataFrame(rows)` turns the list of dictionaries into a table,
    # one row per dictionary
    return pd.DataFrame(rows)
```

### Checking the key results

```python
# kind: model
# Step 1: the steady state, with expected inflation equal to the 2% target
Y, pi = solve_asad(pi_e=2.0)
# An f-string, f"... {value:.2f}", puts a value into the text;
# ":.2f" means "two decimals".
print(f"Steady state (expected inflation = target = 2%):  Y~ = {Y:.2f}%,  pi = {pi:.2f}%")
# Step 2: an inflation shock o = 2 hits that steady state
Y, pi = solve_asad(pi_e=2.0, o=2.0)
print(f"Inflation shock o = 2 hits the steady state:      Y~ = {Y:.2f}%,  pi = {pi:.2f}%")
```

```python
# kind: model
# Three pairs (m-bar, nu-bar), each with expected inflation on target.
# `for m, nu in [...]` takes the pairs in parentheses one at a time and
# unpacks each into two variables, as `Y, pi = ...` does.
for m, nu in [(0.25, 0.5), (0.5, 1.0), (2.0, 2.0)]:
    Y, pi = solve_asad(pi_e=PI_BAR, m=m, nu=nu)
    # equation (4) predicts Y~ = 0 and pi = pi-bar for every pair
    print(f"m = {m:.2f}, nu = {nu:.1f}:  Y~ = {Y:.2f}%,  pi = {pi:.2f}%   (equation 4: Y~ = 0, pi = {PI_BAR:.1f}%)")
```

```python
# kind: model
# Step 1: `lam`, the share of the inflation gap left after each period
lam = 1 / (1 + B_BAR * M_BAR * NU_BAR)
print(f"Share of the gap left each period: 1 / (1 + b m nu) = {lam:.2f}")
# Step 2: period 0 is the steady state
pi_e = PI_BAR
# Step 3: periods 1 to 6, the simulation against the formula
for t in range(1, 7):
    o = 0.0
    if t == 1:
        o = 2.0         # the inflation shock hits in period 1 only
    Y, pi = solve_asad(pi_e, o=o)
    # equations (6) and (7): the gap is lam^t o; `**` means "to the power of"
    gap = lam ** t * 2.0
    print(f"Period {t}: pi = {pi:.4f}% (formula {PI_BAR + gap:.4f}%),  "
          f"Y~ = {Y:+.4f}% (formula {-B_BAR * M_BAR * gap:+.4f}%)")
    # adaptive expectations: this period's inflation replaces the old
    # expectation, ready for the next pass through the loop
    pi_e = pi
```

```python
# kind: model
def total_output(o_first=0.0, pi_start=PI_BAR, pi_bar=PI_BAR, m=M_BAR, nu=NU_BAR, periods=200):
    """The sum of output Y~ over a whole episode, to check equation (8).

    The episode is an inflation shock o_first in period 1, or a new target pi_bar.

    Arguments
        o_first  : the inflation shock o-bar in period 1
        pi_start : inflation before the episode, in percent
        pi_bar   : the inflation target during the episode, pi-bar
        m        : the policy response, m-bar
        nu       : the slope of the Phillips curve, nu-bar
        periods  : the number of periods added up
    Returns
        the sum of Y~ over the periods, in percent
    """
    # Step 1: start in the old steady state, with nothing added up yet
    pi_e, total = pi_start, 0.0
    # Step 2: solve each period and add its output to the total
    for t in range(1, periods + 1):
        o = 0.0
        if t == 1:
            o = o_first                         # the shock hits in period 1 only
        Y, pi = solve_asad(pi_e, o=o, pi_bar=pi_bar, m=m, nu=nu)
        total = total + Y                       # add this period's output
        pi_e = pi                               # adaptive expectations
    return total


# Step 3: the shock for three slopes nu-bar, then the disinflation for three m-bar
for nu in [0.5, 1.0, 2.0]:
    print(f"Inflation shock o = 2, nu = {nu:.1f}: sum of Y~ = {total_output(o_first=2.0, nu=nu):+.4f}"
          f"   equation (8): {-2.0 / nu:+.4f}")
for m in [0.25, 0.5, 2.0]:
    print(f"Target 4% -> 2%, m = {m:.2f}:       sum of Y~ = {total_output(pi_start=4.0, m=m):+.4f}"
          f"   equation (8): {(2.0 - 4.0) / NU_BAR:+.4f}")
```

```python
# kind: model
# For the baseline m-bar and for m-bar = 1: 60 periods of a demand shock a = 2
for m in [0.5, 1.0]:
    pi_e = PI_BAR
    for t in range(1, 61):                       # a shock a = 2 that does not end
        Y, pi = solve_asad(pi_e, a=2.0, m=m)
        pi_e = pi
    # the last period against equation (9)
    print(f"m = {m:.1f}: after 60 periods pi = {pi:.4f}%, Y~ = {Y:+.4f}%"
          f"   equation (9): pi_c = {PI_BAR + 2.0 / (B_BAR * m):.4f}%")
```

```python
# kind: model
# Step 1: the nominal rate of equation (10) at four inflation rates, with r-bar = 2%
r_bar = 2.0
for pi in [0.5, 2.0, 4.0, 6.0]:
    i = r_bar + pi + M_BAR * (pi - PI_BAR)       # equation (10)
    print(f"pi = {pi:.1f}%:  i = {i:.2f}%  (1 + 1.5 pi = {1 + 1.5 * pi:.2f}%),  real rate i - pi = {i - pi:.2f}%")

# Step 2: a wrong-signed response, starting one point above the target
pi_e = PI_BAR + 1.0
for t in range(1, 5):
    # with m = -0.25 the nominal rate rises by only 0.75 per point of inflation
    Y, pi = solve_asad(pi_e, m=-0.25)
    print(f"m = -0.25, period {t}: inflation gap = {pi - PI_BAR:.2f} points")
    pi_e = pi
```

```python
# kind: model
# Step 1: demand shock, weight on output, inflation on target
a, x, pi = 2.0, 0.5, PI_BAR
# Step 2: output on the richer AD curve
Y = (a - B_BAR * M_BAR * (pi - PI_BAR)) / (1 + B_BAR * x)
# Step 3: the richer rule gives the interest rate gap R - r_bar
rate_gap = M_BAR * (pi - PI_BAR) + x * Y
print(f"Richer AD curve at pi = target: Y~ = {Y:.2f}%   (simple rule: {ad_output(PI_BAR, a=a):.2f}%)")
# Step 4: the IS curve with that interest rate must give back the same output
print(f"IS curve with that interest rate: Y~ = a - b (R - r_bar) = {a - B_BAR * rate_gap:.2f}%")
```

```python
# kind: model
# For credibility c = 0, 1/2 and 1: period 1 of the cut in the target to 2%
for c in [0.0, 0.5, 1.0]:
    # expected inflation after the announcement (equation 11)
    pi_e = c * 2.0 + (1 - c) * PI_OLD
    Y, pi = solve_asad(pi_e, pi_bar=2.0)
    # the formula for period 1; + 0.0 turns -0.0 into 0.0
    formula = -B_BAR * M_BAR * lam * (1 - c) * (PI_OLD - 2.0) + 0.0
    print(f"credibility {c:.1f}: expected pi = {pi_e:.1f}%  ->  pi = {pi:.2f}%, Y~ = {Y:+.2f}%  (formula {formula:+.2f}%)")
```

```python
# kind: model
# the inflation shock: o = 2 in period 1 only, no demand shock. `.head(6)` keeps the
# first six rows of the table, and `.round(3)` rounds every number to three decimals.
simulate(NO_SHOCK, shock_list(2.0, 1)).head(6).round(3)
```

### Drawing and data tools

```python
# kind: folded
# @title Drawing tools: grids, fixed axes and a curve with its name
# Step 1: the grids. `np.linspace(-15, 15, 241)` creates 241 evenly spaced numbers
# from -15 to 15, one every 0.125. Our model functions work on a whole array at
# once, so one call gives a whole curve.
Y_GRID = np.linspace(-15, 15, 241)          # output levels for the AS curves
PI_GRID = np.linspace(12, -5, 137)          # inflation, high to low, for the AD curves
# Step 2: fixed axes, so that you can see the curves move
X_RANGE, PI_RANGE = [-4, 4], [-1, 8]
FADED = "rgba(0,128,112,0.35)"              # light teal: AS curves of earlier periods


def axis_names(col):
    """The names Plotly gives the axes of a panel: x and y in panel 1, x2 and y2 in panel 2.

    Arguments
        col : the panel, 1 or 2
    Returns
        the names of its horizontal and vertical axes
    """
    # `if` without `else`: the second `return` runs only for panels after the first
    if col == 1:
        return "x", "y"
    return f"x{col}", f"y{col}"


def add_curve(fig, x, y, label, color, dash="solid", col=1):
    """Draw one curve in a panel and write its name at its last point inside the axes.

    Arguments
        fig   : the figure to draw on
        x, y  : the points of the curve (arrays)
        label : the curve's name, e.g. "AD" ("" for none); HTML such as "AS<sub>2</sub>" writes AS2
        color : its color, e.g. TEAL
        dash  : "solid" or "dash"
        col   : the panel to draw in, 1 or 2
    """
    # Step 1: draw the curve; `add_trace(..., row=1, col=2)` draws in the second panel
    fig.add_trace(go.Scatter(x=x, y=y, mode="lines", name=label, showlegend=False,
                             line=dict(color=color, width=3, dash=dash)), row=1, col=col)
    # Step 2: the points inside the axes; `&` is true where both conditions hold
    inside = (x >= X_RANGE[0]) & (x <= X_RANGE[1]) & (y >= PI_RANGE[0]) & (y <= PI_RANGE[1])
    # Step 3: the name at the last point inside: `x[inside]` keeps the values where
    # `inside` is true, and `[-1]` takes the last of them
    if inside.any() and label != "":
        xref, yref = axis_names(col)
        fig.add_annotation(x=x[inside][-1], y=y[inside][-1], xref=xref, yref=yref, text=label,
                           showarrow=False, xanchor="left", yanchor="bottom", font=dict(color=color, size=14))
```

```python
# kind: folded
# @title Drawing tools: the AD and AS curves, points and arrows
def add_ad(fig, label, color, a=0.0, pi_bar=PI_BAR, m=M_BAR, b=B_BAR, dash="solid", col=1):
    """Draw an AD curve: output on the horizontal axis, inflation on the vertical axis.

    Equation (2), computed by ad_output

    Arguments
        fig, label, color : the figure, the curve's name and its color
        a, pi_bar, m, b   : the demand shock and the parameters of the AD curve
        dash, col         : the line style and the panel
    """
    # the AD curve gives output for each inflation rate of PI_GRID
    add_curve(fig, ad_output(PI_GRID, pi_bar, m, a, b), PI_GRID, label, color, dash, col)


def add_as(fig, label, color, pi_e=PI_BAR, nu=NU_BAR, o=0.0, dash="solid", col=1):
    """Draw an AS curve.

    Equation (3), computed by as_inflation

    Arguments
        fig, label, color : the figure, the curve's name and its color
        pi_e, nu, o       : expected inflation, the slope and the inflation shock
        dash, col         : the line style and the panel
    """
    # the AS curve gives inflation for each output level of Y_GRID
    add_curve(fig, Y_GRID, as_inflation(Y_GRID, pi_e, nu, o), label, color, dash, col)


def add_point(fig, Y, pi, label, col=1, guides=True):
    """Mark the point (Y, pi) with a dot and a label, and dashed lines to both axes.

    Arguments
        fig    : the figure to draw on
        Y, pi  : output and inflation at the point
        label  : the point's name, e.g. "A" ("" for none)
        col    : the panel
        guides : True draws the dashed guides to the axes
    """
    # Step 1: the guides start far outside the chart: the axes cut them off at
    # their edges, wherever these are
    if guides:
        fig.add_trace(go.Scatter(x=[-100, Y, Y], y=[pi, pi, -100], mode="lines", showlegend=False,
                                 hoverinfo="skip", line=dict(color="black", width=1, dash="dash")),
                      row=1, col=col)
    # Step 2: the dot
    fig.add_trace(go.Scatter(x=[Y], y=[pi], mode="markers", name=label, showlegend=False,
                             marker=dict(color="black", size=10)), row=1, col=col)
    # Step 3: the label, well above the dot and a little to the right: clear of the
    # curves and the dashed guides through it
    if label != "":
        xref, yref = axis_names(col)
        fig.add_annotation(x=Y, y=pi, xref=xref, yref=yref, text=label, showarrow=False, xanchor="left",
                           yanchor="bottom", xshift=4, yshift=8, font=dict(size=16))


def add_arrow(fig, x0, y0, x1, y1, col=1):
    """Draw an arrow from (x0, y0) to (x1, y1) in axis units; none if the two points almost coincide.

    Arguments
        fig    : the figure to draw on
        x0, y0 : where the arrow starts
        x1, y1 : where it points
        col    : the panel
    """
    # draw it only if the two points are visibly apart
    if abs(x1 - x0) + abs(y1 - y0) > 0.15:
        xref, yref = axis_names(col)
        fig.add_annotation(x=x1, y=y1, ax=x0, ay=y0, xref=xref, yref=yref, axref=xref, ayref=yref, text="",
                           showarrow=True, arrowhead=3, arrowwidth=2, arrowcolor="black")
```

```python
# kind: folded
# @title Drawing tools: an empty figure and fixed axes that widen only when needed
def asad_figure(cols=1, titles=None):
    """An empty figure with one or more panels side by side.

    Arguments
        cols   : the number of panels
        titles : one short title per panel (None for none)
    Returns
        the empty Plotly figure
    """
    # `make_subplots(rows=1, cols=2)` creates a figure with two panels side by side
    fig = make_subplots(rows=1, cols=cols, subplot_titles=titles, horizontal_spacing=0.1)
    # `update_annotations(yshift=16)` moves every text already in the figure (here only
    # the panel titles) 16 pixels up, clear of curve labels at the top edge
    fig.update_annotations(yshift=16)
    return fig


def asad_axes(fig, title, panels=1):
    """Fixed AS/AD axes in the first panels (no tick in the bottom-left corner) and the title.

    Arguments
        fig    : the figure
        title  : the title, with the readout of the chosen values
        panels : the number of panels that get the AS/AD axes
    """
    # Step 1: widen an axis only if a dot would fall off the chart. `fig.data` is the
    # list of traces already drawn; `min` and `max` give the smaller and the larger
    x_range, pi_range = list(X_RANGE), list(PI_RANGE)
    for trace in fig.data:
        if trace.mode == "markers":
            x_range = [min(x_range[0], trace.x[0] - 0.5), max(x_range[1], trace.x[0] + 0.5)]
            pi_range = [min(pi_range[0], trace.y[0] - 0.4), max(pi_range[1], trace.y[0] + 0.8)]
    # Step 2: round ticks on the usual axes; on wider axes, `tickvals=None` lets
    # Plotly choose the ticks itself
    x_ticks, pi_ticks = list(range(-3, 4)), list(range(0, 8))
    if x_range != X_RANGE or pi_range != PI_RANGE:
        x_ticks, pi_ticks = None, None
    # Step 3: the same axes in every panel, then the title and the legend
    for col in range(1, panels + 1):
        fig.update_xaxes(title_text="Output, Ỹ (percent)", range=x_range, tickvals=x_ticks, zeroline=False,
                         row=1, col=col)
        fig.update_yaxes(title_text="Inflation, π (percent)", range=pi_range, tickvals=pi_ticks,
                         zeroline=False, row=1, col=col)
    fig.update_layout(title=title, legend=dict(x=0.99, y=0.99, xanchor="right", yanchor="top",
                                               bgcolor="rgba(255,255,255,0.8)"))
```

```python
# kind: folded
# @title Data tools: the color palette
# Step 1: 24 dark colors and 20 more, without the ones too pale on a white page
LIGHT = ["#F7E1A0", "#E2E2E2", "#FBE426", "#16FF32", "#1CFFCE", "#2ED9FF"]
PALETTE = list(px.colors.qualitative.Dark24)
for color in px.colors.qualitative.Alphabet:
    if color not in LIGHT:
        PALETTE.append(color)
# Step 2: this blue is close to the U.S. navy: move it to the end.
# `PALETTE.index(c)` finds the position of color c, `.pop(i)` removes the item at
# that position and returns it, and `.append` puts it at the end.
PALETTE.append(PALETTE.pop(PALETTE.index("#2E91E5")))
```

```python
# kind: folded
# @title Data tools: a color for each country
def group_colors(names, groups, fixed=None):
    """A color for each country that no other country of its groups uses, as far as the palette allows.

    Arguments
        names  : the countries, in the order they get their colors
        groups : lists of countries shown together (the website menus)
        fixed  : {country: color} for the book's countries (None for none)
    Returns
        a dictionary {country: color}
    """
    colors = dict(fixed or {})
    for name in names:
        # Step 1: a country with a fixed color keeps it; `continue` goes on to the next
        if name in colors:
            continue
        # Step 2: the colors of the countries already shown with this one.
        # `colors.get(other)` is the color of `other`, or None if it has none yet.
        used = []
        for group in groups:
            if name in group:
                for other in group:
                    used.append(colors.get(other))
        # Step 3: free colors are not used in its groups; new colors by no country
        free, new = [], []
        for color in PALETTE:
            if color not in used:
                free.append(color)
                if color not in colors.values():
                    new.append(color)
        # Step 4: `new + free + PALETTE` joins three lists and `[0]` takes the first
        # item: a color no country uses yet if there is one, else one free in its groups
        colors[name] = (new + free + PALETTE)[0]
    return colors
```

```python
# kind: folded
# @title Data tools: the countries and their colors
# Step 1: the list of countries, and the groups the menus show
countries = pd.read_csv(DATA_URL + "countries.csv")
G7 = ["Canada", "France", "Germany", "Italy", "Japan", "United Kingdom", "United States"]
EMERGING = ["Argentina", "Brazil", "China", "India", "Indonesia", "Russia", "Saudi Arabia", "South Africa"]
BOOK_COLORS = {"United States": BLUE, "United Kingdom": TEAL, "Euro area": GREEN, "Japan": "#5aa0d8"}
OECD_PLUS = list(BOOK_COLORS) + sorted(set(countries.country[countries.oecd]) - set(BOOK_COLORS)) + EMERGING
# Step 2: `countries.groupby("region")` hands over each region's name with its rows,
# so `regions` becomes a list of country lists, one per region
regions = []
for region, rows in countries.groupby("region"):
    regions.append(list(rows.country))
# Step 3: the colors, first for the OECD and emerging economies, then for the rest
rest = sorted(set(countries.country) - set(OECD_PLUS))
INFLATION_COLORS = group_colors(OECD_PLUS + rest, [OECD_PLUS] + regions, BOOK_COLORS)
# Step 4: Bolivia's series, kept apart (columns series, date, value)
bolivia = pd.read_csv(DATA_URL + "bolivia.csv")


def bolivia_series(name):
    """One of Bolivia's series in bolivia.csv, with the dates as row labels."""
    rows = bolivia[bolivia.series == name]
    return pd.Series(rows.value.values, index=rows.date.values, name=name)


countries.head()
```

```python
# kind: folded
# @title Data tools: a title note for countries without data or off the chart
def missing_or_off(part, column, countries, low, high):
    """Title text naming the chosen countries without data, and those whose values leave the chart.

    Countries with no data in `part`, and countries whose values leave [low, high].

    Arguments
        part      : the data table shown in the chart
        column    : the column on the vertical axis
        countries : the chosen countries
        low, high : the range of the vertical axis
    Returns
        the note, e.g. "; no data: Chile", or "" when every country fits
    """
    # Step 1: sort the countries; `values.empty` is true when a selection has no rows
    missing, off = [], []
    for name in countries:
        values = part[column][part.country == name]
        if values.empty:
            missing.append(name)
        elif values.min() < low or values.max() > high:
            off.append(name)
    # Step 2: the note; `", ".join(names)` glues the names into one text,
    # with a comma between them
    note = ""
    if missing:
        note += "; no data: " + ", ".join(missing)
    if off:
        note += "; off the chart: " + ", ".join(off)
    return note
```

```python
# kind: folded
# @title Helpers for the website country menus (run this cell; you do not need to read it)
def compact(fig):
    """Shrink a website figure, so that the saved notebook stays small.

    Short dates, 4 significant digits and a short hover text.

    Arguments
        fig : a Plotly figure
    Returns
        the same figure, smaller
    """
    for trace in fig.data:
        # Step 1: dates as short text
        x = pd.Series(trace.x if trace.x is not None else [], dtype=object).infer_objects()
        if pd.api.types.is_datetime64_any_dtype(x):
            trace.x = x.dt.strftime("%Y-%m-%d").tolist()
        # Step 2: numbers with 4 significant digits
        if trace.y is not None and np.asarray(trace.y).dtype.kind == "f":
            trace.y = [float(f"{v:.4g}") for v in trace.y]
        # Step 3: a short hover text for the lines
        if "lines" in (trace.mode or "") and trace.hovertext is None:
            trace.hovertemplate = "%{fullData.name}<br>%{x}: %{y}<extra></extra>"
    return fig


def menu_figure(make_figure, name, values, start):
    """Join precomputed versions of a figure with one dropdown menu (the website cannot run Python).

    Arguments
        make_figure : the function that draws the figure
        name        : the argument the menu chooses, e.g. "country"
        values      : the values of that argument to precompute
        start       : the value shown first
    Returns
        one Plotly figure with all versions and a menu that shows one at a time
    """
    # Step 1: draw the figure once for every value
    figures = [make_figure(**{name: v}) for v in values]
    first = values.index(start)
    # Step 2: copy every trace into one figure; only the start value's are shown
    fig = go.Figure(layout=figures[first].layout)
    owner, shown = [], []
    for i, f in enumerate(figures):
        for trace in f.data:
            shown.append(True if trace.visible is None else trace.visible)
            trace.visible = shown[-1] if i == first else False
            fig.add_trace(trace)
            owner.append(i)
    # Step 3: one menu entry per value: its traces, title, labels, shapes and axes
    buttons = []
    for i, f in enumerate(figures):
        layout = {"title": f.layout.title.to_plotly_json(),
                  "annotations": [a.to_plotly_json() for a in f.layout.annotations],
                  "shapes": [s.to_plotly_json() for s in f.layout.shapes],
                  "legend.title.text": f.layout.legend.title.text,
                  "xaxis.range": f.layout.xaxis.range,
                  "yaxis.range": f.layout.yaxis.range,
                  "xaxis.title.text": f.layout.xaxis.title.text}
        visible = [shown[j] if o == i else False for j, o in enumerate(owner)]
        buttons.append(dict(label=str(values[i]), method="update", args=[{"visible": visible}, layout]))
    # Step 4: the menu, above the plot
    fig.update_layout(margin=dict(t=110), updatemenus=[dict(type="dropdown", buttons=buttons, active=first,
                                                            x=0, y=1.02, xanchor="left", yanchor="bottom")])
    return compact(fig)
```

```python
# kind: folded
# @title Helper for the website group buttons (run this cell; you do not need to read it)
def group_menu(fig, book, small=8):
    """Buttons that list one group of countries in the legend; the countries in `book` are always drawn.

    Arguments
        fig   : a Plotly figure with one trace per country
        book  : the textbook's countries, always drawn
        small : a group with at most this many countries is drawn at once
    Returns
        the same figure, with the buttons
    """
    # Step 1: the countries of each group, with short names for the regions
    names = [t.name for t in fig.data]
    short = {"Europe and Central Asia": "Europe", "Asia and Pacific": "Asia-Pacific",
             "Middle East and Africa": "Africa, Mideast"}
    groups = {"Textbook": list(book), "G7": G7, "Americas": [], "Europe": [], "Asia-Pacific": [],
              "Africa, Mideast": []}
    for c, r in zip(countries.country, countries.region):
        if c in names:
            groups[short.get(r, r)].append(c)
    # a short legend lists every country
    first = ["legendonly" if len(names) <= 40 else False] * len(names)
    # Step 2: one button per group: drawn, in the legend only, or hidden
    buttons = []
    for label, members in groups.items():
        # skip a group with no country in the figure
        if not set(members) & set(names):
            continue
        visible = []
        # the textbook countries are always drawn; the group's are drawn or listed
        for j, n in enumerate(names):
            if n in book:
                visible.append(True)
            elif n in members:
                visible.append(True if len(members) <= small else "legendonly")
            else:
                visible.append(first[j] if label == "Textbook" else False)
        buttons.append(dict(label=label, method="restyle", args=[{"visible": visible}]))
    # Step 3: start with the first button, and add the buttons above the plot
    for trace, v in zip(fig.data, buttons[0]["args"][0]["visible"]):
        trace.visible = v
    fig.update_layout(margin=dict(t=120), updatemenus=list(fig.layout.updatemenus) + [dict(
        type="buttons", direction="right", x=0, y=1.02, xanchor="left", yanchor="bottom", buttons=buttons)])
    return compact(fig)
```

```python
# kind: folded
# @title Helpers for Bolivia's lines (run this cell; no need to read it)
def hide_bolivia(fig):
    """Tag Bolivia's lines (meta="BOL") and hide them until clicked in the legend."""
    for trace in fig.data:
        if (trace.name or "").startswith("Bolivia"):
            trace.meta = "BOL"
            trace.visible = "legendonly"
    return fig


def bolivia_controls(fig):
    """Bolivia's place in each trace list, and every button and slider step of a figure.

    Arguments
        fig : a Plotly figure
    Returns
        bolivia  : one True/False per trace: is it Bolivia's?
        controls : the buttons and slider steps that set "visible"
    """
    bolivia = []
    for trace in fig.data:
        bolivia.append((trace.name or "").startswith("Bolivia"))
    controls = []
    for menu in fig.layout.updatemenus:
        controls += [b for b in menu.buttons if "visible" in b.args[0]]
    for slider in fig.layout.sliders:
        controls += [st for st in slider.steps if "visible" in st.args[0]]
    return bolivia, controls
```

```python
# kind: folded
# @title Helper for Bolivia in buttons and sliders (run this cell; no need to read it)
def legend_bolivia(fig, keep_listed=False):
    """Keep Bolivia's lines in the legend ("legendonly") instead of drawn.

    In every button and slider step, Bolivia's line of the view shown waits in the
    legend; the copies of the other views stay hidden (False). With keep_listed, a
    group button that would drop Bolivia from the legend lists it too.

    Arguments
        fig         : a Plotly figure with buttons or a slider
        keep_listed : True for group buttons (group_menu)
    Returns
        the same figure, with Bolivia's lines tagged (meta="BOL")
    """
    bolivia, controls = bolivia_controls(fig)
    # Step 1: every button and slider step
    for control in controls:
        new = []
        for is_bolivia, v in zip(bolivia, control.args[0]["visible"]):
            if is_bolivia and (v is True or (keep_listed and v is False)):
                v = "legendonly"
            new.append(v)
        control.args = [{"visible": new}] + list(control.args[1:])
    # Step 2: the figure as it opens, in the same way
    for trace, is_bolivia in zip(fig.data, bolivia):
        if is_bolivia:
            trace.meta = "BOL"
            if trace.visible in (True, None) or keep_listed:
                trace.visible = "legendonly"
    return fig
```

## Monetary policy rules and the AD curve

### Fig. 1: The aggregate demand curve

```python
# kind: drawing
# @title Drawing code: Fig. 1, the AD curve
def ad_curve(pi_bar=PI_BAR, m=M_BAR, b=B_BAR, a=0.0):
    """The AD curve, with the point where inflation equals the target.

    Draws Fig. 1 (adapted from Fig. 13.1 in Jones). When a parameter differs from the
    baseline, the baseline AD curve stays behind as a dashed gray line.

    Arguments
        pi_bar : the inflation target, pi-bar
        m      : the policy response, m-bar
        b      : the interest sensitivity of spending, b-bar
        a      : the aggregate demand shock, a-bar
    Returns
        a Plotly figure
    """
    fig = asad_figure()
    # Step 1: the baseline curve, dashed gray, only when a parameter has changed.
    # `!=` means "is not equal to", and comparing two groups of numbers in
    # parentheses checks them all at once
    if (pi_bar, m, b, a) != (PI_BAR, M_BAR, B_BAR, 0.0):
        label = "AD (baseline)"
        # no baseline label when the new AD, or its own label, would run into it:
        # `x > 2.4 and y < 4.3` is true only when both conditions hold
        if (
            ad_output(-1.0, pi_bar, m, a, b) > 2.4
            and ad_output(-0.3, pi_bar, m, a, b) < 4.3
        ):
            label = ""
        add_ad(fig, label, GRAY, dash="dash")
    # Step 2: the new AD curve, and the dot where inflation equals the target
    add_ad(fig, "AD", BLUE, a, pi_bar, m, b)
    add_point(fig, a, pi_bar, "π = π̄")
    # Step 3: the title reports the AD equation and output at the target
    asad_axes(
        fig,
        f"AD: Ỹ = {a:.1f} − {b * m:.2f} × (π − {pi_bar:.1f});   "
        f"at π = π̄ = {pi_bar:.1f}%, Ỹ = {a:.1f}%",
    )
    return fig
```

```python
# kind: widget
# Fig. 1 with sliders. `interact` turns each argument of ad_curve into a slider,
# and draws the figure again every time you move one. The `;` at the end only
# hides an extra line of text.
interact(
    ad_curve,
    pi_bar=FloatSlider(value=2.0, min=0.0, max=5.0, step=0.5,
                       description="inflation target π̄ (%)", style=WIDE),
    m=FloatSlider(value=0.5, min=0.25, max=2.0, step=0.25,
                  description="policy response m̄", style=WIDE),
    b=FloatSlider(value=2.0, min=0.5, max=4.0, step=0.5,
                  description="interest sensitivity b̄", style=WIDE),
    a=FloatSlider(value=0.0, min=-3.0, max=3.0, step=0.5,
                  description="demand shock ā", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 1 with a precomputed slider for the demand shock
# one picture of Fig. 1 per value of a-bar; the slider shows one at a time
slider_figure(
    ad_curve,
    "a",
    [-2.0, -1.0, 0.0, 1.0, 2.0],     # the values of a-bar
    start=0.0,
    label="demand shock ā",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 2: The AD curve after an inflation shock

```python
# kind: model
def move_along_ad(pi_new, m):
    """The policy response and output when inflation moves from the target to pi_new.

    Equation (1):  R - r-bar = m-bar (pi' - pi-bar); then equation (2), the AD curve,
    gives output at point B

    Arguments
        pi_new : the new inflation rate, pi', in percent
        m      : the policy response, m-bar
    Returns
        rate : the rise in the real interest rate, R - r-bar, in points
        Y_B  : output at point B, Y~, in percent
    """
    # the policy rule: the real interest rate rises by m-bar per point of inflation
    rate = m * (pi_new - PI_BAR)
    # the AD curve: output at the new inflation rate
    Y_B = ad_output(pi_new, m=m)
    return rate, Y_B
```

```python
# kind: drawing
# @title Drawing code: Figs. 2 and 3, a movement along the AD curve
def inflation_rises(pi_new=3.0, m=M_BAR):
    """The AD curve when inflation rises from the target to pi_new: a move from A to B.

    Draws Figs. 2 and 3 (adapted from Figs. 13.2 and 13.3 in Jones). When m is not
    the baseline value, the baseline AD curve stays behind as a dashed gray line.

    Arguments
        pi_new : the new inflation rate, pi', in percent
        m      : the policy response, m-bar
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (move_along_ad)
    rate, Y_B = move_along_ad(pi_new, m)
    fig = asad_figure()
    # Step 2: the baseline AD curve, dashed gray, only when m-bar has changed
    if m != M_BAR:
        label = "AD (m̄ = 0.5)"
        # no label when the new AD would run into it
        if ad_output(-1.0, m=m) > 2.4 and ad_output(-0.3, m=m) < 4.3:
            label = ""
        add_ad(fig, label, GRAY, dash="dash")
    # Step 3: the AD curve, point A, and point B (no second letter on top of A)
    add_ad(fig, "AD", BLUE, m=m)
    add_point(fig, 0.0, PI_BAR, "A")
    if pi_new != PI_BAR:
        add_point(fig, Y_B, pi_new, "B")
    # Step 4: two arrows: inflation rises (on the left) ...
    add_arrow(fig, -3.7, PI_BAR, -3.7, pi_new)
    # ... so output falls (at the bottom)
    add_arrow(fig, 0.0, -0.6, Y_B, -0.6)
    # Step 5: the title follows the chain: inflation, interest rate, output
    asad_axes(
        fig,
        f"π: {PI_BAR:.1f} → {pi_new:.1f}%   ⇒   R − r̄ = {rate:.2f}   ⇒   "
        f"Ỹ: 0.00 → {Y_B:.2f}%",
    )
    return fig
```

```python
# kind: widget
# Fig. 2 with sliders for the new inflation rate and the policy response
interact(
    inflation_rises,
    pi_new=FloatSlider(value=3.0, min=0.0, max=6.0, step=0.5,
                       description="new inflation rate π′ (%)", style=WIDE),
    m=FloatSlider(value=0.5, min=0.25, max=2.0, step=0.25,
                  description="policy response m̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 2 with a precomputed slider for the new inflation rate
# one picture of Fig. 2 per value of the new inflation rate
slider_figure(
    inflation_rises,
    "pi_new",
    [1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0],     # the values of pi'
    start=3.0,
    label="new inflation rate π′ (%)",
)
```

```python
# kind: model
# The textbook's example: inflation of 4%, 2 points above the 2% target
m, pi = 0.5, 4.0
# equation (1): the rise in the real interest rate
print(
    "Rise in the real interest rate, m (pi - pi_bar) = "
    f"{m * (pi - PI_BAR):.1f} point"
)
# equation (2): output on the AD curve
print(f"Output on the AD curve at pi = 4%:  Y~ = {ad_output(pi):.1f}%")
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 3: An aggressive monetary policy rule

```python
# kind: widget
# Fig. 3: the same function as Fig. 2, now starting with m-bar = 1
interact(
    inflation_rises,
    pi_new=FloatSlider(value=3.0, min=0.0, max=6.0, step=0.5,
                       description="new inflation rate π′ (%)", style=WIDE),
    m=FloatSlider(value=1.0, min=0.25, max=2.0, step=0.25,
                  description="policy response m̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 3 with a precomputed slider for the policy response
# one picture of Fig. 3 per value of m-bar
slider_figure(
    inflation_rises,
    "m",
    [0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75],     # the values of m-bar
    start=1.0,
    label="policy response m̄",
)
```

```python
# kind: model
# Your turn: try it here

```

## Aggregate supply and the AS/AD diagram

### Fig. 4: The aggregate supply curve

```python
# kind: drawing
# @title Drawing code: Fig. 4, the AS curve
def as_curve(pi_prev=PI_BAR, nu=NU_BAR, o=0.0):
    """The AS curve, which crosses Y~ = 0 at last year's inflation plus the shock.

    Draws Fig. 4 (adapted from Fig. 13.4 in Jones). When a parameter differs from the
    baseline, the baseline AS curve stays behind as a dashed gray line.

    Arguments
        pi_prev : last year's inflation, pi_{t-1}, in percent
        nu      : the slope of the AS curve, nu-bar
        o       : the inflation shock, o-bar
    Returns
        a Plotly figure
    """
    fig = asad_figure()
    # Step 1: the baseline curve, dashed gray, only when a parameter has changed
    if (pi_prev, nu, o) != (PI_BAR, NU_BAR, 0.0):
        label = "AS (baseline)"
        # no label when the two labels at the right edge would overlap
        if abs(as_inflation(4.0, pi_prev, nu, o) - 6.0) < 0.6:
            label = ""
        add_as(fig, label, GRAY, dash="dash")
    # Step 2: the new AS curve, and the dot where it crosses Y~ = 0
    add_as(fig, "AS", TEAL, pi_prev, nu, o)
    add_point(fig, 0.0, pi_prev + o, "")
    # Step 3: the title reports the AS equation and inflation at Y~ = 0
    asad_axes(
        fig,
        f"AS: π = {pi_prev:.1f} + {nu:.2f} × Ỹ + {o:.1f};   "
        f"at Ỹ = 0, π = {pi_prev + o:.1f}%",
    )
    # room for the label "AS (baseline)" at the right edge
    fig.update_layout(margin=dict(r=120))
    return fig
```

```python
# kind: widget
# Fig. 4 with sliders for last year's inflation, the slope and the shock
interact(
    as_curve,
    pi_prev=FloatSlider(value=2.0, min=0.0, max=6.0, step=0.5,
                        description="last year's inflation π_{t−1} (%)", style=WIDE),
    nu=FloatSlider(value=1.0, min=0.25, max=2.0, step=0.25,
                   description="slope ν̄", style=WIDE),
    o=FloatSlider(value=0.0, min=-2.0, max=3.0, step=0.5,
                  description="inflation shock ō", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 4 with a precomputed slider for last year's inflation
# one picture of Fig. 4 per value of last year's inflation
slider_figure(
    as_curve,
    "pi_prev",
    [1.0, 2.0, 3.0, 4.0, 5.0],     # the values of pi_{t-1}
    start=2.0,
    label="last year's inflation (%)",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 5: The AS/AD framework

```python
# kind: model
def short_run_point(pi_e, pi_bar, m, nu):
    """The short-run equilibrium, and whether it is a steady state (Fig. 5).

    Equations (5) and (6) give the point where AS and AD cross; by equation (4), it
    is the steady state only when expected inflation equals the target

    Arguments
        pi_e   : expected inflation, pi_{t-1}, in percent
        pi_bar : the inflation target, pi-bar
        m      : the policy response, m-bar
        nu     : the slope of the AS curve, nu-bar
    Returns
        Y, pi : output Y~ and inflation pi where the curves cross, in percent
        state : "the steady state" or "not a steady state"
    """
    # where the AS and AD curves cross (solve_asad)
    Y, pi = solve_asad(pi_e, pi_bar=pi_bar, m=m, nu=nu)
    # a steady state needs pi_t = pi_{t-1}, so expected inflation must equal the target
    state = "the steady state"
    if pi_e != pi_bar:
        state = "not a steady state"
    return Y, pi, state
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, the AS/AD diagram
def asad_diagram(pi_e=PI_BAR, pi_bar=PI_BAR, m=M_BAR, nu=NU_BAR):
    """The AS and AD curves and the short-run equilibrium where they cross.

    Draws Fig. 5 (adapted from Fig. 13.5 in Jones).

    Arguments
        pi_e   : expected inflation, pi_{t-1}, in percent
        pi_bar : the inflation target, pi-bar
        m      : the policy response, m-bar
        nu     : the slope of the AS curve, nu-bar
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (short_run_point)
    Y, pi, state = short_run_point(pi_e, pi_bar, m, nu)
    # Step 2: the two curves, and the dot where they cross
    fig = asad_figure()
    add_as(fig, "AS", TEAL, pi_e, nu)
    add_ad(fig, "AD", BLUE, pi_bar=pi_bar, m=m)
    add_point(fig, Y, pi, "")
    # Step 3: the title says whether the crossing point is a steady state
    asad_axes(fig, f"AS and AD cross at Ỹ = {Y:.2f}%, π = {pi:.2f}%: {state}")
    return fig
```

```python
# kind: widget
# Fig. 5 with sliders for expected inflation and the three parameters
interact(
    asad_diagram,
    pi_e=FloatSlider(value=2.0, min=0.0, max=6.0, step=0.5,
                     description="expected inflation π_{t−1} (%)", style=WIDE),
    pi_bar=FloatSlider(value=2.0, min=0.0, max=5.0, step=0.5,
                       description="inflation target π̄ (%)", style=WIDE),
    m=FloatSlider(value=0.5, min=0.25, max=2.0, step=0.25,
                  description="policy response m̄", style=WIDE),
    nu=FloatSlider(value=1.0, min=0.25, max=2.0, step=0.25,
                   description="AS slope ν̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 5 with a precomputed slider for expected inflation
# one picture of Fig. 5 per value of expected inflation
slider_figure(
    asad_diagram,
    "pi_e",
    [1.0, 2.0, 3.0, 4.0, 5.0],     # the values of expected inflation
    start=2.0,
    label="expected inflation (%)",
)
```

```python
# kind: model
# Your turn: try it here

```

## Event 1: an inflation shock

### Fig. 6: The initial response to an inflation shock

```python
# kind: drawing
# @title Drawing code: Figs. 6 to 15, the AS and AD curves of an event
def add_event_curves(fig, path, t, as_periods, m=M_BAR, nu=NU_BAR, col=1):
    """The curves of a simulated event at period t.

    The original AS curve, the AS curves of as_periods (the last one solid, the
    earlier ones light teal), and every AD curve up to period t (today's in blue,
    the older ones dashed gray). Used by Figs. 6 to 15.

    Arguments
        fig        : the figure to draw on
        path       : the simulated event, a table from simulate
        t          : the period shown
        as_periods : the periods whose AS curves are drawn
        m          : the policy response, m-bar
        nu         : the slope of the AS curve, nu-bar
        col        : the panel, 1 or 2
    """
    # Step 1: the original AS and today's. `path.pi_e[s]` is the value of the column
    # pi_e in the row of period s; today's AS crosses Y~ = 0 at pi_e + o
    first, last = path.pi_e[0], as_periods[-1]
    today = path.pi_e[last] + path.o[last]
    # two AS labels closer than this would overlap (a steep AS exits at the top)
    near = 0.6 * max(1, nu)
    same = today == first
    # Step 2: the original AS: solid teal if it is today's, dashed gray otherwise,
    # with no label on top of today's label. `"AS" if c else ""` picks the first
    # value when the condition c holds, the second otherwise
    old_label = "AS" if same or abs(today - first) > near else ""
    color, dash = (TEAL, "solid") if same else (GRAY, "dash")
    add_as(fig, old_label, color, first, nu, dash=dash, col=col)
    # Step 3: the AS curves of as_periods, except those equal to the original AS
    for s in as_periods:
        start = path.pi_e[s] + path.o[s]
        if start != first:
            # a label on the last one, and on the first one if it is far enough away
            named = s == last or (s == as_periods[0] and abs(start - today) > near)
            label = f"AS<sub>{s}</sub>" if named else ""
            color = TEAL if s == last else FADED     # the earlier ones light teal
            add_as(fig, label, color, path.pi_e[s], nu, path.o[s], col=col)
    # Step 4: every AD curve up to period t, each one once. `drawn` lists the pairs
    # (a, target) already drawn; `x in some_list` is true when x is one of them
    drawn = []
    for s in range(t + 1):
        pair = (path.a[s], path.target[s])
        if pair not in drawn:
            drawn.append(pair)
            name = "AD" if s == 0 else f"AD<sub>{s}</sub>"
            # how far this AD lies from today's: 0 for today's AD
            shift = abs(pair[0] - path.a[t] + B_BAR * m * (pair[1] - path.target[t]))
            # no label when an old label would sit on today's label
            if 0 < shift * min(1, 1 / (B_BAR * m)) < 0.6:
                name = ""
            # today's AD in blue, the older ones dashed gray
            color, dash = (BLUE, "solid") if shift == 0 else (GRAY, "dash")
            add_ad(fig, name, color, pair[0], pair[1], m, dash=dash, col=col)
```

```python
# kind: drawing
# @title Drawing code: Figs. 6 to 15, the path of an event
def add_event_path(fig, path, t, letters, col=1):
    """The economy's path from A (period 0) to period t.

    Dots, an arrow from each period to the next, and the textbook's letters.
    Used by Figs. 6 to 15.

    Arguments
        fig     : the figure to draw on
        path    : the simulated event, a table from simulate
        t       : the last period drawn
        letters : {period: letter}, the textbook's letters, e.g. {1: "B"}
        col     : the panel, 1 or 2
    """
    # Step 1: point A, the old steady state of period 0
    add_point(fig, path.Y[0], path.pi[0], "A", col)
    # Step 2: one arrow and one dot per period
    for s in range(1, t + 1):
        add_arrow(fig, path.Y[s - 1], path.pi[s - 1], path.Y[s], path.pi[s], col)
        # with no shock, no letter on top of A
        moved = (path.Y[s], path.pi[s]) != (path.Y[0], path.pi[0])
        if s in letters and moved:
            add_point(fig, path.Y[s], path.pi[s], letters[s], col)
        else:
            add_point(fig, path.Y[s], path.pi[s], "", col, guides=False)
```

```python
# kind: drawing
# @title Drawing code: Figs. 6 and 8, the economy t periods after an inflation shock
# the textbook's letters for periods 1-3
SHOCK_LETTERS = {1: "B", 2: "C", 3: "D"}


def inflation_shock(o=2.0, t=1, m=M_BAR, nu=NU_BAR):
    """The AS/AD diagram t periods after a one-period inflation shock o.

    Draws Figs. 6 and 8 (adapted from Figs. 13.6 and 13.8 in Jones).

    Arguments
        o  : the inflation shock in period 1, o-bar
        t  : the period shown
        m  : the policy response, m-bar
        nu : the slope of the AS curve, nu-bar
    Returns
        a Plotly figure
    """
    # Step 1: simulate the event: the shock o hits in period 1 only
    path = simulate(NO_SHOCK, shock_list(o, 1), m=m, nu=nu)
    # Step 2: the curves of periods 1 to t, and the path so far
    fig = asad_figure()
    add_event_curves(fig, path, t, list(range(1, t + 1)), m, nu)
    add_event_path(fig, path, t, SHOCK_LETTERS)
    # Step 3: the title reports period t. `path.loc[t]` is the row of period t, and
    # `now.pi` its value in the column pi. `round(x, 2) + 0.0` rounds to two
    # decimals; adding 0.0 turns a rounded -0.0 into 0.0, so no title shows "-0.00"
    now = path.loc[t]
    Y_now = round(now.Y, 2) + 0.0
    asad_axes(
        fig,
        f"Period {t}: π = {now.pi:.2f}%, Ỹ = {Y_now:.2f}%   "
        f"(shock ō = {o:.1f} in period 1 only)",
    )
    return fig
```

```python
# kind: widget
# Fig. 6 with sliders. `IntSlider` is a slider for whole numbers, here the period t
interact(
    inflation_shock,
    o=FloatSlider(value=2.0, min=-2.0, max=4.0, step=0.5,
                  description="inflation shock ō", style=WIDE),
    t=IntSlider(value=1, min=1, max=12, step=1,
                description="period t", style=WIDE),
    m=FloatSlider(value=0.5, min=0.25, max=2.0, step=0.25,
                  description="policy response m̄", style=WIDE),
    nu=FloatSlider(value=1.0, min=0.25, max=2.0, step=0.25,
                   description="AS slope ν̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 6 with a precomputed slider for the size of the shock
# one picture of Fig. 6 per size of the shock o-bar
slider_figure(
    inflation_shock,
    "o",
    [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0],     # the values of o-bar
    start=2.0,
    label="inflation shock ō",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 7: Two periods after an inflation shock

```python
# kind: drawing
# @title Drawing code: Fig. 7, two periods after an inflation shock
def two_periods(o=2.0, m=M_BAR, nu=NU_BAR):
    """The AS curve of period 2 (a) and the move from B to C (b).

    Draws Fig. 7 (adapted from Fig. 13.7 in Jones).

    Arguments
        o  : the inflation shock in period 1, o-bar
        m  : the policy response, m-bar
        nu : the slope of the AS curve, nu-bar
    Returns
        a Plotly figure
    """
    # Step 1: simulate the event: the shock o hits in period 1 only
    path = simulate(NO_SHOCK, shock_list(o, 1), m=m, nu=nu)
    # Step 2: two panels; `for col in [1, 2]:` draws the same curves in both
    fig = asad_figure(
        2,
        (
            "(a) Period 2: the AS curve moves to AS<sub>2</sub>",
            "(b) Period 2: the Fed steers the economy to C",
        ),
    )
    for col in [1, 2]:
        add_event_curves(fig, path, 2, [1, 2], m, nu, col)
    # Step 3: panel (a): the path to B, and a dot where AS2 crosses Y~ = 0, at pi_1
    add_event_path(fig, path, 1, SHOCK_LETTERS, col=1)
    add_point(fig, 0.0, path.pi[1], "", col=1)
    # panel (b): the path on to C
    add_event_path(fig, path, 2, SHOCK_LETTERS, col=2)
    # Step 4: the title reports where AS2 starts, and point C
    now = path.loc[2]
    asad_axes(
        fig,
        f"Period 2: AS₂ starts from π₁ = {path.pi[1]:.2f}%; "
        f"C: π = {now.pi:.2f}%, Ỹ = {now.Y:.2f}%",
        panels=2,
    )
    return fig
```

```python
# kind: widget
# Fig. 7 with sliders for the shock and the two parameters
interact(
    two_periods,
    o=FloatSlider(value=2.0, min=-2.0, max=4.0, step=0.5,
                  description="inflation shock ō", style=WIDE),
    m=FloatSlider(value=0.5, min=0.25, max=2.0, step=0.25,
                  description="policy response m̄", style=WIDE),
    nu=FloatSlider(value=1.0, min=0.25, max=2.0, step=0.25,
                   description="AS slope ν̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 7 with a precomputed slider for the policy response
# one picture of Fig. 7 per value of m-bar
slider_figure(
    two_periods,
    "m",
    [0.25, 0.5, 1.0, 1.5, 2.0],     # the values of m-bar
    start=0.5,
    label="policy response m̄",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 8: Three periods after an inflation shock

```python
# kind: widget
# Fig. 8: the same function as Fig. 6, now starting at period t = 3
interact(
    inflation_shock,
    o=FloatSlider(value=2.0, min=-2.0, max=4.0, step=0.5,
                  description="inflation shock ō", style=WIDE),
    t=IntSlider(value=3, min=1, max=12, step=1,
                description="period t", style=WIDE),
    m=FloatSlider(value=0.5, min=0.25, max=2.0, step=0.25,
                  description="policy response m̄", style=WIDE),
    nu=FloatSlider(value=1.0, min=0.25, max=2.0, step=0.25,
                   description="AS slope ν̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 8 with a precomputed slider for the period
# one picture of Fig. 8 per period t
slider_figure(
    inflation_shock,
    "t",
    [1, 2, 3, 4, 5, 6, 8],     # the periods shown
    start=3,
    label="period t",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 9: The effects of an inflation shock: summary

```python
# kind: model
def inflation_shock_episode(o, m, nu):
    """The whole inflation-shock episode, and its two key numbers (Fig. 9).

    Equations (5) and (6) period by period (simulate); the sum of output is the
    total recession of equation (8), -o-bar / nu-bar

    Arguments
        o  : the inflation shock in period 1, o-bar
        m  : the policy response, m-bar
        nu : the slope of the AS curve, nu-bar
    Returns
        path  : the simulated event, one row per period
        peak  : the highest inflation rate, in percent
        total : the sum of output Y~ over all periods
    """
    # the shock o hits in period 1 only
    path = simulate(NO_SHOCK, shock_list(o, 1), m=m, nu=nu)
    # the peak of inflation, and the total recession (equation 8)
    peak = path.pi.max()
    total = path.Y.sum()
    return path, peak, total
```

```python
# kind: drawing
# @title Drawing code: Figs. 9, 11 and 15, inflation and output over time
def add_time_paths(fig, path, col=2):
    """Inflation and output over time, with the inflation target, in panel col.

    Panel (b) of Figs. 9, 11 and 15.

    Arguments
        fig  : the two-panel figure
        path : the simulated event, a table from simulate
        col  : the panel to draw in
    """
    # Step 1: inflation and output, one dot per period
    inflation = go.Scatter(
        x=path.period,
        y=path.pi,
        name="Inflation π",
        mode="lines+markers",
        line=dict(color=BLUE, width=3),
    )
    fig.add_trace(inflation, row=1, col=col)
    output = go.Scatter(
        x=path.period,
        y=path.Y,
        name="Output Ỹ",
        mode="lines+markers",
        line=dict(color=GREEN, width=3),
    )
    fig.add_trace(output, row=1, col=col)
    # Step 2: the target, a dotted gray line
    target = go.Scatter(
        x=[0, T_MAX],
        y=[path.target[1], path.target[1]],
        name="Target π̄",
        mode="lines",
        line=dict(color=GRAY, width=2, dash="dot"),
    )
    fig.add_trace(target, row=1, col=col)
    # Step 3: the axes; the vertical one wider than -3 to 7 only if a path leaves it
    fig.update_xaxes(
        title_text="Period",
        range=[-0.5, T_MAX + 0.5],
        tickvals=[0, 5, 10, 15, 20],
        row=1,
        col=col,
    )
    low = min(-3, path.Y.min() - 0.5, path.pi.min() - 0.5)
    high = max(7, path.pi.max() + 0.5)
    fig.update_yaxes(
        title_text="Percent",
        range=[low, high],
        tickvals=list(range(-12, 14, 2)),
        row=1,
        col=col,
    )
```

```python
# kind: drawing
# @title Drawing code: Fig. 9, the summary of an event and of the inflation shock
def event_summary(path, letters, as_periods, m=M_BAR, nu=NU_BAR):
    """The whole path in the AS/AD diagram (a) and the same path over time (b).

    Draws Figs. 9, 11 and 15 (adapted from Figs. 13.9, 13.11 and 13.15 in Jones),
    without their titles.

    Arguments
        path       : the simulated event, a table from simulate
        letters    : {period: letter}, the textbook's letters
        as_periods : the periods whose AS curves are drawn
        m          : the policy response, m-bar
        nu         : the slope of the AS curve, nu-bar
    Returns
        a Plotly figure
    """
    # panel (a): the AS/AD diagram with the whole path; panel (b): the time paths
    titles = ("(a) The AS/AD diagram", "(b) Inflation and output over time")
    fig = asad_figure(2, titles)
    add_event_curves(fig, path, T_MAX, as_periods, m, nu)
    add_event_path(fig, path, T_MAX, letters)
    add_time_paths(fig, path)
    return fig


def inflation_shock_summary(o=2.0, m=M_BAR, nu=NU_BAR):
    """A one-period inflation shock o, from the jump to B back to the steady state A.

    Draws Fig. 9 (adapted from Fig. 13.9 in Jones).

    Arguments
        o  : the inflation shock in period 1, o-bar
        m  : the policy response, m-bar
        nu : the slope of the AS curve, nu-bar
    Returns
        a Plotly figure
    """
    # Step 1: the episode and its numbers (inflation_shock_episode)
    path, peak, total = inflation_shock_episode(o, m, nu)
    # Step 2: both panels, with the letter B and the AS curve of period 1
    fig = event_summary(path, {1: "B"}, [1], m, nu)
    # Step 3: the title reports the peak and the total recession
    total = round(total, 2) + 0.0                    # + 0.0 avoids "-0.00"
    asad_axes(
        fig,
        f"Shock ō = {o:.1f}: inflation peaks at {peak:.2f}%; sum of Ỹ = {total:.2f}",
    )
    return fig
```

```python
# kind: widget
# Fig. 9 with sliders for the shock and the two parameters
interact(
    inflation_shock_summary,
    o=FloatSlider(value=2.0, min=-2.0, max=4.0, step=0.5,
                  description="inflation shock ō", style=WIDE),
    m=FloatSlider(value=0.5, min=0.25, max=2.0, step=0.25,
                  description="policy response m̄", style=WIDE),
    nu=FloatSlider(value=1.0, min=0.25, max=2.0, step=0.25,
                   description="AS slope ν̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 9 with a precomputed slider for the slope of the AS curve
# one picture of Fig. 9 per value of nu-bar
slider_figure(
    inflation_shock_summary,
    "nu",
    [0.25, 0.5, 1.0, 1.5, 2.0],     # the values of nu-bar
    start=1.0,
    label="AS slope ν̄",
)
```

```python
# kind: model
# The inflation shock, period by period, with the gap to the target
path = simulate(NO_SHOCK, shock_list(2.0, 1))
path["gap"] = path.pi - PI_BAR                   # inflation minus the target
# this period's gap divided by last period's: `path.gap.shift(1)` moves the
# column down by one row, so each row sees last period's gap
path["gap ratio"] = path.gap / path.gap.shift(1)
# `path.loc[0:6, [...]]` keeps rows 0 to 6 and the listed columns
path.loc[0:6, ["period", "Y", "pi", "gap", "gap ratio"]].round(3)
```

```python
# kind: model
# Your turn: try it here

```

## Event 2: disinflation

### Fig. 10: The initial response to disinflation

```python
# kind: drawing
# @title Drawing code: Fig. 10, the economy t periods after the target is cut
def disinflation(pi_new=2.0, t=1, m=M_BAR, nu=NU_BAR):
    """The AS/AD diagram t periods after the target is cut from PI_OLD to pi_new.

    Draws Fig. 10 (adapted from Figs. 13.10 and 13.11 in Jones); from period 2 on,
    it also marks the new steady state C.

    Arguments
        pi_new : the new inflation target, pi-bar'
        t      : the period shown
        m      : the policy response, m-bar
        nu     : the slope of the AS curve, nu-bar
    Returns
        a Plotly figure
    """
    # Step 1: simulate the event: inflation starts at PI_OLD, the target is pi_new
    path = simulate(NO_SHOCK, NO_SHOCK, PI_OLD, pi_new, m, nu)
    # Step 2: the curves of periods 1 to t, the path so far, and C after period 1
    fig = asad_figure()
    add_event_curves(fig, path, t, list(range(1, t + 1)), m, nu)
    add_event_path(fig, path, t, {1: "B"})
    if t > 1:
        add_point(fig, 0.0, pi_new, "C")             # the new steady state
    # Step 3: the title reports period t (+ 0.0 avoids "-0.00")
    now = path.loc[t]
    Y_now = round(now.Y, 2) + 0.0
    asad_axes(
        fig,
        f"Target {PI_OLD:.1f} → {pi_new:.1f}%.  "
        f"Period {t}: π = {now.pi:.2f}%, Ỹ = {Y_now:.2f}%",
    )
    return fig
```

```python
# kind: widget
# Fig. 10 with sliders for the new target, the period and the two parameters
interact(
    disinflation,
    pi_new=FloatSlider(value=2.0, min=0.0, max=4.0, step=0.5,
                       description="new target π̄′ (%)", style=WIDE),
    t=IntSlider(value=1, min=1, max=12, step=1,
                description="period t", style=WIDE),
    m=FloatSlider(value=0.5, min=0.25, max=2.0, step=0.25,
                  description="policy response m̄", style=WIDE),
    nu=FloatSlider(value=1.0, min=0.25, max=2.0, step=0.25,
                   description="AS slope ν̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 10 with a precomputed slider for the new target
# one picture of Fig. 10 per value of the new target
slider_figure(
    disinflation,
    "pi_new",
    [0.0, 1.0, 2.0, 3.0, 4.0],     # the values of pi-bar'
    start=2.0,
    label="new target π̄′ (%)",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 11: The dynamics of disinflation

```python
# kind: model
def disinflation_episode(pi_new, m, nu):
    """The whole disinflation, and the output it costs (Fig. 11).

    Equations (5) and (6) period by period (simulate); by equation (8), the output
    lost is close to (pi-bar - pi-bar') / nu-bar

    Arguments
        pi_new : the new inflation target, pi-bar'
        m      : the policy response, m-bar
        nu     : the slope of the AS curve, nu-bar
    Returns
        path : the simulated event, one row per period
        loss : the output lost over all periods, in percent of potential output
    """
    # inflation starts at the old target PI_OLD; the new target is pi_new
    path = simulate(NO_SHOCK, NO_SHOCK, PI_OLD, pi_new, m, nu)
    # the output lost: minus the sum of output over all periods
    loss = -path.Y.sum()
    return path, loss
```

```python
# kind: drawing
# @title Drawing code: Fig. 11, the dynamics of disinflation
def disinflation_summary(pi_new=2.0, m=M_BAR, nu=NU_BAR):
    """From A through B to the new steady state C, in the diagram and over time.

    Draws Fig. 11 (adapted from Fig. 13.11 in Jones).

    Arguments
        pi_new : the new inflation target, pi-bar'
        m      : the policy response, m-bar
        nu     : the slope of the AS curve, nu-bar
    Returns
        a Plotly figure
    """
    # Step 1: the episode and its cost (disinflation_episode)
    path, loss = disinflation_episode(pi_new, m, nu)
    # Step 2: both panels, with the letter B, the last AS curve and the point C
    fig = event_summary(path, {1: "B"}, [T_MAX], m, nu)
    add_point(fig, 0.0, pi_new, "C")
    # Step 3: the title reports the output lost
    loss = round(loss, 2) + 0.0                      # + 0.0 avoids "-0.00"
    asad_axes(
        fig,
        f"Target {PI_OLD:.1f} → {pi_new:.1f}%: "
        f"output lost over {T_MAX} periods = {loss:.2f}%",
    )
    return fig
```

```python
# kind: widget
# Fig. 11 with sliders for the new target and the two parameters
interact(
    disinflation_summary,
    pi_new=FloatSlider(value=2.0, min=0.0, max=4.0, step=0.5,
                       description="new target π̄′ (%)", style=WIDE),
    m=FloatSlider(value=0.5, min=0.25, max=2.0, step=0.25,
                  description="policy response m̄", style=WIDE),
    nu=FloatSlider(value=1.0, min=0.25, max=2.0, step=0.25,
                   description="AS slope ν̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 11 with a precomputed slider for the policy response
# one picture of Fig. 11 per value of m-bar
slider_figure(
    disinflation_summary,
    "m",
    [0.25, 0.5, 1.0, 1.5, 2.0],     # the values of m-bar
    start=0.5,
    label="policy response m̄",
)
```

```python
# kind: model
# Your turn: try it here

```

## Event 3: a positive aggregate demand shock

### Fig. 12: A positive aggregate demand shock

```python
# kind: drawing
# @title Drawing code: Figs. 12 to 14, the economy t periods after a demand shock
# the textbook's letters for periods 1, 8 and 10
DEMAND_LETTERS = {1: "B", 8: "C", 10: "D"}


def demand_shock(a=2.0, t=1, m=M_BAR, nu=NU_BAR):
    """The AS/AD diagram t periods after a demand shock a that lasts to period A_LAST.

    Draws Figs. 12 to 14 (adapted from Figs. 13.12 to 13.14 in Jones).

    Arguments
        a  : the demand shock in periods 1 to A_LAST, a-bar
        t  : the period shown
        m  : the policy response, m-bar
        nu : the slope of the AS curve, nu-bar
    Returns
        a Plotly figure
    """
    # Step 1: simulate the event: the shock a lasts from period 1 to A_LAST
    path = simulate(shock_list(a, A_LAST), NO_SHOCK, m=m, nu=nu)
    # Step 2: the curves of periods 1 to t, and the path so far
    fig = asad_figure()
    add_event_curves(fig, path, t, list(range(1, t + 1)), m, nu)
    add_event_path(fig, path, t, DEMAND_LETTERS)
    # Step 3: the title reports period t (+ 0.0 avoids "-0.00")
    now = path.loc[t]
    Y_now = round(now.Y, 2) + 0.0
    asad_axes(
        fig,
        f"Period {t}: π = {now.pi:.2f}%, Ỹ = {Y_now:.2f}%   "
        f"(ā = {a:.1f} in periods 1–{A_LAST})",
    )
    return fig
```

```python
# kind: widget
# Fig. 12 with sliders; the period goes up to 20, past the end of the shock
interact(
    demand_shock,
    a=FloatSlider(value=2.0, min=-3.0, max=4.0, step=0.5,
                  description="demand shock ā", style=WIDE),
    t=IntSlider(value=1, min=1, max=20, step=1,
                description="period t", style=WIDE),
    m=FloatSlider(value=0.5, min=0.25, max=2.0, step=0.25,
                  description="policy response m̄", style=WIDE),
    nu=FloatSlider(value=1.0, min=0.25, max=2.0, step=0.25,
                   description="AS slope ν̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 12 with a precomputed slider for the demand shock
# one picture of Fig. 12 per value of a-bar
slider_figure(
    demand_shock,
    "a",
    [-2.0, -1.0, 0.0, 1.0, 2.0, 3.0, 4.0],     # the values of a-bar
    start=2.0,
    label="demand shock ā",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 13: Dynamics as the AS curve shifts

```python
# kind: widget
# Fig. 13: the same function as Fig. 12, now starting at period t = 8
interact(
    demand_shock,
    a=FloatSlider(value=2.0, min=-3.0, max=4.0, step=0.5,
                  description="demand shock ā", style=WIDE),
    t=IntSlider(value=8, min=1, max=20, step=1,
                description="period t", style=WIDE),
    m=FloatSlider(value=0.5, min=0.25, max=2.0, step=0.25,
                  description="policy response m̄", style=WIDE),
    nu=FloatSlider(value=1.0, min=0.25, max=2.0, step=0.25,
                   description="AS slope ν̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 13 with a precomputed slider for the period
# one picture of Fig. 13 per period t, while the shock lasts
slider_figure(
    demand_shock,
    "t",
    [1, 2, 3, 4, 6, 8, 9],     # the periods shown
    start=8,
    label="period t",
)
```

```python
# kind: model
# Inflation at point C: equation (9), against the simulation after eight periods
a, path = 2.0, simulate(shock_list(2.0, A_LAST), NO_SHOCK)
print(f"pi_c = pi_bar + a / (b m) = {PI_BAR + a / (B_BAR * M_BAR):.3f}%")
print(f"Simulated inflation in period 8 (the textbook's pi_8): {path.pi[8]:.3f}%")
print(f"Simulated output in period 8: {path.Y[8]:.3f}%")
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 14: The unraveling after the aggregate demand shock ends

```python
# kind: widget
# Fig. 14: the same function as Fig. 12, now starting at period t = 10
interact(
    demand_shock,
    a=FloatSlider(value=2.0, min=-3.0, max=4.0, step=0.5,
                  description="demand shock ā", style=WIDE),
    t=IntSlider(value=10, min=1, max=20, step=1,
                description="period t", style=WIDE),
    m=FloatSlider(value=0.5, min=0.25, max=2.0, step=0.25,
                  description="policy response m̄", style=WIDE),
    nu=FloatSlider(value=1.0, min=0.25, max=2.0, step=0.25,
                   description="AS slope ν̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 14 with a precomputed slider for the period
# one picture of Fig. 14 per period t, after the shock ends
slider_figure(
    demand_shock,
    "t",
    [9, 10, 11, 12, 14, 16, 20],     # the periods shown
    start=10,
    label="period t",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 15: A positive aggregate demand shock: summary

```python
# kind: model
def demand_shock_episode(a, last, m, nu):
    """The boom-and-bust cycle of a demand shock, and its two key numbers (Fig. 15).

    Equations (5) and (6) period by period (simulate), with the shock a in periods 1
    to last

    Arguments
        a    : the demand shock, a-bar
        last : the last period of the shock
        m    : the policy response, m-bar
        nu   : the slope of the AS curve, nu-bar
    Returns
        path  : the simulated event, one row per period
        peak  : the highest inflation rate, in percent
        total : the sum of output Y~ over all periods (the boom minus the recession)
    """
    # the shock a lasts from period 1 to last
    path = simulate(shock_list(a, last), NO_SHOCK, m=m, nu=nu)
    # the peak of inflation, and the sum of output over the whole cycle
    peak = path.pi.max()
    total = path.Y.sum()
    return path, peak, total
```

```python
# kind: drawing
# @title Drawing code: Fig. 15, the summary of a demand shock
def demand_shock_summary(a=2.0, last=A_LAST, m=M_BAR, nu=NU_BAR):
    """A demand shock a in periods 1 to last, in the AS/AD diagram and over time.

    Draws Fig. 15 (adapted from Fig. 13.15 in Jones).

    Arguments
        a    : the demand shock, a-bar
        last : the last period of the shock
        m    : the policy response, m-bar
        nu   : the slope of the AS curve, nu-bar
    Returns
        a Plotly figure
    """
    # Step 1: the episode and its numbers (demand_shock_episode)
    path, peak, total = demand_shock_episode(a, last, m, nu)
    # Step 2: both panels; C and D mark the last period of the shock and the next
    letters = {1: "B", last: "C", last + 1: "D"}
    fig = event_summary(path, letters, [last], m, nu)
    # Step 3: the title reports the peak and the sum of output
    total = round(total, 2) + 0.0                    # + 0.0 avoids "-0.00"
    asad_axes(
        fig,
        f"ā = {a:.1f} in periods 1–{last}: π peaks at {peak:.2f}%; "
        f"sum of Ỹ = {total:.2f}",
    )
    return fig
```

```python
# kind: widget
# Fig. 15 with sliders for the shock, its last period and the two parameters
interact(
    demand_shock_summary,
    a=FloatSlider(value=2.0, min=-3.0, max=4.0, step=0.5,
                  description="demand shock ā", style=WIDE),
    last=IntSlider(value=9, min=2, max=15, step=1,
                   description="last period of the shock", style=WIDE),
    m=FloatSlider(value=0.5, min=0.25, max=2.0, step=0.25,
                  description="policy response m̄", style=WIDE),
    nu=FloatSlider(value=1.0, min=0.25, max=2.0, step=0.25,
                   description="AS slope ν̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 15 with a precomputed slider for the shock's last period
# one picture of Fig. 15 per last period of the shock
slider_figure(
    demand_shock_summary,
    "last",
    [2, 3, 5, 7, 9, 12],     # the values of the last period
    start=9,
    label="last period of the shock",
)
```

```python
# kind: model
# Your turn: try it here

```

## Empirical evidence

### Fig. 16: The fed funds rate, actual and predicted

```python
# kind: model
# Load the data of Fig. 16. `pd.read_csv` reads a data file into a DataFrame, a
# table with named columns; `parse_dates=["date"]` turns text such as
# "1960-01-01" into real dates, and `.tail()` shows the last five rows
taylor = pd.read_csv(DATA_URL + "taylor_rule.csv", parse_dates=["date"])
taylor.tail()
```

```python
# kind: model
# Load the policy rates and core inflation of 33 economies
rules = pd.read_csv(DATA_URL + "taylor_rule_countries.csv", parse_dates=["date"])
# the first and the last quarter with both series, for the first eight economies:
# `.groupby("country")` splits the table by country, and `.agg(["min", "max"])`
# gives the earliest and the latest date of each
rules.dropna().groupby("country").date.agg(["min", "max"]).head(8)
```

```python
# kind: model
def policy_rule(pi, r_bar=2.0, m=M_BAR, pi_bar=PI_BAR):
    """The nominal interest rate that the policy rule sets.

    Equation (10):  i = r-bar + pi + m-bar (pi - pi-bar)

    Arguments
        pi     : inflation, in percent (one number or a whole column)
        r_bar  : the real interest rate in the long run, r-bar
        m      : the policy response, m-bar
        pi_bar : the inflation target, pi-bar
    Returns
        the nominal interest rate i, in percent
    """
    # the Fisher equation, i = R + pi, turns the rule for R into a rule for i
    return r_bar + pi + m * (pi - pi_bar)
```

```python
# kind: model
# Bolivia, kept apart: the overnight interbank rate, a proxy for the policy rate (the
# central bank sets no policy-rate target), and headline CPI inflation (no core series)
bolivia_rules = pd.DataFrame({
    "policy_rate": bolivia_series("interbank_q"),
    "core_inflation": bolivia_series("inflation_q"),
}).rename_axis("date").reset_index()
bolivia_rules["date"] = pd.to_datetime(bolivia_rules.date)
bolivia_rules = bolivia_rules[bolivia_rules.date >= "1995-01-01"]
bolivia_rules["country"] = "Bolivia"


def fed_funds_data(r_bar, m, country):
    """The actual policy rate of one economy, the rule's rate, and their gap (Fig. 16).

    Equation (10), computed by policy_rule, with the economy's core inflation

    Arguments
        r_bar   : r-bar in the rule
        m       : m-bar in the rule
        country : the economy, e.g. "United States"
    Returns
        chart  : a table with the date, the actual rate and the rule's rate
        actual : the name of the actual rate's column
        gap    : actual minus rule, average since 2009, in points (NaN: no data)
    """
    # Step 1: the rows of the economy; for the U.S. the rate is the fed funds rate
    rows = bolivia_rules if country == "Bolivia" else rules
    part = rows[rows.country == country]
    actual = "Actual policy rate"
    if country == "United States":
        actual = "Actual fed funds rate"
    if country == "Bolivia":
        actual = "Bolivia: interbank rate (proxy)"
    # Step 2: one table with both rates
    chart = pd.DataFrame(
        {
            "date": part.date,
            actual: part.policy_rate,
            "Policy rule": policy_rule(part.core_inflation, r_bar, m),
        }
    )
    # Step 3: the average gap since 2009; + 0.0 turns a rounded -0.00 into 0.00
    since_2009 = (chart[actual] - chart["Policy rule"])[chart.date >= "2009-01-01"]
    gap = round(since_2009.mean(), 2) + 0.0
    return chart, actual, gap
```

```python
# kind: drawing
# @title Drawing code: Fig. 16, the actual policy rate and the rule
def fed_funds_chart(r_bar=2.0, m=M_BAR, country="United States"):
    """The actual policy rate of one economy and the rate predicted by the policy rule.

    Draws Fig. 16 (inspired by Fig. 13.16 in Jones).

    Arguments
        r_bar   : r-bar in the rule
        m       : m-bar in the rule
        country : the economy, e.g. "United States"
    Returns
        a Plotly figure
    """
    # Step 1: the data of the chart (fed_funds_data)
    chart, actual, gap = fed_funds_data(r_bar, m, country)
    lines = chart[[actual, "Policy rule"]]
    # Step 2: the vertical axis: -1 to 22, wider only when an economy needs it
    low, high, ticks = -1, 22, [0, 4, 8, 12, 16, 20]
    for wider_low, wider_high, wider_ticks in [(-5, 45, None), (-10, 110, None)]:
        if lines.min().min() < low or lines.max().max() > high:
            low, high, ticks = wider_low, wider_high, wider_ticks
    # Step 3: the title reports the gap; `np.isnan(gap)` is true when there were
    # no quarters to average
    title = (
        f"Rule with r̄ = {r_bar:.1f}, m̄ = {m:.2f}: "
        f"actual minus rule since 2009 = {gap:.2f} points"
    )
    if np.isnan(gap):
        title = f"Rule with r̄ = {r_bar:.1f}, m̄ = {m:.2f} (no data since 2009)"
    # the legend's title: the economy, with a note when a line leaves the chart
    off = lines.min().min() < low or lines.max().max() > high
    legend = country + (" (off the chart)" if off else "")
    # Step 4: `px.line` with a list `y=[...]` draws one line per column
    fig = px.line(
        chart,
        x="date",
        y=[actual, "Policy rule"],
        color_discrete_sequence=[BLUE, GREEN],
        title=title,
        labels={"date": "Year", "value": "Percent", "variable": "Series"},
    )
    fig.update_traces(line_width=2.5)
    # the rule dashed: `selector=dict(name=...)` changes only the trace of that name
    fig.update_traces(line_dash="dash", selector=dict(name="Policy rule"))
    # Step 5: the axes and the legend
    fig.update_layout(
        xaxis_range=["1958-01-01", "2027-12-31"],
        yaxis=dict(range=[low, high], tickvals=ticks),
        legend=dict(x=0.99, y=0.99, xanchor="right", yanchor="top"),
        legend_title_text=legend,
    )
    # Bolivia's lines carry the tag the website uses to find them
    if country == "Bolivia":
        fig.update_traces(meta="BOL")
    return fig
```

```python
# kind: widget
# Fig. 16 with sliders for the rule and a menu for the economy: `Dropdown` shows
# its options as a menu
interact(
    fed_funds_chart,
    r_bar=FloatSlider(value=2.0, min=0.0, max=3.0, step=0.5,
                      description="r̄ in the rule (%)", style=WIDE),
    m=FloatSlider(value=0.5, min=0.0, max=1.0, step=0.25,
                  description="m̄ in the rule", style=WIDE),
    country=Dropdown(options=sorted(list(rules.country.unique()) + ["Bolivia"]),
                     value="United States", description="country", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 16 with a precomputed slider for r̄
def fed_funds_with_bolivia(r_bar):
    """Fig. 16 for the United States, with Bolivia's interbank rate (a proxy).

    Arguments
        r_bar : r-bar in the rule
    Returns
        a Plotly figure
    """
    fig = fed_funds_chart(r_bar)
    rate = bolivia_rules.dropna(subset=["policy_rate"])
    fig.add_trace(go.Scatter(
        x=rate.date,
        y=rate.policy_rate,
        name="Bolivia: interbank rate (proxy)",
        mode="lines",
        line=dict(color=INFLATION_COLORS["Bolivia"], width=2),
    ))
    return fig


# one picture of Fig. 16 per value of r-bar; `compact` keeps the saved page small
fig = slider_figure(
    fed_funds_with_bolivia,
    "r_bar",
    [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0],     # the values of r-bar
    start=2.0,
    label="r̄ in the rule (%)",
)
# Bolivia's line: in the legend in the step shown, hidden in the others
legend_bolivia(fig)
compact(fig)
```

```python
# kind: website
# @title Website version: Fig. 16 with a menu for the country
# one picture of Fig. 16 per economy, with Taylor's numbers r-bar = 2, m-bar = 1/2
menu_figure(
    fed_funds_chart,
    "country",
    sorted(list(rules.country.unique()) + ["Bolivia"]),
    "United States",
)
```

```python
# kind: model
# Step 1: the rule's rate in every quarter, and the actual rate minus the rule
taylor["rule"] = policy_rule(taylor.core_inflation)
taylor["gap"] = taylor.fed_funds - taylor.rule
# Step 2: the average gap in five episodes;
# `taylor[(taylor.date >= start) & (taylor.date <= end)]` keeps the quarters
# between two dates
for start, end in [
    ("1967", "1980-12-31"),
    ("1990", "1993-12-31"),
    ("2001", "2004-12-31"),
    ("2009", "2020-12-31"),
    ("2021", "2022-12-31"),
]:
    part = taylor[(taylor.date >= start) & (taylor.date <= end)]
    print(
        f"{start}-{end[:4]}: actual minus rule = "
        f"{part.gap.mean():+.2f} points on average"
    )
# Step 3: the correlation over the textbook's years. `.corr()` gives the
# correlation between two columns: 1 means they move perfectly together
book_span = taylor[taylor.date <= "2023-01-01"]
print(
    "Correlation of the actual rate with the rule, 1960Q1-2023Q1: "
    f"{book_span.fed_funds.corr(book_span.rule):.2f}"
)
# Step 4: the highest rate the rule asked for. `idxmax()` gives the row number of
# the largest value, and `:%Y-%m` in an f-string writes a date as year-month
print(
    f"Highest rule rate: {taylor.rule.max():.2f}% "
    f"in {taylor.date[taylor.rule.idxmax()]:%Y-%m}"
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 17: Inflation-output loops in the U.S. economy

```python
# kind: model
# Load the data of Fig. 17, and show four years: `.isin([...])` is true for the
# rows whose value is in the list
loops = pd.read_csv(DATA_URL + "loops_vintages.csv")
loops[loops.year.isin([2009, 2021, 2022, 2025])]
```

```python
# kind: model
# Step 1: the settings of the two periods: the first and the last year, the
# ranges of the two axes, and the ticks of the vertical axis. A dictionary such
# as WINDOWS maps a name to its settings, and `WINDOWS[years]` looks them up
WINDOWS = {
    "1960–1985": (1960, 1985, [-8, 7], [0, 15], [2, 4, 6, 8, 10, 12, 14]),
    "1985–2025": (1985, 2025, [-6, 3], [-1.5, 9], [0, 2, 4, 6, 8]),
}
# Step 2: the two vintages; the textbook used the March 2023 vintage
VINTAGES = {"Current data": "output_gap", "Textbook data": "output_gap_2023"}
# Bolivia, kept apart: the book's output gap and World Bank CPI inflation, from 1987,
# after the hyperinflation (its 11,750 percent of 1985 would flatten every loop)
bolivia_loops = pd.DataFrame({
    "output_gap": bolivia_series("output_gap"),
    "inflation": bolivia_series("inflation"),
}).rename_axis("year").reset_index()
bolivia_loops["year"] = bolivia_loops.year.astype(int)
bolivia_loops = bolivia_loops[bolivia_loops.year >= 1987]
bolivia_loops["country"] = "Bolivia"


def loops_data(years, vintage):
    """The years of one period that have an output gap in the chosen vintage (Fig. 17).

    Arguments
        years   : the period, a key of WINDOWS, e.g. "1960–1985"
        vintage : the data vintage, a key of VINTAGES
    Returns
        part   : the rows of those years, without missing output gaps
        column : the name of the output-gap column of that vintage
    """
    # Step 3: the first and the last year, and the column of the vintage
    first, last = WINDOWS[years][0], WINDOWS[years][1]
    column = VINTAGES[vintage]
    # Step 4: the rows of those years; `dropna` drops the years without a gap
    part = loops[(loops.year >= first) & (loops.year <= last)].dropna(subset=[column])
    return part, column
```

```python
# kind: drawing
# @title Drawing code: Fig. 17, inflation-output loops in the U.S.
# the years with a label (hover shows the others)
KEY_YEARS = [
    1960, 1966, 1969, 1974, 1975, 1979, 1980, 1982, 1985, 1989,
    1991, 2000, 2009, 2011, 2015, 2019, 2020, 2021, 2022, 2025,
]
# labels moved off nearby points
MOVED = {2020: "bottom center", 2021: "middle right", 2025: "bottom center"}


def loops_chart(years="1960–1985", vintage="Current data"):
    """Annual (output gap, inflation) points connected in time order.

    Draws Fig. 17 (inspired by Fig. 13.17 in Jones).

    Arguments
        years   : the period, a key of WINDOWS
        vintage : the data vintage, a key of VINTAGES
    Returns
        a Plotly figure
    """
    # Step 1: the data (loops_data), and the axes of the period
    part, column = loops_data(years, vintage)
    first, last, x_range, y_range, y_ticks = WINDOWS[years]
    # Step 2: a label for the key years only. `.where(key, "")` keeps a value where
    # key is true and puts an empty text elsewhere; `.astype(str)` turns the years
    # into text, and `part.assign(label=...)` returns a copy with the new column
    key = part.year.isin(KEY_YEARS)
    part = part.assign(label=part.year.astype(str).where(key, ""))
    # Step 3: the points, connected in time order
    fig = px.line(
        part,
        x=column,
        y="inflation",
        text="label",
        markers=True,
        hover_name="year",
        labels={
            column: "Output gap, Ỹ (percent)",
            "inflation": "CPI inflation (percent)",
        },
        title=f"Counterclockwise loops, {first}–{part.year.max()} ({vintage.lower()})",
    )
    # Step 4: a label position for every year: `MOVED.get(year, "top center")`
    # looks up year in MOVED and gives "top center" when it is not there
    positions = []
    for year in part.year:
        positions.append(MOVED.get(year, "top center"))
    fig.update_traces(
        line=dict(color=BLUE, width=2),
        marker=dict(color=TEAL, size=7),
        textposition=positions,
    )
    fig.update_layout(
        xaxis=dict(range=x_range, zeroline=True),
        yaxis=dict(range=y_range, tickvals=y_ticks),
    )
    return fig
```

```python
# kind: widget
# Fig. 17 with buttons. `ToggleButtons` shows one button per option, and the
# function receives the text of the chosen button
interact(
    loops_chart,
    years=ToggleButtons(options=list(WINDOWS), value="1960–1985",
                        description="years"),
    vintage=ToggleButtons(options=list(VINTAGES), value="Current data",
                          description="data"),
);
```

```python
# kind: website
# @title Website version: Fig. 17 with buttons for the periods and the data vintages
# Step 1: three pictures: the two periods, and 1985-2022 with the textbook data
choices = [
    ("1960–1985", "Current data"),
    ("1985–2025", "Current data"),
    ("1985–2025", "Textbook data"),
]
names = ["1960–1985", "1985–2025", "1985–2022, textbook data"]
figures = [loops_chart(years, vintage) for years, vintage in choices]
# each picture also gets Bolivia's loops, 1987-2025, which wait in the legend
for f in figures:
    f.add_trace(go.Scatter(
        x=bolivia_loops.output_gap,
        y=bolivia_loops.inflation,
        mode="lines+markers",
        name="Bolivia, 1987–2025<br>(gap estimated by the book)",
        hovertext=bolivia_loops.year,
        line=dict(color=INFLATION_COLORS["Bolivia"], width=1.5),
    ))
# Step 2: copy every trace into one figure; only the first picture's are visible
fig = go.Figure(layout=figures[0].layout)
owner = []
for i, f in enumerate(figures):
    for trace in f.data:
        trace.visible = (i == 0)
        fig.add_trace(trace)
        owner.append(i)
# Step 3: one button per picture: its traces, its title and its axes
buttons = []
for i, (years, vintage) in enumerate(choices):
    first, last, x_range, y_range, y_ticks = WINDOWS[years]
    buttons.append(dict(
        label=names[i],
        method="update",
        args=[{"visible": [o == i for o in owner]},
              {"title.text": figures[i].layout.title.text, "xaxis.range": x_range,
               "yaxis.range": y_range, "yaxis.tickvals": y_ticks}],
    ))
# Step 4: the buttons, between the title and the plot
fig.update_layout(
    margin=dict(t=120),                     # room for the buttons
    updatemenus=[dict(type="buttons", direction="right", x=0, y=1.02,
                      xanchor="left", yanchor="bottom", buttons=buttons)],
)
legend_bolivia(fig)                         # Bolivia waits in the legend
# the legend sits inside the plot, in a spot no line crosses, so the plot keeps its size
fig.update_layout(legend=dict(x=0.01, y=0.88, yanchor="top", bgcolor="rgba(0,0,0,0)"))
fig
```

```python
# kind: model
# The 2009 output gap in the two vintages, and inflation from 2009 to 2011.
# `.set_index("year")` labels the rows by year, so `by_year.loc[2009, "inflation"]`
# picks one value
by_year = loops.set_index("year")
print(
    f"2009 output gap: {by_year.loc[2009, 'output_gap_2023']:.2f}% (textbook data), "
    f"{by_year.loc[2009, 'output_gap']:.2f}% (current data)"
)
print(
    f"Inflation 2009 -> 2011: {by_year.loc[2009, 'inflation']:.2f}% -> "
    f"{by_year.loc[2011, 'inflation']:.2f}%"
)
# the revision since 1985: the current gap minus the textbook's
revision = (loops.output_gap - loops.output_gap_2023)[loops.year >= 1985]
print(
    f"Current minus textbook output gap, 1985-2022: {revision.mean():.2f} points "
    f"on average, {revision.max():.2f} at most"
)
```

```python
# kind: model
# Load the OECD output gaps and the inflation rates, and join them. `merge` joins
# two tables on the columns they share, here `iso3` (a three-letter country
# code), `country` and `year`, and keeps the rows found in both
gaps = pd.read_csv(DATA_URL + "output_gaps_oecd.csv")
prices = pd.read_csv(DATA_URL + "inflation_annual.csv")
eo_loops = gaps.merge(prices, on=["iso3", "country", "year"])
eo_loops[eo_loops.country == "United Kingdom"].head(3)
```

```python
# kind: drawing
# @title Drawing code: Fig. 17, the loops of one economy, with OECD output gaps
def oecd_loops_chart(country="United States"):
    """Annual (output gap, inflation) points of one economy, with OECD output gaps.

    Draws Fig. 17, extended to other economies (inspired by Fig. 13.17 in Jones).

    Arguments
        country : the economy, e.g. "United States"
    Returns
        a Plotly figure
    """
    # Step 1: the rows of the economy, with a label every five years and in the last
    # year: `part.year % 5 == 0` is true for years that end in 0 or 5
    rows = bolivia_loops if country == "Bolivia" else eo_loops
    part = rows[rows.country == country]
    labeled = (part.year % 5 == 0) | (part.year == part.year.max())
    label = part.year.astype(str).where(labeled, "")
    # Step 2: axes that fit the data, with one point to spare on each side;
    # `np.floor` rounds down and `np.ceil` rounds up
    x_range = [np.floor(part.output_gap.min()) - 1, np.ceil(part.output_gap.max()) + 1]
    y_low = np.floor(min(part.inflation.min(), 0)) - 1
    y_range = [y_low, np.ceil(part.inflation.max()) + 1]
    # Bolivia's output gap is the book's estimate, not the OECD's
    source = "estimated by the book" if country == "Bolivia" else "OECD"
    # Step 3: the points, connected in time order
    fig = px.line(
        part.assign(label=label),
        x="output_gap",
        y="inflation",
        text="label",
        markers=True,
        hover_name="year",
        title=(
            f"{country}: inflation and the output gap, "
            f"{part.year.min()}–{part.year.max()}"
        ),
        labels={
            "output_gap": f"Output gap, Ỹ (percent, {source})",
            "inflation": "CPI inflation (percent)",
        },
    )
    fig.update_traces(
        line=dict(color=BLUE, width=2),
        marker=dict(color=TEAL, size=7),
        textposition="top center",
    )
    fig.update_layout(
        xaxis=dict(range=x_range, zeroline=True),
        yaxis=dict(range=y_range),
    )
    # Bolivia: the book's output gap, and the tag the website uses to find it
    if country == "Bolivia":
        fig.update_layout(title=fig.layout.title.text + " (gap estimated by the book)")
        fig.update_xaxes(title_text="Output gap, Ỹ (percent, estimated by the book)")
        fig.update_traces(meta="BOL")
    return fig
```

```python
# kind: widget
# The loops of one economy, with a menu for the country
interact(
    oecd_loops_chart,
    country=Dropdown(options=sorted(list(eo_loops.country.unique()) + ["Bolivia"]),
                     value="United States", description="country", style=WIDE),
);
```

```python
# kind: website
# @title Website version: inflation-output loops in 40 economies, with a country menu
# one picture per economy; the menu shows one at a time
menu_figure(
    oecd_loops_chart,
    "country",
    sorted(list(eo_loops.country.unique()) + ["Bolivia"]),
    "United States",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 18: Forecasting and the Great Recession

```python
# kind: model
# Load the data of Fig. 18 (`parse_dates` turns the dates into real dates)
spf = pd.read_csv(DATA_URL + "fig13-18.csv", parse_dates=["date"])
spf.head(3)
```

```python
# kind: model
# Step 1: a readable name for every column. `spf.columns[2:]` is the list of
# column names from the third one on (the forecasts); `column[4:8]` takes the
# characters 4 to 7 of a text, here the year, and `column[-1]` its last
# character, here the quarter
NAMES = {"employment_actual": "Actual employment"}
for column in spf.columns[2:]:
    NAMES[column] = "Forecast made in " + column[4:8] + "Q" + column[-1]
# Step 2: the long form. `melt` stacks columns into rows: `id_vars="date"` stays
# a column, and the names of the other columns go into a new column `series`;
# `.dropna()` drops the quarters without a value
long = spf.melt(id_vars="date", var_name="series", value_name="employment").dropna()
# `.map(NAMES)` replaces each column name by its readable name from the dictionary
long["series"] = long.series.map(NAMES)
```

```python
# kind: drawing
# @title Drawing code: Fig. 18, the forecasts and actual employment
# Step 1: black for actual employment, then blues and greens for the forecasts
SHADES = [
    "black",
    "#c6dbef",
    "#9ecae1",
    "#6baed6",
    "#4292c6",
    "#2171b5",
    "#08519c",
    "#74c476",
    "#31a354",
    "#006d2c",
]
# Step 2: one line per series, with a dot per quarter
fig = px.line(
    long,
    x="date",
    y="employment",
    color="series",
    hover_name="series",
    markers=True,
    color_discrete_sequence=SHADES,
    labels={
        "date": "Quarter",
        "employment": "Nonfarm employment (millions)",
        "series": "Series",
    },
    title="Forecasters kept expecting a mild slowdown while jobs collapsed, 2008–2009",
)
# Step 3: thin lines for the forecasts, a thick one for actual employment
fig.update_traces(line_width=2)
fig.update_traces(line_width=5, selector=dict(name="Actual employment"))
fig.update_layout(
    yaxis=dict(range=[128.5, 140.5], tickvals=[130, 132, 134, 136, 138, 140]),
    legend_title_text="",
)
fig.show()
```

```python
# kind: model
# For each survey: the last point of its forecast path against what happened
for column in spf.columns[2:]:
    rows = spf.dropna(subset=[column])
    # the last quarter of this forecast path: `.iloc[-1]` is the last row
    end = rows.iloc[-1]
    error = end[column] - end.employment_actual
    print(
        f"{NAMES[column]}: forecast for {end.date.year}Q{end.date.quarter} "
        f"too high by {error:.2f} million jobs"
    )
```

```python
# kind: model
# Your turn: try it here

```

## Modern monetary policy and inflation targeting

### Fig. 19: Inflation in the OECD

```python
# kind: model
# Load the data of Fig. 19, and give the columns the names of the economies
oecd = pd.read_csv(DATA_URL + "fig13-19.csv")
oecd = oecd.rename(
    columns={
        "inflation_us": "United States",
        "inflation_uk": "United Kingdom",
        "inflation_euro_area": "Euro area",
        "inflation_japan": "Japan",
    }
)
oecd.tail(4)
```

```python
# kind: drawing
# @title Drawing code: Fig. 19, inflation in the chosen economies
# the four economies of the textbook's figure
BOOK_FOUR = ("United States", "United Kingdom", "Euro area", "Japan")


def oecd_chart(countries=BOOK_FOUR):
    """Annual CPI inflation in the chosen economies since 1960.

    Draws Fig. 19 (inspired by Fig. 13.19 in Jones).

    Arguments
        countries : the economies to show (a list or a tuple of names)
    Returns
        a Plotly figure
    """
    # Step 1: the rows of the chosen economies
    part = prices[prices.country.isin(countries)]
    # Step 2: the vertical axis: -3 to 26, wider only when a chosen economy needs it
    low, high, ticks = -3, 26, [0, 5, 10, 15, 20, 25]
    for wider_low, wider_high in [(-10, 60), (-20, 120)]:
        if part.inflation.min() < low or part.inflation.max() > high:
            low, high, ticks = wider_low, wider_high, None
    # Step 3: the textbook's title for its four economies, else a note on those
    # without data or off the chart. `set(countries) != set(BOOK_FOUR)` compares
    # the two groups of names without caring about their order
    title = "Inflation was high everywhere in the 1970s and low after the 1980s"
    if set(countries) != set(BOOK_FOUR):
        note = missing_or_off(part, "inflation", countries, low, high)
        title = "CPI inflation, percent a year" + note
    # Step 4: one line per economy; `category_orders` fixes the order of the lines
    # in the legend
    fig = px.line(
        part,
        x="year",
        y="inflation",
        color="country",
        hover_name="country",
        color_discrete_map=INFLATION_COLORS,     # each economy keeps its color
        category_orders={"country": list(countries)},
        title=title,
        labels={
            "year": "Year",
            "inflation": "Inflation (percent)",
            "country": "Economy",
        },
    )
    fig.update_traces(line_width=2.5)
    # Step 5: the axes (no tick at 1960, next to 0) and the legend
    fig.update_layout(
        xaxis=dict(range=[1958, 2027], tickvals=[1970, 1980, 1990, 2000, 2010, 2020]),
        yaxis=dict(range=[low, high], tickvals=ticks),
        legend=dict(x=0.99, y=0.99, xanchor="right", yanchor="top"),
        legend_title_text="",
    )
    return fig
```

```python
# kind: widget
# Fig. 19 with a list of economies, the textbook's four first. `SelectMultiple`
# is a list in which you can choose several entries (hold Ctrl or Cmd)
interact(
    oecd_chart,
    countries=SelectMultiple(
        options=list(BOOK_FOUR) + sorted(set(prices.country) - set(BOOK_FOUR)),
        value=list(BOOK_FOUR), rows=8, description="countries", style=WIDE,
    ),
);
```

```python
# kind: website
# @title Website version: Fig. 19 with buttons for groups of countries
# Step 1: the OECD and eight large emerging economies, and Bolivia last, with the
# textbook's title
shown = OECD_PLUS + ["Bolivia"]
fig = oecd_chart(countries=shown)
# the vertical axis adapts to the countries shown
fig.update_layout(
    title=oecd_chart().layout.title.text,
    yaxis=dict(range=None, autorange=True, tickvals=None),
    legend=dict(x=1.02, xanchor="left"),
)
# Step 2: the buttons that list one group of countries in the legend; Bolivia
# stays in the legend whatever the button
fig = group_menu(fig, BOOK_FOUR)
legend_bolivia(fig, keep_listed=True)
```

```python
# kind: model
# Step 1: the highest inflation rate of each economy in the 1970s.
# `.set_index("year")` labels the rows by year, so `.loc[1970:1979]` keeps the 1970s
by_country = oecd.set_index("year")
print("Peak inflation 1970-1979:")
print(by_country.loc[1970:1979].max().round(2))
# Step 2: the average of each decade. `oecd.year // 10 * 10` turns each year into
# its decade (1974 becomes 1970); `groupby` puts the years of each decade in one
# group, and `.mean()` averages each group
oecd.drop(columns="year").groupby(oecd.year // 10 * 10).mean().round(2)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 20: Costless disinflation by coordinating expectations

```python
# kind: model
def credible_point(credibility, pi_new, m, nu):
    """Expected inflation after the announcement, and the economy in period 1 (Fig. 20).

    Equation (11): firms expect pi_e = c pi-bar' + (1 - c) 4, with credibility c;
    equations (5) and (6) then give output and inflation (solve_asad)

    Arguments
        credibility : the share of the cut that firms believe, from 0 to 1
        pi_new      : the new inflation target, pi-bar'
        m           : the policy response, m-bar
        nu          : the slope of the AS curve, nu-bar
    Returns
        pi_e  : expected inflation, in percent
        Y, pi : output Y~ and inflation pi in period 1, in percent
    """
    # expected inflation: a weighted average of the new and the old target
    pi_e = credibility * pi_new + (1 - credibility) * PI_OLD
    # where the new AS and AD curves cross
    Y, pi = solve_asad(pi_e, pi_bar=pi_new, m=m, nu=nu)
    return pi_e, Y, pi
```

```python
# kind: drawing
# @title Drawing code: Fig. 20, costless disinflation by coordinating expectations
def credible_disinflation(credibility=1.0, pi_new=2.0, m=M_BAR, nu=NU_BAR):
    """The target falls from PI_OLD to pi_new; expectations follow with credibility.

    Draws Fig. 20 (adapted from Fig. 13.20 in Jones).

    Arguments
        credibility : the share of the cut that firms believe, from 0 to 1
        pi_new      : the new inflation target, pi-bar'
        m           : the policy response, m-bar
        nu          : the slope of the AS curve, nu-bar
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (credible_point)
    pi_e, Y, pi = credible_point(credibility, pi_new, m, nu)
    fig = asad_figure()
    # Step 2: the old curves, dashed gray; no label when it would sit on the label
    # of AS' or of AD'
    old_as, old_ad = "AS", "AD"
    if abs(pi_e - PI_OLD) < 0.6 * max(1, nu):
        old_as = ""
    if abs(pi_new - PI_OLD) * min(1, B_BAR * m) < 0.6:
        old_ad = ""
    if pi_e != PI_OLD:
        add_as(fig, old_as, GRAY, PI_OLD, nu, dash="dash")
    add_ad(fig, old_ad, GRAY, pi_bar=PI_OLD, m=m, dash="dash")
    # Step 3: the new curves, and the move from A to B
    add_as(fig, "AS′", TEAL, pi_e, nu)
    add_ad(fig, "AD′", BLUE, pi_bar=pi_new, m=m)
    add_point(fig, 0.0, PI_OLD, "A")
    add_point(fig, Y, pi, "B")
    add_arrow(fig, 0.0, PI_OLD, Y, pi)
    # Step 4: the title reports expected inflation, and the economy at B
    asad_axes(
        fig,
        f"Credibility {credibility:.2f}: expected π = {pi_e:.2f}% → "
        f"π = {pi:.2f}%, Ỹ = {Y:.2f}%",
    )
    return fig
```

```python
# kind: widget
# Fig. 20 with sliders; credibility 0 is the adaptive case of Fig. 10
interact(
    credible_disinflation,
    credibility=FloatSlider(value=1.0, min=0.0, max=1.0, step=0.25,
                            description="credibility of the new target", style=WIDE),
    pi_new=FloatSlider(value=2.0, min=0.0, max=4.0, step=0.5,
                       description="new target π̄′ (%)", style=WIDE),
    m=FloatSlider(value=0.5, min=0.25, max=2.0, step=0.25,
                  description="policy response m̄", style=WIDE),
    nu=FloatSlider(value=1.0, min=0.25, max=2.0, step=0.25,
                   description="AS slope ν̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 20 with a precomputed slider for credibility
# one picture of Fig. 20 per value of credibility
slider_figure(
    credible_disinflation,
    "credibility",
    [0.0, 0.25, 0.5, 0.75, 1.0],     # from adaptive (0) to fully credible (1)
    start=1.0,
    label="credibility of the new target",
)
```

```python
# kind: model
# The output lost: adaptive expectations (the whole path of Fig. 11) against a
# fully credible target (period 1 of Fig. 20)
adaptive = simulate(NO_SHOCK, NO_SHOCK, PI_OLD, 2.0)
Y_credible, pi_credible = solve_asad(2.0, pi_bar=2.0)
print(
    f"Adaptive expectations: output lost over {T_MAX} periods = "
    f"{-adaptive.Y.sum():.2f}% of potential output"
)
print(
    f"Fully credible target: period-1 output = {Y_credible:.2f}%, "
    f"inflation = {pi_credible:.2f}%"
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 21: Nearly 300 years of inflation in the United Kingdom

```python
# kind: model
# Load the data of Fig. 21: one row per 20-year window
uk = pd.read_csv(DATA_URL + "fig13-21.csv")
uk.tail(3)
```

```python
# kind: model
# Step 1: three groups of windows: 1997-2016, the partial window, and the others.
# `uk.loc[condition, "group"] = text` sets the column group in the rows where the
# condition is true
uk["group"] = "Other 20-year windows"
uk.loc[uk.period == "1997–2016", "group"] = "1997–2016"
uk.loc[uk.n_years < 20, "group"] = "2017–2025 (partial, 9 years)"
# Step 2: the distance of each window to the goal (2, 0): 2% inflation with no
# volatility. `np.sqrt` is the square root, so this is the straight-line distance
uk["distance"] = np.sqrt((uk.avg_inflation - 2) ** 2 + uk.sd_inflation ** 2)
```

```python
# kind: drawing
# @title Drawing code: Fig. 21, the windows and their labels
# label positions moved off nearby points; "middle right" for all the others
POSITIONS = {
    "1757–1776": "middle left",
    "1777–1796": "middle left",
    "1817–1836": "middle left",
    "1837–1856": "top right",
    "1937–1956": "bottom center",
}
# Step 1: one point per window, a color per group; hover shows the distance
fig = px.scatter(
    uk,
    x="avg_inflation",
    y="sd_inflation",
    color="group",
    text="period",
    hover_name="period",
    hover_data={"distance": ":.2f", "group": False},
    color_discrete_sequence=[TEAL, BLUE, GREEN],
    labels={
        "avg_inflation": "Average inflation (percent)",
        "sd_inflation": "Volatility of inflation (percent)",
        "group": "Group",
        "distance": "distance to the goal",
    },
    title="Only 1997–2016 came close to the goal of 2% inflation with low volatility",
)
# Step 2: a label position for every point. `fig.data` is the list of traces of
# the figure, one per color group here, and `trace.hovertext` the names of its
# points; `POSITIONS.get(name, "middle right")` gives "middle right" by default
for trace in fig.data:
    positions = []
    for name in trace.hovertext:
        positions.append(POSITIONS.get(name, "middle right"))
    trace.textposition = positions
# Bolivia's windows of World Bank inflation: its data start in 1960, so its first
# full window is 1977-1996, the hyperinflation, far off the chart
bol = bolivia_series("inflation")
bol_start = (bol.index.astype(int) - 1737) // 20 * 20 + 1737
bol_windows = bol.groupby(bol_start).agg(["mean", "std", "count"])
bol_windows = bol_windows[(bol_windows["count"] == 20) | (bol_windows.index == 2017)]
bol_end = bol_windows.index + bol_windows["count"] - 1
bol_windows["period"] = bol_windows.index.astype(str) + "–" + bol_end.astype(str)
```

```python
# kind: drawing
# @title Drawing code: Fig. 21, the goal and the axes
# Step 3: larger points; the partial window as an open circle
fig.update_traces(marker_size=11, textfont_size=11)
fig.update_traces(
    marker_symbol="circle-open",
    selector=dict(name="2017–2025 (partial, 9 years)"),
)
# Step 4: the goal, a black star at 2% inflation and zero volatility
fig.add_trace(
    go.Scatter(
        x=[2],
        y=[0],
        mode="markers+text",
        text=["Goal"],
        textposition="middle right",
        name="Goal",
        marker=dict(color="black", size=14, symbol="star"),
    )
)
# Step 5: the axes and the legend
fig.update_layout(
    xaxis=dict(range=[-3, 8.5], tickvals=[-2, 0, 2, 4, 6, 8]),
    yaxis=dict(range=[-0.7, 13], tickvals=[0, 2, 4, 6, 8, 10, 12]),
    legend=dict(x=0.99, y=0.99, xanchor="right", yanchor="top"),
    legend_title_text="",
)
# Step 6: Bolivia's windows, in the legend until you click them
fig.add_trace(
    go.Scatter(
        x=bol_windows["mean"],
        y=bol_windows["std"],
        mode="markers",
        name="Bolivia (20-year windows)",
        hovertext=bol_windows.period,
        marker=dict(color=INFLATION_COLORS["Bolivia"], size=11, symbol="diamond"),
    )
)
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# The five windows closest to the goal: `.sort_values("distance")` sorts the rows
# from the closest to the farthest
uk.sort_values("distance")[
    ["period", "n_years", "avg_inflation", "sd_inflation", "distance"]
].head(5).round(2)
```

```python
# kind: model
# Step 1: load the long series: one row per country and year
history = pd.read_csv(DATA_URL + "inflation_long_annual.csv")
# Bolivia's World Bank inflation since 1960 (bolivia.csv), not one of the 18
bolivia_history = bolivia_series("inflation").rename_axis("year").reset_index()
bolivia_history["year"] = bolivia_history.year.astype(int)
bolivia_history["country"] = "Bolivia"
history = pd.concat([history, bolivia_history], ignore_index=True)
# Step 2: the first year of the 20-year window that contains each year. `//`
# divides and drops the remainder, so a year of 1990 gives 1977
history["start"] = (history.year - 1737) // 20 * 20 + 1737
# Step 3: the mean, the standard deviation and the number of years of each
# window. `.agg(["mean", "std", "count"])` computes three numbers for each
# group, and `reset_index()` turns the group labels back into columns
windows = history.groupby(["country", "start"]).inflation.agg(["mean", "std", "count"])
windows = windows.reset_index()
# Step 4: keep the full windows and the latest, partial one
windows = windows[(windows["count"] == 20) | (windows.start == 2017)]
# Step 5: the label of each window, e.g. "1997–2016", and its distance to the goal
windows["period"] = (
    windows.start.astype(str) + "–" + (windows.start + windows["count"] - 1).astype(str)
)
windows["distance"] = np.sqrt((windows["mean"] - 2) ** 2 + windows["std"] ** 2)
# the last three windows of the United Kingdom
windows[windows.country == "United Kingdom"].tail(3).round(2)
```

```python
# kind: drawing
# @title Drawing code: Fig. 21, the windows of the chosen countries
def windows_chart(countries=("United Kingdom",)):
    """Average and volatility of inflation in 20-year windows, chosen countries.

    Draws Fig. 21, extended to other countries (inspired by Fig. 13.21 in Jones).

    Arguments
        countries : the countries to show (a list or a tuple of names)
    Returns
        a Plotly figure
    """
    # Step 1: the windows of the chosen countries, and the axes: one wider view,
    # only when a chosen country needs it
    part = windows[windows.country.isin(countries)]
    x_range, y_range = [-3, 8.5], [-0.7, 13]
    if part["mean"].max() > 8.5 or part["std"].max() > 13 or part["mean"].min() < -3:
        x_range, y_range = [-5, 40], [-3, 80]
    # the windows that still leave the chart
    off = part[(part["mean"] > x_range[1]) | (part["std"] > y_range[1])]
    # Step 2: the title names the window closest to the goal; `idxmin()` gives the
    # row label of the smallest distance
    title = "No data for this choice"
    if len(part) > 0:
        best = part.loc[part.distance.idxmin()]
        title = (
            f"Closest to the goal: {best.country} {best.period} "
            f"(distance {best.distance:.2f})"
        )
    if len(off) > 0:
        title += f"; {len(off)} off the chart"
    # Step 3: one point per window, a color per country
    fig = px.scatter(
        part,
        x="mean",
        y="std",
        color="country",
        hover_name="period",
        color_discrete_map=INFLATION_COLORS,
        hover_data={"distance": ":.2f", "count": True},
        title=title,
        labels={
            "mean": "Average inflation (percent)",
            "std": "Volatility of inflation (percent)",
            "country": "Country",
            "count": "years",
        },
    )
    fig.update_traces(marker_size=11)
    # Step 4: the goal, a black star at 2% inflation and zero volatility
    star = dict(color="black", size=14, symbol="star")
    fig.add_trace(go.Scatter(x=[2], y=[0], mode="markers", name="Goal", marker=star))
    fig.update_layout(xaxis_range=x_range, yaxis_range=y_range, legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 21 for the chosen countries: hold Ctrl or Cmd to choose several
interact(
    windows_chart,
    countries=SelectMultiple(options=sorted(windows.country.unique()),
                             value=["United Kingdom"], rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: 20-year windows of 18 countries, with group buttons
# Step 1: the windows of every country, with the U.K. title and axes
everyone = sorted(windows.country.unique())
fig = windows_chart(countries=everyone)
fig.update_layout(
    title=windows_chart().layout.title.text,
    xaxis_range=[-3, 8.5],
    yaxis_range=[-0.7, 13],
)
# Step 2: the buttons; the U.K. and the goal are always drawn, and Bolivia stays in
# the legend
fig = group_menu(fig, ["United Kingdom", "Goal"])
legend_bolivia(fig, keep_listed=True)
```

```python
# kind: model
# Your turn: try it here

```

## Concluding remarks

## Practice problems

### Conceptual problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
print(ad_output(4.0, b=1.0), ad_output(4.0, b=3.0), ad_output(4.0, m=1.5, b=1.0))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for beta in [0.80, 1.80]:
    m_est = beta - 1                                  # i rises by 1 + m points per point of inflation
    lam_est = 1 / (1 + B_BAR * m_est * NU_BAR)
    pi_e = PI_BAR + 1.0                               # start 1 point above the target
    for t in range(1, 5):
        Y, pi = solve_asad(pi_e, m=m_est)
        pi_e = pi                                     # adaptive expectations
    print(f"beta = {beta:.2f}: m = {m_est:+.2f}, λ = {lam_est:.3f}, gap after 4 periods = {pi - PI_BAR:.3f}")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
pi_2021 = 4.68
for vintage, gap in [("March 2023 data", -1.29), ("today's data", 0.81)]:
    rate_gap = 0.5 * (pi_2021 - 2.0) + 0.5 * gap      # assumption 9: R - r_bar
    print(f"{vintage}: R - r_bar = {rate_gap:.3f}, i = {2.0 + pi_2021 + rate_gap:.3f}%")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
pi_2022, pi_2023, Y_2023 = 7.99, 4.13, 1.21
for nu in [1.0, 0.25]:
    for name, pi_e in [("adaptive", pi_2022), ("Michigan survey", 5.02)]:
        o = pi_2023 - pi_e - nu * Y_2023              # equation (11), solved for the shock
        print(f"nu = {nu:.2f}, {name} expectations: o = {o:+.2f}")
```

### Data-based problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
cb = pd.read_csv(DATA_URL + "taylor_rule_countries.csv", parse_dates=["date"])
q3 = cb[cb.date == "2022-07-01"].dropna().copy()      # 2022Q3, economies with both series
q3["rule"] = policy_rule(q3.core_inflation)            # equation (10), Taylor's numbers
q3["gap"] = q3.policy_rate - q3.rule
q3 = q3.sort_values("gap")
print(len(q3), "economies")
q3[["country", "policy_rate", "core_inflation", "rule", "gap"]].round(2)
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
long_run = pd.read_csv(DATA_URL + "inflation_long_annual.csv")
years = long_run[(long_run.year >= 1977) & (long_run.year <= 1996)]
before = years.groupby("country").inflation.agg(["mean", "std"])
years = long_run[(long_run.year >= 1997) & (long_run.year <= 2016)]
after = years.groupby("country").inflation.agg(["mean", "std"])
calm = before.join(after, lsuffix="_before", rsuffix="_after")
calm["ratio"] = calm.std_after / calm.std_before
both = (calm.mean_after < calm.mean_before) & (calm.std_after < calm.std_before)
print(f"Average and volatility both fell in {both.sum()} of {len(calm)} countries")
recent = long_run[long_run.year >= 2017].groupby("country").inflation.std()
print(f"More volatile in 2017-2025 than in 1997-2016: {(recent > calm.std_after).sum()} of {len(calm)}")
calm.sort_values("ratio").round(2)
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
us = pd.read_csv(DATA_URL + "loops_vintages.csv").set_index("year")
for column in ["output_gap", "output_gap_2023"]:
    for end_year in [1985, 1986]:
        total = us.loc[1981:end_year, column].sum()                       # sum of the output gap
        change = us.loc[end_year, "inflation"] - us.loc[1980, "inflation"]
        print(f"{column}, 1981-{end_year}: sum of gaps = {total:.2f}, change in inflation = {change:.2f}, "
              f"nu = {change / total:.2f}, sacrifice ratio = {total / change:.2f}")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
cpi = pd.read_csv(DATA_URL + "inflation_annual.csv").sort_values(["country", "year"])
cpi["change"] = cpi.groupby("country").inflation.diff()            # pi_t - pi_{t-1}
oecd_gaps = pd.read_csv(DATA_URL + "output_gaps_oecd.csv")
panel = oecd_gaps.merge(cpi, on=["iso3", "country", "year"])
panel = panel[(panel.year >= 2000) & (panel.year <= 2019)]
results = []
for country, part in panel.groupby("country"):
    if len(part) >= 20:
        slope, intercept = np.polyfit(part.output_gap, part.change, 1)
        results.append({"country": country, "slope": slope})
slopes = pd.DataFrame(results).sort_values("slope")
print(f"{len(slopes)} countries, median slope = {slopes.slope.median():.2f}")
print(f"U.S. slope = {slopes.slope[slopes.country == 'United States'].iloc[0]:.2f}")
slopes.round(2)
```

```python
# kind: model
mexico = panel[panel.country == "Mexico"]
print(mexico[["year", "output_gap", "inflation", "change"]].round(2).head(3))
rest = mexico[mexico.year != 2000]
print(f"Mexico without 2000: slope = {np.polyfit(rest.output_gap, rest.change, 1)[0]:.2f}")
```

### Modeling problems

```python
# kind: widget
interact(inflation_shock,
         o=FloatSlider(value=4.0, min=1.0, max=4.0, step=0.5, description="inflation shock ō", style=WIDE),
         t=IntSlider(value=1, min=1, max=8, step=1, description="period t", style=WIDE),
         m=FloatSlider(value=0.5, min=0.25, max=2.0, step=0.25, description="policy response m̄", style=WIDE),
         nu=fixed(1.0));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for m in [0.5, 1.25, 1.5]:
    Y1, pi1 = solve_asad(2.0, o=4.0, m=m)           # period 1: expected inflation is still 2%
    print(f"m = {m}: period 1 pi = {pi1:.2f}%, Y~ = {Y1:.2f}%; total output = {total_output(o_first=4.0, m=m):.2f}")
for nu in [1.0, 2.0]:
    Y_base, pi_base = solve_asad(2.0, o=4.0, m=0.5, nu=nu)
    Y_tough, pi_tough = solve_asad(2.0, o=4.0, m=1.5, nu=nu)
    print(f"nu = {nu}: output given up per point of inflation avoided = {(Y_base - Y_tough) / (pi_base - pi_tough):.2f}")
```

```python
# kind: widget
interact(disinflation, pi_new=fixed(2.0),
         t=IntSlider(value=1, min=1, max=10, step=1, description="period t", style=WIDE),
         m=FloatSlider(value=0.5, min=0.1, max=1.5, step=0.05, description="policy response m̄", style=WIDE),
         nu=fixed(1.0));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for m in [0.4, 0.5, 1.0]:
    path_m = simulate(NO_SHOCK, NO_SHOCK, PI_OLD, 2.0, m=m)
    below = path_m[(path_m.period > 0) & (path_m.pi < 2.1)]
    print(f"m = {m}: Y1 = {path_m.Y[1]:.2f}%, first period below 2.1%: {below.period.iloc[0]}, "
          f"total output = {total_output(pi_start=PI_OLD, pi_bar=2.0, m=m):.2f}")
```

```python
# kind: widget
interact(demand_shock_summary, a=fixed(2.0),
         last=IntSlider(value=4, min=2, max=9, step=1, description="last period of the shock", style=WIDE),
         m=FloatSlider(value=0.5, min=0.25, max=1.5, step=0.25, description="policy response m̄", style=WIDE),
         nu=fixed(1.0));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
a_max = 1 / (1 - 0.5 ** 4)                         # (15/16) a = 1 point above the target
small = simulate(shock_list(a_max, 4), NO_SHOCK)   # the baseline m = 0.5
print(f"(a) largest stimulus a = {a_max:.2f}; its peak = {small.pi.max():.2f}%")
for m in [0.5, 1.0]:
    boom = simulate(shock_list(2.0, 4), NO_SHOCK, m=m)
    during = boom.Y.loc[1:4].sum()                 # periods 1 to 4, while the stimulus lasts
    after = boom.Y.loc[5:].sum()                   # from period 5 on
    print(f"m = {m}: peak pi = {boom.pi.max():.2f}%, output during = {during:.3f}, after = {after:.3f}, "
          f"whole cycle = {round(boom.Y.sum(), 3) + 0.0:.3f}")
```

```python
# kind: widget
interact(credible_disinflation,
         credibility=FloatSlider(value=0.5, min=0.0, max=1.0, step=0.05, description="credibility of the new target",
                                 style=WIDE),
         pi_new=fixed(2.0),
         m=FloatSlider(value=0.5, min=0.25, max=2.0, step=0.25, description="policy response m̄", style=WIDE),
         nu=fixed(1.0));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
c = 0.5
pi_e = c * 2.0 + (1 - c) * PI_OLD          # period 1: a share c of the cut is believed
total = 0.0
for t in range(1, 201):
    Y, pi = solve_asad(pi_e, pi_bar=2.0)
    total = total + Y
    pi_e = pi                              # from period 2 on: adaptive expectations
print(f"sum of Y~ = {total:.4f}; formula: {-(1 - c) * (PI_OLD - 2.0) / NU_BAR:.4f}")
```
