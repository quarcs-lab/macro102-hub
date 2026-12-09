# Code: 7. The Labor Market, Wages, and Unemployment

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch07-the-labor-market-wages-and-unemployment.html

## Learning goals

## Model overview

### Measuring the labor market

### Supply and demand in the labor market

### The bathtub model of unemployment

### Present discounted value

### The return to education

## Model in code

### Setup

```python
# kind: folded
# @title Setup: libraries, chart colors and the data location
# Text after a "#" is a comment: Python ignores it, it is there for human readers.

# Step 1: load the libraries. `import` loads a library, a toolbox written by
# other people, and `as np` gives it a short nickname, so the code stays short.
import numpy as np                    # numbers and arrays
import pandas as pd                   # data tables
import plotly.express as px           # quick charts from data tables
import plotly.graph_objects as go     # charts built piece by piece (model figures)
import plotly.io as pio               # settings shared by every chart
from plotly.subplots import make_subplots       # several panels in one figure
# sliders, buttons and menus for the interactive figures
from ipywidgets import interact, interact_manual, fixed, FloatSlider, ToggleButtons, Dropdown, SelectMultiple

# Step 2: one light blue/green look for every chart
BLUE, TEAL, GREEN, GRAY = "#16528c", "#008070", "#7fb23a", "#8a96a3"
pio.templates.default = "plotly_white"
# the same chart size in Colab and on the website
pio.templates["plotly_white"].layout.update(width=860, height=480)
px.defaults.color_discrete_sequence = [BLUE, TEAL, GREEN, "#5aa0d8", "#0b4f47", "#e0a33b"]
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
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch07/"
```

```python
# kind: folded
# @title Helper for the website versions (run this cell; you do not need to read it)
def slider_figure(make_figure, name, values, start, label=None):
    """Join precomputed versions of a figure with one slider (the website cannot run Python).

    Arguments
        make_figure : the function that draws the figure, e.g. labor_market
        name        : the argument the slider moves, e.g. "a_d"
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
    owner = []                                  # which figure each trace comes from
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


def hide_bolivia(fig):
    """Tag Bolivia's lines (meta="BOL"), hide them until clicked, list them last."""
    for trace in fig.data:
        if (trace.name or "").startswith("Bolivia"):
            trace.update(meta="BOL", visible="legendonly", legendrank=2000)
    return fig


def hide_bolivia_steps(fig):
    """Keep Bolivia's traces (meta="BOL") legend-only in every step of a slider."""
    # Step 1: tag Bolivia's traces; the start step's copy waits in the legend
    bolivia = [(t.name or "").startswith("Bolivia") for t in fig.data]
    for trace, mine in zip(fig.data, bolivia):
        if mine:
            trace.update(meta="BOL", legendrank=2000)
            if trace.visible:
                trace.visible = "legendonly"
    # Step 2: in every step, a Bolivia trace that would be drawn waits in the legend
    for step in fig.layout.sliders[0].steps:
        visible = step.args[0]["visible"]
        step.args = [
            {
                "visible": [
                    "legendonly" if v and mine else v
                    for v, mine in zip(visible, bolivia)
                ]
            },
            step.args[1],
        ]
    return fig
```

```python
# kind: folded
# @title Helpers for the multi-country website charts (run this cell; you do not need to read it)
def region_menu(fig, regions, shown, label=None):
    """Add a region menu: the countries in `shown` stay on, the chosen region's go into the legend.

    The website cannot run Python, so this menu replaces the Colab country picker: pick a region,
    then click a country in the legend to add it.

    Arguments
        fig     : a Plotly figure with one trace per country
        regions : maps each country (trace name) to its region
        shown   : the countries drawn at the start (the textbook's)
        label   : the name of the first menu entry ("Textbook: ..." if None)
    Returns
        the same figure, with the textbook's countries on and the region menu
    """
    # Step 1: the trace names, and each region once, A to Z
    names = [trace.name for trace in fig.data]
    groups = sorted(set(regions[n] for n in names if n in regions))
    # Step 2: for each menu entry, which traces are drawn, in the legend only, or hidden
    buttons = []
    for group in [label or "Textbook: " + ", ".join(shown)] + groups:
        visible = []
        for n in names:
            if n in shown:
                visible.append(True)                # a textbook country: drawn
            elif n.startswith("Bolivia"):
                visible.append("legendonly")        # Bolivia: in every legend
            elif regions.get(n) == group:
                visible.append("legendonly")        # in this region: a click away
            else:
                visible.append(False)               # another region: hidden
        buttons.append(dict(label=group, method="restyle", args=[{"visible": visible}]))
    # Step 3: start with the first entry, and put the menu above the plot
    for trace, v in zip(fig.data, buttons[0]["args"][0]["visible"]):
        trace.visible = v
    fig.update_layout(updatemenus=[dict(buttons=buttons, active=0, direction="down", showactive=True,
                                        x=0, xanchor="left", y=1.02, yanchor="bottom")],
                      margin=dict(t=120), legend_title_text="")
    return fig


def region_groups(regions, shown):
    """The views of `region_menu`, for `group_colors`.

    Arguments
        regions : maps each country to its region
        shown   : the textbook's countries
    Returns
        a list of country lists: `shown` alone, then `shown` plus each region's countries
    """
    # the first view, then one view per region, A to Z
    groups = [list(shown)]
    for region in sorted(set(regions.values())):
        groups.append(list(shown) + [n for n in regions if regions[n] == region])
    return groups


def legend_menu(fig, shown, label="Textbook view"):
    """For a chart with up to 40 lines: `shown` stay on, the others wait in the legend.

    Two buttons above the plot reset the chart to the textbook's lines or turn every line on.

    Arguments
        fig   : a Plotly figure with one trace per country
        shown : the countries drawn at the start
        label : the name of the first button
    Returns
        the same figure, with the visibility set and the two buttons
    """
    # Step 1: the two views, the textbook's lines and every line
    book = [True if t.name in shown else "legendonly" for t in fig.data]
    everything = [True for t in fig.data]
    # Step 2: start with the textbook view and add the two buttons
    for trace, v in zip(fig.data, book):
        trace.visible = v
    fig.update_layout(updatemenus=[dict(type="buttons", direction="right", x=0, xanchor="left", y=1.02,
                                        yanchor="bottom", buttons=[
                                            dict(label=label, method="restyle", args=[{"visible": book}]),
                                            dict(label="All lines", method="restyle", args=[{"visible": everything}])])],
                      margin=dict(t=120), legend_title_text="")
    return fig
```

### The model as functions

```python
# kind: model
# `def` creates a function: a named recipe that takes inputs (the arguments in
# parentheses) and gives back a result with `return`. Writing `a_d=100.0` gives
# the argument a default value, used whenever we do not pass one.
def labor_demand(L, a_d=100.0, b_d=1.0):
    """Labor demand: the wage firms are willing to pay when they employ L.

    The demand line of assumption 3 and Fig. 3:  w = a_d - b_d L

    Arguments
        L   : employment
        a_d : intercept of labor demand, a-bar_d
        b_d : slope of labor demand, b-bar_d
    Returns
        the wage firms are willing to pay, w
    """
    # the offer falls by b_d with every extra worker (diminishing returns)
    return a_d - b_d * L


def labor_supply(L, a_s=10.0, b_s=1.0):
    """Labor supply: the wage workers need to receive to supply L.

    The supply line of assumption 3 and Fig. 3:  w = a_s + b_s L

    Arguments
        L   : employment
        a_s : intercept of labor supply, a-bar_s
        b_s : slope of labor supply, b-bar_s
    Returns
        the wage workers need, w
    """
    # it takes b_s more in pay to draw in each extra worker
    return a_s + b_s * L


def equilibrium(a_d=100.0, b_d=1.0, a_s=10.0, b_s=1.0, tau=0.0):
    """Employment L* and the wage firms pay w*, when workers keep (1 - tau) w.

    Equation (4), and equation (3) when tau = 0:
        L* = ((1 - tau) a_d - a_s) / ((1 - tau) b_d + b_s),   w* = a_d - b_d L*

    Arguments
        a_d, b_d : intercept and slope of labor demand, a-bar_d and b-bar_d
        a_s, b_s : intercept and slope of labor supply, a-bar_s and b-bar_s
        tau      : tax rate on labor income (0 without a tax)
    Returns
        L_star, w_star : employment and the wage firms pay
    """
    # Step 1: employment, where the take-home wage meets the supply line
    L_star = ((1 - tau) * a_d - a_s) / ((1 - tau) * b_d + b_s)
    # Step 2: the wage firms pay, read off the demand line at L*
    w_star = labor_demand(L_star, a_d, b_d)
    # a function can return two results at once, separated by a comma
    return L_star, w_star


def demand_at_wage(w, a_d=100.0, b_d=1.0):
    """The employment firms want at a given wage w (labor demand solved for L).

    Equation (5), with a wage that does not fall:  L = (a_d - w) / b_d

    Arguments
        w        : the wage
        a_d, b_d : intercept and slope of labor demand, a-bar_d and b-bar_d
    Returns
        the employment firms want, L
    """
    # with a rigid wage, employment is what firms want at that wage
    return (a_d - w) / b_d


def supply_at_wage(w, a_s=10.0, b_s=1.0):
    """The number of people who want to work at a given wage w (labor supply solved for L).

    The supply line of Fig. 3, read the other way round:  L = (w - a_s) / b_s

    Arguments
        w        : the wage
        a_s, b_s : intercept and slope of labor supply, a-bar_s and b-bar_s
    Returns
        the number of people who want to work, L
    """
    # the supply line w = a_s + b_s L, solved for L
    return (w - a_s) / b_s
```

```python
# kind: model
def natural_rate(s=0.01, f=0.20):
    """The natural rate of unemployment, the steady state of the bathtub model.

    Equation (7):  u* = s / (f + s)

    Arguments
        s : monthly job separation rate, s-bar
        f : monthly job finding rate, f-bar
    Returns
        the steady-state unemployment rate, u*
    """
    # jobs lost s E equal jobs found f U exactly at this rate
    return s / (f + s)


def annuity_factor(R, n):
    """The value today of 1 dollar a year for n years, the first payment today.

    Equation (10) for a payment of 1:  S_n = (1 - a^n) / (1 - a), with a = 1 / (1 + R)

    Arguments
        R : the interest rate
        n : the number of yearly payments
    Returns
        the present discounted value of the stream, S_n
    """
    # the discount factor: 1 dollar next year is worth a dollars today
    a = 1 / (1 + R)
    # the sum of the geometric series 1 + a + a^2 + ... + a^(n-1)
    return (1 - a ** n) / (1 - a)


def college_npv(R, premium=30_000, cost=75_000):
    """The net present value of 4 years of college followed by 45 years of a higher wage.

    Equation (12):  NPV = premium * S_45 / (1 + R)^4 - cost * S_4

    Arguments
        R       : the interest rate
        premium : the yearly wage gain after college, in dollars
        cost    : the yearly cost during college (the lost wage plus tuition), in dollars
    Returns
        the net present value of the degree, in dollars
    """
    # `30_000` is simply 30000: Python ignores the underscore, which only makes
    # large numbers easier to read. The gain starts in year 4, so we discount
    # it four more years; the costs come in years 0 to 3.
    return premium * annuity_factor(R, 45) / (1 + R) ** 4 - cost * annuity_factor(R, 4)
```

### Checking the key results

```python
# kind: model
# Step 1: Islandia's equilibrium. `L_star, w_star = equilibrium()` stores the
# two results in two variables. An f-string, f"L* = {L_star:.1f}", puts a value
# into the text; ":.1f" means "one decimal".
L_star, w_star = equilibrium()
print(f"Equilibrium:            L* = {L_star:.1f}, w* = {w_star:.1f}")
# both lines give the same wage at L*
print(f"At L*, demand wage = {labor_demand(L_star):.1f} and supply wage = {labor_supply(L_star):.1f}: the market clears")
# Step 2: the same market with a 25% tax on labor income (equation 4)
L_tax, w_tax = equilibrium(tau=0.25)
print(f"With a 25% income tax:  L' = {L_tax:.2f}, firms pay w' = {w_tax:.2f}, workers keep {0.75 * w_tax:.2f}")
```

```python
# kind: model
# Step 1: adults N, labor force LF and unemployed U; the employed are the rest
N, LF, U = 100, 62, 3
E = LF - U
# Step 2: both sides of identity (1), E/N = (1 - u) LF/N
print(f"E/N directly:            {E / N:.4f}")
print(f"(1 - u) x LF/N, eq. (1): {(1 - U / LF) * (LF / N):.4f}   with u = {100 * U / LF:.2f}%")
# Step 3: one unemployed person leaves the labor force: u falls, E/N stays
U, LF = 2, 61
print(f"After one person gives up: u = {100 * U / LF:.2f}%, E/N = {(LF - U) / N:.2f} (unchanged)")
```

```python
# kind: model
# Step 1: Islandia's parameters and equation (3) written out
a_d, b_d, a_s, b_s = 100.0, 1.0, 10.0, 1.0
print(f"Equation (3): L* = {(a_d - a_s) / (b_d + b_s):.2f}, w* = {(b_s * a_d + b_d * a_s) / (b_d + b_s):.2f}")
L0, w0 = equilibrium(a_d, b_d, a_s, b_s)
# Step 2: `cases` is a list of pairs: a name and the four parameter values, in the
# order a_d, b_d, a_s, b_s, with one of them 1% higher
cases = [["a_d", [101.0, 1.0, 10.0, 1.0]], ["a_s", [100.0, 1.0, 10.1, 1.0]],
         ["b_d", [100.0, 1.01, 10.0, 1.0]], ["b_s", [100.0, 1.0, 10.0, 1.01]]]
# Step 3: `for name, values in cases` unpacks each pair into two variables, and
# `values[0]` is the first element of the list `values`; ":+.3f" shows the sign
for name, values in cases:
    L1, w1 = equilibrium(values[0], values[1], values[2], values[3])
    print(f"1% higher {name}: L* {100 * (L1 / L0 - 1):+.3f}%, w* {100 * (w1 / w0 - 1):+.3f}%")
```

```python
# kind: model
# Step 1: employment and the wedge for four tax rates (equation 4)
for tau in [0.0, 0.1, 0.25, 0.4]:
    L_t, w_t = equilibrium(tau=tau)
    print(f"tau = {tau:.2f}: L = {L_t:.2f}, firms pay {w_t:.2f}, workers keep {(1 - tau) * w_t:.2f}")
# Step 2: demand falls by 20. `[0]` takes the first result, employment;
# with a flexible wage the market clears again, with a rigid one firms hire
# what they want at the old wage w* (equation 5)
L_flex = equilibrium(a_d=80.0)[0]
L_rigid = demand_at_wage(w_star, a_d=80.0)
print(f"Demand falls by 20: flexible wage L' = {L_flex:.1f}, rigid wage L'' = {L_rigid:.1f}")
# Step 3: the people who want a job at the old wage, minus the jobs
print(f"Want a job at the old wage but have none: {supply_at_wage(w_star) - L_rigid:.1f}")
```

```python
# kind: model
# Step 1: Islandia's monthly rates, the labor force and the natural rate
s, f, L_bar = 0.01, 0.20, 100.0
u_star = natural_rate(s, f)
U = 10.0                                          # start at 10% unemployment
# Step 2: `range(1, 61)` counts 1, 2, ..., 60, one step per month. Inside the
# loop, `U = U + ...` replaces the old number of unemployed with the new one,
# and `if t in (3, 12, 60)` is true only in those three months.
for t in range(1, 61):
    U = U + s * (L_bar - U) - f * U               # equation (6), with E = L_bar - U
    if t in (3, 12, 60):
        closed = u_star + (1 - s - f) ** t * (0.10 - u_star)          # equation (8)
        print(f"Month {t:2d}: simulated u = {100 * U / L_bar:.4f}%, equation (8) gives {100 * closed:.4f}%")
# Step 3: the natural rate and the two flows in the steady state
print(f"Natural rate, equation (7): u* = {100 * u_star:.4f}%")
E_star = L_bar * (1 - u_star)
print(f"Steady-state flows: jobs lost {s * E_star:.3f} = jobs found {f * u_star * L_bar:.3f}")
```

