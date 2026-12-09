# Code: 12. Monetary Policy and the Phillips Curve

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch12-monetary-policy-and-the-phillips-curve.html

## Learning goals

## Model overview

### The MP curve: a nominal rate that moves the real rate

### The IS/MP diagram

### The Phillips curve

### The full short-run model: IS, MP and the Phillips curve together

### Looking ahead: an interest-rate rule (the Taylor rule)

### Microfoundations: money demand, money supply and the policy rate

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
from ipywidgets import interact, interact_manual, fixed, FloatSlider, IntSlider, ToggleButtons, Dropdown, SelectMultiple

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
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch12/"
```

```python
# kind: folded
# @title Helper for the website versions (run this cell; you do not need to read it)
def slider_figure(make_figure, name, values, start, label=None):
    """Join precomputed versions of a figure with one slider (the website cannot run Python).

    Arguments
        make_figure : the function that draws the figure, e.g. a diagram of this chapter
        name        : the argument the slider moves, e.g. "nu"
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


# Bolivia's lines: the red of its flag, a color that no other country uses
BOLIVIA_RED = "#D52B1E"


def hide_bolivia(fig):
    """Tag Bolivia's lines (meta="BOL") and hide them until clicked in the legend."""
    # a loop over the lines; `trace.name or ""` is "" for a line with no name
    for trace in fig.data:
        if (trace.name or "").startswith("Bolivia"):
            trace.meta = "BOL"
            trace.visible = "legendonly"
    return fig
```

### The model as functions

```python
# kind: model
# The parameters of the model, used below as default values.
# IS curve: no demand shock, b-bar = 2, r-bar = 5 percent
A_BAR, B_BAR, R_BAR = 0.0, 2.0, 5.0
# Phillips curve: slope nu-bar = 0.5, no price shock
NU, O_BAR = 0.5, 0.0
# money market: demand M = 10 - i, supply 5 (units)
M0, M_BAR = 10.0, 5.0


# `def` creates a function. Its inputs are the arguments in parentheses.
# The text in triple quotes describes the function.
def real_rate(i, pi):
    """The real interest rate, from the Fisher equation.

    Equation (1):  R = i - pi

    Arguments
        i  : the nominal interest rate, in percent
        pi : inflation, in percent
    Returns
        the real interest rate R, in percent
    """
    # `return` gives back the result
    return i - pi


# `b=B_BAR` gives b a default value, used whenever we do not pass one; here the
# default is a constant we defined just above
def is_curve(R, a=A_BAR, b=B_BAR, r_bar=R_BAR):
    """Short-run output, from the IS curve.

    Equation (2):  Y~ = a - b (R - r_bar)

    Arguments
        R     : the real interest rate, in percent
        a     : the demand shock, a-bar (0 unless we pass another value)
        b     : how strongly output reacts to the real rate, b-bar
        r_bar : the marginal product of capital, r-bar, in percent
    Returns
        short-run output Y~, in percent of potential output
    """
    # each point of R above r-bar lowers output by b points
    return a - b * (R - r_bar)


def rate_for_output(Y, a=A_BAR, b=B_BAR, r_bar=R_BAR):
    """The real interest rate at which short-run output equals Y: the IS curve solved for R.

    Equation (3) when Y = 0:  R = r_bar + (a - Y) / b

    Arguments
        Y           : the short-run output we want, Y~, in percent
        a, b, r_bar : the parameters of the IS curve, as in is_curve
    Returns
        the real interest rate R, in percent
    """
    # equation (2), Y = a - b (R - r_bar), solved for R
    return r_bar + (a - Y) / b


def phillips(Y, nu=NU, o=O_BAR):
    """The change in inflation, from the Phillips curve.

    Equation (5):  change in inflation = nu Y~ + o

    Arguments
        Y  : short-run output, Y~, in percent
        nu : the slope of the Phillips curve, nu-bar
        o  : the price shock, o-bar (0 unless we pass another value)
    Returns
        the change in inflation, in percentage points
    """
    # a boom (Y > 0) raises inflation, a slump lowers it, a price shock adds o
    return nu * Y + o
```

```python
# kind: model
def money_demand(i, m0=M0):
    """Money demanded at the nominal interest rate i, the demand curve of Fig. 18.

    Money demand:  M = m0 - i

    Arguments
        i  : the nominal interest rate, in percent
        m0 : money demanded at a zero interest rate (10 in the chapter's examples)
    Returns
        the amount of money demanded, M
    """
    # one point more on i, one unit less money held
    return m0 - i


def market_rate(M_s, m0=M0):
    """The nominal interest rate that clears the money market.

    Equation (12):  money demand m0 - i equals the supply M_s, so i = m0 - M_s

    Arguments
        M_s : the money supply, set by the central bank
        m0  : money demanded at a zero interest rate
    Returns
        the equilibrium nominal interest rate i, in percent
    """
    return m0 - M_s
```

```python
# kind: model
def simulate(R_path, pi_start, nu=NU, a=A_BAR):
    """The short-run model year by year: MP sets R, IS gives Y~, the Phillips curve gives pi.

    Equation (7), one year at a time:  pi_t = pi_(t-1) + nu (a - b (R_t - r_bar))

    Arguments
        R_path   : the real interest rate of each year, a list, in percent
        pi_start : inflation in the year before the first year, in percent
        nu       : the slope of the Phillips curve, nu-bar
        a        : the demand shock, a-bar
    Returns
        two arrays: short-run output Y~ and inflation pi in each year
    """
    # Step 1: two empty lists; `.append(...)` adds one number at the end of a list
    Y_path, pi_path = [], []
    pi = pi_start                          # inflation of the year before the first year
    # Step 2: a `for` loop runs the indented lines once for each rate in `R_path`
    for R in R_path:
        Y = is_curve(R, a)                 # the IS curve gives this year's output
        pi = pi + phillips(Y, nu)          # last year's inflation, adjusted for demand
        Y_path.append(Y)
        pi_path.append(pi)
    # Step 3: `np.array(...)` turns a list into an array, for arithmetic with it
    return np.array(Y_path), np.array(pi_path)
```

### Checking the key results

```python
# kind: model
# The textbook's examples, one line each.
# An f-string, f"R = {value:.1f}%", puts a value into the text; ":.1f" means
# "one decimal" and ":+.2f" "the sign and two decimals".
print(f"Fisher: i = 7%, pi = 2%    ->  R = {real_rate(7.0, 2.0):.1f}%")
print(f"IS: R = 5%  ->  Y~ = {is_curve(5.0):+.1f}%;   R = 6%  ->  Y~ = {is_curve(6.0):+.1f}%")
print(f"Housing bust a' = -2: the rate that keeps Y~ = 0 is R' = {rate_for_output(0.0, a=-2.0):.1f}%")
print(f"Phillips curve: Y~ = -2%  ->  change in inflation {phillips(-2.0):+.2f} points")
print(f"Oil shock o = 1 at Y~ = 0  ->  change in inflation {phillips(0.0, o=1.0):+.2f} points")
print(f"Money market: supply 5  ->  i = {market_rate(5.0):.1f}%;   supply 4  ->  i = {market_rate(4.0):.1f}%")
# the Volcker disinflation: five years at R = 6%, then back to r-bar = 5%
Y_path, pi_path = simulate([6.0, 6.0, 6.0, 6.0, 6.0, 5.0], pi_start=10.0)
print("Volcker: five years at R = 6%, then R = 5%. Inflation:", pi_path)
```

```python
# kind: model
# Step 1: the MP curve, equation (1), with sticky and with moving inflation
R_before = real_rate(7.0, 2.0)
print(f"i 7% -> 8%, pi sticky at 2%:   R changes by {real_rate(8.0, 2.0) - R_before:+.1f} point")
print(f"i 7% -> 8% and pi 2% -> 3%:    R changes by {real_rate(8.0, 3.0) - R_before:+.1f} points")
# Step 2: for three demand shocks a, the rate of equation (3) must give Y~ = 0
for a in [-2.0, -1.0, 1.5]:
    R_stab = R_BAR + a / B_BAR                                   # equation (3)
    print(f"a = {a:+.1f}: equation (3) gives R = {R_stab:.2f}%, and there the IS curve gives Y~ = {is_curve(R_stab, a=a):+.2f}%")
# Step 3: the slope of the IS curve, from two rates one point apart
print(f"Slope of the IS curve: {is_curve(6.0) - is_curve(5.0):+.1f} points of output per point of R (-b = {-B_BAR:.1f})")
```

```python
# kind: model
# Step 1: the expected one-year rates over the next five years, in percent
expected = [2.0, 3.0, 4.0, 5.0, 6.0]
# Step 2: roll the money over, one year at a time: each time round the loop,
# `growth` is multiplied by one more factor (1 + rate)
growth = 1.0
for rate in expected:
    growth = growth * (1 + rate / 100)
# Step 3: `**` means "to the power of", so `** (1 / 5)` takes the fifth root;
# `np.mean` is the average of a list
exact = 100 * (growth ** (1 / 5) - 1)
print(f"Five-year rate, exact:          {exact:.3f}%")
print(f"Average of the one-year rates:  {np.mean(expected):.3f}%")
```

```python
# kind: model
# Step 1: from 10 to 5 percent inflation in T = 5 years; equation (8) gives the rate
pi_start, pi_target, T = 10.0, 5.0, 5
R_high = R_BAR + (pi_start - pi_target) / (NU * B_BAR * T)      # equation (8)
# Step 2: R_high for T years, then r-bar for two years. `[R_high] * T` is a list
# with T copies of R_high, and `+` joins two lists.
Y_path, pi_path = simulate([R_high] * T + [R_BAR, R_BAR], pi_start)
print(f"Equation (8): hold R at {R_high:.2f}% for {T} years")
# Step 3: each year, the running total of equation (6), with no price shocks.
# `Y_path[: t + 1]` keeps the first t + 1 numbers of the array (years 0 to t),
# and `.sum()` adds them up.
for t in range(T + 2):
    total = pi_start + NU * Y_path[: t + 1].sum()
    print(f"Year {t}: Y~ = {Y_path[t]:+.1f}%, pi = {pi_path[t]:.2f}% (simulated), {total:.2f}% (equation 6)")
# Step 4: the total output lost, against equation (9)
print(f"Output lost: {-Y_path.sum():.1f} percent-years;  equation (9): {(pi_start - pi_target) / NU:.1f}")
# Step 5: a faster disinflation, from 10 to 4 percent in four years
R_fast = R_BAR + (10.0 - 4.0) / (NU * B_BAR * 4)
print(f"From 10% to 4% in 4 years: R = {R_fast:.2f}%, inflation path {simulate([R_fast] * 4, 10.0)[1]}")
```

```python
# kind: model
# Step 1: a price shock o = 1 in the first year only, with R held at r-bar
pi = 2.0
for o in [1.0, 0.0, 0.0, 0.0]:
    pi = pi + phillips(is_curve(R_BAR), o=o)     # equation (4) with R = r-bar
    print(f"Price shock {o:.1f}: inflation {pi:.1f}%")
# Step 2: undoing it costs 1/nu percent-years of output; `[1]` picks the second
# result of `simulate`, the path of inflation
print(f"Undoing it costs {1.0 / NU:.1f} percent-years of output:", simulate([R_BAR + 1.0, R_BAR], 3.0)[1])
# Step 3: the Bank believes the IS curve shifted by a', and cuts R by equation (3)
for a_believed in [-2.0, -1.0]:
    R_cut = rate_for_output(0.0, a=a_believed)
    print(f"Believed a' = {a_believed:+.1f}: R cut to {R_cut:.2f}%, true Y~ = {is_curve(R_cut):+.1f}%")
```

```python
# kind: model
# Step 1: Taylor's response m-bar, an inflation target, and `lam` of equation (10)
m, pi_bar = 0.5, 2.0
lam = 1 / (1 + NU * B_BAR * m)
pi_old = 10.0
# Step 2: four years under the rule
for t in range(4):
    pi = pi_bar + lam * (pi_old - pi_bar)        # equation (10), no shocks
    R = R_BAR + m * (pi - pi_bar)                # the rule
    Y = is_curve(R)                              # the IS curve
    closed = pi_bar + lam ** (t + 1) * (10.0 - pi_bar)          # equation (11)
    print(f"Year {t}: pi = {pi:.3f}% (eq. 11: {closed:.3f}%), R = {R:.2f}%, Y~ = {Y:+.2f}%,"
          f" change in pi {pi - pi_old:+.3f} = Phillips {phillips(Y):+.3f}")
    pi_old = pi                                  # this year is next year's year before
```

```python
# kind: model
# For three values of m-bar, 200 years under the rule. A loop inside a loop runs
# the inner loop in full for each value of the outer one.
for m in [0.25, 0.5, 1.0]:
    lam = 1 / (1 + NU * B_BAR * m)
    pi, lost = 10.0, 0.0
    for t in range(200):
        pi = pi_bar + lam * (pi - pi_bar)        # equation (10)
        Y = is_curve(R_BAR + m * (pi - pi_bar))  # the rule, then the IS curve
        lost = lost - Y                          # add up the output gaps
        # `if t == 0:` is true only in the first year, so Y_first keeps its output
        if t == 0:
            Y_first = Y
    print(f"m = {m:.2f}: λ = {lam:.3f}, output in year 0 {Y_first:+.2f}%, total output lost {lost:.2f} percent-years")
```

```python
# kind: model
# Step 1: equation (12), and money demand at that rate
i_star = market_rate(M_BAR)
print(f"Equation (12): i* = {i_star:.1f}%;  money demanded there {money_demand(i_star):.1f} = supply {M_BAR:.1f}")
# Step 2: demand rises to 11 - i: with the supply fixed the rate rises; with the
# rate held at 5%, the supply must follow demand
print(f"Demand up to 11 - i, supply fixed: i* = {market_rate(M_BAR, m0=11.0):.1f}%")
print(f"Demand up to 11 - i, rate held at 5%: supply needed {money_demand(5.0, m0=11.0):.1f}")
# Step 3: a one-year bond that pays 100: from its price to its yield, and back
price = 96.0
i_bond = (100 - price) / price                  # the yield of a one-year bond
print(f"Bond price {price:.0f}: yield {100 * i_bond:.2f}%;  back to the price: {100 / (1 + i_bond):.2f}")
```

### Drawing and data tools

```python
# kind: folded
# @title Drawing tool: a curve with its label at the right end
def add_line(fig, x, y, label, color, dash="solid", row=None, col=None):
    """Draw a curve through the points (x, y) and write its label at the right end.

    Arguments
        fig      : the figure to draw on
        x, y     : the points of the curve
        label    : the curve's name, e.g. "IS"
        color    : its color, e.g. BLUE
        dash     : "solid" or "dash"
        row, col : the panel to draw in (only for figures with several panels)
    """
    # Step 1: a label at the last point only. `[""] * 3` is the list ["", "", ""],
    # and `+ [label]` adds one more element.
    text = [""] * (len(x) - 1) + [label]
    # `go.Figure()` starts an empty chart, and `add_trace` adds a line or points to it
    fig.add_trace(go.Scatter(x=x, y=y, mode="lines+text", text=text, textposition="middle right",
                             textfont=dict(size=15, color=color), cliponaxis=False, showlegend=False,
                             line=dict(color=color, width=4, dash=dash)), row=row, col=col)
    # Step 2: `fig.data[-1]` is the trace just added, `fig.data[:-1]` all earlier ones
    new = fig.data[-1]
    # Step 3: an older curve of the same panel ending close by loses its label;
    # `abs(x)` is the size of x without its sign
    for old in fig.data[:-1]:
        close = abs(old.x[-1] - new.x[-1]) < 0.6 and abs(old.y[-1] - new.y[-1]) < 0.6
        if old.mode == "lines+text" and old.xaxis == new.xaxis and close:
            old.text = None
```

```python
# kind: folded
# @title Drawing tools: a point with guides to the axes, and an arrow
def add_point(fig, x, y, label, x0, y0, row=None, col=None, where="top right"):
    """Mark the point (x, y) with a dot, a label and dashed guides to the axes.

    Arguments
        fig      : the figure to draw on
        x, y     : the point
        label    : its label, e.g. "A"
        x0, y0   : where the guides start, on the two axes
        row, col : the panel to draw in
        where    : where the label goes ("top right" unless we pass another place)
    """
    # Step 1: dashed guides from the vertical axis to the point, and down to the other
    fig.add_trace(go.Scatter(x=[x0, x, x], y=[y, y, y0], mode="lines", showlegend=False, hoverinfo="skip",
                             line=dict(color="black", width=1, dash="dash")), row=row, col=col)
    # Step 2: the dot and its label
    fig.add_trace(go.Scatter(x=[x], y=[y], mode="markers+text", text=[label], textposition=where,
                             textfont=dict(size=16), showlegend=False, marker=dict(color="black", size=12)),
                  row=row, col=col)


def add_arrow(fig, x0, y0, x1, y1, row=None, col=None):
    """Draw an arrow from (x0, y0) to (x1, y1); nothing if the two points are the same.

    Arguments
        fig      : the figure to draw on
        x0, y0   : where the arrow starts
        x1, y1   : where it points
        row, col : the panel to draw in
    """
    # `!=` means "is not equal to": draw only when the two points differ
    if (x0, y0) != (x1, y1):
        fig.add_trace(go.Scatter(x=[x0, x1], y=[y0, y1], mode="lines+markers", showlegend=False, hoverinfo="skip",
                                 line=dict(color="black", width=2),
                                 marker=dict(symbol="arrow", size=[0, 14], angleref="previous", color="black")),
                      row=row, col=col)
