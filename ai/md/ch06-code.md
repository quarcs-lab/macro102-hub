# Code: 6. Growth and Ideas

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html

## Learning goals

## Model overview

### The economics of ideas

### The Romer model

### Combining Solow and Romer

### Growth accounting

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
from ipywidgets import interact, fixed, FloatSlider, ToggleButtons, Dropdown, SelectMultiple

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
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch06/"
```

```python
# kind: folded
# @title Helper for the website versions (run this cell; you do not need to read it)
def slider_figure(make_figure, name, values, start, label=None):
    """Join precomputed versions of a figure with one slider (the website cannot run Python).

    Arguments
        make_figure : the function that draws the figure, e.g. romer_bgp
        name        : the argument the slider moves, e.g. "gamma"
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
```

```python
# kind: folded
# @title Helper for Bolivia on the website (run this cell; no need to read it)
def hide_bolivia(fig):
    """Tag Bolivia's lines (meta="BOL") and hide them until clicked in the legend.

    Bolivia's legend entry comes last, after the countries drawn at the start
    (legendrank: entries with a larger rank come later; the default is 1000).
    """
    for trace in fig.data:
        if (trace.name or "").startswith("Bolivia"):
            trace.meta = "BOL"
            trace.visible = "legendonly"
            trace.legendrank = 1001
    return fig


def hide_bolivia_steps(fig):
    """Keep Bolivia's traces (meta="BOL") legend-only in every step of a slider."""
    # Step 1: tag Bolivia's traces; the start step's copy waits in the legend
    bolivia = [(t.name or "").startswith("Bolivia") for t in fig.data]
    for trace, mine in zip(fig.data, bolivia):
        if mine:
            trace.meta = "BOL"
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
# @title Helpers for the website versions with many countries (run this cell; you do not need to read it)
def region_menu(fig, regions, shown, label=None):
    """Add a region menu: the countries in `shown` stay on, the chosen region's go into the legend.

    The website cannot run Python, so this menu replaces the Colab country picker: pick a region,
    then click a country in the legend to add it.

    Arguments
        fig     : a Plotly figure with one trace per country
        regions : maps each country (trace name) to its region
        shown   : the countries that stay drawn in every view
        label   : the name of the first menu entry (the textbook countries if None)
    Returns
        the same figure, with only `shown` drawn and the region menu above the plot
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
                visible.append(True)                    # a textbook country: drawn
            elif n.startswith("Bolivia"):
                visible.append("legendonly")            # Bolivia: in every legend
            elif regions.get(n) == group:
                visible.append("legendonly")            # in this region: a click away
            else:
                visible.append(False)                   # another region: hidden
        buttons.append(dict(label=group, method="restyle", args=[{"visible": visible}]))
    # Step 3: start with the textbook countries only, and add the menu
    for trace in fig.data:
        trace.visible = True if trace.name in shown else False
    fig.update_layout(updatemenus=[dict(buttons=buttons, active=0, direction="down", showactive=True,
                                        x=0, xanchor="left", y=1.02, yanchor="bottom")],
                      margin=dict(t=120), legend_title_text="")
    return fig


def region_groups(regions, shown):
    """The views of `region_menu`, for `group_colors`.

    Arguments
        regions : maps each country to its region
        shown   : the countries drawn in every view
    Returns
        a list of views: `shown` alone, then `shown` plus each region's countries
    """
    # the first view, then one view per region, A to Z
    groups = [list(shown)]
    for region in sorted(set(regions.values())):
        groups.append(list(shown) + [n for n in regions if regions[n] == region])
    return groups


def legend_menu(fig, shown, label="Textbook view"):
    """For a chart with up to 40 lines: `shown` stay on, the others wait in the legend.

    Two buttons above the plot go back to the textbook view or draw every line.

    Arguments
        fig   : a Plotly figure with one trace per line
        shown : the lines drawn at the start
        label : the name of the first button
    Returns
        the same figure, with the visibility set and the two buttons
    """
    # Step 1: the two views, the textbook lines (others in the legend) and every line
    book = [True if t.name in shown else "legendonly" for t in fig.data]
    everything = [True for t in fig.data]
    # Bolivia's lines (meta="BOL") stay a click away in the legend in both views
    for k, t in enumerate(fig.data):
        if (t.name or "").startswith("Bolivia"):
            everything[k] = "legendonly"
    # Step 2: start with the textbook view, and add the two buttons
    for trace, v in zip(fig.data, book):
        trace.visible = v
    fig.update_layout(updatemenus=[dict(type="buttons", direction="right", x=0, xanchor="left", y=1.02,
                                        yanchor="bottom", buttons=[
                                            dict(label=label, method="restyle", args=[{"visible": book}]),
                                            dict(label="All lines", method="restyle",
                                                 args=[{"visible": everything}])])],
                      margin=dict(t=120), legend_title_text="")
    return fig
```

### The model as functions

```python
# kind: model
# `def` creates a function. Its inputs are the arguments in parentheses.
# The text in triple quotes describes the function.
def output_with_ideas(K, L, A):
    """Total output, produced with objects (capital and labor) and ideas.

    Equation (1):  Y = A K^(1/3) L^(2/3); scaling K, L and A by the same factor
    scales Y by that factor squared

    Arguments
        K : capital
        L : labor
        A : the stock of ideas
    Returns
        total output, Y
    """
    # `return` gives back the result; `**` means "to the power of"
    return A * K ** (1 / 3) * L ** (2 / 3)
```

```python
# kind: model
# `gamma=0.6` gives gamma a default value, used whenever we do not pass one.
def simulate_romer(z_old=1.0, z_new=1.0, l_old=0.1, l_new=0.1, gamma=0.6, n=0.05,
                   change_year=2050, first_year=2025, last_year=2100):
    """The Romer model, year by year; z and l change to z_new and l_new in change_year.

    Equations (2) to (6): y = A^gamma (1 - l), new A = A + z l N, new N = (1 + n) N;
    the BGP level is equation (4), y* = (1 - l) (z l N / n)^gamma

    Arguments
        z_old, z_new : research productivity, z-bar, before and from change_year
        l_old, l_new : research share, l-bar, before and from change_year
        gamma        : the strength of ideas in production, gamma
        n            : population growth rate, n-bar
        change_year  : the year in which z and l change
        first_year, last_year : the first and last years of the simulation
    Returns
        the years, output per person y and its BGP level (both with y = 1 in first_year)
    """
    # Step 1: the years, and the starting point on the BGP.
    # `np.arange(2025, 2101)` gives the years 2025, 2026, ..., 2100.
    years = np.arange(first_year, last_year + 1)
    N = 1.0                                         # population in the first year
    A = z_old * l_old * N / n                       # BGP stock of ideas, equation (3)
    y_path, bgp_path = [], []
    # Step 2: one year at a time. The `for` loop runs its indented lines once per
    # year; `if ... else` chooses the old or the new parameters.
    for year in years:
        if year < change_year:
            z, l = z_old, l_old
        else:
            z, l = z_new, l_new
        # `.append(...)` adds a number to the end of a list
        y_path.append(A ** gamma * (1 - l))                  # y, equation (2)
        bgp_path.append((1 - l) * (z * l * N / n) ** gamma)  # BGP level, equation (4)
        A = A + z * l * N                           # new ideas from the researchers
        N = N * (1 + n)                             # population growth
    # Step 3: scale both paths so that y = 1 in the first year
    scale = 1 / y_path[0]
    return years, scale * np.array(y_path), scale * np.array(bgp_path)
```

### Checking the key results

```python
# kind: model
# Output at K = L = A = 1, the base for the ratios below
base = output_with_ideas(K=1, L=1, A=1)

# An f-string, f"... {value:.2f}", puts a value into the text;
# ":.2f" means "two decimals".
print(f"Double K and L only:       output x {output_with_ideas(K=2, L=2, A=1) / base:.2f}")
print(f"Double K, L and A:         output x {output_with_ideas(K=2, L=2, A=2) / base:.2f}")
print(f"Triple K, L and A:         output x {output_with_ideas(K=3, L=3, A=3) / base:.2f}   (equation 1: 3^2 = 9)")
# How many 100-word paragraphs can be written with 20,000 words?
# 20,000^100 = 10^(100 log10 20,000); `np.log10` is the logarithm with base 10
print(f"Possible idea paragraphs:  10 to the power {100 * np.log10(20000):.1f}")
```

```python
# kind: model
# Check 1: output per dollar and profit at two levels of research spending X
F, c = 2500, 10                                  # millions of dollars, dollars per dose
# `for X in (3600, 7200):` runs the indented lines once for each number,
# first with X = 3600 and then with X = 7200 (spending in millions of dollars)
for X in (3600, 7200):
    Y = (X - F) / c                              # millions of doses
    profit_at_cost = c * Y - X                   # profit when p = marginal cost c
    print(f"X = {X}: {Y:.0f} million doses, {1000 * Y / X:.1f} million per billion dollars, "
          f"profit at p = c: {profit_at_cost:.0f} million")
# break-even price: marginal cost plus the fixed cost per dose
print(f"Break-even price at X = 7200: {c + F / ((7200 - F) / c):.2f} dollars a dose")
```

```python
# kind: model
# Step 1: simulate the BGP with gamma = 0.7 and n = 5%
years, y, y_bgp = simulate_romer(gamma=0.7, n=0.05)
# Step 2: growth in the first and last years ([-1] is the last element),
# the exact yearly factor, and equation (5)
print(f"Simulated growth of y in 2026:  {100 * (y[1] / y[0] - 1):.2f}% a year")
print(f"Simulated growth of y in 2100:  {100 * (y[-1] / y[-2] - 1):.2f}% a year")
print(f"Exact yearly factor (1+n)^gamma: {100 * (1.05 ** 0.7 - 1):.2f}% a year")
print(f"Equation (5), gamma * n:        {100 * 0.7 * 0.05:.2f}% a year")
print(f"Two textbook cases: gamma = 2, n = 1%: {2 * 1}%;  gamma = 1/2, n = 4%: {0.5 * 4:.0f}%")
```

```python
# kind: model
# Step 1: a rise in z from 1 to 8 in 2050, against no change at all
years, y, y_bgp = simulate_romer(z_new=8.0)
years, y_old, y_old_bgp = simulate_romer()
print(f"Rise in z, growth in 2051: {100 * (y[26] / y[25] - 1):.2f}% (simulated), "
      f"{100 * (1.4 ** 0.6 - 1):.2f}% (equation 6)")
print(f"Rise in z, new BGP / old:  {y_bgp[-1] / y_old[-1]:.3f} (simulated), {8 ** 0.6:.3f} (equation 4)")
# Step 2: a rise in l from 0.03 to 0.35 in 2050, against l = 0.03 throughout
years, y, y_bgp = simulate_romer(l_old=0.03, l_new=0.35)
years, y_old, y_old_bgp = simulate_romer(l_old=0.03, l_new=0.03)
print(f"Rise in l, impact in 2050: {y[25] / y_old[25]:.3f} (simulated), {0.65 / 0.97:.3f} (equation 2)")
# the ratio of the two BGP levels, equation (4)
formula = (0.65 * 0.35 ** 0.6) / (0.97 * 0.03 ** 0.6)
print(f"Rise in l, new BGP / old:  {y_bgp[-1] / y_old[-1]:.3f} (simulated), {formula:.3f} (equation 4)")
```

```python
# kind: model
# Step 1: the BGP level with z 1% higher, relative to no change
years, y, y_bgp = simulate_romer(z_old=1.0, z_new=1.01)
years, y_old, y_old_bgp = simulate_romer()
print(f"1% higher z: BGP level changes by {100 * (y_bgp[-1] / y_old[-1] - 1):+.3f}%   (elasticity gamma = 0.6)")
# Step 2: the research-share part of equation (4) on a fine grid of shares.
# `np.linspace(0.01, 0.99, 981)` gives 981 evenly spaced shares, 0.001 apart.
shares = np.linspace(0.01, 0.99, 981)
level = (1 - shares) * shares ** 0.6
# `np.argmax(level)` is the position of the largest value; `shares[...]` picks
# the share at that position
print(f"Best research share: {shares[np.argmax(level)]:.3f}   (formula gamma / (1 + gamma) = {0.6 / 1.6:.3f})")
```

```python
# kind: model
# Step 1: the parameters of Fig. 8. One line gives several variables their
# values, in order: gamma = 2/3, n = 0.03, and so on.
gamma, n, d, s, z, l = 2 / 3, 0.03, 0.02, 0.05, 1.0, 0.1
g_y = (1 + n) ** (1.5 * gamma) - 1               # equation (7) in yearly steps
g_Y = (1 + g_y) * (1 + n) - 1                    # growth of total output
N, A, K = 1.0, z * l / n, 0.01                   # ideas on the BGP, K far below it
# Step 2: apply the six equations once a year. `range(301)` counts 0, 1, ..., 300,
# and `if year in (0, 50, 100, 300)` is true only in those years.
for year in range(301):
    Y = A ** gamma * K ** (1 / 3) * ((1 - l) * N) ** (2 / 3)
    y_star = (s / (g_Y + d)) ** 0.5 * A ** (1.5 * gamma) * (1 - l)       # equation (9)
    if year in (0, 50, 100, 300):
        print(f"Year {year:3d}: y / y* = {Y / N / y_star:.3f},  K/Y = {K / Y:.3f}")
    y_before = Y / N
    K = K + s * Y - d * K                        # investment minus depreciation
    A = A + z * l * N                            # new ideas from the researchers
    N = N * (1 + n)                              # population growth
# Step 3: compare the end point with equations (8) and (7)
y_next = A ** gamma * K ** (1 / 3) * ((1 - l) * N) ** (2 / 3) / N
print(f"Equation (8): K*/Y* = {s / (g_Y + d):.3f}")
print(f"Growth of y after 300 years: {100 * (y_next / y_before - 1):.3f}%  (equation 7: {100 * g_y:.3f}%)")
```

```python
# kind: model
# Step 1: start on the old BGP, with s = 0.05
K_over_Y = 0.05 / (g_Y + d)                      # old BGP K/Y, equation (8)
ratio = (0.6 / (g_Y + d)) / K_over_Y             # new BGP ratio over the actual ratio
N, A = 1.0, z * l / n
Y = A ** gamma * ((1 - l) * N) ** (2 / 3)        # output with K = 1 ...
K = (K_over_Y * Y) ** 1.5                        # ... rescaled: K/Y on the old BGP
Y = A ** gamma * K ** (1 / 3) * ((1 - l) * N) ** (2 / 3)
# Step 2: one year with s = 0.6
K_next = K + 0.6 * Y - d * K
A_next, N_next = A + z * l * N, N * (1 + n)
Y_next = A_next ** gamma * K_next ** (1 / 3) * ((1 - l) * N_next) ** (2 / 3)
# Step 3: compare with equation (8) and the transition formula
print(f"K/Y before the change: {K / Y:.4f}   (equation 8: {K_over_Y:.4f})")
print(f"Growth of K: {100 * (K_next / K - 1):.1f}% (simulated), {100 * ((g_Y + d) * ratio - d):.1f}% (formula)")
print(f"Growth of y: {100 * ((Y_next / N_next) / (Y / N) - 1):.1f}%")
print(f"Long-run level effect: {(0.6 / 0.05) ** 0.5:.2f}")
```

```python
# kind: model
# Step 1: the worked example of equation (10), in percent a year
output_per_hour, capital_per_hour, composition = 2.0, 2.4, 0.2
tfp = output_per_hour - capital_per_hour / 3 - composition           # the residual
print(f"TFP growth: {tfp:.1f} points, {100 * tfp / output_per_hour:.0f}% of growth")
print(f"Sum of the three contributions: {capital_per_hour / 3 + composition + tfp:.1f}% = output per hour")
# Step 2: the BGP of the combined model with gamma = 1
g_A = 1.0                                         # TFP growth on a BGP, percent a year
g_y_bgp = 1.5 * g_A                               # equation (7) with gamma = 1
capital_part = g_y_bgp / 3                        # capital per hour grows as fast as y
print(f"BGP: output per hour {g_y_bgp:.1f}%, credited to capital {capital_part:.1f}, "
      f"residual {g_y_bgp - capital_part:.1f} = TFP growth {g_A:.1f}")
```

### Drawing and data tools

```python
# kind: folded
# @title Drawing tools: the axes of the growth paths and a label at the end of a line
# Step 1: the fixed ranges and ticks of the vertical axis
Y_LOW, Y_HIGH = 0.4, 64                  # y as a multiple of its 2025 level
# ratio scale: each tick twice the one below, from 1, the 2025 level;
# no label at the bottom corner
TICKS = [1, 2, 4, 8, 16, 32, 64]
LINEAR_TICKS = [10, 20, 30, 40, 50, 60]  # linear scale: none at the corner


def vertical_axis(fig, scale):
    """Output per person on a ratio (log) or linear vertical axis, with fixed ranges.

    Arguments
        fig   : the figure to set up
        scale : "ratio" or "linear"
    """
    # Step 2: on a log axis Plotly wants the limits as powers of ten, hence
    # `np.log10`; `tickvals` sets the numbers printed on the axis
    if scale == "ratio":
        fig.update_yaxes(type="log", range=[np.log10(Y_LOW), np.log10(Y_HIGH)], tickvals=TICKS)
    else:
        fig.update_yaxes(type="linear", range=[0, Y_HIGH], tickvals=LINEAR_TICKS)
    # Step 3: the axis titles, and the years on the horizontal axis
    fig.update_yaxes(title_text=f"Output per person, y ({scale} scale, 2025 = 1)")
    fig.update_xaxes(title_text="Year", range=[2025, 2125], tickvals=[2025, 2050, 2075, 2100, 2125])


def add_label(fig, x, y, text):
    """Write a label just to the right of the point (x, y).

    Arguments
        fig  : the figure to draw on
        x, y : the point, e.g. the last year of a line and its value
        text : the label
    """
    # a trace with `mode="text"` writes words at a point of the chart
    fig.add_trace(go.Scatter(x=[x], y=[y], mode="text", text=[text], textposition="middle right",
                             cliponaxis=False, hoverinfo="skip"))
```

```python
# kind: folded
# @title Drawing tool: an experiment, the path of y between the old and new BGPs
def experiment_chart(years, y, y_old, y_new, scale):
    """Figs. 3, 4 and 8: the path of y, the old and new BGPs after 2050 and the level effect.

    Arguments
        years : the years of the simulation
        y     : output per person
        y_old : the old BGP (the path without the change)
        y_new : the new BGP
        scale : "ratio" or "linear"
    Returns
        the Plotly figure
    """
    # Step 1: the two BGPs from 2050 on, the path of y and the level-effect bar
    after = years >= 2050                                  # True for 2050 and later
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=years[after], y=y_old[after], name="Old BGP",
                             line=dict(color=GRAY, width=3, dash="dash")))
    fig.add_trace(go.Scatter(x=years[after], y=y_new[after], name="New BGP",
                             line=dict(color=GREEN, width=3, dash="dash")))
    fig.add_trace(go.Scatter(x=years, y=y, name="Output per person, y", line=dict(color=BLUE, width=3)))
    fig.add_trace(go.Scatter(x=[2103, 2103], y=[y_old[-1], y_new[-1]], name="Level effect",
                             mode="lines+markers", line=dict(color="black", width=2)))
    # Step 2: the distance between the two BGPs, as a share of the axis
    if scale == "ratio":
        gap = abs(np.log10(y_new[-1] / y_old[-1])) / np.log10(Y_HIGH / Y_LOW)
        middle = (y_old[-1] * y_new[-1]) ** 0.5
    else:
        gap = abs(y_new[-1] - y_old[-1]) / Y_HIGH
        middle = (y_old[-1] + y_new[-1]) / 2
    # Step 3: the labels at the right end, only those that do not overlap
    add_label(fig, 2105, y_old[-1], "Old BGP")
    if gap > 0.06:                      # else it would overlap the Old BGP label
        add_label(fig, 2105, y_new[-1], "New BGP")
    if gap > 0.2:                       # enough room between the two labels
        add_label(fig, 2105, middle, "Level effect")
    vertical_axis(fig, scale)
    fig.update_layout(showlegend=False)
    return fig
```

```python
# kind: folded
# @title Data tools: a palette of 44 colors and the first free color
# Step 1: `PALETTE` starts as Plotly's 24 dark colors; the loop appends the colors
# of a second palette that are dark enough to read on white (not in `LIGHT`)
LIGHT = {"#F7E1A0", "#E2E2E2", "#FBE426", "#16FF32", "#1CFFCE", "#2ED9FF"}
PALETTE = list(px.colors.qualitative.Dark24)
for color in px.colors.qualitative.Alphabet:
    if color not in LIGHT:
        PALETTE.append(color)                       # 24 + 20 = 44 distinct colors
# Step 2: this blue is close to the U.S. navy: move it to the end, so it is used last
PALETTE.remove("#2E91E5")
PALETTE.append("#2E91E5")


def first_free(used, taken):
    """The first PALETTE color not in `used`, if possible one that no name has `taken` yet.

    Arguments
        used  : the colors of the names shown together with this one
        taken : the colors that any name has already
    Returns
        a color, e.g. "#2E91E5"
    """
    # Step 1: the first color that is free; `return` leaves as soon as it finds one
    for color in PALETTE:
        if color not in used and color not in taken:
            return color
    # Step 2: every color is used next to this name: share the least-used one
    # (`.count`), from the end of the palette (far from the default view)
    best = PALETTE[0]
    for color in PALETTE:
        if used.count(color) <= used.count(best):
            best = color
    return best
```

```python
# kind: folded
# @title Data tools: one fixed color for every country or commodity
def group_colors(names, groups, fixed=None):
    """Give each name a color that no other name in its groups uses, as far as the palette allows.

    Arguments
        names  : every country (or commodity)
        groups : the lists of names shown together (the menu views)
        fixed  : {name: color} for the textbook's countries, so the default view keeps
                 the book's colors (None for none)
    Returns
        a dictionary {name: color}
    """
    # Step 1: start from the fixed colors. `fixed or {}` is `fixed` when it is given
    # and an empty dictionary when it is None; `dict(...)` copies it, so the
    # original stays unchanged.
    colors = dict(fixed or {})
    for name in names:
        # `continue` skips to the next name: this one has its color already
        if name in colors:
            continue
        # Step 2: `used` collects the colors of every name that shares a group
        # with `name`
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

## Why ideas are different

### Fig. 1: A fixed cost leads to increasing returns

```python
# kind: model
def doses(X, F=0.0):
    """Antibiotic doses from spending X, with a fixed cost of research F (Fig. 1).

    Y = (X - F) / 10 doses for X dollars. In the chart's units (X in billions of
    dollars, Y in millions of doses) this is Y = 100 (X - F), and zero until F is paid.

    Arguments
        X : spending, in billions of dollars (a number or an array)
        F : fixed cost of research, F-bar, in billions of dollars (0: none)
    Returns
        the number of doses, in millions
    """
    # `np.maximum(X - F, 0)` takes, for each number, the larger of X - F and 0:
    # output is zero until the fixed cost is covered
    return 100 * np.maximum(X - F, 0)
```

```python
# kind: model
def fixed_cost_point(F, X):
    """The average product at two scales, and the output gain from doubling X (Fig. 1).

    Average product Y/X = (1/10) (1 - F/X); here doses(X, F) / X, in millions of doses
    per billion dollars: the slope of a ray from the origin to the point (X, Y).

    Arguments
        F : fixed cost of research, F-bar, in billions of dollars
        X : the larger scale of production, in billions of dollars
    Returns
        half     : the smaller scale, X / 2
        ray_half : the average product at X / 2
        ray_full : the average product at X
        gain     : how much output grows from X / 2 to X, as text for the title
    """
    half = X / 2                       # the smaller of the two scales we compare
    # Step 1: the average product, output divided by spending, at both scales
    ray_half = doses(half, F) / half
    ray_full = doses(X, F) / X
    # Step 2: the output gain. `elif` ("else if") adds a second test: Python runs
    # the first branch whose test is true
    if doses(half, F) > 0:
        gain = f"×{doses(X, F) / doses(half, F):.2f}"
    elif doses(X, F) > 0:
        gain = "from zero"
    else:
        gain = "still zero"            # all the spending goes to research
    return half, ray_half, ray_full, gain
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, the ray slopes, the axes and the title
def fixed_cost_layout(fig, F, X, half, ray_half, ray_full, gain):
    """The ray slopes, the axes and the title of Fig. 1.

    Arguments
        fig                : the two-panel figure of fixed_cost
        F                  : fixed cost of research, F-bar, in billions of dollars
        X, half            : the two scales of production
        ray_half, ray_full : the average product at the two scales
        gain               : the output gain in panel (b), as text
    """
    # Step 1: the slopes of the two rays, written in panel (b) (`xref="x2"` and
    # `yref="y2"` are the axes of the second panel)
    if F > 0:
        fig.add_annotation(
            x=2.6,
            y=620,
            xref="x2",
            yref="y2",
            showarrow=False,
            font=dict(size=13),
            text=(
                f"Ray slopes, doses per billion dollars:<br>{ray_half:.0f} at "
                f"X = {half:.1f}, {ray_full:.0f} at X = {X:.1f}"
            ),
        )
    # Step 2: the axes, with the same vertical scale in both panels, so that (b)
    # never leaves the chart
    fig.update_xaxes(
        title_text="Input, X (billions of dollars)",
        range=[0, 10],
        tickvals=[2, 4, 6, 8, 10],     # no label at the bottom-left corner
    )
    fig.update_yaxes(range=[0, 1000])
    # Step 3: the title reports the output gain in both panels
    fig.update_layout(
        title=(
            f"Doubling X from {half:.1f} to {X:.1f} billion: "
            f"output ×2 in (a), {gain} in (b)"
        ),
        yaxis=dict(title="Output, Y (millions of doses)"),
        showlegend=False,
    )
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, constant returns and a fixed cost
def fixed_cost(F=2.5, X=7.2):
    """Constant returns (a), and the same technology with a fixed cost F (b).

    Draws Fig. 1 (adapted from Fig. 6.1 in Jones): a dot at two scales of production
    in panel (a), and in panel (b) a dashed ray to each scale, whose slope is the
    average product Y/X.

    Arguments
        F : fixed cost of research, F-bar, in billions of dollars
        X : the larger scale of production, in billions of dollars
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (fixed_cost_point)
    half, ray_half, ray_full, gain = fixed_cost_point(F, X)
    x = np.linspace(0, 10, 201)        # spending from 0 to 10 billion dollars

    # Step 2: `make_subplots(rows=1, cols=2)` makes two panels side by side, and
    # `row=..., col=...` tells `add_trace` which panel to draw in
    fig = make_subplots(
        rows=1,
        cols=2,
        subplot_titles=(
            "(a) Constant returns: Y = X/10",
            f"(b) Fixed cost F̄ = {F} billion",
        ),
    )
    # the production function without (a) and with (b) the fixed cost
    curve_a = go.Scatter(x=x, y=doses(x), line=dict(color=TEAL, width=3))
    fig.add_trace(curve_a, row=1, col=1)
    curve_b = go.Scatter(x=x, y=doses(x, F), line=dict(color=GREEN, width=3))
    fig.add_trace(curve_b, row=1, col=2)

    # Step 3: at both scales, a dot in (a) and a ray from the origin in (b)
    for scale in [half, X]:
        dot = go.Scatter(
            x=[scale],
            y=[doses(scale)],
            marker=dict(color="black", size=10),
        )
        fig.add_trace(dot, row=1, col=1)
        ray = go.Scatter(
            x=[0, scale],
            y=[0, doses(scale, F)],
            mode="lines+markers",
            marker=dict(color="black", size=[0, 10]),   # a dot at the far end only
            line=dict(color="black", dash="dash"),
        )
        fig.add_trace(ray, row=1, col=2)
    fixed_cost_layout(fig, F, X, half, ray_half, ray_full, gain)
    return fig