```python
# kind: model
# Step 1: u* at the base rates, then with s or f 1% higher (equation 7)
u0 = natural_rate(0.01, 0.20)
print(f"1% higher s: u* changes by {100 * (natural_rate(0.0101, 0.20) / u0 - 1):+.3f}%   (1 - u* = {1 - u0:.3f})")
print(f"1% higher f: u* changes by {100 * (natural_rate(0.01, 0.202) / u0 - 1):+.3f}%")
# Step 2: firing costs make firms fire less (lower s), and perhaps hire less (lower f)
print(f"Firing costs lower s only:     u* = {100 * natural_rate(0.008, 0.20):.2f}%")
print(f"Firing costs lower s and f:    u* = {100 * natural_rate(0.008, 0.15):.2f}%")
```

```python
# kind: model
# Step 1: one payment of 10,000 dollars in 10 years, and the deposit that grows
# into it; ":,.2f" writes thousands with commas and two decimals
R = 0.03
deposit = 10_000 / (1 + R) ** 10                   # equation (9)
print(f"10,000 dollars in 10 years are worth {deposit:,.2f} today; {deposit:,.2f} x 1.03^10 = {deposit * (1 + R) ** 10:,.2f}")
# Step 2: add up one discounted dollar per year, t = 0 is today
total = 0.0
for t in range(45):
    total = total + 1 / (1 + R) ** t
print(f"1 dollar a year for 45 years: loop {total:.4f}, equation (10) {annuity_factor(R, 45):.4f}")
# Step 3: a working life, a very long stream, and one more point of interest
print(f"A working life at 100,000 dollars a year: {100_000 * annuity_factor(R, 45):,.0f} dollars")
print(f"1,000 years: {annuity_factor(R, 1000):.4f}   and (1 + R)/R = {(1 + R) / R:.4f}")
print(f"One more point of interest, payment in 10 years: {100 * (1.03 / 1.04) ** 10 - 100:+.1f}%")
```

```python
# kind: model
# Step 1: the high school wage and the college wage before the shifts
w_hs = equilibrium()[1]
w_1 = equilibrium(a_d=90.0, b_d=0.4, a_s=30.0, b_s=0.6)[1]
# Step 2: the shifts of Fig. 9 and of Fig. 13, solved again and by equation (11);
# ":.0%" shows a share as a percentage
for x_d, x_s in [[15.0, 10.0], [10.0, 25.0]]:
    w_2 = equilibrium(a_d=90.0 + x_d, b_d=0.4, a_s=30.0 - x_s, b_s=0.6)[1]
    formula = (0.6 * x_d - 0.4 * x_s) / (0.4 + 0.6)                      # equation (11)
    print(f"x_d = {x_d:4.1f}, x_s = {x_s:4.1f}: wage change {w_2 - w_1:+.2f} (equation 11: {formula:+.2f}), "
          f"premium {w_1 / w_hs - 1:.0%} -> {w_2 / w_hs - 1:.0%}")
# Step 3: the value of a degree at R = 3% (equation 12)
print(f"NPV of a degree at R = 3%: {college_npv(0.03):,.0f} dollars")
```

```python
# kind: model
# A `while` loop repeats its indented lines as long as its condition is true.
# Here it stops at the first interest rate at which the degree no longer pays.
R = 0.03
while college_npv(R) > 0:
    # one hundredth of a percentage point at a time
    R = R + 0.0001
print(f"The NPV of a degree turns negative at R = {100 * R:.2f}%: this is its rate of return")
```

### Drawing and data tools

```python
# kind: folded
# @title Drawing tool: a curve with its name on the plot
# `np.linspace(0, 110, 111)` creates 111 evenly spaced numbers from 0 to 110:
# the employment levels at which we compute every curve (the whole x-axis)
L_grid = np.linspace(0, 110, 111)


def add_curve(fig, w, label, color, dash="solid", row=None, col=None, start=False, avoid=None):
    """Draw one curve inside the axes and write its label at one end.

    Arguments
        fig      : the figure to draw on
        w        : the wage on the curve at each point of L_grid
        label    : the curve's name, e.g. "Lˢ" ("" for no name)
        color    : its color, e.g. TEAL
        dash     : "solid" or "dash"
        row, col : the panel to draw in; `None` means "the only panel"
        start    : True puts the label at the top-left end (for downward curves)
        avoid    : the spot of another curve's label, to keep the two apart
    Returns
        the spot (L, w) where the label goes
    """
    # Step 1: keep the part of the curve inside the axes. `(w >= 0) & (w <= 110)`
    # is True or False for each point; `w[inside]` keeps the points where it is True.
    inside = (w >= 0) & (w <= 110)
    L, w = L_grid[inside], w[inside]
    # `add_trace` adds one line or set of points to a chart made by `go.Figure()`
    fig.add_trace(go.Scatter(x=L, y=w, mode="lines", name=label, showlegend=False,
                             line=dict(color=color, width=3, dash=dash)), row=row, col=col)
    # Step 2: the label's spot; downward curves: above the top-left end
    if start:
        spot, anchor = (L[0], w[0]), "bottom"
    else:
        spot, anchor = (L[-1], w[-1]), "middle"
    # Step 3: skip a label that would sit on another one (`abs`: absolute value)
    near = avoid is not None and abs(spot[0] - avoid[0]) < 8 and abs(spot[1] - avoid[1]) < 8
    if label != "" and not near:
        fig.add_annotation(x=spot[0], y=spot[1], text=label, showarrow=False, xanchor="left", xshift=5,
                           yanchor=anchor, font=dict(color=color, size=15), row=row, col=col)
    return spot
```

```python
# kind: folded
# @title Drawing tools: an equilibrium point and the fixed axes
def add_point(fig, L_point, w_point, label, row=None, col=None):
    """Mark an equilibrium with a dot, a short label and dotted lines down to the axes.

    Arguments
        fig              : the figure to draw on
        L_point, w_point : employment and the wage at the point
        label            : the point's name, e.g. "A"
        row, col         : the panel to draw in (None: the only panel)
    """
    # Step 1: the dotted lines from the point to the two axes
    fig.add_trace(go.Scatter(x=[0, L_point, L_point], y=[w_point, w_point, 0], mode="lines", showlegend=False,
                             line=dict(color="black", width=1, dash="dot")), row=row, col=col)
    # Step 2: the dot and its label above it
    fig.add_trace(go.Scatter(x=[L_point], y=[w_point], mode="markers+text", text=[label], showlegend=False,
                             textposition="top center", textfont=dict(size=15),
                             marker=dict(color="black", size=11)), row=row, col=col)


def market_axes(fig, title, x_title="Employment, L", y_title="Wage, w"):
    """Fixed axes for every labor-market diagram (no tick label in the bottom-left corner) and the title.

    Arguments
        fig              : the figure to set up
        title            : the chart title
        x_title, y_title : the axis titles
    Returns
        the same figure
    """
    # both axes run from 0 to 110, with ticks at 20, 40, ..., 100
    fig.update_xaxes(title_text=x_title, range=[0, 110], tickvals=[20, 40, 60, 80, 100], zeroline=False)
    fig.update_yaxes(title_text=y_title, range=[0, 110], tickvals=[20, 40, 60, 80, 100], zeroline=False)
    fig.update_layout(title=title)
    return fig
```

```python
# kind: folded
# @title Data tool: shading the U.S. recessions
# Step 1: `pd.read_csv(...)` reads a data file into a DataFrame, a table with
# named columns; `parse_dates=[...]` turns text such as "2020-02-01" into dates
recessions = pd.read_csv(DATA_URL + "recessions.csv", parse_dates=["peak", "trough"])


def shade_recessions(fig, start):
    """Shade every NBER recession (peak to trough) that ends after the date `start` (Figs. 1, 2 and 10).

    Arguments
        fig   : the figure to shade
        start : the first date of the chart, e.g. "1960-01-01"
    """
    # Step 2: `zip(recessions.peak, recessions.trough)` hands over one
    # (peak, trough) pair at a time; the `if` skips recessions that ended
    # before the chart starts, and `fig.add_vrect` shades the band between two dates
    for peak, trough in zip(recessions.peak, recessions.trough):
        if trough >= pd.Timestamp(start):
            fig.add_vrect(x0=peak, x1=trough, fillcolor=BLUE, opacity=0.15, line_width=0)


# Step 3: show the last three recessions
recessions.tail(3)
```

```python
# kind: folded
# @title Data tool: Bolivia's series
# Step 1: the chapter's Bolivia file, one row per series and date. Every data chart
# offers Bolivia as a line that waits in the legend until you click it
bolivia = pd.read_csv(DATA_URL + "bolivia.csv")
BOLIVIA_COLOR = "#c8102e"             # a red that no other line of the chapter uses


def bolivia_series(name):
    """One of Bolivia's series in bolivia.csv (the data notes list them).

    Arguments
        name : the series, e.g. "unemployment_a"
    Returns
        a DataFrame with the columns date (text: a year, a month or a percentile)
        and value
    """
    # Step 2: the rows of that series; `reset_index(drop=True)` numbers them 0, 1, ...
    rows = bolivia[bolivia.series == name]
    return rows[["date", "value"]].reset_index(drop=True)


def bolivia_years(name):
    """An annual Bolivian series, dated in the middle of each year (for monthly charts).

    Arguments
        name : the series, e.g. "emp_pop"
    Returns
        a DataFrame with the columns date (July 1 of each year) and value
    """
    rows = bolivia_series(name)
    rows["date"] = pd.to_datetime(rows.date + "-07-01")
    return rows
```

```python
# kind: folded
# @title Data tool: a palette of 44 colors and the first free color
# Step 1: `PALETTE` starts as Plotly's 24 dark colors, and the loop appends the
# colors of a second palette that are dark enough to read on white
# these colors are too pale on white
LIGHT = {"#F7E1A0", "#E2E2E2", "#FBE426", "#16FF32", "#1CFFCE", "#2ED9FF"}
PALETTE = list(px.colors.qualitative.Dark24)
for color in px.colors.qualitative.Alphabet:
    if color not in LIGHT:
        PALETTE.append(color)                       # 24 + 20 = 44 distinct colors
# Step 2: this blue is close to the U.S. navy: use it last
PALETTE.remove("#2E91E5")
PALETTE.append("#2E91E5")
# Step 3: the textbook's countries keep the book's colors
BOOK_COLORS = {"United States": BLUE, "France": TEAL, "Japan": GREEN, "Euro area (12 countries)": "#e0a33b"}


def first_free(used, taken):
    """The first PALETTE color not in `used`, if possible one that no country has `taken` yet.

    Arguments
        used  : the colors of the countries shown together with this one
        taken : the colors given to any country so far
    Returns
        a color of PALETTE
    """
    # Step 1: `first_free` returns as soon as it finds a free color
    for color in PALETTE:
        if color not in used and color not in taken:
            return color
    # Step 2: every color is used next to this country: share the one used least
    # often (`.count`), from the end of the palette (far from the default view)
    best = PALETTE[0]
    for color in PALETTE:
        if used.count(color) <= used.count(best):
            best = color
    return best
```

```python
# kind: folded
# @title Data tool: one fixed color per country
def group_colors(names, groups, fixed=None):
    """Give each country a color that no other country in its groups uses, as far as the palette allows.

    Arguments
        names  : every country
        groups : the lists of countries shown together (the menu views)
        fixed  : {country: color} for the textbook's countries, so the default view keeps the book's colors
    Returns
        a dictionary {country: color}
    """
    # Step 1: `fixed or {}` is `fixed` when it is given and an empty dictionary
    # when it is `None`; `dict(...)` copies it, so the original stays unchanged
    colors = dict(fixed or {})
    for name in names:
        if name in colors:
            continue                                # `continue` skips to the next name
        # Step 2: the inner loops collect `used`, the colors of every country
        # that shares a group with `name`
        used = []
        for group in groups:
            if name in group:
                for other in group:
                    if other in colors:
                        used.append(colors[other])
        # Step 3: the first color that none of them uses
        colors[name] = first_free(used, list(colors.values()))
    return colors
```

## The U.S. labor market in the data

### Fig. 1: The U.S. employment-population ratio

```python
# kind: model
# Load the data of Fig. 1: the monthly employment-population ratio.
# `.tail()` shows the last five rows of the table
emp = pd.read_csv(DATA_URL + "fig7-1.csv", parse_dates=["date"])
emp.tail()
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, the U.S. employment-population ratio
# Step 1: `px.area` draws a line and fills the area below it
fig = px.area(
    emp,
    x="date",
    y="emp_pop_ratio",
    hover_name="date",
    labels={"date": "Year", "emp_pop_ratio": "Employment-population ratio (%)"},
    title="More adults work than in 1960, but every recession cuts employment",
)
fig.update_traces(line=dict(color=TEAL, width=2))
# Step 2: the shaded bands: every recession since 1960 (shade_recessions)
shade_recessions(fig, "1960-01-01")
# Step 3: the axes. `tickvals` chooses the numbers printed on an axis (here, no
# label in the bottom-left corner). `rangeslider_visible=True` adds a small copy
# of the chart below the axis: drag its handles to zoom in on a period
fig.update_yaxes(range=[50, 66], tickvals=[52, 56, 60, 64])
fig.update_xaxes(rangeslider_visible=True)
# Step 4: Bolivia's ratio (ILO, ages 15+, annual), hidden until you click it in the
# legend. It lies above this axis, so it gets its own invisible axis, "y2"
emp_bol = bolivia_years("emp_pop")
low, high = emp_bol.value.min(), emp_bol.value.max()
fig.add_trace(
    go.Scatter(
        x=emp_bol.date,
        y=emp_bol.value,
        name=f"Bolivia (ILO, 15+, {low:.0f}-{high:.0f}%, own scale)",
        mode="lines+markers",
        line=dict(color=BOLIVIA_COLOR),
        yaxis="y2",
    )
)
# Step 5: the own axis is this axis (50 to 66) times a factor k, so that 0 sits
# at the same height on both; k puts Bolivia's highest value near the top. The
# legend (only Bolivia) sits inside the empty top-left corner, see-through
k = 1.02 * high / 66
fig.update_layout(
    yaxis2=dict(overlaying="y", visible=False, range=[50 * k, 66 * k]),
    legend=dict(
        x=0.01,
        y=0.99,
        xanchor="left",
        yanchor="top",
        bgcolor="rgba(0,0,0,0)",
    ),
)
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# The key numbers of Fig. 1. `set_index("date")` uses the dates as row labels, so
# `ratio.loc["1960"]` keeps every month of 1960 and `ratio.loc["2009":"2012"]`
# every month from 2009 to 2012
ratio = emp.set_index("date").emp_pop_ratio
crisis = ratio.loc["2009":"2012"]
# `.max()` is the largest value and `.idxmax()` its row label, here the month;
# `:%B %Y` prints a date as "April 2000"
print(f"1960 average:            {ratio.loc['1960'].mean():.1f}%")
print(f"Peak:                    {ratio.max():.1f}% in {ratio.idxmax():%B %Y}")
print(f"December 2006:           {ratio.loc['2006-12-01']:.1f}%")
# the Great Recession: January 2010, and the lowest month of 2009-2012
print(
    f"January 2010:            {ratio.loc['2010-01-01']:.1f}%  "
    f"(lowest 2009-2012: {crisis.min():.1f}% in {crisis.idxmin():%B %Y})"
)
print(
    "Fall, Dec. 2006 to Jan. 2010: "
    f"{ratio.loc['2006-12-01'] - ratio.loc['2010-01-01']:.1f} points"
)
# the Covid-19 low, and the latest month (`.iloc[-1]`: the last value)
print(
    f"Covid low:               {ratio.min():.1f}% in {ratio.idxmin():%B %Y};  "
    f"latest: {ratio.iloc[-1]:.1f}%"
)
```