```

```python
# kind: folded
# @title Drawing tools: the IS, Phillips and money demand curves, and fixed axes
def add_is(fig, label, color, a=A_BAR, b=B_BAR, dash="solid", row=None, col=None):
    """Draw the IS curve inside the axes (R between 1 and 9.5 percent, Y~ between -7 and 6).

    Arguments
        fig          : the figure to draw on
        label, color : the curve's name and color
        a, b         : the demand shock a-bar and the slope b-bar
        dash         : "solid" or "dash"
        row, col     : the panel to draw in
    """
    # the two ends of the line; `max(p, q)` and `min(p, q)` give the larger and
    # the smaller of two numbers, so both ends stay inside the axes
    Y = np.array([max(-7.0, is_curve(9.5, a, b)), min(6.0, is_curve(1.0, a, b))])
    add_line(fig, Y, rate_for_output(Y, a, b), label, color, dash, row, col)


def add_pc(fig, label, color, nu=NU, o=O_BAR, dash="solid", row=None, col=None, top=4.0):
    """Draw the Phillips curve inside a vertical axis that runs from -top to top.

    The change in inflation runs from 0.4 - top to top - 0.6, so the curve and its label fit.

    Arguments
        fig          : the figure to draw on
        label, color : the curve's name and color
        nu, o        : the slope nu-bar and the price shock o-bar
        dash         : "solid" or "dash"
        row, col     : the panel to draw in
        top          : the top of the vertical axis (4 on the usual axis, 7 on the wide one)
    """
    # the two ends of the line: equation (5) solved for Y~ at the lowest and the
    # highest change in inflation
    Y = np.array([max(-7.0, (0.4 - top - o) / nu), min(6.0, (top - 0.6 - o) / nu)])
    add_line(fig, Y, phillips(Y, nu, o), label, color, dash, row, col)


def add_demand(fig, label, color, m0=M0, dash="solid"):
    """Draw the money demand curve M = m0 - i for nominal rates from 9 (or m0, if lower) down to 1 percent.

    Arguments
        fig          : the figure to draw on
        label, color : the curve's name and color
        m0           : money demanded at a zero interest rate
        dash         : "solid" or "dash"
    """
    # money on the horizontal axis, the nominal rate on the vertical one
    i = np.array([min(9.0, m0), 1.0])
    add_line(fig, money_demand(i, m0), i, label, color, dash)


def set_axes(fig, xaxis, yaxis, row=None, col=None):
    """Fixed axes (title, range, ticks), so that you can see the curves move.

    Arguments
        fig          : the figure
        xaxis, yaxis : the settings of the two axes, e.g. X_OUTPUT and Y_RATE
        row, col     : the panel
    """
    # the same settings every time, whatever the curves
    fig.update_xaxes(xaxis, row=row, col=col)
    fig.update_yaxes(yaxis, row=row, col=col)
```

```python
# kind: folded
# @title Drawing tools: the axes of the three kinds of diagram
# `dict(title=..., range=...)` is a dictionary: a set of named settings. We store
# the settings of each axis once and hand them to `set_axes`.

# Step 1: the IS/MP diagram, short-run output against the real interest rate
X_OUTPUT = dict(title="Short-run output, Ỹ (%)", range=[-8, 8], tickvals=[-6, -4, -2, 0, 2, 4, 6], zeroline=False)
Y_RATE = dict(title="Real interest rate, R (%)", range=[0, 10], tickvals=[2, 4, 6, 8], zeroline=False)
# Step 2: the Phillips curve diagram, and a wider axis for large shocks and steep curves
Y_DPI = dict(title="Change in inflation, Δπ", range=[-4, 4], tickvals=[-3, -2, -1, 0, 1, 2, 3], zeroline=False)
Y_DPI_WIDE = dict(Y_DPI, range=[-7, 7], tickvals=[-6, -4, -2, 0, 2, 4, 6])
# Step 3: the money market, money against the nominal interest rate
X_MONEY = dict(title="Money, M", range=[0, 12], tickvals=[2, 4, 6, 8, 10], zeroline=False)
Y_NOMINAL = dict(title="Nominal interest rate, i (%)", range=[0, 10], tickvals=[2, 4, 6, 8], zeroline=False)
# the MP line runs across the diagram, leaving room for its label
MP_X = [-8, 6.5]
```

```python
# kind: folded
# @title Data tool: shading the NBER recessions
# Step 1: read the dates. `pd.read_csv` reads a data file into a DataFrame, a
# table with named columns; `parse_dates=[...]` turns text such as "2007-12-01"
# into real dates.
recessions = pd.read_csv(DATA_URL + "recessions.csv", parse_dates=["peak", "trough"])


def shade_recessions(fig, start):
    """Shade every NBER recession that ends after the date `start` (Figs. 2, 9, 14-17).

    Arguments
        fig   : the figure to shade
        start : a date such as "1960-01-01"; earlier recessions are left out
    Returns
        the same figure, with the recessions shaded
    """
    # Step 2: `zip` hands over one (peak, trough) pair at a time, and
    # `fig.add_vrect` shades the band between two dates
    for peak, trough in zip(recessions.peak, recessions.trough):
        if trough >= pd.Timestamp(start):
            fig.add_vrect(x0=peak, x1=trough, fillcolor=BLUE, opacity=0.12, line_width=0)
    return fig


# Step 3: show the last four recessions
recessions.tail(4)
```

```python
# kind: folded
# @title Data tools: the countries, the textbook's colors and the G7
# Step 1: every economy of the multi-country files, with its region and OECD membership
countries = pd.read_csv(DATA_URL + "countries.csv")
# Step 2: the textbook's economies keep the chapter's own colors
BOOK_COLORS = {"United States": BLUE, "United Kingdom": TEAL, "Euro area": GREEN, "Japan": "#5aa0d8"}
G7 = ["Canada", "France", "Germany", "Italy", "Japan", "United Kingdom", "United States"]
# Step 3: show the first rows of the table
countries.head()
```

```python
# kind: folded
# @title Data tools: a palette of 44 colors, and the first free color
# Step 1: build the palette. `PALETTE = []` starts an empty list, and `.append`
# adds one color at a time.
# colors too pale on white
LIGHT = ["#F7E1A0", "#E2E2E2", "#FBE426", "#16FF32", "#1CFFCE", "#2ED9FF"]
PALETTE = []
for c in px.colors.qualitative.Dark24:          # 24 dark colors ...
    if c != "#2E91E5":
        PALETTE.append(c)
for c in px.colors.qualitative.Alphabet:
    if c not in LIGHT:
        PALETTE.append(c)                       # ... and 20 more: 44 in all
# a medium blue, too close to the U.S. navy: used last
PALETTE.append("#2E91E5")


def first_free(used, taken):
    """The palette color least used by a country's group-mates, preferring one no country has yet.

    Arguments
        used  : the colors of the countries shown together with this one (a color may repeat)
        taken : the colors already given to any country
    Returns
        a color of PALETTE
    """
    # Step 2: the first color that no group-mate and no other country uses;
    # `return` inside a loop stops the function at once
    for c in PALETTE:
        if c not in used and c not in taken:
            return c
    # Step 3: none is free, so take the color the group-mates use least.
    # `used.count(c)` counts how often c appears in the list `used`, and
    # `reversed(PALETTE)` walks through the palette from its last color.
    best = PALETTE[-1]
    # from the end, far from the colors always on show
    for c in reversed(PALETTE):
        if used.count(c) < used.count(best):
            best = c                    # a big group shares out the colors evenly
    return best
```

```python
# kind: folded
# @title Data tools: one color per country, different within each group
def group_colors(names, groups, fixed=None):
    """Give each country a color that no other country in its groups uses, as far as the palette allows.

    Arguments
        names  : every country
        groups : the lists of countries shown together (the website's menu views)
        fixed  : {country: color} for the textbook's countries, so the default view keeps the
                 book's colors
    Returns
        a dictionary {country: color}
    """
    # Step 1: `dict(fixed or {})` starts from a copy of the fixed colors (an empty
    # dictionary when there are none)
    colors = dict(fixed or {})
    for name in names:
        # `continue` skips a country that already has a color
        if name in colors:
            continue
        # Step 2: `used` collects the colors of the countries shown with this one
        used = []
        for group in groups:
            if name in group:
                for other in group:
                    if other in colors:
                        used.append(colors[other])
        # Step 3: the first free color
        colors[name] = first_free(used, list(colors.values()))
    return colors
```

```python
# kind: folded
# @title Data tools: the colors of one figure
def menu_colors(names):
    """Colors for one figure: no two countries of a website group share one.

    The groups are the G7, each region, and all the countries when there are 40 or fewer.

    Arguments
        names : the countries of the figure
    Returns
        a dictionary {country: color}, with the textbook's colors for the textbook's countries
    """
    # Step 1: the G7, then each region; `countries.country[countries.region == region]`
    # keeps the names of one region's countries, and `list(...)` makes a plain list
    groups = [G7]
    for region in countries.region.unique():
        groups.append(list(countries.country[countries.region == region]))
    # Step 2: a short legend lists every country at once, so all of them form a group
    if len(names) <= 40:
        groups.append(list(names))
    return group_colors(names, groups, BOOK_COLORS)
```

```python
# kind: folded
# @title Helpers for the website country menus (run this cell; you do not need to read it)
def compact(fig):
    """Shrink a website figure, so that the saved notebook stays small.

    Dates become short text, numbers keep 4 significant digits, and lines get a short hover.

    Arguments
        fig : the figure to shrink
    Returns
        the same figure, smaller
    """
    for trace in fig.data:
        # Step 1: dates as "YYYY-MM-DD" text
        x = pd.Series(trace.x if trace.x is not None else [], dtype=object).infer_objects()
        if pd.api.types.is_datetime64_any_dtype(x):
            trace.x = x.dt.strftime("%Y-%m-%d").tolist()
        # Step 2: decimal numbers with 4 significant digits
        if trace.y is not None and np.asarray(trace.y).dtype.kind == "f":
            trace.y = [float(f"{v:.4g}") for v in trace.y]
        # Step 3: a short hover for the lines
        if "lines" in (trace.mode or "") and trace.hovertext is None:
            trace.hovertemplate = "%{fullData.name}<br>%{x}: %{y}<extra></extra>"
    return fig


def menu_figure(make_figure, name, values, start):
    """Join precomputed versions of a figure with one dropdown menu (the website cannot run Python).

    Arguments
        make_figure : the function that draws the figure
        name        : the argument the menu sets, e.g. "country"
        values      : the values of that argument to precompute
        start       : the value shown first
    Returns
        one compact Plotly figure with all versions and a menu that shows one at a time
    """
    # Step 1: draw the figure once for every value
    figures = [make_figure(**{name: v}) for v in values]
    first = values.index(start)
    # Step 2: copy every trace into one figure, remembering how each was shown;
    # only the start value's traces are visible
    fig = go.Figure(layout=figures[first].layout)
    owner, shown = [], []
    for i, f in enumerate(figures):
        for trace in f.data:
            shown.append(True if trace.visible is None else trace.visible)
            trace.visible = shown[-1] if i == first else False
            # Bolivia's entry: its lines are tagged, for the page's ?show=BOL switch
            if str(values[i]).startswith("Bolivia"):
                trace.meta = "BOL"
            fig.add_trace(trace)
            owner.append(i)
    # Step 3: one menu entry per value: its traces, title, labels, shapes and axes
    buttons = []
    for i, f in enumerate(figures):
        layout = {"title": f.layout.title.to_plotly_json(), "annotations": [a.to_plotly_json() for a in f.layout.annotations],
                  "shapes": [s.to_plotly_json() for s in f.layout.shapes], "legend.title.text": f.layout.legend.title.text,
                  "xaxis.range": f.layout.xaxis.range, "yaxis.range": f.layout.yaxis.range}
        # the legend's corner too (Fig. 15 moves Bolivia's legend clear of its peak)
        layout.update(
            {
                "legend.x": f.layout.legend.x,
                "legend.xanchor": f.layout.legend.xanchor,
            }
        )
        visible = [shown[j] if o == i else False for j, o in enumerate(owner)]
        buttons.append(dict(label=str(values[i]), method="update", args=[{"visible": visible}, layout]))
    # Step 4: the menu, above the plot on the left
    fig.update_layout(margin=dict(t=110), updatemenus=[dict(type="dropdown", buttons=buttons, active=first, x=0, y=1.02,
                                                            xanchor="left", yanchor="bottom")])
    return compact(fig)
```

```python
# kind: folded
# @title Helper for the website group buttons (run this cell; you do not need to read it)
def group_menu(fig, book, small=8):
    """Buttons that list one group of countries in the legend; the textbook's countries are always drawn.

    Arguments
        fig   : a figure with one trace per country
        book  : the textbook's countries, always drawn
        small : a group of at most this many countries is drawn at once, not only listed
    Returns
        the same figure, compact, with one button per group
    """
    # Step 1: the groups: the textbook's countries, the G7 and four regions
    names = [t.name for t in fig.data]
    short = {"Europe and Central Asia": "Europe", "Asia and Pacific": "Asia-Pacific", "Middle East and Africa": "Africa, Mideast"}
    groups = {"Textbook": list(book), "G7": G7, "Americas": [], "Europe": [], "Asia-Pacific": [], "Africa, Mideast": []}
    for c, r in zip(countries.country, countries.region):
        if c in names:
            groups[short.get(r, r)].append(c)
    # Step 2: for each group, which traces are drawn, in the legend only, or hidden;
    # a short legend lists every country
    first = ["legendonly" if len(names) <= 40 else False] * len(names)
    buttons = []
    for label, members in groups.items():
        # no country of this group in the figure: no button
        if not set(members) & set(names):
            continue
        visible = []
        for j, n in enumerate(names):
            # a textbook country is drawn; a group member is drawn or listed
            if n in book:
                visible.append(True)
            elif n in members:
                visible.append(True if len(members) <= small else "legendonly")
            else:
                visible.append(first[j] if label == "Textbook" else False)
            # Bolivia stays in the legend in every view; it is drawn only when clicked
            if n.startswith("Bolivia") and visible[-1] is False:
                visible[-1] = "legendonly"
        buttons.append(dict(label=label, method="restyle", args=[{"visible": visible}]))
    # Step 3: start with the first button, and add the row of buttons above the plot
    for trace, v in zip(fig.data, buttons[0]["args"][0]["visible"]):
        trace.visible = v
    fig.update_layout(margin=dict(t=120), updatemenus=list(fig.layout.updatemenus) + [dict(
        type="buttons", direction="right", x=0, y=1.02, xanchor="left", yanchor="bottom", buttons=buttons)])
    return compact(hide_bolivia(fig))