```

```python
# kind: widget
# Fig. 1 with sliders. `interact` turns each argument of fixed_cost into a slider,
# and draws the figure again every time you move one. The `;` at the end only
# hides an extra line of text.
interact(
    fixed_cost,
    F=FloatSlider(value=2.5, min=0.0, max=5.0, step=0.5,
                  description="fixed cost F̄ (billions)", style=WIDE),
    X=FloatSlider(value=7.2, min=5.0, max=10.0, step=0.2,
                  description="scale of production X", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 1 with a precomputed slider for the fixed cost
# one picture of Fig. 1 per value of F
slider_figure(
    fixed_cost,
    "F",
    [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5],     # the values of F
    start=2.5,
    label="fixed cost F̄ (billions)",
)
```

```python
# kind: model
# Pricing at marginal cost: spend 2.5 billion on research and 2.5 on production
X = 5.0                            # total spending, billions of dollars
Y = doses(X, F=2.5)                # millions of doses
revenue = Y * 10 / 1000            # billions of dollars at a price of $10 a dose
print(f"Spending {X} billion gives {Y:.0f} million doses")
# profit: revenue minus all the spending, research included
print(
    f"Revenue at marginal cost: {revenue:.1f} billion; "
    f"profit: {revenue - X:.1f} billion"
)
```

```python
# kind: model
# Your turn: try it here

```

## The Romer model: growth from ideas

### Fig. 2: The balanced growth path in the Romer model

```python
# kind: model
def romer_growth(gamma, n):
    """The balanced growth path of the Romer model, and its growth rate (Fig. 2).

    Equation (5): g_y* = gamma n-bar; simulate_romer gives the path year by year.

    Arguments
        gamma : the importance of ideas, gamma
        n     : population growth rate, n-bar
    Returns
        years  : the years 2025-2100
        y      : output per person in each year (2025 = 1)
        growth : the growth rate of y, in percent a year
    """
    years, y, y_bgp = simulate_romer(gamma=gamma, n=n)
    # growth from the first year to the second: on the BGP it is the same every year
    growth = 100 * (y[1] / y[0] - 1)
    return years, y, growth
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, the balanced growth path
def romer_bgp(gamma=0.7, n=0.05, scale="ratio"):
    """Output per person on the balanced growth path of the Romer model (2025 = 1).

    Draws Fig. 2 (adapted from Fig. 6.2 in Jones).

    Arguments
        gamma : the importance of ideas, gamma
        n     : population growth rate, n-bar
        scale : "ratio" or "linear", the vertical scale
    Returns
        a Plotly figure
    """
    # Step 1: the path and its growth rate (romer_growth)
    years, y, growth = romer_growth(gamma, n)

    # Step 2: `go.Figure()` starts an empty chart, and `add_trace` adds a line
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=years,
            y=y,
            name="Output per person, y",
            line=dict(color=BLUE, width=3),
        )
    )
    # a label at the end of the line, and the axes (tools from "Model in code")
    add_label(fig, 2101, y[-1], "Constant growth")
    vertical_axis(fig, scale)

    # Step 3: the title reports the growth rate, gamma*n and y in 2100
    fig.update_layout(
        title=(
            f"Constant growth of {growth:.2f}% a year "
            f"(γ·n = {100 * gamma * n:.2f}%); "
            f"y in 2100 = {y[-1]:.1f} × its 2025 level"
        ),
        showlegend=False,
    )
    return fig