```python
# kind: model
# Load the ratios of men and women, then average the months of each year.
# `groupby(emp_sex.date.dt.year)` collects the rows of each calendar year, and
# `.mean()` averages them
emp_sex = pd.read_csv(DATA_URL + "emp_pop_by_sex.csv", parse_dates=["date"])
yearly = emp_sex.groupby(emp_sex.date.dt.year)[["men", "women"]].mean()
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, men and women
# Step 1: `y=["men", "women"]` draws one line per column, and the legend names
# the columns
fig = px.line(
    emp_sex,
    x="date",
    y=["men", "women"],
    hover_name="date",
    labels={
        "date": "Year",
        "value": "Employment-population ratio (%)",
        "variable": "Group",
    },
    title="Fewer men and many more women work than in the 1950s",
)
# Step 2: the shaded bands: every recession since 1948
shade_recessions(fig, "1948-01-01")
# Step 3: Bolivia's men and women (ILO, ages 15+, annual), hidden until clicked
for group, dash in [["men", "solid"], ["women", "dot"]]:
    sex = bolivia_years("emp_pop_" + group)
    fig.add_trace(
        go.Scatter(
            x=sex.date,
            y=sex.value,
            name="Bolivia, " + group + " (ILO, ages 15+)",
            mode="lines",
            line=dict(color=BOLIVIA_COLOR, dash=dash),
            legend="legend2",
        )
    )
# Step 4: Bolivia's entries get a second legend inside the empty bottom-right
# corner, see-through, so the chart keeps its size
fig.update_layout(
    legend2=dict(
        x=0.99,
        y=0.01,
        xanchor="right",
        yanchor="bottom",
        bgcolor="rgba(0,0,0,0)",
    )
)
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# Four years of the `yearly` table: `.loc[[1960, 2000, 2019, 2025]]` picks four
# rows by their label
print(yearly.loc[[1960, 2000, 2019, 2025]].round(1))
# women's highest ratio, and its month: `idxmax` gives the row, `date[...]` its date
print(
    f"Women's peak: {emp_sex.women.max():.1f}% in "
    f"{emp_sex.date[emp_sex.women.idxmax()]:%B %Y}"
)
```

```python
# kind: model
# Load the ILO estimates: one row per country and year
world_emp = pd.read_csv(DATA_URL + "emp_pop_countries.csv")
world_emp.head()
```

```python
# kind: model
# The countries of the picker, A to Z, and each country's World Bank region:
# `dict(zip(a, b))` pairs each country with its region
EMP_COUNTRIES = sorted(world_emp.country.unique())
EMP_REGIONS = dict(zip(world_emp.country, world_emp.region))


def emp_pop_latest(names):
    """The rows of the chosen countries, and their ratios in the latest year (Fig. 1).

    Arguments
        names : the countries to show
    Returns
        chosen : their rows of world_emp
        last   : the latest year of those rows
        latest : each country's employment-population ratio in that year
    """
    # Step 1: `.isin(names)` is True for the rows of the chosen countries
    chosen = world_emp[world_emp.country.isin(names)]
    # Step 2: the latest year, and each country's ratio in it (country -> percent)
    last = chosen.year.max()
    latest = chosen[chosen.year == last].set_index("country").emp_pop_ratio
    return chosen, last, latest
```

```python
# kind: drawing
# @title Drawing code: Fig. 1 for any countries, ages 15+
# the website's default view, and one fixed color per country (group_colors)
EMP_SHOWN = ["United States", "Germany", "Japan"]
EMP_COLORS = group_colors(
    EMP_SHOWN + EMP_COUNTRIES,
    region_groups(EMP_REGIONS, EMP_SHOWN),
    BOOK_COLORS,
)


def emp_pop_countries(names=("United States",)):
    """The employment-population ratio, ages 15+, of any countries (ILO estimates).

    Draws Fig. 1 for any countries (inspired by Fig. 7.1 in Jones), with the highest
    and the lowest ratio of the latest year in the title.

    Arguments
        names : the countries to draw
    Returns
        a Plotly figure
    """
    # Step 1: the data (emp_pop_latest); a message when no country is picked
    chosen, last, latest = emp_pop_latest(names)
    if len(chosen) == 0:
        return go.Figure(layout=dict(title="Pick at least one country"))
    # Step 2: the title, the highest ratio first and the lowest second
    title = (
        f"Share of adults with a job in {last}: "
        f"{latest.idxmax()} {latest.max():.1f}%"
    )
    if len(latest) > 1:
        title = title + f", {latest.idxmin()} {latest.min():.1f}%"
    # Step 3: one line per country; `color_discrete_map` gives each line its
    # fixed color
    fig = px.line(
        chosen,
        x="year",
        y="emp_pop_ratio",
        color="country",
        hover_name="country",
        color_discrete_map=EMP_COLORS,
        title=title,
        labels={
            "year": "Year",
            "emp_pop_ratio": "Employed, % of population 15+",
            "country": "Country",
        },
    )
    # Step 4: the U.S. range, or one wider range for countries far from the U.S.
    low, high = 50, 66
    if chosen.emp_pop_ratio.min() < low or chosen.emp_pop_ratio.max() > high:
        low, high = 15, 90
    fig.update_yaxes(range=[low, high])
    # no tick label in the bottom-left corner
    fig.update_xaxes(
        range=[1990, 2026],
        tickvals=[1995, 2000, 2005, 2010, 2015, 2020, 2025],
    )
    return fig
```

```python
# kind: widget
# Fig. 1 with a country picker. `interact` calls emp_pop_countries and redraws the
# figure every time you change the choice. A `SelectMultiple` is a list in which
# you can pick several items: hold Ctrl (Cmd on a Mac) while you click. The `;`
# at the end only hides an extra line of text.
interact(
    emp_pop_countries,
    names=SelectMultiple(options=EMP_COUNTRIES,
                         value=("United States", "Germany", "Japan"), rows=10,
                         description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 1 for every country (pick a region, then a country)
# every country in one chart, with a menu of regions (region_menu)
fig = emp_pop_countries(tuple(EMP_COUNTRIES))
region_menu(fig, EMP_REGIONS, shown=EMP_SHOWN, label="U.S., Germany, Japan")
hide_bolivia(fig)                   # Bolivia waits in the legend of every entry
fig.update_layout(
    title=("Since 2000 the U.S. ratio has fallen, "
           "while Germany's and Japan's have risen")
)
fig.update_yaxes(autorange=True)    # the axis adapts to the countries you add
fig
```

```python
# kind: model
# The ratios as a wide table: `.pivot(...)` turns the long table into one row per
# year and one column per country
ratios = world_emp.pivot(index="year", columns="country", values="emp_pop_ratio")
print(
    ratios.loc[[2000, 2025], ["United States", "Germany", "Japan", "France", "Italy"]]
)
# `.dropna()` drops the empty cells, and `.iloc[[0, 1, 2, -3, -2, -1]]` picks rows
# by position (`-1` is the last): the three lowest and the three highest of 2025
print(ratios.loc[2025].dropna().sort_values().iloc[[0, 1, 2, -3, -2, -1]])
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 2: The U.S. unemployment rate

```python
# kind: model
# Load the data of Fig. 2: the monthly U.S. unemployment rate
unrate = pd.read_csv(DATA_URL + "fig7-2.csv", parse_dates=["date"])
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, the U.S. unemployment rate
# Step 1: the rate as a filled area
fig = px.area(
    unrate,
    x="date",
    y="unemployment_rate",
    hover_name="date",
    labels={"date": "Year", "unemployment_rate": "Unemployment rate (%)"},
    title="Unemployment jumps in every recession and falls slowly afterwards",
)
fig.update_traces(line=dict(color=BLUE, width=2))
# Step 2: the shaded bands: every recession since 1950
shade_recessions(fig, "1950-01-01")
# Step 3: no tick label in the bottom-left corner, and the range slider below
fig.update_yaxes(range=[0, 16], tickvals=[2, 4, 6, 8, 10, 12, 14])
fig.update_xaxes(rangeslider_visible=True)
# Step 4: Bolivia's monthly rate (INE's ECE survey, from October 2015), hidden
# until you click it in the legend
unemp_bol = bolivia_series("unemployment_m")
fig.add_trace(
    go.Scatter(
        x=pd.to_datetime(unemp_bol.date),
        y=unemp_bol.value,
        name="Bolivia (unemployment, INE's ECE survey)",
        mode="lines",
        line=dict(color=BOLIVIA_COLOR),
    )
)
# Step 5: the legend (only Bolivia) inside the empty top-left corner, see-through
fig.update_layout(
    legend=dict(
        x=0.01,
        y=0.99,
        xanchor="left",
        yanchor="top",
        bgcolor="rgba(0,0,0,0)",
    )
)
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# The key numbers of Fig. 2: the rates, with the months as row labels
u = unrate.set_index("date").unemployment_rate
print(
    f"May 2007: {u.loc['2007-05-01']:.1f}%   "
    f"October 2009: {u.loc['2009-10-01']:.1f}%"
)
print(
    f"February 2020: {u.loc['2020-02-01']:.1f}%   "
    f"April 2020: {u.loc['2020-04-01']:.1f}%"
)
# the months after each peak; `after_2009[after_2009 < 4]` keeps the months below
# 4 percent, and `.index[0]` is the first of them
after_2009 = u.loc["2009-11":]
after_2020 = u.loc["2020-05":]
print(f"First month below 4% after 2009:  {after_2009[after_2009 < 4].index[0]:%B %Y}")
print(f"First month below 4% after 2020:  {after_2020[after_2020 < 4].index[0]:%B %Y}")
```

```python
# kind: model
# Step 1: the monthly levels in millions, with the dates as row labels, and the
# unemployment rate computed from them
force = pd.read_csv(DATA_URL + "labor_force.csv", parse_dates=["date"])
force = force.set_index("date")
force["unemployment_rate"] = 100 * force.unemployed / force.labor_force
# Step 2: `.loc[[...]]` picks two rows by their dates (January 2023 and the latest
# month), and `.T` transposes the table: each month becomes a column
last = force.index[-1]
table = force.loc[[pd.Timestamp("2023-01-01"), last]].T
table.columns = ["January 2023", f"{last:%B %Y}"]
# Step 3: the textbook's numbers, for comparison
table["Textbook (Jan. 2023)"] = [266, 166, 160, 5.7, 100, 3.4]
table.round(2)
```

```python
# kind: model
# One percent of the population aged 16 and over, in millions of people
print(
    "1% of the population 16+, January 2023: "
    f"{0.01 * force.loc['2023-01-01', 'population']:.2f} million people"
)
print(
    f"1% of the population 16+, {last:%B %Y}:  "
    f"{0.01 * force.loc[last, 'population']:.2f} million people"
)
```

```python
# kind: model
# Load the monthly rates of 34 OECD countries. `groupby("country").date.min()`
# gives each country's first month; the five latest starts come last
monthly = pd.read_csv(
    DATA_URL + "unemployment_countries_monthly.csv",
    parse_dates=["date"],
)
monthly.groupby("country").date.min().sort_values().tail()
```

```python
# kind: model
# The countries of the picker, A to Z
MONTHLY_COUNTRIES = sorted(monthly.country.unique())
# Bolivia's monthly rate (INE's ECE) is not an OECD series: the charts use a copy
# of the table with Bolivia's rows added at the end (`pd.concat` stacks tables)
BOLIVIA_INE = "Bolivia (INE)"
unemp_bol = bolivia_series("unemployment_m")
monthly_all = pd.concat(
    [
        monthly,
        pd.DataFrame(
            {
                "iso3": "BOL",
                "country": BOLIVIA_INE,
                "date": pd.to_datetime(unemp_bol.date),
                "unemployment_rate": unemp_bol.value,
            }
        ),
    ],
    ignore_index=True,
)


def unemployment_peak(names):
    """The monthly rates of the chosen countries, and the highest of them (Fig. 2).

    Arguments
        names : the countries to show
    Returns
        chosen : their rows of monthly_all
        peak   : the row of the highest rate (its country, date and rate)
    """
    # Step 1: the rows of the chosen countries
    chosen = monthly_all[monthly_all.country.isin(names)]
    if len(chosen) == 0:
        return chosen, None                    # nothing chosen: no peak
    # Step 2: `.idxmax()` gives the row label of the highest rate, and `.loc[...]`
    # picks that whole row, so `peak.country` and `peak.date` say where and when
    peak = chosen.loc[chosen.unemployment_rate.idxmax()]
    return chosen, peak
```

```python
# kind: drawing
# @title Drawing code: Fig. 2 for OECD countries
# the website's default view, and one fixed color per country (group_colors)
MONTHLY_SHOWN = ["United States", "Germany"]
MONTHLY_COLORS = group_colors(
    MONTHLY_SHOWN + MONTHLY_COUNTRIES,
    [MONTHLY_SHOWN, MONTHLY_COUNTRIES],
    BOOK_COLORS,
)
MONTHLY_COLORS[BOLIVIA_INE] = BOLIVIA_COLOR


def unemployment_countries(names=("United States",)):
    """The monthly harmonised unemployment rates of OECD countries.

    Draws Fig. 2 for any OECD countries (inspired by Fig. 7.2 in Jones), with the
    highest rate in the title.

    Arguments
        names : the countries to draw
    Returns
        a Plotly figure
    """
    # Step 1: the data (unemployment_peak); a message when no country is picked
    chosen, peak = unemployment_peak(names)
    if len(chosen) == 0:
        return go.Figure(layout=dict(title="Pick at least one country"))
    # Step 2: one line per country, in its fixed color
    fig = px.line(
        chosen,
        x="date",
        y="unemployment_rate",
        color="country",
        hover_name="country",
        color_discrete_map=MONTHLY_COLORS,
        title=(
            f"Highest rate: {peak.country}, {peak.unemployment_rate:.1f}% "
            f"in {peak.date:%B %Y}"
        ),
        labels={
            "date": "Year",
            "unemployment_rate": "Unemployment rate (%)",
            "country": "Country",
        },
    )
    # Step 3: 0 to 16 percent, widened only for very high rates; the range slider
    high = 16 if chosen.unemployment_rate.max() <= 16 else 30
    fig.update_yaxes(range=[0, high])
    fig.update_xaxes(rangeslider_visible=True)
    return fig