```

## The short-run model at a glance

### Fig. 1: The structure of the short-run model

```python
# kind: model
def model_chain(i, pi, a):
    """The three steps of the short-run model, from i to the change in inflation.

    Equations (1), (2) and (5):  R = i - pi,  Y~ = a - b (R - r_bar),
    change in inflation = nu Y~ (the circles of Fig. 1)

    Arguments
        i  : the nominal interest rate set by the central bank, in percent
        pi : current (sticky) inflation, in percent
        a  : the demand shock, a-bar
    Returns
        R   : the real interest rate, in percent (the MP curve)
        Y   : short-run output Y~, in percent (the IS curve)
        dpi : the change in inflation, in percentage points (the Phillips curve)
    """
    # MP curve: with sticky inflation, the nominal rate sets the real rate
    R = real_rate(i, pi)
    # IS curve: the real rate sets short-run output
    Y = is_curve(R, a)
    # Phillips curve: output sets the change in inflation
    dpi = phillips(Y)
    return R, Y, dpi
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, the circles and the arrows of the chain
def add_chain(fig, names, values, links):
    """Four circles with a name and a value each, linked by three labeled arrows.

    Draws the chain of Fig. 1 (adapted from Fig. 12.1 in Jones).

    Arguments
        fig    : the figure to draw on
        names  : the names of the four circles
        values : the values written in bold inside them
        links  : the names of the three curves that link them
    """
    # Step 1: the four circles, 3.4 units apart. `for k in range(4):` repeats the
    # indented lines for k = 0, 1, 2, 3, so `names[k]` picks one name at a time.
    # `fig.add_shape(type="circle", ...)` draws a circle inside the box from
    # (x0, y0) to (x1, y1)
    for k in range(4):
        fig.add_shape(
            type="circle",
            x0=3.4 * k - 1.15,
            x1=3.4 * k + 1.15,
            y0=-1.15,
            y1=1.15,
            line=dict(color=TEAL, width=3),
            fillcolor="#e6f5f1",
        )
        # `add_annotation(..., showarrow=False)` writes text at a point: the name of
        # the circle, and its value in bold below it
        fig.add_annotation(
            x=3.4 * k,
            y=0.35,
            text=names[k],
            showarrow=False,
            font=dict(size=12),
        )
        fig.add_annotation(
            x=3.4 * k,
            y=-0.45,
            text=f"<b>{values[k]}</b>",
            showarrow=False,
            font=dict(size=20, color=BLUE),
        )
    # Step 2: an arrow between two circles, with the name of the curve above it
    for k in range(3):
        add_arrow(fig, 3.4 * k + 1.2, 0.0, 3.4 * k + 2.2, 0.0)
        fig.add_annotation(
            x=3.4 * k + 1.7,
            y=0.5,
            text=links[k],
            showarrow=False,
            font=dict(size=12),
        )
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, the structure of the short-run model
def short_run_model(i=7.0, pi=2.0, a=0.0):
    """The short-run model as a chain: i -> R -> Y~ -> change in inflation.

    Draws Fig. 1 (adapted from Fig. 12.1 in Jones): the nominal rate sets R (MP), R
    sets Y~ (IS), and Y~ sets the change in inflation (Phillips curve).

    Arguments
        i  : the nominal interest rate, in percent
        pi : current (sticky) inflation, in percent
        a  : the demand shock, a-bar
    Returns
        a Plotly figure
    """
    # Step 1: the numbers in the circles (model_chain)
    R, Y, dpi = model_chain(i, pi, a)

    # Step 2: the text of the circles; "<br>" starts a new line in a Plotly text
    names = [
        "Nominal<br>interest rate, i",
        "Real interest<br>rate, R",
        "Short-run<br>output, Ỹ",
        "Change in<br>inflation, Δπ",
    ]
    values = [f"{i:.1f}%", f"{R:.1f}%", f"{Y:+.1f}%", f"{dpi:+.2f}"]
    links = ["MP<br>curve", "IS<br>curve", "Phillips<br>curve"]

    # Step 3: the chain (add_chain), and next year's inflation below it
    fig = go.Figure()
    add_chain(fig, names, values, links)
    fig.add_annotation(
        x=5.1,
        y=-1.7,
        showarrow=False,
        font=dict(size=14),
        text=f"Inflation next year: {pi:.2f}% + ({dpi:+.2f}) = {pi + dpi:.2f}%",
    )

    # Step 4: no axes. `scaleanchor="x"` gives both axes the same scale, so the
    # circles stay round, and `visible=False` hides the axes
    fig.update_xaxes(visible=False, range=[-1.5, 11.7])
    fig.update_yaxes(visible=False, range=[-2.2, 1.8], scaleanchor="x")
    fig.update_layout(
        title=(
            f"i = {i:.1f}%, π = {pi:.1f}%  →  R = {R:.1f}%  →  "
            f"Ỹ = {Y:+.1f}%  →  Δπ = {dpi:+.2f}"
        )
    )
    return fig