```

```python
# kind: widget
# Fig. 2 with sliders. `ToggleButtons` shows its options as buttons: here the
# vertical scale. n moves in steps of 0.005, shown with three decimals
interact(
    romer_bgp,
    gamma=FloatSlider(value=0.7, min=0.1, max=1.0, step=0.1,
                      description="importance of ideas γ", style=WIDE),
    n=FloatSlider(value=0.05, min=0.01, max=0.05, step=0.005,
                  description="population growth n",
                  style=WIDE, readout_format=".3f"),
    scale=ToggleButtons(options=["ratio", "linear"], description="vertical scale"),
);
```

```python
# kind: website
# @title Website version: Fig. 2 with a precomputed slider for γ and scale buttons
# Step 1: one picture of Fig. 2 per value of gamma
fig = slider_figure(
    romer_bgp,
    "gamma",
    [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0],     # the values of gamma
    start=0.7,
    label="importance of ideas γ",
)
# Step 2: two buttons switch the vertical axis between a ratio and a linear scale,
# with the same ranges and ticks as `vertical_axis`
fig.update_layout(
    updatemenus=[
        dict(
            type="buttons",
            direction="right",
            x=0.01,
            y=0.98,
            xanchor="left",
            yanchor="top",
            buttons=[
                dict(
                    label="ratio scale",
                    method="relayout",
                    args=[{
                        "yaxis.type": "log",
                        "yaxis.range": [np.log10(Y_LOW), np.log10(Y_HIGH)],
                        "yaxis.tickvals": TICKS,
                        "yaxis.title.text":
                            "Output per person, y (ratio scale, 2025 = 1)",
                    }],
                ),
                dict(
                    label="linear scale",
                    method="relayout",
                    args=[{
                        "yaxis.type": "linear",
                        "yaxis.range": [0, Y_HIGH],
                        "yaxis.tickvals": LINEAR_TICKS,
                        "yaxis.title.text":
                            "Output per person, y (linear scale, 2025 = 1)",
                    }],
                ),
            ],
        )
    ]
)
fig
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 3: A rise in research productivity