```

```python
# kind: widget
# Fig. 2 with a country picker (hold Ctrl or Cmd to pick several)
interact(
    unemployment_countries,
    names=SelectMultiple(options=MONTHLY_COUNTRIES + [BOLIVIA_INE],
                         value=("United States",), rows=10,
                         description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 2 for 34 OECD countries (click a country in the legend)
# every country in one chart, and Bolivia last; the legend buttons come from
# legend_menu, and Bolivia waits in the legend (hide_bolivia)
fig = unemployment_countries(tuple(MONTHLY_COUNTRIES) + (BOLIVIA_INE,))
legend_menu(fig, MONTHLY_SHOWN, label="U.S. and Germany")
hide_bolivia(fig)
fig.update_layout(
    title="Covid-19 sent U.S. unemployment to 14.8%; Germany's barely moved"
)
fig.update_yaxes(autorange=True)    # the axis adapts to the countries you add
fig
```

```python
# kind: model
# The rates as a wide table: one row per month, one column per country
rates = monthly.pivot(index="date", columns="country", values="unemployment_rate")
print(
    rates.loc[
        "2020-02-01":"2020-05-01", ["United States", "Canada", "Germany", "Japan"]
    ]
)
# the highest rate of Spain and of Greece, and its month
print(rates[["Spain", "Greece"]].max(), rates[["Spain", "Greece"]].idxmax(), sep="\n")
```

```python
# kind: model
# Your turn: try it here

```

## Supply and demand in the labor market

### Fig. 3: The labor market

```python
# kind: drawing
# @title Drawing code: Fig. 3, the labor market
def labor_market(a_d=100.0, b_d=1.0, a_s=10.0, b_s=1.0):
    """Labor supply, labor demand and the equilibrium where they cross.

    Draws Fig. 3 (adapted from Fig. 7.3 in Jones). Once a parameter differs from
    Islandia's, the starting lines stay on the chart as dashed gray lines.

    Arguments
        a_d, b_d : intercept and slope of labor demand, a-bar_d and b-bar_d
        a_s, b_s : intercept and slope of labor supply, a-bar_s and b-bar_s
    Returns
        a Plotly figure
    """
    # Step 1: the equilibrium, equation (3)
    L_star, w_star = equilibrium(a_d, b_d, a_s, b_s)
    # Step 2: the two lines; demand is labeled at its top-left end (`start=True`)
    fig = go.Figure()
    add_curve(fig, labor_supply(L_grid, a_s, b_s), "Lˢ", TEAL)
    add_curve(fig, labor_demand(L_grid, a_d, b_d), "Lᵈ", BLUE, start=True)
    # Step 3: the starting lines in dashed gray, once a parameter has moved
    if (a_d, b_d, a_s, b_s) != (100.0, 1.0, 10.0, 1.0):
        add_curve(fig, labor_supply(L_grid), "", GRAY, "dash")
        add_curve(fig, labor_demand(L_grid), "", GRAY, "dash")
    # Step 4: the equilibrium point, and a title with the wage and employment
    add_point(fig, L_star, w_star, "")
    return market_axes(
        fig,
        f"The labor market clears at w* = {w_star:.1f} and L* = {L_star:.1f}",
    )
```

```python
# kind: widget
# Fig. 3 with sliders. A `FloatSlider` chooses a number between `min` and `max` in
# steps of `step`, starting at `value`; `interact` redraws the figure every time
# you move one
interact(
    labor_market,
    a_d=FloatSlider(value=100, min=80, max=120, step=5,
                    description="demand intercept a_d", style=WIDE),
    b_d=FloatSlider(value=1.0, min=0.75, max=1.5, step=0.25,
                    description="demand slope b_d", style=WIDE),
    a_s=FloatSlider(value=10, min=0, max=30, step=5,
                    description="supply intercept a_s", style=WIDE),
    b_s=FloatSlider(value=1.0, min=0.75, max=1.5, step=0.25,
                    description="supply slope b_s", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 3 with a precomputed slider for the demand intercept
# one picture of Fig. 3 per value of a_d; the slider shows one at a time
slider_figure(
    labor_market,
    "a_d",
    [80, 90, 100, 110, 120],     # the values of a_d
    start=100,
    label="demand intercept a_d",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 4: An income tax at rate τ

```python
# kind: model
def tax_wedge(tau, b_s):
    """The labor market without (A) and with (B) a tax on labor income (Fig. 4).

    Equations (3) and (4): workers keep (1 - tau) w of the wage w that firms pay

    Arguments
        tau : tax rate on labor income
        b_s : slope of labor supply, b-bar_s
    Returns
        L_A, w_A : employment and the wage at A, without the tax
        L_B, w_B : employment and the wage firms pay at B, with the tax
        kept     : the wage workers keep at B, (1 - tau) w_B
    """
    # Step 1: the equilibrium without and with the tax
    L_A, w_A = equilibrium(b_s=b_s)
    L_B, w_B = equilibrium(b_s=b_s, tau=tau)
    # Step 2: what workers keep at B; the gap w_B - kept is the tax per unit of work
    kept = (1 - tau) * w_B
    return L_A, w_A, L_B, w_B, kept
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, an income tax
def income_tax(tau=0.25, b_s=1.0):
    """A tax on labor income shifts labor supply back; the economy moves from A to B.

    Draws Fig. 4 (adapted from Fig. 7.4 in Jones), with the tax wedge as a green bar.

    Arguments
        tau : tax rate on labor income
        b_s : slope of labor supply, b-bar_s
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (tax_wedge)
    L_A, w_A, L_B, w_B, kept = tax_wedge(tau, b_s)
    # Step 2: the taxed supply line (the wage firms must pay is the old one divided
    # by 1 - tau), the old one dashed, and demand
    fig = go.Figure()
    taxed = add_curve(fig, labor_supply(L_grid, b_s=b_s) / (1 - tau), "Lˢ′", TEAL)
    add_curve(fig, labor_supply(L_grid, b_s=b_s), "Lˢ", GRAY, "dash", avoid=taxed)
    add_curve(fig, labor_demand(L_grid), "Lᵈ", BLUE, start=True)
    # Step 3: the points A and B; with no tax, B is the same point as A
    add_point(fig, L_A, w_A, "A")
    if tau > 0:
        add_point(fig, L_B, w_B, "B")
    # Step 4: the green bar at B, from the wage workers keep up to the wage firms pay
    fig.add_trace(
        go.Scatter(
            x=[L_B, L_B],
            y=[kept, w_B],
            mode="lines+markers",
            name="Tax wedge",
            showlegend=True,
            line=dict(color=GREEN, width=6),
        )
    )
    title = (
        f"τ = {tau:.0%}: L′ = {L_B:.1f}, firms pay w′ = {w_B:.1f}, "
        f"workers keep {kept:.1f}"
    )
    return market_axes(fig, title, y_title="Wage paid by firms, w")
```

```python
# kind: widget
# Fig. 4 with sliders for the tax rate and the slope of labor supply
interact(
    income_tax,
    tau=FloatSlider(value=0.25, min=0, max=0.5, step=0.05,
                    description="tax rate τ", style=WIDE),
    b_s=FloatSlider(value=1.0, min=0.5, max=2.0, step=0.25,
                    description="supply slope b_s", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 4 with a precomputed slider for the tax rate
# one picture of Fig. 4 per tax rate
slider_figure(
    income_tax,
    "tau",
    [0.0, 0.1, 0.2, 0.25, 0.3, 0.4, 0.5],     # the values of tau
    start=0.25,
    label="tax rate τ",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 5: A reduction in labor demand

```python
# kind: drawing
# @title Drawing code: Fig. 5, a reduction in labor demand
def demand_fall(shift=20.0, b_s=1.0):
    """Labor demand shifts back by `shift`; the wage and employment both fall.

    Draws Fig. 5 (adapted from Fig. 7.5 in Jones): the economy moves from A to B.

    Arguments
        shift : the fall in labor demand (its intercept falls from 100 to 100 - shift)
        b_s   : slope of labor supply, b-bar_s
    Returns
        a Plotly figure
    """
    # Step 1: the old and the new equilibrium, equation (3)
    L_A, w_A = equilibrium(b_s=b_s)
    L_B, w_B = equilibrium(a_d=100 - shift, b_s=b_s)
    # Step 2: the new demand line, the old one dashed, and supply
    fig = go.Figure()
    after = add_curve(fig, labor_demand(L_grid, 100 - shift), "Lᵈ′", BLUE, start=True)
    add_curve(fig, labor_demand(L_grid), "Lᵈ", GRAY, "dash", start=True, avoid=after)
    add_curve(fig, labor_supply(L_grid, b_s=b_s), "Lˢ", TEAL)
    # Step 3: the points A and B; with no fall, B is the same point as A
    add_point(fig, L_A, w_A, "A")
    if shift > 0:
        add_point(fig, L_B, w_B, "B")
        # a black arrow at L = 60, from the old demand line down to the new one.
        # `add_annotation` with `showarrow=True` draws an arrow from (ax, ay) to
        # (x, y); with `axref="x"` and `ayref="y"` both points are in axis units
        fig.add_annotation(
            x=60,
            y=labor_demand(60, 100 - shift) + 1,
            ax=60,
            ay=labor_demand(60) - 1,
            xref="x",
            yref="y",
            axref="x",
            ayref="y",
            text="",
            showarrow=True,
            arrowhead=3,
            arrowwidth=2,
            arrowcolor="black",
        )
    return market_axes(
        fig,
        (
            f"Demand falls by {shift:.0f}: w {w_A:.1f} → {w_B:.1f}, "
            f"L {L_A:.1f} → {L_B:.1f}"
        ),
    )
```

```python
# kind: widget
# Fig. 5 with sliders for the fall in labor demand and the slope of labor supply
interact(
    demand_fall,
    shift=FloatSlider(value=20, min=0, max=40, step=5,
                      description="fall in labor demand", style=WIDE),
    b_s=FloatSlider(value=1.0, min=0.5, max=2.0, step=0.25,
                    description="supply slope b_s", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 5 with a precomputed slider for the fall in labor demand
# one picture of Fig. 5 per size of the fall
slider_figure(
    demand_fall,
    "shift",
    [0, 10, 20, 30, 40],     # the values of shift
    start=20,
    label="fall in labor demand",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 6: A reduction in labor demand with wage rigidity

```python
# kind: model
def rigid_wage(shift):
    """Employment after a fall in labor demand: flexible and rigid wage (Fig. 6).

    Equations (3) and (5): with a flexible wage the market clears again at B; with a
    rigid wage w-bar = w*, firms hire L'' = ((a_d - shift) - w-bar) / b_d, point C

    Arguments
        shift : the fall in labor demand
    Returns
        L_A, w_bar : employment and the wage before the fall (A); w* sets w-bar
        L_B, w_B   : employment and the wage with a flexible wage (B)
        L_C        : employment with the rigid wage (C)
        jobless    : the people who want to work at w-bar but have no job
    """
    # Step 1: A, the old equilibrium, sets the rigid wage w-bar
    L_A, w_bar = equilibrium()
    # Step 2: B, with a flexible wage; C, firms' demand at w-bar
    L_B, w_B = equilibrium(a_d=100 - shift)
    L_C = demand_at_wage(w_bar, a_d=100 - shift)
    # Step 3: want to work at w-bar (labor supply), minus the jobs at C
    jobless = supply_at_wage(w_bar) - L_C
    return L_A, w_bar, L_B, w_B, L_C, jobless
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, a reduction in labor demand with wage rigidity
def wage_rigidity(shift=20.0, wage="rigid"):
    """Labor demand falls; with a rigid wage w-bar the economy moves to C, not to B.

    Draws Fig. 6 (adapted from Fig. 7.6 in Jones).

    Arguments
        shift : the fall in labor demand
        wage  : "rigid" (point C, with the jobless gap) or "flexible" (point B)
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (rigid_wage)
    L_A, w_bar, L_B, w_B, L_C, jobless = rigid_wage(shift)
    # Step 2: the new demand line, the old one dashed, and supply; the point A
    fig = go.Figure()
    after = add_curve(fig, labor_demand(L_grid, 100 - shift), "Lᵈ′", BLUE, start=True)
    add_curve(fig, labor_demand(L_grid), "Lᵈ", GRAY, "dash", start=True, avoid=after)
    add_curve(fig, labor_supply(L_grid), "Lˢ", TEAL)
    add_point(fig, L_A, w_bar, "A")
    # Step 3, rigid wage: the point C, and a green bar from C to A at w-bar
    # (with no fall, C is the same point as A)
    if wage == "rigid":
        if shift > 0:
            add_point(fig, L_C, w_bar, "C")
        fig.add_trace(
            go.Scatter(
                x=[L_C, L_A],
                y=[w_bar, w_bar],
                mode="lines",
                name="Want a job, cannot find one",
                showlegend=True,
                line=dict(color=GREEN, width=6),
            )
        )
        title = (
            f"Rigid wage w̄ = {w_bar:.1f}: L″ = {L_C:.1f} "
            f"(flexible: L′ = {L_B:.1f}); jobless gap {jobless:.1f}"
        )
    # Step 3, flexible wage: the point B (with no fall, the same point as A)
    else:
        if shift > 0:
            add_point(fig, L_B, w_B, "B")
        title = (
            f"Flexible wage: the wage falls to w′ = {w_B:.1f} "
            f"and employment to L′ = {L_B:.1f}"
        )
    return market_axes(fig, title)
```

```python
# kind: widget
# Fig. 6 with a slider and two buttons. `ToggleButtons` shows one button per
# option, and wage_rigidity receives the text of the chosen button
interact(
    wage_rigidity,
    shift=FloatSlider(value=20, min=0, max=40, step=5,
                      description="fall in labor demand", style=WIDE),
    wage=ToggleButtons(options=["rigid", "flexible"], value="rigid",
                       description="wage"),
);
```

```python
# kind: website
# @title Website version: Fig. 6 (rigid wage) with a precomputed slider for the fall
# one picture of Fig. 6 per size of the fall, with the rigid wage
slider_figure(
    wage_rigidity,
    "shift",
    [0, 10, 20, 30, 40],     # the values of shift
    start=20,
    label="fall in labor demand",
)
```

```python
# kind: model
def bathtub_simulation(s, f):
    """The bathtub model: 60 months of unemployment, starting at 10 percent.

    Equation (6) once a month, E + U = L-bar and U' = U + s E - f U, and the
    natural rate of equation (7), u* = s / (f + s)

    Arguments
        s : monthly job separation rate, s-bar
        f : monthly job finding rate, f-bar
    Returns
        path   : a table with the month (0 to 60) and the unemployment rate (percent)
        u_star : the natural rate of unemployment, in percent
    """
    # Step 1: the labor force and the unemployed (only their ratio matters)
    L_bar, U = 100.0, 10.0
    # Step 2: `range(61)` counts 0, 1, ..., 60, one step per month. Each pass
    # stores the month and the current rate with `.append` (which adds one item to
    # the end of a list), then applies equation (6) once
    months, rates = [], []
    for t in range(61):
        months.append(t)
        rates.append(100 * U / L_bar)
        E = L_bar - U                          # the labor force: E + U = L_bar
        U = U + s * E - f * U                  # equation (6)
    # Step 3: the natural rate, equation (7), and the path as a table
    u_star = 100 * s / (f + s)
    path = pd.DataFrame({"month": months, "rate": rates})
    return path, u_star
```

```python
# kind: drawing
# @title Drawing code: the bathtub model of unemployment
def bathtub_path(s=0.01, f=0.20):
    """Unemployment month by month, and the natural rate it settles at.

    Draws the bathtub figure of this section (our own figure: the textbook draws none
    for Section 7.4), with the natural rate u* as a dashed line.

    Arguments
        s : monthly job separation rate, s-bar
        f : monthly job finding rate, f-bar
    Returns
        a Plotly figure
    """
    # Step 1: the simulation (bathtub_simulation)
    path, u_star = bathtub_simulation(s, f)
    # Step 2: the path, and the natural rate as a dashed line
    fig = px.line(
        path,
        x="month",
        y="rate",
        hover_name="month",
        labels={
            "month": "Months from the start",
            "rate": "Unemployment rate (percent)",
        },
        title=(
            f"s = {s:.3f}, f = {f:.2f}: unemployment settles at "
            f"u* = s/(f+s) = {u_star:.1f}%"
        ),
    )
    fig.update_traces(line=dict(color=BLUE, width=3))
    fig.add_hline(y=u_star, line_dash="dash", line_color=GRAY)
    # Step 3: one tick a year (no label in the bottom-left corner), and 0 to 25%
    fig.update_xaxes(tickvals=[12, 24, 36, 48, 60])
    fig.update_yaxes(range=[0, 25])
    return fig
```

```python
# kind: widget
# The bathtub model with sliders. `interact_manual` adds a button, so nothing
# happens until you press it; `.options(manual_name=...)` sets the button's label
run_bathtub = interact_manual.options(manual_name="Run the bathtub")
run_bathtub(
    bathtub_path,
    s=FloatSlider(value=0.01, min=0.005, max=0.03, step=0.005,
                  description="job separation rate s", style=WIDE),
    f=FloatSlider(value=0.2, min=0.1, max=0.5, step=0.05,
                  description="job finding rate f", style=WIDE),
);
```

```python
# kind: website
# @title Website version: the bathtub model with a precomputed slider for the rate f
# one picture per job finding rate
slider_figure(
    bathtub_path,
    "f",
    [0.1, 0.15, 0.2, 0.3, 0.4, 0.5],     # the values of f
    start=0.2,
    label="job finding rate f",
)
```

```python
# kind: model
# The natural rate, equation (7), for three pairs of rates: the textbook's, and
# two with firing costs; `:<6` pads a number to 6 characters, so the columns line up
for s, f in [[0.01, 0.20], [0.008, 0.20], [0.008, 0.15]]:
    print(f"s = {s:<6} f = {f:<5} natural rate u* = {100 * s / (f + s):.2f}%")
```

```python
# kind: model
# Your turn: try it here

```

## Unemployment around the world

### Fig. 7: Unemployment in the United States, Europe and Japan

```python
# kind: model
# Load the data of Fig. 7, and give the columns the economies' names
unemp = pd.read_csv(DATA_URL + "fig7-7.csv")
unemp = unemp.rename(
    columns={
        "unrate_us": "United States",
        "unrate_europe": "Europe",
        "unrate_japan": "Japan",
    }
)
unemp.head(7)
```

```python
# kind: model
def rates_in(year):
    """The unemployment rates of the three economies in one year (Fig. 7).

    Arguments
        year : the year, 1955 to 2025
    Returns
        the row of unemp for that year (its columns are the three economies)
    """
    # `unemp[unemp.year == year]` keeps the rows where the condition is true, and
    # `.iloc[0]` takes the first of them
    return unemp[unemp.year == year].iloc[0]
```

```python
# kind: drawing
# @title Drawing code: Fig. 7, unemployment in three economies
def unemployment_in(year=2022):
    """Unemployment in the U.S., Europe and Japan, with one year's rates in the title.

    Draws Fig. 7 (inspired by Fig. 7.7 in Jones).

    Arguments
        year : the year marked by the dotted line and reported in the title
    Returns
        a Plotly figure
    """
    # Step 1: the year's three rates (rates_in)
    row = rates_in(year)
    # Step 2: one line per economy
    fig = px.line(
        unemp,
        x="year",
        y=["United States", "Europe", "Japan"],
        labels={
            "year": "Year",
            "value": "Unemployment rate (percent)",
            "variable": "Economy",
        },
    )
    # Step 2b: Bolivia's rate (INE surveys), hidden until you click it in the legend
    unemp_bol = bolivia_series("unemployment_a")
    fig.add_trace(
        go.Scatter(
            x=unemp_bol.date.astype(int),
            y=unemp_bol.value,
            name="Bolivia (INE)",
            mode="lines",
            line=dict(color=BOLIVIA_COLOR),
        )
    )
    hide_bolivia(fig)
    # Step 3: `add_vline` draws a vertical line at the chosen year
    fig.add_vline(x=year, line_dash="dot", line_color=GRAY)
    fig.update_yaxes(range=[0, 14])
    # Step 4: the title reports the three rates; one hover box for all three lines
    fig.update_layout(
        title=(
            f"{year}: U.S. {row['United States']:.1f}%, Europe {row['Europe']:.1f}%, "
            f"Japan {row['Japan']:.1f}%"
        ),
        hovermode="x unified",
    )
    return fig
```

```python
# kind: widget
# Fig. 7 with a menu. A `Dropdown` is a menu: unemployment_in receives the year you
# pick, 1960 to 2025
interact(
    unemployment_in,
    year=Dropdown(options=list(range(1960, 2026)), value=2022, description="year",
                  style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 7 with a precomputed slider for the year
# one picture of Fig. 7 per year
fig = slider_figure(
    unemployment_in,
    "year",
    [1960, 1975, 1985, 1995, 2013, 2020, 2022, 2025],     # the years
    start=2022,
    label="year",
)
# Bolivia's line waits in the legend in every year (hide_bolivia_steps)
hide_bolivia_steps(fig)
fig
```

```python
# kind: model
# The key numbers: average rates before 1975 and since 1985 (`&` means "and":
# both conditions must be true)
early = unemp[(unemp.year >= 1960) & (unemp.year <= 1975)]
late = unemp[unemp.year >= 1985]
print(
    "Average 1960-1975:",
    early[["United States", "Europe", "Japan"]].mean().round(2).to_dict(),
)
print(
    "Average 1985-2025:",
    late[["United States", "Europe", "Japan"]].mean().round(2).to_dict(),
)
# the years in which Europe, or Japan, had a higher rate than the U.S.
print(
    "First year with Europe above the U.S.:",
    unemp[unemp["Europe"] > unemp["United States"]].year.min(),
)
print(
    "Japan above the U.S. in:",
    unemp[unemp["Japan"] > unemp["United States"]].year.tolist(),
)
```

```python
# kind: model
# Load the annual rates of 42 countries and the euro area, and look at Germany
# around reunification (rows 29 to 32 of its series)
ameco = pd.read_csv(DATA_URL + "unemployment_countries.csv")
ameco[ameco.country == "Germany"].iloc[29:33]
```

```python
# kind: model
# The economies of the picker, A to Z, and the textbook's three
AMECO_COUNTRIES = sorted(ameco.country.unique())
BOOK_ECONOMIES = ("Euro area (12 countries)", "Japan", "United States")
# Bolivia's annual rate (INE surveys) is not in AMECO: the charts use a copy of the
# table with Bolivia's rows added at the end
unemp_bol = bolivia_series("unemployment_a")
ameco_all = pd.concat(
    [
        ameco,
        pd.DataFrame(
            {
                "iso3": "BOL",
                "country": BOLIVIA_INE,
                "year": unemp_bol.date.astype(int),
                "unemployment_rate": unemp_bol.value,
            }
        ),
    ],
    ignore_index=True,
)


def long_run_averages(names):
    """The rows of the chosen economies, and their average rates since 1985 (Fig. 7).

    Arguments
        names : the economies to show
    Returns
        chosen  : their rows of ameco_all
        average : each economy's average rate 1985-2025, from the lowest to the highest
    """
    # Step 1: the rows of the chosen economies
    chosen = ameco_all[ameco_all.country.isin(names)]
    if len(chosen) == 0:
        return chosen, None                    # nothing chosen: no averages
    # Step 2: one column per economy; `.loc[1985:2025]` keeps the rows from 1985 to
    # 2025, `.mean()` averages each column, and `.sort_values()` sorts the averages
    wide = chosen.pivot(index="year", columns="country", values="unemployment_rate")
    average = wide.loc[1985:2025].mean().sort_values()
    return chosen, average
```

```python
# kind: drawing
# @title Drawing code: Fig. 7 for any economies
# the website's default view, and one fixed color per economy (group_colors)
AMECO_SHOWN = list(BOOK_ECONOMIES) + ["Spain", "South Korea"]
AMECO_COLORS = group_colors(
    AMECO_SHOWN + AMECO_COUNTRIES,
    [AMECO_SHOWN, AMECO_COUNTRIES],
    BOOK_COLORS,
)
AMECO_COLORS[BOLIVIA_INE] = BOLIVIA_COLOR


def unemployment_long_run(names=BOOK_ECONOMIES):
    """Annual unemployment rates of any of 42 countries and the euro area.

    Draws Fig. 7 for any economies (inspired by Fig. 7.7 in Jones), with the highest
    and the lowest average since 1985 in the title.

    Arguments
        names : the economies to draw
    Returns
        a Plotly figure
    """
    # Step 1: the data (long_run_averages); a message when nothing is picked
    chosen, average = long_run_averages(names)
    if len(chosen) == 0:
        return go.Figure(layout=dict(title="Pick at least one country"))
    # Step 2: the title; `.index[-1]` is the highest average, `.index[0]` the lowest
    title = f"Average 1985–2025: {average.index[-1]} {average.iloc[-1]:.1f}%"
    if len(average) > 1:
        title = title + (
            f" (highest), {average.index[0]} {average.iloc[0]:.1f}% (lowest)"
        )
    # Step 3: one line per economy, in its fixed color
    fig = px.line(
        chosen,
        x="year",
        y="unemployment_rate",
        color="country",
        hover_name="country",
        color_discrete_map=AMECO_COLORS,
        title=title,
        labels={
            "year": "Year",
            "unemployment_rate": "Unemployment rate (percent)",
            "country": "Economy",
        },
    )
    # Step 4: 0 to 14 percent, widened only for very high rates; no tick label in
    # the bottom-left corner; one hover box for all lines
    high = 14 if chosen.unemployment_rate.max() <= 14 else 40
    fig.update_yaxes(range=[0, high])
    fig.update_xaxes(tickvals=[1970, 1980, 1990, 2000, 2010, 2020])
    fig.update_layout(hovermode="x unified")
    return fig
```

```python
# kind: widget
# Fig. 7 with a picker of economies (hold Ctrl or Cmd to pick several)
interact(
    unemployment_long_run,
    names=SelectMultiple(options=AMECO_COUNTRIES + [BOLIVIA_INE],
                         value=BOOK_ECONOMIES, rows=10,
                         description="economies", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 7 for 43 economies (click a country in the legend)
# every economy in one chart, and Bolivia last; the legend buttons come from
# legend_menu, and Bolivia waits in the legend (hide_bolivia)
fig = unemployment_long_run(tuple(AMECO_COUNTRIES) + (BOLIVIA_INE,))
legend_menu(fig, AMECO_SHOWN, label="Textbook view + Spain, South Korea")
hide_bolivia(fig)
fig.update_layout(
    title=("Since 1985 unemployment averaged 16.6% in Spain, "
           "3.5% in Japan and South Korea"),
    hovermode="closest",
)
fig.update_yaxes(autorange=True)    # the axis adapts to the countries you add
fig
```

```python
# kind: model
# The rates as a wide table: one row per year, one column per economy
yearly_rates = ameco.pivot(index="year", columns="country", values="unemployment_rate")
print(
    yearly_rates.loc[[1975, 1985, 1994, 2013, 2025], ["Spain", "Switzerland", "Norway"]]
)
# the averages since 1985, sorted: the five lowest and the three highest
print(
    yearly_rates.loc[1985:2025].mean().sort_values().round(1)
    .iloc[[0, 1, 2, 3, 4, -3, -2, -1]]
)
```

```python
# kind: model
# Table 7.2. Step 1: the file, and the textbook's seven countries
hours = pd.read_csv(DATA_URL + "hours_per_person.csv")
countries = [
    "United States", "Italy", "France", "Germany", "U.K.", "Japan", "South Korea",
]
# Step 2: `.pivot(index="country", columns="year", values=...)` gives one row per
# country and one column per year; `.loc[countries, [1960, 1990, 2019]]` keeps
# the seven countries and three years
pwt10 = hours.pivot(index="country", columns="year", values="hours_pwt10")
pwt10 = pwt10.loc[countries, [1960, 1990, 2019]]
pwt11 = hours.pivot(index="country", columns="year", values="hours_pwt11")
pwt11 = pwt11.loc[countries, [1960, 1990, 2019, 2023]]
# Step 3: both versions, then the average of the four European countries in 2019
# (`.loc['Italy':'U.K.', 2019]` takes the rows from Italy to the U.K.)
print("PWT 10.01 (the textbook's table):")
print(pwt10.round(0))
print("\nPWT 11.0 (latest version):")
print(pwt11.round(1))
print(
    f"\nEurope (four countries) in 2019: PWT 10.01 "
    f"{pwt10.loc['Italy':'U.K.', 2019].mean():.1f}, "
    f"PWT 11.0 {pwt11.loc['Italy':'U.K.', 2019].mean():.1f}"
)
```

```python
# kind: model
# Your turn: try it here

```

## The rising return to education

### Fig. 8: College versus high school wages and employment

```python
# kind: model
# Load the data of Fig. 8: the college premium and the college share, by year
college = pd.read_csv(DATA_URL + "fig7-8.csv")
college.tail()
```

```python
# kind: model
# The log version computed from the percent version: 100 ln(1 + gap)
check = 100 * np.log(1 + college.college_premium_pct / 100)
# the largest gap between the two (`.abs()`: the absolute value)
print(
    "Largest difference between the two versions: "
    f"{(check - college.college_premium_log_pct).abs().max():.2f} log points"
)
```

```python
# kind: model
# Readable column names for the legend: `.rename(columns={old: new})`
named = college.rename(
    columns={
        "college_premium_log_pct": "College wage premium (log points)",
        "college_share_employment_pct": "Share of employment with a college degree",
    }
)
```

```python
# kind: drawing
# @title Drawing code: Fig. 8, the college premium and the college share
# Step 1: one line per column, blue and teal
fig = px.line(
    named,
    x="year",
    y=[
        "College wage premium (log points)",
        "Share of employment with a college degree",
    ],
    hover_name="year",
    color_discrete_sequence=[BLUE, TEAL],
    labels={"year": "Year", "value": "Percent"},
    title="College graduates became more numerous and better paid at the same time",
)
# Step 2: 0 to 60 percent, the legend below the chart, one hover box for both lines
fig.update_yaxes(range=[0, 60])
fig.update_layout(
    legend=dict(orientation="h", y=-0.2, yanchor="top"),
    legend_title_text="",
    hovermode="x unified",
)
# Step 3: Bolivia's premium (a proxy: hourly earnings of all employees, INE's
# survey via the ILO), hidden until clicked. It lies above this axis, so it gets
# its own invisible axis "y2" (its range is set in Step 4)
premium_bol = bolivia_series("college_premium")
low, high = premium_bol.value.min(), premium_bol.value.max()
fig.add_trace(
    go.Scatter(
        x=premium_bol.date.astype(int),
        y=premium_bol.value,
        name=f"Bolivia (premium, proxy, {low:.0f}-{high:.0f} log points, own scale)",
        mode="lines+markers",
        line=dict(color=BOLIVIA_COLOR),
        yaxis="y2",
        legend="legend2",
    )
)
# Step 4: own axis = this axis (0 to 60) times k, so 0 is at the same height; a
# second, see-through legend in the empty top-left corner keeps the legend below
k = 1.02 * high / 60
fig.update_layout(
    yaxis2=dict(overlaying="y", visible=False, range=[0, 60 * k]),
    legend2=dict(
        x=0.01,
        y=0.99,
        xanchor="left",
        yanchor="top",
        bgcolor="rgba(0,0,0,0)",
    ),
)
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# The key numbers of Fig. 8, with the years as row labels
c = college.set_index("year")
print(
    c.loc[
        [1979, 1990, 2000, 2020, 2025],
        ["college_premium_log_pct", "college_share_employment_pct"],
    ].round(1)
)
print(
    f"Highest premium: {c.college_premium_log_pct.max():.1f} log points "
    f"in {c.college_premium_log_pct.idxmax()}"
)
```

```python
# kind: model
# Load the OECD file, and look at the last four U.S. rows
oecd_college = pd.read_csv(DATA_URL + "college_premium_countries.csv")
oecd_college[oecd_college.country == "United States"].tail(4)
```

```python
# kind: model
# The countries with earnings data, A to Z. `.dropna(subset=[...])` drops the rows
# where that column is empty
PREMIUM_COUNTRIES = sorted(
    oecd_college.dropna(subset=["premium_log_points"]).country.unique()
)
# Bolivia's premium, a proxy from INE's survey via the ILO (all employees): the
# line chart uses a copy of the table with Bolivia's rows added at the end
BOLIVIA_PROXY = "Bolivia (proxy)"
premium_bol = bolivia_series("college_premium")
college_all = pd.concat(
    [
        oecd_college,
        pd.DataFrame(
            {
                "iso3": "BOL",
                "country": BOLIVIA_PROXY,
                "year": premium_bol.date.astype(int),
                "premium_log_points": premium_bol.value,
            }
        ),
    ],
    ignore_index=True,
)
```

```python
# kind: model
def latest_premiums(names):
    """The chosen countries' college premiums, and the latest one of each (Fig. 8).

    Arguments
        names : the countries to show
    Returns
        chosen : their rows of college_all that have a premium
        latest : each country's premium in its latest year, from the lowest
    """
    # Step 1: the rows of the chosen countries that have a premium
    chosen = college_all[college_all.country.isin(names)]
    chosen = chosen.dropna(subset=["premium_log_points"])
    if len(chosen) == 0:
        return chosen, None                    # nothing chosen: no premiums
    # Step 2: `.groupby("country").last()` keeps the last row of each country, its
    # latest year; then sort the premiums from the lowest to the highest
    latest = chosen.groupby("country").last().premium_log_points.sort_values()
    return chosen, latest
```

```python
# kind: drawing
# @title Drawing code: Fig. 8 for OECD countries
# one fixed color per country; every line can be on at once ("All lines")
PREMIUM_COLORS = group_colors(PREMIUM_COUNTRIES, [PREMIUM_COUNTRIES], BOOK_COLORS)
PREMIUM_COLORS[BOLIVIA_PROXY] = BOLIVIA_COLOR


def premium_countries(names=("United States",)):
    """The college premium of any countries (log points, full-time workers 25-64).

    Draws Fig. 8 for any OECD countries (inspired by Fig. 7.8 in Jones), with the
    highest and the lowest latest premium in the title.

    Arguments
        names : the countries to draw
    Returns
        a Plotly figure
    """
    # Step 1: the data (latest_premiums); a message when no country is picked
    chosen, latest = latest_premiums(names)
    if len(chosen) == 0:
        return go.Figure(layout=dict(title="Pick at least one country"))
    # Step 2: the title, the highest premium first and the lowest second
    title = (
        f"College premium, latest year: {latest.index[-1]} "
        f"{latest.iloc[-1]:.0f} log points"
    )
    if len(latest) > 1:
        title = title + f", {latest.index[0]} {latest.iloc[0]:.0f}"
    # Step 3: one line per country, with a marker at each year of data
    fig = px.line(
        chosen,
        x="year",
        y="premium_log_points",
        color="country",
        hover_name="country",
        markers=True,
        color_discrete_map=PREMIUM_COLORS,
        title=title,
        labels={
            "year": "Year",
            "premium_log_points": "College premium (log points)",
            "country": "Country",
        },
    )
    # Step 4: 0 to 70, widened only for very high premiums; no tick label in the
    # bottom-left corner
    high = 70 if chosen.premium_log_points.max() <= 70 else 130
    fig.update_yaxes(range=[0, high])
    fig.update_xaxes(range=[1999, 2026], tickvals=[2005, 2010, 2015, 2020, 2025])
    return fig
```

```python
# kind: widget
# Fig. 8 with a country picker (hold Ctrl or Cmd to pick several)
interact(
    premium_countries,
    names=SelectMultiple(options=PREMIUM_COUNTRIES + [BOLIVIA_PROXY],
                         value=("United States",), rows=10,
                         description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 8 for 38 countries (click a country in the legend)
# every country in one chart, and Bolivia last; the legend buttons come from
# legend_menu, and Bolivia waits in the legend (hide_bolivia)
fig = premium_countries(tuple(PREMIUM_COUNTRIES) + (BOLIVIA_PROXY,))
legend_menu(fig, ["United States"], label="United States only")
hide_bolivia(fig)
fig.update_layout(
    title="The U.S. college premium is among the highest of the rich countries"
)
fig.update_yaxes(autorange=True)    # the axis adapts to the countries you add
fig
```

```python
# kind: model
# Step 1: each country's latest premium and latest share of adults with a degree
premium = oecd_college.dropna(subset=["premium_log_points"]).groupby("country").last()
share = oecd_college.dropna(subset=["bachelor_share"]).groupby("country").last()
# Step 2: `pd.concat([...], axis=1)` puts the two columns side by side, matching
# the rows by their label (the country); `.reset_index()` makes the country a column
latest_both = pd.concat([premium.premium_log_points, share.bachelor_share], axis=1)
latest_both = latest_both.dropna().reset_index()
```

```python
# kind: drawing
# @title Drawing code: Fig. 8, the premium against the share of graduates
# one teal point per country
fig = px.scatter(
    latest_both,
    x="bachelor_share",
    y="premium_log_points",
    hover_name="country",
    color_discrete_sequence=[TEAL],
    labels={
        "bachelor_share": "Adults 25-64 with a bachelor's or higher degree (%)",
        "premium_log_points": "College premium (log points)",
    },
    title="Where graduates are scarce, they earn much more",
)
fig.update_traces(marker=dict(size=10))
# Bolivia's latest premium and share (a proxy, INE's survey via the ILO), a red
# ring that waits in the legend; `.iloc[-1]` is the latest year of each series
share_bol = bolivia_series("bachelor_share")
fig.add_trace(
    go.Scatter(
        x=[share_bol.value.iloc[-1]],
        y=[premium_bol.value.iloc[-1]],
        name="Bolivia (ILO, proxy)",
        mode="markers",
        marker=dict(symbol="circle-open-dot", size=16, color=BOLIVIA_COLOR),
    )
)
# the legend (only Bolivia) inside the empty top-right corner, see-through
fig.update_layout(
    legend=dict(
        x=0.99,
        y=0.99,
        xanchor="right",
        yanchor="top",
        bgcolor="rgba(0,0,0,0)",
    )
)
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# `.corr(...)` is the correlation of two columns: -1 to 1, negative when one tends
# to be low where the other is high
print(
    f"{len(latest_both)} countries; correlation: "
    f"{latest_both.bachelor_share.corr(latest_both.premium_log_points):.2f}"
)
```

```python
# kind: model
def pdv(payment, R, years):
    """The present value of a payment received every year, starting today.

    Equation (10), computed as a sum: payment / (1 + R)^t for t = 0, ..., years - 1

    Arguments
        payment : the yearly payment, in dollars
        R       : the interest rate
        years   : the number of yearly payments
    Returns
        the present discounted value of the stream, in dollars
    """
    # the loop adds one discounted payment per year, so we can check the formula;
    # `**` is a power: `(1 + R) ** t` is (1 + R)^t
    total = 0.0
    for t in range(years):                       # t = 0 is today, t = 1 next year, ...
        total = total + payment / (1 + R) ** t
    return total


# Four examples; `:,.0f` prints a number with thousands separators, no decimals
print(f"$1,000 in 5 years at R = 10%:          ${1000 / 1.10 ** 5:,.0f}")
print(f"$100 a year for 20 years at R = 10%:   ${pdv(100, 0.10, 20):,.0f}")
a = 1 / 1.10                                     # the discount factor of equation (10)
print(f"... and with the formula (10):         ${100 * (1 - a ** 20) / (1 - a):,.0f}")
print(f"$100,000 a year for 45 years at 3%:   ${pdv(100_000, 0.03, 45):,.0f}")
print(f"$30,000 a year for 45 years at 3%:    ${pdv(30_000, 0.03, 45):,.0f}")
```

```python
# kind: model
# One bar per year: a wage of 100,000 dollars received t years from now is worth
# 100,000 / 1.03^t today (equation 9). `np.arange(45)` gives 0, 1, ..., 44
years = np.arange(45)
today = pd.DataFrame({"year": years, "value": 100_000 / 1.03 ** years})
```

```python
# kind: drawing
# @title Drawing code: the value today of 45 years of wages
# one teal bar per year; the title reports their sum, the value of the working life
fig = px.bar(
    today,
    x="year",
    y="value",
    hover_name="year",
    color_discrete_sequence=[TEAL],
    labels={"year": "Years from today", "value": "Value today (dollars)"},
    title=(
        "45 years of 100,000-dollar wages at R = 3% are worth "
        f"{today.value.sum():,.0f} dollars today"
    ),
)
fig.update_xaxes(tickvals=[10, 20, 30, 40])       # no label in the bottom-left corner
fig.show()
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 9: Understanding the rising return to education

```python
# kind: model
def college_premium(shift_d, shift_s):
    """The college wage and the premium over high school, before and after the shifts.

    Equation (3) for each market; the wage change follows equation (11). The high
    school market is Islandia's; the college market has demand w = (90 + shift_d)
    - 0.4 L and supply w = (30 - shift_s) + 0.6 L (Figs. 9 and 13).

    Arguments
        shift_d : how far college labor demand shifts out
        shift_s : how far college labor supply shifts out
    Returns
        w_hs           : the high school wage
        w_1, w_2       : the college wage before and after the shifts
        premium_1, premium_2 : the college premium before and after (0.2 = 20%)
    """
    # Step 1: the high school wage, and the college wage before and after
    w_hs = equilibrium()[1]
    w_1 = equilibrium(a_d=90.0, b_d=0.4, a_s=30.0, b_s=0.6)[1]
    w_2 = equilibrium(a_d=90.0 + shift_d, b_d=0.4, a_s=30.0 - shift_s, b_s=0.6)[1]
    # Step 2: the premium: how much more college graduates earn, as a share
    premium_1 = w_1 / w_hs - 1
    premium_2 = w_2 / w_hs - 1
    return w_hs, w_1, w_2, premium_1, premium_2
```

```python
# kind: drawing
# @title Drawing code: Figs. 9 and 13, the college labor market
def college_market(fig, shift_d, shift_s, row=None, col=None):
    """The college labor market before (*) and after (**) both curves shift.

    Draws panel (b) of Fig. 9 and Fig. 13 (adapted from Figs. 7.9b and 7.13 in
    Jones): the curves before the shifts dashed gray, the curves after them solid.

    Arguments
        fig      : the figure to draw on
        shift_d  : how far college labor demand shifts out
        shift_s  : how far college labor supply shifts out
        row, col : the panel to draw in (None: the only panel)
    Returns
        w_1, w_2 : the college wage before and after the shifts
    """
    # Step 1: the equilibrium before and after the shifts, equation (3)
    L_1, w_1 = equilibrium(a_d=90.0, b_d=0.4, a_s=30.0, b_s=0.6)
    L_2, w_2 = equilibrium(a_d=90.0 + shift_d, b_d=0.4, a_s=30.0 - shift_s, b_s=0.6)
    # Step 2: the new curves solid, the old ones dashed gray
    supply = add_curve(
        fig, labor_supply(L_grid, 30.0 - shift_s, 0.6), "Lˢ′", TEAL, "solid", row, col
    )
    demand = add_curve(
        fig, labor_demand(L_grid, 90.0 + shift_d, 0.4), "Lᵈ′", BLUE, "solid", row, col,
        start=True,
    )
    add_curve(fig, labor_supply(L_grid, 30.0, 0.6), "Lˢ", GRAY, "dash", row, col,
              avoid=supply)
    add_curve(fig, labor_demand(L_grid, 90.0, 0.4), "Lᵈ", GRAY, "dash", row, col,
              start=True, avoid=demand)
    # Step 3: the two equilibria. `a or b` is true when at least one of the two is
    # true; with no shifts, ** is the same point as *
    add_point(fig, L_1, w_1, "*", row, col)
    if shift_d > 0 or shift_s > 0:
        add_point(fig, L_2, w_2, "**", row, col)
    return w_1, w_2
```

```python
# kind: drawing
# @title Drawing code: Fig. 9, understanding the rising return to education
def rising_return(shift_d=15.0, shift_s=10.0):
    """(a) The high school market is unchanged; (b) college demand shifts out more.

    Draws Fig. 9 (adapted from Fig. 7.9 in Jones).

    Arguments
        shift_d : how far college labor demand shifts out
        shift_s : how far college labor supply shifts out
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (college_premium), and the high school market
    w_hs, w_1, w_2, premium_1, premium_2 = college_premium(shift_d, shift_s)
    L_hs = equilibrium()[0]
    # Step 2: `make_subplots(rows=1, cols=2)` makes two panels side by side; the
    # last two arguments of each drawing tool (here 1, 1) say which panel to use
    fig = make_subplots(
        rows=1,
        cols=2,
        subplot_titles=("(a) High school graduates", "(b) College graduates"),
    )
    # Step 3: panel (a), the high school market
    add_curve(fig, labor_supply(L_grid), "Lˢ", TEAL, "solid", 1, 1)
    add_curve(fig, labor_demand(L_grid), "Lᵈ", BLUE, "solid", 1, 1, start=True)
    add_point(fig, L_hs, w_hs, "*", 1, 1)
    # Step 4: panel (b), the college market (college_market)
    college_market(fig, shift_d, shift_s, 1, 2)
    title = (
        f"College wage {w_1:.1f} → {w_2:.1f}; premium over high school "
        f"{premium_1:.0%} → {premium_2:.0%}"
    )
    return market_axes(fig, title, x_title="Employment", y_title="Wage")
```

```python
# kind: widget
# Fig. 9 with sliders for the two shifts of the college market
interact(
    rising_return,
    shift_d=FloatSlider(value=15, min=0, max=20, step=2.5,
                        description="college demand shifts out by", style=WIDE),
    shift_s=FloatSlider(value=10, min=0, max=20, step=2.5,
                        description="college supply shifts out by", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 9 with a precomputed slider for the college demand shift
# one picture of Fig. 9 per shift in college labor demand
slider_figure(
    rising_return,
    "shift_d",
    [0, 5, 10, 15, 20],     # the values of shift_d
    start=15,
    label="college demand shifts out by",
)
```

```python
# kind: model
# Your turn: try it here

```

## Manufacturing jobs and income inequality

### Fig. 10: U.S. employment in manufacturing

```python
# kind: model
# Load the data of Fig. 10: monthly U.S. employment in manufacturing (millions)
manuf = pd.read_csv(DATA_URL + "fig7-10.csv", parse_dates=["date"])
```

```python
# kind: drawing
# @title Drawing code: Fig. 10, U.S. employment in manufacturing
# Step 1: employment as a filled area
fig = px.area(
    manuf,
    x="date",
    y="manufacturing_emp_millions",
    hover_name="date",
    labels={
        "date": "Year",
        "manufacturing_emp_millions": "Manufacturing jobs (millions)",
    },
    title="Manufacturing jobs peaked in 1979 and fell sharply after 2000",
)
fig.update_traces(line=dict(color=GREEN, width=2))
# Step 2: the shaded bands: every recession since 1950
shade_recessions(fig, "1950-01-01")
# Step 3: no tick label in the bottom-left corner, and the range slider below
fig.update_yaxes(range=[10, 20], tickvals=[12, 14, 16, 18, 20])
fig.update_xaxes(rangeslider_visible=True, range=["1950-01-01", "2030-01-01"])
# Step 4: Bolivia's manufacturing workers (ILO estimates, annual), hidden until
# clicked. Half a million workers lie far below this axis, so they get their own
# invisible axis "y2" (its range is set in Step 5)
manuf_bol = bolivia_years("manufacturing_millions")
low, high = manuf_bol.value.min(), manuf_bol.value.max()
fig.add_trace(
    go.Scatter(
        x=manuf_bol.date,
        y=manuf_bol.value,
        name=f"Bolivia (ILO, {low:.2f}-{high:.2f} million, own scale)",
        mode="lines+markers",
        line=dict(color=BOLIVIA_COLOR),
        yaxis="y2",
    )
)
# Step 5: the own axis is this axis (10 to 20) times a factor k, so 0 sits at the
# same height on both; k puts Bolivia's lowest value just above the bottom, which
# leaves the top-right corner free for the legend (only Bolivia), see-through
k = low / 10 / 1.01
fig.update_layout(
    yaxis2=dict(overlaying="y", visible=False, range=[10 * k, 20 * k]),
    legend=dict(
        x=0.99,
        y=0.99,
        xanchor="right",
        yanchor="top",
        bgcolor="rgba(0,0,0,0)",
    ),
)
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# The key numbers of Fig. 10: the series with the months as row labels, and its
# lowest point between 2000 and 2012
m = manuf.set_index("date").manufacturing_emp_millions
low = m.loc["2000":"2012"]
fall = m.loc["2000-01-01"] - low.min()
print(f"Peak: {m.max():.2f} million in {m.idxmax():%B %Y}")
print(
    f"January 2000: {m.loc['2000-01-01']:.2f} million;  "
    f"low: {low.min():.2f} million in {low.idxmin():%B %Y}"
)
# the fall after 2000, and the quarter of it linked to imports from China
print(
    f"Fall: {fall:.2f} million ({fall / m.loc['2000-01-01']:.0%});  "
    f"a quarter of it: {fall / 4:.2f} million jobs"
)
print(f"Latest: {m.iloc[-1]:.2f} million in {m.index[-1]:%B %Y}")
```

```python
# kind: model
# Load the ILO estimates, and look at the last three U.S. rows
manuf_world = pd.read_csv(DATA_URL + "manufacturing_countries.csv")
manuf_world[manuf_world.country == "United States"].tail(3)
```

```python
# kind: model
# Step 1: the countries of the picker, A to Z, and each country's region
MANUF_COUNTRIES = sorted(manuf_world.country.unique())
MANUF_REGIONS = dict(zip(manuf_world.country, manuf_world.region))
# Step 2: `MEASURES` is a dictionary of lists: for each choice of the buttons, the
# column to plot, its axis title, the usual and the wider axis top, and the unit
MEASURES = {
    "share of jobs": [
        "manufacturing_share", "Manufacturing, % of all jobs", 30, 40, "points",
    ],
    "millions of workers": [
        "manufacturing_millions", "Manufacturing workers (millions)",
        25, 180, "million",
    ],
}


def manufacturing_change(names, measure):
    """The chosen countries' rows, and each one's change since 1991 (Fig. 10).

    Arguments
        names   : the countries to show
        measure : "share of jobs" or "millions of workers"
    Returns
        chosen : their rows of manuf_world
        change : each country's change from its first to its last year, sorted
    """
    # Step 1: the rows of the chosen countries, and the column of the measure
    chosen = manuf_world[manuf_world.country.isin(names)]
    column = MEASURES[measure][0]
    if len(chosen) == 0:
        return chosen, None                    # nothing chosen: no change
    # Step 2: the last year minus the first year of each country
    by_country = chosen.groupby("country")
    change = (by_country.last()[column] - by_country.first()[column]).sort_values()
    return chosen, change
```

```python
# kind: drawing
# @title Drawing code: Fig. 10 for any countries
# the website's default view, and one fixed color per country (group_colors)
MANUF_SHOWN = ["United States", "Germany", "Vietnam"]
MANUF_COLORS = group_colors(
    MANUF_SHOWN + MANUF_COUNTRIES,
    region_groups(MANUF_REGIONS, MANUF_SHOWN),
    BOOK_COLORS,
)


def manufacturing_countries(names=("United States",), measure="share of jobs"):
    """Manufacturing employment of any countries (ILO): a share of jobs, or millions.

    Draws Fig. 10 for any countries (inspired by Fig. 7.10 in Jones), with the
    largest fall and the largest rise since 1991 in the title.

    Arguments
        names   : the countries to draw
        measure : "share of jobs" or "millions of workers"
    Returns
        a Plotly figure
    """
    # Step 1: the data (manufacturing_change); a message when no country is picked
    chosen, change = manufacturing_change(names, measure)
    if len(chosen) == 0:
        return go.Figure(layout=dict(title="Pick at least one country"))
    # Step 2: `column, label, high, wider, unit = MEASURES[measure]` unpacks the
    # five items of one list into five variables
    column, label, high, wider, unit = MEASURES[measure]
    # Step 3: the title, the largest fall first; `round(...) + 0.0` avoids "-0.0"
    title = (
        f"Change since 1991 ({unit}): "
        f"{change.index[0]} {round(change.iloc[0], 1) + 0.0:+.1f}"
    )
    if len(change) > 1:
        title = title + f", {change.index[-1]} {round(change.iloc[-1], 1) + 0.0:+.1f}"
    # Step 4: one line per country, in its fixed color
    fig = px.line(
        chosen,
        x="year",
        y=column,
        color="country",
        hover_name="country",
        color_discrete_map=MANUF_COLORS,
        title=title,
        labels={"year": "Year", column: label, "country": "Country"},
    )
    # Step 5: one wider range, only when a country needs it
    if chosen[column].max() > high:
        high = wider
    fig.update_yaxes(range=[0, high])
    return fig
```

```python
# kind: widget
# Fig. 10 with a country picker and two buttons for the measure
interact(
    manufacturing_countries,
    names=SelectMultiple(options=MANUF_COUNTRIES, value=("United States",), rows=10,
                         description="countries", style=WIDE),
    measure=ToggleButtons(options=["share of jobs", "millions of workers"],
                          value="share of jobs", description="measure", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 10 for every country (pick a region, then a country)
# every country in one chart (shares of jobs), with a menu of regions (region_menu)
fig = manufacturing_countries(tuple(MANUF_COUNTRIES), "share of jobs")
region_menu(fig, MANUF_REGIONS, shown=MANUF_SHOWN, label="U.S., Germany, Vietnam")
hide_bolivia(fig)                   # Bolivia waits in the legend of every entry
fig.update_layout(
    title="Manufacturing's share of jobs fell in rich countries and rose in Vietnam"
)
fig.update_yaxes(autorange=True)    # the axis adapts to the countries you add
fig
```

```python
# kind: model
# The shares as a wide table: one row per year, one column per country
shares = manuf_world.pivot(
    index="year", columns="country", values="manufacturing_share"
)
print(
    shares.loc[
        [1991, 2000, 2025],
        ["United States", "Germany", "Japan", "United Kingdom", "China", "Vietnam"],
    ]
)
# the three countries with the most manufacturing workers in 2025
print(
    manuf_world[manuf_world.year == 2025]
    .sort_values("manufacturing_millions")
    .tail(3)[["country", "manufacturing_millions"]]
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 11: Income inequality in the United States and France

```python
# kind: model
# Load the data of Fig. 11, and give the columns the countries' names
top = pd.read_csv(DATA_URL + "fig7-11.csv")
top = top.rename(
    columns={"top01_share_us": "United States", "top01_share_france": "France"}
)
top.tail()
```

```python
# kind: drawing
# @title Drawing code: Fig. 11, top incomes in the United States and France
# Step 1: one line per country
fig = px.line(
    top,
    x="year",
    y=["United States", "France"],
    hover_name="year",
    labels={
        "year": "Year",
        "value": "Income share of the top 0.1% (percent)",
        "variable": "Country",
    },
    title=(
        "Top incomes fell after 1929 in both countries, "
        "but rose again only in the U.S."
    ),
)
# Step 2: 0 to 12 percent, and one hover box for both lines
fig.update_yaxes(range=[0, 12])
fig.update_layout(hovermode="x unified")
# Step 3: Bolivia's share (WID, from 1980), hidden until clicked in the legend
top_bol = bolivia_series("top01_share")
fig.add_trace(
    go.Scatter(
        x=top_bol.date.astype(int),
        y=top_bol.value,
        name="Bolivia (WID)",
        mode="lines",
        line=dict(color=BOLIVIA_COLOR),
    )
)
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# The average share of each era, in both countries
for start, end in [[1913, 1929], [1950, 1959], [1960, 1979], [2015, 2022]]:
    era = top[(top.year >= start) & (top.year <= end)]
    print(
        f"{start}-{end}: U.S. {era['United States'].mean():.1f}%, "
        f"France {era['France'].mean():.1f}%"
    )
```

```python
# kind: model
# Load the WID file, and look at Brazil's first twelve rows
top_world = pd.read_csv(DATA_URL + "top01_share_countries.csv")
top_world[top_world.country == "Brazil"].head(12)
```

```python
# kind: model
# The countries of the picker, A to Z, each country's region, and the textbook's two
TOP_COUNTRIES = sorted(top_world.country.unique())
TOP_REGIONS = dict(zip(top_world.country, top_world.region))
BOOK_PAIR = ("France", "United States")
# Bolivia is not one of the 58 countries: the charts use a copy of the table with
# Bolivia's WID shares added at the end
top_bol = bolivia_series("top01_share")
top_all = pd.concat(
    [
        top_world,
        pd.DataFrame(
            {
                "iso3": "BOL",
                "country": "Bolivia",
                "region": "Latin America & Caribbean",
                "year": top_bol.date.astype(int),
                "top01_share": top_bol.value,
            }
        ),
    ],
    ignore_index=True,
)


def top_share_latest(names):
    """The chosen countries' top 0.1% shares since 1900, and the latest ones (Fig. 11).

    Arguments
        names : the countries to show
    Returns
        chosen : their rows of top_all from 1900 on
        last   : the latest year of those rows
        latest : each country's share in that year, from the lowest to the highest
    """
    # Step 1: the rows of the chosen countries from 1900 on (`&`: both must be true)
    chosen = top_all[top_all.country.isin(names) & (top_all.year >= 1900)]
    # Step 2: the latest year, and each country's share in it, sorted
    last = chosen.year.max()
    latest = chosen[chosen.year == last].set_index("country").top01_share.sort_values()
    return chosen, last, latest
```

```python
# kind: drawing
# @title Drawing code: Fig. 11 for any countries
# one fixed color per country (group_colors)
TOP_COLORS = group_colors(
    TOP_COUNTRIES,
    region_groups(TOP_REGIONS, BOOK_PAIR),
    BOOK_COLORS,
)
TOP_COLORS["Bolivia"] = BOLIVIA_COLOR
TOP_REGIONS["Bolivia"] = "Latin America & Caribbean"


def top_share_countries(names=BOOK_PAIR):
    """The income share of the top 0.1% of any countries since 1900 (WID).

    Draws Fig. 11 for any countries (inspired by Fig. 7.11 in Jones), with the
    highest and the lowest share of the latest year in the title.

    Arguments
        names : the countries to draw
    Returns
        a Plotly figure
    """
    # Step 1: the data (top_share_latest); a message when no country is picked
    chosen, last, latest = top_share_latest(names)
    if len(chosen) == 0:
        return go.Figure(layout=dict(title="Pick at least one country"))
    # Step 2: the title, the highest share first and the lowest second
    title = (
        f"Top 0.1% income share in {last}: "
        f"{latest.index[-1]} {latest.iloc[-1]:.1f}%"
    )
    if len(latest) > 1:
        title = title + f" (highest), {latest.index[0]} {latest.iloc[0]:.1f}% (lowest)"
    # Step 3: one line per country, with a small marker at each data point
    fig = px.line(
        chosen,
        x="year",
        y="top01_share",
        color="country",
        hover_name="country",
        markers=True,
        color_discrete_map=TOP_COLORS,
        title=title,
        labels={
            "year": "Year",
            "top01_share": "Income share of the top 0.1% (percent)",
            "country": "Country",
        },
    )
    fig.update_traces(marker=dict(size=4))
    # Step 4: 0 to 16 percent, widened only for very high shares; no tick label in
    # the bottom-left corner
    high = 16 if chosen.top01_share.max() <= 16 else 25
    fig.update_yaxes(range=[0, high])
    fig.update_xaxes(
        range=[1898, 2026],
        tickvals=[1920, 1940, 1960, 1980, 2000, 2020],
    )
    return fig
```

```python
# kind: widget
# Fig. 11 with a country picker (hold Ctrl or Cmd to pick several)
interact(
    top_share_countries,
    names=SelectMultiple(options=sorted(TOP_COUNTRIES + ["Bolivia"]), value=BOOK_PAIR,
                         rows=10, description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 11 for 58 countries (pick a region, then a country)
# every country in one chart, and Bolivia last, with a menu of regions
# (region_menu); Bolivia waits in the legend of every entry (hide_bolivia)
fig = top_share_countries(tuple(TOP_COUNTRIES) + ("Bolivia",))
region_menu(fig, TOP_REGIONS, shown=list(BOOK_PAIR))
hide_bolivia(fig)
fig.update_layout(
    title=("Top 0.1% shares fell in most countries until 1980, "
           "and rose in 40 of 58 since")
)
fig.update_yaxes(autorange=True)    # the axis adapts to the countries you add
fig
```

```python
# kind: model
# The shares as a wide table: one row per year, one column per country
top_wide = top_world.pivot(index="year", columns="country", values="top01_share")
print(
    top_wide.loc[
        [1913, 1950, 1980, 2023],
        ["United Kingdom", "Japan", "China", "India", "Russia"],
    ]
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 12: Economic growth by income percentile

```python
# kind: model
# Load the data of Fig. 12: growth by percentile, and growth of group averages
growth = pd.read_csv(DATA_URL + "fig7-12.csv")
growth.head()
```

```python
# kind: model
# Step 1: the textbook's two curves, from the 5th percentile. `|` means "or": keep
# 1980-2014 everywhere, and 1946-1980 only up to the 99th percentile
curves = growth[
    (growth.series == "g-percentile (PSZ 2018)") & (growth.percentile >= 5)
].copy()
curves = curves[(curves.year == 2014) | (curves.percentile <= 99)]
# `.map({...})` replaces each end year with a readable label for the legend
curves["period"] = curves.year.map(
    {1980: "1946–1980 (“In 1980”)", 2014: "1980–2014 (“In 2014”)"}
)
# Step 2: the group averages, with their period as a label
groups = growth[growth.series == "group average (PSZ 2022)"].copy()
groups["period"] = (
    groups.start_year.astype(str) + "–" + groups.year.astype(str) + ", group averages"
)
```

```python
# kind: drawing
# @title Drawing code: Fig. 12, growth by income percentile
# Step 1: the two curves, orange and blue, with a marker at each percentile
fig = px.line(
    curves,
    x="percentile",
    y="growth_pct",
    color="period",
    markers=True,
    hover_name="period",
    color_discrete_sequence=["#e0a33b", BLUE],
    labels={
        "percentile": "Income percentile",
        "growth_pct": "Average annual growth (percent)",
        "period": "Period",
    },
    title="Since 1980, the richest have seen the fastest income growth",
)
# Step 2: the group averages as diamonds; `fig.add_traces(...)` adds the traces of
# this second chart to the first one
dots = px.scatter(
    groups,
    x="percentile",
    y="growth_pct",
    color="period",
    hover_name="group",
    color_discrete_sequence=["#5aa0d8", TEAL, GREEN],
    symbol_sequence=["diamond"],
)
fig.add_traces(dots.data)
# Step 3: the marker size, the vertical axis, and the legend below the chart
fig.update_traces(marker=dict(size=6))
fig.update_yaxes(range=[-0.5, 7])
fig.update_layout(legend=dict(orientation="h", y=-0.2, yanchor="top"))
# Step 4: Bolivia, 1980-2014, from the 10th percentile: a proxy, because WID
# measures income before taxes and transfers. Hidden until clicked in the legend
pct_bol = bolivia_series("growth_1980-2014")
pct_bol["percentile"] = pct_bol.date.astype(float)
pct_bol = pct_bol[pct_bol.percentile >= 10]
fig.add_trace(
    go.Scatter(
        x=pct_bol.percentile,
        y=pct_bol.value,
        name="Bolivia, 1980–2014 (pre-tax, proxy)",
        mode="lines+markers",
        line=dict(color=BOLIVIA_COLOR),
        marker=dict(size=6),
    )
)
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# The key numbers: growth at each percentile, with the percentiles as row labels
p1980 = curves[curves.year == 1980].set_index("percentile").growth_pct
p2014 = growth[
    (growth.series == "g-percentile (PSZ 2018)") & (growth.year == 2014)
].set_index("percentile").growth_pct
print(
    f"Median (50th percentile): {p1980[50]:.2f}% a year in 1946-1980, "
    f"{p2014[50]:.2f}% in 1980-2014"
)
print("Percentiles with falling income, 1980-2014:", p2014[p2014 < 0].index.tolist())
# True where 1980-2014 growth beats 1946-1980, at the 5th to 99th percentiles
faster = p2014[(p2014.index >= 5) & (p2014.index <= 99)] > p1980
print(
    "First percentile where 1980-2014 growth beats 1946-1980: "
    f"{faster[faster].index.min():.0f}"
)
print(
    f"Top of the distribution, 1980-2014: 99.9th {p2014[99.9]:.2f}%, "
    f"99.99th {p2014[99.99]:.2f}%, 99.999th {p2014[99.999]:.2f}%"
)
```

```python
# kind: model
# Load the WID curves of 58 countries, for 1980-2014 and 1990-2024
pct_world = pd.read_csv(DATA_URL + "percentile_growth_countries.csv")
pct_world.head()
```

```python
# kind: model
# The countries of the picker, A to Z, and each country's region
PCT_COUNTRIES = sorted(pct_world.country.unique())
PCT_REGIONS = dict(zip(pct_world.country, pct_world.region))
# Bolivia is not one of the 58 countries: the charts use a copy of the table with
# Bolivia's WID curves added (bolivia.csv keeps the percentile in `date`)
frames = [pct_world]
for period in ["1980–2014", "1990–2024"]:
    curve = bolivia_series("growth_" + period.replace("–", "-"))
    frames.append(
        pd.DataFrame(
            {
                "iso3": "BOL",
                "country": "Bolivia",
                "region": "Latin America & Caribbean",
                "period": period,
                "percentile": curve.date.astype(float),
                "growth_pct": curve.value,
            }
        )
    )
pct_all = pd.concat(frames, ignore_index=True)
```

```python
# kind: model
def percentile_growth(names, period):
    """The chosen countries' growth by percentile, and their median growth (Fig. 12).

    Arguments
        names  : the countries to show
        period : "1980–2014" or "1990–2024"
    Returns
        chosen : their rows of pct_all for that period, from the 10th percentile
        median : each country's growth at the 50th percentile, from the lowest
    """
    # Step 1: three conditions joined with `&`: all three must be true
    chosen = pct_all[
        pct_all.country.isin(names)
        & (pct_all.period == period)
        & (pct_all.percentile >= 10)
    ]
    # Step 2: growth at the median, the 50th percentile, sorted
    median = chosen[chosen.percentile == 50].set_index("country").growth_pct
    return chosen, median.sort_values()
```

```python
# kind: drawing
# @title Drawing code: Fig. 12 for any countries
# the website's default view, and one fixed color per country (group_colors)
PCT_SHOWN = ["United States", "China"]
PCT_COLORS = group_colors(
    PCT_SHOWN + PCT_COUNTRIES,
    region_groups(PCT_REGIONS, PCT_SHOWN),
    BOOK_COLORS,
)
PCT_COLORS["Bolivia"] = BOLIVIA_COLOR
PCT_REGIONS["Bolivia"] = "Latin America & Caribbean"


def growth_by_percentile(names=("United States",), period="1980–2014"):
    """The growth of pre-tax income per adult at each percentile, any countries (WID).

    Draws Fig. 12 for any countries (inspired by Fig. 7.12 in Jones), with the
    highest and the lowest median growth in the title.

    Arguments
        names  : the countries to draw
        period : "1980–2014" or "1990–2024"
    Returns
        a Plotly figure
    """
    # Step 1: the data (percentile_growth); a message when no country is picked
    chosen, median = percentile_growth(names, period)
    if len(chosen) == 0:
        return go.Figure(layout=dict(title="Pick at least one country"))
    # Step 2: the title, the fastest median first; `round(...) + 0.0` avoids "-0.0"
    title = (
        f"Growth of median income, {period}: "
        f"{median.index[-1]} {round(median.iloc[-1], 1) + 0.0:.1f}% a year"
    )
    if len(median) > 1:
        title = title + f", {median.index[0]} {round(median.iloc[0], 1) + 0.0:.1f}%"
    # Step 3: one line per country, with a small marker at each percentile
    fig = px.line(
        chosen,
        x="percentile",
        y="growth_pct",
        color="country",
        hover_name="country",
        markers=True,
        color_discrete_map=PCT_COLORS,
        title=title,
        labels={
            "percentile": "Income percentile",
            "growth_pct": "Average annual growth (percent)",
            "country": "Country",
        },
    )
    fig.update_traces(marker=dict(size=4))
    # Step 4: the loop tries the three ranges in turn, and stops (`break`) at the
    # first one that holds every point
    for low, high in [(-2, 7), (-6, 12), (-14, 18)]:
        if chosen.growth_pct.min() >= low and chosen.growth_pct.max() <= high:
            break
    fig.update_layout(yaxis_range=[low, high], xaxis_range=[0, 101])
    # no tick label in the bottom-left corner
    fig.update_xaxes(tickvals=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
    return fig
```

```python
# kind: widget
# Fig. 12 with a country picker and two buttons for the period
interact(
    growth_by_percentile,
    names=SelectMultiple(options=sorted(PCT_COUNTRIES + ["Bolivia"]),
                         value=("United States",), rows=10,
                         description="countries", style=WIDE),
    period=ToggleButtons(options=["1980–2014", "1990–2024"], value="1980–2014",
                         description="period", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 12 for 58 countries, 1980-2014 (pick a region)
# every country in one chart for 1980-2014, and Bolivia last, with a menu of
# regions (region_menu); Bolivia waits in the legend of every entry (hide_bolivia)
fig = growth_by_percentile(tuple(PCT_COUNTRIES) + ("Bolivia",), "1980–2014")
region_menu(fig, PCT_REGIONS, shown=PCT_SHOWN, label="U.S. and China")
hide_bolivia(fig)
fig.update_layout(title="1980–2014: in China every percentile grew at least 3% a year")
fig.update_yaxes(autorange=True)    # the axis adapts to the countries you add
fig
```

```python
# kind: model
# The curves as wide tables, one per period: one row per country, one column per
# percentile
period_1980 = pct_world[pct_world.period == "1980–2014"].pivot(
    index="country", columns="percentile", values="growth_pct"
)
period_1990 = pct_world[pct_world.period == "1990–2024"].pivot(
    index="country", columns="percentile", values="growth_pct"
)
print(
    period_1980.loc[
        ["United States", "France", "China", "India"], [10, 50, 90, 99, 99.99]
    ]
)
print(period_1990.loc[["United States", "Brazil"], [10, 13, 50, 99.99]])
# a jump near the bottom: Colombia's 18th percentile
print("Colombia, 18th percentile, 1980-2014:", period_1980.loc["Colombia", 18])
```

```python
# kind: model
# Your turn: try it here

```

## Back to the 1970s: a falling college premium

### Fig. 13: The declining college wage premium of the 1970s

```python
# kind: drawing
# @title Drawing code: Fig. 13, the declining college premium of the 1970s
def premium_1970s(shift_d=10.0, shift_s=25.0):
    """College labor supply shifts out by more than demand, so the college wage falls.

    Draws Fig. 13 (adapted from Fig. 7.13 in Jones).

    Arguments
        shift_d : how far college labor demand shifts out
        shift_s : how far college labor supply shifts out
    Returns
        a Plotly figure
    """
    # Step 1: the college market before and after the shifts (college_market)
    fig = go.Figure()
    w_1, w_2 = college_market(fig, shift_d, shift_s)
    # Step 2: college employment before and after, equation (3); `[0]` is L*
    L_1 = equilibrium(a_d=90.0, b_d=0.4, a_s=30.0, b_s=0.6)[0]
    L_2 = equilibrium(a_d=90.0 + shift_d, b_d=0.4, a_s=30.0 - shift_s, b_s=0.6)[0]
    return market_axes(
        fig,
        f"College employment {L_1:.1f} → {L_2:.1f}, college wage {w_1:.1f} → {w_2:.1f}",
        x_title="Employment of college graduates",
        y_title="Wage of college graduates",
    )
```

```python
# kind: widget
# Fig. 13 with sliders for the two shifts of the college market
interact(
    premium_1970s,
    shift_d=FloatSlider(value=10, min=0, max=20, step=2.5,
                        description="college demand shifts out by", style=WIDE),
    shift_s=FloatSlider(value=25, min=0, max=30, step=2.5,
                        description="college supply shifts out by", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 13 with a precomputed slider for the college supply shift
# one picture of Fig. 13 per shift in college labor supply
slider_figure(
    premium_1970s,
    "shift_s",
    [0, 5, 10, 15, 20, 25, 30],     # the values of shift_s
    start=25,
    label="college supply shifts out by",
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
for years in [6, 10, 15, 20]:
    R = 0.01
    while 0.025 * years * annuity_factor(R, 2 * years) > 0.15 * years:
        R = R + 0.00001                    # one thousandth of a percentage point at a time
    print(f"{years} years of service: break-even interest rate {100 * R:.2f}%")
pay = 40_000                               # the hypothetical basic pay of part (d)
print(f"Lump sum: {0.15 * pay * 10:,.0f} dollars; S_20 at 7%: {annuity_factor(0.07, 20):.4f}")
print(f"Annuity: {0.025 * pay * 10:,.0f} dollars a year for 20 years, "
      f"worth {0.025 * pay * 10 * annuity_factor(0.07, 20):,.0f} dollars today at 7%")
```

### Data-based problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
euro = pd.read_csv(DATA_URL + "unemployment_countries.csv")
by_year = euro.pivot(index="year", columns="country", values="unemployment_rate")
change = (by_year.loc[2013] - by_year.loc[2007]).dropna().sort_values()
print(change.tail(5).round(1))             # the five largest rises
print(change.head(5).round(1))             # the falls
print(by_year.loc[[2007, 2013, 2025], ["Greece", "Spain", "Germany"]])
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
lf = pd.read_csv(DATA_URL + "labor_force.csv", parse_dates=["date"]).set_index("date")
lf["u"] = lf.unemployed / lf.labor_force
lf["participation"] = lf.labor_force / lf.population
lf["emp_pop"] = lf.employed / lf.population
feb, apr, latest = pd.Timestamp("2020-02-01"), pd.Timestamp("2020-04-01"), lf.index[-1]
print((100 * lf.loc[[feb, apr, latest], ["u", "participation", "emp_pop"]]).round(2))
for start, end in [[feb, apr], [pd.Timestamp("2000-04-01"), latest]]:
    a, b = lf.loc[start], lf.loc[end]              # two rows; a.name is the date of row a
    total = np.log(b.emp_pop / a.emp_pop)
    from_u = np.log((1 - b.u) / (1 - a.u))
    from_part = np.log(b.participation / a.participation)
    print(f"{a.name:%b %Y} to {b.name:%b %Y}: log change of E/N {100 * total:.2f}"
          f" = unemployment {100 * from_u:.2f} + participation {100 * from_part:.2f}")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
pct = pd.read_csv(DATA_URL + "percentile_growth_countries.csv")
recent = pct[pct.period == "1990–2024"].pivot(index="country", columns="percentile", values="growth_pct")
gap = (recent[99] - recent[50]).sort_values()
# (gap > 0) is True or False for each country, and .sum() counts the True values
print(f"99th percentile faster than the median: {(gap > 0).sum()} of {len(gap)}; slower: {(gap < 0).sum()}")
print(gap.tail(5))
print(gap.head(5))
print(recent.loc[["United States", "China", "India", "Russia", "Brazil"], [10, 50, 99]])
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
u_rate = pd.read_csv(DATA_URL + "fig7-2.csv", parse_dates=["date"]).set_index("date").unemployment_rate
rec = pd.read_csv(DATA_URL + "recessions.csv", parse_dates=["peak", "trough"])
for i in range(len(rec)):
    peak, trough = rec.peak[i], rec.trough[i]
    end = trough + pd.DateOffset(months=24)                   # the date 24 months after the trough
    if i + 1 < len(rec):
        end = min(end, rec.peak[i + 1])                       # stop at the next recession
    window = u_rate.loc[peak:end]
    top_date, top = window.idxmax(), window.max()
    half = u_rate.loc[peak] + (top - u_rate.loc[peak]) / 2    # halfway from the start to the top
    later = u_rate.loc[top_date:]
    back = later[later <= half].index[0]                      # first month at or below halfway
    months = (back.year - top_date.year) * 12 + back.month - top_date.month
    lag = (top_date.year - trough.year) * 12 + top_date.month - trough.month
    print(f"{peak:%Y-%m}: start {u_rate.loc[peak]:.1f}%, top {top:.1f}% in {top_date:%Y-%m}, "
          f"months after the trough: {lag}, months to halfway: {months}")
```

### Modeling problems

```python
# kind: widget
interact(bathtub_path,
         s=FloatSlider(value=0.01, min=0.006, max=0.012, step=0.001, readout_format=".3f",
                       description="job separation rate s", style=WIDE),
         f=FloatSlider(value=0.2, min=0.15, max=0.3, step=0.01, description="job finding rate f", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
f_new = 0.01 * (1 - 0.04) / 0.04
s_new = 0.04 * 0.20 / (1 - 0.04)
print(f"f = {f_new:.4f} ({100 * (f_new / 0.20 - 1):+.1f}%), u* = {natural_rate(0.01, f_new):.4f}")
print(f"s = {s_new:.5f} ({100 * (s_new / 0.01 - 1):+.1f}%), u* = {natural_rate(s_new, 0.20):.4f}")
print(f"Average spell: {1 / f_new:.2f} months (raise f), {1 / 0.20:.2f} months (lower s)")
print(f"Job losses per month, % of the labor force: {100 * 0.01 * 0.96:.2f} (raise f), {100 * s_new * 0.96:.2f} (lower s)")
```

```python
# kind: widget
def minimum_wage(floor=65.0, a_d=100.0):
    """Fig. 7.3 with a minimum wage: above w*, firms hire only what they want at the floor."""
    fig = labor_market(a_d=a_d)
    L_eq, w_eq = equilibrium(a_d=a_d)
    fig.add_hline(y=floor, line_dash="dot", line_color=GREEN)
    if floor <= w_eq:                                            # the floor is below the market wage
        return market_axes(fig, f"Minimum wage {floor:.0f} ≤ w* = {w_eq:.1f}: no effect, L* = {L_eq:.1f}")
    hired, want = demand_at_wage(floor, a_d=a_d), supply_at_wage(floor)
    fig.add_trace(go.Scatter(x=[hired, want], y=[floor, floor], mode="lines", name="Want a job, cannot find one",
                             showlegend=True, line=dict(color=GREEN, width=6)))
    return market_axes(fig, f"Minimum wage {floor:.0f} > w* = {w_eq:.1f}: jobs {hired:.1f} "
                            f"(L* = {L_eq:.1f}), cannot find one {want - hired:.1f}")


interact(minimum_wage,
         floor=FloatSlider(value=65, min=50, max=80, step=5, description="minimum wage", style=WIDE),
         a_d=FloatSlider(value=100, min=90, max=120, step=5, description="demand intercept a_d", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for a_d in [100.0, 110.0, 120.0]:
    L_eq, w_eq = equilibrium(a_d=a_d)
    if 65 > w_eq:                                  # the floor binds
        hired, want = demand_at_wage(65, a_d=a_d), supply_at_wage(65)
    else:
        hired, want = L_eq, L_eq
    print(f"a_d = {a_d:.0f}: w* = {w_eq:.1f}, L* = {L_eq:.1f}; with the floor: jobs {hired:.1f}, "
          f"cannot find one {want - hired:.1f}")
```

```python
# kind: widget
interact(income_tax,
         tau=FloatSlider(value=0.25, min=0, max=0.8, step=0.05, description="tax rate τ", style=WIDE),
         b_s=fixed(1.0));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for tau in [0.2, 0.4, 0.6, 0.8]:
    L_t, w_t = equilibrium(tau=tau)
    print(f"tau = {tau:.1f}: L' = {L_t:.1f}, revenue = {tau * w_t * L_t:.1f}")
best_tau, best_revenue = 0.0, 0.0
for i in range(90):                                # tau = 0.00, 0.01, ..., 0.89
    tau = i / 100
    L_t, w_t = equilibrium(tau=tau)
    if tau * w_t * L_t > best_revenue:
        best_tau, best_revenue = tau, tau * w_t * L_t
print(f"Highest revenue on the grid: tau = {best_tau:.2f}, revenue = {best_revenue:.1f}")
L_70, w_70 = equilibrium(tau=0.7)
print(f"At tau = 0.70: L' = {L_70:.1f}, revenue = {0.7 * w_70 * L_70:.1f}")
```

```python
# kind: widget
interact(rising_return,
         shift_d=fixed(15.0),
         shift_s=FloatSlider(value=10, min=0, max=20, step=1, description="college supply shifts out by", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
L_c, w_c = equilibrium(a_d=105.0, b_d=0.4, a_s=14.0, b_s=0.6)   # college: shifts of 15 and 16
L_h, w_h = equilibrium(a_s=20.0)                              # high school: supply up by 10
print(f"College: L = {L_c:.1f}, w = {w_c:.1f};  high school: L = {L_h:.1f}, w = {w_h:.1f}")
print(f"Premium: {w_c / w_h - 1:.1%}  (with the old high school wage of 55: {w_c / 55 - 1:.1%})")
print(f"College wage {100 * (w_c / 71 - 1):+.1f}%, high school wage {100 * (w_h / 55 - 1):+.1f}%")
```
