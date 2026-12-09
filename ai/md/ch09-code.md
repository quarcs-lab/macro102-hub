# Code: 9. An Introduction to the Short Run

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch09-an-introduction-to-the-short-run.html

## Learning goals

## Model overview

### Trend and cycle: potential output and short-run output

### The Phillips curve

### Okun's law

### A preview of the full short-run model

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
from ipywidgets import interact, interact_manual, FloatSlider, ToggleButtons, Dropdown, SelectMultiple, fixed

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
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch09/"
```

```python
# kind: folded
# @title Helper for the website versions (run this cell; you do not need to read it)
def slider_figure(make_figure, name, values, start, label=None):
    """Join precomputed versions of a figure with one slider (the website cannot run Python).

    Arguments
        make_figure : the function that draws the figure, e.g. phillips_diagram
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
```

```python
# kind: folded
# @title Helper for the website's country legends (run this cell; you do not need to read it)
def add_legend_traces(fig, traces, keep=()):
    """Add traces that start hidden but stay in the legend (click to show them).

    If the figure has a slider, its steps only switch the figure's own traces, so the countries you
    clicked on stay on the chart when you move the slider.

    Arguments
        fig    : a Plotly figure, with or without a slider
        traces : the extra traces, e.g. one per other country
        keep   : the names of the traces that are drawn from the start
    Returns
        the same figure, with the extra traces added
    """
    # Step 1: add the traces; all but those in `keep` show only in the legend.
    # `len` counts the items of a list: here the figure's own traces.
    n = len(fig.data)
    for t in traces:
        if t.name not in keep:
            t.visible = "legendonly"
        fig.add_trace(t)
    # Step 2: make every slider step switch only the first n traces (the figure's own)
    for slider in fig.layout.sliders:
        steps = []
        for step in slider.steps:
            steps.append(dict(method=step.method, label=step.label,
                              args=[step.args[0], step.args[1], list(range(n))]))
        slider.steps = steps
    return fig


def hide_bolivia(fig):
    """Tag Bolivia's lines (meta="BOL") and hide them until clicked in the legend."""
    for trace in fig.data:
        if (trace.name or "").startswith("Bolivia"):
            trace.meta = "BOL"
            trace.visible = "legendonly"
    return fig
```

### The model as functions

```python
# kind: model
# `def` creates a function. Its inputs are the arguments in parentheses.
# `g=2.0` gives g a default value, used whenever we do not pass one.
# The text in triple quotes describes the function.
def potential_output(t, g=2.0, Y0=100.0):
    """Potential output Ybar_t: a smooth trend that grows g percent a year.

    Islandia's trend, as in Fig. 1:  Ybar_t = Y0 (1 + g/100)^t

    Arguments
        t  : the year (a number or an array of years)
        g  : growth rate of potential output, g-bar, in percent
        Y0 : potential output in year 0, Ybar_0
    Returns
        potential output in year t, Ybar_t
    """
    # `return` gives back the result; `**` means "to the power of"
    return Y0 * (1 + g / 100) ** t


def actual_output(t, A=2.0, g=2.0, cycle=8):
    """Actual output Y_t: potential output times a cycle factor.

    Equation (2):  Y_t = Ybar_t (1 + Y~_t),  with Y~_t = A sin(2 pi t / cycle) percent

    Arguments
        t     : the year (a number or an array of years)
        A     : the size of the swings, in percent (+A at the top, -A at the bottom)
        g     : growth rate of potential output, g-bar, in percent
        cycle : the length of one cycle, in years
    Returns
        actual output in year t, Y_t
    """
    # `np.sin` is the sine function, a smooth wave between -1 and 1 (`np.pi` is
    # the number pi), so the wave repeats every `cycle` years
    return potential_output(t, g) * (1 + A / 100 * np.sin(2 * np.pi * t / cycle))


def short_run_output(Y, Ybar):
    """Short-run output Y~: the percentage gap between actual and potential output.

    Equation (1):  Y~ = 100 (Y - Ybar) / Ybar

    Arguments
        Y    : actual output (a number or a column of data)
        Ybar : potential output, Ybar
    Returns
        short-run output, in percent
    """
    # positive in a boom, negative in a slump
    return 100 * (Y - Ybar) / Ybar
```

```python
# kind: model
def phillips_curve(Y_tilde, nu=0.33):
    """The Phillips curve: the change in inflation caused by short-run output.

    Equation (5):  delta pi = nu-bar * Y~

    Arguments
        Y_tilde : short-run output Y~, in percent
        nu      : slope of the Phillips curve, nu-bar
    Returns
        the change in inflation, in percentage points
    """
    # a boom (Y~ > 0) raises inflation, a slump (Y~ < 0) lowers it
    return nu * Y_tilde


def okun_law(Y_tilde, slope=-0.5):
    """Okun's law: cyclical unemployment from short-run output.

    Equation (8):  u - u-bar = slope * Y~, with a slope of -1/2

    Arguments
        Y_tilde : short-run output Y~, in percent
        slope   : Okun's slope (-1/2 in the textbook)
    Returns
        cyclical unemployment u - u-bar, in percentage points
    """
    # each percent of output below potential adds half a point of unemployment
    return slope * Y_tilde
```

### Checking the key results

```python
# kind: model
# Step 1: the top of the boom (year 2) and the bottom of the slump (year 6).
# A `for` loop repeats its indented lines once for each value after `in`.
for t in (2, 6):
    # `Ybar, Y = a, b` gives two variables their values in one line
    Ybar, Y = potential_output(t), actual_output(t)
    Y_tilde = short_run_output(Y, Ybar)
    # An f-string, f"... {value:+.2f}", puts a value into the text;
    # ":.2f" means "two decimals", and the "+" adds a sign
    print(f"Year {t}: potential {Ybar:.2f}, actual {Y:.2f}, Y~ = {Y_tilde:+.2f}% (equation 1)")
    # equation (2): rebuild actual output from the trend and the gap
    print(f"        equation (2): Ybar x (1 + Y~) = {Ybar * (1 + Y_tilde / 100):.2f}")

# Step 2: Y~ in year 6 for three growth rates of potential output
for g in (0.0, 2.0, 4.0):
    Y_tilde = short_run_output(actual_output(6, g=g), potential_output(6, g=g))
    print(f"Potential grows {g:.0f}% a year: Y~ in year 6 = {Y_tilde:+.2f}%")
```

```python
# kind: model
# For gaps from +2 to -10 percent, compare Y~ with the log difference of equation (3).
# `np.log` is the natural logarithm; ":+6.1f" reserves 6 characters for the
# number, so that the columns line up.
for gap in (2.0, -2.0, -5.0, -10.0):
    log_gap = 100 * np.log(1 + gap / 100)  # ln Y - ln Ybar, in percent
    print(f"Y~ = {gap:+6.1f}%   log difference = {log_gap:+7.2f}%   error {log_gap - gap:+.2f} points")
```

```python
# kind: model
# `range(1, 9)` counts 1, 2, ..., 8, so the loop visits every year of one cycle
for t in range(1, 9):
    # Step 1: the exact growth rate of Y, from this year's and last year's levels
    exact = 100 * (actual_output(t) / actual_output(t - 1) - 1)
    # Step 2: Y~ this year and last year
    gap_now = short_run_output(actual_output(t), potential_output(t))
    gap_before = short_run_output(actual_output(t - 1), potential_output(t - 1))
    # Step 3: equation (4) with g = 2: potential growth plus the change in Y~
    approx = 2.0 + (gap_now - gap_before)
    print(f"Year {t}: Y~ = {gap_now:+5.2f}%   growth of Y = "
          f"{exact:4.2f}% (exact), {approx:4.2f}% (equation 4)")
```

```python
# kind: model
# Step 1: year 0, inflation at its long-run rate
pi = 2.0
# `total_gap` is a running total: it starts at zero and adds one year's gap
# each time round the loop
total_gap = 0.0

# Step 2: move inflation forward one year at a time
for t in range(1, 9):
    Y_tilde = short_run_output(actual_output(t), potential_output(t))
    # one year of equation (5): `pi = pi + ...` replaces last year's inflation
    # with this year's
    pi = pi + phillips_curve(Y_tilde)
    total_gap = total_gap + Y_tilde
    # equation (6): long-run inflation plus nu-bar times the running total
    formula = 2.0 + 0.33 * total_gap
    print(f"Year {t}: Y~ = {Y_tilde:+5.2f}%   inflation "
          f"{pi:.3f}% (year by year), {formula:.3f}% (equation 6)")
```

```python
# kind: model
# Step 1: add up the gaps of the slump, years 5 to 7
lost = 0.0
for t in (5, 6, 7):
    lost = lost + short_run_output(actual_output(t), potential_output(t))
print(f"Output lost in years 5-7: {lost:.2f} percent of a year's potential output")

# Step 2: the whole cycle adds up to zero. `abs` is the absolute value: it drops
# the meaningless minus sign of a tiny rounding error such as -0.0000000000000004
print(f"Sum of Y~ over the whole cycle (years 1-8): {abs(total_gap):.2f}")
```

```python
# kind: model
# Step 1: equation (7), the cumulative Y~ that lowers inflation from 2 to 1 percent
needed = (1.0 - 2.0) / 0.33
print(f"Cumulative Y~ needed: {needed:.2f} percent-years")

# Step 2: two paths for Y~. `[a, b, c]` is a list, here one Y~ per year.
fast = [needed]                                               # all of it in one year
slow = [needed / 3, needed / 3, needed / 3]                   # spread over three years

# Step 3: a loop inside a loop. The outer one picks a path, the inner one runs
# through its years with equation (5); `len(path)` is the number of years.
for path in (fast, slow):
    pi = 2.0
    for Y_tilde in path:
        pi = pi + phillips_curve(Y_tilde)
    print(f"{len(path)} year(s) at Y~ = {path[0]:+.2f}%: inflation ends at {pi:.2f}%")

# Step 4: Okun's law, equation (8), turns the lost output into extra unemployment
print(f"Okun's law: extra unemployment, summed over the years = {okun_law(needed):+.2f} point-years")
```

```python
# kind: model
# Step 1: Y~ in years 4 and 5, and the growth of output in between
gap_4 = short_run_output(actual_output(4), potential_output(4))
gap_5 = short_run_output(actual_output(5), potential_output(5))
growth = 100 * (actual_output(5) / actual_output(4) - 1)

# Step 2: the change in unemployment from equation (8), then from equation (9)
change_u = okun_law(gap_5) - okun_law(gap_4)
print(f"Year 4 to 5: output grows {growth:.2f}%, unemployment changes by {change_u:+.2f} points (equation 8)")
print(f"Equation (9): -1/2 x ({growth:.2f} - 2) = {-0.5 * (growth - 2.0):+.2f} points")

# Step 3: cyclical unemployment at the bottom of the baseline slump, Y~ = -2%
u_gap = okun_law(-2.0)
print(f"Y~ = -2%: u - u_bar = {u_gap:+.2f} points")

# Step 4: the Phillips curve in unemployment terms must match equation (5)
print(f"Phillips curve with unemployment: -2 x 0.33 x ({u_gap:+.2f}) = {-2 * 0.33 * u_gap:+.2f}; "
      f"with output: {phillips_curve(-2.0):+.2f}")
```

### Drawing and data tools

```python
# kind: folded
# @title Drawing tool: a curve's name next to its end point
def add_end_label(fig, x, y, text, color, side="middle", row=None, col=None, xanchor="left"):
    """Write a curve's name next to its end point (x, y), in the curve's color.

    Arguments
        fig      : the figure to draw on
        x, y     : the end point of the curve
        text     : the curve's name, e.g. "Phillips curve"
        color    : its color, e.g. TEAL
        side     : "bottom" puts the name above the point, "middle" beside it,
                   "top" below it
        row, col : the panel to draw in (only for figures with two panels, Figs. 1 and 9)
        xanchor  : "left" writes the name to the right of the point, "right" to its left
    """
    # `a if condition else b` is a one-line choice: it gives a when the condition is
    # true and b otherwise. Here it moves the name 4 pixels to the right or the left.
    fig.add_annotation(x=x, y=y, text=text, showarrow=False, xanchor=xanchor, yanchor=side,
                       xshift=4 if xanchor == "left" else -4, font=dict(color=color, size=15),
                       row=row, col=col)