```python
# kind: model
def z_experiment(z_new):
    """The experiment of Fig. 3: research productivity rises from 1 to z_new in 2050.

    The Romer model with and without the change (simulate_romer). By equation (4),
    the new BGP is higher than the old one by the factor (z_new / z)^gamma.

    Arguments
        z_new : new research productivity, z-bar'
    Returns
        years  : the years 2025-2100
        y      : output per person with the change
        y_old  : output per person without it, the old BGP
        y_bgp  : the new BGP
        level  : the new BGP over the old one, the level effect
        growth : the growth of y in 2051, in 2100 and on the old BGP, in percent
    """
    # Step 1: the economy with the change, and the old BGP: a simulation in which
    # nothing changes
    years, y, y_bgp = simulate_romer(z_new=z_new)
    years, y_old, y_old_bgp = simulate_romer()
    # Step 2: the level effect in the last year, 2100
    level = y_bgp[-1] / y_old[-1]
    # Step 3: growth rates; y[25] is 2050, y[26] is 2051 and y[-1] is 2100
    growth = (
        100 * (y[26] / y[25] - 1),     # just after the change
        100 * (y[-1] / y[-2] - 1),     # in 2100
        100 * (y[1] / y[0] - 1),       # on the old BGP, before the change
    )
    return years, y, y_old, y_bgp, level, growth
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, a rise in research productivity
def rise_in_z(z_new=8.0, scale="ratio"):
    """Output per person when research productivity rises from 1 to z_new in 2050.

    Draws Fig. 3 (adapted from Fig. 6.3 in Jones).

    Arguments
        z_new : new research productivity, z-bar'
        scale : "ratio" or "linear", the vertical scale
    Returns
        a Plotly figure
    """
    # Step 1: the experiment (z_experiment)
    years, y, y_old, y_bgp, level, growth = z_experiment(z_new)
    growth_2051, growth_2100, growth_bgp = growth
    # Step 2: the path between the two BGPs (experiment_chart, from "Model in
    # code"), and a title with the level effect and the growth rates
    fig = experiment_chart(years, y, y_old, y_bgp, scale)
    fig.update_layout(
        title=(
            f"New BGP ×{level:.2f} the old | growth {growth_2051:.1f}% in 2051, "
            f"{growth_2100:.1f}% in 2100 (BGP: {growth_bgp:.1f}%)"
        )
    )
    return fig
```

```python
# kind: widget
# Fig. 3 with a slider for the new research productivity, and buttons for the scale
interact(
    rise_in_z,
    z_new=FloatSlider(value=8.0, min=0.5, max=10.0, step=0.5,
                      description="new research productivity z̄'", style=WIDE),
    scale=ToggleButtons(options=["ratio", "linear"], description="vertical scale"),
);
```

```python
# kind: website
# @title Website version: Fig. 3 with a precomputed slider for research productivity
# one picture of Fig. 3 per value of z-bar'
slider_figure(
    rise_in_z,
    "z_new",
    [0.5, 1.0, 2.0, 4.0, 6.0, 8.0, 10.0],     # the values of z-bar'
    start=8.0,
    label="new research productivity z̄'",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 4: A rise in the research share

```python
# kind: model
def l_experiment(l_new):
    """The experiment of Fig. 4: the research share rises from 0.03 to l_new in 2050.

    The Romer model with and without the change (simulate_romer). By equation (4),
    the new BGP is higher than the old one by (1 - l') l'^gamma / ((1 - l) l^gamma).

    Arguments
        l_new : new research share, l-bar'
    Returns
        years       : the years 2025-2100
        y           : output per person with the change
        y_old       : output per person without it, the old BGP
        y_bgp       : the new BGP
        level       : the new BGP over the old one, the level effect
        impact      : the change of y in 2050 compared with the old path, in percent
        growth_2051 : the growth of y in 2051, in percent
    """
    # Step 1: the economy with the change, and the old BGP (no change)
    years, y, y_bgp = simulate_romer(l_old=0.03, l_new=l_new)
    years, y_old, y_old_bgp = simulate_romer(l_old=0.03, l_new=0.03)
    # Step 2: the level effect in 2100, and the change on impact in 2050 (y[25])
    level = y_bgp[-1] / y_old[-1]
    impact = 100 * (y[25] / y_old[25] - 1)
    # Step 3: growth in 2051 (y[26]), the first year after the change
    growth_2051 = 100 * (y[26] / y[25] - 1)
    return years, y, y_old, y_bgp, level, impact, growth_2051
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, a rise in the research share
def rise_in_l(l_new=0.35, scale="ratio"):
    """Output per person when the research share rises from 0.03 to l_new in 2050.

    Draws Fig. 4 (adapted from Fig. 6.4 in Jones).

    Arguments
        l_new : new research share, l-bar'
        scale : "ratio" or "linear", the vertical scale
    Returns
        a Plotly figure
    """
    # Step 1: the experiment (l_experiment)
    years, y, y_old, y_bgp, level, impact, growth_2051 = l_experiment(l_new)
    # Step 2: the path between the two BGPs (experiment_chart), and a title with
    # the impact, the level effect and the growth in 2051
    fig = experiment_chart(years, y, y_old, y_bgp, scale)
    fig.update_layout(
        title=(
            f"Impact in 2050: {impact:+.1f}% | new BGP ×{level:.2f} the old | "
            f"growth in 2051: {growth_2051:.1f}%"
        )
    )
    return fig
```

```python
# kind: widget
# Fig. 4 with a slider for the new research share, and buttons for the scale
interact(
    rise_in_l,
    l_new=FloatSlider(value=0.35, min=0.05, max=0.75, step=0.05,
                      description="new research share ℓ̄'", style=WIDE),
    scale=ToggleButtons(options=["ratio", "linear"], description="vertical scale"),
);
```

```python
# kind: website
# @title Website version: Fig. 4 with a precomputed slider for the new research share
# one picture of Fig. 4 per value of l-bar'
slider_figure(
    rise_in_l,
    "l_new",
    [0.05, 0.1, 0.2, 0.35, 0.5, 0.65, 0.75],     # the values of l-bar'
    start=0.35,
    label="new research share ℓ̄'",
)
```

```python
# kind: model
def bgp_level(l, gamma=0.6):
    """The part of the BGP level that depends on the research share.

    Equation (4): y* is proportional to (1 - l) l^gamma.

    Arguments
        l     : the research share, l-bar
        gamma : the importance of ideas, gamma
    Returns
        (1 - l) l^gamma
    """
    return (1 - l) * l ** gamma


# Step 1: the level effect of each new share, against the old share 0.03.
# `rows = []` starts an empty list, and the loop appends one [share, ratio] pair
rows = []
for l_new in [0.03, 0.1, 0.2, 0.3, 0.35, 0.4, 0.5, 0.65, 0.8]:
    rows.append([l_new, bgp_level(l_new) / bgp_level(0.03)])
print(f"The level effect is largest at l = gamma / (1 + gamma) = {0.6 / 1.6:.3f}")
# Step 2: `pd.DataFrame(rows, columns=[...])` turns the list of rows into a table,
# and `.round(2)` keeps two decimals
pd.DataFrame(rows, columns=["new research share", "new BGP / old BGP"]).round(2)
```

```python
# kind: model
# Your turn: try it here

