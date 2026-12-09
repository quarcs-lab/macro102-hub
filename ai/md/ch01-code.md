# Code: 1. Introduction to Macroeconomics

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch01-introduction-to-macroeconomics.html

## Learning goals

## Model overview

### Measuring the facts: rates, ratios and the output gap

### Growth rates and compound growth

### How a model works: the labor market

### Extension: a minimum wage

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
# sliders, buttons and menus for the interactive figures
from ipywidgets import (interact, fixed, FloatSlider, IntSlider, IntRangeSlider, ToggleButtons, Dropdown,
                        SelectMultiple)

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
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch01/"
```

```python
# kind: folded
# @title Helper for the website versions (run this cell; you do not need to read it)
def slider_figure(make_figure, name, values, start, label=None):
    """Join precomputed versions of a figure with one slider (the website cannot run Python).

    Arguments
        make_figure : the function that draws the figure, e.g. labor_market
        name        : the argument the slider moves, e.g. "f"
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
    """Tag Bolivia's lines (meta="BOL") and hide them until clicked in the legend.

    In a figure with a slider, each step keeps its own copy of Bolivia's lines in
    the legend only, and the copies of the other steps stay hidden.

    Arguments
        fig : a Plotly figure whose Bolivian traces have names starting "Bolivia"
    Returns
        the same figure
    """
    # Step 1: which traces are Bolivia's
    bolivia = [(trace.name or "").startswith("Bolivia") for trace in fig.data]
    # Step 2: tag them, and move the visible ones to the legend
    for trace, is_bolivia in zip(fig.data, bolivia):
        if is_bolivia:
            trace.meta = "BOL"
            if trace.visible is not False:
                trace.visible = "legendonly"
    # Step 3: a slider step that shows a Bolivian trace puts it in the legend only
    for slider in fig.layout.sliders:
        for step in slider.steps:
            if step.method != "update":
                continue
            visible = step.args[0]["visible"]
            new = ["legendonly" if v is True and b else v
                   for v, b in zip(visible, bolivia)]
            step.args = [{"visible": new}, *step.args[1:]]
    return fig
```

```python
# kind: folded
# @title Helpers for the website's country menus (run this cell; you do not need to read it)
def country_traces(data, y, skip, x="year", fmt=".1f", markers=False):
    """One line per country of a long table (country, x, y), leaving out the countries in skip.

    Arguments
        data    : a long table with a "country" column, the x column and the y column
        y       : the name of the column to draw
        skip    : the countries to leave out (the ones the figure already draws)
        x       : the name of the column on the horizontal axis
        fmt     : the number format of the hover label, e.g. ".1f"
        markers : True to draw a dot at every point as well
    Returns
        a dictionary that maps each country to a list with its one trace
    """
    # one trace per country that is not in `skip`, in its own color from COLORS
    extra = {}
    for name, part in data.groupby("country"):
        if name not in skip:
            extra[name] = [go.Scatter(x=part[x], y=part[y], name=name,
                                      mode="lines+markers" if markers else "lines",
                                      line=dict(color=COLORS[name], width=2),
                                      hovertemplate=f"<b>{name}</b><br>%{{x}}: %{{y:{fmt}}}<extra></extra>")]
    return extra


def country_menu(fig, extra, countries):
    """Add the extra countries' traces hidden, and a menu that shows one group of them (G7, a region, ...).

    The traces already in fig (the textbook's) stay as they are, and slider steps only switch those.

    Arguments
        fig       : a Plotly figure with the textbook's traces (and maybe a slider)
        extra     : the extra countries' traces, from country_traces
        countries : the country table, with the columns country, region, g7, g20 and oecd
    Returns
        the same figure, with the extra traces hidden and the menu of groups above the plot
    """
    # Step 1: add every extra trace, hidden, and remember its country
    n = len(fig.data)
    owner = []
    for name, traces in extra.items():
        for trace in traces:
            trace.visible = False
            fig.add_trace(trace)
            owner.append(name)
    # Step 2: the groups of the menu: G7, G20, OECD, then each region, A to Z
    groups = {"G7": countries.country[countries.g7], "G20": countries.country[countries.g20],
              "OECD": countries.country[countries.oecd]}
    for region in sorted(countries.region.unique()):
        groups[region] = countries.country[countries.region == region]
    # Step 3: one button per group. A button switches only the extra traces (`rest`)
    # and rescales the y-axis to the lines that are shown.
    rest, autoscale = list(range(n, len(fig.data))), {"yaxis.autorange": True}
    # the first button hides every extra country
    buttons = [dict(label="Textbook only", method="update",
                    args=[{"visible": [False] * len(owner)}, autoscale, rest])]
    for label, members in groups.items():
        # True for the extra traces whose country is in this group
        visible = [o in set(members) for o in owner]
        # leave out the groups without any extra country
        if any(visible):
            buttons.append(dict(label=f"+ {label} ({sum(visible)})", method="update",
                                args=[{"visible": visible}, autoscale, rest]))
    # the menu sits above the plot, at the right, with room for it in the top margin
    menu = dict(type="dropdown", buttons=buttons, active=0, x=1, xanchor="right", y=1.02, yanchor="bottom")
    fig.update_layout(updatemenus=list(fig.layout.updatemenus) + [menu], margin=dict(t=110))
    # Step 4: the slider steps (if any) switch only the first n traces, the textbook's
    for slider in fig.layout.sliders:
        for step in slider.steps:
            step.args = [{"visible": list(step.args[0]["visible"])}, step.args[1], list(range(n))]
    return fig


def add_bolivia(fig, data, y, x="year", fmt=".1f", markers=False, own_scale=None):
    """Add Bolivia's line to a figure with a country menu, in the legend only.

    The menu's buttons leave it alone, so it is one click away in every view.

    Arguments
        fig       : the figure, after country_menu
        data      : the long table that the menu's lines come from
        y         : the column to draw (x, fmt and markers as in country_traces)
        own_scale : None to use the figure's axis; or a short description, e.g.
                    "labor share", to give Bolivia a hidden axis with its own scale
    Returns
        the same figure
    """
    # Step 1: Bolivia's line, drawn as country_traces draws every country
    one = data[data.country == "Bolivia"]
    lines = country_traces(one, y, [], x=x, fmt=fmt, markers=markers)
    trace = lines["Bolivia"][0]
    # Step 2: its own scale if needed: a second vertical axis that is not drawn
    if own_scale:
        trace.name = f"Bolivia ({own_scale}, own scale)"
        trace.yaxis = "y2"
        fig.update_layout(yaxis2=dict(overlaying="y", visible=False))
    fig.add_trace(trace)
    return hide_bolivia(fig)
```

```python
# kind: folded
# @title Helper for the website's one-country menus (run this cell; you do not need to read it)
def dropdown_figure(make_figure, name, values, start):
    """Like slider_figure, but with a dropdown menu: one precomputed figure per value (e.g. per country).

    Arguments
        make_figure : the function that draws the figure
        name        : the argument the menu sets, e.g. "country"
        values      : the values of that argument to precompute
        start       : the value shown first
    Returns
        one Plotly figure with all versions and a menu that shows one at a time
    """
    # Step 1: draw the figure once for every value
    figures = [make_figure(**{name: v}) for v in values]
    # Step 2: copy every curve into one figure; only the start value's are visible
    fig = go.Figure(layout=figures[values.index(start)].layout)
    owner = []                                  # which figure each trace comes from
    for i, f in enumerate(figures):
        for trace in f.data:
            trace.visible = (values[i] == start)
            fig.add_trace(trace)
            owner.append(i)
    # Step 3: one menu entry per value: its curves, title, labels, shapes and axes
    buttons = []
    for i, f in enumerate(figures):
        layout = {"title": f.layout.title.to_plotly_json(),
                  "annotations": [a.to_plotly_json() for a in f.layout.annotations],
                  "shapes": [s.to_plotly_json() for s in f.layout.shapes],
                  "yaxis": f.layout.yaxis.to_plotly_json(),
                  "xaxis": f.layout.xaxis.to_plotly_json()}
        buttons.append(dict(label=str(values[i]), method="update",
                            args=[{"visible": [o == i for o in owner]}, layout]))
    # Step 4: put the menu above the plot, at the right, starting at the start value
    menu = dict(type="dropdown", buttons=buttons, active=values.index(start), x=1, xanchor="right", y=1.02,
                yanchor="bottom")
    fig.update_layout(updatemenus=[menu], margin=dict(t=110))
    return fig
```

### The model as functions

```python
# kind: model
# `def` creates a function. Its inputs are the arguments in parentheses.
# `a=2.0` gives a a default value, used whenever we do not pass one.
# The text in triple quotes describes the function.
def labor_supply(w, a=2.0, l=30.0):
    """Hours of work the islanders offer at the wage w.

    The labor-supply curve of Fig. 8:  L^s = a-bar w + l-bar

    Arguments
        w : the wage
        a : the slope of labor supply, a-bar (extra hours per extra dollar)
        l : the hours offered at a zero wage, l-bar
    Returns
        the hours supplied, L^s
    """
    # `return` gives back the result
    return a * w + l


def labor_demand(w, f=60.0):
    """Hours of work Harbor Boatworks wants to hire at the wage w.

    The labor-demand curve of Fig. 8:  L^d = f-bar - w

    Arguments
        w : the wage
        f : the hours the firm would hire at a zero wage, f-bar
    Returns
        the hours demanded, L^d
    """
    # each extra dollar of wage makes one hour less worth hiring
    return f - w


def equilibrium(a=2.0, l=30.0, f=60.0):
    """The wage and employment at which supply equals demand.

    Equations (6) and (7):  w* = (f-bar - l-bar) / (1 + a-bar),  L* = (a-bar f-bar + l-bar) / (1 + a-bar)

    Arguments
        a : the slope of labor supply, a-bar
        l : the hours offered at a zero wage, l-bar
        f : the hours the firm would hire at a zero wage, f-bar
    Returns
        the equilibrium wage w* and employment L*, as two numbers
    """
    w_star = (f - l) / (1 + a)                  # equation (6)
    L_star = labor_demand(w_star, f)            # put w* into demand: equation (7)
    # a function can return two results at once, separated by a comma
    return w_star, L_star
```

```python
# kind: model
def average_growth(start, end, years):
    """The constant yearly growth rate that turns `start` into `end` in `years` years.

    Equation (4):  g = (y_T / y_0)^(1/T) - 1

    Arguments
        start : the first level, y_0
        end   : the last level, y_T
        years : the number of years between them, T
    Returns
        the average growth rate g, as a decimal (0.02 = 2 percent)
    """
    # `**` means "to the power of"
    return (end / start) ** (1 / years) - 1


def doubling_time(g):
    """Exact number of years it takes to double at the growth rate g.

    Equation (5) is its approximation:  T = ln 2 / ln(1 + g), close to 70 / (100 g)

    Arguments
        g : the growth rate, as a decimal
    Returns
        the doubling time in years
    """
    # `np.log` is the natural logarithm, ln
    return np.log(2) / np.log(1 + g)
```

### Checking the key results

```python
# kind: model
# Islandia's equilibrium; the two results of the function go into two variables
w_star, L_star = equilibrium()
# An f-string, f"... {w_star:.1f}", puts a value into the text;
# ":.1f" means "one decimal".
print(f"Equilibrium wage       w* = {w_star:.1f}")
print(f"Equilibrium employment L* = {L_star:.1f}   (equation 7: {(2 * 60 + 30) / (1 + 2):.1f})")
# at w* the hours offered equal the hours wanted
print(
    f"At w*, supply = {labor_supply(w_star):.1f} and demand = {labor_demand(w_star):.1f}: the market clears")
```

```python
# kind: model
# Step 1: the baseline equilibrium
w0, L0 = equilibrium(a=2.0, l=30.0, f=60.0)
# Step 2: one parameter 1% higher at a time; ":+.2f" shows the sign and two decimals
w1, L1 = equilibrium(a=2.0, l=30.0, f=60.0 * 1.01)
print(f"1% higher f: w* {100 * (w1 / w0 - 1):+.2f}%,  L* {100 * (L1 / L0 - 1):+.2f}%")
w1, L1 = equilibrium(a=2.0, l=30.0 * 1.01, f=60.0)
print(f"1% higher l: w* {100 * (w1 / w0 - 1):+.2f}%,  L* {100 * (L1 / L0 - 1):+.2f}%")
w1, L1 = equilibrium(a=2.0 * 1.01, l=30.0, f=60.0)
print(f"1% higher a: w* {100 * (w1 / w0 - 1):+.2f}%,  L* {100 * (L1 / L0 - 1):+.2f}%")
```

```python
# kind: model
# the market wage, w* = 10, without a floor
w_star, L_star = equilibrium()
# `for w_min in (8, 11, 12, 14):` runs the indented lines once for each floor.
# `max(a, b)` is the larger of two numbers.
for w_min in (8, 11, 12, 14):
    w = max(w_star, w_min)                                   # the wage that holds
    # unemployment, directly: hours offered minus hours hired
    direct = labor_supply(w) - labor_demand(w)
    # equation (8); `max(..., 0)` gives zero when the floor does not bind
    formula = max((1 + 2.0) * (w_min - w_star), 0)
    print(f"floor {w_min:2d}: wage {w:4.1f}, employment {labor_demand(w):4.1f}, "
          f"unemployment {direct:4.1f} (direct) and {formula:4.1f} (equation 8)")
```

```python
# kind: model
# Step 1: grow a level of 1 by 1.9% a year. `range(155)` counts 0, 1, ..., 154, so
# the loop runs 155 times; `_` names a loop counter we do not need.
level = 1.0
for _ in range(155):
    # one year of growth: the new value replaces the old one
    level = level * (1 + 0.019)
# Step 2: compare with equations (3) and (4) and with the log formula
print(f"Year by year: level after 155 years = {level:.3f}")
print(f"Equation (3): (1.019)^155           = {(1 + 0.019) ** 155:.3f}")
print(f"Equation (4) recovers g             = {100 * average_growth(1.0, level, 155):.3f}%")
print(f"Log formula (ln y_T - ln y_0) / T   = {100 * (np.log(level) - np.log(1.0)) / 155:.3f}%")
# Step 3: the growth rate that makes income ten times larger in a century
print(f"Tenfold in 100 years needs g        = {100 * average_growth(1, 10, 100):.2f}%")
```

```python
# kind: model
# for each growth rate: the exact doubling time, the rule of 70 and (1 + g)^100
for g in (0.01, 0.02, 0.03, 0.05, 0.10):
    print(f"g = {100 * g:4.1f}%: doubles in {doubling_time(g):5.1f} years "
          f"(rule of 70: {70 / (100 * g):5.1f}); "
          f"factor after 100 years {(1 + g) ** 100:7.1f}")
```

```python
# kind: model
# Step 1: February 2020, per 100 adults; both sides of equation (1)
# 63.3 of 100 adults are in the labor force
Pop, LF = 100.0, 63.3
# 3.5 percent of the labor force is unemployed
U = 0.035 * LF
# left side of equation (1): E / Pop, in percent
e_feb = 100 * (LF - U) / Pop
print(f"February 2020: E/Pop = {e_feb:.2f}%,   p(1 - u) = {63.3 * (1 - 0.035):.2f}%")
# Step 2: April 2020 from equation (1), and the fall of ln e split into its two parts
e_apr = 60.1 * (1 - 0.148)                       # equation (1) for April 2020
fall = np.log(e_apr) - np.log(e_feb)
part_p = np.log(60.1) - np.log(63.3)             # participation part
part_u = np.log(1 - 0.148) - np.log(1 - 0.035)   # unemployment part
# Step 3: the shares of the two parts; ":.0%" shows a share as a percentage
print(f"April 2020:    e = {e_apr:.1f}%, a fall of {e_feb - e_apr:.1f} points")
print(
    f"Share of the log fall due to participation: {part_p / fall:.0%}, to unemployment: {part_u / fall:.0%}")
print(f"The two parts add up: {part_p + part_u:.4f} = {fall:.4f}")
```

```python
# kind: model
# Step 1: inflation compounds: prices are multiplied by (1 + inflation) each year
print(f"3,080% inflation multiplies prices by {1 + 3080 / 100:.1f}")
print(f"Two years of 10% raise prices by {100 * ((1 + 0.10) * (1 + 0.10) - 1):.0f}%")
# Step 2: the output gap for 2009, the Great Depression and 1944, exactly and in logs
for ratio_to_potential in (0.953, 0.83, 1.23):
    exact = 100 * (ratio_to_potential - 1)                   # equation (2)
    approx = 100 * np.log(ratio_to_potential)                # log form
    print(
        f"Y / Y_pot = {ratio_to_potential:.3f}: gap {exact:+6.1f}% (equation 2), {approx:+6.1f}% (log form)")
```

## Income over time and across countries

### Fig. 1: GDP per person in six countries

```python
# kind: model
# Load the data of Fig. 1. `pd.read_csv` reads a data file into a DataFrame, a
# table with named columns; `DATA_URL + "fig1-1.csv"` glues the folder address and
# the file name together. `.head()` shows the first five rows.
six = pd.read_csv(DATA_URL + "fig1-1.csv")
six.head()
```

```python
# kind: model
# From a wide table to a long one. A dictionary such as NAMES pairs keys (the
# column names) with values (readable country names)
NAMES = {
    "gdppc_usa": "United States",
    "gdppc_gbr": "United Kingdom",
    "gdppc_jpn": "Japan",
    "gdppc_arg": "Argentina",
    "gdppc_zaf": "South Africa",
    "gdppc_chn": "China",
}
# `.melt(id_vars="year")` turns the country columns into rows: the old column
# names go into a new column (`var_name`) and the numbers into another (`value_name`)
long = six.melt(id_vars="year", var_name="series", value_name="gdppc")
# `.map(NAMES)` replaces each column name with a readable country name
long["country"] = long.series.map(NAMES)
long.head()
```

```python
# kind: model
# Load every country of the Maddison Project, and the table of country groups
world = pd.read_csv(DATA_URL + "maddison_world.csv")
countries = pd.read_csv(DATA_URL + "countries.csv")
# how many countries, which years, how many rows
print(
    f"{world.country.nunique()} countries, {world.year.min()}-{world.year.max()}, "
    f"{len(world):,} rows"
)
world.head()
```

```python
# kind: model
# Compare the two files at the textbook's benchmark years
BENCHMARKS = list(six.year)                          # the textbook's benchmark years
# `.isin(list)` is True for the rows whose value is in the list
on_benchmarks = world[world.year.isin(BENCHMARKS)]
# `.merge(other, on=[...])` joins two tables, matching rows with the same year and
# country; columns with the same name get the endings _x (long) and _y (world)
check = long.merge(on_benchmarks, on=["year", "country"])
print(
    f"{len(check)} matching rows, largest difference: "
    f"{(check.gdppc_x - check.gdppc_y).abs().max()} dollars"
)
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, one color per country (for every data figure)
# Step 1: the textbook's countries get fixed colors of our palette
COLORS = {
    "United States": BLUE,
    "United Kingdom": TEAL,
    "Japan": GREEN,
    "Argentina": "#5aa0d8",
    "South Africa": "#0b4f47",
    "China": "#e0a33b",
    "Euro area": "#7b5ea7",
    "Europe": "#7b5ea7",
}
# Step 2: 24 distinct colors for the other countries
OTHER = px.colors.qualitative.Dark24
# `for i, name in enumerate(...)` hands over each name together with its position
# i (0, 1, 2, ...). `i % 24` is the remainder after dividing by 24, so the 24
# colors repeat in turn. `if name not in COLORS:` skips the names with a color.
for i, name in enumerate(countries.country):
    if name not in COLORS:
        COLORS[name] = OTHER[i % len(OTHER)]
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, GDP per person at the benchmark years
# the textbook's six countries, and the numbers printed on the ratio-scale axis
BOOK = (
    "United States",
    "United Kingdom",
    "Japan",
    "Argentina",
    "South Africa",
    "China",
)
TICKS = [500, 1000, 2000, 4000, 8000, 16000, 32000, 64000, 128000]


def gdp_per_person(scale="ratio", chosen=BOOK):
    """GDP per person of the chosen countries at the textbook's benchmark years.

    Draws Fig. 1 (inspired by Fig. 1.1 in Jones): 1870-2022, in 2022 dollars.

    Arguments
        scale  : "ratio" or "linear", the vertical scale
        chosen : the countries to draw
    Returns
        a Plotly figure
    """
    # Step 1: the rows of the chosen countries. `set(chosen) - set(data.country)`
    # keeps the chosen names that have no data
    data = on_benchmarks[on_benchmarks.country.isin(chosen)]
    missing = sorted(set(chosen) - set(data.country))
    title = (
        "2022: U.S. income per person 5× South Africa's; "
        "China's up 24-fold since 1950"
    )
    # `", ".join(missing)` writes the names in one line, separated by commas
    if missing:
        title = "No data for " + ", ".join(missing)

    # Step 2: one line per country (`color=`). `color_discrete_map=COLORS` fixes
    # each country's color, and `log_y=True` gives a ratio scale
    fig = px.line(
        data,
        x="year",
        y="gdppc",
        color="country",
        hover_name="country",
        markers=True,
        log_y=(scale == "ratio"),
        color_discrete_map=COLORS,
        category_orders={"country": list(chosen)},
        title=title,
        labels={
            "year": "Year",
            "gdppc": "GDP per person (2022 dollars)",
            "country": "Country",
        },
    )

    # Step 3: the vertical axis. `x if condition else y` picks x when the condition
    # is true: one step lower for a very poor country, higher for a very rich one
    low = 800 if data.gdppc.min() >= 800 else 400
    high = 90000 if data.gdppc.max() <= 90000 else 250000
    # `tickvals` sets the numbers printed on the axis (Plotly's own labels are hard
    # to read on a ratio scale). On a ratio scale the range is given in powers of
    # ten: `np.log10(800)`
    if scale == "ratio":
        fig.update_yaxes(tickvals=TICKS, range=[np.log10(low), np.log10(high)])
    else:
        fig.update_yaxes(range=[0, high - 10000])
    fig.update_xaxes(range=[1865, 2027])
    return fig
```

```python
# kind: widget
# Fig. 1 with controls. `interact` calls gdp_per_person and redraws its figure
# every time you change a control. `ToggleButtons` gives one button per option.
# `SelectMultiple` is a list from which you can pick several entries: hold Ctrl
# (Cmd on a Mac) and click to add or remove a country. The `;` at the end only
# hides an extra line of text.
interact(
    gdp_per_person,
    scale=ToggleButtons(options=["ratio", "linear"], value="ratio",
                        description="vertical scale"),
    chosen=SelectMultiple(options=sorted(world.country.unique()), value=BOOK, rows=8,
                          description="countries"),
);
```

```python
# kind: website
# @title Website version: Fig. 1 with buttons for the scale and a menu of countries
# Step 1: the figure with the textbook's six countries
fig = gdp_per_person()
# Step 2: two buttons switch the vertical axis between a ratio and a linear scale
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
                    args=[{"yaxis.type": "log", "yaxis.autorange": True,
                           "yaxis.tickvals": TICKS}],
                ),
                dict(
                    label="linear scale",
                    method="relayout",
                    args=[{"yaxis.type": "linear", "yaxis.autorange": True,
                           "yaxis.tickvals": None}],
                ),
            ],
        )
    ]
)
# Step 3: every other country's line, hidden, and the menu that adds a group of them
extra = country_traces(
    on_benchmarks, "gdppc", BOOK + ("Bolivia",), fmt=",.0f", markers=True
)
country_menu(fig, extra, countries)
# Step 4: Bolivia's line, in the legend only (click it to draw it)
add_bolivia(fig, on_benchmarks, "gdppc", fmt=",.0f", markers=True)
```

```python
# kind: model
# Step 1: every year of the six countries and Ethiopia, as a wide table.
# `.pivot(index="year", columns="iso3", values="gdppc")` turns a long table back
# into a wide one, with the years as row labels and one column per country code
annual = pd.read_csv(DATA_URL + "maddison_annual.csv")
wide = annual.pivot(index="year", columns="iso3", values="gdppc")
us = wide["USA"]
# Step 2: the U.S. against a century ago. `us[us < x]` keeps only the years in
# which the condition is true
print(f"U.S. 2022 / U.S. 1922:  {us[2022] / us[1922]:.1f}")
print(
    "Last year with less than a tenth of the 2022 income: "
    f"{us[us < us[2022] / 10].index.max()}"
)
# Step 3: the U.S. against Ethiopia; `wide.loc[2022, "ETH"]` picks one number
print(f"U.S. / Ethiopia, 2022:  {us[2022] / wide.loc[2022, 'ETH']:.1f}")
print("U.S. / Ethiopia in other years:")
print((us / wide["ETH"]).loc[[1950, 1980, 2000, 2010, 2022]].round(1))
```

```python
# kind: model
# Your turn: try it here

```

## Recessions, inflation and unemployment

### Fig. 2: The U.S. employment-population ratio

```python
# kind: model
# Load the monthly ratio and the recession dates. `parse_dates=["date"]` turns
# text such as "2020-04-01" into real dates, so that Plotly and pandas can work
# with them. `.tail()` shows the last five rows.
emp = pd.read_csv(DATA_URL + "fig1-2.csv", parse_dates=["date"])
recessions = pd.read_csv(DATA_URL + "recessions.csv", parse_dates=["peak", "trough"])
emp.tail()
```

```python
# kind: model
# Which months are missing? `pd.date_range(..., freq="MS")` lists the first day
# of every month between two dates
months = pd.date_range("1960-01-01", "2026-09-01", freq="MS")
# `months.isin(emp.date)` is True for each month in the data, and `~` turns True
# into False and back, so `months[~ ...]` keeps the months that are missing
missing = months[~months.isin(emp.date)]
print(
    f"{len(emp)} rows of data for {len(months)} months. "
    f"Missing: {list(missing.strftime('%Y-%m'))}"
)
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, the U.S. employment-population ratio
# Step 1: the monthly ratio, as a blue line
fig = px.line(
    emp,
    x="date",
    y="emp_pop_ratio",
    labels={"date": "Year", "emp_pop_ratio": "Employment-population ratio (percent)"},
    title=(
        "The ratio fell 4.5 points in 2007–09 and 9.9 points in the Covid-19 "
        "recession"
    ),
)
fig.update_traces(line=dict(color=BLUE, width=2))
# Step 2: the shaded bands are the recessions. The `for` loop repeats the indented
# line once for each recession: `zip(recessions.peak, recessions.trough)` hands
# over one (peak, trough) pair at a time, and `fig.add_vrect` shades the band
# between the two dates
for peak, trough in zip(recessions.peak, recessions.trough):
    fig.add_vrect(x0=peak, x1=trough, fillcolor=BLUE, opacity=0.12, line_width=0)
# Step 3: the axes; no tick label in the bottom-left corner
fig.update_yaxes(range=[50, 66], tickvals=[52, 54, 56, 58, 60, 62, 64, 66])
# `rangeslider_visible=True` adds a small copy of the chart below the axis: drag
# its handles to zoom in on a period
fig.update_xaxes(rangeslider_visible=True)
# Step 4: Bolivia's yearly ratio (ILO estimate, ages 15+), in the legend only. It
# lies above this axis, so it gets a hidden second axis with its own scale
bolivia = pd.read_csv(DATA_URL + "bolivia.csv")
bolivia_emp = bolivia[bolivia.series == "emp_pop"]
fig.add_trace(
    go.Scatter(
        x=pd.to_datetime(bolivia_emp.date.astype(str) + "-07-01"),   # mid-year
        y=bolivia_emp.value,
        # the name gives Bolivia's range, read from the data, since its scale is its own
        name=(
            f"Bolivia (ILO, 15+, {bolivia_emp.value.min():.0f}-"
            f"{bolivia_emp.value.max():.0f}%, own scale)"
        ),
        mode="lines+markers",
        line=dict(color=COLORS["Bolivia"], width=2),
        yaxis="y2",
    )
)
fig.update_layout(
    yaxis2=dict(overlaying="y", visible=False),
    showlegend=True,                    # the legend, to click Bolivia's line
    # inside the plot, bottom left (an empty corner), so the plot keeps its width
    legend=dict(x=0.01, y=0.02, xanchor="left", yanchor="bottom",
                bgcolor="rgba(0,0,0,0)"),
)
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# The fall of the ratio in each recession. `set_index("date")` uses the dates as
# row labels, so `ratio[:peak]` keeps every month up to the peak
ratio = emp.set_index("date").emp_pop_ratio
falls = []
for peak, trough in zip(recessions.peak, recessions.trough):
    # `.iloc[-1]` takes the last of those months: the ratio at the peak
    at_peak = ratio[:peak].iloc[-1]
    # the lowest value up to two years after the trough;
    # `pd.DateOffset(years=2)` adds two years to a date
    lowest = ratio[peak:trough + pd.DateOffset(years=2)].min()
    # each pass of the loop adds one row to the list `falls`
    falls.append([peak.strftime("%Y-%m"), at_peak, lowest, at_peak - lowest])
# the list becomes a DataFrame at the end
pd.DataFrame(
    falls,
    columns=["Recession peak", "Ratio at peak", "Lowest after", "Fall (points)"],
).round(1)
```

```python
# kind: model
# Step 1: load the ILO estimates of every country
employment = pd.read_csv(DATA_URL + "employment_world.csv")
# Step 2: the U.S. by both sources, once a year. `emp.date.dt.year` takes the year
# of each date, and `groupby(...).mean()` averages the months of each year
us_yearly = emp.groupby(emp.date.dt.year).emp_pop_ratio.mean()
ilo_us = (
    employment[employment.country == "United States"].set_index("year").emp_pop_ratio
)
print(
    f"{employment.country.nunique()} countries, "
    f"{employment.year.min()}-{employment.year.max()}"
)
# Step 3: the difference; subtracting two Series matches their rows by year
print("ILO (ages 15+) minus BLS (ages 16+), U.S., percentage points:")
print((ilo_us - us_yearly).dropna().round(1).loc[[1991, 2000, 2010, 2020, 2025]])
```

```python
# kind: drawing
# @title Drawing code: Fig. 2 for other countries, the ILO estimates
def employment_chart(chosen=("United States",)):
    """The employment-population ratio, ages 15 and over, of the chosen countries.

    Draws Fig. 2 for many countries (inspired by Fig. 1.2 in Jones): 1991-2025,
    ILO estimates.

    Arguments
        chosen : the countries to draw
    Returns
        a Plotly figure
    """
    # Step 1: the rows of the chosen countries, and the names without data
    data = employment[employment.country.isin(chosen)]
    missing = sorted(set(chosen) - set(data.country))
    title = "Employment-population ratio, ages 15 and over (ILO estimates)"
    if missing:
        title = "No data for " + ", ".join(missing)
    # Step 2: one line per country, each in its own color
    fig = px.line(
        data,
        x="year",
        y="emp_pop_ratio",
        color="country",
        hover_name="country",
        color_discrete_map=COLORS,
        category_orders={"country": list(chosen)},
        title=title,
        labels={
            "year": "Year",
            "emp_pop_ratio": "Employment-population ratio (percent)",
            "country": "Country",
        },
    )
    # Step 3: the axes; the vertical one is widened in one step if needed
    low = 40 if data.emp_pop_ratio.min() >= 40 else 10
    high = 70 if data.emp_pop_ratio.max() <= 70 else 90
    fig.update_yaxes(range=[low, high])
    fig.update_xaxes(range=[1990, 2026])
    return fig
```

```python
# kind: widget
# Fig. 2 for other countries: hold Ctrl (Cmd on a Mac) to pick several
interact(
    employment_chart,
    chosen=SelectMultiple(options=sorted(employment.country.unique()),
                          value=("United States",), rows=8, description="countries"),
);
```

```python
# kind: website
# @title Website version: Fig. 2 for other countries, with a menu of countries
# the figure with the United States, then every other country's line, hidden,
# and the menu that adds a group of them
fig = employment_chart()
country_menu(
    fig,
    country_traces(employment, "emp_pop_ratio", ["United States", "Bolivia"]),
    countries,
)
# Bolivia's line, in the legend only, on the same axis (its highest years, above
# 70 percent, go off the top of the chart)
add_bolivia(fig, employment, "emp_pop_ratio")
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 3: Inflation rates in certain rich countries

```python
# kind: model
# Load Fig. 3's data and give the columns short names;
# `.rename(columns={old: new})` changes column names
inflation = pd.read_csv(DATA_URL + "fig1-3.csv")
inflation = inflation.rename(
    columns={
        "inflation_us": "U.S.",
        "inflation_uk": "U.K.",
        "inflation_euro_area": "Euro area",
        "inflation_japan": "Japan",
    }
)
inflation.tail(3)
```

```python
# kind: model
# Load the inflation rates of every economy. `.value_counts()` counts how often
# each value appears in a column: here, the numbers from each source
world_inflation = pd.read_csv(DATA_URL + "inflation_world.csv")
print(world_inflation.source.value_counts())
world_inflation[world_inflation.country == "Argentina"].head(3)
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, inflation in the chosen economies
# the textbook's four economies
BOOK_INFLATION = ("United States", "United Kingdom", "Euro area", "Japan")


def inflation_chart(chosen=BOOK_INFLATION):
    """CPI inflation, 1960-2025, of the chosen economies.

    Draws Fig. 3 (inspired by Fig. 1.3 in Jones), with a dashed zero line.

    Arguments
        chosen : the economies to draw
    Returns
        a Plotly figure
    """
    data = world_inflation[world_inflation.country.isin(chosen)]
    # Step 1: the top of the axis. `for top in [...]:` tries the steps in order,
    # and `break` leaves the loop at the first step that is high enough
    for top in [25, 50, 100, 250, 1000, 5000, 25000, 100000]:
        if data.inflation.max() <= top:
            break
    # Step 2: the title. `data.inflation.idxmax()` is the row label of the highest
    # inflation, and `data.loc[row]` reads that row
    title = (
        "Inflation peaked in the 1970s (24% in the U.K.) "
        "and surged again in 2021–22"
    )
    if set(chosen) != set(BOOK_INFLATION) and len(data) > 0:
        row = data.loc[data.inflation.idxmax()]
        title = (
            f"Highest inflation shown: {row.country}, "
            f"{row.inflation:,.1f}% in {row.year}"
        )
    missing = sorted(set(chosen) - set(data.country))
    if missing:
        title = "No data for " + ", ".join(missing)
    # Step 3: one line per economy
    fig = px.line(
        data,
        x="year",
        y="inflation",
        color="country",
        hover_name="country",
        title=title,
        color_discrete_map=COLORS,
        category_orders={"country": list(chosen)},
        labels={
            "year": "Year",
            "inflation": "Inflation rate (percent)",
            "country": "Economy",
        },
    )
    # Step 4: a dashed zero line (below it, prices fall), and the axes
    fig.add_hline(y=0, line_dash="dash", line_color=GRAY)
    fig.update_yaxes(range=[min(-5, data.inflation.min() - 2), top])
    fig.update_xaxes(range=[1959, 2026])
    # hover over a year to see every economy's rate in one box
    fig.update_layout(hovermode="x unified")
    return fig
```

```python
# kind: widget
# Fig. 3 with a list of economies: hold Ctrl (Cmd on a Mac) to pick several
interact(
    inflation_chart,
    chosen=SelectMultiple(options=sorted(world_inflation.country.unique()),
                          value=BOOK_INFLATION, rows=8, description="economies"),
);
```

```python
# kind: website
# @title Website version: Fig. 3 with a menu of countries
# the textbook's four economies, then every other country's line, hidden, and the
# menu that adds a group of them
fig = inflation_chart()
country_menu(
    fig,
    country_traces(
        world_inflation, "inflation", BOOK_INFLATION + ("Bolivia",), fmt=",.1f"
    ),
    countries,
)
# Bolivia's line, in the legend only (its 1980s hyperinflation is off the chart)
add_bolivia(fig, world_inflation, "inflation", fmt=",.1f")
```

```python
# kind: model
# Step 1: sort each year into an era. `pd.cut` puts each year into a bin: the
# years from 1960 to 1969 get the label "1960s", and so on (each bin includes
# its right edge)
inflation["era"] = pd.cut(
    inflation.year,
    bins=[1959, 1969, 1979, 1989, 2019, 2020, 2025],
    labels=["1960s", "1970s", "1980s", "1990-2019", "2020", "2021-2025"],
)
# Step 2: `groupby("era").mean()` averages every column within each era;
# + 0.0 avoids "-0.0"
(
    inflation.groupby("era", observed=True)[["U.S.", "U.K.", "Euro area", "Japan"]]
    .mean()
    .round(1)
    + 0.0
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 4: The unemployment rate in the U.S., Europe and Japan

```python
# kind: model
# Load Fig. 4's data and name the columns after the economies
unemp = pd.read_csv(DATA_URL + "fig1-4.csv")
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
# Load the rates of every economy, and count the countries from each source
world_unemp = pd.read_csv(DATA_URL + "unemployment_world.csv")
world_unemp.groupby("source").country.nunique()
```

```python
# kind: model
def europe_us_ratio(period):
    """The average ratio of Europe's unemployment rate to the U.S. rate (Fig. 4).

    The mean, over the years of the period, of  u(Europe) / u(United States)

    Arguments
        period : the first and the last year, (start, end)
    Returns
        the average ratio (2: Europe's rate is twice the U.S. rate)
    """
    # `start, end = period` unpacks a pair of numbers into two variables
    start, end = period
    # the years of the period: `&` means "and", and each condition needs its own
    # brackets
    chosen_years = unemp[(unemp.year >= start) & (unemp.year <= end)]
    # the ratio in each year, then its average
    return (chosen_years["Europe"] / chosen_years["United States"]).mean()
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, unemployment rates and a shaded period
# the textbook's three economies
BOOK_UNEMP = ("United States", "Europe", "Japan")


def unemployment_chart(period=(2006, 2025), chosen=BOOK_UNEMP):
    """Unemployment rates of the chosen economies, with a shaded period.

    Draws Fig. 4 (inspired by Fig. 1.4 in Jones); the title reports the average
    Europe/U.S. ratio over the shaded period.

    Arguments
        period : the shaded period, (start, end)
        chosen : the economies to draw
    Returns
        a Plotly figure
    """
    # Step 1: the ratio of the title (europe_us_ratio), and the chosen rows
    start, end = period
    ratio = europe_us_ratio(period)
    data = world_unemp[world_unemp.country.isin(chosen)]
    title = (
        f"{start}–{end}: Europe's rate was {ratio:.2f} times the U.S. rate "
        "on average"
    )
    missing = sorted(set(chosen) - set(data.country))
    if missing:
        title = "No data for " + ", ".join(missing)
    # Step 2: one line per economy
    fig = px.line(
        data,
        x="year",
        y="unrate",
        color="country",
        hover_name="country",
        title=title,
        color_discrete_map=COLORS,
        category_orders={"country": list(chosen)},
        labels={
            "year": "Year",
            "unrate": "Unemployment rate (percent)",
            "country": "Economy",
        },
    )
    # Step 3: the gray band: the chosen period
    fig.add_vrect(x0=start, x1=end, fillcolor=GRAY, opacity=0.15, line_width=0)
    # Step 4: the axes; the vertical one is widened in steps if needed
    top = 14 if data.unrate.max() <= 14 else (30 if data.unrate.max() <= 30 else 40)
    fig.update_yaxes(range=[0, top])
    fig.update_xaxes(range=[1954, 2026])
    fig.update_layout(hovermode="x unified")
    return fig
```

```python
# kind: widget
# Fig. 4 with controls. An `IntRangeSlider` has two handles, so it chooses a whole
# period at once
interact(
    unemployment_chart,
    period=IntRangeSlider(value=(2006, 2025), min=1960, max=2025, step=1,
                          description="period", style=WIDE),
    chosen=SelectMultiple(options=sorted(world_unemp.country.unique()),
                          value=BOOK_UNEMP, rows=8, description="economies"),
);
```

```python
# kind: website
# @title Website version: Fig. 4 with a slider for the period and a menu of countries
# Step 1: one picture of Fig. 4 per period; the slider shows one at a time
fig = slider_figure(
    unemployment_chart,
    "period",
    [(1960, 1979), (1980, 1999), (2000, 2019), (2006, 2025)],     # the periods
    start=(2006, 2025),
    label="period",
)
# Step 2: every other country's line, hidden, and the menu that adds a group
others = country_traces(world_unemp, "unrate", BOOK_UNEMP + ("Bolivia",))
country_menu(fig, others, countries)
# Step 3: Bolivia's line, in the legend only (the slider leaves it alone)
add_bolivia(fig, world_unemp, "unrate")
```

```python
# kind: model
# The first year with higher unemployment in Europe, and each economy's record
above = unemp[unemp["Europe"] > unemp["United States"]]
print(f"First year with higher unemployment in Europe: {above.year.min()}")
# `.idxmax()` gives the row label of the largest value, and
# `unemp.loc[row, "year"]` reads the year in that row
print(
    f"Highest rates: U.S. {unemp['United States'].max():.1f} "
    f"({unemp.loc[unemp['United States'].idxmax(), 'year']}), "
    f"Europe {unemp['Europe'].max():.1f} "
    f"({unemp.loc[unemp['Europe'].idxmax(), 'year']}), "
    f"Japan {unemp['Japan'].max():.1f} "
    f"({unemp.loc[unemp['Japan'].idxmax(), 'year']})"
)
```

```python
# kind: model
# Your turn: try it here

```

## Budget and trade deficits

### Fig. 5: Budget and trade deficits in the United States

```python
# kind: model
# Load Fig. 5's data and give the two columns short names
deficits = pd.read_csv(DATA_URL + "fig1-5.csv")
deficits = deficits.rename(
    columns={
        "budget_deficit_pct_gdp": "Budget deficit",
        "trade_deficit_pct_gdp": "Trade deficit",
    }
)
deficits.tail(3)
```

```python
# kind: model
# Load the two deficits of every country, and look at Germany's last rows
world_deficits = pd.read_csv(DATA_URL + "deficits_world.csv")
world_deficits[world_deficits.country == "Germany"].tail(3)
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, budget and trade deficits of one country
def deficits_chart(country="United States"):
    """The budget and trade deficits of one country, in percent of GDP.

    Draws Fig. 5 (inspired by Fig. 1.5 in Jones); a negative deficit is a surplus.

    Arguments
        country : the country to draw
    Returns
        a Plotly figure
    """
    # Step 1: the country's rows, with readable column names
    data = world_deficits[world_deficits.country == country]
    data = data.rename(
        columns={"budget_deficit": "Budget deficit", "trade_deficit": "Trade deficit"}
    )
    title = f"{country}: budget deficit (general government) and trade deficit"
    if country == "United States":
        title = (
            "U.S. budget deficit near 14% of GDP in 2020; "
            "trade deficit peaked in 2006"
        )
    # Step 2: one line per deficit
    fig = px.line(
        data,
        x="year",
        y=["Budget deficit", "Trade deficit"],
        color_discrete_sequence=[BLUE, GREEN],
        labels={"year": "Year", "value": "Percent of GDP", "variable": "Deficit"},
        title=title,
    )
    # Step 3: a dashed zero line: below it, a surplus
    fig.add_hline(y=0, line_dash="dash", line_color=GRAY)
    # Step 4: the vertical axis. `np.floor` and `np.ceil` round down and up, so
    # `5 * np.ceil(x / 5)` is the next multiple of 5 above x: the axis grows in
    # steps of 5 points when a country's deficits are large
    values = data[["Budget deficit", "Trade deficit"]]
    low = min(-5, 5 * np.floor(values.min().min() / 5))
    high = max(15, 5 * np.ceil(values.max().max() / 5))
    fig.update_yaxes(range=[low, high])
    fig.update_xaxes(range=[1959, 2026])
    fig.update_layout(hovermode="x unified")
    return fig
```

```python
# kind: widget
# Fig. 5 with a menu. A `Dropdown` is a menu from which you choose one entry,
# here one country
interact(
    deficits_chart,
    country=Dropdown(options=sorted(world_deficits.country.unique()),
                     value="United States", description="country"),
);
```

```python
# kind: website
# @title Website version: Fig. 5 with a menu of countries (the G20 and OECD members)
# Step 1: the menu's countries: the United States first, then the other G20 and
# OECD members with data, A to Z
members = countries[countries.g20 | countries.oecd].country
options = ["United States"] + sorted(
    set(members) & set(world_deficits.country) - {"United States"}
)
# Step 2: one precomputed figure per country, and the menu that shows one;
# Bolivia comes last
options = options + ["Bolivia"]
fig = dropdown_figure(deficits_chart, "country", options, start="United States")
# Step 3: tag Bolivia's lines, the last ones; the menu draws them when chosen
for trace in fig.data[-len(deficits_chart("Bolivia").data):]:
    trace.meta = "BOL"
fig
```

```python
# kind: model
# Step 1: the years with a budget surplus. `deficits[deficits["Budget deficit"] < 0]`
# keeps the rows with a negative deficit, and `.year.tolist()` lists their years
surplus = deficits[deficits["Budget deficit"] < 0]
print("Budget surplus in:", surplus.year.tolist())
# Step 2: the largest deficit of each kind. `.idxmax()` gives the row label of
# the largest value, and `.loc[row, column]` reads one cell
for column in ["Budget deficit", "Trade deficit"]:
    row = deficits[column].idxmax()
    print(
        f"Largest {column.lower()}: {deficits.loc[row, column]:.1f} percent of GDP "
        f"in {deficits.loc[row, 'year']}"
    )
```

```python
# kind: model
# Your turn: try it here

```

## What a model does

### Fig. 6: The structure of economic models

```python
# kind: model
def labor_outcomes(a, l, f, w_min):
    """The outcomes of the labor-market model with a minimum wage (Fig. 6).

    Equations (6) to (8):  w = max(w*, minimum wage),  L = L^d(w) = f-bar - w,
    unemployment = L^s(w) - L^d(w), zero when the minimum wage does not bind

    Arguments
        a     : the slope of labor supply, a-bar
        l     : the hours offered at a zero wage, l-bar
        f     : the hours the firm would hire at a zero wage, f-bar
        w_min : the minimum wage (0: none)
    Returns
        w          : the wage that holds
        L          : employment, the hours hired
        unemployed : the hours offered but not hired
    """
    # Step 1: the market equilibrium, equations (6) and (7)
    w_star, L_star = equilibrium(a, l, f)
    # Step 2: a minimum wage above w* sets the wage
    w = max(w_star, w_min)
    # firms hire the hours they demand at that wage
    L = labor_demand(w, f)
    # Step 3: hours offered but not hired, equation (8); `max(..., 0.0)` gives
    # zero, not -0.00, when w = w*
    unemployed = max(labor_supply(w, a, l) - L, 0.0)
    return w, L, unemployed
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, the three boxes and the two arrows
def add_boxes(fig, inputs, model, outcomes):
    """Draw the three boxes of Fig. 6 with their text, and the arrows between them.

    Arguments
        fig      : the figure to draw in
        inputs   : the text of the left box
        model    : the text of the middle box
        outcomes : the text of the right box
    """
    # Step 1: one pass of the loop per box. `fig.add_shape(type="rect", ...)` draws
    # a rectangle, and `fig.add_annotation(...)` writes the text in its middle
    boxes = [[0.0, 0.33, inputs], [0.39, 0.61, model], [0.67, 1.0, outcomes]]
    for x0, x1, text in boxes:
        fig.add_shape(
            type="rect",
            x0=x0,
            x1=x1,
            y0=0.12,
            y1=0.88,
            fillcolor="#ecf3fa",
            line=dict(color=BLUE),
        )
        fig.add_annotation(
            x=(x0 + x1) / 2,
            y=0.5,
            text=text,
            showarrow=False,
            font=dict(size=13),
        )
    # Step 2: one pass per green arrow, from a box to the next. An annotation with
    # `showarrow=True` draws an arrow from (ax, ay) to (x, y)
    for x_from, x_to in [[0.33, 0.39], [0.61, 0.67]]:
        fig.add_annotation(
            x=x_to,
            y=0.5,
            ax=x_from,
            ay=0.5,
            xref="x",
            yref="y",
            axref="x",
            ayref="y",
            text="",
            showarrow=True,
            arrowhead=3,
            arrowwidth=4,
            arrowcolor=GREEN,
        )
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, the structure of economic models
def structure_of_models(a=2.0, l=30.0, f=60.0, w_min=0.0):
    """A live model: inputs (parameters) -> MODEL -> outcomes (endogenous variables).

    Draws Fig. 6 (adapted from Fig. 1.6 in Jones) as three boxes; the right box
    shows the outcomes the model computes.

    Arguments
        a     : the slope of labor supply, a-bar
        l     : the hours offered at a zero wage, l-bar
        f     : the hours the firm would hire at a zero wage, f-bar
        w_min : the minimum wage (0: none)
    Returns
        a Plotly figure
    """
    # Step 1: the outcomes (labor_outcomes)
    w, L, unemployed = labor_outcomes(a, l, f, w_min)

    # Step 2: the text of the boxes; `<br>` starts a new line, `<b>...</b>` makes
    # text bold and `<i>...</i>` italic
    inputs = (
        f"<b>INPUTS</b><br><i>parameters and exogenous<br>variables</i><br><br>"
        f"supply slope a = {a:.1f}"
        f"<br>hours at zero wage l = {l:.0f}<br>demand at zero wage f = {f:.0f}"
        f"<br>minimum wage = {w_min:.0f}"
    )
    model = (
        "<b>MODEL</b><br><br>Lˢ = a·w + l<br>Lᵈ = f − w<br>Lˢ = Lᵈ, unless<br>"
        "a minimum wage<br>is above w*"
    )
    outcomes = (
        f"<b>OUTCOMES</b><br><i>endogenous variables</i><br><br>wage w = {w:.2f}"
        f"<br>employment L = {L:.2f}<br>unemployment = {unemployed:.2f}"
    )

    # Step 3: `go.Figure()` starts an empty chart; the boxes and arrows (add_boxes)
    fig = go.Figure()
    add_boxes(fig, inputs, model, outcomes)
    # Step 4: no axes, only the boxes; the title reports the outcomes
    fig.update_xaxes(visible=False, range=[0, 1])
    fig.update_yaxes(visible=False, range=[0, 1])
    fig.update_layout(
        title=f"Inputs → model → outcomes: wage w = {w:.2f}, employment L = {L:.2f}"
    )
    return fig
```

```python
# kind: widget
# Fig. 6 with sliders. A `FloatSlider` chooses a number between `min` and `max` in
# steps of `step`; `value` is where it starts: the textbook's numbers
interact(
    structure_of_models,
    a=FloatSlider(value=2.0, min=1.0, max=4.0, step=0.5,
                  description="supply slope a", style=WIDE),
    l=FloatSlider(value=30, min=20, max=40, step=5,
                  description="hours at zero wage l", style=WIDE),
    f=FloatSlider(value=60, min=50, max=70, step=5,
                  description="demand at zero wage f", style=WIDE),
    w_min=FloatSlider(value=0, min=0, max=20, step=1,
                      description="minimum wage", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 6 with a precomputed slider for the minimum wage
# one picture of Fig. 6 per minimum wage; 12 is just above w* = 10
slider_figure(
    structure_of_models,
    "w_min",
    [0, 5, 10, 12, 15, 20],     # the minimum wages
    start=0,
    label="minimum wage",
)
```

```python
# kind: model
# Your turn: try it here

```

## The long run and the short run

### Fig. 7: Per capita GDP in the United States

```python
# kind: model
# Load Fig. 7's data: actual and potential GDP per person, year by year
usgdp = pd.read_csv(DATA_URL + "fig1-7.csv")
usgdp.head()
```

```python
# kind: model
# Average annual growth, equation (4). `usgdp.set_index("year").gdppc_actual`
# gives a column whose rows are labeled by year, so `y[2025]` is the 2025 value
y = usgdp.set_index("year").gdppc_actual
g = (y[2025] / y[1870]) ** (1 / 155) - 1
print(f"Average annual growth, 1870-2025: {100 * g:.2f}%")
```

```python
# kind: model
def long_run_growth(country):
    """GDP per person of one country, and its average annual growth rate (Fig. 7).

    Equation (4), from the first year 0 to the last year T:  g = (y_T / y_0)^(1/T) - 1

    Arguments
        country : the country's name
    Returns
        data        : the country's rows; GDP per person is the column "Actual"
                      (and, for the United States, "Potential")
        series      : the names of the columns to draw
        first, last : the first and the last row
        growth      : the average annual growth rate g, as a decimal
    """
    # Step 1: the country's rows; only the United States has potential output
    if country == "United States":
        data = usgdp.rename(
            columns={"gdppc_actual": "Actual", "gdppc_potential": "Potential"}
        )
        series = ["Actual", "Potential"]
    else:
        data = world[world.country == country].rename(columns={"gdppc": "Actual"})
        series = ["Actual"]
    # Step 2: `data.iloc[0]` is the first row and `data.iloc[-1]` the last, so the
    # growth rate uses each country's own first and last year
    first, last = data.iloc[0], data.iloc[-1]
    growth = (last.Actual / first.Actual) ** (1 / (last.year - first.year)) - 1
    return data, series, first, last, growth
```

```python
# kind: drawing
# @title Drawing code: Fig. 7, per capita GDP on a ratio scale
def per_capita_chart(country="United States"):
    """Per capita GDP on a ratio scale, with its average growth rate in the title.

    Draws Fig. 7 (inspired by Fig. 1.7 in Jones); for the United States, potential
    output too (dashed).

    Arguments
        country : the country to draw
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (long_run_growth)
    data, series, first, last, growth = long_run_growth(country)
    # in percent, rounded for the title; + 0.0 turns "-0.0" into "0.0"
    growth_pct = round(100 * growth, 1) + 0.0

    # Step 2: one line per series, on a ratio scale; potential output dashed
    fig = px.line(
        data,
        x="year",
        y=series,
        log_y=True,
        color_discrete_sequence=[BLUE, GREEN],
        labels={
            "year": "Year",
            "value": "Per capita GDP (2022 dollars, ratio scale)",
            "variable": "Series",
        },
        title=(
            f"{country}: GDP per person grew {growth_pct:.1f}% a year, "
            f"{first.year:.0f}–{last.year:.0f}"
        ),
    )
    fig.update_traces(selector=dict(name="Potential"), line_dash="dash")

    # Step 3: the axes; the vertical one goes lower for a poor country and higher
    # for a very rich one
    smallest = data.Actual.min()
    low = 3500 if smallest >= 3500 else (1000 if smallest >= 1000 else 400)
    high = 100000 if data.Actual.max() <= 100000 else 250000
    fig.update_yaxes(
        tickvals=[500, 1000, 2000, 4000, 8000, 16000, 32000, 64000, 128000],
        range=[np.log10(low), np.log10(high)],
    )
    fig.update_xaxes(range=[1865, 2030])

    # Step 4: the factor of growth, top left. On a ratio-scale axis an
    # annotation's height is also given in powers of ten: `y=np.log10(30000)`
    fig.add_annotation(
        x=1870,
        y=np.log10(0.8 * high),
        showarrow=False,
        xanchor="left",
        font=dict(size=14),
        text=(
            f"Income in {last.year:.0f}: {last.Actual / first.Actual:.1f} times"
            f"<br>its {first.year:.0f} level"
        ),
    )
    return fig
```

```python
# kind: widget
# Fig. 7 with a menu of countries
interact(
    per_capita_chart,
    country=Dropdown(options=sorted(world.country.unique()), value="United States",
                     description="country"),
);
```

```python
# kind: website
# @title Website version: Fig. 7 with a menu of countries (the G20 and OECD members)
# Step 1: the menu's countries: the United States first, then the other G20 and
# OECD members, A to Z
members = countries[countries.g20 | countries.oecd].country
options = ["United States"] + sorted(
    set(members) & set(world.country) - {"United States"}
)
# Step 2: one precomputed figure per country, and the menu that shows one;
# Bolivia comes last
options = options + ["Bolivia"]
fig = dropdown_figure(per_capita_chart, "country", options, start="United States")
# Step 3: tag Bolivia's line, the last one; the menu draws it when chosen
for trace in fig.data[-len(per_capita_chart("Bolivia").data):]:
    trace.meta = "BOL"
fig
```

```python
# kind: model
# The long run in numbers: the levels, two factors of growth and the growth rate
print(f"1870: ${y[1870]:,}    2022: ${y[2022]:,}    2025: ${y[2025]:,}")
print(f"Rise from 1870 to 2022: a factor of {y[2022] / y[1870]:.1f}")
print(f"Rise from 1922 to 2022: a factor of {y[2022] / y[1922]:.1f}")
print(f"Average growth, 1870-2025: {100 * g:.2f}% a year")
```

```python
# kind: model
# the output gap of every year, equation (2). `usgdp["gap"] = ...` adds a new
# column, computed row by row from two other columns
usgdp["gap"] = 100 * (usgdp.gdppc_actual / usgdp.gdppc_potential - 1)


def gap_in_year(year):
    """The output gap of one year, in percent and in dollars per person (Fig. 7).

    Equation (2):  gap = 100 (actual / potential - 1); in dollars: actual - potential

    Arguments
        year : the year
    Returns
        row     : that year's row of usgdp; row.gap is the gap in percent
        dollars : actual minus potential GDP per person, in dollars
    """
    # `usgdp[usgdp.year == year].iloc[0]` picks the one row of the chosen year
    row = usgdp[usgdp.year == year].iloc[0]
    # negative in a recession: output below potential
    dollars = row.gdppc_actual - row.gdppc_potential
    return row, dollars
```

```python
# kind: drawing
# @title Drawing code: Fig. 7, the U.S. output gap
def output_gap_chart(year=2009):
    """Actual GDP per person relative to potential, in percent, year by year.

    Draws the second feature of Fig. 7 (inspired by Fig. 1.7 in Jones), with a dot
    on the chosen year.

    Arguments
        year : the year marked and reported in the title
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the title (gap_in_year)
    row, dollars = gap_in_year(year)
    # Step 2: one bar per year; `px.bar` draws a bar chart
    fig = px.bar(
        usgdp,
        x="year",
        y="gap",
        color_discrete_sequence=[TEAL],
        labels={"year": "Year", "gap": "Actual relative to potential (percent)"},
    )
    # Step 3: a black dot on the chosen year; `add_trace` adds one curve or set of
    # points to a figure
    fig.add_trace(
        go.Scatter(
            x=[year],
            y=[row.gap],
            mode="markers",
            name=str(year),
            marker=dict(color="black", size=11),
        )
    )
    fig.update_yaxes(range=[-20, 25])
    # Step 4: the title; `:+,.0f` in an f-string shows a sign, thousands separators
    # and no decimals
    fig.update_layout(
        title=(
            f"{year}: gap {row.gap:+.1f}%, or {dollars:+,.0f} dollars per person "
            f"({4 * dollars:+,.0f} for a family of four)"
        )
    )
    return fig
```

```python
# kind: widget
# The output gap with a slider for the year
interact(
    output_gap_chart,
    year=IntSlider(value=2009, min=1870, max=2025, step=1,
                   description="year", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 7's output gap with a precomputed slider for the year
# Step 1: Bolivia's output gap, estimated by the book (an HP trend; see bolivia.csv)
bolivia = pd.read_csv(DATA_URL + "bolivia.csv")
bolivia_gap = bolivia[bolivia.series == "output_gap"]


def gap_with_bolivia(year):
    """output_gap_chart, plus Bolivia's yearly output gap as a line."""
    fig = output_gap_chart(year)
    fig.add_trace(
        go.Scatter(
            x=bolivia_gap.date,
            y=bolivia_gap.value,
            name="Bolivia (estimated by the book)",
            mode="lines",
            line=dict(color=COLORS["Bolivia"], width=2),
        )
    )
    return fig


# Step 2: the Great Depression, World War II, 1982, 2009, Covid-19 and the latest
# year; every year has its own copy of Bolivia's line, in the legend only
fig = slider_figure(
    gap_with_bolivia,
    "year",
    [1933, 1944, 1982, 2009, 2020, 2025],
    start=2009,
    label="year",
)
hide_bolivia(fig)
# the legend inside the plot, top left (an empty corner), so the plot keeps its width
fig.update_layout(
    legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top",
                bgcolor="rgba(0,0,0,0)"),
)
```

```python
# kind: model
# A tenfold rise in a century: the level it means, where the historical growth
# rate leads, and the rate it needs (equation 4 with a factor of 10)
print(f"Ten times the 2022 level: ${10 * y[2022]:,}")
print(
    "Income after 100 more years at the historical rate: "
    f"${y[2025] * (1 + g) ** 100:,.0f}"
)
print(
    "Growth rate needed for a tenfold rise in 100 years: "
    f"{100 * (10 ** (1 / 100) - 1):.2f}% a year"
)
```

```python
# kind: model
# Your turn: try it here

```

## Solving a model: the labor market

### Fig. 8: The labor market

```python
# kind: drawing
# @title Drawing code: Fig. 8, the supply and demand curves
def add_labor_curves(fig, w, a, l, f):
    """Draw labor supply and demand of Fig. 8, and the textbook's curves for comparison.

    Arguments
        fig     : the figure to draw in
        w       : the wages at which we draw the curves
        a, l, f : the parameters a-bar, l-bar and f-bar
    """
    # Step 1: away from the textbook's values, keep its curves as dashed gray lines
    if (a, l, f) != (2.0, 30.0, 60.0):
        fig.add_trace(
            go.Scatter(
                x=labor_supply(w),
                y=w,
                name="Textbook curves (a=2, l=30, f=60)",
                line=dict(color=GRAY, width=2, dash="dash"),
            )
        )
        fig.add_trace(
            go.Scatter(
                x=labor_demand(w),
                y=w,
                showlegend=False,
                line=dict(color=GRAY, width=2, dash="dash"),
            )
        )
    # Step 2: the wage is on the vertical axis, so the hours supplied and demanded
    # at each wage are the x values: supply in teal, demand in blue
    fig.add_trace(
        go.Scatter(
            x=labor_supply(w, a, l),
            y=w,
            name="Lˢ",
            showlegend=False,
            line=dict(color=TEAL, width=3),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=labor_demand(w, f),
            y=w,
            name="Lᵈ",
            showlegend=False,
            line=dict(color=BLUE, width=3),
        )
    )
```

```python
# kind: drawing
# @title Drawing code: Fig. 8, the curve labels and the equilibrium
def add_labels_and_equilibrium(fig, a, l, f, w_star, L_star):
    """Write the names of the curves of Fig. 8, and mark the equilibrium (L*, w*).

    Arguments
        fig            : the figure to draw in
        a, l, f        : the parameters a-bar, l-bar and f-bar
        w_star, L_star : the equilibrium wage and employment, w* and L*
    """
    # Step 1: as in the textbook, the curves are named on the chart, at their ends.
    # `xanchor`/`yanchor` say which corner of the label touches that point.
    # Supply leaves the chart at the top or at the right edge
    w_end = min(30, (100 - l) / a)
    fig.add_annotation(
        x=labor_supply(w_end, a, l),
        y=w_end,
        text="Lˢ",
        showarrow=False,
        xanchor="right",
        yanchor="bottom",
        font=dict(size=18, color=TEAL),
    )
    fig.add_annotation(
        x=labor_demand(30, f),
        y=30,
        text="Lᵈ",
        showarrow=False,
        xshift=-4,
        xanchor="right",
        yanchor="top",
        font=dict(size=18, color=BLUE),
    )
    # Step 2: dotted lines from the equilibrium to both axes, and a black dot on it
    fig.add_trace(
        go.Scatter(
            x=[0, L_star, L_star],
            y=[w_star, w_star, 0],
            mode="lines",
            showlegend=False,
            line=dict(color="black", width=1, dash="dot"),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=[L_star],
            y=[w_star],
            mode="markers",
            name="Equilibrium (L*, w*)",
            marker=dict(color="black", size=12),
        )
    )
```

```python
# kind: drawing
# @title Drawing code: Fig. 8, the labor market
def labor_market(a=2.0, l=30.0, f=60.0):
    """Labor supply and demand, and the equilibrium (L*, w*).

    Draws Fig. 8 (adapted from Fig. 1.8 in Jones). Away from the textbook's values,
    the textbook's curves stay on the chart as dashed gray lines.

    Arguments
        a : the slope of labor supply, a-bar
        l : the hours offered at a zero wage, l-bar
        f : the hours the firm would hire at a zero wage, f-bar
    Returns
        a Plotly figure
    """
    # Step 1: `np.linspace(0, 30, 100)` creates 100 evenly spaced wages from 0 to
    # 30; and the equilibrium, equations (6) and (7)
    w = np.linspace(0, 30, 100)
    w_star, L_star = equilibrium(a, l, f)
    # Step 2: `go.Figure()` starts an empty chart; then the curves, their labels
    # and the equilibrium
    fig = go.Figure()
    add_labor_curves(fig, w, a, l, f)
    add_labels_and_equilibrium(fig, a, l, f, w_star, L_star)
    # Step 3: the title reports the equilibrium; fixed axes, so the curves move
    fig.update_layout(
        title=f"Equilibrium: wage w* = {w_star:.2f}, employment L* = {L_star:.2f}",
        showlegend=True,
        xaxis=dict(
            title="Employment, L",
            range=[0, 100],
            tickvals=[20, 40, 60, 80, 100],
        ),
        yaxis=dict(title="Wage, w", range=[0, 30]),
    )
    return fig
```

```python
# kind: widget
# Fig. 8 with sliders for the three parameters
interact(
    labor_market,
    a=FloatSlider(value=2.0, min=1.0, max=4.0, step=0.5,
                  description="supply slope a", style=WIDE),
    l=FloatSlider(value=30, min=20, max=40, step=5,
                  description="hours at zero wage l", style=WIDE),
    f=FloatSlider(value=60, min=50, max=70, step=5,
                  description="demand at zero wage f", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 8 with a precomputed slider for demand at a zero wage
# one picture of Fig. 8 per value of f-bar
slider_figure(
    labor_market,
    "f",
    [50, 55, 60, 65, 70],     # the values of f
    start=60,
    label="demand at zero wage f",
)
```

```python
# kind: model
# Three experiments: the textbook's inputs, then l-bar or f-bar 3 higher. The loop
# goes through a list of lists: each inner list holds a name and three parameter
# values, which the line `for name, a, l, f in ...` unpacks
for name, a, l, f in [
    ["textbook", 2, 30, 60],
    ["l up by 3", 2, 33, 60],
    ["f up by 3", 2, 30, 63],
]:
    w_new, L_new = equilibrium(a, l, f)
    print(f"{name:10}  w* = {w_new:5.2f}   L* = {L_new:5.2f}")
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
ratio = 75459 / 24821
for g_C in (0.05, 0.033):
    T = np.log(ratio) / (np.log(1 + g_C) - np.log(1 + 0.015))
    print(f"China at {100 * g_C:.1f}%: catches up after {T:.1f} years (approximation {np.log(ratio) / (g_C - 0.015):.1f})")
print(f"Growth needed to catch up by 2050: {100 * (1.015 * ratio ** (1 / 28) - 1):.2f}% a year")
```

### Data-based problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
prices = pd.read_csv(DATA_URL + "fig1-3.csv")
jobs = pd.read_csv(DATA_URL + "fig1-4.csv")
misery = prices.merge(jobs, on="year")
misery["misery"] = misery.inflation_us + misery.unrate_us
ranked = misery.sort_values("misery", ascending=False)
print(ranked[["year", "inflation_us", "unrate_us", "misery"]].head(5).round(1))
value_2022 = misery[misery.year == 2022].misery.iloc[0]
higher = misery[misery.misery > value_2022]
print(f"2022: index {value_2022:.1f}, rank {len(higher) + 1} of {len(misery)} years")
print("Years with a higher index:", higher.year.tolist())
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
maddison = pd.read_csv(DATA_URL + "maddison_world.csv")
start = maddison[maddison.year == 1950].set_index("country").gdppc
end = maddison[maddison.year == 2022].set_index("country").gdppc
growth = 100 * ((end / start) ** (1 / 72) - 1)               # equation (4), in percent a year
growth = growth.dropna().sort_values(ascending=False)
print(f"{len(growth)} countries with estimates for 1950 and 2022")
print(growth.head(5).round(2))
print(growth.tail(5).round(2))
print("Poorer in 2022 than in 1950:", sorted(growth[growth < 0].index))
print(f"Median: {growth.median():.2f}% a year, doubling every {70 / growth.median():.0f} years")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
okun = pd.read_csv(DATA_URL + "fig1-7.csv").merge(pd.read_csv(DATA_URL + "fig1-4.csv"), on="year")
okun["gap"] = 100 * (okun.gdppc_actual / okun.gdppc_potential - 1)        # equation (2)
print(f"{len(okun)} years, {okun.year.min()}-{okun.year.max()}")
print(f"Correlation: {okun.gap.corr(okun.unrate_us):.2f}")
slope, intercept = np.polyfit(okun.gap, okun.unrate_us, 1)
print(f"Fitted line: u = {intercept:.2f} + ({slope:.2f}) x gap")
okun["miss"] = okun.unrate_us - (intercept + slope * okun.gap)
print(okun.sort_values("miss")[["year", "gap", "unrate_us", "miss"]].round(2).iloc[[0, 1, -2, -1]])
```

### Modeling problems

```python
# kind: widget
interact(structure_of_models, a=fixed(2.0), l=fixed(30.0), f=fixed(60.0),
         w_min=FloatSlider(value=10, min=10, max=20, step=1, description="minimum wage", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
w_star, L_star = equilibrium()
print(f"No floor: total pay {w_star * L_star:.0f}")
for w_min in (11, 12, 13, 14):
    L = labor_demand(w_min)                                  # firms hire on their demand curve
    U = labor_supply(w_min) - L                              # equation (8)
    print(f"floor {w_min}: employment {L:.0f}, unemployment {U:.0f}, total pay {w_min * L:.0f}")
```

```python
# kind: widget
def subsidy_market(s=0.0, a=2.0):
    """Fig. 8 with a hiring subsidy of s dollars an hour: labor demand becomes (f + s) - w."""
    fig = labor_market(a, 30.0, 60.0 + s)
    w_sub, L_sub = equilibrium(a, 30.0, 60.0 + s)
    fig.update_layout(title=f"Subsidy {s:.0f}: workers get w* = {w_sub:.2f}, firms pay {w_sub - s:.2f}, L* = {L_sub:.2f}")
    return fig


interact(subsidy_market,
         s=FloatSlider(value=0, min=0, max=7, step=1, description="subsidy per hour s", style=WIDE),
         a=FloatSlider(value=2.0, min=1.0, max=4.0, step=0.5, description="supply slope a", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for a in (2.0, 4.0):
    w0, L0 = equilibrium(a, 30.0, 60.0)
    w1, L1 = equilibrium(a, 30.0, 60.0 + 6)                 # the subsidy s = 6 shifts demand
    print(f"a = {a}: wage {w0:.2f} -> {w1:.2f}, firms pay {w1 - 6:.2f}, employment {L0:.2f} -> {L1:.2f}, "
          f"workers' share {(w1 - w0) / 6:.2f}, cost {6 * L1:.1f}")
```

```python
# kind: widget
interact(structure_of_models, a=fixed(2.0),
         l=FloatSlider(value=30, min=30, max=40, step=1, description="hours at zero wage l", style=WIDE),
         f=FloatSlider(value=60, min=60, max=70, step=1, description="demand at zero wage f", style=WIDE),
         w_min=FloatSlider(value=0, min=0, max=15, step=1, description="minimum wage", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
cases = [(30, 60, 0), (33, 60, 0), (33.5, 60, 0), (35, 60, 0), (30, 60, 12), (35, 60, 12), (35, 65, 0), (35, 65, 12)]
for l, f, w_min in cases:
    w_star, L_star = equilibrium(2.0, l, f)
    w = max(w_star, w_min)                                   # the wage that holds
    L = labor_demand(w, f)
    U = max(labor_supply(w, 2.0, l) - L, 0.0)                # equation (8); zero if the floor does not bind
    print(f"l = {l}, f = {f}, floor {w_min:2d}: wage {w:5.2f}, employment {L:5.2f}, unemployment {U:5.2f}")
```