```

```python
# kind: folded
# @title Data tool: shading the U.S. recessions
# Step 1: read the recession dates. `pd.read_csv` reads a data file into a
# DataFrame, a table with named columns, and `parse_dates=[...]` turns text
# such as "2020-02-01" into real dates.
recessions = pd.read_csv(DATA_URL + "recessions.csv", parse_dates=["peak", "trough"])


def shade_recessions(fig, start="1960-01-01"):
    """Shade every NBER recession, from peak to trough, that ends after the date start.

    Used in Figs. 3 and 5.

    Arguments
        fig   : the figure to draw on, with dates on the horizontal axis
        start : a date such as "1970-01-01"; recessions that end earlier are left out
    """
    # Step 2: `zip(recessions.peak, recessions.trough)` hands over one (peak, trough)
    # pair at a time, and the `if` skips recessions that end before `start`
    for peak, trough in zip(recessions.peak, recessions.trough):
        if trough >= pd.Timestamp(start):
            # `fig.add_vrect` shades the band between the two dates
            fig.add_vrect(x0=peak, x1=trough, fillcolor=BLUE, opacity=0.15, line_width=0)


# Step 3: show the last three recessions of the file
recessions.tail(3)
```

```python
# kind: folded
# @title Data tool: the data for other countries
# one row per country and year
panel = pd.read_csv(DATA_URL + "short_run_panel.csv")
# show the first rows of 2020
panel[panel.year == 2020].head()
```

```python
# kind: folded
# @title Data tool: Bolivia's data, kept apart from the panel
# Bolivia's series, kept apart (columns series, date, value): the book's own
# estimates of potential output and the output gap, and Bolivian statistics
bolivia = pd.read_csv(DATA_URL + "bolivia.csv")


def bolivia_series(name):
    """One of Bolivia's series in bolivia.csv, with the dates as row labels."""
    rows = bolivia[bolivia.series == name]
    return pd.Series(rows.value.values, index=rows.date.values, name=name)


# Bolivia's annual rows, with the column names of the panel
bolivia_panel = pd.DataFrame({
    "gdp_real": bolivia_series("gdp_real"),
    "gdp_potential": bolivia_series("gdp_potential"),
    "output_gap": bolivia_series("output_gap"),
    "inflation": bolivia_series("inflation"),
    "unemployment": bolivia_series("unemployment"),
    "unemployment_trend": bolivia_series("unemployment_trend"),
})
bolivia_panel = bolivia_panel.rename_axis("year").reset_index()
bolivia_panel["year"] = bolivia_panel.year.astype(int)
bolivia_panel["country"] = "Bolivia"
```

```python
# kind: folded
# @title Data tool: the country groups of the menu in Fig. 5
# A dictionary such as {"Japan": "#16528c"} maps a name to a value.
# Here each group's name maps to a list of countries.
GROUPS_9 = {"G7": ["Canada", "France", "Germany", "Italy", "Japan", "United Kingdom"],
            # a country may sit in two groups, e.g. France in the G7 and the euro area
            "Euro area": ["Austria", "Belgium", "Croatia", "Estonia", "Finland", "France", "Germany",
                          "Greece", "Ireland", "Italy", "Latvia", "Lithuania", "Luxembourg", "Netherlands",
                          "Portugal", "Slovak Republic", "Slovenia", "Spain"],
            "Other Europe": ["Bulgaria", "Czechia", "Denmark", "Hungary", "Iceland", "Norway", "Poland",
                             "Romania", "Sweden", "Switzerland", "Turkey"],
            "Americas and Asia-Pacific": ["Argentina", "Australia", "Brazil", "Canada", "Chile", "China",
                                          "Colombia", "Costa Rica", "India", "Indonesia", "Israel", "Japan",
                                          "Mexico", "New Zealand", "Peru", "South Korea", "Thailand"],
            "Other emerging economies": ["Russia", "Saudi Arabia", "South Africa", "Turkey", "Bulgaria",
                                         "Romania"]}
```

```python
# kind: folded
# @title Color tool: a palette of 44 colors, and the color for one country
# Step 1: the colors that are too pale on white
LIGHT = ["#F7E1A0", "#E2E2E2", "#FBE426", "#16FF32", "#1CFFCE", "#2ED9FF"]
# Step 2: build the palette. `PALETTE = []` starts an empty list, and `.append`
# adds one color at a time.
PALETTE = []
# Plotly's 24 dark colors, all but one medium blue ...
for c in px.colors.qualitative.Dark24:
    if c != "#2E91E5":
        PALETTE.append(c)
# ... and the 20 "Alphabet" colors that are not too pale: 44 in all
for c in px.colors.qualitative.Alphabet:
    if c not in LIGHT:
        PALETTE.append(c)
# the medium blue is too close to the U.S. navy, so it comes last
PALETTE.append("#2E91E5")


def first_free(used, taken):
    """The palette color least used by a country's group-mates.

    It prefers a color that no country has taken yet.

    Arguments
        used  : the colors of the countries shown together with this one (a list)
        taken : the colors that any country already has
    Returns
        one color of PALETTE
    """
    # Step 1: the first color that neither the group-mates nor any other country uses.
    # `return` inside a loop stops the function at the first color that fits.
    for c in PALETTE:
        if c not in used and c not in taken:
            return c
    # Step 2: none is free, so take the color the group-mates use least.
    # `used.count(c)` counts how often c appears in the list `used`, and
    # `reversed(PALETTE)` walks through the palette from its last color,
    # far from the colors always on show.
    best = PALETTE[-1]
    for c in reversed(PALETTE):
        if used.count(c) < used.count(best):
            best = c                    # a big group shares out the colors evenly
    return best
```

```python
# kind: folded
# @title Color tool: a color for every country
def group_colors(names, groups, fixed=None):
    """Give each country a color that no other country in its groups uses, if possible.

    Arguments
        names  : every country, in the order they get their colors
        groups : the lists of countries shown together (the menu's views)
        fixed  : {country: color} for the textbook's countries, so the default view
                 keeps the book's colors (None for no fixed colors)
    Returns
        a dictionary {country: color}
    """
    # Step 1: `dict(fixed or {})` starts from a copy of the fixed colors
    # (an empty dictionary when there are none)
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
        # Step 3: the best free color for this country
        colors[name] = first_free(used, list(colors.values()))
    return colors
```

```python
# kind: folded
# @title Color tool: the country colors of the chapter
# Step 1: the other countries, and the list of every economy, United States first
others = panel[panel.country != "United States"]
COUNTRIES = ["United States"] + sorted(others.country.unique())
# the countries with an output gap, shown together in Figs. 3, 7 and 8
WITH_GAP = sorted(others.dropna(subset=["output_gap"]).country.unique())
# Step 2: a color for each country; the United States keeps the chapter's blue
COLORS = group_colors(COUNTRIES, [WITH_GAP] + list(GROUPS_9.values()), {"United States": BLUE})
COLORS["Bolivia"] = "#D62728"           # Bolivia: a red no other country uses
print(len(COUNTRIES), "economies:", ", ".join(COUNTRIES[:8]), "...")
```

## Trend and cycle

### Fig. 1: Economic fluctuations and short-run output

```python
# kind: drawing
# @title Drawing code: Fig. 1, panel (b), short-run output
def fluctuations_panel_b(fig, t, Y, Ybar, A):
    """Panel (b) of Fig. 1: short-run output over one cycle, with a boom and a slump.

    The teal curve is Y~ from equation (1), and the dashed line Y~ = 0 is output at
    potential.

    Arguments
        fig  : the two-panel figure; panel (b) is row 1, column 2
        t    : the times, in years
        Y    : actual output at those times, Y
        Ybar : potential output at those times, Ybar
        A    : the size of the swings, in percent
    """
    # Step 1: the curve of short-run output, equation (1)
    fig.add_trace(
        go.Scatter(
            x=t,
            y=short_run_output(Y, Ybar),
            name="Short-run output, Ỹ",
            line=dict(color=TEAL, width=3),
        ),
        row=1,
        col=2,
    )
    # Step 2: `fig.add_hline` draws a horizontal line, here at Y~ = 0: output at
    # potential
    fig.add_hline(y=0, line=dict(color=GREEN, width=2, dash="dash"), row=1, col=2)
    add_end_label(fig, 8, 0, "Ỹ", TEAL, "bottom", 1, 2)
    # Step 3: the labels of the boom (year 2) and the slump (year 6); xref="x2"
    # and yref="y2" place them in panel (b)
    fig.add_annotation(
        x=2,
        y=A,
        xref="x2",
        yref="y2",
        text="Boom: Ỹ > 0",
        showarrow=False,
        yshift=14,
    )
    fig.add_annotation(
        x=6,
        y=-A,
        xref="x2",
        yref="y2",
        text="Slump: Ỹ < 0",
        showarrow=False,
        yshift=-14,
    )
    # the vertical axis of panel (b), fixed
    fig.update_yaxes(range=[-5.2, 5.2], row=1, col=2)
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, actual, potential and short-run output
def fluctuations(A=2.0, g=2.0):
    """Actual and potential output (a) and short-run output (b), over one 8-year cycle.

    Draws Fig. 1 (adapted from Fig. 9.1 in Jones). The gray bars in panel (a) are the
    gaps Y - Ybar at the top of the boom (year 2) and the bottom of the slump (year 6).

    Arguments
        A : the size of the swings, in percent
        g : growth rate of potential output, g-bar, in percent
    Returns
        a Plotly figure
    """
    # Step 1: the curves, equation (2). `np.linspace(0, 8, 201)` gives 201 evenly
    # spaced times from 0 to 8 years: t[50] = 2 and t[150] = 6
    t = np.linspace(0, 8, 201)
    Y, Ybar = actual_output(t, A, g), potential_output(t, g)

    # Step 2: `make_subplots(rows=1, cols=2)` makes two panels side by side, and
    # `row=..., col=...` tells `add_trace` which panel to draw in
    titles = ("(a) Actual and potential output", "(b) Short-run output, Ỹ (percent)")
    fig = make_subplots(rows=1, cols=2, subplot_titles=titles)

    # Step 3: panel (a). `go.Scatter` is one curve, and `add_trace` adds it
    actual = go.Scatter(
        x=t,
        y=Y,
        name="Actual output, Y",
        line=dict(color=BLUE, width=3),
    )
    fig.add_trace(actual, row=1, col=1)
    trend = go.Scatter(
        x=t,
        y=Ybar,
        name="Potential output, Ȳ",
        line=dict(color=GREEN, width=3, dash="dash"),
    )
    fig.add_trace(trend, row=1, col=1)
    # the gray bars: the gaps at the boom and the slump; `None` breaks the line
    gaps = go.Scatter(
        x=[2, 2, None, 6, 6],
        y=[Ybar[50], Y[50], None, Ybar[150], Y[150]],
        name="Gap, Y − Ȳ",
        mode="lines",
        line=dict(color=GRAY, width=4),
    )
    fig.add_trace(gaps, row=1, col=1)
    # Y and Ybar meet at t = 8: one name above, one below
    add_end_label(fig, 8, Y[-1], "Y", BLUE, "bottom", 1, 1)
    add_end_label(fig, 8, Ybar[-1], "Ȳ", GREEN, "top", 1, 1)

    # Step 4: panel (b), with the function above
    fluctuations_panel_b(fig, t, Y, Ybar, A)

    # Step 5: fixed axes, so that you can see the curves move when a parameter
    # changes; the title reports the swings and the growth of potential output
    fig.update_xaxes(title_text="Time (years)", range=[0, 8])
    fig.update_yaxes(title_text="Output", range=[94, 145], row=1, col=1)
    fig.update_layout(
        title=(
            f"Boom: Ỹ = +{A:.1f}%   Slump: Ỹ = −{A:.1f}%   |   "
            f"potential grows {g:.1f}% a year"
        ),
        showlegend=False,
    )
    return fig