```

## Ideas and growth in the data

### Fig. 5: The real price of industrial commodities

```python
# kind: model
# Load the data of Fig. 5. `pd.read_csv` reads a data file into a DataFrame, a
# table with named columns; `.head()` shows its first five rows, always a good
# first look at new data.
prices = pd.read_csv(DATA_URL + "fig6-5.csv")
prices.head()
```

```python
# kind: model
# The index, with the years as labels: `prices.set_index("year")` makes the years
# the row labels, so that `index[2000]` picks the value for 2000
index = prices.set_index("year").commodity_index
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, the real commodity price index
# Step 1: `px.line` draws a line chart straight from the table: `x` and `y` name
# its columns, and `labels` gives them readable names on the axes
fig = px.line(
    prices,
    x="year",
    y="commodity_index",
    labels={
        "year": "Year",
        "commodity_index": "Equally weighted price index (1900 = 100)",
    },
    title=(
        f"Real commodity prices fell from 100 in 1900 to {index[2000]:.0f} in 2000, "
        f"then rose to {index[2011]:.0f} in 2011"
    ),
)
fig.update_traces(line=dict(color=TEAL, width=3))
# Step 2: `add_hline` draws a horizontal line: here at 100 (1900) and at 20
fig.add_hline(y=100, line_dash="dash", line_color=GRAY)
fig.add_hline(y=20, line_dash="dash", line_color=GRAY)
# Step 3: fixed axes, with no label at the bottom-left corner
fig.update_layout(yaxis_range=[0, 140], xaxis_range=[1900, 2026])
fig.update_yaxes(tickvals=[20, 40, 60, 80, 100, 120, 140])
fig.show()
```

```python
# kind: model
# The fall and the rise of the index. `.idxmin()` gives the year of the lowest
# value, and `.min()` the value itself
print(f"Peak during World War I, 1916:  {index[1916]:.1f}")
print(f"Lowest value, {index.idxmin()}:            {index.min():.1f}")
print(
    f"Fall from 1900 to 2000:         factor {index[1900] / index[2000]:.1f} "
    f"(textbook: almost 5)"
)
print(f"Rise from 2000 to 2011:         factor {index[2011] / index[2000]:.2f}")
print(f"Latest year, 2025:              {index[2025]:.1f}")
```

```python
# kind: model
# Step 1: the six price columns; `prices[COMMODITIES]` keeps only these columns
COMMODITIES = [
    "aluminum_real_1900_100",
    "coal_real_1900_100",
    "copper_real_1900_100",
    "lead_real_1900_100",
    "iron_ore_real_1900_100",
    "zinc_real_1900_100",
]
# Step 2: the index rebuilt two ways. `.mean(axis=1)` averages across the columns
# of each row (one average per year); the geometric mean averages the logs, and
# `np.exp` turns the result back into a price
check = pd.DataFrame(
    {
        "year": prices.year,
        "index in the file": prices.commodity_index,
        "geometric mean": np.exp(np.log(prices[COMMODITIES]).mean(axis=1)),
        "arithmetic mean": prices[COMMODITIES].mean(axis=1),
    }
)
# Step 3: a few years; `.isin([...])` keeps the listed years
check[check.year.isin([1900, 1950, 2000, 2022, 2025])].round(1)
```

```python
# kind: model
# Step 1: readable names for the index and the six prices
NAMES = {
    "commodity_index": "Index",
    "aluminum_real_1900_100": "Aluminum",
    "coal_real_1900_100": "Coal",
    "copper_real_1900_100": "Copper",
    "lead_real_1900_100": "Lead",
    "iron_ore_real_1900_100": "Iron ore",
    "zinc_real_1900_100": "Zinc",
}
# Step 2: `.melt(id_vars="year")` turns the price columns into rows: the old
# column names go into a new column (`var_name`) and the numbers into another
# (`value_name`)
long = prices.melt(
    id_vars="year",
    value_vars=list(NAMES),
    var_name="series",
    value_name="price",
)
# `.map(NAMES)` replaces each column name with its readable name, using the
# dictionary NAMES
long["commodity"] = long.series.map(NAMES)
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, the six commodities and the index
# Step 1: one line per commodity, on a ratio scale (`log_y=True`)
fig = px.line(
    long,
    x="year",
    y="price",
    color="commodity",
    log_y=True,
    color_discrete_sequence=[
        "black", "#5aa0d8", "#7fb23a", "#e0a33b", "#b04a5a", "#16528c", "#008070",
    ],
    labels={
        "year": "Year",
        "price": "Real price (1900 = 100, ratio scale)",
        "commodity": "Commodity",
    },
    title="Aluminum became far cheaper; coal spiked in 2022",
)
# Step 2: thin lines, and a thick black line for the index (`selector` picks the
# line named "Index")
fig.update_traces(line=dict(width=1.5))
fig.update_traces(line=dict(color="black", width=4), selector=dict(name="Index"))
# Step 3: the ticks and the range of the ratio scale, with no corner label
fig.update_yaxes(
    tickvals=[10, 20, 50, 100, 200, 500, 1000],
    range=[np.log10(4), np.log10(1000)],
)
fig.show()
```

```python
# kind: model
# The six real prices in the latest year; `.loc[2025, COMMODITIES]` picks the row
# of 2025 and the six price columns
latest = prices.set_index("year").loc[2025, COMMODITIES]
print("Real prices in 2025 (1900 = 100):")
print(latest.round(1))
# coal in 2022, the year of its spike; `round(x, 1)` keeps one decimal
print(
    "Coal in 2022:",
    round(prices.set_index("year").loc[2022, "coal_real_1900_100"], 1),
)
```

```python
# kind: model
# Load the wider file: the real prices of 40 commodities, one row per commodity
# and year
commodities = pd.read_csv(DATA_URL + "commodity_prices.csv")
commodities.head()
```

```python
# kind: model
# The commodities of the list, A to Z, and the textbook's six (the default choice)
ALL_COMMODITIES = sorted(commodities.commodity.unique())
SIX = ("Aluminum", "Coal", "Copper", "Iron ore", "Lead", "Zinc")


def commodity_data(names):
    """The rows of the chosen commodities, and how many became cheaper (Fig. 5).

    Arguments
        names : the commodities to keep
    Returns
        chosen  : their rows of `commodities`, one per commodity and year
        latest  : the latest row of each commodity
        cheaper : how many of them cost less in their latest year than in 1900
    """
    # Step 1: `.isin(names)` keeps the rows whose commodity is in `names`
    chosen = commodities[commodities.commodity.isin(names)]
    # Step 2: `.groupby("commodity").last()` keeps the last row of each commodity,
    # its latest year; a price below 100 is below its 1900 level
    latest = chosen.groupby("commodity").last()
    cheaper = (latest.real_price_1900_100 < 100).sum()
    return chosen, latest, cheaper
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, a fixed color for every commodity
# `group_colors` (from "Model in code") gives each commodity one color, different
# from the others in the two website views: the textbook's six, and all 40
COMMODITY_COLORS = group_colors(ALL_COMMODITIES, [SIX, ALL_COMMODITIES])
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, any of the 40 commodities
def commodity_chart(names=SIX):
    """Real prices of any of the 40 commodities (1900 = 100, ratio scale).

    Draws Fig. 5, extended (inspired by Fig. 6.5 in Jones).

    Arguments
        names : the commodities to draw
    Returns
        a Plotly figure
    """
    # Step 1: the data (commodity_data); a chart with only a title when nothing
    # is chosen
    chosen, latest, cheaper = commodity_data(names)
    if len(chosen) == 0:
        return go.Figure(layout=dict(title="Pick at least one commodity"))
    # Step 2: the title; with a single commodity, its latest price
    title = (
        f"{cheaper} of these {len(latest)} commodities cost less in their latest "
        "year than in 1900"
    )
    if len(latest) == 1:
        price, year = latest.real_price_1900_100.iloc[0], latest.year.iloc[0]
        title = f"{names[0]}: {price:.0f} in {year} (1900 = 100)"
    # Step 3: one line per commodity, on a ratio scale; `color_discrete_map` gives
    # each line its fixed color from COMMODITY_COLORS
    fig = px.line(
        chosen,
        x="year",
        y="real_price_1900_100",
        color="commodity",
        log_y=True,
        hover_name="commodity",
        color_discrete_map=COMMODITY_COLORS,
        title=title,
        labels={
            "year": "Year",
            "real_price_1900_100": "Real price (1900 = 100, ratio scale)",
            "commodity": "Commodity",
        },
    )
    # Step 4: the vertical axis runs between whole powers of ten (`np.floor`
    # rounds down, `np.ceil` rounds up), with a dashed line at the 1900 level
    low = 10 ** np.floor(np.log10(chosen.real_price_1900_100.min()))
    high = 10 ** np.ceil(np.log10(chosen.real_price_1900_100.max()))
    fig.add_hline(y=100, line_dash="dash", line_color=GRAY)
    fig.update_yaxes(
        range=[np.log10(low), np.log10(high)],
        tickvals=[1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 2000, 5000],
    )
    fig.update_xaxes(
        range=[1900, 2026],
        tickvals=[1920, 1940, 1960, 1980, 2000, 2020],     # no corner label
    )
    return fig