```

```python
# kind: widget
# Fig. 1 with sliders. `interact` turns each argument of short_run_model into a
# slider, and draws the figure again every time you move one. The `;` at the end
# only hides an extra line of text.
interact(
    short_run_model,
    i=FloatSlider(value=7.0, min=2.0, max=12.0, step=0.5,
                  description="nominal interest rate i (%)", style=WIDE),
    pi=FloatSlider(value=2.0, min=0.0, max=8.0, step=0.5,
                   description="sticky inflation π (%)", style=WIDE),
    a=FloatSlider(value=0.0, min=-4.0, max=4.0, step=0.5,
                  description="demand shock ā", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 1 with a precomputed slider for the nominal interest rate
# one picture of Fig. 1 per value of i; the slider shows one at a time
slider_figure(
    short_run_model,
    "i",
    [5.0, 6.0, 7.0, 8.0, 9.0],     # the values of i
    start=7.0,
    label="nominal interest rate i (%)",
)
```

```python
# kind: model
# Your turn: try it here

```

## The MP curve and the IS/MP diagram

### Fig. 2: The federal funds rate

```python
# kind: model
# Load the data of Fig. 2: the effective federal funds rate of every month
fedfunds = pd.read_csv(DATA_URL + "fig12-2.csv", parse_dates=["date"])
fedfunds.tail()
```

```python
# kind: model
# Step 1: the highest rate and the latest month. `.idxmax()` gives the row label
# of the largest value, and `.loc[row]` picks that row
peak = fedfunds.loc[fedfunds.fedfunds.idxmax()]
latest = fedfunds.iloc[-1]                                  # the last row
# Step 2: the near-zero years. `fedfunds.date.dt.year` is the year of each date,
# and `.between(2009, 2015)` is true for the years from 2009 to 2015
zero_years = fedfunds[fedfunds.date.dt.year.between(2009, 2015)]
# Step 3: show the three findings
print(f"Highest: {peak.fedfunds:.2f}% in {peak.date:%B %Y}")
print(
    f"2009-2015: between {zero_years.fedfunds.min():.2f}% "
    f"and {zero_years.fedfunds.max():.2f}%"
)
print(f"Latest: {latest.fedfunds:.2f}% in {latest.date:%B %Y}")
```

```python
# kind: model
# Step 1: the policy rates of 49 central banks, one row per country and month
rates = pd.read_csv(DATA_URL + "policy_rates_monthly.csv", parse_dates=["date"])
# Step 2: the first and the last month of each series. `groupby("country")` makes
# one group of rows per country, and `.date.agg(["min", "max"])` gives the first
# and the last date of each group
coverage = rates.groupby("country").date.agg(["min", "max"])
# Step 3: comparing the column "max" with a date keeps the series that stop early
coverage[coverage["max"] < "2026-01-01"]
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, the periods, the colors and two helpers
# Step 1: the four periods of the menu: the range of the date axis and of the rate
# axis (the rate axis starts below 0, so that 0 is clear of the corner)
PERIODS = {
    "1960–2026, all the data": (["1959-06-01", "2027-01-01"], [-1.5, 20]),
    "The Volcker years, 1977–1987": (["1977-01-01", "1987-12-31"], [-0.8, 20]),
    "Near-zero rates after 2008, 2006–2016": (["2006-01-01", "2016-12-31"], [-0.8, 8]),
    "Covid-19 and after, 2019–2026": (["2019-01-01", "2026-12-31"], [-0.8, 8]),
}
# Step 2: `menu_colors` gives each central bank a fixed color
POLICY_COLORS = menu_colors(sorted(rates.country.unique()))


def missing_or_off(part, column, countries, low, high):
    """Title text naming the chosen countries with no data, and those off the chart.

    Used in the titles of the multi-country charts (Figs. 2, 6, 14 and 16).

    Arguments
        part      : the rows of the chosen countries
        column    : the column that the chart plots
        countries : the chosen countries
        low, high : the bottom and the top of the vertical axis
    Returns
        "" when every country is on the chart, else a note such as "; no data: Japan"
    """
    # Step 1: the countries with no rows, and those whose values leave [low, high]
    missing, off = [], []
    for name in countries:
        values = part[column][part.country == name]
        if values.empty:
            missing.append(name)
        elif values.min() < low or values.max() > high:
            off.append(name)
    # Step 2: the note. `", ".join(names)` glues a list of names into one text
    note = ""
    if missing:
        note += "; no data: " + ", ".join(missing)
    if off:
        note += "; off the chart: " + ", ".join(off)
    return note


def add_fed_labels(fig):
    """Arrows to the 1981 peak of the fed funds rate and to its latest month (Fig. 2).

    Arguments
        fig : the figure to draw on
    """
    # the peak, with its label to the right
    fig.add_annotation(
        x=peak.date,
        y=peak.fedfunds,
        text=f"{peak.date:%B %Y}: {peak.fedfunds:.1f}%",
        ax=90,
        ay=0,
        arrowhead=2,
    )
    # the latest month, with its label above, to the left
    fig.add_annotation(
        x=latest.date,
        y=latest.fedfunds,
        text=f"{latest.date:%b %Y}: {latest.fedfunds:.2f}%",
        ax=-40,
        ay=-50,
        arrowhead=2,
    )
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, Bolivia's interbank rate, a proxy
# Step 1: Bolivia's series, from bolivia.csv. Its interbank rate is a proxy for a
# policy rate: Bolivia's central bank sets no policy-rate target
bolivia = pd.read_csv(DATA_URL + "bolivia.csv", parse_dates=["date"])
BOLIVIA_RATE = "Bolivia (interbank rate, proxy)"
interbank = bolivia[bolivia.series == "money_market"]
# Step 2: the rates you can choose: the 49 central banks, then Bolivia's proxy
bolivia_rates = pd.DataFrame(
    {
        "country": BOLIVIA_RATE,
        "date": interbank.date,
        "policy_rate": interbank.value,
    }
)
rate_choices = pd.concat([rates, bolivia_rates], ignore_index=True)
# Step 3: Bolivia's line is red
POLICY_COLORS[BOLIVIA_RATE] = BOLIVIA_RED
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, the policy rates over one period
def fed_chart(period="1960–2026, all the data", countries=("United States",)):
    """The policy rates of the chosen central banks over one period.

    Draws Fig. 2 (inspired by Fig. 12.2 in Jones), with the U.S. recessions shaded.

    Arguments
        period    : a period of PERIODS, e.g. "The Volcker years, 1977–1987"
        countries : the chosen countries (a tuple of names)
    Returns
        a Plotly figure
    """
    # Step 1: the rows of the chosen countries in the period.
    # `.isin(countries)` is true for the rows of the chosen countries (Bolivia's
    # proxy too, if chosen), and `.between(a, b)` keeps the dates of the period
    x_range, y_range = PERIODS[period]
    part = rate_choices[
        rate_choices.country.isin(countries)
        & rate_choices.date.between(x_range[0], x_range[1])
    ]
    # Step 2: the loop raises the top of the axis in steps, only when a chosen
    # country needs it
    top = y_range[1]
    for step in [20, 40, 80]:
        if part.policy_rate.max() > top:
            top = step
    # Step 3: the title; with other countries, it says who is missing or off
    title = (
        f"The fed funds rate: {peak.fedfunds:.1f}% at its 1981 peak, "
        "near zero in 2009–15 and 2020–21"
    )
    if list(countries) != ["United States"]:
        title = "Central bank policy rates" + missing_or_off(
            part, "policy_rate", countries, y_range[0], top
        )
    # Step 4: `color="country"` draws one line per country, and
    # `color_discrete_map=POLICY_COLORS` gives each its fixed color
    fig = px.line(
        part,
        x="date",
        y="policy_rate",
        color="country",
        color_discrete_map=POLICY_COLORS,
        title=title,
        labels={
            "date": "Year",
            "policy_rate": "Policy rate (percent)",
            "country": "Central bank of",
        },
    )
    # Step 5: the recessions shaded, and the arrows to the peak and the latest month
    shade_recessions(fig, "1960-01-01")
    if "United States" in countries:
        add_fed_labels(fig)
    # Step 6: the axes of the period; a legend only for several countries
    fig.update_layout(
        xaxis_range=x_range,
        yaxis_range=[y_range[0], top],
        showlegend=len(countries) > 1,
    )
    return fig
```

```python
# kind: widget
# Fig. 2 with a menu and a list. A `Dropdown` is a menu. A `SelectMultiple` is a
# list in which you can pick several entries (hold Ctrl, or Cmd on a Mac, and
# click); the function receives the chosen names as a tuple.
interact(
    fed_chart,
    period=Dropdown(options=list(PERIODS), value="1960–2026, all the data",
                    description="period", style=WIDE),
    countries=SelectMultiple(options=sorted(rate_choices.country.unique()),
                             value=["United States"], rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 2 with a menu for the period and buttons for groups
# Step 1: the textbook view, the United States, plus a line for every other bank
fig = fed_chart()
for trace in fed_chart(countries=sorted(rate_choices.country.unique())).data:
    if trace.name != "United States":
        fig.add_trace(trace)
# Step 2: one menu entry per period; each sets the ranges of the two axes
buttons = [
    dict(label=name, method="relayout", args=[{"xaxis.range": x, "yaxis.range": y}])
    for name, (x, y) in PERIODS.items()
]
# Step 3: the menu at the top right, then the buttons for groups of countries
fig.update_layout(
    showlegend=True,
    updatemenus=[
        dict(
            type="dropdown",
            buttons=buttons,
            x=0.99,
            y=0.98,
            xanchor="right",
            yanchor="top",
        )
    ],
)
group_menu(fig, ["United States"])
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 3: The MP curve in the IS/MP diagram

```python
# kind: drawing
# @title Drawing code: Figs. 3, 4 and 10, the IS/MP diagram
def ismp_experiment(R_new=R_BAR, a_new=A_BAR, b=B_BAR):
    """The IS/MP diagram: the economy moves from A to B, where IS' meets MP'.

    Draws Figs. 3, 4 and 10 (adapted from Figs. 12.3, 12.4 and 12.10 in Jones). A is
    the baseline, R = r-bar and Y~ = 0; a curve that moves leaves a dashed gray copy.

    Arguments
        R_new : the real interest rate that the central bank sets, R'
        a_new : the demand shock, a-bar'
        b     : the slope of the IS curve, b-bar
    Returns
        a Plotly figure
    """
    # Step 1: output at B, on the IS curve at the new rate, equation (2)
    Y_B = is_curve(R_new, a_new, b)
    # Step 2: the IS curve. `(a_new, b) != (A_BAR, B_BAR)` is true as soon as one of
    # the two numbers differs from the baseline; `if ... else` runs one block of
    # lines or the other
    fig = go.Figure()
    if (a_new, b) != (A_BAR, B_BAR):
        add_is(fig, "IS", GRAY, dash="dash")
        add_is(fig, "IS′", TEAL, a_new, b)
    else:
        add_is(fig, "IS", TEAL)
    # Step 3: the MP line; when R changes, the old one stays behind, dashed
    if R_new != R_BAR:
        add_line(fig, MP_X, [R_BAR, R_BAR], "MP", GRAY, "dash")
        add_line(fig, MP_X, [R_new, R_new], "MP′", BLUE)
        add_arrow(fig, -7.3, R_BAR, -7.3, R_new)        # the central bank moves R
    else:
        add_line(fig, MP_X, [R_BAR, R_BAR], "MP", BLUE)
    # Step 4: the points A and B (`add_point` draws a dot with dashed guides to the
    # axes), and an arrow for the change in output
    add_point(fig, 0.0, R_BAR, "A", -8, 0)
    if (Y_B, R_new) != (0.0, R_BAR):
        add_point(fig, Y_B, R_new, "B", -8, 0)
        add_arrow(fig, 0.0, 0.6, Y_B, 0.6)              # the change in output
    # Step 5: the fixed axes X_OUTPUT and Y_RATE, and the title
    set_axes(fig, X_OUTPUT, Y_RATE)
    fig.update_layout(
        title=(
            f"MP: R = {R_new:.2f}%;  IS: ā = {a_new:.1f}, b̄ = {b:.2f}  →  "
            f"Ỹ = {Y_B:+.1f}%"
        )
    )
    return fig
```

```python
# kind: widget
# Fig. 3 with sliders for the real interest rate, the demand shock and the slope
interact(
    ismp_experiment,
    R_new=FloatSlider(value=5.0, min=3.5, max=7.0, step=0.25,
                      description="real interest rate R (%)", style=WIDE),
    a_new=FloatSlider(value=0.0, min=-2.0, max=2.0, step=0.5,
                      description="demand shock ā", style=WIDE),
    b=FloatSlider(value=2.0, min=1.0, max=2.5, step=0.25,
                  description="sensitivity of investment b̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 3 with a precomputed slider for the demand shock
# one picture of Fig. 3 per value of the demand shock
slider_figure(
    ismp_experiment,
    "a_new",
    [-2.0, -1.0, 0.0, 1.0, 2.0],     # the values of a-bar
    start=0.0,
    label="demand shock ā",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 4: Raising the interest rate in the IS/MP diagram

```python
# kind: widget
# Fig. 4 with sliders: the same function as Fig. 3, starting at R' = 6 percent
interact(
    ismp_experiment,
    R_new=FloatSlider(value=6.0, min=3.5, max=7.0, step=0.25,
                      description="new real interest rate R′ (%)", style=WIDE),
    a_new=FloatSlider(value=0.0, min=-2.0, max=2.0, step=0.5,
                      description="demand shock ā′", style=WIDE),
    b=FloatSlider(value=2.0, min=1.0, max=2.5, step=0.25,
                  description="sensitivity of investment b̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 4 with a precomputed slider for the new real rate
# one picture of Fig. 4 per value of R'
slider_figure(
    ismp_experiment,
    "R_new",
    [5.0, 6.0, 6.5, 7.0],     # the values of R'
    start=6.0,
    label="new real interest rate R′ (%)",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 5: Stabilizing the economy after a housing bubble

```python
# kind: drawing
# @title Drawing code: Fig. 5, a housing bust and the Fed's answer
def housing_bubble(a_new=-2.0, b=B_BAR):
    """A housing bust in two IS/MP diagrams: from A to B, then the Fed's cut to C.

    Draws Fig. 5 (adapted from Fig. 12.5 in Jones). Panel (a): the fall in demand moves
    the economy from A to B. Panel (b): the Fed lowers R to R' and reaches C.

    Arguments
        a_new : the demand shock after the bust, a-bar'
        b     : the slope of the IS curve, b-bar
    Returns
        a Plotly figure
    """
    # Step 1: B, on the new IS curve at the old rate, and the rate of equation (3)
    # at which the new IS curve gives Y~ = 0
    Y_B = is_curve(R_BAR, a_new, b)
    R_new = rate_for_output(0.0, a_new, b)
    # Step 2: `make_subplots(rows=1, cols=2, subplot_titles=(...))` makes a figure
    # with two panels side by side
    fig = make_subplots(
        rows=1,
        cols=2,
        horizontal_spacing=0.12,
        subplot_titles=(
            "(a) The bubble bursts: A → B",
            "(b) The Fed lowers R: B → C",
        ),
    )
    # Step 3: what both panels share. Our drawing tools take `row` and `col`, so
    # `add_point(..., 1, col)` draws in the panel of row 1, column col
    for col in [1, 2]:
        add_is(fig, "IS", GRAY, A_BAR, b, "dash", 1, col)
        add_is(fig, "IS′", TEAL, a_new, b, "solid", 1, col)
        add_point(fig, 0.0, R_BAR, "A", -8, 0, 1, col)
        add_point(fig, Y_B, R_BAR, "B", -8, 0, 1, col)
        set_axes(fig, X_OUTPUT, Y_RATE, 1, col)
    # Step 4: panel (a): MP stays, and output falls from A to B
    add_line(fig, MP_X, [R_BAR, R_BAR], "MP", BLUE, "solid", 1, 1)
    add_arrow(fig, 0.0, 0.6, Y_B, 0.6, 1, 1)
    # Step 5: panel (b): the Fed lowers MP to R', and output returns from B to C
    add_line(fig, MP_X, [R_BAR, R_BAR], "MP", GRAY, "dash", 1, 2)
    add_line(fig, MP_X, [R_new, R_new], "MP′", BLUE, "solid", 1, 2)
    add_arrow(fig, -7.3, R_BAR, -7.3, R_new, 1, 2)
    # C below left, clear of A
    add_point(fig, 0.0, R_new, "C", -8, 0, 1, 2, where="bottom left")
    add_arrow(fig, Y_B, 0.6, 0.0, 0.6, 1, 2)
    # Step 6: the title reports B and the cut
    fig.update_layout(
        title=(
            f"ā′ = {a_new:.1f}: B at Ỹ = {Y_B:+.1f}%;  "
            f"R′ = {R_new:.2f}% brings C back to Ỹ = 0.0%"
        )
    )
    return fig
```

```python
# kind: widget
# Fig. 5 with sliders for the demand shock after the bust and the slope
interact(
    housing_bubble,
    a_new=FloatSlider(value=-2.0, min=-3.0, max=-0.5, step=0.25,
                      description="demand shock after the bust ā′", style=WIDE),
    b=FloatSlider(value=2.0, min=1.75, max=2.5, step=0.25,
                  description="sensitivity of investment b̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 5 with a precomputed slider for the demand shock
# one picture of Fig. 5 per value of a-bar'
slider_figure(
    housing_bubble,
    "a_new",
    [-3.0, -2.5, -2.0, -1.5, -1.0],     # the values of a-bar'
    start=-2.0,
    label="demand shock after the bust ā′",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 6: The yield curve for U.S. Treasuries

```python
# kind: model
# Load the data of Fig. 6: the Treasury yield curve on three days
curves = pd.read_csv(DATA_URL + "fig12-6.csv")
curves
```

```python
# kind: model
# Step 1: readable labels for the maturities and for the three days
MATURITY = {
    "yield_1m": "1 mo",
    "yield_3m": "3 mo",
    "yield_6m": "6 mo",
    "yield_12m": "1 yr",
    "yield_24m": "2 yr",
    "yield_36m": "3 yr",
    "yield_60m": "5 yr",
    "yield_84m": "7 yr",
    "yield_120m": "10 yr",
    "yield_240m": "20 yr",
    "yield_360m": "30 yr",
}
DAYS = {
    "2022-01-03": "January 3, 2022 (textbook)",
    "2023-04-03": "April 3, 2023 (textbook)",
    "2026-10-15": "October 15, 2026 (latest)",
}
# Step 2: a long table. `melt` turns columns into rows: each `yield_...` column
# becomes a value in the new column `column`, next to its yield
long = curves.melt(id_vars="date", var_name="column", value_name="yield")
# Step 3: `.map(MATURITY)` replaces each column name by a readable label from the
# dictionary, and `.map(DAYS)` each date by the name of its day
long["maturity"] = long.column.map(MATURITY)
long["day"] = long.date.map(DAYS)
long.head()
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, the yield curve on three days
# Step 1: one line per day (`color="day"`), with a dot at each maturity
fig = px.line(
    long,
    x="maturity",
    y="yield",
    color="day",
    markers=True,
    hover_name="day",
    color_discrete_map={
        DAYS["2022-01-03"]: BLUE,
        DAYS["2023-04-03"]: TEAL,
        DAYS["2026-10-15"]: GREEN,
    },
    labels={
        "maturity": "Maturity",
        "yield": "Yield (percent)",
        "day": "Yield curve on",
    },
    title="The yield curve sloped up in January 2022 and was inverted in April 2023",
)
# Step 2: thicker lines and larger dots; the legend inside the chart, at the left
fig.update_traces(line_width=3, marker_size=9)
fig.update_layout(
    yaxis_range=[0, 6],
    legend=dict(x=0.01, y=0.62, xanchor="left", yanchor="top"),
)
fig.show()
```

```python
# kind: model
# The curve on the first trading day of every month of 2022, 2023 and 2026
monthly = pd.read_csv(DATA_URL + "yield_curves_monthly.csv")
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, the yield curve month by month
# Step 1: `animation_frame="date"` makes one frame per date, with a play button and
# a slider below the chart; it also works on the website. `category_orders` keeps
# the maturities in their natural order
fig = px.line(
    monthly,
    x="maturity",
    y="yield",
    animation_frame="date",
    markers=True,
    category_orders={"maturity": list(MATURITY.values())},
    labels={"maturity": "Maturity", "yield": "Yield (percent)", "date": "Date"},
    title="Press play: short rates overtake long rates as the Fed raises rates in 2022",
)
# Step 2: thicker lines and larger dots, and a fixed vertical axis
fig.update_traces(line_width=3, marker_size=9)
fig.update_layout(yaxis_range=[0, 6])
fig.show()
```

```python
# kind: model
# Step 1: `pivot` does the opposite of `melt`: it makes one row per date and one
# column per maturity (here the maturity in months), so `wide[120] - wide[3]`
# subtracts two columns
wide = monthly.pivot(index="date", columns="months", values="yield")
spread = wide[120] - wide[3]                         # 10-year minus 3-month yield
# Step 2: the first month with a negative spread, and the most negative one
print(
    f"First inverted month: {spread[spread < 0].index[0]};  "
    f"most inverted: {spread.idxmin()} ({spread.min():.2f} points)"
)
# Step 3: the textbook's day, from the table of Fig. 6 labelled by date
book = curves.set_index("date")
print(
    "April 3, 2023: 5-year minus 1-month",
    round(book.yield_60m["2023-04-03"] - book.yield_1m["2023-04-03"], 2),
    "; 10-year minus 1-month",
    round(book.yield_120m["2023-04-03"] - book.yield_1m["2023-04-03"], 2),
)
# Step 4: the spread in the last four months
spread.round(2).tail(4)
```

```python
# kind: model
# The OECD's two interest rates of 47 economies, one row per country and month
yields = pd.read_csv(DATA_URL + "interest_rates_monthly.csv", parse_dates=["date"])
yields["spread"] = yields.rate_10y - yields.rate_3m        # 10-year minus 3-month rate
yields[yields.country == "United States"].tail(3)
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, extended: the term spread of the chosen countries
# a fixed color for each country (`menu_colors`)
SPREAD_COLORS = menu_colors(sorted(yields.country.unique()))


def spread_chart(countries=("United States",)):
    """The term spread (10-year minus 3-month rate) of the chosen countries.

    Draws Fig. 6, extended (inspired by Fig. 12.6 in Jones): one line per country and a
    line at zero; below zero, the yield curve is inverted.

    Arguments
        countries : the chosen countries (a tuple of names)
    Returns
        a Plotly figure
    """
    # Step 1: the chosen countries. `.dropna(subset=["spread"])` drops the months in
    # which one of the two rates is missing
    part = yields[yields.country.isin(countries)].dropna(subset=["spread"])
    # Step 2: the loop widens both ends of the axis in two steps, only when a chosen
    # country needs it
    low, high = -3, 5
    for wider_low, wider_high in [(-10, 15), (-20, 35)]:
        if part.spread.min() < low or part.spread.max() > high:
            low, high = wider_low, wider_high
    # Step 3: one line per country, in its fixed color
    fig = px.line(
        part,
        x="date",
        y="spread",
        color="country",
        color_discrete_map=SPREAD_COLORS,
        labels={
            "date": "Year",
            "spread": "10-year minus 3-month rate (points)",
            "country": "Country",
        },
        title=(
            "Below zero, the yield curve is inverted"
            + missing_or_off(part, "spread", countries, low, high)
        ),
    )
    # Step 4: the line at zero, and fixed axes
    fig.add_hline(y=0, line_color="black", line_width=1)
    fig.update_layout(
        xaxis_range=["2000-01-01", "2026-12-31"],
        yaxis_range=[low, high],
        legend_title_text="",
    )
    return fig
```

```python
# kind: widget
# The term spread with a list of countries: hold Ctrl (Cmd on a Mac) to pick several
interact(
    spread_chart,
    countries=SelectMultiple(options=sorted(yields.country.unique()),
                             value=["United States"], rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: the term spread of 47 economies, with group buttons
# Step 1: every country in one figure; the y-axis adapts to the countries shown
fig = spread_chart(countries=sorted(yields.country.unique()))
fig.update_layout(
    title="Below zero, the yield curve is inverted",
    yaxis_range=None,
    yaxis_autorange=True,
)
# Step 2: the buttons for groups of countries (the United States always drawn)
group_menu(fig, ["United States"])
```

```python
# kind: model
# Your turn: try it here

```

## The Phillips curve

### Fig. 7: The Phillips curve

```python
# kind: drawing
# @title Drawing code: Figs. 7, 8 and 11, the region labels and the output axis
# Step 1: the gray labels of the two regions: (x, y, anchor, text) for each
REGIONS = [
    (-7.6, 3.4, "left", "Δπ > 0:<br>inflation rises"),
    (7.6, -3.4, "right", "Δπ < 0:<br>inflation falls"),
]
# Step 2: the output axis with a longer title. `dict(X_OUTPUT, title=...)` copies
# the settings of X_OUTPUT and replaces the title
X_SLUMP_BOOM = dict(
    X_OUTPUT,
    title=(
        "←  Below potential (slump)          Short-run output, Ỹ (%)"
        "          Above potential (boom)  →"
    ),
)
```

```python
# kind: drawing
# @title Drawing code: Figs. 7, 8 and 11, the Phillips curve diagram
def pc_experiment(Y_new=0.0, o_new=O_BAR, nu=NU):
    """The Phillips curve diagram: the economy at A, at potential, and at B.

    Draws Figs. 7, 8 and 11 (adapted from Figs. 12.7, 12.8 and 12.11 in Jones). A price
    shock o' shifts the curve to PC', and B is the economy at Y~ = Y_new.

    Arguments
        Y_new : short-run output, Y~, in percent
        o_new : the price shock, o-bar'
        nu    : the slope of the Phillips curve, nu-bar
    Returns
        a Plotly figure
    """
    # Step 1: the change in inflation at B, equation (5)
    dpi = phillips(Y_new, nu, o_new)
    # Step 2: a wider axis only when B or the shift would not fit.
    # `Y_DPI if fits else Y_DPI_WIDE` is a one-line `if`: it gives the first axis
    # when `fits` is true (both conditions joined by `and` hold), the wider one
    # otherwise. `yaxis["range"][1]` takes the second number of the axis range: its top
    fits = abs(dpi) <= 3.4 and abs(phillips(2.0, nu, o_new)) <= 3.4
    yaxis = Y_DPI if fits else Y_DPI_WIDE
    top = yaxis["range"][1]
    # Step 3: the curve; after a price shock, the old one stays behind, dashed
    fig = go.Figure()
    if o_new != O_BAR:
        add_pc(fig, "PC", GRAY, nu, O_BAR, "dash", top=top)
        add_pc(fig, "PC′", GREEN, nu, o_new, top=top)
        # the shift of the curve, at Y~ = 2
        add_arrow(fig, 2.0, phillips(2.0, nu), 2.0, phillips(2.0, nu, o_new))
    else:
        add_pc(fig, "Phillips curve", GREEN, nu, top=top)
    # Step 4: A at potential (labeled top left: off the rising curve), then B
    add_point(fig, 0.0, phillips(0.0, nu, o_new), "A", -8, -top, where="top left")
    if Y_new != 0.0:
        add_point(fig, Y_new, dpi, "B", -8, -top, where="top left")
        # the change in output, along the bottom of the chart
        add_arrow(fig, 0.0, 0.3 - top, Y_new, 0.3 - top)
    # Step 5: the region labels. `for x, y, anchor, text in REGIONS:` takes the
    # groups one at a time and unpacks each into four names
    for x, y, anchor, text in REGIONS:
        fig.add_annotation(
            x=x,
            y=y,
            text=text,
            showarrow=False,
            xanchor=anchor,
            font=dict(size=13, color=GRAY),
        )
    # Step 6: fixed axes, and a title that spells out equation (5)
    set_axes(fig, X_SLUMP_BOOM, yaxis)
    fig.update_layout(
        title=(
            f"Ỹ = {Y_new:+.1f}%, ō = {o_new:+.1f}  →  "
            f"Δπ = {nu:.2f} × ({Y_new:+.1f}) + ({o_new:+.1f}) = {dpi:+.2f}"
        )
    )
    return fig
```

```python
# kind: widget
# Fig. 7 with sliders for output, the price shock and the slope
interact(
    pc_experiment,
    Y_new=FloatSlider(value=2.0, min=-4.0, max=4.0, step=0.5,
                      description="short-run output Ỹ (%)", style=WIDE),
    o_new=FloatSlider(value=0.0, min=-2.0, max=2.0, step=0.5,
                      description="price shock ō", style=WIDE),
    nu=FloatSlider(value=0.5, min=0.25, max=1.0, step=0.05,
                   description="slope ν̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 7 with a precomputed slider for short-run output
# one picture of Fig. 7 per value of Y~
slider_figure(
    pc_experiment,
    "Y_new",
    [-4.0, -3.0, -2.0, -1.0, 0.0, 1.0, 2.0, 3.0, 4.0],     # the values of Y~
    start=2.0,
    label="short-run output Ỹ (%)",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 8: An oil price increase

```python
# kind: widget
# Fig. 8 with sliders: the same function as Fig. 7, with a price shock of 1 point
interact(
    pc_experiment,
    Y_new=FloatSlider(value=0.0, min=-4.0, max=4.0, step=0.5,
                      description="short-run output Ỹ (%)", style=WIDE),
    o_new=FloatSlider(value=1.0, min=-2.0, max=2.0, step=0.5,
                      description="price shock ō", style=WIDE),
    nu=FloatSlider(value=0.5, min=0.25, max=1.0, step=0.05,
                   description="slope ν̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 8 with a precomputed slider for the price shock
# one picture of Fig. 8 per value of o-bar
slider_figure(
    pc_experiment,
    "o_new",
    [-2.0, -1.0, 0.0, 1.0, 2.0],     # the values of o-bar
    start=1.0,
    label="price shock ō",
)
```

```python
# kind: model
# Demand-pull (nu Y~) and cost-push (o) for four cases. `for Y, o in [...]:` takes
# one (Y~, o) pair at a time
for Y, o in [(0.0, 1.0), (2.0, 0.0), (2.0, 1.0), (-2.0, 1.0)]:
    print(
        f"Y~ = {Y:+.1f}%, o = {o:+.1f}:  demand-pull {phillips(Y, o=0.0):+.2f} "
        f"+ cost-push {o:+.2f} = {phillips(Y, o=o):+.2f} points"
    )
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 9: Inflation in the United States

```python
# kind: model
# Load the data of Fig. 9: U.S. CPI inflation, one row per year
inflation = pd.read_csv(DATA_URL + "fig12-9.csv")
inflation.tail()
```

```python
# kind: model
# Step 1: the fed funds rate averaged over each year. `groupby(...)` puts the
# months of each year in one group, and `.mean()` averages each group
annual_ff = fedfunds.groupby(fedfunds.date.dt.year).fedfunds.mean()
# Step 2: `.map(annual_ff)` looks up the average for each year of the inflation table
inflation["fed_funds"] = inflation.year.map(annual_ff)
# Step 3: the ex post real interest rate, R = i - pi, equation (1)
inflation["real_rate"] = real_rate(inflation.fed_funds, inflation.inflation_cpi)
# Step 4: `pd.to_datetime` turns the year into a date (1 January), so the chart can
# shade the recessions
inflation["date"] = pd.to_datetime(inflation.year.astype(str))
top = inflation.loc[inflation.inflation_cpi.idxmax()]       # the year of peak inflation
inflation[inflation.year.between(1978, 1984)].round(2)
```

```python
# kind: model
# Step 1: the CPI inflation of 194 economies
prices = pd.read_csv(DATA_URL + "inflation_annual.csv")
# Step 2: the policy rates of Fig. 2, averaged over each country and year.
# `rates.assign(year=...)` returns a copy of `rates` with a new column `year`
annual_rates = (
    rates.assign(year=rates.date.dt.year)
    .groupby(["country", "year"], as_index=False)
    .policy_rate.mean()
)
# Step 3: `merge` joins two tables on the columns they share, here `country` and
# `year`; `how="left"` keeps every row of the left table, `prices`, and leaves the
# policy rate empty (`NaN`) where a country has none
world = prices.merge(annual_rates, on=["country", "year"], how="left")
# Step 4: the real interest rate, equation (1), and a date for the chart
world["real_rate"] = real_rate(world.policy_rate, world.inflation)
world["date"] = pd.to_datetime(world.year.astype(str))
world[(world.country == "United States") & world.year.between(1980, 1982)].round(2)
```

```python
# kind: drawing
# @title Drawing code: Fig. 9, the axis and the two interest rates
# Bolivia: its interbank rate of Fig. 2, averaged over each year, stands in for
# the policy rate (a proxy: Bolivia's central bank sets no policy-rate target)
bolivia_rate = interbank.groupby(interbank.date.dt.year).value.mean()
is_bolivia = world.country == "Bolivia"
world.loc[is_bolivia, "policy_rate"] = world.year[is_bolivia].map(bolivia_rate)
world.loc[is_bolivia, "real_rate"] = real_rate(
    world.policy_rate[is_bolivia],
    world.inflation[is_bolivia],
)


def inflation_axis(part):
    """The range of the vertical axis of Fig. 9: wider only when the country needs it.

    Arguments
        part : the rows of one country
    Returns
        low, high : the bottom and the top of the axis
    """
    # the usual range, then two wider ones
    low, high = -8, 18
    for wider_low, wider_high in [(-20, 40), (-50, 100)]:
        if (
            part.inflation.max() > high
            or part.policy_rate.max() > high
            or part.real_rate.min() < low
        ):
            low, high = wider_low, wider_high
    return low, high


def add_interest_rates(fig, part, country):
    """The policy rate i and the real rate R = i - pi of one country (Fig. 9).

    Both are hidden until you click them in the legend ("legendonly").

    Arguments
        fig     : the figure to draw on
        part    : the rows of the country
        country : its name (the U.S. policy rate is the fed funds rate)
    """
    # the name of the rate: the fed funds rate, Bolivia's proxy, or the policy rate
    name = "Policy rate, i"
    if country == "United States":
        name = "Fed funds rate, i"
    elif country == "Bolivia":
        name = "Interbank rate, i (proxy)"
    # the policy rate: a blue line
    fig.add_trace(
        go.Scatter(
            x=part.date,
            y=part.policy_rate,
            visible="legendonly",
            line=dict(color=BLUE, width=2),
            name=name,
        )
    )
    # the real interest rate: a dotted green line
    fig.add_trace(
        go.Scatter(
            x=part.date,
            y=part.real_rate,
            name="Real interest rate, R = i − π",
            visible="legendonly",
            line=dict(color=GREEN, width=2, dash="dot"),
        )
    )
```

```python
# kind: drawing
# @title Drawing code: Fig. 9, inflation and interest rates of one country
def inflation_chart(country="United States"):
    """Inflation, the policy rate i and the real rate R = i - pi of one country.

    Draws Fig. 9 (inspired by Fig. 12.9 in Jones): inflation as a filled area, the two
    interest rates in the legend, and for the United States the recessions shaded.

    Arguments
        country : the country to draw
    Returns
        a Plotly figure
    """
    # Step 1: the country's rows, its year of highest inflation, and the axis
    part = world[world.country == country]
    worst = part.loc[part.inflation.idxmax()]
    low, high = inflation_axis(part)
    # Step 2: the title, with a note when a line still leaves the chart
    title = f"{country}: inflation peaked at {worst.inflation:.1f}% in {worst.year}"
    if country == "United States":
        title = (
            f"Inflation peaked at {worst.inflation:.1f}% in {worst.year} "
            "and tends to fall after shaded recessions"
        )
    if (
        part.inflation.max() > high
        or part.policy_rate.max() > high
        or part.real_rate.min() < low
    ):
        title += " (off the chart)"
    # Step 3: inflation as a filled area (`px.area`), then the two interest rates
    fig = px.area(
        part,
        x="date",
        y="inflation",
        labels={"date": "Year", "inflation": "Percent"},
        title=title,
    )
    fig.update_traces(name="Inflation (CPI)", showlegend=True, line_color=TEAL)
    add_interest_rates(fig, part, country)
    # Step 4: a line at zero, the U.S. recessions, and fixed axes
    fig.add_hline(y=0, line_dash="dash", line_color="black", line_width=1)
    if country == "United States":
        shade_recessions(fig, "1960-01-01")
    fig.update_layout(
        xaxis_range=["1959-01-01", "2026-12-31"],
        yaxis_range=[low, high],
        legend=dict(x=0.99, y=0.98, xanchor="right", yanchor="top"),
    )
    return fig
```

```python
# kind: widget
# Fig. 9 with a menu (`Dropdown`) for the country
interact(
    inflation_chart,
    country=Dropdown(options=sorted(world.country.unique()),
                     value="United States", description="country", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 9 with a menu for the country
# one picture of Fig. 9 per country with a policy rate, and Bolivia with its proxy;
# the menu shows one at a time
menu_figure(
    inflation_chart,
    "country",
    sorted(list(annual_rates.country.unique()) + ["Bolivia"]),
    "United States",
)
```

```python
# kind: model
# Your turn: try it here

```

## Using the short-run model: disinflation and the Great Inflation

### Fig. 10: Tightening monetary policy

```python
# kind: drawing
# @title Drawing code: Fig. 10, tightening monetary policy
def tightening(i_new=16.0, pi=10.0):
    """The IS/MP diagram after a rise in the nominal rate, with sticky inflation.

    Draws Fig. 10 (adapted from Fig. 12.10 in Jones): a higher nominal rate i' raises
    the real rate R' = i' - pi, and output falls along the IS curve.

    Arguments
        i_new : the new nominal interest rate, i', in percent
        pi    : sticky inflation, in percent
    Returns
        a Plotly figure
    """
    # Step 1: the Fisher equation (1) turns i' into the real rate R'
    R_new = real_rate(i_new, pi)
    # Step 2: the diagram of Fig. 3 at R', with a title that adds the Fisher step
    fig = ismp_experiment(R_new=R_new)
    fig.update_layout(
        title=(
            f"i′ = {i_new:.1f}% and sticky π = {pi:.1f}%  →  "
            f"R′ = {R_new:.1f}%  →  Ỹ = {is_curve(R_new):+.1f}%"
        )
    )
    return fig
```

```python
# kind: widget
# Fig. 10 with sliders for the new nominal rate and sticky inflation
interact(
    tightening,
    i_new=FloatSlider(value=16.0, min=13.0, max=17.5, step=0.5,
                      description="new nominal interest rate i′ (%)", style=WIDE),
    pi=FloatSlider(value=10.0, min=9.0, max=11.0, step=0.5,
                   description="sticky inflation π (%)", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 10 with a precomputed slider for the nominal rate
# one picture of Fig. 10 per value of i'
slider_figure(
    tightening,
    "i_new",
    [15.0, 15.5, 16.0, 16.5, 17.0, 17.5],     # the values of i'
    start=16.0,
    label="new nominal interest rate i′ (%)",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 11: A recession and falling inflation

```python
# kind: widget
# Fig. 11 with sliders: the function of Fig. 7, with output 2 percent below potential
interact(
    pc_experiment,
    Y_new=FloatSlider(value=-2.0, min=-4.0, max=4.0, step=0.5,
                      description="output in the recession Ỹ′ (%)", style=WIDE),
    o_new=FloatSlider(value=0.0, min=-2.0, max=2.0, step=0.5,
                      description="price shock ō", style=WIDE),
    nu=FloatSlider(value=0.5, min=0.25, max=1.0, step=0.05,
                   description="slope ν̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 11 with a precomputed slider for output in the recession
# one picture of Fig. 11 per value of Y~'
slider_figure(
    pc_experiment,
    "Y_new",
    [-4.0, -3.0, -2.0, -1.0, 0.0],     # the values of Y~'
    start=-2.0,
    label="output in the recession Ỹ′ (%)",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 12: The disinflation over time

```python
# kind: model
def volcker_paths(Y_rec, t_star, nu):
    """The Volcker policy year by year: the paths of R, Y~ and inflation (Fig. 12).

    The MP curve sets R_t: the rate of equation (3) that gives Y~ = Y_rec from year 0
    to t* - 1, and r-bar otherwise. Then simulate applies the IS curve and the
    Phillips curve, equation (4) with o-bar = 0, one year at a time.

    Arguments
        Y_rec  : output in the recession, Y~, in percent
        t_star : the year in which the Fed returns R to r-bar, t*
        nu     : the slope of the Phillips curve, nu-bar
    Returns
        years   : the years -2 to 9
        R_path  : the real interest rate of each year, in percent
        Y_path  : short-run output of each year, in percent
        pi_path : inflation of each year, in percent (10 percent before year 0)
    """
    # Step 1: `np.arange(-2, 10)` is the years -2, -1, ..., 9
    years = np.arange(-2, 10)
    # Step 2: `np.where(condition, a, b)` gives a where the condition is true and b
    # elsewhere: here a high rate from year 0 to t* - 1, and r-bar otherwise.
    # `&` means "and"
    R_path = np.where((years >= 0) & (years < t_star), rate_for_output(Y_rec), R_BAR)
    # Step 3: the IS curve and the Phillips curve, year by year, from 10 percent
    Y_path, pi_path = simulate(R_path, pi_start=10.0, nu=nu)
    return years, R_path, Y_path, pi_path
```

```python
# kind: drawing
# @title Drawing code: Fig. 12, the axes of the three panels
def volcker_axes(t_star, pi_min):
    """The axes of the three panels of Fig. 12.

    Arguments
        t_star : the year in which the Fed returns R to r-bar, t* (marked on the axis)
        pi_min : the lowest inflation rate of the path, in percent
    Returns
        time_axis : the settings of the time axis, with years 0 and t* marked
        axes      : the settings of the three vertical axes, panels (a) to (c)
    """
    # the time axis marks year 0 and year t*
    time_axis = dict(
        title="Year",
        tickvals=[0, t_star],
        ticktext=["0", "t*"],
        range=[-2.5, 9.5],
    )
    # `pi_path.min()` is the smallest number in the array: if a long, deep recession
    # pushes inflation below zero (deflation), the inflation axis extends below zero
    axes = [
        dict(title="Real interest rate, R (%)", range=[2.5, 7.5]),
        dict(title="Short-run output, Ỹ (%)", range=[-4.5, 1.5]),
        dict(title="Inflation, π (%)", range=[min(0.0, pi_min - 1.0), 11.5]),
    ]
    return time_axis, axes
```

```python
# kind: drawing
# @title Drawing code: Fig. 12, the disinflation over time
def disinflation(Y_rec=-2.0, t_star=5, nu=NU):
    """Three panels over time: the real interest rate, output and inflation.

    Draws Fig. 12 (adapted from Fig. 12.12 in Jones): the Fed holds R high from year 0
    to t*, output is Y_rec, and inflation falls from 10 percent.

    Arguments
        Y_rec  : output in the recession, Y~, in percent
        t_star : the year in which the Fed returns R to r-bar, t*
        nu     : the slope of the Phillips curve, nu-bar
    Returns
        a Plotly figure
    """
    # Step 1: the paths (volcker_paths)
    years, R_path, Y_path, pi_path = volcker_paths(Y_rec, t_star, nu)
    # Step 2: three panels side by side
    fig = make_subplots(
        rows=1,
        cols=3,
        horizontal_spacing=0.09,
        subplot_titles=(
            "(a) R held high until t*",
            "(b) Output below potential",
            "(c) Inflation steps down",
        ),
    )
    # Step 3: what each panel draws. `line_shape="hv"` draws steps: a flat line,
    # then a jump
    paths = [R_path, Y_path, pi_path]
    colors, shapes = [BLUE, TEAL, GREEN], ["hv", "hv", "linear"]
    time_axis, axes = volcker_axes(t_star, pi_path.min())
    # Step 4: one path per panel, with years 0 and t* marked on the time axis
    for k in range(3):
        fig.add_trace(
            go.Scatter(
                x=years,
                y=paths[k],
                mode="lines+markers",
                showlegend=False,
                line_shape=shapes[k],
                line=dict(color=colors[k], width=4),
                marker=dict(color="black", size=9),
            ),
            row=1,
            col=k + 1,
        )
        set_axes(fig, time_axis, axes[k], 1, k + 1)
    # Step 5: the title reports the fall in inflation and the output lost
    fig.update_layout(
        title=(
            f"π: 10.0% → {pi_path[-1]:.1f}% with Ỹ = {Y_rec:+.1f}% "
            f"until t* = {t_star};  output lost: {-Y_path.sum():.1f} %-years"
        )
    )
    return fig
```

```python
# kind: widget
# Fig. 12 with a button. `interact_manual` adds a button, so nothing happens until
# you press it; `IntSlider` is a slider for whole numbers
run_volcker = interact_manual.options(manual_name="Run the Volcker policy")
run_volcker(
    disinflation,
    Y_rec=FloatSlider(value=-2.0, min=-4.0, max=-0.5, step=0.5,
                      description="output in the recession (%)", style=WIDE),
    t_star=IntSlider(value=5, min=1, max=9, step=1,
                     description="years of tight policy t*", style=WIDE),
    nu=FloatSlider(value=0.5, min=0.25, max=1.0, step=0.05,
                   description="slope ν̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 12 with a precomputed slider for years of tight policy
# one picture of Fig. 12 per value of t*
slider_figure(
    disinflation,
    "t_star",
    [1, 2, 3, 4, 5, 6, 7, 8],     # the values of t*
    start=5,
    label="years of tight policy t*",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 13: Mistaking a slowdown in potential for a recession

```python
# kind: model
def output_paths(g_old=3.5, g_new=2.5, gap_max=4.0):
    """Believed potential, true potential and actual output, 1965-1985 (Fig. 13).

    An index with 1973 = 100. Potential grows at g_old percent a year, and after 1973 at
    g_new; policymakers still believe in g_old. The stimulus pushes actual output,
    gradually, gap_max percent above true potential.

    Arguments
        g_old   : potential growth before 1973, in percent a year
        g_new   : true potential growth after 1973, in percent a year
        gap_max : how far the stimulus finally pushes output above true potential
    Returns
        years    : the years 1965 to 1985
        believed : potential output as policymakers believe it
        true     : true potential output
        actual   : actual output
    """
    # Step 1: the years, and the years before and after 1973. `np.minimum(x, 0)`
    # keeps the negative values of x and sets the others to 0, and
    # `np.maximum(x, 0)` does the opposite
    years = np.arange(1965, 1986)
    before, after = np.minimum(years - 1973, 0), np.maximum(years - 1973, 0)
    # Step 2: `np.exp` is the exponential function: an index growing at g percent a
    # year is 100 exp(g (t - 1973) / 100)
    believed = 100 * np.exp(g_old * (years - 1973) / 100)
    true = 100 * np.exp((g_old * before + g_new * after) / 100)
    # Step 3: the stimulus pushes output above true potential, more each year
    gap_true = gap_max * (1 - np.exp(-after / 4))
    actual = true * (1 + gap_true / 100)
    return years, believed, true, actual
```

```python
# kind: model
def slowdown_gaps(g_old, g_new, gap_max):
    """The perceived and the true output gap, and the rise in inflation (Fig. 13).

    Perceived Y~ = 100 (actual / believed potential - 1), true Y~ = 100 (actual / true
    potential - 1); the Phillips curve, equation (5), adds nu Y~ to inflation each year.

    Arguments
        g_old, g_new, gap_max : as in output_paths
    Returns
        years, believed, true, actual : the paths of output_paths
        perceived_gap, true_gap       : the two output gaps of each year, in percent
        dpi : the rise in inflation from 1974 to 1980, in percentage points
    """
    # Step 1: the three paths of output
    years, believed, true, actual = output_paths(g_old, g_new, gap_max)
    # Step 2: the output gap that policymakers saw, and the true one
    perceived_gap, true_gap = 100 * (actual / believed - 1), 100 * (actual / true - 1)
    # Step 3: the Phillips curve in each year from 1974 to 1980, added up
    dpi = phillips(true_gap[(years > 1973) & (years <= 1980)]).sum()
    return years, believed, true, actual, perceived_gap, true_gap, dpi
```

```python
# kind: drawing
# @title Drawing code: Fig. 13, the three paths of output
def add_slowdown_paths(fig, years, believed, true, actual, g_old, g_new):
    """The three paths of Fig. 13: believed potential, actual output, true potential.

    Arguments
        fig                    : the figure to draw on
        years                  : the years 1965 to 1985
        believed, true, actual : the three paths of output_paths
        g_old, g_new           : potential growth before and after 1973, for the legend
    """
    # believed potential: dashed green, at the old growth rate
    fig.add_trace(
        go.Scatter(
            x=years,
            y=believed,
            name=f"Believed potential ({g_old:g}% a year)",
            line=dict(color=GREEN, width=4, dash="dash"),
        )
    )
    # actual output: solid teal
    fig.add_trace(
        go.Scatter(
            x=years,
            y=actual,
            name="Actual output (with the stimulus)",
            line=dict(color=TEAL, width=4),
        )
    )
    # true potential: dashed blue, slower after 1973
    fig.add_trace(
        go.Scatter(
            x=years,
            y=true,
            name=f"True potential ({g_new:g}% a year after 1973)",
            line=dict(color=BLUE, width=4, dash="dash"),
        )
    )
```

```python
# kind: drawing
# @title Drawing code: Fig. 13, the brackets of the two gaps
def add_gap_brackets(fig, believed, true, actual):
    """A bracket and a label at the right end for each of the two gaps (Fig. 13).

    Arguments
        fig                    : the figure to draw on
        believed, true, actual : the three paths of output_paths
    """
    # the gap seen by policymakers, and the true one, in 1985
    gaps = [
        (actual[-1], believed[-1], "seen as Ỹ < 0"),
        (true[-1], actual[-1], "true Ỹ > 0"),
    ]
    for low, high, text in gaps:
        # `continue` skips the rest of the loop for a gap that is not there: no
        # bracket, and no false label
        if high - low < 4:
            continue
        # the bracket: a black line from low to high, just right of 1985
        fig.add_trace(
            go.Scatter(
                x=[1985.4, 1985.4],
                y=[low, high],
                mode="lines",
                showlegend=False,
                line=dict(color="black", width=2),
            )
        )
        # its label, halfway up
        fig.add_annotation(
            x=1985.6,
            y=(low + high) / 2,
            text=text,
            showarrow=False,
            xanchor="left",
            font=dict(size=13),
        )
```

```python
# kind: drawing
# @title Drawing code: Fig. 13, mistaking a slowdown in potential for a recession
def slowdown(g_old=3.5, g_new=2.5, gap_max=4.0):
    """Believed potential, true potential and actual output, with the two gaps.

    Draws Fig. 13 (adapted from Fig. 12.13 in Jones), with readouts of the perceived
    and the true output gap in 1980 and of the rise in inflation since 1973.

    Arguments
        g_old   : potential growth before 1973, in percent a year
        g_new   : true potential growth after 1973, in percent a year
        gap_max : how far the stimulus finally pushes output above true potential
    Returns
        a Plotly figure
    """
    # Step 1: the numbers (slowdown_gaps)
    years, believed, true, actual, perceived_gap, true_gap, dpi = slowdown_gaps(
        g_old, g_new, gap_max
    )
    # Step 2: the three paths, and the brackets of the gaps
    fig = go.Figure()
    add_slowdown_paths(fig, years, believed, true, actual, g_old, g_new)
    add_gap_brackets(fig, believed, true, actual)
    # Step 3: a dotted line at 1973, and the title reports 1980
    # the position of 1980 in the arrays
    k = 1980 - 1965
    fig.add_vline(x=1973, line_dash="dot", line_color=GRAY)
    fig.update_layout(
        title=(
            f"1980: perceived Ỹ = {perceived_gap[k]:+.1f}%, "
            f"true Ỹ = {true_gap[k]:+.1f}%; inflation +{dpi:.1f} points since 1973"
        ),
        xaxis=dict(
            title="Year",
            range=[1964, 1990],
            tickvals=[1965, 1970, 1973, 1980, 1985],
        ),
        yaxis=dict(title="Output (index, 1973 = 100)", range=[60, 190]),
        legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top"),
    )
    return fig
```

```python
# kind: widget
# Fig. 13 with sliders for potential growth before and after 1973 and the stimulus
interact(
    slowdown,
    g_old=FloatSlider(value=3.5, min=2.0, max=5.0, step=0.25,
                      description="potential growth before 1973 (%)", style=WIDE),
    g_new=FloatSlider(value=2.5, min=1.0, max=4.0, step=0.25,
                      description="true potential growth after 1973 (%)", style=WIDE),
    gap_max=FloatSlider(value=4.0, min=0.0, max=6.0, step=0.5,
                        description="stimulus: long-run true gap (%)", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 13 with a precomputed slider for true potential growth
# one picture of Fig. 13 per growth rate of true potential after 1973
slider_figure(
    slowdown,
    "g_new",
    [1.5, 2.0, 2.5, 3.0, 3.5],     # the growth rates, in percent
    start=2.5,
    label="true potential growth after 1973 (%)",
)
```

```python
# kind: model
# The chain in numbers for three nominal rates, with inflation stuck at 10 percent.
# `rows.append([...])` adds one row of four numbers to the list `rows`
rows = []
for i in [15.0, 16.0, 17.0]:
    R = real_rate(i, 10.0)                  # MP curve, equation (1)
    Y = is_curve(R)                         # IS curve, equation (2)
    rows.append([i, R, Y, phillips(Y)])     # Phillips curve, equation (5)
# a table with one row per nominal rate
pd.DataFrame(
    rows,
    columns=[
        "nominal rate i (%)",
        "real rate R (%)",
        "output Y~ (%)",
        "change in inflation (points)",
    ],
)
```

```python
# kind: model
# Your turn: try it here

```

## The Covid-19 recession

### Fig. 14: Real GDP in the United States

```python
# kind: model
# Load the data of Fig. 14: U.S. real GDP, one row per quarter
gdp = pd.read_csv(DATA_URL + "fig12-14.csv", parse_dates=["date"])
gdp.head()
```

```python
# kind: model
# Step 1: the quarters before Covid, 2015Q1 to 2019Q4
pre = gdp[gdp.date <= "2019-10-01"]
t = np.arange(len(gdp))                                 # quarters since 2015Q1
# Step 2: `np.polyfit(x, y, 1)` fits a straight line y = slope x + intercept by
# least squares, here to `np.log` of GDP before Covid: a constant growth rate
slope, intercept = np.polyfit(t[:len(pre)], np.log(pre.real_gdp), 1)
# Step 3: `np.exp` turns the line back into levels: the trend in every quarter,
# and the gap, in percent above (+) or below (-) the trend
gdp["trend"] = np.exp(intercept + slope * t)
gdp["gap"] = 100 * (gdp.real_gdp / gdp.trend - 1)
# Step 4: the fall in GDP from 2019Q4 to 2020Q2, in percent
fall = 100 * (
    gdp.real_gdp[gdp.date == "2020-04-01"].iloc[0]
    / gdp.real_gdp[gdp.date == "2019-10-01"].iloc[0]
    - 1
)
# Step 5: `np.exp(4 * slope)` turns quarterly log growth into annual growth
print(
    f"Pre-Covid trend growth: {100 * (np.exp(4 * slope) - 1):.2f}% a year;  "
    f"2019Q4 to 2020Q2: {fall:.2f}%"
)
gdp[gdp.date.dt.year.between(2020, 2022)].round(2)
```

```python
# kind: drawing
# @title Drawing code: Fig. 14, real GDP and its pre-Covid trend
# Step 1: `rename(columns={...})` gives the columns the readable names that the
# legend should show; a list of columns as `y=[...]` makes `px.line` draw one line
# per column
chart = gdp.rename(
    columns={"real_gdp": "Real GDP", "trend": "Pre-Covid trend (2015–2019)"}
)
fig = px.line(
    chart,
    x="date",
    y=["Real GDP", "Pre-Covid trend (2015–2019)"],
    markers=True,
    color_discrete_sequence=[BLUE, GRAY],
    labels={
        "date": "Year",
        "value": "Trillions of chained 2017 dollars",
        "variable": "Series",
    },
    title=(
        f"Real GDP fell {-fall:.1f}% in the Covid-19 recession "
        "and was back on trend by late 2021"
    ),
)
# Step 2: the trend dashed, with small dots; the recession shaded
fig.update_traces(
    line_dash="dash",
    marker_size=4,
    selector=dict(name="Pre-Covid trend (2015–2019)"),
)
shade_recessions(fig, "2015-01-01")
fig.update_layout(
    yaxis_range=[18, 25.5],
    legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top", title=None),
)
# Step 3: Bolivia, hidden until clicked in the legend: INE's real GDP, seasonally
# adjusted by the book, 2019Q4 = 100, on its own scale (a hidden second axis)
bolivia_gdp = bolivia[bolivia.series == "real_gdp_index"]
fig.add_trace(
    go.Scatter(
        x=bolivia_gdp.date,
        y=bolivia_gdp.value,
        name="Bolivia (real GDP, 2019Q4 = 100, own scale)",
        yaxis="y2",
        mode="lines+markers",
        marker_size=4,
        line=dict(color=BOLIVIA_RED, width=2),
    )
)
fig.update_layout(yaxis2=dict(overlaying="y", visible=False))
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# Step 1: the OECD's quarterly volume index of real GDP for 49 economies, and
# INE's real GDP for Bolivia, seasonally adjusted by the book
gdp_world = pd.read_csv(DATA_URL + "gdp_quarterly.csv", parse_dates=["date"])
# Step 2: rebase to 2019Q4 = 100. `base` is a Series with one value per country,
# the index in 2019Q4 (`.set_index("country")` labels the rows by country), and
# `gdp_world.country.map(base)` looks up that value for every row
base = gdp_world[gdp_world.date == "2019-10-01"].set_index("country").gdp_index
gdp_world["index_2019q4"] = 100 * gdp_world.gdp_index / gdp_world.country.map(base)
# Step 3: the U.S. rows of 2020
gdp_world[
    (gdp_world.country == "United States") & (gdp_world.date.dt.year == 2020)
].round(2)
```

```python
# kind: drawing
# @title Drawing code: Fig. 14, extended: real GDP of the chosen countries
# a fixed color for each country (`menu_colors`); Bolivia (INE's data, added by
# the book) is left out, so that the other countries keep their colors, and is red
oecd_names = sorted(set(gdp_world.country) - {"Bolivia"})
GDP_COLORS = menu_colors(oecd_names)
GDP_COLORS["Bolivia"] = BOLIVIA_RED


def gdp_index_chart(countries=("United States",)):
    """Real GDP of the chosen countries, 2019Q4 = 100.

    Draws Fig. 14, extended (inspired by Fig. 12.14 in Jones): one line per country and
    a dotted line at 100.

    Arguments
        countries : the chosen countries (a tuple of names)
    Returns
        a Plotly figure
    """
    # Step 1: the chosen countries, and a wider axis only when one of them needs it
    part = gdp_world[gdp_world.country.isin(countries)]
    low, high = 80, 120
    for wider_low, wider_high in [(70, 130), (60, 160)]:
        if part.index_2019q4.min() < low or part.index_2019q4.max() > high:
            low, high = wider_low, wider_high
    # Step 2: the title; for one country, it reports the fall in 2020
    title = "Real GDP since the end of 2019 (2019Q4 = 100)"
    if len(countries) == 1 and len(part) > 0:
        fall = 100 - part.index_2019q4[part.date.dt.year == 2020].min()
        title = f"{countries[0]}: real GDP fell {fall:.1f}% in 2020 (2019Q4 = 100)"
    title += missing_or_off(part, "index_2019q4", countries, low, high)
    # Step 3: one line per country, in its fixed color
    fig = px.line(
        part,
        x="date",
        y="index_2019q4",
        color="country",
        color_discrete_map=GDP_COLORS,
        markers=True,
        labels={
            "date": "Year",
            "index_2019q4": "Real GDP, 2019Q4 = 100",
            "country": "Country",
        },
        title=title,
    )
    # Step 4: small dots, a dotted line at 100, and fixed axes
    fig.update_traces(marker_size=4)
    fig.add_hline(y=100, line_dash="dot", line_color=GRAY)
    fig.update_layout(
        xaxis_range=["2014-10-01", "2026-10-01"],
        yaxis_range=[low, high],
        legend_title_text="",
    )
    return fig
```

```python
# kind: widget
# Fig. 14, extended, with a list of countries: hold Ctrl (Cmd on a Mac) to pick several
interact(
    gdp_index_chart,
    countries=SelectMultiple(options=sorted(gdp_world.country.unique()),
                             value=["United States"], rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: real GDP of 49 economies, with buttons for groups of countries
# Step 1: every country in one figure, with the U.S. title; the y-axis adapts to the
# countries shown
fig = gdp_index_chart(countries=sorted(gdp_world.country.unique()))
fig.update_layout(
    title=gdp_index_chart().layout.title.text,
    yaxis_range=None,
    yaxis_autorange=True,
)
# Step 2: the buttons for groups of countries (the United States always drawn)
group_menu(fig, ["United States"])
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 15: Consumer price index inflation in the United States

```python
# kind: model
# Load the data of Fig. 15: U.S. CPI inflation, one row per month
cpi = pd.read_csv(DATA_URL + "fig12-15.csv", parse_dates=["date"])
cpi.head()
```

```python
# kind: model
# The rows with a missing value: `.isna()` is true where a value is missing, and
# `.any(axis=1)` is true for rows with at least one missing value
cpi[cpi.isna().any(axis=1)]
```

```python
# kind: model
# Step 1: all-items and core inflation of 64 economies, and Bolivia's all-items rate
cpi_world = pd.read_csv(DATA_URL + "cpi_monthly.csv", parse_dates=["date"])
# Step 2: the months with core data in each country (`.count()` skips missing
# values), the eight countries with the fewest first
cpi_world.groupby("country").inflation_core.count().sort_values().head(8)
```

```python
# kind: drawing
# @title Drawing code: Fig. 15, the title: the dip of 2020 and the peak after it
def cpi_title(part):
    """The title of Fig. 15: the low point of inflation in 2020, and the peak after it.

    Arguments
        part : the rows of one country, with the column "All items"
    Returns
        the title text
    """
    # Step 1: `.set_index("date")["All items"]` makes a Series labelled by date, so
    # `.idxmin()` and `.idxmax()` return dates
    title = "No all-items CPI data for this country"
    every = part.set_index("date")["All items"].dropna()
    if not every.empty:
        # Step 2: the dip of 2020, and the highest value after it.
        # `f"{day:%B %Y}"` writes a date as month and year, and
        # `round(x, 1) + 0.0` turns a rounded -0.0 into 0.0
        dip = every[every.index.year == 2020]
        later = every[every.index > dip.idxmin()]
        title = (
            f"CPI inflation fell to {round(dip.min(), 1) + 0.0:.1f}% "
            f"in {dip.idxmin():%B %Y}"
        )
        if not later.empty:
            title += f", then rose to {later.max():.1f}% in {later.idxmax():%B %Y}"
    return title
```

```python
# kind: drawing
# @title Drawing code: Fig. 15, CPI inflation of one country
def cpi_chart(country="United States"):
    """12-month CPI inflation, all items and core, of one country since January 2020.

    Draws Fig. 15 (inspired by Fig. 12.15 in Jones).

    Arguments
        country : the country to draw
    Returns
        a Plotly figure
    """
    # Step 1: the country's rows, with readable column names for the legend
    part = cpi_world[cpi_world.country == country].rename(
        columns={
            "inflation_all": "All items",
            "inflation_core": "Core (less food and energy)",
        }
    )
    values = part[["All items", "Core (less food and energy)"]]
    # Step 2: the loop keeps the first range that holds every value of the country
    for low, high in [(0, 10), (-4, 12), (-5, 30), (-10, 100), (-20, 300)]:
        if values.min().min() >= low and values.max().max() <= high:
            break
    # Step 3: the two lines, and a dotted line at 2 percent
    fig = px.line(
        part,
        x="date",
        y=["All items", "Core (less food and energy)"],
        title=cpi_title(part),
        labels={
            "date": "Year",
            "value": "Percent change over 12 months",
            "variable": "CPI",
        },
    )
    fig.update_traces(line_width=3)
    fig.add_hline(
        y=2,
        line_dash="dot",
        line_color=GRAY,
        annotation_text="2 percent",
        annotation_position="bottom right",
    )
    # Step 4: the U.S. recession shaded, and fixed axes
    if country == "United States":
        shade_recessions(fig, "2020-01-01")
    fig.update_layout(
        xaxis_range=["2019-12-01", "2026-10-31"],
        yaxis_range=[low, high],
        legend_title_text=country,
        legend=dict(x=0.99, y=0.98, xanchor="right", yanchor="top"),
    )
    # Bolivia's 2025 peak sits top right, so its legend goes top left
    if country == "Bolivia":
        fig.update_layout(legend=dict(x=0.01, xanchor="left"))
    return fig
```

```python
# kind: widget
# Fig. 15 with a menu (`Dropdown`) for the country
interact(
    cpi_chart,
    country=Dropdown(options=sorted(cpi_world.country.unique()),
                     value="United States", description="country", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 15 with a menu for the country
# one picture of Fig. 15 per country; the menu shows one at a time
menu_figure(
    cpi_chart,
    "country",
    sorted(cpi_world.country.unique()),
    "United States",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 16: U.S. federal government spending as a share of GDP

```python
# kind: model
# Load the data of Fig. 16: federal outlays in percent of GDP, one row per fiscal year
outlays = pd.read_csv(DATA_URL + "fig12-16.csv", parse_dates=["date"])
outlays.tail(8)
```

```python
# kind: drawing
# @title Drawing code: Fig. 16, federal spending as a share of GDP
# Step 1: one line, with a dot for each fiscal year
fig = px.line(
    outlays,
    x="date",
    y="outlays_gdp_pct",
    markers=True,
    labels={"date": "Fiscal year", "outlays_gdp_pct": "Percent of GDP"},
    title="Federal spending jumped from 20.7% of GDP in FY2019 to 30.5% in FY2020",
)
# Step 2: a thick blue line, the recessions shaded, and a fixed vertical axis
fig.update_traces(line_color=BLUE, line_width=3, marker_size=9)
shade_recessions(fig, "2007-01-01")
fig.update_layout(yaxis_range=[16, 32])
# Step 3: Bolivia, hidden until clicked in the legend: general government
# spending (all levels, calendar years), in percent of GDP like the U.S. line,
# so it shares the axis (2014-2016 and 2020 go above 32 percent, off the chart)
bolivia_spending = bolivia[bolivia.series == "gov_spending"]
fig.add_trace(
    go.Scatter(
        x=bolivia_spending.date,
        y=bolivia_spending.value,
        name="Bolivia (general government, % of GDP)",
        mode="lines+markers",
        line=dict(color=BOLIVIA_RED, width=2),
    )
)
# the legend sits inside the plot, in the empty bottom-right corner, with a
# transparent background, so the plot keeps its width
fig.update_layout(
    legend=dict(
        x=0.99,
        y=0.02,
        xanchor="right",
        yanchor="bottom",
        bgcolor="rgba(0,0,0,0)",
    ),
)
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# General government spending of 194 economies, in percent of GDP, one row per year
spending = pd.read_csv(DATA_URL + "government_spending.csv")
# three countries in 2020
spending[
    spending.country.isin(["United States", "France", "China"])
    & (spending.year == 2020)
]
```

```python
# kind: drawing
# @title Drawing code: Fig. 16, extended: government spending of the chosen countries
# a fixed color for each country (`menu_colors`)
SPENDING_COLORS = menu_colors(sorted(spending.country.unique()))


def spending_chart(countries=("United States",)):
    """General government spending, percent of GDP, in the chosen countries.

    Draws Fig. 16, extended (inspired by Fig. 12.16 in Jones): one line per country,
    since 2007.

    Arguments
        countries : the chosen countries (a tuple of names)
    Returns
        a Plotly figure
    """
    # Step 1: the chosen countries from 2007; a few small islands spend more than
    # their GDP, so the axis is twice as high only when one of them is chosen
    part = spending[spending.country.isin(countries) & (spending.year >= 2007)]
    high = 70
    if part.spending_gdp.max() > high:
        high = 140
    # Step 2: the title; for one country, spending in 2019 and in 2020.
    # `part.set_index("year").spending_gdp` labels the values by year, so
    # `.get(2019)` picks the value of 2019, or gives `None` when the year is missing
    title = "General government spending, percent of GDP"
    by_year = part.set_index("year").spending_gdp
    if (
        len(countries) == 1
        and by_year.get(2019) is not None
        and by_year.get(2020) is not None
    ):
        title = (
            f"{countries[0]}: spending went from {by_year[2019]:.1f}% of GDP "
            f"in 2019 to {by_year[2020]:.1f}% in 2020"
        )
    title += missing_or_off(part, "spending_gdp", countries, 0, high)
    # Step 3: one line per country, in its fixed color
    fig = px.line(
        part,
        x="year",
        y="spending_gdp",
        color="country",
        color_discrete_map=SPENDING_COLORS,
        markers=True,
        labels={"year": "Year", "spending_gdp": "Percent of GDP", "country": "Country"},
        title=title,
    )
    # Step 4: thick lines, and fixed axes
    fig.update_traces(line_width=3, marker_size=7)
    fig.update_layout(
        xaxis_range=[2006.5, 2025.5],
        yaxis_range=[0, high],
        legend_title_text="",
    )
    return fig
```

```python
# kind: widget
# Fig. 16, extended, with a list of countries: hold Ctrl (Cmd on a Mac) to pick several
interact(
    spending_chart,
    countries=SelectMultiple(options=sorted(spending.country.unique()),
                             value=["United States"], rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: government spending in 194 economies, with group buttons
# Step 1: every country in one figure, with the U.S. title; the y-axis adapts to the
# countries shown
fig = spending_chart(countries=sorted(spending.country.unique()))
fig.update_layout(
    title=spending_chart().layout.title.text,
    yaxis_range=None,
    yaxis_autorange=True,
)
# Step 2: the buttons for groups of countries (the United States always drawn)
group_menu(fig, ["United States"])
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 17: Income and consumption

```python
# kind: model
# Load the data of Fig. 17: U.S. real disposable income and consumption, by month
income = pd.read_csv(DATA_URL + "fig12-17.csv", parse_dates=["date"])
income.head()
```

```python
# kind: model
# The three largest monthly jumps in income: `.diff()` gives the change from the
# previous row, and `.nlargest(3)` keeps the three largest values
jumps = income.set_index("date").real_disp_income.diff().nlargest(3)
jumps.round(2)
```

```python
# kind: model
# Income in the three payment months: the points that we mark on the chart
paid = income.set_index("date").loc[
    pd.to_datetime(["2020-04-01", "2021-01-01", "2021-03-01"])
]
```

```python
# kind: drawing
# @title Drawing code: Fig. 17, income, consumption and the three payments
# Step 1: readable column names for the legend, then one line per series
chart = income.rename(
    columns={"real_disp_income": "Disposable income", "real_consumption": "Consumption"}
)
fig = px.line(
    chart,
    x="date",
    y=["Disposable income", "Consumption"],
    color_discrete_sequence=[BLUE, TEAL],
    labels={
        "date": "Year",
        "value": "Trillions of chained 2017 dollars",
        "variable": "Series",
    },
    title=(
        "Income spiked with each government payment; "
        "consumption fell 17% in April 2020"
    ),
)
fig.update_traces(line_width=3)
# Step 2: a black dot on income in each payment month, with the amount paid
fig.add_trace(
    go.Scatter(
        x=paid.index,
        y=paid.real_disp_income,
        name="Payments (dollars per person)",
        mode="markers+text",
        text=["1,200", "600", "1,400"],
        textposition=["top center", "top left", "top center"],
        marker=dict(color="black", size=10),
    )
)
# Step 3: the recession shaded, a fixed vertical axis, the legend at the top left
shade_recessions(fig, "2017-01-01")
fig.update_layout(
    yaxis_range=[11, 22],
    legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top", title=None),
)
fig.show()
```

```python
# kind: model
# Step 1: real household income and consumption per person, about 40 countries
households = pd.read_csv(DATA_URL + "household_quarterly.csv", parse_dates=["date"])
# Step 2: rebase both series to 2019Q4 = 100, one column at a time
for column in ["income_pc", "consumption_pc"]:
    base = households[households.date == "2019-10-01"].set_index("country")[column]
    households[column] = 100 * households[column] / households.country.map(base)
households[households.country == "United States"].tail(3).round(1)
```

```python
# kind: drawing
# @title Drawing code: Fig. 17, extended: the title, 2021Q1 against 2019Q4
def household_title(part, country):
    """The title of the household chart: the change from 2019Q4 to 2021Q1.

    Arguments
        part    : the rows of one country, with the readable column names
        country : the country's name
    Returns
        the title text
    """
    # Step 1: each index in 2021Q1 minus 100: the percent change since 2019Q4.
    # `.get(day, np.nan)` picks the value of one date, or `np.nan` (a missing
    # number) when the country has no data for it
    by_date = part.set_index("date")
    day = pd.Timestamp("2021-01-01")
    income = round(by_date["Disposable income per person"].get(day, np.nan) - 100, 1)
    spent = round(by_date["Consumption per person"].get(day, np.nan) - 100, 1)
    # Step 2: the title; `round(x, 1) + 0.0` turns a rounded -0.0 into 0.0, and
    # `np.isnan` is true when there are no income data
    title = (
        f"{country}, 2021Q1 vs 2019Q4: real income per person {income + 0.0:+.1f}%, "
        f"consumption {spent + 0.0:+.1f}%"
    )
    if np.isnan(income):
        title = (
            f"{country}, 2021Q1 vs 2019Q4: consumption per person "
            f"{spent + 0.0:+.1f}% (no income data)"
        )
    return title
```

```python
# kind: drawing
# @title Drawing code: Fig. 17, extended: household income and consumption per person
def household_chart(country="United States"):
    """Real household income and consumption per person of one country, 2019Q4 = 100.

    Draws Fig. 17, extended (inspired by Fig. 12.17 in Jones), with a dotted line at
    100, the level before the pandemic.

    Arguments
        country : the country to draw
    Returns
        a Plotly figure
    """
    # Step 1: the country's rows, with readable column names for the legend
    part = households[households.country == country].rename(
        columns={
            "income_pc": "Disposable income per person",
            "consumption_pc": "Consumption per person",
        }
    )
    values = part[["Disposable income per person", "Consumption per person"]]
    # Step 2: the loop keeps the first range that holds every value of the country
    for low, high in [(80, 120), (70, 130), (60, 170)]:
        if values.min().min() >= low and values.max().max() <= high:
            break
    # Step 3: the two lines, with the title of household_title, and a line at 100
    fig = px.line(
        part,
        x="date",
        y=list(values.columns),
        markers=True,
        color_discrete_sequence=[BLUE, TEAL],
        title=household_title(part, country),
        labels={"date": "Year", "value": "Index, 2019Q4 = 100", "variable": "Series"},
    )
    fig.add_hline(y=100, line_dash="dot", line_color=GRAY)
    # Step 4: fixed axes; the legend at the top left, titled with the country
    fig.update_layout(
        xaxis_range=["2016-10-01", "2026-04-01"],
        yaxis_range=[low, high],
        legend_title_text=country,
        legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top"),
    )
    return fig
```

```python
# kind: widget
# Fig. 17, extended, with a menu (`Dropdown`) for the country
interact(
    household_chart,
    country=Dropdown(options=sorted(households.country.unique()),
                     value="United States", description="country", style=WIDE),
);
```

```python
# kind: website
# @title Website version: household income and consumption, with a country menu
# one picture per country; the menu shows one at a time
menu_figure(
    household_chart,
    "country",
    sorted(households.country.unique()),
    "United States",
)
```

```python
# kind: model
# Your turn: try it here

```

## How central banks control the nominal interest rate

### Fig. 18: How the central bank sets the nominal interest rate

```python
# kind: drawing
# @title Drawing code: Figs. 18 and 19, the money market
def money_experiment(M_new=M_BAR, m0_new=M0):
    """The money market: supply and demand set i; a change moves i* to i**.

    Draws Figs. 18 and 19 (adapted from Figs. 12.18 and 12.19 in Jones). Money demand
    is M = m0 - i; a curve that moves leaves a dashed gray copy.

    Arguments
        M_new  : the money supply, set by the central bank
        m0_new : money demanded at a zero interest rate, m0
    Returns
        a Plotly figure
    """
    # Step 1: the rate before and after the change, equation (12)
    i_star, i_new = market_rate(M_BAR), market_rate(M_new, m0_new)
    # Step 2: the demand curve. `"Mᵈ′" if m0_new != M0 else "Mᵈ"` is a one-line
    # `if`: it gives the first text when the condition is true, the second otherwise
    fig = go.Figure()
    if m0_new != M0:
        add_demand(fig, "Mᵈ", GRAY, M0, "dash")
    add_demand(fig, "Mᵈ′" if m0_new != M0 else "Mᵈ", BLUE, m0_new)
    # Step 3: the vertical supply line; when it moves, the old one stays, dashed
    if M_new != M_BAR:
        add_line(fig, [M_BAR, M_BAR], [0.5, 9.5], "Mˢ", GRAY, "dash")
        add_arrow(fig, M_BAR, 1.0, M_new, 1.0)      # the change in the money supply
    add_line(fig, [M_new, M_new], [0.5, 9.5], "Mˢ′" if M_new != M_BAR else "Mˢ", TEAL)
    # Step 4: i*, labeled clear of a higher demand curve ...
    where = "bottom left" if m0_new > M0 else "top right"
    add_point(fig, M_BAR, i_star, "i*", 0, 0, where=where)
    if i_new != i_star:
        # ... and i**, clear of the old, higher one
        where = "bottom left" if m0_new < M0 else "top right"
        add_point(fig, M_new, i_new, "i**", 0, 0, where=where)
        add_arrow(fig, 0.5, i_star, 0.5, i_new)     # the change in the interest rate
    # Step 5: fixed axes, and the title
    set_axes(fig, X_MONEY, Y_NOMINAL)
    fig.update_layout(
        title=(
            f"Money supply {M_new:.1f}, demand Mᵈ = {m0_new:.1f} − i  →  "
            f"i = {i_star:.1f}% → {i_new:.1f}%"
        ),
        margin=dict(r=90),
    )
    return fig
```

```python
# kind: widget
# Fig. 18 with sliders for the money supply and money demand
interact(
    money_experiment,
    M_new=FloatSlider(value=5.0, min=3.5, max=7.0, step=0.5,
                      description="money supply Mˢ", style=WIDE),
    m0_new=FloatSlider(value=10.0, min=8.0, max=12.0, step=0.5,
                       description="money demand at i = 0, m₀", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 18 with a precomputed slider for money demand
# one picture of Fig. 18 per level of money demand
slider_figure(
    money_experiment,
    "m0_new",
    [8.0, 9.0, 10.0, 11.0, 12.0],     # the values of m0
    start=10.0,
    label="money demand at i = 0, m₀",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 19: Raising the nominal interest rate

```python
# kind: widget
# Fig. 19 with sliders: the function of Fig. 18, with the money supply cut to 4
interact(
    money_experiment,
    M_new=FloatSlider(value=4.0, min=3.5, max=7.0, step=0.5,
                      description="new money supply Mˢ′", style=WIDE),
    m0_new=FloatSlider(value=10.0, min=8.0, max=12.0, step=0.5,
                       description="money demand at i = 0, m₀", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 19 with a precomputed slider for the new money supply
# one picture of Fig. 19 per value of the new money supply
slider_figure(
    money_experiment,
    "M_new",
    [3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 6.5, 7.0],     # the values of the money supply
    start=4.0,
    label="new money supply Mˢ′",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 20: Targeting the nominal interest rate

```python
# kind: model
def policy_outcome(m0_new, i_target, policy):
    """The interest rate and the quantity of money under a policy (Fig. 20).

    Peg the rate: supply whatever money is demanded at the target, M = m0_new - i*.
    Fix the money supply: keep the supply that gave the target before the shift,
    M = m0 - i*, and let equation (12) set the rate, i = m0_new - M.

    Arguments
        m0_new   : money demanded at a zero interest rate, after the shift
        i_target : the target rate, i*, in percent
        policy   : "peg the interest rate" or "fix the money supply"
    Returns
        i_eq : the nominal interest rate, in percent
        M_eq : the quantity of money
    """
    if policy == "peg the interest rate":
        # the rate stays at its target, and the supply follows demand
        i_eq, M_eq = i_target, money_demand(i_target, m0_new)
    else:
        # the supply that gave i_target before the shift; now the rate moves
        M_eq = money_demand(i_target)
        i_eq = market_rate(M_eq, m0_new)
    return i_eq, M_eq
```

```python
# kind: drawing
# @title Drawing code: Fig. 20, targeting the nominal interest rate
def rate_target(m0_new=M0, i_target=5.0, policy="peg the interest rate"):
    """The money market under a rate peg or under a fixed money supply.

    Draws Fig. 20 (adapted from Fig. 12.20 in Jones): pegging i makes the money supply
    horizontal; fixing M lets shifts in money demand move i.

    Arguments
        m0_new   : money demanded at a zero interest rate, after the shift
        i_target : the target rate, i*, in percent
        policy   : "peg the interest rate" or "fix the money supply"
    Returns
        a Plotly figure
    """
    # Step 1: the outcome of the policy (policy_outcome)
    i_eq, M_eq = policy_outcome(m0_new, i_target, policy)
    # Step 2: the demand curve; after a shift, the old one stays behind, dashed
    fig = go.Figure()
    if m0_new != M0:
        add_demand(fig, "Mᵈ", GRAY, M0, "dash")
    add_demand(fig, "Mᵈ′" if m0_new != M0 else "Mᵈ", BLUE, m0_new)
    # Step 3: the supply: horizontal at the target rate, or vertical at a fixed M
    if policy == "peg the interest rate":
        add_line(fig, [0.5, 10.5], [i_target, i_target], "Mˢ", TEAL)
    else:
        add_line(fig, [M_eq, M_eq], [0.5, 9.5], "Mˢ", TEAL)
    # Step 4: the equilibrium point, fixed axes and the title
    add_point(fig, M_eq, i_eq, "", 0, 0)
    set_axes(fig, X_MONEY, Y_NOMINAL)
    fig.update_layout(
        title=(
            f"Policy: {policy};  demand shift {m0_new - M0:+.1f}  →  "
            f"i = {i_eq:.1f}%, M = {M_eq:.1f}"
        ),
        margin=dict(r=90),
    )
    return fig
```

```python
# kind: widget
# Fig. 20 with sliders and buttons. `ToggleButtons` shows one button per option,
# and the function receives the text of the chosen button
interact(
    rate_target,
    m0_new=FloatSlider(value=11.0, min=8.0, max=12.0, step=0.5,
                       description="money demand at i = 0, m₀", style=WIDE),
    i_target=FloatSlider(value=5.0, min=3.0, max=7.0, step=0.5,
                         description="target rate i* (%)", style=WIDE),
    policy=ToggleButtons(options=["peg the interest rate", "fix the money supply"],
                         value="peg the interest rate",
                         description="policy", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 20 with a slider for money demand (the rate is pegged)
# one picture of Fig. 20 per level of money demand, with the rate pegged
slider_figure(
    rate_target,
    "m0_new",
    [8.0, 9.0, 10.0, 11.0, 12.0],     # the values of m0
    start=11.0,
    label="money demand at i = 0, m₀",
)
```

```python
# kind: model
def bond_yield(price, face=100.0):
    """The one-year interest rate implied by a bond's price, in percent.

    A bond that pays `face` in one year and costs `price` today yields
    (face - price) / price.

    Arguments
        price : the bond's price today, in dollars
        face  : what the bond pays in one year, in dollars
    Returns
        the interest rate, in percent
    """
    # what you earn, as a share of what you pay, in percent
    return 100 * (face - price) / price


# the yields at five prices: the lower the price, the higher the yield
for price in [95.0, 96.0, 97.0, 98.0, 99.0]:
    print(f"Price {price:.0f}  ->  yield {bond_yield(price):.2f}%")
```

```python
# kind: model
# Your turn: try it here

```

## Worked exercise: the Great Inflation

### Fig. 21: The Great Inflation

```python
# kind: model
def great_inflation_numbers(a_perc, nu):
    """The policy mistake in numbers: the cut, true output and inflation (Fig. 21).

    Equation (3) with the believed shock gives R' = r-bar + a' / b-bar. But the true IS
    curve, equation (2), never moved, so true output is Y~ = -b-bar (R' - r-bar), and
    the Phillips curve, equation (5), gives the change in inflation.

    Arguments
        a_perc : the demand shock that policymakers believe in, a-bar'
        nu     : the slope of the Phillips curve, nu-bar
    Returns
        R_new  : the real rate that the Fed sets, R', in percent
        Y_true : true short-run output, Y~, in percent
        dpi    : the change in inflation, in percentage points a year
    """
    # the cut that would close the perceived gap
    R_new = rate_for_output(0.0, a_perc)
    # but the true IS curve never moved
    Y_true = is_curve(R_new)
    # so output is above potential, and inflation rises
    dpi = phillips(Y_true, nu)
    return R_new, Y_true, dpi
```

```python
# kind: drawing
# @title Drawing code: Fig. 21, panels (a) and (b), what policymakers believe
def perceived_panels(fig, a_perc, R_new):
    """Panels (a) and (b) of Fig. 21: the IS/MP diagram as policymakers see it.

    Panel (a): demand falls, IS shifts to IS', and the economy moves from A to B.
    Panel (b): the cut to R' takes it, they believe, back to potential at C.

    Arguments
        fig    : the four-panel figure; (a) and (b) are row 1, columns 1 and 2
        a_perc : the demand shock that policymakers believe in, a-bar'
        R_new  : the real rate that the Fed sets, R'
    """
    # Step 1: what both panels share: the old and the believed IS curve, A, and B
    # at Y~ = a' on the believed curve
    for col in [1, 2]:
        add_is(fig, "IS", GRAY, dash="dash", row=1, col=col)
        add_is(fig, "IS′", TEAL, a_perc, row=1, col=col)
        add_point(fig, 0.0, R_BAR, "A", -8, 0, 1, col)
        add_point(fig, a_perc, R_BAR, "B", -8, 0, 1, col)
        set_axes(fig, X_OUTPUT, Y_RATE, 1, col)
    # Step 2: panel (a): MP stays, and output falls from A to B
    add_line(fig, MP_X, [R_BAR, R_BAR], "MP", BLUE, row=1, col=1)
    add_arrow(fig, 0.0, 0.6, a_perc, 0.6, 1, 1)
    # Step 3: panel (b): the cut to R', and the way back from B to C
    add_line(fig, MP_X, [R_BAR, R_BAR], "MP", GRAY, "dash", 1, 2)
    add_line(fig, MP_X, [R_new, R_new], "MP′", BLUE, row=1, col=2)
    # C below left, clear of A
    add_point(fig, 0.0, R_new, "C", -8, 0, 1, 2, where="bottom left")
    add_arrow(fig, a_perc, 0.6, 0.0, 0.6, 1, 2)
```

```python
# kind: drawing
# @title Drawing code: Fig. 21, the Great Inflation in four panels
def great_inflation(a_perc=-2.0, nu=NU):
    """The Great Inflation in four panels: belief (a, b) and reality (c, d).

    Draws Fig. 21 (adapted from Fig. 12.21 in Jones, the answer to Exercise 12): the
    Fed sees a demand shock a' that never happened, cuts R, and inflation rises.

    Arguments
        a_perc : the demand shock that policymakers believe in, a-bar'
        nu     : the slope of the Phillips curve, nu-bar
    Returns
        a Plotly figure
    """
    # Step 1: the numbers (great_inflation_numbers)
    R_new, Y_true, dpi = great_inflation_numbers(a_perc, nu)
    # Step 2: four panels in two rows, and the two panels of the belief
    fig = make_subplots(
        rows=2,
        cols=2,
        horizontal_spacing=0.12,
        vertical_spacing=0.14,
        subplot_titles=(
            "(a) Belief: demand fell, IS → IS′",
            "(b) Belief: a cut to R′ restores Ỹ = 0",
            "(c) Reality: IS unchanged, Ỹ overshoots",
            "(d) Reality: Ỹ > 0 pushes Δπ up",
        ),
    )
    perceived_panels(fig, a_perc, R_new)
    # Step 3: panel (c): the true IS curve did not move, so the cut takes the
    # economy from A down the IS curve to C, above potential
    add_is(fig, "IS", TEAL, row=2, col=1)
    add_line(fig, MP_X, [R_BAR, R_BAR], "MP", GRAY, "dash", 2, 1)
    add_line(fig, MP_X, [R_new, R_new], "MP′", BLUE, row=2, col=1)
    add_point(fig, 0.0, R_BAR, "A", -8, 0, 2, 1)
    # C below left, clear of the old MP line
    add_point(fig, Y_true, R_new, "C", -8, 0, 2, 1, where="bottom left")
    add_arrow(fig, 0.0, 0.6, Y_true, 0.6, 2, 1)
    # Step 4: panel (d): on the Phillips curve, from A to B, where inflation rises
    add_pc(fig, "Phillips curve", GREEN, nu, row=2, col=2)
    add_point(fig, 0.0, 0.0, "A", -8, -4, 2, 2, where="top left")
    add_point(fig, Y_true, dpi, "B", -8, -4, 2, 2, where="top left")
    # Step 5: fixed axes, a taller figure, and the title
    set_axes(fig, X_OUTPUT, Y_RATE, 2, 1)
    set_axes(fig, X_OUTPUT, Y_DPI, 2, 2)
    fig.update_layout(
        height=820,
        title=(
            f"Believed ā′ = {a_perc:.1f}  →  R′ = {R_new:.2f}%  →  "
            f"true Ỹ = {Y_true:+.1f}%  →  Δπ = {dpi:+.2f} a year"
        ),
    )
    return fig
```

```python
# kind: widget
# Fig. 21 with sliders for the believed demand shock and the slope
interact(
    great_inflation,
    a_perc=FloatSlider(value=-2.0, min=-3.0, max=-0.5, step=0.5,
                       description="demand shock policymakers believe in ā′",
                       style=WIDE),
    nu=FloatSlider(value=0.5, min=0.25, max=1.0, step=0.05,
                   description="slope ν̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 21 with a precomputed slider for the believed shock
# one picture of Fig. 21 per value of the believed demand shock a-bar'
slider_figure(
    great_inflation,
    "a_perc",
    [-3.0, -2.5, -2.0, -1.5],     # the values of a-bar'
    start=-2.0,
    label="demand shock policymakers believe in ā′",
)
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
for years, y_pct in [(1, 0.40), (10, 1.63), (9, 4.01)]:
    print(f"{years} years at {y_pct:.2f}%: price {100 / (1 + y_pct / 100) ** years:.2f} dollars")
loss = 100 * (1 - (100 / 1.0401 ** 9) / (100 / 1.0163 ** 10))
print(f"Loss on the 10-year bond: {loss:.1f}%")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
pi_now = 19.6                                   # inflation last year, percent
for year in [1, 2, 3]:
    R_ante = 14.0 - pi_now                      # the ex ante real rate, with adaptive expectations
    pi_now = pi_now + phillips(is_curve(R_ante))
    print(f"Year {year}: R = {R_ante:+.1f}%, inflation {pi_now:.1f}%")
```

### Data-based problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
policy = pd.read_csv(DATA_URL + "policy_rates_monthly.csv", parse_dates=["date"])
cpi_annual = pd.read_csv(DATA_URL + "inflation_annual.csv")
policy["year"] = policy.date.dt.year
by_year = policy.groupby(["country", "year"], as_index=False).policy_rate.mean()
both = cpi_annual.merge(by_year, on=["country", "year"])           # only economies with both series
both["real_rate"] = real_rate(both.policy_rate, both.inflation)    # equation (1)
for year in range(2021, 2026):
    part = both[both.year == year]
    print(f"{year}: {(part.real_rate > 0).sum()} of {len(part)} economies had a positive real policy rate")
highest = both[both.year == 2022].sort_values("real_rate", ascending=False).head(3)
print(highest[["country", "inflation", "policy_rate", "real_rate"]].round(2))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
us_cpi = pd.read_csv(DATA_URL + "fig12-9.csv").set_index("year").inflation_cpi
dates = pd.read_csv(DATA_URL + "recessions.csv", parse_dates=["peak", "trough"])
lower, counted = 0, 0
for start, end in zip(dates.peak, dates.trough):
    if start.year < 1960:
        continue                                          # our inflation data begin in 1960
    before, during, after = us_cpi[start.year], us_cpi[end.year], us_cpi[end.year + 1]
    print(f"{start.year}-{end.year}: {before:.1f}% at the peak, {during:.1f}% at the trough, {after:.1f}% a year later")
    counted = counted + 1
    if after < before:
        lower = lower + 1
print(f"Inflation was lower a year after the trough in {lower} of {counted} recessions")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
funds = pd.read_csv(DATA_URL + "fig12-2.csv", parse_dates=["date"])
funds["change"] = funds.fedfunds.diff()                   # change from the month before, points
windows = {"Jan 1975 - Sep 1979": ("1975-01-01", "1979-09-01"),
           "Oct 1979 - Sep 1982": ("1979-10-01", "1982-09-01"),
           "Jan 1983 - Dec 1987": ("1983-01-01", "1987-12-01")}
for name, (first, last) in windows.items():
    part = funds[funds.date.between(first, last)]
    print(f"{name}: {len(part)} months, standard deviation of the monthly change {part.change.std():.2f} points")
biggest = funds.loc[funds.change.abs().idxmax()]
print(f"Largest move: {biggest.change:+.2f} points, to {biggest.fedfunds:.2f}% in {biggest.date:%B %Y}")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
prices_2022 = pd.read_csv(DATA_URL + "cpi_monthly.csv", parse_dates=["date"])
prices_2022 = prices_2022[prices_2022.date.dt.year == 2022].copy()
prices_2022["gap"] = prices_2022.inflation_all - prices_2022.inflation_core   # headline minus core, points
summary = prices_2022.groupby("country").gap.agg(["mean", "count"])
summary = summary[summary["count"] == 12].sort_values("mean")               # all 12 months only
print(len(summary), "economies have both series in all 12 months")
print(summary["mean"].round(2).head(5))
print(summary["mean"].round(2).tail(5))
for name in ["United States", "Euro area"]:
    shock = summary.loc[name, "mean"]
    rank = list(summary.index).index(name) + 1
    print(f"{name}: gap {shock:.2f} points ({rank} of {len(summary)} from the smallest); steady inflation needs Y~ = {-shock / NU:.2f}%")
```

```python
# kind: model
cpi_years = pd.read_csv(DATA_URL + "cpi_monthly.csv", parse_dates=["date"])
cpi_years["year"] = cpi_years.date.dt.year
core_by_year = cpi_years.pivot_table(index="country", columns="year", values="inflation_core", aggfunc="mean")
core_rise = pd.DataFrame({"gap 2022": summary["mean"],
                          "core rise 2021-23": core_by_year[2023] - core_by_year[2021]}).dropna()
core_rise = core_rise.drop("Türkiye")                           # inflation far above all the others
print(f"{len(core_rise)} economies: core inflation rose by {core_rise['core rise 2021-23'].mean():.2f} points on average")
print(f"Correlation with the 2022 gap: {core_rise['gap 2022'].corr(core_rise['core rise 2021-23']):.2f}")
core_rise.sort_values("gap 2022").round(2)
```

### Modeling problems

```python
# kind: widget
interact(rate_target,
         m0_new=FloatSlider(value=10.0, min=9.0, max=11.0, step=0.5, description="money demand at i = 0, m₀", style=WIDE),
         i_target=fixed(5.0),
         policy=ToggleButtons(options=["peg the interest rate", "fix the money supply"], value="fix the money supply",
                              description="policy", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for m0 in [9.0, 10.0, 11.0]:
    i_fixed_M = market_rate(5.0, m0=m0)                  # money supply fixed at 5 units
    Y_fixed_M = is_curve(R_BAR + (i_fixed_M - 5.0))      # sticky inflation: R moves with i
    M_peg = money_demand(5.0, m0=m0)                     # the supply that holds i at 5 percent
    print(f"m0 = {m0:.1f}:  fixed money: i = {i_fixed_M:.1f}%, Y~ = {Y_fixed_M:+.1f}%;  peg: M = {M_peg:.1f}, Y~ = 0.0%")
```

```python
# kind: widget
def uncertain_b(R_new=4.0, b=2.0):
    """Problem 10: the diagram of Figs. 3 and 5 after a bust of -2, with the mean squared gap over b = 1.5 and 2.5."""
    fig = ismp_experiment(R_new=R_new, a_new=-2.0, b=b)
    Y = round(is_curve(R_new, a=-2.0, b=b), 3) + 0.0                 # + 0.0: never show -0.000
    loss = 0.5 * (is_curve(R_new, a=-2.0, b=1.5) ** 2 + is_curve(R_new, a=-2.0, b=2.5) ** 2)
    fig.update_layout(title=f"R = {R_new:.2f}%, b̄ = {b:.1f}  →  Ỹ = {Y:+.3f}%;  mean squared gap over b̄ = 1.5, 2.5: {loss:.3f}")
    return fig


interact(uncertain_b,
         R_new=FloatSlider(value=4.0, min=3.5, max=5.0, step=0.05, description="real interest rate R′ (%)", style=WIDE),
         b=FloatSlider(value=2.0, min=1.5, max=2.5, step=0.5, description="true sensitivity b̄", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
best_R, best_loss = 5.0, 100.0
for step in range(31):
    R_try = 3.5 + 0.05 * step                          # 3.50, 3.55, ..., 5.00
    Y_low, Y_high = is_curve(R_try, a=-2.0, b=1.5), is_curve(R_try, a=-2.0, b=2.5)
    loss = 0.5 * (Y_low ** 2 + Y_high ** 2)            # the mean squared output gap
    if loss < best_loss:
        best_R, best_loss = R_try, loss
print(f"Best rate on the grid: {best_R:.2f}%, mean squared gap {best_loss:.4f}")
```

```python
# kind: widget
interact(disinflation,
         Y_rec=FloatSlider(value=-1.5, min=-3.0, max=-0.5, step=0.5, description="output in the recession (%)", style=WIDE),
         t_star=IntSlider(value=4, min=1, max=9, step=1, description="years of tight policy t*", style=WIDE),
         nu=fixed(0.5));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for Y_floor, years in [(-1.5, 8), (-6.0, 2)]:
    R_tight = rate_for_output(Y_floor)                     # the IS curve solved for R
    Y_seq, pi_seq = simulate([R_tight] * years + [R_BAR], pi_start=10.0)
    print(f"Y~ = {Y_floor:+.1f}% for {years} years: R = {R_tight:.2f}%, inflation {pi_seq[-1]:.1f}%,"
          f" output lost {-Y_seq.sum():.1f} percent-years")
```

```python
# kind: widget
interact(great_inflation,
         a_perc=FloatSlider(value=-1.5, min=-3.0, max=-0.5, step=0.5, description="demand shock policymakers believe in ā′", style=WIDE),
         nu=fixed(0.5));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
R_mistake = rate_for_output(0.0, a=-1.5)                   # equation (3) for a shock that never happened
R_back = R_BAR + (5.0 - 2.0) / (NU * B_BAR * 4)            # equation (8): from 5 to 2 percent in 4 years
Y_trip, pi_trip = simulate([R_mistake] * 4 + [R_back] * 4, pi_start=2.0)
print(f"R = {R_mistake:.2f}% for 4 years, then {R_back:.2f}% for 4 years")
print("Output gaps:", Y_trip)
print("Inflation:  ", pi_trip)
print(f"Sum of the gaps {Y_trip.sum():.1f}; sum of the squared gaps {(Y_trip ** 2).sum():.1f}")
```