```

```python
# kind: widget
# Fig. 1 with sliders. `interact` turns each argument of fluctuations into a
# slider, and draws the figure again every time you move one. The `;` at the end
# only hides an extra line of text.
interact(
    fluctuations,
    A=FloatSlider(value=2.0, min=0.5, max=4.0, step=0.5,
                  description="size of the swings A (%)", style=WIDE),
    g=FloatSlider(value=2.0, min=0.0, max=4.0, step=0.5,
                  description="growth of potential g (% a year)", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 1 with a precomputed slider for the growth of potential
# one picture of Fig. 1 per value of g; the slider shows one at a time
slider_figure(
    fluctuations,
    "g",
    [0.0, 0.5, 1.0, 2.0, 3.0, 4.0],     # the values of g
    start=2.0,
    label="growth of potential g (% a year)",
)
```

```python
# kind: model
# Your turn: try it here

```

## U.S. fluctuations in the data

### Fig. 2: U.S. real GDP, actual and potential

```python
# kind: model
# Load the data of Fig. 2, one row per year. `.head()` shows the first five rows,
# always a good first look at new data.
gdp = pd.read_csv(DATA_URL + "fig9-2.csv")
gdp.head()
```

```python
# kind: model
# Short-run output Y~ of every year, equation (1). `gdp["gap"] = ...` adds a new
# column, computed row by row from two other columns.
gdp["gap"] = short_run_output(gdp.gdp_actual, gdp.gdp_potential)
# `gdp[gdp.year <= 1946]` keeps only the rows where the condition is true
gdp[gdp.year <= 1946].round(2)
```

```python
# kind: model
# Step 1: the U.S. levels. `rename(columns={...})` gives the columns readable
# names for the legend.
us_levels = gdp.rename(
    columns={"gdp_actual": "Actual GDP", "gdp_potential": "Potential GDP"}
)
# Step 2: the countries of the menu: the United States first, then every country
# with real GDP. `.dropna(subset=[...])` drops the rows with no value in that
# column, `.unique()` lists each name once, and `sorted` sorts them.
LEVEL_COUNTRIES = ["United States"] + sorted(
    list(others.dropna(subset=["gdp_real"]).country.unique()) + ["Bolivia"]
)


def gdp_levels(country):
    """Actual and potential GDP of one country (Fig. 2).

    The United States: the CBO's data, in trillions of 2022 dollars. Other
    countries: the OECD's, in trillions of 2021 dollars at PPP.

    Arguments
        country : the country's name, e.g. "Greece"
    Returns
        a table with the columns year, "Actual GDP" and "Potential GDP"
    """
    if country == "United States":
        return us_levels
    # the country's years with real GDP, with the same column names as the U.S.;
    # Bolivia's rows are kept apart, in bolivia_panel
    rows = bolivia_panel if country == "Bolivia" else others
    data = rows[rows.country == country].dropna(subset=["gdp_real"])
    return data.rename(
        columns={"gdp_real": "Actual GDP", "gdp_potential": "Potential GDP"}
    )
```

```python
# kind: model
def gdp_title(country, data):
    """A title with the finding of Fig. 2: the deepest slump below potential output.

    Short-run output Y~ of every year, equation (1); the title reports its lowest
    value and the year.

    Arguments
        country : the country's name
        data    : its table, from gdp_levels
    Returns
        the title, a line of text
    """
    # Step 1: short-run output Y~ of every year, equation (1)
    gaps = short_run_output(data["Actual GDP"], data["Potential GDP"])
    if country == "United States":
        return (
            "Actual and potential GDP move together, "
            "except in the 1930s and 1940s"
        )
    # Step 2: `.notna().any()` is True when a column has at least one number, and
    # `.idxmin()` gives the row label of the smallest value
    if country == "Bolivia":
        return (
            f"Bolivia: the deepest slump was {-gaps.min():.1f}% below potential "
            f"(estimated by the book), in {data.year[gaps.idxmin()]}"
        )
    if gaps.notna().any():
        return (
            f"{country}: the deepest slump was {-gaps.min():.1f}% below potential, "
            f"in {data.year[gaps.idxmin()]}"
        )
    return f"{country}: actual GDP only (the OECD estimates no potential output)"
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, the tick values of the ratio scale
# the U.S. ticks: each one doubles the one before
TICKS = [1, 2, 4, 8, 16, 32]


def ratio_ticks(low, high):
    """Tick values 1, 2, 5, 10, 20, ... from low to high, for a ratio scale.

    A narrow range gets more ticks, so that the axis always shows a few numbers.

    Arguments
        low, high : the bottom and the top of the axis
    Returns
        a list of tick values
    """
    # Step 1: the steps within each power of ten (`a if c else b` picks one)
    steps = [1, 2, 5] if high / low > 8 else [1, 1.5, 2, 3, 5, 7]
    # a narrow range needs more ticks
    if high / low < 3:
        steps = [1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 7, 8]
    # Step 2: every step times every power of ten from 0.001 to 100 that lies
    # between low and high
    ticks = []
    for power in range(-3, 3):
        for step in steps:
            if low <= step * 10 ** power <= high:
                ticks.append(round(step * 10 ** power, 3))
    return ticks
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, real GDP, actual and potential
def gdp_chart(scale="ratio", country="United States"):
    """Real GDP, actual and potential, of one country, on a ratio or a linear scale.

    Draws Fig. 2 (inspired by Fig. 9.2 in Jones).

    Arguments
        scale   : "ratio" or "linear", the vertical scale
        country : the country's name
    Returns
        a Plotly figure
    """
    # Step 1: the data, the unit of the vertical axis and the title
    data = gdp_levels(country)
    unit = (
        "Trillions of 2022 dollars"
        if country == "United States"
        else "Trillions of 2021 dollars (PPP)"
    )
    if country == "Bolivia":
        unit = "Billions of constant bolivianos (World Bank)"
    title = gdp_title(country, data)

    # Step 2: `px.line` with a list `y=[...]` draws one line per column, and
    # `log_y=True` gives a ratio scale
    fig = px.line(
        data,
        x="year",
        y=["Actual GDP", "Potential GDP"],
        log_y=(scale == "ratio"),
        title=title,
        color_discrete_sequence=[BLUE, GREEN],
        labels={"year": "Year", "value": unit, "variable": "Series"},
    )
    # potential GDP dashed, actual GDP thick
    fig.update_traces(selector=dict(name="Potential GDP"), line_dash="dash")
    fig.update_traces(selector=dict(name="Actual GDP"), line_width=3)

    # Step 3: the vertical axis. `tickvals` sets the numbers printed on the axis,
    # and on a ratio scale the axis `range` is given in powers of ten:
    # `np.log10(0.9)`
    if country == "United States":
        ticks, ratio_range, linear_top = TICKS, [np.log10(0.9), np.log10(32)], 30
    else:
        # from 10 percent below the lowest GDP to 10 percent above the highest
        low, high = 0.9 * data["Actual GDP"].min(), 1.1 * data["Actual GDP"].max()
        ticks = ratio_ticks(low, high)
        ratio_range = [np.log10(low), np.log10(high)]
        linear_top = 1.05 * high
    if scale == "ratio":
        fig.update_yaxes(tickvals=ticks, range=ratio_range)
    else:
        fig.update_yaxes(range=[0, linear_top])
    # Step 4: the horizontal axis, from the year before the first one to 2026
    fig.update_xaxes(range=[data.year.min() - 1, 2026])
    # Bolivia's lines carry the tag the website uses to find them
    if country == "Bolivia":
        fig.update_traces(meta="BOL")
    return fig
```

```python
# kind: widget
# Fig. 2 with buttons and a menu. `ToggleButtons` shows its options as buttons,
# and `Dropdown` is a menu that shows one choice at a time.
interact(
    gdp_chart,
    scale=ToggleButtons(options=["ratio", "linear"], value="ratio",
                        description="vertical scale"),
    country=Dropdown(options=LEVEL_COUNTRIES, value="United States",
                     description="country", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 2 with a country menu and buttons for the vertical scale
# Step 1: the chart of every country, all their lines in one figure; `owner`
# remembers the country of each line, and only the U.S. lines start visible
figures, traces, owner = {}, [], []
for c in LEVEL_COUNTRIES:
    figures[c] = gdp_chart("ratio", c)
    for t in figures[c].data:
        t.visible = (c == "United States")
        traces.append(t)
        owner.append(c)
fig = go.Figure(data=traces, layout=figures["United States"].layout)
# Step 2: one menu entry per country: it shows that country's lines, with its
# title and axes
menu = []
for c in LEVEL_COUNTRIES:
    lay = figures[c].layout
    shown = []
    for o in owner:
        shown.append(o == c)
    menu.append(dict(label=c, method="update", args=[{"visible": shown}, {
        "title.text": lay.title.text,
        "yaxis.type": "log",
        "yaxis.range": list(lay.yaxis.range),
        "yaxis.tickvals": list(lay.yaxis.tickvals),
        "yaxis.title.text": lay.yaxis.title.text,
        "xaxis.range": list(lay.xaxis.range)}]))
# Step 3: the menu at the top left, and two buttons for the scale at the bottom right
fig.update_layout(updatemenus=[
    dict(buttons=menu, x=0.01, y=0.98, xanchor="left", yanchor="top"),
    dict(type="buttons", direction="right", x=0.99, y=0.02, xanchor="right",
         yanchor="bottom", buttons=[
             dict(label="ratio scale", method="relayout",
                  args=[{"yaxis.type": "log", "yaxis.autorange": True}]),
             dict(label="linear scale", method="relayout",
                  args=[{"yaxis.type": "linear", "yaxis.autorange": True}])])])
fig
```

```python
# kind: model
# Key numbers of Fig. 2. Step 1: `set_index("year")` labels the rows by year, so
# `potential[2007]` is the value for 2007.
by_year = gdp.set_index("year")
potential = by_year.gdp_potential


def potential_growth(start, end):
    """Average annual growth of potential output from year start to year end.

    The growth rate that turns Ybar_start into Ybar_end in (end - start) years:
    (Ybar_end / Ybar_start)^(1 / (end - start)) - 1, in percent.

    Arguments
        start, end : the first and the last year
    Returns
        the average annual growth rate, in percent
    """
    return 100 * ((potential[end] / potential[start]) ** (1 / (end - start)) - 1)


# Step 2: the numbers. `.loc[1930:1939]` keeps the rows from 1930 to 1939, and
# `.mean()` averages them.
print(f"Average gap in the 1930s:           {by_year.gap.loc[1930:1939].mean():+.1f}%")
print(f"Gap in 1944 (World War II):         {by_year.gap[1944]:+.1f}%")
# the lowest gap since 1950, and its year
print(f"Largest gap since 1950:             {by_year.gap.loc[1950:].min():+.1f}% "
      f"in {by_year.gap.loc[1950:].idxmin()}")
print(f"Potential growth 1990-2007:         "
      f"{potential_growth(1990, 2007):.1f}% a year")
print(f"Potential growth 2007-2019:         "
      f"{potential_growth(2007, 2019):.1f}% a year")
print(f"Real GDP in 2022:                   "
      f"{by_year.gdp_actual[2022]:.2f} trillion dollars")
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 3: U.S. economic fluctuations

```python
# kind: model
# Load the quarterly data of Fig. 3. `parse_dates=["date"]` turns text such as
# "2020-04-01" into real dates, so that Plotly and pandas can work with them;
# `.tail()` shows the last five rows.
gap = pd.read_csv(DATA_URL + "fig9-3.csv", parse_dates=["date"])
gap.tail()
```

```python
# kind: model
# Our own Y~ from the two levels, equation (1), minus the file's column
check = short_run_output(gap.gdp_real, gap.gdp_potential) - gap.short_run_output
print(f"Largest difference from our own calculation: "
      f"{check.abs().max():.4f} percentage points")
```

```python
# kind: model
# Step 1: the two U.S. vintages, with names for the legend
vintages = gap.rename(
    columns={
        "short_run_output": "Data as of 2026",
        "short_run_output_book_vintage": "Data as published in 2023",
    }
)
# Step 2: the other countries' annual Y~. `.copy()` makes a separate table, so
# that adding a column to it does not touch `others`.
annual_gaps = others.dropna(subset=["output_gap"])
annual_gaps = annual_gaps[["country", "year", "output_gap"]].copy()
# `pd.to_datetime(... + "-07-01")` turns a year into the date of 1 July of that
# year, the middle of the year
annual_gaps["date"] = pd.to_datetime(annual_gaps.year.astype(str) + "-07-01")
# Step 3: the countries of the menu, the United States first; Bolivia's output gap
# is the book's own estimate (bolivia.csv)
GAP_COUNTRIES = ["United States"] + sorted(
    list(annual_gaps.country.unique()) + ["Bolivia"]
)


def bolivia_gap_line():
    """Bolivia's quarterly short-run output, estimated by the book (Fig. 3).

    Returns
        a Plotly line, named "Bolivia ...", in Bolivia's color
    """
    gap_q = bolivia_series("output_gap_q")
    return go.Scatter(
        x=pd.to_datetime(gap_q.index),
        y=gap_q.values,
        name="Bolivia (quarterly, estimated by the book)",
        mode="lines",
        line=dict(color=COLORS["Bolivia"], width=2),
    )
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, the other countries' lines
# the vertical ranges of Fig. 3: the textbook's, and a wider one for other countries
GAP_RANGES = [[-11, 5], [-13, 19]]


def add_gap_countries(fig, data):
    """Add the annual short-run output of the chosen countries to Fig. 3.

    One line with markers per country, in the country's color, and a title that
    names the deepest slump shown.

    Arguments
        fig  : the figure of Fig. 3
        data : the chosen countries' rows of annual_gaps
    """
    # Step 1: one line per country (`color="country"`), with a marker on each
    # year; `color_discrete_map` gives each country its own color
    extra = px.line(
        data,
        x="date",
        y="output_gap",
        color="country",
        markers=True,
        hover_name="year",
        color_discrete_map=COLORS,
    )
    fig.add_traces(extra.data)
    # Step 2: the title names the deepest slump: the row with the lowest Y~
    low = data.loc[data.output_gap.idxmin()]
    fig.update_layout(
        title=(
            f"U.S. recessions shaded. Deepest slump shown: {low.country}, "
            f"{low.output_gap:.1f}% in {low.year}"
        )
    )
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, U.S. economic fluctuations
def fluctuations_chart(countries=("United States",)):
    """Short-run output: U.S. quarterly (two data vintages), other countries annual.

    Draws Fig. 3 (inspired by Fig. 9.3 in Jones), with the U.S. recessions shaded.

    Arguments
        countries : the countries to show (a tuple of names)
    Returns
        a Plotly figure
    """
    # Step 1: the U.S. lines, one per data vintage
    fig = px.line(
        vintages,
        x="date",
        y=["Data as of 2026", "Data as published in 2023"],
        color_discrete_sequence=[BLUE, GRAY],
        labels={
            "date": "Year",
            "value": "Short-run output, Ỹ (percent)",
            "variable": "Data vintage",
        },
        title="Short-run output falls sharply in every recession (shaded)",
    )
    # today's data thick, the 2023 data dotted
    fig.update_traces(selector=dict(name="Data as of 2026"), line_width=3)
    fig.update_traces(selector=dict(name="Data as published in 2023"), line_dash="dot")
    # hide the U.S. lines when other countries are chosen without it
    if "United States" not in countries and len(countries) > 0:
        fig.update_traces(visible=False)

    # Step 2: the chosen countries; `.isin(countries)` is True for their rows
    data = annual_gaps[annual_gaps.country.isin(countries)]
    if len(data) > 0:
        add_gap_countries(fig, data)
    # Bolivia, quarterly, from the book's own estimate
    if "Bolivia" in countries:
        fig.add_trace(bolivia_gap_line())

    # Step 3: the line Y~ = 0 (output at potential), and the recessions shaded
    fig.add_hline(y=0, line_dash="dash", line_color="black", line_width=1)
    shade_recessions(fig, "1970-01-01")
    fig.update_xaxes(range=["1970-01-01", "2026-07-01"])

    # Step 4: the textbook's vertical axis, or a wider one when a country needs
    # room (then `tickvals=None` lets Plotly choose the ticks)
    wide = len(data) > 0 and (data.output_gap.min() < -11 or data.output_gap.max() > 5)
    fig.update_yaxes(
        range=GAP_RANGES[1] if wide else GAP_RANGES[0],
        tickvals=None if wide else [-10, -8, -6, -4, -2, 0, 2, 4],
    )

    # Step 5: in the textbook's view the legend fits inside the plot
    if len(data) == 0:
        fig.update_layout(
            legend=dict(
                x=0.99,
                y=0.99,
                xanchor="right",
                yanchor="top",
                bgcolor="rgba(255,255,255,0.8)",   # white, a little see-through
            )
        )
    fig.update_layout(legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 3 with a list of countries. `SelectMultiple` is a list from which you can
# pick several countries: hold Ctrl (Cmd on a Mac) and click. The function
# receives the chosen names as a tuple, a list that cannot be changed.
interact(
    fluctuations_chart,
    countries=SelectMultiple(options=GAP_COUNTRIES, value=["United States"], rows=8,
                             description="countries"),
);
```

```python
# kind: website
# @title Website version: Fig. 3 with the other countries in the legend
# Step 1: the U.S. chart, and every other country's line, hidden in the legend
fig = fluctuations_chart()
extra = px.line(annual_gaps, x="date", y="output_gap", color="country", markers=True,
                hover_name="year", color_discrete_map=COLORS)
add_legend_traces(fig, extra.data)
# Bolivia's quarterly line, also in the legend
add_legend_traces(fig, [bolivia_gap_line()])
hide_bolivia(fig)
# the two U.S. lines come first
n_us, n_all = 2, len(fig.data)
# the axis fits the countries you switch on
fig.update_yaxes(autorange=True)
# Step 2: two buttons: the U.S. lines only, or every country
fig.update_layout(
    legend=dict(x=1.02, y=1, xanchor="left", yanchor="top"),
    margin=dict(t=120),
    updatemenus=[dict(type="buttons", direction="right", x=0, y=1.02,
                      xanchor="left", yanchor="bottom", buttons=[
        dict(label="the textbook's view", method="restyle",
             args=[{"visible": [True] * n_us + ["legendonly"] * (n_all - n_us)}]),
        dict(label="all countries", method="restyle",
             args=[{"visible": [True] * n_all}])])],
)
fig
```

```python
# kind: model
# The lowest Y~ from the start of each recession to one year after its end.
# Step 1: with dates as row labels, `series[peak:end]` keeps the rows between two
# dates, and `pd.DateOffset(years=1)` adds one year to a date.
series = gap.set_index("date")
rows = []
for peak, trough in zip(recessions.peak, recessions.trough):
    if peak.year >= 1970:
        window = series[peak:trough + pd.DateOffset(years=1)]
        # each pass adds one row to the list `rows`; `strftime("%Y-%m")` writes
        # the date as "1973-11"
        rows.append([peak.strftime("%Y-%m"), window.short_run_output.min(),
                     window.short_run_output_book_vintage.min()])
# Step 2: the list becomes a table
pd.DataFrame(
    rows,
    columns=["Recession starts", "Lowest Ỹ, data of 2026", "Lowest Ỹ, data of 2023"],
).round(2)
```

```python
# kind: model
# The share of quarters with Y~ between -4 and +4 percent: `.between(-4, 4)` is
# True or False for each quarter, and the mean of True/False is the share of True
inside = gap.short_run_output.between(-4, 4)
print(f"Quarters with Y~ between -4% and +4%: {100 * inside.mean():.1f}% "
      f"of {len(gap)} quarters since 1970")
```

```python
# kind: model
# The OECD's and the CBO's U.S. output gap, year by year.
# Step 1: the OECD's annual gap, and the CBO's quarterly gap averaged by year.
# `groupby(gap.date.dt.year)` puts the quarters of each year in one group, and
# `.mean()` averages each group.
oecd_us = panel[panel.country == "United States"].set_index("year").output_gap
cbo_us = gap.groupby(gap.date.dt.year).short_run_output.mean()
# Step 2: `pd.DataFrame({"OECD": a, "CBO": b})` lines up the two series by their
# labels, here the years; `.dropna()` keeps the years in which both exist
two = pd.DataFrame({"OECD": oecd_us, "CBO": cbo_us}).dropna()
# Step 3: how close they are: the correlation (`.corr`), the largest difference
print(f"{two.index.min()}-{two.index.max()}: correlation {two.OECD.corr(two.CBO):.2f}, "
      f"largest difference {(two.OECD - two.CBO).abs().max():.1f} points "
      f"in {(two.OECD - two.CBO).abs().idxmax()}")
two.loc[[1992, 2000, 2009, 2020, 2025]].round(2)
```

```python
# kind: model
# The output lost in each slump, from the quarter Y~ turns negative until output
# is back at potential.
# Step 1: walk through the quarters. `.items()` hands over one (date, value) pair
# at a time. `None` means "no value yet": `start is None` is true while we are not
# inside a slump. `total += x` is short for `total = total + x`.
slumps = []
start, total = None, 0.0
for date, value in series.short_run_output.items():
    if value < 0:
        if start is None:                      # a new slump begins
            start, total = date, 0.0
        total += -value / 4                    # lost output, percent of a year's GDP
    # output is back at potential: the slump is over
    elif start is not None:
        # its length in years: `.days` counts the days between two dates
        years = (date - start).days / 365.25
        slumps.append([start.strftime("%Y-%m"), date.strftime("%Y-%m"), years, total])
        start = None
# Step 2: the table of the slumps that lasted a year or more
slumps = pd.DataFrame(
    slumps,
    columns=["Slump starts", "Back at potential", "Years", "Lost output (% of GDP)"],
)
slumps[slumps.Years >= 1].round(1)
```

```python
# kind: model
# 6 percent of 2022 GDP, in dollars (`1e12` is a trillion), per person and per
# family; `:,.0f` writes a number with commas between the thousands
loss = 0.06 * by_year.gdp_actual[2022] * 1e12
print(f"6% of 2022 GDP: {loss / 1e12:.2f} trillion dollars")
print(f"Per person:     {loss / 330e6:,.0f} dollars")
print(f"Per family of four: {4 * loss / 330e6:,.0f} dollars")
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 4: Changes in U.S. employment

```python
# kind: model
# Load the monthly job changes of Fig. 4, and look up April 2020
jobs = pd.read_csv(DATA_URL + "fig9-4.csv", parse_dates=["date"])
april_2020 = jobs.set_index("date").emp_change_pct["2020-04-01"]
print(f"{len(jobs)} months; change in April 2020: {april_2020:.2f}%")
jobs.head()
```

```python
# kind: model
# Load the OECD's quarterly employment changes, and show the five largest falls
# in the second quarter of 2020 (`sort_values` sorts from the smallest up)
emp_q = pd.read_csv(DATA_URL + "employment_quarterly.csv", parse_dates=["date"])
emp_q[emp_q.date == "2020-04-01"].sort_values("emp_change_pct").head()
```

```python
# kind: model
def employment_data(country):
    """The employment changes of one country, and how often they are measured (Fig. 4).

    The United States: monthly payroll jobs (BLS). Other countries: quarterly
    employment (OECD).

    Arguments
        country : the country's name
    Returns
        data : its rows, with the columns date and emp_change_pct
        freq : "Monthly" or "Quarterly"
    """
    if country == "United States":
        return jobs, "Monthly"
    # Bolivia: INE's monthly employment survey, not seasonally adjusted
    if country == "Bolivia":
        change = bolivia_series("employment_change_m")
        data = pd.DataFrame({"date": pd.to_datetime(change.index),
                             "emp_change_pct": change.values})
        return data, "Monthly"
    # the rows of one country
    return emp_q[emp_q.country == country], "Quarterly"
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, changes in employment
def employment_chart(view="full range", country="United States"):
    """The percent change in employment from the month (or quarter) before.

    Draws Fig. 4 (inspired by Fig. 9.4 in Jones), with the largest fall labeled.

    Arguments
        view    : "full range" or "zoom on normal months"
        country : the country's name
    Returns
        a Plotly figure
    """
    # Step 1: the data, and the month (or quarter) with the largest fall.
    # `f"{date:%B %Y}"` writes a date as "April 2020", and `date.quarter` is its
    # quarter of the year (1 to 4).
    data, freq = employment_data(country)
    low = data.loc[data.emp_change_pct.idxmin()]
    # the date of the largest fall (a month for the U.S. and Bolivia), and the title
    when = f"{low.date.year} Q{low.date.quarter}"
    if freq == "Monthly":
        when = f"{low.date:%B %Y}"
    title = (
        f"{country}: employment fell most in {when}, "
        f"by {-low.emp_change_pct:.1f}% in one {freq.lower().replace('ly', '')}"
    )
    if country == "United States":
        title = "Employment grows in most months; 2008–09 and April 2020 stand out"

    # Step 2: `px.bar` draws one bar per row
    fig = px.bar(
        data,
        x="date",
        y="emp_change_pct",
        title=title,
        labels={
            "date": "Year",
            "emp_change_pct": f"{freq} change in employment (percent)",
        },
    )
    fig.update_traces(marker_color=BLUE, marker_line_width=0)
    fig.add_hline(y=0, line_dash="dash", line_color="black", line_width=1)

    # Step 3: the full range labels the largest fall. `add_annotation` writes a
    # label with an arrow that points at a data point; `ax` and `ay` set where the
    # label sits, in pixels from that point.
    if view == "full range":
        fig.add_annotation(
            x=low.date,
            y=low.emp_change_pct,
            text=f"{when}: {low.emp_change_pct:.1f}%",
            showarrow=True,
            arrowhead=2,
            ax=-110,
            ay=0,
        )
        if country == "United States":
            fig.update_yaxes(
                range=[-15, 4.5],
                tickvals=[-14, -12, -10, -8, -6, -4, -2, 0, 2, 4],
            )
    else:
        # the zoom; no label in the bottom-left corner
        fig.update_yaxes(range=[-1, 2], tickvals=[-0.5, 0, 0.5, 1, 1.5])

    # Step 4: half a year of space at both ends of the horizontal axis
    pad = pd.DateOffset(months=6)
    fig.update_xaxes(range=[data.date.min() - pad, data.date.max() + pad])
    return fig
```

```python
# kind: widget
# Fig. 4 with two menus: the view and the country
interact(
    employment_chart,
    view=Dropdown(options=["full range", "zoom on normal months"], value="full range",
                  description="view", style=WIDE),
    country=Dropdown(
        options=["United States"]
        + sorted(
            list(emp_q.country[emp_q.country != "United States"].unique())
            + ["Bolivia"]
        ),
        value="United States",
        description="country", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 4 with a country menu and buttons for the view
# Step 1: the countries of the menu, and an empty chart with the U.S. layout
EMP_COUNTRIES = ["United States"] + sorted(
    list(emp_q.country[emp_q.country != "United States"].unique()) + ["Bolivia"])
fig = go.Figure(layout=employment_chart().layout)
# Step 2: each country's bars (only the U.S. ones visible), and a menu entry that
# shows them, with that country's title, label and axes
menu = []
for c in EMP_COUNTRIES:
    f = employment_chart("full range", c)
    if c == "Bolivia":
        f.update_traces(meta="BOL")         # Bolivia's bars: the website's tag
    fig.add_trace(f.data[0].update(visible=(c == "United States")))
    shown = []
    for k in range(len(EMP_COUNTRIES)):
        shown.append(EMP_COUNTRIES[k] == c)
    menu.append(dict(label=c, method="update", args=[{"visible": shown}, {
        "title.text": f.layout.title.text,
        "annotations": [a.to_plotly_json() for a in f.layout.annotations],
        "yaxis.autorange": True,
        "yaxis.tickvals": None,
        "xaxis.range": list(f.layout.xaxis.range),
        "yaxis.title.text": f.layout.yaxis.title.text}]))
# Step 3: the country menu, next to two buttons for the view
fig.update_layout(updatemenus=[
    dict(buttons=menu, x=0.45, y=0.98, xanchor="left", yanchor="top"),
    dict(type="buttons", direction="right", x=0.01, y=0.98, xanchor="left",
         yanchor="top", buttons=[
             dict(label="full range", method="relayout",
                  args=[{"yaxis.autorange": True, "yaxis.tickvals": None,
                         "annotations[0].visible": True}]),
             dict(label="zoom on normal months", method="relayout",
                  args=[{"yaxis.range": [-1, 2],
                         "yaxis.tickvals": [-0.5, 0, 0.5, 1, 1.5],
                         "annotations[0].visible": False}])])])
fig
```

```python
# kind: model
# Jobs lost in each recession since 1980.
# Step 1: the number of payroll jobs, in millions, with the months as row labels
payroll = (
    pd.read_csv(DATA_URL + "payroll_employment.csv", parse_dates=["date"])
    .set_index("date")
    .payroll_millions
)
# the textbook's rule of thumb: 1 to 2 percent of a labor force of 160 million
print(f"1 to 2 points of a 160 million labor force: "
      f"{0.01 * 160:.1f} to {0.02 * 160:.1f} million jobs")
# Step 2: the jobs at the peak, and the fewest up to two years after the trough
rows = []
for peak, trough in zip(recessions.peak, recessions.trough):
    if peak.year >= 1980:
        lowest = payroll[peak:trough + pd.DateOffset(years=2)].min()
        rows.append([peak.strftime("%Y-%m"), payroll[peak], lowest,
                     payroll[peak] - lowest])
pd.DataFrame(
    rows,
    columns=["Recession starts", "Jobs at peak (millions)", "Lowest after",
             "Jobs lost"],
).round(2)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 5: Inflation in the United States

```python
# kind: model
# Load the annual inflation of Fig. 5, and the monthly CPI.
# `pd.to_datetime(inflation.year, format="%Y")` turns a year such as 1980 into the
# date 1 January 1980, so that the annual points line up with the recession months.
inflation = pd.read_csv(DATA_URL + "fig9-5.csv")
inflation["date"] = pd.to_datetime(inflation.year, format="%Y")
monthly = pd.read_csv(DATA_URL + "cpi_monthly.csv", parse_dates=["date"])
# the months with no CPI: `.isna()` is True where a value is missing
monthly[monthly.cpi.isna()]
```

```python
# kind: model
# Annual CPI inflation of the other countries, with a date for each year
other_inflation = others.dropna(subset=["inflation"])
other_inflation = other_inflation[["country", "year", "inflation"]].copy()
# Bolivia's World Bank inflation, from bolivia_panel, goes at the end
other_inflation = pd.concat(
    [other_inflation, bolivia_panel[["country", "year", "inflation"]]],
    ignore_index=True,
)
other_inflation["date"] = pd.to_datetime(other_inflation.year, format="%Y")
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, the other countries' lines and the vertical axis
# the vertical ranges of Fig. 5, from the textbook's to the widest
INFLATION_RANGES = [[-2.5, 15.5], [-5, 31], [-10, 62], [-20, 124], [-50, 310]]


def inflation_range(low, high):
    """The first range in INFLATION_RANGES that contains low and high.

    The axis widens in steps, so that it only moves when a country needs more room.

    Arguments
        low, high : the lowest and the highest value to show
    Returns
        [bottom, top] (the widest range if none contains both)
    """
    # the first range that holds both values
    for bottom, top in INFLATION_RANGES:
        if bottom <= low and high <= top:
            return [bottom, top]
    return INFLATION_RANGES[-1]


def add_inflation_countries(fig, data):
    """Add the annual inflation of the chosen countries to Fig. 5.

    One line with markers per country, a title that names the highest inflation
    shown, and a vertical axis wide enough for every point.

    Arguments
        fig  : the figure of Fig. 5
        data : the chosen countries' rows of other_inflation
    """
    # Step 1: one line per country, in its own color
    extra = px.line(
        data,
        x="date",
        y="inflation",
        color="country",
        markers=True,
        hover_name="year",
        color_discrete_map=COLORS,
    )
    fig.add_traces(extra.data)
    # Step 2: the title names the highest inflation shown
    top = data.loc[data.inflation.idxmax()]
    fig.update_layout(
        title=(
            f"U.S. recessions shaded. Highest inflation shown: {top.country}, "
            f"{top.inflation:,.1f}% in {top.year}"
        )
    )
    # Step 3: the vertical axis holds every point, and zero
    low, high = min(data.inflation.min(), 0), max(data.inflation.max(), 0)
    fig.update_yaxes(range=inflation_range(low, high))
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, inflation in the United States
def inflation_chart(countries=("United States",)):
    """Annual CPI inflation (U.S.: also the monthly 12-month rate), recessions shaded.

    Draws Fig. 5 (inspired by Fig. 9.5 in Jones).

    Arguments
        countries : the countries to show (a tuple of names)
    Returns
        a Plotly figure
    """
    # Step 1: U.S. annual inflation, with a marker on each year
    fig = px.line(
        inflation,
        x="date",
        y="inflation_cpi",
        markers=True,
        labels={"date": "Year", "inflation_cpi": "Inflation rate (percent)"},
        title="Inflation usually peaks near the start of a recession and then falls",
    )
    fig.update_traces(
        line=dict(color=BLUE, width=3),
        name="United States, annual",
        showlegend=True,
    )
    # Step 2: the monthly 12-month rate since 1960, a thin line
    recent = monthly[monthly.date >= "1960-01-01"]
    monthly_line = go.Scatter(
        x=recent.date,
        y=recent.inflation_12m,
        name="United States, 12-month rate, monthly",
        mode="lines",
        line=dict(color=TEAL, width=1),
    )
    fig.add_trace(monthly_line)
    # hide the U.S. lines when other countries are chosen without it
    if "United States" not in countries and len(countries) > 0:
        fig.update_traces(visible=False)

    # Step 3: the chosen countries, or the textbook's vertical axis
    data = other_inflation[other_inflation.country.isin(countries)]
    if len(data) > 0:
        add_inflation_countries(fig, data)
    else:
        fig.update_yaxes(range=[-2.5, 15.5])

    # Step 4: the zero line, the recessions, the years shown
    fig.add_hline(y=0, line_color="black", line_width=1)
    shade_recessions(fig)
    fig.update_xaxes(range=["1959-07-01", "2026-07-01"])
    # in the textbook's view the legend fits inside the plot
    if len(data) == 0:
        fig.update_layout(
            legend=dict(
                x=0.99,
                y=0.99,
                xanchor="right",
                yanchor="top",
                bgcolor="rgba(255,255,255,0.8)",   # white, a little see-through
            )
        )
    return fig
```

```python
# kind: widget
# Fig. 5 with a list of countries (hold Ctrl or Cmd to pick several)
interact(
    inflation_chart,
    countries=SelectMultiple(
        options=["United States"] + sorted(other_inflation.country.unique()),
        value=["United States"], rows=8, description="countries"),
);
```

```python
# kind: website
# @title Website version: Fig. 5 with a menu of country groups and a country legend
# Step 1: the U.S. chart, and every other country's line in the legend
fig = inflation_chart()
# the U.S. lines come first
n_us = len(fig.data)
groups_data = other_inflation[other_inflation.country != "Bolivia"]
extra = px.line(groups_data, x="date", y="inflation", color="country",
                markers=True, hover_name="year", color_discrete_map=COLORS)
add_legend_traces(fig, extra.data)
# Bolivia's line comes last, in the legend whatever the group
bolivia_line = px.line(other_inflation[other_inflation.country == "Bolivia"],
                       x="date", y="inflation", color="country", markers=True,
                       hover_name="year", color_discrete_map=COLORS)
add_legend_traces(fig, bolivia_line.data)
# Step 2: one menu entry per group: the group's countries go in the legend
# ("legendonly": click a name to draw it), and the others are hidden
buttons = []
for group, members in GROUPS_9.items():
    shown = [True] * n_us
    for t in extra.data:
        shown.append("legendonly" if t.name in members else False)
    shown.append("legendonly")          # Bolivia
    buttons.append(dict(label=group, method="restyle", args=[{"visible": shown}]))
# Step 3: the G7 at the start, and Bolivia in the legend
for t in fig.data[n_us:]:
    t.visible = "legendonly" if t.name in GROUPS_9["G7"] else False
hide_bolivia(fig)
# the axis fits the countries you switch on
fig.update_yaxes(autorange=True)
fig.update_layout(
    updatemenus=[dict(buttons=buttons, x=0.01, y=0.98, xanchor="left", yanchor="top")],
    legend=dict(x=1.02, y=1, xanchor="left", yanchor="top"),
)
fig
```

```python
# kind: model
# Inflation around each recession, from the annual data.
# Step 1: annual inflation, with the years as row labels
pi = inflation.set_index("year").inflation_cpi
# Step 2: one row per recession
rows = []
for peak, trough in zip(recessions.peak, recessions.trough):
    rows.append([peak.year, pi[peak.year], pi.loc[peak.year:trough.year].max(),
                 pi[trough.year + 1]])
pd.DataFrame(
    rows,
    columns=["Recession starts", "Inflation that year", "Highest in the recession",
             "Year after it ends"],
).round(2)
```

```python
# kind: model
# 12-month inflation around the Covid-19 recession, and annual inflation in the
# Volcker years
rate = monthly.set_index("date").inflation_12m
print(f"12-month inflation, February 2020: {rate['2020-02-01']:.2f}%   "
      f"April 2020: {rate['2020-04-01']:.2f}%")
print(f"Inflation 1979: {pi[1979]:.2f}%   1980: {pi[1980]:.2f}%   "
      f"1983: {pi[1983]:.2f}%")
```

```python
# kind: model
# Your turn: try it here

```

## The Phillips curve

### Fig. 6: The Phillips curve

```python
# kind: drawing
# @title Drawing code: Fig. 6, the economy on the Phillips curve
def mark_economy(fig, Y_tilde, dpi):
    """Mark the economy on the Phillips curve of Fig. 6: a dot and two guides.

    Also writes which side of the chart is a slump and which a boom.

    Arguments
        fig     : the figure of Fig. 6
        Y_tilde : short-run output Y~, in percent
        dpi     : the change in inflation at Y~, delta pi
    """
    # Step 1: the economy, a black dot
    dot = go.Scatter(
        x=[Y_tilde],
        y=[dpi],
        name="The economy",
        mode="markers",
        marker=dict(color="black", size=13),
    )
    fig.add_trace(dot)
    # Step 2: dashed guides from the dot to the axes; `add_shape(type="line", ...)`
    # draws a straight segment
    guide = dict(color=GRAY, dash="dash")
    fig.add_shape(type="line", x0=Y_tilde, y0=-3.2, x1=Y_tilde, y1=dpi, line=guide)
    fig.add_shape(type="line", x0=-6.5, y0=dpi, x1=Y_tilde, y1=dpi, line=guide)
    # Step 3: the two sides of the chart
    fig.add_annotation(
        x=-3.2,
        y=2.8,
        text="← Ỹ < 0: output below potential",
        showarrow=False,
    )
    fig.add_annotation(
        x=3.2,
        y=-2.8,
        text="Ỹ > 0: output above potential →",
        showarrow=False,
    )
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, the Phillips curve
def phillips_diagram(nu=0.33, Y_tilde=0.0):
    """The Phillips curve delta pi = nu-bar * Y~, with the economy at Y_tilde.

    Draws Fig. 6 (adapted from Fig. 9.6 in Jones).

    Arguments
        nu      : slope of the Phillips curve, nu-bar
        Y_tilde : short-run output Y~, in percent
    Returns
        a Plotly figure
    """
    # Step 1: the line, stopped where its name still fits below the top
    Y_end = min(6.0, 2.6 / nu)
    Y = np.linspace(-Y_end, Y_end, 100)
    # Step 2: the change in inflation at Y~, equation (5). An `if ... elif ...
    # else` block picks one of three cases.
    dpi = phillips_curve(Y_tilde, nu)
    if dpi > 0:
        verdict = "inflation rises"
    elif dpi < 0:
        verdict = "inflation falls"
    else:
        verdict = "inflation is steady"

    # Step 3: the Phillips curve and its name, then the economy
    fig = go.Figure()
    curve = go.Scatter(
        x=Y,
        y=phillips_curve(Y, nu),
        name="Phillips curve",
        line=dict(color=TEAL, width=4),
    )
    fig.add_trace(curve)
    add_end_label(fig, Y_end, phillips_curve(Y_end, nu), "Phillips curve", TEAL,
                  "bottom", xanchor="right")
    mark_economy(fig, Y_tilde, dpi)

    # Step 4: the title does the arithmetic of equation (5); the tick values leave
    # no labels in the bottom-left corner
    fig.update_layout(
        title=(
            f"Ỹ = {Y_tilde:+.2f}%  →  Δπ = {nu:.2f} × ({Y_tilde:+.2f}) = "
            f"{dpi:+.2f} points: {verdict}"
        ),
        xaxis=dict(
            title="Short-run output, Ỹ (percent)",
            range=[-6.5, 6.5],
            tickvals=[-4, -2, 0, 2, 4, 6],
        ),
        yaxis=dict(
            title="Change in inflation, Δπ (points)",
            range=[-3.2, 3.2],
            tickvals=[-2, -1, 0, 1, 2, 3],
        ),
        showlegend=False,
    )
    return fig
```

```python
# kind: widget
# Fig. 6 with sliders for the slope and for short-run output
interact(
    phillips_diagram,
    nu=FloatSlider(value=0.33, min=0.05, max=0.5, step=0.01,
                   description="slope ν", style=WIDE),
    Y_tilde=FloatSlider(value=0.0, min=-5.0, max=5.0, step=0.5,
                        description="short-run output Ỹ (%)", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 6 with a precomputed slider for short-run output
# one picture of Fig. 6 per value of Y~
slider_figure(
    phillips_diagram,
    "Y_tilde",
    [-4.0, -3.0, -2.0, -1.0, 0.0, 1.0, 2.0, 3.0, 4.0],     # the values of Y~
    start=0.0,
    label="short-run output Ỹ (percent)",
)
```

```python
# kind: model
# Load the annual data of Fig. 7, and keep the Volcker years 1981-1983 (`&` means
# "and"). `.copy()` makes a separate small table, so that adding a column to
# `volcker` does not touch `phillips`.
phillips = pd.read_csv(DATA_URL + "fig9-7.csv")
volcker = phillips[(phillips.year >= 1981) & (phillips.year <= 1983)].copy()
# the change in inflation that the Phillips curve predicts, equation (5)
volcker["predicted_change"] = phillips_curve(volcker.short_run_output)
volcker[["year", "short_run_output", "d_inflation", "predicted_change"]].round(2)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 7: Measuring the Phillips curve

```python
# kind: model
# the first five years of the Phillips curve data
phillips.head()
```

```python
# kind: model
# `np.polyfit(x, y, 1)` fits the best straight line y = a + b x through the
# points (by least squares, also called OLS) and returns the slope b first and
# the intercept a second
slope, intercept = np.polyfit(phillips.short_run_output, phillips.d_inflation, 1)
print(f"OLS line: delta pi = {intercept:.2f} + {slope:.2f} x Y~   "
      f"({phillips.year.min()}-{phillips.year.max()})")
```

```python
# kind: model
# Step 1: the years that get a text label on the chart. `.where(condition, "")`
# keeps a value where the condition is true and puts "" elsewhere, so only a few
# years get a label (hover over any point to see its year).
LABELS = [1966, 1974, 1975, 1979, 1982, 1983, 2009, 2020, 2021, 2022, 2023, 2024, 2025]
phillips["label"] = phillips.year.astype(str).where(phillips.year.isin(LABELS), "")
# Step 2: two periods, two colors. `np.where(condition, a, b)` picks a or b row
# by row.
phillips["period"] = np.where(
    phillips.year <= 2022, "1961–2022 (in the textbook)", "2023–2025 (new data)"
)
```

```python
# kind: model
def phillips_data(country):
    """One point per year: short-run output and the change in inflation (Fig. 7).

    The United States: the textbook's data. Other countries: the OECD's output gap
    and the change in World Bank CPI inflation.

    Arguments
        country : the country's name
    Returns
        a table with the columns year, short_run_output, d_inflation, label, period
    """
    if country == "United States":
        return phillips
    # Step 1: the country's rows (Bolivia's are kept apart, with the book's own
    # output gap). `.diff()` gives the change from the row before: here
    # delta pi_t = pi_t - pi_(t-1).
    rows = bolivia_panel if country == "Bolivia" else others
    data = rows[rows.country == country].copy()
    data["d_inflation"] = data.inflation.diff()
    # Step 2: the U.S. column names, and only the years with both values
    data = data.rename(columns={"output_gap": "short_run_output"})
    data = data.dropna(subset=["short_run_output", "d_inflation"])
    # Step 3: no year labels, and one period: the years of the data
    data["label"] = ""
    source = "gap estimated by the book" if country == "Bolivia" else "OECD data"
    data["period"] = f"{data.year.min()}–{data.year.max()} ({source})"
    return data
```

```python
# kind: model
def phillips_misses(nu, country):
    """How well the Phillips curve fits one country's points (Fig. 7).

    Equation (5) predicts the change in inflation, delta pi = nu-bar * Y~; a miss
    is the actual change minus the predicted one.

    Arguments
        nu      : slope of the model line, nu-bar
        country : the country's name
    Returns
        data    : the country's points, from phillips_data
        squared : the sum of the squared misses (smaller: a better fit)
        ols     : the slope of the OLS line, for comparison
    """
    data = phillips_data(country)
    # the vertical distances between the points and the model line
    misses = data.d_inflation - phillips_curve(data.short_run_output, nu)
    squared = (misses ** 2).sum()
    # `[0]` keeps the slope of the fitted line
    ols = np.polyfit(data.short_run_output, data.d_inflation, 1)[0]
    return data, squared, ols
```

```python
# kind: drawing
# @title Drawing code: Figs. 7 and 8, axes that widen when the points need room
# the axis ranges of Fig. 7: the textbook's, and wider ones for other countries
X_RANGES, Y_RANGES = [[-8.5, 6.5], [-13, 19]], [[-5.5, 5.5], [-12, 12]]


def wider(values, ranges):
    """The first range that holds all values (the last one if none does).

    Used for the axes of Figs. 7 and 8.

    Arguments
        values : the points' values on one axis (a column of data)
        ranges : the ranges to try, from the narrowest to the widest
    Returns
        [low, high]
    """
    for low, high in ranges:
        # does this range hold the smallest and the largest value?
        if low <= values.min() and values.max() <= high:
            return [low, high]
    return ranges[-1]
```

```python
# kind: drawing
# @title Drawing code: Fig. 7, measuring the Phillips curve
def phillips_fit(nu=0.33, country="United States"):
    """The data with the model line delta pi = nu-bar * Y~; the title measures the fit.

    Draws Fig. 7 (inspired by Fig. 9.7 in Jones).

    Arguments
        nu      : slope of the model line, nu-bar
        country : the country's name
    Returns
        a Plotly figure
    """
    # Step 1: the points and the fit (phillips_misses)
    data, squared, ols = phillips_misses(nu, country)

    # Step 2: one point per year, colored by period, a few of them labeled
    fig = px.scatter(
        data,
        x="short_run_output",
        y="d_inflation",
        color="period",
        text="label",
        hover_name="year",
        color_discrete_sequence=[GREEN, "#0b4f47"],
        labels={
            "short_run_output": "Short-run output, Ỹ (percent)",
            "d_inflation": "Change in inflation, Δπ (points)",
            "period": "Years",
        },
    )
    fig.update_traces(textposition="middle right", textfont_size=11, marker_size=9)

    # Step 3: the axes, wider when the points need room; the model line spans the
    # whole horizontal axis
    xr, yr = wider(data.short_run_output, X_RANGES), wider(data.d_inflation, Y_RANGES)
    Y = np.linspace(xr[0], xr[1], 50)
    model = go.Scatter(
        x=Y,
        y=phillips_curve(Y, nu),
        name=f"Model: Δπ = {nu:.2f} × Ỹ",
        mode="lines",
        line=dict(color=BLUE, width=3),
    )
    fig.add_trace(model)

    # Step 4: count the points beyond the axes (`~` means "not", `|` means "or")
    outside_y = ~data.d_inflation.between(yr[0], yr[1])
    outside_x = ~data.short_run_output.between(xr[0], xr[1])
    off = (outside_y | outside_x).sum()
    note = f"  |  {off} off the chart" if off > 0 else ""

    # Step 5: the title reports the fit
    fig.update_layout(
        title=(
            f"{country}, ν = {nu:.2f}: squared misses {squared:,.1f}  |  "
            f"OLS slope {ols:.2f}{note}"
        ),
        xaxis_range=xr,
        yaxis_range=yr,
    )
    return fig
```

```python
# kind: widget
# Fig. 7 with a slider for the model slope and a country menu
interact(
    phillips_fit,
    nu=FloatSlider(value=0.33, min=0.0, max=1.0, step=0.01,
                   description="model slope ν", style=WIDE),
    country=Dropdown(options=GAP_COUNTRIES, value="United States",
                     description="country", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 7 with a precomputed slider and a country legend
# Step 1: one picture of Fig. 7 per value of nu
fig = slider_figure(
    phillips_fit,
    "nu",
    [0.0, 0.1, 0.2, 0.25, 0.33, 0.4, 0.5, 0.75, 1.0],     # the values of nu
    start=0.33,
    label="model slope ν",
)
# Step 2: every other country's points, in the legend. `pd.concat` stacks the
# tables of the list `points` into one.
points = []
for c in GAP_COUNTRIES[1:]:
    data = phillips_data(c)
    data["country"] = c
    points.append(data)
extra = px.scatter(pd.concat(points), x="short_run_output", y="d_inflation",
                   color="country", hover_name="year", color_discrete_map=COLORS)
add_legend_traces(fig, extra.data)
hide_bolivia(fig)
fig
```

```python
# kind: model
# The annual average of Y~ in both vintages, next to the change in inflation.
# Step 1: average the quarters of each year (`groupby`, as for the two agencies)
annual = gap.groupby(gap.date.dt.year)[
    ["short_run_output", "short_run_output_book_vintage"]
].mean()
# the years become a column named year
annual = annual.rename_axis("year").reset_index()
# Step 2: `merge` joins two tables on a common column, here `year`
compare = phillips[["year", "d_inflation"]].merge(annual, on="year")
compare[compare.year.isin([2019, 2020, 2021, 2022])].round(2)
```

```python
# kind: model
# Your turn: try it here

```

## Okun's law

### Fig. 8: Okun's law for the U.S. economy

```python
# kind: model
# Load the data of Fig. 8, and check that cyclical unemployment is u - u-bar
okun = pd.read_csv(DATA_URL + "fig9-8.csv")
gap_check = (
    okun.unrate - okun.nrou_short_term - okun.cyclical_unemployment
).abs().max()
print(f"cyclical_unemployment = unrate - nrou_short_term "
      f"(largest difference {gap_check:.3f})")
okun.head()
```

```python
# kind: model
# the OLS line through the points, with `np.polyfit` as for the Phillips curve
slope_okun, intercept_okun = np.polyfit(
    okun.short_run_output, okun.cyclical_unemployment, 1
)
print(f"OLS line: u - u_bar = {intercept_okun:.2f} + ({slope_okun:.2f}) x Y~   "
      f"({okun.year.min()}-{okun.year.max()})")
```

```python
# kind: model
# Okun's slope for the United States with a smooth trend as the natural rate.
# Step 1: the U.S. rows of the OECD panel, with the years as row labels
us_oecd = panel[panel.country == "United States"].set_index("year")
# Step 2: Y~ (CBO) and u minus its trend, lined up by year
trial = pd.DataFrame({
    "Y_tilde": okun.set_index("year").short_run_output,
    "cyclical": us_oecd.unemployment - us_oecd.unemployment_trend,
}).dropna()
# Step 3: the two slopes
print(f"Okun slope with the CBO natural rate: {slope_okun:.2f};  "
      f"with a smooth trend instead: "
      f"{np.polyfit(trial.Y_tilde, trial.cyclical, 1)[0]:.2f}")
```

```python
# kind: model
# The year labels of Fig. 8, and the data of one country
okun["label"] = okun.year.astype(str).where(
    okun.year.isin([1966, 1969, 1982, 2009, 2010, 2020, 2021]), ""
)


def okun_data(country):
    """One point per year: short-run output and cyclical unemployment (Fig. 8).

    The United States: the textbook's data. Other countries: the OECD's output gap,
    and the unemployment rate minus its smooth trend.

    Arguments
        country : the country's name
    Returns
        a table with the columns year, short_run_output, cyclical_unemployment, label
    """
    if country == "United States":
        return okun
    # Step 1: cyclical unemployment, u minus its trend (Bolivia: INE's unemployment rate
    # and the book's output gap, kept apart in bolivia_panel)
    rows = bolivia_panel if country == "Bolivia" else others
    data = rows[rows.country == country].copy()
    data["cyclical_unemployment"] = data.unemployment - data.unemployment_trend
    # Step 2: the U.S. column names, and only the years with both values
    data = data.rename(columns={"output_gap": "short_run_output"})
    data = data.dropna(subset=["short_run_output", "cyclical_unemployment"])
    data["label"] = ""
    return data
```

```python
# kind: model
def okun_misses(slope, country):
    """How well Okun's law fits one country's points (Fig. 8).

    Equation (8) predicts cyclical unemployment, u - u-bar = slope * Y~; a miss is
    the actual value minus the predicted one.

    Arguments
        slope   : Okun's slope of the model line
        country : the country's name
    Returns
        data    : the country's points, from okun_data
        squared : the sum of the squared misses (smaller: a better fit)
        ols     : the slope of the OLS line, for comparison
    """
    data = okun_data(country)
    # the vertical distances between the points and the model line
    misses = data.cyclical_unemployment - okun_law(data.short_run_output, slope)
    squared = (misses ** 2).sum()
    # the slope of the fitted line
    ols = np.polyfit(data.short_run_output, data.cyclical_unemployment, 1)[0]
    return data, squared, ols
```

```python
# kind: drawing
# @title Drawing code: Fig. 8, Okun's law
# the vertical ranges of Fig. 8: the textbook's, and a wider one
OKUN_Y_RANGES = [[-3.5, 4.5], [-7, 9]]


def okun_fit(slope=-0.5, country="United States"):
    """The data with the model line u - u-bar = slope * Y~; the title measures the fit.

    Draws Fig. 8 (inspired by Fig. 9.8 in Jones).

    Arguments
        slope   : Okun's slope of the model line
        country : the country's name
    Returns
        a Plotly figure
    """
    # Step 1: the points and the fit (okun_misses)
    data, squared, ols = okun_misses(slope, country)

    # Step 2: one point per year, a few of them labeled
    fig = px.scatter(
        data,
        x="short_run_output",
        y="cyclical_unemployment",
        text="label",
        hover_name="year",
        color_discrete_sequence=[GREEN],
        labels={
            "short_run_output": "Short-run output, Ỹ (percent)",
            "cyclical_unemployment": "Cyclical unemployment, u − ū (points)",
        },
    )
    fig.update_traces(
        textposition="middle right",
        textfont_size=11,
        marker_size=9,
        showlegend=True,
        name=f"{country}, {data.year.min()}–{data.year.max()}",
    )

    # Step 3: the axes, wider when the points need room, and the model line
    xr = wider(data.short_run_output, X_RANGES)
    yr = wider(data.cyclical_unemployment, OKUN_Y_RANGES)
    Y = np.linspace(xr[0], xr[1], 50)
    model = go.Scatter(
        x=Y,
        y=okun_law(Y, slope),
        name=f"Model: u − ū = {slope:.2f} × Ỹ",
        mode="lines",
        line=dict(color=BLUE, width=3),
    )
    fig.add_trace(model)

    # Step 4: the title reports the fit
    fig.update_layout(
        title=(
            f"{country}, slope {slope:.2f}: squared misses {squared:.2f}  |  "
            f"OLS slope {ols:.2f}"
        ),
        xaxis_range=xr,
        yaxis_range=yr,
    )
    return fig
```

```python
# kind: widget
# Fig. 8 with a slider for the model slope and a country menu
interact(
    okun_fit,
    slope=FloatSlider(value=-0.5, min=-1.0, max=0.0, step=0.01,
                      description="model slope", style=WIDE),
    country=Dropdown(options=GAP_COUNTRIES, value="United States",
                     description="country", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 8 with a precomputed slider and a country legend
# Step 1: one picture of Fig. 8 per value of the slope
fig = slider_figure(
    okun_fit,
    "slope",
    [-1.0, -0.8, -0.7, -0.6, -0.5, -0.4, -0.3, -0.2, 0.0],     # the slopes
    start=-0.5,
    label="model slope",
)
# Step 2: every other country's points, in the legend
points = []
for c in GAP_COUNTRIES[1:]:
    data = okun_data(c)
    data["country"] = c
    points.append(data)
extra = px.scatter(pd.concat(points), x="short_run_output", y="cyclical_unemployment",
                   color="country", hover_name="year", color_discrete_map=COLORS)
add_legend_traces(fig, extra.data)
hide_bolivia(fig)
fig
```

```python
# kind: model
# Okun's law against the data in 2009 and 2020.
# `okun[okun.year == year].iloc[0]` picks the one row of that year, and
# `row.short_run_output` reads one value from it.
for year in [2009, 2020]:
    row = okun[okun.year == year].iloc[0]
    print(f"{year}: Y~ = {row.short_run_output:+.2f}%, Okun predicts u - u_bar = "
          f"{okun_law(row.short_run_output):+.2f}, "
          f"actual {row.cyclical_unemployment:+.2f}")
```

```python
# kind: model
# Your turn: try it here

```

## Overstimulating the economy

### Fig. 9: The Phillips curve and the booming economy

```python
# kind: model
def simulate_inflation(pi_bar=2.0, nu=1.0, Y_tilde=3.0, years=5):
    """Inflation year by year when output is held at Y_tilde.

    Equation (5) applied once a year:  pi_t = pi_(t-1) + nu-bar * Y~

    Arguments
        pi_bar  : inflation in year 0, the long-run rate pi-bar, in percent
        nu      : slope of the Phillips curve, nu-bar
        Y_tilde : short-run output Y~, held constant, in percent
        years   : the number of years of the boom
    Returns
        the years 0 to years, and inflation in each of them (two arrays)
    """
    # Step 1: year 0, inflation at its long-run rate
    pi_path = [pi_bar]
    # Step 2: `range(1, years + 1)` counts 1, 2, ..., years. `pi_path[-1]` is the
    # last number in the list, last year's inflation, and `pi_path.append(...)`
    # adds this year's at the end.
    for year in range(1, years + 1):
        pi_path.append(pi_path[-1] + phillips_curve(Y_tilde, nu))
    # `np.arange(years + 1)` gives the years 0, 1, ..., years
    return np.arange(years + 1), np.array(pi_path)


# the textbook's exercise: nu-bar = 1, output 3 percent above potential
years, pi_path = simulate_inflation()
print("Inflation, years 0 to 5:", pi_path)
```

```python
# kind: drawing
# @title Drawing code: Fig. 9, panel (a), the Phillips curve
def booming_panel_a(nu, Y_tilde, dpi):
    """The two-panel figure of Fig. 9, with panel (a): the Phillips curve.

    Two black dots on the curve: the economy at potential and in the boom.

    Arguments
        nu      : slope of the Phillips curve, nu-bar
        Y_tilde : short-run output Y~ in the boom, in percent
        dpi     : the change in inflation in the boom, delta pi
    Returns
        the two-panel Plotly figure
    """
    # Step 1: two panels side by side
    fig = make_subplots(
        rows=1,
        cols=2,
        subplot_titles=("(a) The Phillips curve", "(b) Inflation, year by year"),
    )
    # Step 2: the Phillips curve, equation (5)
    Y = np.linspace(-6.5, 6.5, 100)
    curve = go.Scatter(
        x=Y,
        y=phillips_curve(Y, nu),
        name="Phillips curve",
        line=dict(color=TEAL, width=4),
    )
    fig.add_trace(curve, row=1, col=1)
    # Step 3: the economy at potential (0, 0) and in the boom
    dots = go.Scatter(
        x=[0, Y_tilde],
        y=[0, dpi],
        name="At potential and in the boom",
        mode="markers",
        marker=dict(color="black", size=12),
    )
    fig.add_trace(dots, row=1, col=1)
    # Step 4: the fixed axes of panel (a)
    fig.update_xaxes(
        title_text="Short-run output, Ỹ (percent)",
        range=[-6.5, 6.5],
        tickvals=[-4, -2, 0, 2, 4, 6],
        row=1,
        col=1,
    )
    fig.update_yaxes(
        title_text="Change in inflation, Δπ",
        range=[-6.5, 6.5],
        tickvals=[-4, -2, 0, 2, 4, 6],
        row=1,
        col=1,
    )
    return fig
```

```python
# kind: drawing
# @title Drawing code: Fig. 9, the booming economy
def booming_economy(pi_bar=2.0, nu=1.0, Y_tilde=3.0):
    """The economy held at Y_tilde on the Phillips curve (a) and the inflation path (b).

    Draws Fig. 9 (adapted from Fig. 9.9 in Jones); panel (b) is our own addition.

    Arguments
        pi_bar  : long-run inflation, pi-bar, in percent
        nu      : slope of the Phillips curve, nu-bar
        Y_tilde : short-run output Y~, held constant, in percent
    Returns
        a Plotly figure
    """
    # Step 1: the simulation, and the change in inflation each year
    years, pi_path = simulate_inflation(pi_bar, nu, Y_tilde)
    dpi = phillips_curve(Y_tilde, nu)

    # Step 2: the figure with panel (a)
    fig = booming_panel_a(nu, Y_tilde, dpi)

    # Step 3: panel (b): inflation year by year, and long-run inflation (dashed)
    path = go.Scatter(
        x=years,
        y=pi_path,
        name="Inflation, π",
        mode="lines+markers",
        line=dict(color=BLUE, width=3),
        marker=dict(size=9),
    )
    fig.add_trace(path, row=1, col=2)
    long_run = go.Scatter(
        x=[0, 5],
        y=[pi_bar, pi_bar],
        name="Long-run inflation, π̄",
        mode="lines",
        line=dict(color=GRAY, dash="dash"),
    )
    fig.add_trace(long_run, row=1, col=2)
    # the names: does inflation end above its long-run rate?
    up = pi_path[-1] >= pi_bar
    add_end_label(fig, 5, pi_path[-1], "π", BLUE, "bottom" if up else "top", 1, 2)
    add_end_label(fig, 5, pi_bar, "π̄", GRAY, "top" if up else "bottom", 1, 2)

    # Step 4: the fixed axes of panel (b)
    fig.update_xaxes(title_text="Years of the boom", range=[-0.3, 5.3], row=1, col=2)
    fig.update_yaxes(
        title_text="Inflation (percent)",
        range=[-36, 42],
        tickvals=[-30, -20, -10, 0, 10, 20, 30],
        row=1,
        col=2,
    )

    # Step 5: the title shows the first years of the inflation path
    fig.update_layout(
        title=(
            f"Δπ = {nu:.2f} × ({Y_tilde:+.2f}) = {dpi:+.2f} a year: "
            f"π = {pi_path[0]:.2f} → {pi_path[1]:.2f} → {pi_path[2]:.2f} → "
            f"{pi_path[3]:.2f}%"
        ),
        showlegend=False,
    )
    return fig
```

```python
# kind: widget
# Fig. 9 with a button. `interact_manual` adds a button, and nothing happens until
# you press it; `.options(manual_name=...)` writes the button's label.
run_economy = interact_manual.options(manual_name="Run the economy")
run_economy(
    booming_economy,
    pi_bar=FloatSlider(value=2.0, min=0.0, max=6.0, step=0.5,
                       description="long-run inflation π̄ (%)", style=WIDE),
    nu=FloatSlider(value=1.0, min=0.1, max=1.5, step=0.01,
                   description="slope ν", style=WIDE),
    Y_tilde=FloatSlider(value=3.0, min=-4.0, max=4.0, step=0.5,
                        description="short-run output Ỹ (%)", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 9 with a precomputed slider for the slope
# one picture of Fig. 9 per value of nu
slider_figure(
    booming_economy,
    "nu",
    [0.25, 0.33, 0.5, 0.75, 1.0, 1.5],     # the values of nu
    start=1.0,
    label="slope of the Phillips curve ν",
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
pc = pd.read_csv(DATA_URL + "fig9-7.csv").set_index("year")
for year in [2021, 2022, 2023, 2024]:
    predicted = phillips_curve(pc.short_run_output[year])           # equation (5), nu = 0.33
    shock = pc.d_inflation[year] - predicted                         # o-bar that makes the year fit
    print(f"{year}: d_pi = {pc.d_inflation[year]:+.2f}, nu x Y~ = {predicted:+.2f}, o-bar = {shock:+.2f}")
needed_gap = (pc.inflation_cpi[2024] - pc.inflation_cpi[2022]) / 0.33    # equation (7)
print(f"Cumulative Y~ needed: {needed_gap:.2f} percent-years; Okun: {okun_law(needed_gap):+.2f} point-years")
print(f"Actual cumulative Y~ 2023-2024: {pc.short_run_output[2023] + pc.short_run_output[2024]:+.2f}")
```

### Data-based problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
pc = pd.read_csv(DATA_URL + "fig9-7.csv")
ok = pd.read_csv(DATA_URL + "fig9-8.csv")
right_pc = (pc.d_inflation > 0) == (pc.short_run_output > 0)              # equation (5): same sign
right_ok = (ok.cyclical_unemployment > 0) == (ok.short_run_output < 0)    # equation (8): opposite signs
print(f"Phillips curve: right in {right_pc.sum()} of {len(pc)} years ({100 * right_pc.mean():.0f}%)")
print(f"Okun's law:     right in {right_ok.sum()} of {len(ok)} years ({100 * right_ok.mean():.0f}%)")
misses = pc[~right_pc & (pc.year >= 2000)]
print(f"Phillips misses since 2000: {len(misses)} of {(pc.year >= 2000).sum()} years:", list(misses.year))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
jobs_m = pd.read_csv(DATA_URL + "payroll_employment.csv", parse_dates=["date"]).set_index("date").payroll_millions
nber = pd.read_csv(DATA_URL + "recessions.csv", parse_dates=["peak", "trough"])
rows = []
for peak, trough in zip(nber.peak, nber.trough):
    if peak.year >= 1980:
        level = jobs_m[peak]                                   # jobs in the peak month
        after = jobs_m[jobs_m.index > trough]
        back = after[after >= level].index[0]                  # first month with as many jobs again
        months = (back.year - peak.year) * 12 + back.month - peak.month
        fall = 100 * (jobs_m[peak:back].min() / level - 1)
        rows.append([peak.strftime("%Y-%m"), round(fall, 1), back.strftime("%Y-%m"), months])
pd.DataFrame(rows, columns=["Peak", "Largest fall (%)", "Jobs back in", "Months after the peak"])
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
panel_9 = pd.read_csv(DATA_URL + "short_run_panel.csv")
crisis = panel_9[panel_9.year.between(2008, 2019)].dropna(subset=["output_gap"])
rows = []
for country in crisis.country.unique():
    gaps = crisis[crisis.country == country].output_gap
    rows.append([country, gaps[gaps < 0].sum(), (gaps < 0).sum(), gaps.min()])
cost = pd.DataFrame(rows, columns=["country", "lost", "years_below", "lowest_gap"]).sort_values("lost")
print(cost.head(5).round(1).to_string(index=False))
print(cost[cost.country.isin(["United States", "Germany", "Italy", "Estonia"])].round(1).to_string(index=False))
print(f"Median of {len(cost)} economies: {cost.lost.median():.1f} percent-years")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
unemp = pd.read_csv(DATA_URL + "unemployment_monthly.csv", parse_dates=["date"])
u = unemp.set_index("date").unrate.interpolate()        # fill October 2025 from its neighbors
average = u.rolling(3).mean()                           # 3-month moving average
sahm = (average - average.shift(1).rolling(12).min()).round(2)
alarm = sahm >= 0.5
switch_on = alarm & ~alarm.shift(1, fill_value=False)   # on now, off the month before
print(sahm[switch_on].loc["1960":])
```

```python
# kind: model
nber = pd.read_csv(DATA_URL + "recessions.csv", parse_dates=["peak", "trough"])
for peak, trough in zip(nber.peak, nber.trough):
    first = sahm[(sahm.index >= peak) & alarm].index[0]
    months = (first.year - peak.year) * 12 + first.month - peak.month
    print(f"Peak {peak:%Y-%m}: alarm in {first:%Y-%m}, {months} months later; by the trough: {first <= trough}")
```

```python
# kind: model
jobs_m = pd.read_csv(DATA_URL + "payroll_employment.csv", parse_dates=["date"]).set_index("date").payroll_millions
print(f"Payroll jobs, July 2023 to July 2024: {jobs_m['2024-07-01'] - jobs_m['2023-07-01']:+.1f} million")
print(f"Unemployment rate: {u['2023-07-01']} -> {u['2024-07-01']} percent")
```

### Modeling problems

```python
# kind: widget
interact(okun_fit,
         slope=FloatSlider(value=-0.5, min=-0.8, max=0.0, step=0.05, description="model slope", style=WIDE),
         country=Dropdown(options=["Germany", "Spain"], value="Germany", description="country", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for country in ["Germany", "Spain"]:
    data_c = okun_data(country)
    best_slope, best_misses = 0.0, 1e9
    for k in range(17):                                        # slopes -0.80, -0.75, ..., 0.00
        slope_try = -0.8 + 0.05 * k
        misses_try = ((data_c.cyclical_unemployment - okun_law(data_c.short_run_output, slope_try)) ** 2).sum()
        if misses_try < best_misses:
            best_slope, best_misses = slope_try, misses_try
    print(f"{country}: slope {best_slope:.2f}, squared misses {best_misses:.2f}, "
          f"Y~ = -3% gives u - u_bar = {okun_law(-3.0, best_slope):+.2f} points")
```

```python
# kind: widget
interact(booming_economy,
         pi_bar=FloatSlider(value=2.0, min=0.0, max=6.0, step=0.5, description="inflation in year 0 (%)", style=WIDE),
         nu=fixed(0.5),
         Y_tilde=FloatSlider(value=0.0, min=-4.0, max=4.0, step=0.5, description="short-run output Ỹ (%)", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
years_boom, boom = simulate_inflation(pi_bar=2.0, nu=0.5, Y_tilde=2.0, years=2)
years_slump, slump = simulate_inflation(pi_bar=boom[-1], nu=0.5, Y_tilde=-1.0, years=4)
print("Boom:", boom, " slump:", slump, " sum of Y~:", 2 * 2.0 + 4 * (-1.0))
```

```python
# kind: widget
def slowest_growth(A=2.0, g=1.0):
    """Fig. 9.1 with a readout: the slowest growth of actual output from one whole year to the next."""
    fig = fluctuations(A, g)
    slowest = 100.0
    for t in range(1, 9):
        growth = 100 * (actual_output(t, A, g) / actual_output(t - 1, A, g) - 1)
        slowest = min(slowest, growth)
    verdict = "output falls in the slump" if slowest < 0 else "output never falls"
    fig.update_layout(title=f"A = {A:.1f}%, g = {g:.2f}%: slowest yearly growth {slowest:+.2f}%, {verdict}")
    return fig


interact(slowest_growth,
         A=FloatSlider(value=2.0, min=0.5, max=4.0, step=0.5, description="size of the swings A (%)", style=WIDE),
         g=FloatSlider(value=1.0, min=0.0, max=3.0, step=0.25, description="growth of potential g (% a year)", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for A in [2.0, 4.0]:
    s = A / 100 / np.sqrt(2)
    print(f"A = {A:.0f}%: exact threshold {100 * (1 / (1 - s) - 1):.2f}%, shortcut 0.71 x A = {100 * s:.2f}%")
for t in range(1, 9):                                     # cycle factors with A = 2
    factor = (1 + short_run_output(actual_output(t), potential_output(t)) / 100) / \
             (1 + short_run_output(actual_output(t - 1), potential_output(t - 1)) / 100)
    print(f"Year {t - 1} to {t}: cycle factor {factor:.5f}")
```