```

```python
# kind: widget
# Fig. 5 with a list of commodities. A `SelectMultiple` is a list in which you can
# pick several items: hold Ctrl (Cmd on a Mac) while you click
interact(
    commodity_chart,
    names=SelectMultiple(options=ALL_COMMODITIES, value=SIX, rows=10,
                         description="commodities", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 5 with all 40 commodities (click a name to add it)
# Step 1: every commodity in one chart, with two buttons: the textbook's six
# (the others a click away in the legend) or all 40
fig = commodity_chart(tuple(ALL_COMMODITIES))
# Bolivia's main export commodities, one legend entry for the seven lines
BOLIVIA_EXPORTS = ["Natural gas", "Zinc", "Silver", "Tin", "Lead", "Gold", "Beef"]
for name in BOLIVIA_EXPORTS:
    one = commodities[commodities.commodity == name]
    fig.add_scatter(
        x=one.year,
        y=one.real_price_1900_100,
        name="Bolivia's main exports",
        legendgroup="Bolivia",
        showlegend=(name == BOLIVIA_EXPORTS[0]),     # one entry for the seven
        text=one.commodity,
        hovertemplate="Bolivia's exports: %{text}, %{x}: %{y:.0f}<extra></extra>",
        line=dict(color=COMMODITY_COLORS[name], width=4, dash="dot"),
    )
legend_menu(fig, SIX, label="The textbook's six")
# Step 2: the title counts the cheaper commodities among all 40
last_rows = commodities.groupby("commodity").last()
cheaper_all = (last_rows.real_price_1900_100 < 100).sum()
fig.update_layout(
    title=(
        f"{cheaper_all} of the 40 commodities cost less in their latest year "
        "than in 1900"
    )
)
fig.update_yaxes(autorange=True)          # the axis adapts to the commodities you add
# Step 3: Bolivia's seven lines wait in the legend (hide_bolivia)
hide_bolivia(fig)
```

```python
# kind: model
# Step 1: the Simon-Ehrlich bet, the change of four metal prices from 1980 to 1990,
# in percent. `.pivot` makes one column per commodity, with the years as labels
change = commodities.pivot(
    index="year",
    columns="commodity",
    values="real_price_1900_100",
)
bet = change.loc[[1980, 1990], ["Chromium", "Copper", "Nickel", "Tin"]]
print((100 * (bet.loc[1990] / bet.loc[1980] - 1)).round(1))
# Step 2: how many of the 40 are cheaper than in 1900 (`last_rows` comes from the
# website cell), and the latest prices of the others, from low to high
print(
    "Cheaper than in 1900:",
    (last_rows.real_price_1900_100 < 100).sum(),
    "of",
    len(last_rows),
)
print(
    last_rows[last_rows.real_price_1900_100 > 100]
    .real_price_1900_100.sort_values()
    .round(1)
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 6: A slowdown in U.S. economic growth?

```python
# kind: model
# Load real GDP per person for every year, and the dates of the U.S. recessions;
# `.tail()` shows the last five rows
gdp = pd.read_csv(DATA_URL + "us_gdp_pc.csv")
recessions = pd.read_csv(DATA_URL + "recessions.csv")
gdp.tail()
```

```python
# kind: model
def slowdown_data(window):
    """Average growth of U.S. GDP per person over the preceding years (Fig. 6).

    average growth = 100 (ln y_t - ln y_(t - window)) / window, percent a year

    Arguments
        window : the number of years in the average
    Returns
        table  : one row per year from 1960, with the average growth in `growth`
        before : its mean over 1960-2006
        since  : its mean from 2009 on
    """
    # Step 1: `gdp.copy()` makes a copy of the table, so that adding a column here
    # leaves `gdp` itself unchanged
    table = gdp.copy()
    # Step 2: `.shift(window)` moves a column down by `window` rows, so in each row
    # it gives the value from `window` years earlier; `np.log` is the natural log
    table["growth"] = (
        100 * (np.log(table.gdp_pc) - np.log(table.gdp_pc.shift(window))) / window
    )
    table = table[table.year >= 1960]
    # Step 3: the mean before the Great Recession, and since its end
    before = table[table.year <= 2006].growth.mean()
    since = table[table.year >= 2009].growth.mean()
    return table, before, since
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, a slowdown in U.S. growth
# Bolivia's real GDP per person (Penn World Table), for its line in the legend
bolivia = pd.read_csv(DATA_URL + "bolivia.csv")
bolivia_gdp = bolivia[bolivia.series == "gdp_pc_pwt"].set_index("date").value


def slowdown_chart(window=10):
    """Average annual growth of U.S. GDP per person over the preceding years.

    Draws Fig. 6 (inspired by Fig. 6.6 in Jones), with the recessions shaded.

    Arguments
        window : the number of years in the average
    Returns
        a Plotly figure
    """
    # Step 1: the data (slowdown_data)
    table, before, since = slowdown_data(window)
    # Step 2: the line of average growth, with both means in the title
    fig = px.line(
        table,
        x="year",
        y="growth",
        labels={"year": "Year", "growth": f"{window}-year average growth (%)"},
        title=(
            f"{window}-year average growth of GDP per person: {before:.1f}% in "
            f"1960–2006, {since:.1f}% since 2009"
        ),
    )
    fig.update_traces(line=dict(color=BLUE, width=3))
    # Step 3: a band for each recession. The `for` loop with `zip` hands over one
    # (start, end) pair at a time, and `fig.add_vrect` shades the band between them
    for start, end in zip(recessions.peak_year, recessions.trough_year):
        fig.add_vrect(x0=start, x1=end, fillcolor=BLUE, opacity=0.12, line_width=0)
    fig.update_layout(yaxis_range=[-0.5, 4.5], xaxis_range=[1959, 2026])
    # Step 4: Bolivia's average growth over the same years, a click away in the
    # legend (its 1980s values fall below the fixed axis)
    g = 100 * (np.log(bolivia_gdp) - np.log(bolivia_gdp.shift(window))) / window
    g = g[g.index >= 1960]
    fig.add_scatter(
        x=g.index,
        y=g,
        name="Bolivia (PWT)",
        meta="BOL",
        visible="legendonly",
        line=dict(color="#c0392b", width=2),
    )
    # Step 5: Bolivia's legend entry inside the plot, in the empty top-right corner,
    # so the plot keeps its full width
    fig.update_layout(
        legend=dict(
            x=0.99,
            xanchor="right",
            y=0.99,
            yanchor="top",
            bgcolor="rgba(0,0,0,0)",
        )
    )
    return fig
```

```python
# kind: widget
# Fig. 6 with a menu. A `Dropdown` is a menu of choices: here the number of years
# in the average
interact(
    slowdown_chart,
    window=Dropdown(options=[5, 10, 15, 20], value=10,
                    description="years in the average", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 6 with a precomputed slider for the years averaged
# Step 1: one picture of Fig. 6 per number of years in the average
fig = slider_figure(
    slowdown_chart,
    "window",
    [5, 10, 15, 20],     # the numbers of years
    start=10,
    label="years in the average",
)
# Step 2: Bolivia's line waits in the legend in every step (hide_bolivia_steps)
hide_bolivia_steps(fig)
```

```python
# kind: model
# The 10-year averages of the textbook's figure, with the years as labels;
# `.loc[1960:2006]` picks the years 1960 to 2006
ten = pd.read_csv(DATA_URL + "fig6-6.csv").set_index("year").gdp_pc_growth_10yr
print(
    f"Mean 1960-2006: {ten.loc[1960:2006].mean():.2f}%   (range "
    f"{ten.loc[1960:2006].min():.2f} to {ten.loc[1960:2006].max():.2f})"
)
print(
    f"Mean 2009-2018: {ten.loc[2009:2018].mean():.2f}%   "
    f"(lowest: {ten.min():.2f} in {ten.idxmin()})"
)
print(
    f"1983: {ten[1983]:.2f}%   1985: {ten[1985]:.2f}%   "
    "(the quick rebound after 1982)"
)
print(f"2019-2025:", ten.loc[2019:2025].round(2).tolist())
```

```python
# kind: model
# The four indexes of the BLS, one row per year
accounts = pd.read_csv(DATA_URL + "growth_accounting.csv").set_index("year")


def period_growth(start, end):
    """Average annual growth of every index from start to end (Table 6.2).

    100 ln(X_end / X_start) / (end - start), in percent a year (log points)

    Arguments
        start, end : the first and the last year
    Returns
        one growth rate per index: output per hour, K/L, labor composition and TFP
    """
    # `.loc[end]` picks the row of one year. Dividing two rows divides them column
    # by column, so one line gives the growth of all four indexes
    return 100 * np.log(accounts.loc[end] / accounts.loc[start]) / (end - start)


# Table 6.2: one column per period, then a dictionary of columns becomes a table
columns = {}
for start, end in [
    (1948, 2021), (1948, 1973), (1973, 1995),
    (1995, 2003), (2003, 2021), (2003, 2025),
]:
    columns[f"{start}–{end}"] = period_growth(start, end)
table62 = pd.DataFrame(columns)
table62.index = [
    "Output per hour, Y/L",
    "Contribution of K/L",
    "Labor composition",
    "Contribution of TFP, A",
]
table62.round(1)
```

```python
# kind: model
# The textbook's Table 6.2, with the same row names as ours
book = pd.DataFrame(
    {
        "1948–2021": [2.4, 0.9, 0.2, 1.2],
        "1948–1973": [3.3, 1.0, 0.2, 2.1],
        "1973–1995": [1.5, 0.8, 0.2, 0.5],
        "1995–2003": [3.2, 1.4, 0.3, 1.5],
        "2003–2021": [1.8, 0.8, 0.3, 0.7],
    },
    index=table62.index,
)
book
```

```python
# kind: model
# Step 1: our table (the book's periods only, one decimal) minus the book's
print("Our table minus the book's table:")
print(table62[book.columns].round(1) - book)
# Step 2: equation (10): the three contributions should add up to output per hour
gap = table62.iloc[1:].sum() - table62.iloc[0]      # in every period
print(
    "\nLargest gap between the sum of contributions and output per hour: "
    f"{gap.abs().max():.3f}"
)
```

```python
# kind: model
# Load the Penn World Table data: one row per country and year
world = pd.read_csv(DATA_URL + "gdp_pc_countries.csv")
world.head()
```

```python
# kind: model
# The countries of the list, and each country's region: `zip` pairs the two
# columns row by row, and `dict(...)` turns the pairs into a dictionary
ALL_COUNTRIES = sorted(world.country.unique())
GROWTH_REGIONS = dict(zip(world.country, world.region))


def growth_table(names, window):
    """Average growth of GDP per person over the preceding `window` years (Fig. 6).

    100 (ln y_t - ln y_(t - window)) / window, for the chosen countries, 1960 on

    Arguments
        names  : the countries
        window : the number of years in the average
    Returns
        one table, with a row per country and year that has a growth rate
    """
    pieces = [world.head(0)]           # an empty table first, so concat always works
    # one country at a time, the growth rate with `.shift(window)` as before
    for name in names:
        one = world[world.country == name].copy()
        one["growth"] = (
            100 * (np.log(one.gdp_pc) - np.log(one.gdp_pc.shift(window))) / window
        )
        pieces.append(one[one.year >= 1960].dropna(subset=["growth"]))
    # `pd.concat` stacks the pieces into one table
    return pd.concat(pieces)


def growth_extremes(table, names):
    """The fastest and the slowest country in the latest year (Fig. 6).

    Arguments
        table : rows of growth_table (at least one)
        names : the countries that were asked for
    Returns
        latest               : each country's latest row
        fast, slow           : the countries with the highest and the lowest growth
        fast_rate, slow_rate : their growth rates, rounded to one decimal
        missing              : the countries asked for that have no growth rate
    """
    # Step 1: `.groupby("country").last()` keeps each country's latest row, and
    # `.idxmax()` gives the country with the highest growth (`.idxmin()`, lowest)
    latest = table.groupby("country").last()
    fast, slow = latest.growth.idxmax(), latest.growth.idxmin()
    # `round(x, 1) + 0.0` turns a rounded -0.0 into 0.0
    fast_rate = round(latest.growth[fast], 1) + 0.0
    slow_rate = round(latest.growth[slow], 1) + 0.0
    # Step 2: `set(a) - set(b)` lists the names in a that are not in b: here, the
    # countries with no data
    missing = sorted(set(names) - set(table.country))
    return latest, fast, slow, fast_rate, slow_rate, missing
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, a fixed color for every country
# the website's default view, colored first
GROWTH_SHOWN = ["United States", "China", "India"]
# one color per country, different from the others in each website view (the
# default view, then one view per region); the United States keeps the book's blue
COUNTRY_COLORS = group_colors(
    GROWTH_SHOWN + ALL_COUNTRIES,
    region_groups(GROWTH_REGIONS, GROWTH_SHOWN),
    {"United States": BLUE},
)
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, growth in any countries
def growth_by_country(names=("United States",), window=10):
    """Fig. 6 for any countries, with the highest and lowest latest growth in the title.

    Draws Fig. 6, extended (inspired by Fig. 6.6 in Jones).

    Arguments
        names  : the countries to draw
        window : the number of years in the average
    Returns
        a Plotly figure
    """
    # Step 1: the data (growth_table); a chart with only a title when no country
    # has data. `", ".join(names)` glues the names into one line of text, and
    # `or` gives "pick a country" when that text is empty
    table = growth_table(names, window)
    if len(table) == 0:
        chosen = ", ".join(names) or "pick a country"
        return go.Figure(
            layout=dict(title=f"No {window}-year growth rates for: " + chosen)
        )
    # Step 2: the title, with the fastest and the slowest country (growth_extremes)
    latest, fast, slow, fast_rate, slow_rate, missing = growth_extremes(table, names)
    title = f"{window}-year growth in {latest.year.max()}: {fast} {fast_rate:.1f}%"
    if slow != fast:
        title = title + f", {slow} {slow_rate:.1f}%"
    if missing:
        title = title + " (no data: " + ", ".join(missing) + ")"
    # Step 3: one line per country, in its fixed color
    fig = px.line(
        table,
        x="year",
        y="growth",
        color="country",
        hover_name="country",
        color_discrete_map=COUNTRY_COLORS,
        title=title,
        labels={
            "year": "Year",
            "growth": f"{window}-year average growth (%)",
            "country": "Country",
        },
    )
    # Step 4: the textbook's range, widened only when needed: the loop stops
    # (`break`) at the first range that holds every growth rate
    for low, high in [(-0.5, 4.5), (-2.5, 10.5), (-10.5, 20.5), (-40.5, 40.5)]:
        if table.growth.min() >= low and table.growth.max() <= high:
            break
    fig.update_layout(yaxis_range=[low, high], xaxis_range=[1959, 2024])
    # no label at the bottom-left corner
    fig.update_xaxes(tickvals=[1970, 1980, 1990, 2000, 2010, 2020])
    return fig
```

```python
# kind: widget
# Fig. 6 for any countries: a list of countries and a menu for the window
interact(
    growth_by_country,
    names=SelectMultiple(options=ALL_COUNTRIES, value=("United States",), rows=10,
                         description="countries", style=WIDE),
    window=Dropdown(options=[5, 10, 15, 20], value=10,
                    description="years in the average", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 6 for every country (pick a region, then a country)
# Step 1: every country with a 10-year window, and a menu of regions
fig = growth_by_country(tuple(ALL_COUNTRIES), window=10)
region_menu(fig, GROWTH_REGIONS, shown=GROWTH_SHOWN, label="U.S., China, India")
hide_bolivia(fig)                         # Bolivia waits in every legend
# Step 2: the title of the default view
fig.update_layout(
    title="Growth slowed after 2007 in every G7 country, but rose in China and India"
)
fig.update_yaxes(autorange=True)          # the axis adapts to the countries you add
fig
```

```python
# kind: model
# The 10-year growth of six countries: the means over 1960-2006 and 2009-2023,
# and the values in 1970 and 2000. `.get(1970, np.nan)` gives the value for 1970,
# or "not a number" when the series has no such year
for name in ["United States", "Japan", "Germany", "Italy", "China", "India"]:
    one = world[world.country == name].set_index("year").gdp_pc
    g10 = 100 * (np.log(one) - np.log(one.shift(10))) / 10
    print(
        f"{name:14s} 1960-2006: {g10.loc[1960:2006].mean():4.1f}%   "
        f"2009-2023: {g10.loc[2009:2023].mean():4.1f}%"
        f"   1970: {g10.get(1970, np.nan):4.1f}%   "
        f"2000: {g10.get(2000, np.nan):4.1f}%"
    )
```

```python
# kind: model
# Your turn: try it here

```

## Fixed costs in practice: software

### Fig. 7: The word processor production function

```python
# kind: model
def software_economics(F, p):
    """The production function and the break-even point of the word processor (Fig. 7).

    Y = X - F copies for X > F, zero otherwise (X and Y in millions); at a price p
    the firm breaks even when pY = F + Y, so Y = F / (p - 1).

    Arguments
        F : fixed cost of creating the program, in millions of dollars
        p : price per copy, in dollars
    Returns
        X         : spending from 0 to 320 million dollars
        copies    : the copies it produces, in millions
        breakeven : the copies needed to cover all costs at price p, in millions
    """
    X = np.linspace(0, 320, 321)
    copies = np.maximum(X - F, 0)      # nothing until the program exists
    breakeven = F / (p - 1)            # copies needed to cover all costs at price p
    return X, copies, breakeven
```

```python
# kind: drawing
# @title Drawing code: Fig. 7, the word processor production function
def word_processor(F=100.0, p=20.0):
    """Copies against spending, with a fixed cost F and $1 per copy.

    Draws Fig. 7 (adapted from Fig. 6.7 in Jones), with the break-even point at p.

    Arguments
        F : fixed cost of creating the program, in millions of dollars
        p : price per copy, in dollars
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (software_economics)
    X, copies, breakeven = software_economics(F, p)
    # Step 2: the production function, and a black dot at the break-even point
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=X,
            y=copies,
            name="Production function",
            line=dict(color=TEAL, width=4),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=[F + breakeven],
            y=[breakeven],
            name=f"Break-even point at a price of {p:.0f} dollars",
            mode="markers",
            marker=dict(color="black", size=12),
        )
    )
    # Step 3: the axes, wider only when the break-even point is far out
    x_max, y_max = 210, 105
    if F + breakeven > 200:
        x_max, y_max = 320, 160
    fig.update_layout(
        title=(
            f"At a price of {p:.0f} dollars a copy, the firm breaks even at "
            f"{breakeven:.2f} million copies"
        ),
        xaxis=dict(
            title="Input, X (millions of dollars)",
            range=[0, x_max],
            tickvals=list(range(50, x_max, 50)),     # no corner label
        ),
        yaxis=dict(title="Output, Y (millions of copies)", range=[0, y_max]),
    )
    return fig
```

```python
# kind: widget
# Fig. 7 with sliders for the fixed cost and the price per copy
interact(
    word_processor,
    F=FloatSlider(value=100, min=50, max=150, step=10,
                  description="fixed cost F (millions of $)", style=WIDE),
    p=FloatSlider(value=20, min=2, max=100, step=1,
                  description="price per copy p ($)", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 7 with a precomputed slider for the price per copy
# one picture of Fig. 7 per price
slider_figure(
    word_processor,
    "p",
    [2, 3, 5, 10, 20, 50, 100],     # the prices, in dollars
    start=20,
    label="price per copy p ($)",
)
```

```python
# kind: model
# Profits when the price equals the marginal cost of $1 (in millions of dollars)
copies = 1.0                       # one million copies sold
# price = marginal cost = $1; the cost includes the fixed cost of 100 million
revenue, cost = 1.0 * copies, 100 + 1.0 * copies
print(f"Profit at a price of $1: {revenue - cost:.0f} million dollars")
# the break-even sales, Y = 100 / (p - 1), at two prices
for p in [20, 100]:
    print(f"Break-even sales at p = ${p}: {100 / (p - 1):.2f} million copies")
```

```python
# kind: model
# Your turn: try it here

```

## Combining Solow and Romer

### Fig. 8: Output after a rise in the investment rate

```python
# kind: model
def simulate_combined(s_old=0.05, s_new=0.05, gamma=2 / 3, n=0.03, d=0.02, z=1.0, l=0.1,
                      change_year=2050, first_year=2025, last_year=2100):
    """The combined Solow-Romer model, year by year; s changes to s_new in change_year.

    Y = A^gamma K^(1/3) L_y^(2/3), capital accumulates as in Chapter 5, and ideas,
    workers and population follow the Romer model. It starts on its BGP
    (equations 7 to 9).

    Arguments
        s_old, s_new : investment rate before and from change_year, s-bar and s-bar'
        gamma        : the importance of ideas, gamma
        n            : population growth rate, n-bar
        d            : depreciation rate, d-bar
        z            : research productivity, z-bar
        l            : research share, l-bar
        change_year  : the year of the change
        first_year, last_year : the first and the last year of the simulation
    Returns
        years    : the years, first_year to last_year
        y_path   : output per person in each year (1 in the first year)
        bgp_path : the BGP level for each year's investment rate (same scale)
    """
    # Step 1: the BGP growth rates, in yearly steps
    years = np.arange(first_year, last_year + 1)
    g_y = (1 + n) ** (1.5 * gamma) - 1     # output per person, equation (7)
    g_Y = (1 + g_y) * (1 + n) - 1          # total output
    # Step 2: start on the old BGP
    N = 1.0
    A = z * l * N / n                      # stock of ideas, as in the Romer model
    K = (s_old / (g_Y + d)) ** 1.5 * A ** (1.5 * gamma) * (1 - l) * N   # equation (8)
    # Step 3: one pass of the loop per year
    y_path, bgp_path = [], []
    for year in years:
        if year < change_year:
            s = s_old
        else:
            s = s_new
        Y = A ** gamma * K ** (1 / 3) * ((1 - l) * N) ** (2 / 3)   # production
        y_path.append(Y / N)
        # the BGP level, equation (9)
        bgp_path.append((s / (g_Y + d)) ** 0.5 * A ** (1.5 * gamma) * (1 - l))
        K = K + s * Y - d * K              # capital accumulation
        A = A + z * l * N                  # new ideas
        N = N * (1 + n)                    # population growth
    # Step 4: normalize, so that y = 1 in the first year
    scale = 1 / y_path[0]
    return years, scale * np.array(y_path), scale * np.array(bgp_path)
```

```python
# kind: model
def s_experiment(s_old, s_new):
    """The experiment of Fig. 8: the investment rate rises from s_old to s_new in 2050.

    The combined model with and without the change (simulate_combined). By equation
    (9), the new BGP is higher than the old one by the factor (s_new / s_old)^(1/2).

    Arguments
        s_old : old investment rate, s-bar
        s_new : new investment rate, s-bar'
    Returns
        years  : the years 2025-2100
        y      : output per person with the change
        y_old  : output per person without it, the old BGP
        y_bgp  : the new BGP
        level  : the new BGP over the old one, the level effect
        growth : the growth of y in 2051, in 2100 and on the old BGP, in percent
    """
    # Step 1: the economy with the change, and the old BGP (no change)
    years, y, y_bgp = simulate_combined(s_old=s_old, s_new=s_new)
    years, y_old, y_old_bgp = simulate_combined(s_old=s_old, s_new=s_old)
    # Step 2: the level effect in the last year, 2100
    level = y_bgp[-1] / y_old[-1]
    # Step 3: growth rates; y[25] is 2050, y[26] is 2051 and y[-1] is 2100
    growth = (
        100 * (y[26] / y[25] - 1),     # just after the change
        100 * (y[-1] / y[-2] - 1),     # in 2100
        100 * (y[1] / y[0] - 1),       # on the old BGP, before the change
    )
    return years, y, y_old, y_bgp, level, growth
```

```python
# kind: drawing
# @title Drawing code: Fig. 8, a rise in the investment rate
def rise_in_s(s_old=0.05, s_new=0.6, scale="ratio"):
    """Output per person when the investment rate rises from s_old to s_new in 2050.

    Draws Fig. 8 (adapted from Fig. 6.8 in Jones).

    Arguments
        s_old : old investment rate, s-bar
        s_new : new investment rate, s-bar'
        scale : "ratio" or "linear", the vertical scale
    Returns
        a Plotly figure
    """
    # Step 1: the experiment (s_experiment)
    years, y, y_old, y_bgp, level, growth = s_experiment(s_old, s_new)
    growth_2051, growth_2100, growth_bgp = growth
    # Step 2: the path between the two BGPs (experiment_chart), and a title with
    # the level effect and the growth rates
    fig = experiment_chart(years, y, y_old, y_bgp, scale)
    fig.update_layout(
        title=(
            f"New BGP ×{level:.2f} the old | growth {growth_2051:.1f}% in 2051, "
            f"{growth_2100:.1f}% in 2100 (BGP: {growth_bgp:.1f}%)"
        )
    )
    return fig
```

```python
# kind: widget
# Fig. 8 with sliders for the old and the new investment rate, and buttons for
# the scale
interact(
    rise_in_s,
    s_old=FloatSlider(value=0.05, min=0.05, max=0.8, step=0.05,
                      description="old investment rate s̄", style=WIDE),
    s_new=FloatSlider(value=0.6, min=0.05, max=0.8, step=0.05,
                      description="new investment rate s̄'", style=WIDE),
    scale=ToggleButtons(options=["ratio", "linear"], description="vertical scale"),
);
```

```python
# kind: website
# @title Website version: Fig. 8 with a precomputed slider for the new investment rate
# one picture of Fig. 8 per value of s-bar'
slider_figure(
    rise_in_s,
    "s_new",
    [0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8],     # the values of s-bar'
    start=0.6,
    label="new investment rate s̄'",
)
```

```python
# kind: model
# Your turn: try it here

```

## Concluding remarks

## Practice problems

### Conceptual problems

### Data-based problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
pwt = pd.read_csv(DATA_URL + "gdp_pc_countries.csv")
wide = pwt.pivot(index="country", columns="year", values="gdp_pc")
both = wide[[1960, 2023]].dropna()                    # countries with data in both years
growth = 100 * np.log(both[2023] / both[1960]) / 63   # percent a year
print(len(growth), "countries")
print(growth.sort_values(ascending=False).head(5).round(2))
print(growth.sort_values().head(5).round(2))
print("Poorer in 2023 than in 1960:", (growth < 0).sum())
print(both.sort_values(2023).head(3).round(1))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
jacks = pd.read_csv(DATA_URL + "commodity_prices.csv")
table = jacks.pivot(index="year", columns="commodity", values="real_price_1900_100")
groups = jacks.drop_duplicates("commodity").set_index("commodity").group
rate = 100 * np.log(table.loc[2020] / table.loc[1900]) / 120
print("Cheaper in 2020 than in 1900:", (rate < 0).sum(), "of", len(rate))
summary = pd.DataFrame({"rate": rate, "group": groups})
print(summary.groupby("group").rate.mean().sort_values().round(2))
print(rate[rate > 0].sort_values().round(2))
first5 = table.loc[1900:1904].mean()                  # average price in 1900-1904
last5 = table.loc[2016:2020].mean()                   # average price in 2016-2020
rate5 = 100 * np.log(last5 / first5) / 116
print("Cheaper with five-year averages:", (rate5 < 0).sum(), "of", len(rate5))
summary5 = pd.DataFrame({"rate": rate5, "group": groups})
print(summary5.groupby("group").rate.mean().sort_values().round(2))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
pwt = pd.read_csv(DATA_URL + "gdp_pc_countries.csv")
pwt = pwt[pwt.country != "Venezuela"]                 # implausible levels (Problem 4)
wide = pwt.pivot(index="country", columns="year", values="gdp_pc")
sample = wide[[1960, 1990, 2000, 2023]].dropna()      # the countries with data in 1960
early = 100 * np.log(sample[1990] / sample[1960]) / 30
late = 100 * np.log(sample[2023] / sample[2000]) / 23
print(len(sample), "countries")
print(f"1960-1990: correlation {np.corrcoef(np.log(sample[1960]), early)[0, 1]:.2f}")
print(f"2000-2023: correlation {np.corrcoef(np.log(sample[2000]), late)[0, 1]:.2f}")
names = pwt[pwt.region == "Europe & Central Asia"].country.unique()
europe = sample[sample.index.isin(names)]
europe_growth = 100 * np.log(europe[1990] / europe[1960]) / 30
print(len(europe), "countries in Europe & Central Asia")
print(f"1960-1990: correlation {np.corrcoef(np.log(europe[1960]), europe_growth)[0, 1]:.2f}")
```

### Modeling problems

```python
# kind: widget
interact(rise_in_s,
         s_old=fixed(0.10),
         s_new=FloatSlider(value=0.2, min=0.15, max=0.45, step=0.05, description="new investment rate s̄'", style=WIDE),
         scale=ToggleButtons(options=["ratio", "linear"], description="vertical scale"));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
years, y, y_bgp = simulate_combined(s_old=0.10, s_new=0.40)
print(f"Growth in 2051: {100 * (y[26] / y[25] - 1):.1f}%, in 2100: {100 * (y[-1] / y[-2] - 1):.1f}%")
print(f"New BGP / old BGP: {(0.40 / 0.10) ** 0.5:.2f}   (equation 9)")
print(f"y in 2100 / new BGP: {y[-1] / y_bgp[-1]:.3f}")
```

```python
# kind: widget
interact(rise_in_l,
         l_new=FloatSlider(value=0.4, min=0.1, max=0.7, step=0.05, description="new research share ℓ̄'", style=WIDE),
         scale=ToggleButtons(options=["ratio", "linear"], description="vertical scale"));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
years, y_old, y_old_bgp = simulate_romer(l_old=0.03, l_new=0.03)   # the old BGP
for l_new in [0.15, 0.65]:
    years, y, y_bgp = simulate_romer(l_old=0.03, l_new=l_new)
    back = years[(years >= 2050) & (y >= y_old)]                   # at or above the old BGP
    print(f"l' = {l_new}: impact {100 * (y[25] / y_old[25] - 1):+.1f}%, "
          f"long run x{y_bgp[-1] / y_old[-1]:.2f}, back above the old BGP in {back[0]}")
```

```python
# kind: widget
interact(rise_in_s,
         s_old=fixed(0.40),
         s_new=FloatSlider(value=0.35, min=0.2, max=0.35, step=0.05, description="new investment rate s̄'", style=WIDE),
         scale=ToggleButtons(options=["ratio", "linear"], description="vertical scale"));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
years, y, y_bgp = simulate_combined(s_old=0.40, s_new=0.30, last_year=2400)
years, y_old, y_old_bgp = simulate_combined(s_old=0.40, s_new=0.40, last_year=2400)
ratio = (1 - 0.30) * y / ((1 - 0.40) * y_old)          # new consumption / old consumption
print(f"Consumption ratio in 2050: {ratio[25]:.3f}, 2100: {ratio[75]:.3f}, 2400: {ratio[-1]:.3f}")
print(f"Lowest ratio from 2050 on: {ratio[25:].min():.3f}")
```

```python
# kind: widget
interact(rise_in_z,
         z_new=FloatSlider(value=4.0, min=1.5, max=10.0, step=0.5, description="new research productivity z̄'", style=WIDE),
         scale=ToggleButtons(options=["ratio", "linear"], description="vertical scale"));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for z_new in [2.0, 8.0]:
    years, y, y_bgp = simulate_romer(z_new=z_new)
    close = years[(years >= 2050) & (y >= 0.9 * y_bgp)]      # within 10% of the new BGP
    print(f"z' = {z_new}: within 10% of the new BGP from {close[0]}")
print(f"Half-life of the gap in ideas: {np.log(2) / np.log(1.05):.1f} years")
```
