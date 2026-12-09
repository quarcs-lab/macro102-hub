# Code: 3. An Overview of Long-Run Economic Growth

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html

## Learning goals

## Model overview

### Growth rates and the constant growth rule

### Logarithms, the ratio scale and the Rule of 70

### The average annual growth rate

### Growth rates of products, ratios and powers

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
from ipywidgets import interact, FloatSlider, IntRangeSlider, ToggleButtons, Dropdown, SelectMultiple

# Step 2: one light blue/green look for every chart
BLUE, TEAL, GREEN, GRAY = "#16528c", "#008070", "#7fb23a", "#8a96a3"
pio.templates.default = "plotly_white"
# the same chart size in Colab and on the website
pio.templates["plotly_white"].layout.update(width=860, height=480)
# the colors of the lines, in order
px.defaults.color_discrete_sequence = [BLUE, TEAL, GREEN, "#5aa0d8", "#0b4f47", "#e0a33b", "#b04a5a"]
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
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch03/"
```

```python
# kind: folded
# @title Helper for the website versions (run this cell; you do not need to read it)
def slider_figure(make_figure, name, values, start, label=None):
    """Join precomputed versions of a figure with one slider (the website cannot run Python).

    Arguments
        make_figure : the function that draws the figure, e.g. population_path
        name        : the argument the slider moves, e.g. "n"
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
    # Step 2: tag them, and move the visible ones to the legend. The legend says
    # "Bolivia" (not the data's long name) and lists it after the other countries
    # (`legendrank`: a higher rank comes later; the default is 1000)
    for trace, is_bolivia in zip(fig.data, bolivia):
        if is_bolivia:
            trace.meta = "BOL"
            trace.legendrank = 2000
            if trace.name == "Bolivia (Plurinational State of)":
                trace.name = "Bolivia"
                trace.legendgroup = "Bolivia"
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
# @title Helper for the website versions with many countries (run this cell; you do not need to read it)
def country_menu(fig, shown, regions, label="Textbook countries"):
    """Draw the countries in `shown` and put every other country one click away in the legend.

    With more than 40 countries, a menu above the plot chooses the region whose countries the legend lists.
    Bolivia's line is in the legend in every view.
    Traces that are not countries stay as they are.

    Arguments
        fig     : a Plotly figure with one trace per country
        shown   : the countries drawn at the start
        regions : maps each country to its region
        label   : the name of the first menu entry
    Returns
        the same figure, with the visibility set and, for many countries, the region menu
    """
    # Step 1: the menu entries, the textbook countries and then one entry per region
    # the traces that are countries, and each of their regions once, A to Z
    countries = [trace.name for trace in fig.data if trace.name in regions]
    groups = [label] + sorted(set(regions[name] for name in countries))
    if len(countries) <= 40:
        groups = [None]                     # a short legend lists every country at once
    # Step 2: for each entry, which traces are drawn, in the legend only, or hidden
    buttons = []
    for group in groups:
        visible = []
        for trace in fig.data:
            if trace.name in shown:
                visible.append(True)                    # a textbook country: drawn
            elif (trace.name or "").startswith("Bolivia"):
                visible.append("legendonly")            # Bolivia: always a click away
            elif trace.name not in regions:
                # not a country: as it was
                visible.append(True if trace.visible is None else trace.visible)
            elif group is None or regions[trace.name] == group:
                visible.append("legendonly")            # in this region: a click away
            else:
                visible.append(False)                   # another region: hidden
        buttons.append(dict(label=group, method="restyle", args=[{"visible": visible}]))
    # Step 3: start with the first entry, and add the menu when there is more than one
    for trace, v in zip(fig.data, buttons[0]["args"][0]["visible"]):
        trace.visible = v
    if len(groups) > 1:
        menu = dict(type="dropdown", buttons=buttons, x=1, xanchor="right", y=1.02, yanchor="bottom")
        fig.update_layout(updatemenus=list(fig.layout.updatemenus) + [menu], margin=dict(t=110))
    # Step 4: tag Bolivia's line (meta="BOL"), in the legend in every view
    return hide_bolivia(fig)
```

### The model as functions

```python
# kind: model
# `def` creates a function. Its inputs are the arguments in parentheses.
# The text in triple quotes describes the function.
def constant_growth(y0, g, t):
    """Value after t years of constant growth.

    Equation (2):  y_t = y0 (1 + g)^t

    Arguments
        y0 : the starting value, y_0
        g  : the constant growth rate, g-bar (0.02 for 2 percent)
        t  : the number of years (a number or an array of years)
    Returns
        the value after t years, y_t
    """
    # `return` gives back the result; `**` means "to the power of"
    return y0 * (1 + g) ** t


def growth_rate(y0, yt, t):
    """Average annual growth rate between two values t years apart.

    Equation (6):  g = (y_t / y_0)^(1/t) - 1

    Arguments
        y0, yt : the values at the start and t years later, y_0 and y_t
        t      : the number of years between them
    Returns
        the average annual growth rate, g (0.02 for 2 percent)
    """
    # equation (2) solved for g
    return (yt / y0) ** (1 / t) - 1


def doubling_time(g):
    """Exact number of years it takes a value to double.

    Equation (4):  t = ln 2 / ln(1 + g)

    Arguments
        g : the constant growth rate, g-bar
    Returns
        the doubling time in years
    """
    # `np.log` is the natural logarithm, ln
    return np.log(2) / np.log(1 + g)
```

### Checking the key results

```python
# kind: model
# Compound and simple growth of 6 billion people at 2%, after 1, 35, 70 and 100 years
print("Years   compound growth, eq. (2)   simple growth")
# A `for` loop runs its indented lines once for each value after `in`
for t in (1, 35, 70, 100):
    compound = constant_growth(6.0, 0.02, t)       # equation (2)
    simple = 6.0 * (1 + 0.02 * t)                  # 2% of the start, added t times
    # An f-string, f"... {value:.2f}", puts a value into the text; ":.2f" means
    # "two decimals", and ":8.2f" also pads the number to 8 characters
    print(f"{t:5d}   {compound:15.2f} billion   {simple:8.2f} billion")
```

```python
# kind: model
# Step 1: the population in years 0 to 5. `np.arange(0, 6)` gives 0, 1, ..., 5,
# and `constant_growth` works on all of them at once
years = np.arange(0, 6)
L = constant_growth(6.0, 0.02, years)
# Step 2: the yearly change in ln L. `np.diff` subtracts each value from the
# next one, and `.round(4)` keeps four decimals
print("Population (billions):    ", L.round(4))
print("Yearly change in ln L:    ", np.diff(np.log(L)).round(5))
# Step 3: the slope that equation (3) predicts
print(f"Slope of eq. (3), ln(1.02): {np.log(1.02):.5f}   (close to g = 0.02)")
```

```python
# kind: model
# Step 1: the doubling time at four growth rates, exact and approximate
print("Growth rate   exact, eq. (4)   69.3 / g   Rule of 70, eq. (5)")
for g in (0.01, 0.02, 0.03, 0.07):
    G = 100 * g                                     # the growth rate in percent
    print(f"{G:9.0f}%   {doubling_time(g):14.2f}   {69.3 / G:8.2f}   {70 / G:19.2f}")
# Step 2: 6 billion at 2% for one exact doubling time should give 12 billion
print(f"At 2%, after {doubling_time(0.02):.2f} years: {constant_growth(6.0, 0.02, doubling_time(0.02)):.3f} billion")
```

```python
# kind: model
# Step 1: grow 6 billion at 2% for 100 years, then recover the 2% with equation (6)
end = constant_growth(6.0, 0.02, 100)
print(f"6 billion at 2% for 100 years:          {end:.2f} billion")
print(f"Equation (6) gives back:                {growth_rate(6.0, end, 100):.4f}")
# Step 2: the log version, the slope of ln y turned back into a growth rate
print(f"Log version, exp(slope) - 1:            {np.exp((np.log(end) - np.log(6.0)) / 100) - 1:.4f}")
# Step 3: over one year the formula is a plain percentage change
print(f"One year, t = 1 (a percentage change):  {growth_rate(6.0, 6.3, 1):.4f}")
# Step 4: the geometric mean of +10% and -10% is below 0
print(f"Up 10% then down 10%, two years:        {growth_rate(1.0, 1.10 * 0.90, 2):+.4f}   (not 0)")
# Step 5: a 1% higher end point after 100 years barely moves the growth rate
higher = growth_rate(6.0, 1.01 * end, 100)
print(f"Final value 1% higher: the growth rate rises by {100 * (higher - 0.02):.4f} percentage points")
```

```python
# kind: model
# Step 1: GDP per person and population, U.S. since 1870 (Fig. 9), and the values
# one year later
gy, gL = 0.019, 0.014
y0, L0 = 1.0, 1.0
y1, L1 = y0 * (1 + gy), L0 * (1 + gL)
# Step 2: each rule, equations (7) to (9), against the exact growth over the year
print(f"Product  y x L:    rule (7) {gy + gL:.5f}   exact {(y1 * L1) / (y0 * L0) - 1:.5f}")
print(f"Ratio    y / L:    rule (8) {gy - gL:.5f}   exact {(y1 / L1) / (y0 / L0) - 1:.5f}")
print(f"Power    y^(1/3):  rule (9) {gy / 3:.5f}   exact {y1 ** (1 / 3) / y0 ** (1 / 3) - 1:.5f}")
print(f"Power    L^(-2):   rule (9) {-2 * gL:.5f}   exact {L1 ** -2 / L0 ** -2 - 1:.5f}")
# Step 3: in logs, ln(yL) = ln y + ln L, so the product rule holds exactly
change_logs = np.log(y1 * L1) - np.log(y0 * L0)
print(f"In logs the product rule is exact: {change_logs:.5f} = {np.log(1 + gy) + np.log(1 + gL):.5f}")
```

## Growth over the very long run

### Fig. 1: Economic growth over the very long run

```python
# kind: model
# Load the data of Fig. 1: GDP per person in six countries, as a multiple of 500
# dollars. `pd.read_csv` reads a data file into a table (a DataFrame), and
# `.tail()` shows its last five rows
longrun = pd.read_csv(DATA_URL + "fig3-1.csv")
longrun.tail()
```

```python
# kind: model
# From the wide table to a long one, with a readable country name in every row.
# The dictionary NAMES gives the country of each column of the file
NAMES = {
    "gdppc_x500_usa": "United States",
    "gdppc_x500_jpn": "Japan",
    "gdppc_x500_gbr": "United Kingdom",
    "gdppc_x500_arg": "Argentina",
    "gdppc_x500_chn": "China",
    "gdppc_x500_gha": "Ghana",
}
# Step 1: `.melt(id_vars="year")` turns the country columns into rows: the old
# column names go into a new column (`var_name`) and the numbers into another
# (`value_name`). `.dropna()` removes the few years without an estimate, so that
# the lines join their neighbors
longrun = longrun.melt(id_vars="year", var_name="series", value_name="gdp").dropna()
# Step 2: `.map(NAMES)` replaces each column name with its country, using NAMES
longrun["country"] = longrun.series.map(NAMES)
longrun.head()
```

```python
# kind: model
# Every other country of the Maddison Project, at the same benchmark years
world_longrun = pd.read_csv(DATA_URL + "maddison_longrun.csv")
# Step 1: `~` means "not", so `~world_longrun.country.isin(longrun.country)` keeps
# the rows whose country is not among the names already in `longrun`
others = world_longrun[~world_longrun.country.isin(longrun.country)]
# Step 2: `pd.concat([a, b])` stacks two tables on top of each other; columns that
# exist in only one of them are filled with `NaN` (missing).
# `.rename(columns={old: new})` renames a column so that the two tables match
everyone = pd.concat([longrun, others.rename(columns={"gdppc_x500": "gdp"})])
print(everyone.country.nunique(), "countries")
# the first countries with an estimate for the year 1
others[others.year == 1].head()
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, the palette of country colors
# too pale on white
LIGHT = {"#F7E1A0", "#E2E2E2", "#FBE426", "#16FF32", "#1CFFCE", "#2ED9FF"}
# 44 colors from two of Plotly's palettes
PALETTE = []
for c in px.colors.qualitative.Dark24 + px.colors.qualitative.Alphabet:
    if c not in LIGHT and c != "#2E91E5":
        PALETTE.append(c)
PALETTE.append("#2E91E5")              # too close to the book's U.S. blue: used last
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, a color for every country
def group_colors(names, groups, fixed=None):
    """Give each country a color that no other country in its groups uses.

    As far as the palette allows: when every color is taken, the country gets the one
    that its groups use least.

    Arguments
        names  : the countries to color, one at a time
        groups : the lists of countries shown together (the website's menu views)
        fixed  : {country: color} for the book's countries, or None
    Returns
        a dictionary {country: color}
    """
    # start from a copy of the fixed colors (or an empty dictionary)
    colors = dict(fixed or {})
    for name in names:
        if name in colors:
            continue                    # `continue` skips to the next country
        # Step 1: the list `used` collects the colors of the countries shown with it
        used = []
        for group in groups:
            for other in group:
                if name in group and other in colors:
                    used.append(colors[other])
        # Step 2: the palette colors not in `used`; best of all, one no country has yet
        free, unused = [], []
        for c in PALETTE:
            if c not in used:
                free.append(c)
                if c not in colors.values():
                    unused.append(c)
        # Step 3: no free color: the one `used` counts least often (`.count`),
        # searching from the end of the palette (`reversed`)
        least = PALETTE[-1]
        for c in reversed(PALETTE):
            if used.count(c) < used.count(least):
                least = c
        # the first of: an unused color, a free one, the least used one
        colors[name] = (unused + free + [least])[0]
    return colors
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, the region groups and the colors
# the textbook's six countries of Fig. 1, and the eight of all its figures
BOOK_SIX = ["United States", "Japan", "United Kingdom", "Argentina", "China", "Ghana"]
FIRST = BOOK_SIX + ["South Africa", "India"]
# the eight get fixed colors of our palette
BOOK_COLORS = {
    "United States": BLUE,
    "Japan": TEAL,
    "United Kingdom": GREEN,
    "Argentina": "#5aa0d8",
    "China": "#0b4f47",
    "Ghana": "#e0a33b",
    "South Africa": "#b04a5a",
    "India": "#6c5b9e",
}
# each country's region: `.groupby("country")` takes one country at a time, and
# `.region.first()` gives its region, taken from its first row
region_of = world_longrun.groupby("country").region.first()
# one group per region view: the eight, plus the countries of the region.
# `region_of[region_of == region].index` lists the countries of one region
REGION_GROUPS = []
for region in sorted(region_of.unique()):
    REGION_GROUPS.append(FIRST + list(region_of[region_of == region].index))
COLORS = group_colors(sorted(region_of.index), REGION_GROUPS, BOOK_COLORS)
```

```python
# kind: model
def long_run_growth(start, countries):
    """The data of Fig. 1, and how many times GDP per person grew in one country.

    The growth factor:  y_last / y_first, GDP per person in the last year with an
    estimate over GDP per person in the first one

    Arguments
        start     : the first year to show
        countries : the countries to show
    Returns
        chosen : the rows of `everyone` for those countries, from `start` on
        name   : the country of the title: the U.K. when it is chosen, otherwise
                 the first country (None when there are no data)
        one    : the rows of that country
        factor : its growth factor, y_last / y_first
    """
    # Step 1: the rows of the chosen countries from the year `start` on. `&` means
    # "and", and `.isin(countries)` keeps the rows whose country is in the list
    chosen = everyone[(everyone.year >= start) & everyone.country.isin(countries)]
    if chosen.empty:
        return chosen, None, None, None          # no data: nothing to compare
    # Step 2: the country of the title. `a if condition else b` gives a when the
    # condition is true and b otherwise
    name = (
        "United Kingdom"
        if "United Kingdom" in set(chosen.country)
        else chosen.country.iloc[0]
    )
    # Step 3: its growth factor: the last estimate over the first one
    one = chosen[chosen.country == name]
    factor = one.gdp.iloc[-1] / one.gdp.iloc[0]
    return chosen, name, one, factor
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, short country names for the title
SHORT_NAMES = {
    "Republic of Korea": "South Korea",
    "D.R. of the Congo": "DR Congo",
    "Russian Federation": "Russia",
    "Taiwan, Province of China": "Taiwan",
    "China, Hong Kong SAR": "Hong Kong",
    "U.R. of Tanzania": "Tanzania",
    "Lao People's DR": "Laos",
    "Republic of Moldova": "Moldova",
    "Syrian Arab Republic": "Syria",
}


def short(name):
    """A short country name for titles.

    For example 'Bolivia (Plurinational State of)' -> 'Bolivia'.

    Arguments
        name : the country's name in the data
    Returns
        the short name
    """
    # `name.split(" (")[0]` cuts the text at " (" and keeps the first piece:
    # this drops '(...)' and ': Mainland'
    name = name.split(" (")[0].split(":")[0]
    # `SHORT_NAMES.get(name, name)` looks the name up in the dictionary, and
    # returns it unchanged when it is not there
    return SHORT_NAMES.get(name, name)
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, economic growth over the very long run
def very_long_run(start=1, scale="linear", countries=tuple(BOOK_SIX)):
    """GDP per person over the very long run, one line per country.

    Draws Fig. 1 (inspired by Fig. 3.1 in Jones): GDP per person in multiples of
    500 dollars, from the year `start` to 2022.

    Arguments
        start     : the first year
        scale     : "linear" or "ratio", the vertical scale
        countries : the countries to draw
    Returns
        a Plotly figure
    """
    # Step 1: the data and the growth factor of the title (long_run_growth)
    chosen, name, one, factor = long_run_growth(start, countries)

    # Step 2: `px.line` draws one line per value of `color=`, here one per country
    fig = px.line(
        chosen,
        x="year",
        y="gdp",
        color="country",
        markers=True,                    # `markers=True`: a dot for each estimate
        log_y=(scale == "ratio"),        # `log_y=True` gives a ratio scale (Fig. 4)
        color_discrete_map=COLORS,       # `color_discrete_map`: one color per country
        category_orders={"country": list(countries)},
        labels={
            "year": "Year",
            "gdp": "GDP per person (multiple of 500 dollars)",
            "country": "Country",
        },
    )
    if chosen.empty:
        fig.update_layout(
            title=f"No data for the chosen countries since the year {start}"
        )
        return fig

    # Step 3: the title reports the growth factor of one country
    label = "U.K." if name == "United Kingdom" else short(name)
    fig.update_layout(
        title=(
            f"{label} GDP per person in {one.year.iloc[-1]} was {factor:.0f} times "
            f"its level in the year {one.year.iloc[0]}"
        )
    )
    # Step 4: on the ratio scale, tick values that are easy to read
    if scale == "ratio":
        fig.update_yaxes(tickvals=[1, 2, 5, 10, 20, 50, 100, 200, 500])
    return fig
```

```python
# kind: widget
# Fig. 1 with menus. `interact` calls very_long_run and draws the figure again
# every time you change a control: a `Dropdown` is a menu of choices,
# `ToggleButtons` is a row of buttons, and a `SelectMultiple` is a list from which
# you pick several countries by holding Ctrl (Cmd on a Mac) while clicking. The
# `;` at the end only hides an extra line of text.
interact(
    very_long_run,
    start=Dropdown(options=[1, 1500, 1700, 1820, 1900, 1950], value=1,
                   description="first year", style=WIDE),
    scale=ToggleButtons(options=["linear", "ratio"],
                        description="vertical scale"),
    countries=SelectMultiple(options=sorted(set(everyone.country)),
                             value=tuple(BOOK_SIX), rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 1 with every country, scale buttons and a range slider
# Step 1: every country of the Maddison Project, the textbook's six first
fig = very_long_run(countries=tuple(BOOK_SIX) + tuple(sorted(set(others.country))))
# the title of the textbook view
fig.update_layout(title=very_long_run().layout.title.text)
# Step 2: a small chart under the axis, to zoom in on a period (a range slider)
fig.update_xaxes(rangeslider_visible=True)
# Step 3: two buttons switch the vertical axis between a linear and a ratio scale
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
                    label="linear scale",
                    method="relayout",
                    args=[{"yaxis.type": "linear", "yaxis.autorange": True,
                           "yaxis.tickvals": None}],
                ),
                dict(
                    label="ratio scale",
                    method="relayout",
                    args=[{"yaxis.type": "log", "yaxis.autorange": True,
                           "yaxis.tickvals": [1, 2, 5, 10, 20, 50, 100, 200, 500]}],
                ),
            ],
        )
    ]
)
# Step 4: the region menu; the textbook's six are drawn, the others a click away
country_menu(fig, BOOK_SIX, world_longrun.groupby("country").region.first())
```

```python
# kind: model
# GDP per person in 2022 relative to the United States. `.set_index("country")`
# uses the countries as row labels, so that `latest["United States"]` is one value
latest = longrun[longrun.year == 2022].set_index("country").gdp
print((latest / latest["United States"]).round(2))
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 2: Per capita GDP in the United States

```python
# kind: model
# Load the data of Fig. 2: the official U.S. series, and the Maddison Project's
# GDP per person and population of every country
us = pd.read_csv(DATA_URL + "fig3-2.csv")
world = pd.read_csv(DATA_URL + "maddison_world.csv")
world.tail()
```

```python
# kind: model
def income_data(countries):
    """The data of Fig. 2, and the comparison its title reports.

    One country: its growth factor, y_last / y_first. Several countries: the income
    ratio of the richest to the poorest in their latest year, y_rich / y_poor.

    Arguments
        countries : the countries to show
    Returns
        chosen : their rows (the official series when the U.S. is alone)
        latest : the last row of each country
        factor : the growth factor or the income ratio (None when there are no data)
    """
    # Step 1: the U.S. alone uses the official series. `tuple(countries) ==
    # ("United States",)` checks whether it is the only country chosen, and
    # `.assign(country="United States")` adds a column with that name in every row
    if tuple(countries) == ("United States",):
        chosen = us.assign(country="United States")
    else:
        chosen = world[world.country.isin(countries)]
    # Step 2: `.groupby("country").last()` keeps the last row of each country,
    # here its latest year
    latest = chosen.groupby("country").last()
    # Step 3: the number of the title
    if chosen.empty:
        factor = None                                    # no data
    elif len(latest) == 1:
        # one country: how many times its GDP per person grew
        factor = chosen.iloc[-1].gdppc / chosen.iloc[0].gdppc
    else:
        # several: the richest over the poorest, in their latest year
        factor = latest.gdppc.max() / latest.gdppc.min()
    return chosen, latest, factor
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, per capita GDP
def income_chart(countries=("United States",)):
    """GDP per person (2022 dollars), one line per country.

    Draws Fig. 2 (inspired by Fig. 3.2 in Jones). The U.S. alone uses the official
    series to 2025; with other countries, every line comes from the Maddison Project.

    Arguments
        countries : the countries to draw
    Returns
        a Plotly figure
    """
    # Step 1: the data and the number of the title (income_data)
    chosen, latest, factor = income_data(countries)

    # Step 2: one thick line per country, in its own color
    fig = px.line(
        chosen,
        x="year",
        y="gdppc",
        color="country",
        color_discrete_map=COLORS,
        labels={
            "year": "Year",
            "gdppc": "GDP per person (2022 dollars)",
            "country": "Country",
        },
    )
    fig.update_traces(line_width=3)

    # Step 3: the title: growth in one country, or the richest against the poorest
    if chosen.empty:
        fig.update_layout(title="Choose at least one country")
    elif len(latest) == 1:
        first, last = chosen.iloc[0], chosen.iloc[-1]
        label = "U.S." if first.country == "United States" else short(first.country)
        fig.update_layout(
            title=(
                f"{label} GDP per person grew about {factor:.0f}-fold "
                f"from {first.year} to {last.year}"
            )
        )
    else:
        # `.idxmax()` gives the label of the largest value: the richest country
        rich, poor = latest.gdppc.idxmax(), latest.gdppc.idxmin()
        fig.update_layout(
            title=(
                f"{latest.year.max()}: GDP per person {factor:.0f} "
                f"times higher in {short(rich)} than in {short(poor)}"
            )
        )
    return fig
```

```python
# kind: widget
# Fig. 2 with a list of countries. `.unique()` keeps each name once, and
# `sorted(...)` puts them A to Z
interact(
    income_chart,
    countries=SelectMultiple(options=sorted(world.country.unique()),
                             value=("United States",), rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 2 with every country (region menu and legend)
# Step 1: one line per country of the Maddison Project
fig = income_chart(tuple(sorted(world.country.unique())))
# Step 2: add the official U.S. series, the line of the textbook view
official = income_chart().data[0]
official.name = "United States, official data"
fig.add_trace(official)
# the title of the textbook view
fig.update_layout(title=income_chart().layout.title.text)
# Step 3: the region menu; only the official series is drawn at the start
country_menu(fig, [], world.groupby("country").region.first())
```

```python
# kind: model
# U.S. GDP per person in four years, and two ratios. `us.set_index("year")` uses
# the years as row labels, so that `gdp[1870]` gives the value for 1870; `:,`
# writes a number with commas between the thousands
gdp = us.set_index("year").gdppc
print(f"1870: ${gdp[1870]:,}   2022: ${gdp[2022]:,}   "
      f"ratio: {gdp[2022] / gdp[1870]:.1f}")
print(f"1970: ${gdp[1970]:,}   2000: ${gdp[2000]:,}   "
      f"ratio: {gdp[2000] / gdp[1970]:.1f}")
```

```python
# kind: model
# Your turn: try it here

```

## The mathematics of growth

### Fig. 3: Population over time

```python
# kind: model
# Equation (1) applied 100 times, against formula (2). `range(100)` gives the
# numbers 0, 1, ..., 99, so the loop runs exactly 100 times
L = 6.0
for year in range(100):
    L = L * (1 + 0.02)                     # equation (1), applied once per year
print(f"Year by year:  L_100 = {L:.2f} billion")
print(f"Formula (2):   L_100 = {constant_growth(6.0, 0.02, 100):.2f} billion")
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, population over time
def population_path(L0=6.0, n=0.02):
    """The population path L_t = L0 (1 + n)^t over 100 years.

    Draws Fig. 3 (adapted from Fig. 3.3 in Jones), with equation (2).

    Arguments
        L0 : the starting population in billions, L_0
        n  : the constant growth rate, n-bar
    Returns
        a Plotly figure
    """
    # Step 1: the path, equation (2), in the years 0 to 100
    t = np.arange(0, 101)
    L = constant_growth(L0, n, t)

    # Step 2: `go.Figure()` starts an empty chart, and `add_trace` adds a curve to it
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(x=t, y=L, name="Population", line=dict(color=BLUE, width=4))
    )

    # Step 3: the title reports the population after 100 years; `L[-1]` is the
    # last value of the array
    fig.update_layout(
        title=(
            f"L0 = {L0:.0f} billion growing at {100 * n:.1f}% a year: "
            f"after 100 years, L = {L[-1]:.1f} billion"
        ),
        xaxis=dict(title="Year", range=[0, 102], tickvals=[20, 40, 60, 80, 100]),
        # `max(100, 1.05 * L[-1])` is the larger of the two numbers: the vertical
        # axis stays at 0 to 100 unless the curve would leave it
        yaxis=dict(
            title="Population L (billions)",
            range=[0, max(100, 1.05 * L[-1])],
        ),
    )
    return fig
```

```python
# kind: widget
# Fig. 3 with sliders. A `FloatSlider` chooses a number between `min` and `max` in
# steps of `step`; `readout_format=".3f"` shows it with three decimals
interact(
    population_path,
    L0=FloatSlider(value=6, min=1, max=10, step=1,
                   description="starting population L0", style=WIDE),
    n=FloatSlider(value=0.02, min=0.0, max=0.04, step=0.005,
                  description="growth rate n", style=WIDE, readout_format=".3f"),
);
```

```python
# kind: website
# @title Website version: Fig. 3 with a precomputed slider for the growth rate
# one picture of Fig. 3 per value of n. Growth rates above 2.5% would leave the
# start figure's vertical axis (0 to 100), which the website keeps fixed
slider_figure(
    population_path,
    "n",
    [0.0, 0.005, 0.01, 0.015, 0.02, 0.025],     # the values of n
    start=0.02,
    label="growth rate n",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 4: Population over time, revisited

```python
# kind: drawing
# @title Drawing code: Fig. 4, the paths and the dots in both panels
def add_two_scale_paths(fig, t, L, dots, L_dots):
    """The curves of Fig. 4: the path in each panel, and the dots at each doubling.

    Arguments
        fig       : the two-panel figure
        t, L      : the years and the population in each of them
        dots      : the years of each doubling
        L_dots    : the population in those years
    """
    # the path: blue in panel (a), green in panel (b)
    fig.add_trace(
        go.Scatter(x=t, y=L, name="Standard scale", line=dict(color=BLUE, width=4)),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Scatter(x=t, y=L, name="Ratio scale", line=dict(color=GREEN, width=4)),
        row=1,
        col=2,
    )
    # the black dots in both panels, with one entry in the legend
    for col in [1, 2]:
        fig.add_trace(
            go.Scatter(
                x=dots,
                y=L_dots,
                name="Each doubling",
                mode="markers",
                showlegend=(col == 1),
                marker=dict(color="black", size=10),
            ),
            row=1,
            col=col,
        )
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, population on a standard and a ratio scale
def population_two_scales(n=0.02):
    """The same population path on (a) a standard scale and (b) a ratio scale.

    Draws Fig. 4 (adapted from Fig. 3.4 in Jones): 6 billion people growing at rate n,
    equation (2), with a dot at every doubling time, equation (4).

    Arguments
        n : the constant growth rate, n-bar
    Returns
        a Plotly figure
    """
    # Step 1: the path, and its value at every doubling time T.
    # `np.linspace(0, 105, 200)` gives 200 evenly spaced years from 0 to 105, and
    # `np.arange(0, 106, T)` gives 0, T, 2T, ... up to 105
    T = doubling_time(n)
    t = np.linspace(0, 105, 200)
    dots = np.arange(0, 106, T)
    L, L_dots = constant_growth(6, n, t), constant_growth(6, n, dots)

    # Step 2: `make_subplots(rows=1, cols=2, ...)` makes two panels side by side,
    # and `row=1, col=2` sends a trace to the second one (add_two_scale_paths)
    fig = make_subplots(
        rows=1,
        cols=2,
        subplot_titles=(
            "(a) Standard scale: the curve bends upward",
            "(b) Ratio scale: a straight line",
        ),
    )
    add_two_scale_paths(fig, t, L, dots, L_dots)

    # Step 3: the axes. No label in the bottom-left corner
    fig.update_xaxes(title_text="Year", range=[-3, 108], tickvals=[25, 50, 75, 100])
    # panel (a): fixed, with room for n = 2.5%
    fig.update_yaxes(
        title_text="Population L (billions)",
        range=[0, 85],
        row=1,
        col=1,
    )
    # panel (b): a ratio scale. On a log axis the range is given in powers of ten,
    # with `np.log10`
    fig.update_yaxes(
        type="log",
        range=[np.log10(4.5), np.log10(150)],
        tickvals=[6, 12, 24, 48, 96],
        row=1,
        col=2,
    )
    # Step 4: the title reports the doubling time and the Rule of 70
    fig.update_layout(
        title=(
            f"n = {100 * n:.1f}%: doubles every {T:.1f} years "
            f"(Rule of 70: {70 / (100 * n):.1f})"
        )
    )
    return fig
```

```python
# kind: widget
# Fig. 4 with a slider for the growth rate
interact(
    population_two_scales,
    n=FloatSlider(value=0.02, min=0.01, max=0.025, step=0.005,
                  description="growth rate n", style=WIDE, readout_format=".3f"),
);
```

```python
# kind: website
# @title Website version: Fig. 4 with a precomputed slider for the growth rate
# one picture of Fig. 4 per value of n
slider_figure(
    population_two_scales,
    "n",
    [0.01, 0.015, 0.02, 0.025],     # the values of n
    start=0.02,
    label="growth rate n",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 5: U.S. per capita GDP on a ratio scale

```python
# kind: model
def fitted_line(g, country):
    """The data of Fig. 5, and the constant-growth line that fits them best.

    The line y_t = y_0 (1 + g)^t of equation (2), with the starting level y_0 chosen
    by least squares in logs: ln y_0 is the average of ln y_t - t ln(1 + g)

    Arguments
        g       : the growth rate of the line, g-bar
        country : the country (the U.S. uses the official series)
    Returns
        data : the country's rows, with GDP per person `gdppc` by year
        line : the value of the line in each year of the data
    """
    # Step 1: the official U.S. series, or the country's Maddison data
    data = us if country == "United States" else world[world.country == country]
    years = data.year - data.year.iloc[0]          # years since the first one
    # Step 2: the best-fitting starting level. `np.log(data.gdppc)` takes the log
    # of every value at once, and `.mean()` averages them. On a ratio scale a
    # constant growth line is a straight line in logs, which is why we fit it there
    level = (np.log(data.gdppc) - years * np.log(1 + g)).mean()
    # Step 3: the line, equation (2) from that level
    line = np.exp(level) * (1 + g) ** years
    return data, line
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, per capita GDP on a ratio scale
# tick values that double each time, for the ratio scales of Figs. 5 and 6
DOUBLINGS = [250, 500, 1000, 2000, 4000, 8000, 16000, 32000, 64000, 128000, 256000]


def ratio_scale_chart(g=0.02, country="United States"):
    """GDP per person on a ratio scale, with a constant-growth line at rate g.

    Draws Fig. 5 (inspired by Fig. 3.5 in Jones).

    Arguments
        g       : the growth rate of the dashed line, g-bar
        country : the country
    Returns
        a Plotly figure
    """
    # Step 1: the data and the line (fitted_line)
    data, line = fitted_line(g, country)
    label = "U.S." if country == "United States" else short(country)

    # Step 2: the data in blue, on a ratio scale (`log_y=True`)
    fig = px.line(
        data,
        x="year",
        y="gdppc",
        log_y=True,
        labels={"year": "Year", "gdppc": "GDP per person (2022 dollars, ratio scale)"},
    )
    fig.update_traces(
        line=dict(color=BLUE, width=3),
        name=f"{label} data",
        showlegend=True,
    )
    # Step 3: the dashed green line
    fig.add_trace(
        go.Scatter(
            x=data.year,
            y=line,
            name=f"Constant growth at {100 * g:.2f}%",
            line=dict(color=GREEN, width=3, dash="dash"),
        )
    )

    # Step 4: the vertical range: the textbook's for the U.S.; for another country,
    # from a little below the lowest value to a little above the highest one, in
    # powers of ten (`np.log10`), because the axis is a ratio scale
    low, high = 2500, 140000
    if country != "United States":
        low = min(data.gdppc.min(), line.min()) / 1.3
        high = max(data.gdppc.max(), line.max()) * 1.3
    fig.update_yaxes(tickvals=DOUBLINGS, range=[np.log10(low), np.log10(high)])

    # Step 5: the title reports the growth rate of the line and its doubling time
    fig.update_layout(
        title=(
            f"{label}: dashed line at {100 * g:.2f}% a year, doubling every "
            f"{doubling_time(g):.0f} years"
        )
    )
    return fig
```

```python
# kind: widget
# Fig. 5 with a slider for the growth rate of the line and a menu of countries
interact(
    ratio_scale_chart,
    g=FloatSlider(value=0.02, min=0.01, max=0.025, step=0.0025,
                  description="growth rate of the line g",
                  style=WIDE, readout_format=".4f"),
    country=Dropdown(options=sorted(world.country.unique()), value="United States",
                     description="country", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 5 with a precomputed slider for the line's growth rate
# Step 1: Bolivia's GDP per person (Maddison), for a line in the legend only
BOLIVIA = "Bolivia (Plurinational State of)"
bolivia = world[world.country == BOLIVIA]


def ratio_with_bolivia(g):
    """ratio_scale_chart for the U.S., plus Bolivia's data on the same ratio scale.

    Bolivia's years below 2,500 dollars, before the 1920s, fall under the chart.
    """
    fig = ratio_scale_chart(g)
    fig.add_trace(
        go.Scatter(
            x=bolivia.year,
            y=bolivia.gdppc,
            name="Bolivia data",
            line=dict(color=COLORS[BOLIVIA], width=3),
        )
    )
    return fig


# Step 2: one picture of Fig. 5 per value of g; each keeps its own copy of
# Bolivia's line, in the legend only
fig = slider_figure(
    ratio_with_bolivia,
    "g",
    [0.01, 0.015, 0.0175, 0.02, 0.0225, 0.025],     # the values of g
    start=0.02,
    label="growth rate of the line g",
)
hide_bolivia(fig)
```

```python
# kind: website
# @title Website version: Fig. 5 for other countries, each at its own growth rate
# Step 1: one picture of Fig. 5 per country, with the dashed line at the country's
# average growth rate from its first to its last year, equation (6)
FIG5 = ["United States", "United Kingdom", "Japan", "Republic of Korea", "China",
        "India", "Brazil", "Argentina", "Botswana", "Ghana", "D.R. of the Congo",
        "Venezuela (Bolivarian Republic of)", "Bolivia (Plurinational State of)"]
figures = []
for name in FIG5:
    data = us if name == "United States" else world[world.country == name]
    g = growth_rate(
        data.gdppc.iloc[0],
        data.gdppc.iloc[-1],
        data.year.iloc[-1] - data.year.iloc[0],
    )
    figures.append(ratio_scale_chart(round(g, 4), name))
# Step 2: copy every trace into one figure; only the first country's are visible.
# Bolivia's traces (the last country) are tagged meta="BOL"
fig = go.Figure(layout=figures[0].layout)
for i, f in enumerate(figures):
    for trace in f.data:
        trace.visible = (i == 0)
        if FIG5[i].startswith("Bolivia"):
            trace.meta = "BOL"
        fig.add_trace(trace)
# Step 3: one menu entry per country: its two traces, its title and its axis
buttons = []
for i, f in enumerate(figures):
    visible = [j // 2 == i for j in range(2 * len(figures))]    # two traces per country
    buttons.append(
        dict(
            label=short(FIG5[i]),
            method="update",
            args=[{"visible": visible},
                  {"title": f.layout.title.to_plotly_json(),
                   "yaxis": f.layout.yaxis.to_plotly_json()}],
        )
    )
# Step 4: the menu, above the plot
fig.update_layout(
    updatemenus=[
        dict(
            type="dropdown",
            buttons=buttons,
            x=1,
            y=1.02,
            xanchor="right",
            yanchor="bottom",
        )
    ],
    margin=dict(t=110),
)
fig
```

```python
# kind: model
# Equation (6) with the textbook's numbers, and with our data for three periods
print(f"Textbook numbers, 1870-2022: {growth_rate(4200, 76000, 152):.2%}")
print(f"Our data, 1870-2025:         {growth_rate(gdp[1870], gdp[2025], 155):.2%}")
print(f"Our data, 1870-1929:         {growth_rate(gdp[1870], gdp[1929], 59):.2%}")
print(f"Our data, 1950-2005:         {growth_rate(gdp[1950], gdp[2005], 55):.2%}")
```

```python
# kind: model
# Your turn: try it here

```

## Growth across countries

### Fig. 6: Per capita GDP since 1870

```python
# kind: model
# Load the data of Fig. 6.
# Step 1: the textbook's values, one per decade, from a wide table to a long one
# (as in Fig. 1)
decades = pd.read_csv(DATA_URL + "fig3-6.csv").melt(
    id_vars="year",
    var_name="series",
    value_name="gdppc",
)
decades["country"] = decades.series.map(
    {
        "gdppc_usa": "United States",
        "gdppc_gbr": "United Kingdom",
        "gdppc_jpn": "Japan",
        "gdppc_arg": "Argentina",
        "gdppc_zaf": "South Africa",
        "gdppc_chn": "China",
        "gdppc_ind": "India",
    }
)
# Step 2: every available year, from a wider file
annual = pd.read_csv(DATA_URL + "maddison_panel.csv")
# Step 3: `.pivot(...)` turns the long table into a wide one, with one row per year
# and one column per country; then Japan relative to the U.S., by year
levels = decades.pivot(index="year", columns="country", values="gdppc")
japan = levels["Japan"] / levels["United States"]
annual.tail()
```

```python
# kind: model
def versus_us(name):
    """The first and the last year in which a country and the U.S. both have data.

    In each, the country's GDP per person relative to the U.S.: y / y_US

    Arguments
        name : the country
    Returns
        first, share_first : the first such year, and the country's GDP per person
                             relative to the U.S. in it
        last, share_last   : the same for the last such year
    """
    # Step 1: the two countries side by side, one column each (`.pivot`)
    pair = world[world.country.isin([name, "United States"])].pivot(
        index="year",
        columns="country",
        values="gdppc",
    )
    # Step 2: the ratio; `.dropna()` keeps the years in which both have data
    ratio = (pair[name] / pair["United States"]).dropna()
    return ratio.index[0], ratio.iloc[0], ratio.index[-1], ratio.iloc[-1]


# Japan: its first and its last year, each with its GDP per person relative to the U.S.
versus_us("Japan")
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, per capita GDP since 1870
# the textbook's seven countries, and its years: 1870, 1890, ..., 2022
SEVEN = ["United States", "United Kingdom", "Japan", "Argentina", "South Africa",
         "China", "India"]
BENCHMARKS = sorted(decades.year.unique())


def countries_since_1870(frequency="every decade", countries=tuple(SEVEN)):
    """GDP per person on a ratio scale (2022 dollars), by decade or every year.

    Draws Fig. 6 (inspired by Fig. 3.6 in Jones). The title compares one country with
    the U.S. (versus_us).

    Arguments
        frequency : "every decade" (the textbook's years) or "every year"
        countries : the countries to draw
    Returns
        a Plotly figure
    """
    # Step 1: the rows of the chosen countries; by decade, the textbook's years only
    chosen = world[world.country.isin(countries)]
    if frequency == "every decade":
        chosen = chosen[chosen.year.isin(BENCHMARKS)]

    # Step 2: one line per country, on a ratio scale
    fig = px.line(
        chosen,
        x="year",
        y="gdppc",
        color="country",
        log_y=True,
        color_discrete_map=COLORS,
        # `category_orders` fixes the order of the countries in the legend
        category_orders={"country": list(countries)},
        labels={
            "year": "Year",
            "gdppc": "GDP per person (2022 dollars, ratio scale)",
            "country": "Country",
        },
    )

    # Step 3: the title compares one country with the U.S.: Japan when it is chosen.
    # `list(countries)` makes a list we can change, and `.remove(...)` deletes one
    # entry from it
    others = list(countries)
    if "United States" in others:
        others.remove("United States")
    title = "Choose a country to compare with the United States"
    if others:
        name = "Japan" if "Japan" in others else others[0]
        first, share_first, last, share_last = versus_us(name)
        title = (
            f"{short(name)} went from {share_first:.0%} of U.S. GDP per person in "
            f"{first} to {share_last:.0%} in {last}"
        )

    # Step 4: the textbook's vertical range, or one fixed wider range when a chosen
    # country lies outside it
    low, high = 700, 90000
    if not chosen.empty and (chosen.gdppc.min() < low or chosen.gdppc.max() > high):
        low, high = 250, 300000
    fig.update_yaxes(tickvals=DOUBLINGS, range=[np.log10(low), np.log10(high)])
    fig.update_layout(title=title)
    return fig
```

```python
# kind: widget
# Fig. 6 with buttons for the data and a list of countries
interact(
    countries_since_1870,
    frequency=ToggleButtons(options=["every decade", "every year"],
                            description="data"),
    countries=SelectMultiple(options=sorted(world.country.unique()),
                             value=tuple(SEVEN), rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 6 with every country by decade (region menu and legend)
# Step 1: every country, the textbook's seven first
fig = countries_since_1870(
    countries=tuple(SEVEN) + tuple(sorted(set(world.country) - set(SEVEN)))
)
# Step 2: the title of the textbook view, and the wider vertical range
fig.update_layout(title=countries_since_1870().layout.title.text)
fig.update_yaxes(range=[np.log10(250), np.log10(300000)])
# Step 3: the region menu; the textbook's seven are drawn
country_menu(fig, SEVEN, world.groupby("country").region.first())
```

```python
# kind: model
# Growth spurts and relative incomes. `.pivot(index="year", columns="country",
# values="gdppc")` turns the long table back into a wide one, with one column per
# country, so that `wide.loc[1990, "Japan"]` picks a single number
wide = annual.pivot(index="year", columns="country", values="gdppc")
# Step 1: average annual growth rates, equation (6)
print(
    "Japan, 1950-1990: "
    f"{growth_rate(wide.loc[1950, 'Japan'], wide.loc[1990, 'Japan'], 40):.1%} a year"
)
print(
    "China, 1978-2022: "
    f"{growth_rate(wide.loc[1978, 'China'], wide.loc[2022, 'China'], 44):.1%} a year"
)
print(
    "India, 1990-2019: "
    f"{growth_rate(wide.loc[1990, 'India'], wide.loc[2019, 'India'], 29):.1%} a year"
)
# Step 2: GDP per person relative to the United States
print("Relative to the United States in 2019:")
print((wide.loc[2019] / wide.loc[2019, "United States"]).round(2))
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 7: Levels and growth rates of per capita GDP

```python
# kind: model
# Load the data of Fig. 7, from the Penn World Table; `in_sample` marks the 111
# countries with data since 1960
pwt = pd.read_csv(DATA_URL + "pwt_income.csv")
sample = pwt[pwt.in_sample]
# the poorest countries of 2023: `.sort_values("gdp_pc")` sorts from poorest to
# richest
sample[sample.year == 2023].sort_values("gdp_pc").head()
```

```python
# kind: model
# Drop Venezuela, whose 2023 value is not plausible
sample = sample[sample.country != "Venezuela (Bolivarian Republic of)"]
```

```python
# kind: drawing
# @title Drawing code: Fig. 7, the country names printed on the chart
# the short names printed beside a few dots
SHORT = {
    "United States": "United States",
    "China": "China",
    "India": "India",
    "Republic of Korea": "South Korea",
    "Botswana": "Botswana",
    "Singapore": "Singapore",
    "Japan": "Japan",
    "Brazil": "Brazil",
    "D.R. of the Congo": "DR Congo",
    "Burundi": "Burundi",
    "Ethiopia": "Ethiopia",
}
# where some labels go, so that labels do not overlap (the others: above the dot)
POSITION = {
    "United States": "bottom right",
    "India": "top left",
    "Botswana": "bottom right",
    "Singapore": "middle left",
    "Japan": "bottom left",
    "D.R. of the Congo": "bottom center",
}


def bolivia_ring(x, y):
    """A red ring around Bolivia's dots (Figs. 7 and 8), shown from the legend."""
    return go.Scatter(
        x=x,
        y=y,
        name="Bolivia",
        mode="markers",
        marker=dict(symbol="circle-open", size=18, color="#d52b1e", line_width=3),
    )
```

```python
# kind: model
# Step 1: GDP per person in 2023, and relative to the United States
end = sample[sample.year == 2023][["iso3", "country", "gdp_pc"]]
end["level_2023"] = end.gdp_pc / end[end.country == "United States"].gdp_pc.iloc[0]
# Step 2: one table per starting year. `merge` joins two tables on a common
# column, like matching rows by ID in a spreadsheet; the suffixes name the two
# GDP columns
tables = []
for start in [1960, 1970, 1980, 1990, 2000, 2010]:
    first = sample[sample.year == start][["iso3", "gdp_pc"]]
    table = end.merge(first, on="iso3", suffixes=("_2023", "_start"))
    # average annual growth to 2023, equation (6), in percent
    table["growth"] = 100 * growth_rate(
        table.gdp_pc_start, table.gdp_pc_2023, 2023 - start
    )
    table["start_year"] = start
    tables.append(table)
# Step 3: `pd.concat(tables)` stacks the tables of the list into one long table
growth = pd.concat(tables)
# Step 4: the labels on the chart. `.map(SHORT)` looks each country up in SHORT;
# the others get `NaN`, which `.fillna("")` replaces with an empty text
growth["label"] = growth.country.map(SHORT).fillna("")
growth["position"] = growth.country.map(POSITION).fillna("top center")
growth.head()
```

```python
# kind: drawing
# @title Drawing code: Fig. 7, levels and growth rates of per capita GDP
# tick values of the ratio scale, written as fractions (also in Fig. 8)
FRACTIONS = [1 / 128, 1 / 64, 1 / 32, 1 / 16, 1 / 8, 1 / 4, 1 / 2, 1, 2]
FRACTION_NAMES = ["1/128", "1/64", "1/32", "1/16", "1/8", "1/4", "1/2", "1", "2"]
# Step 1: one dot per country, one picture per starting year
fig = px.scatter(
    growth,
    x="level_2023",
    y="growth",
    text="label",                       # the short name, for a few countries
    hover_name="country",
    # `animation_frame` adds a play button and a slider for the starting year
    animation_frame="start_year",
    log_x=True,                         # `log_x=True`: a ratio scale for the x-axis
    range_x=[1 / 100, 2.2],
    range_y=[-4, 9],
    color_discrete_sequence=[GREEN],    # set here to last in every frame
    labels={
        "level_2023": "Per capita GDP in 2023 (ratio scale, U.S. = 1)",
        "growth": "Average annual growth to 2023 (percent)",
        "start_year": "Starting year",
    },
    title=(
        f"Average growth to 2023 ranges from {growth.growth.min():.0f} to "
        f"{growth.growth.max():+.0f} percent a year across countries"
    ),
)
# Step 2: the dots and their labels; each country gets its own label position,
# taken from the first frame (1960)
fig.update_traces(
    marker=dict(size=9),
    textfont_size=10,
    textposition=growth[growth.start_year == 1960].position,
)
# Step 3: `ticktext` writes the tick values as fractions
fig.update_xaxes(tickvals=FRACTIONS, ticktext=FRACTION_NAMES)
# Step 4: a red ring around Bolivia's dot, in the legend only. Each picture of
# the animation (`fig.frames`) gets the ring of its starting year
ring = growth[growth.country == "Bolivia (Plurinational State of)"]
first = ring[ring.start_year == 1960]
fig.add_trace(bolivia_ring(first.level_2023, first.growth))
for frame in fig.frames:
    one = ring[ring.start_year == int(frame.name)]
    frame.data = list(frame.data) + [go.Scatter(x=one.level_2023, y=one.growth)]
# the legend, to click Bolivia's ring: inside the empty bottom-right corner and
# transparent, so that the plot keeps its size
fig.update_layout(showlegend=True, legend_bgcolor="rgba(0,0,0,0)")
fig.update_layout(legend=dict(x=0.99, xanchor="right", y=0.02, yanchor="bottom"))
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# Compounding: Singapore's growth since 1960, and two countries that got poorer
from_1960 = growth[growth.start_year == 1960].set_index("country")
g_sgp = from_1960.growth["Singapore"] / 100
print(
    f"Singapore grew {g_sgp:.1%} a year: "
    f"it doubles every {doubling_time(g_sgp):.0f} years"
)
# equation (2): 63 years of growth multiply income by (1 + g)^63
print(f"Over 63 years its income rose by a factor of {(1 + g_sgp) ** 63:.0f}")
print(
    f"Madagascar: {from_1960.growth['Madagascar']:.1f}% a year; "
    f"Nicaragua: {from_1960.growth['Nicaragua']:.1f}% a year"
)
```

```python
# kind: model
# Your turn: try it here

```

## Counting people, not countries

### Fig. 8: The world's population by per capita GDP

```python
# kind: model
def cumulative_shares(year):
    """The countries sorted from poorest to richest, with cumulative population shares.

    share = 100 (population of this country and all poorer ones) / world population

    Arguments
        year : the year
    Returns
        the rows of `sample` for that year, from poorest to richest, with a new
        column `share` (percent of world population)
    """
    # Step 1: sort from poorest to richest. `.copy()` makes a separate table, so that
    # adding a column does not touch `sample`
    table = sample[sample.year == year].sort_values("y_rel_us_2019").copy()
    # Step 2: `.cumsum()` gives running totals: the first value, then the sum of the
    # first two, and so on. Dividing by the total turns them into percentages
    table["share"] = 100 * table.pop_millions.cumsum() / table.pop_millions.sum()
    return table


def share_below(year):
    """The share of world population below the dashed line of Fig. 8.

    share = population of the countries below 5% of the 2019 U.S. level / world
    population

    Arguments
        year : the year
    Returns
        the share (0.69 for 69 percent)
    """
    below = cumulative_shares(year)
    # the population of the countries below 5% of the 2019 U.S. level
    poor = below[below.y_rel_us_2019 < 0.05].pop_millions.sum()
    return poor / below.pop_millions.sum()
```

```python
# kind: drawing
# @title Drawing code: Fig. 8, the world's population by per capita GDP
def population_distribution(year=2019):
    """The cumulative share of world population by GDP per person, `year` and 1960.

    Draws Fig. 8 (inspired by Fig. 3.8 in Jones): GDP per person relative to the
    U.S. level in 2019, with a dashed line at 5 percent of it.

    Arguments
        year : the year drawn next to 1960
    Returns
        a Plotly figure
    """
    # Step 1: the two years in one long table, and the share below the dashed line
    # (cumulative_shares, share_below)
    both = pd.concat([cumulative_shares(1960), cumulative_shares(year)])
    poor = share_below(year)

    # Step 2: one line per year; `line_shape="hv"` draws it as steps, one per country
    fig = px.line(
        both,
        x="y_rel_us_2019",
        y="share",
        color="year",
        line_shape="hv",
        hover_name="country",
        log_x=True,
        range_x=[1 / 200, 2],
        range_y=[0, 102],
        color_discrete_sequence=[GREEN, BLUE],
        labels={
            "y_rel_us_2019": "Per capita GDP (U.S. = 1 in 2019, ratio scale)",
            "share": "Share of world population (percent)",
            "year": "Year",
        },
    )
    # Step 3: `add_vline` draws the dashed vertical line at 5% of the U.S. level
    fig.add_vline(x=0.05, line_dash="dash", line_color=GRAY)
    # Step 4: red rings on Bolivia's two steps, in the legend only
    ring = both[both.country == "Bolivia (Plurinational State of)"]
    fig.add_trace(bolivia_ring(ring.y_rel_us_2019, ring.share))
    hide_bolivia(fig)
    fig.update_xaxes(tickvals=FRACTIONS, ticktext=FRACTION_NAMES)
    fig.update_layout(
        title=(
            f"{year}: {poor:.0%} of people live below 5% of the 2019 U.S. level "
            "(dashed line)"
        )
    )
    return fig
```

```python
# kind: widget
# Fig. 8 with a menu of years
interact(
    population_distribution,
    year=Dropdown(options=[1970, 1980, 1990, 2000, 2010, 2019, 2023], value=2019,
                  description="year", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 8 with a precomputed slider for the year
# one picture of Fig. 8 per year; each keeps its own Bolivia ring, in the legend
# only
fig = slider_figure(
    population_distribution,
    "year",
    [1970, 1980, 1990, 2000, 2010, 2019, 2023],     # the years
    start=2019,
    label="year",
)
hide_bolivia(fig)
```

```python
# kind: model
# Fewer people in poverty: the share and the number of people below the dashed
# line, in 1960 and in 2019
shares_1960, shares_2019 = cumulative_shares(1960), cumulative_shares(2019)
poor_1960 = (
    shares_1960[shares_1960.y_rel_us_2019 < 0.05].pop_millions.sum()
    / shares_1960.pop_millions.sum()
)
poor_2019 = shares_2019[shares_2019.y_rel_us_2019 < 0.05].pop_millions.sum()
total_2019 = shares_2019.pop_millions.sum()
print(f"Share below the line: 1960 {poor_1960:.1%}, 2019 {poor_2019 / total_2019:.1%}")
print(f"People below the line in 2019:              {poor_2019 / 1000:.2f} billion")
# what if the 1960 share still held, with the 2019 population
print(
    "... if the 1960 distribution had not changed: "
    f"{poor_1960 * total_2019 / 1000:.2f} billion"
)
```

```python
# kind: model
# Your turn: try it here

```

## Rules for growth rates

### Fig. 9: U.S. population, GDP and per capita GDP

```python
# kind: model
# Load the data of Fig. 9: the official U.S. series, with the years as row labels
usa = pd.read_csv(DATA_URL + "fig3-9.csv").set_index("year")


def country_table(country):
    """Population, GDP per person and total GDP by year, as in `usa`.

    Total GDP is GDP per person times population: Y = y L

    Arguments
        country : the country (the U.S. uses the official series)
    Returns
        a table by year: population (thousands), GDP per person and total GDP
        (billions of 2022 dollars)
    """
    if country == "United States":
        return usa                              # the official series of the textbook
    # Step 1: the country's Maddison data. `.astype(float)` turns whole numbers with
    # gaps into ordinary numbers
    one = world[world.country == country].set_index("year")
    table = pd.DataFrame(
        {
            "population_thousands": one.pop_thousands.astype(float),
            "gdppc": one.gdppc,
        }
    )
    # Step 2: total GDP in billions: y times L (in thousands), divided by a million
    table["gdp_billions"] = table.gdppc * table.population_thousands / 1e6
    return table.dropna()
```

```python
# kind: model
def growth_rules(period, country):
    """The three series of Fig. 9 relative to the first year, and their growth rates.

    Equation (6) for each series. Rule (7): g_Y = g_y + g_L, approximately

    Arguments
        period  : (first year, last year)
        country : the country
    Returns
        start, end : the first and the last year with data
        chosen     : the three series, each divided by its first-year value
                     (None when the period has no data)
        rates      : the average annual growth rate of each series, in percent
    """
    table = country_table(country)
    # Step 1: `start, end = period` unpacks the pair of years into two variables
    start, end = period
    if end == start:                    # both handles on one year: use one year
        end = min(start + 1, 2025)
        start = end - 1
    chosen = table.loc[start:end]
    if len(chosen) < 2:
        return start, end, None, None   # no data in the period
    # Step 2: the first and the last year with data
    start, end = chosen.index[0], chosen.index[-1]
    # Step 3: the growth rates, equation (6), in percent; + 0.0 avoids "-0.00"
    rates = (
        100 * growth_rate(chosen.iloc[0], chosen.iloc[-1], end - start)
    ).round(2) + 0.0
    # Step 4: dividing the table by its first row divides every column by its own
    # first value, so all three series start at 1
    chosen = (chosen / chosen.iloc[0]).reset_index().rename(
        columns={
            "gdp_billions": "Total GDP",
            "gdppc": "Per capita GDP",
            "population_thousands": "Population",
        }
    )
    return start, end, chosen, rates
```

```python
# kind: drawing
# @title Drawing code: Fig. 9, population, GDP and per capita GDP
def growth_rules_chart(period=(1870, 2025), country="United States"):
    """Total GDP, GDP per person and population, each relative to its first year.

    Draws Fig. 9 (inspired by Fig. 3.9 in Jones), on a ratio scale.

    Arguments
        period  : (first year, last year)
        country : the country
    Returns
        a Plotly figure
    """
    # Step 1: the series and their growth rates (growth_rules)
    start, end, chosen, rates = growth_rules(period, country)
    if chosen is None:                          # no data in the period
        return go.Figure().update_layout(
            title=f"No data for {short(country)} in {start}–{end}"
        )

    # Step 2: one line per series, on a ratio scale
    fig = px.line(
        chosen,
        x="year",
        y=["Total GDP", "Per capita GDP", "Population"],
        log_y=True,
        color_discrete_sequence=["#e0a33b", GREEN, BLUE],
        labels={
            "year": "Year",
            "value": "Relative to the first year (ratio scale)",
            "variable": "Series",
        },
    )
    fig.update_yaxes(tickvals=[0.2, 0.5, 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000])
    # a little room on the left: no label in the bottom-left corner
    fig.update_xaxes(range=[start - (end - start) / 20, end])

    # Step 3: the title: GDP growth is about per capita growth plus population growth
    label = "" if country == "United States" else f"{short(country)}, "
    sign = "+" if rates.population_thousands >= 0 else "−"
    fig.update_layout(
        title=(
            f"{label}{start}–{end}: GDP {rates.gdp_billions:.2f}% ≈ per capita "
            f"{rates.gdppc:.2f}% {sign} population "
            f"{abs(rates.population_thousands):.2f}% a year"
        )
    )
    return fig
```

```python
# kind: widget
# Fig. 9 with a slider for the period and a menu of countries. An
# `IntRangeSlider` has two handles, so it chooses a whole period at once
interact(
    growth_rules_chart,
    period=IntRangeSlider(value=(1870, 2025), min=1870, max=2025, step=1,
                          description="period", style=WIDE),
    country=Dropdown(options=sorted(world.country.unique()), value="United States",
                     description="country", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 9 with a precomputed slider for the starting year
# Step 1: Fig. 9 per period, plus Bolivia's three series relative to its first year
PERIODS = [(1870, 2025), (1900, 2025), (1929, 2025), (1950, 2025), (1980, 2025),
           (2000, 2025)]


def rules_with_bolivia(period):
    """growth_rules_chart for the U.S., plus Bolivia's three series."""
    fig = growth_rules_chart(period)
    start, end, chosen, rates = growth_rules(period, "Bolivia (Plurinational State of)")
    colors = {"Total GDP": "#e0a33b", "Per capita GDP": GREEN, "Population": BLUE}
    # one short legend entry, "Bolivia", for its three lines; the hover names each
    for series, color in colors.items():
        label = f"Bolivia: {series[0].lower() + series[1:]} ({start} = 1)"
        fig.add_trace(
            go.Scatter(
                x=chosen.year,
                y=chosen[series],
                name="Bolivia",
                legendgroup="Bolivia",
                showlegend=(series == "Total GDP"),
                hovertemplate=label + "<br>%{x}: %{y:.2f}<extra></extra>",
                line=dict(color=color, dash="dot"),
            )
        )
    return fig


fig = slider_figure(
    rules_with_bolivia,
    "period",
    PERIODS,
    start=(1870, 2025),
    label="period",
)
hide_bolivia(fig)                  # each period keeps its own copy of Bolivia's lines
# Step 2: each period keeps its own horizontal range
for step, (start, end) in zip(fig.layout.sliders[0].steps, PERIODS):
    step.args = [
        step.args[0],
        {**step.args[1], "xaxis.range": [start - (end - start) / 20, end]},
    ]
fig
```

```python
# kind: website
# @title Website version: Fig. 9 for other countries since 1950
def since_1950(country):
    """Fig. 9 for one country, 1950-2022.

    The Maddison Project's data; the official data for the U.S.

    Arguments
        country : the country
    Returns
        a Plotly figure
    """
    return growth_rules_chart((1950, 2022), country)


# one picture per country, with a slider that shows one at a time
fig = slider_figure(
    since_1950,
    "country",
    ["United States", "United Kingdom", "Japan", "China", "India",
     "Brazil", "Niger", "Republic of Korea", "Bolivia (Plurinational State of)"],
    start="United States",
    label="country",
)
# room for every country of the slider
fig.update_yaxes(range=[np.log10(0.5), np.log10(150)])
# tag Bolivia's lines, the last ones; the slider draws them on its last step
for trace in fig.data[-len(since_1950("Bolivia (Plurinational State of)").data):]:
    trace.meta = "BOL"
# the slider writes Bolivia's short name
fig.layout.sliders[0].steps[-1].label = "Bolivia"
fig
```

```python
# kind: model
# Table 3.1: each rule against the exact one-year growth of z
gx, gy = 0.10, 0.03
x0, y0 = 1.0, 1.0
# the values one year later
x1, y1 = x0 * (1 + gx), y0 * (1 + gy)
# one row per case: the case, the rule (equations 7 to 9), the exact growth
rows = [
    ["z = x × y", gx + gy, (x1 * y1) / (x0 * y0) - 1],
    ["z = x / y", gx - gy, (x1 / y1) / (x0 / y0) - 1],
    ["z = y / x", gy - gx, (y1 / x1) / (y0 / x0) - 1],
    ["z = x²", 2 * gx, x1 ** 2 / x0 ** 2 - 1],
    ["z = y^(1/2)", 0.5 * gy, y1 ** 0.5 / y0 ** 0.5 - 1],
    ["z = x^(1/2) y^(-1/4)", 0.5 * gx - 0.25 * gy, (x1 ** 0.5 * y1 ** -0.25) - 1],
]
pd.DataFrame(rows, columns=["Case", "Rule", "Exact one-year growth"]).round(4)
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
r0 = 0.1328                                    # India relative to the U.S. in 2022 (Maddison)
for g_india in [1.078 / 1.0105 - 1, 0.0483]:
    years = np.log(0.5 / r0) / (np.log(1 + g_india) - np.log(1 + 0.0111))
    print(f"India growing {100 * g_india:.2f}% a year: half the U.S. level after {years:.1f} years, around {2022 + years:.0f}")
```

### Data-based problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
maddison = pd.read_csv(DATA_URL + "maddison_world.csv")
for year in [1870, 2022]:
    one_year = maddison[maddison.year == year]
    richest = one_year.loc[one_year.gdppc.idxmax()]
    poorest = one_year.loc[one_year.gdppc.idxmin()]
    print(f"{year}: {len(one_year)} countries; {richest.country} {richest.gdppc:,} / "
          f"{poorest.country} {poorest.gdppc:,} = {richest.gdppc / poorest.gdppc:.1f}")
in_1870 = maddison[maddison.year == 1870].country
same = maddison[(maddison.year == 2022) & maddison.country.isin(in_1870)]
print(f"2022, the same {len(same)} countries: {same.gdppc.max() / same.gdppc.min():.1f}")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
us_gdp = pd.read_csv(DATA_URL + "fig3-2.csv").set_index("year").gdppc
yearly = us_gdp.pct_change().dropna()                 # the growth rate of each year, from 1871
print((100 * yearly.sort_values().head(5)).round(1))
for first, last in [(1870, 2025), (1870, 1949), (1950, 2025)]:
    rates = yearly.loc[first + 1:last]
    plain = 100 * rates.mean()
    eq6 = 100 * growth_rate(us_gdp[first], us_gdp[last], last - first)
    print(f"{first}-{last}: plain average {plain:.2f}%, equation (6) {eq6:.2f}%, "
          f"standard deviation {100 * rates.std():.1f}%")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
maddison = pd.read_csv(DATA_URL + "maddison_world.csv")
four_names = ["Argentina", "Australia", "Canada", "United States"]
four = maddison[maddison.country.isin(four_names)].pivot(index="year", columns="country", values="gdppc")
for year in [1913, 2022]:
    print(year, (four.loc[year] / four.loc[year, "United States"]).round(2).to_dict())
for name in four_names:
    print(f"{name}: {growth_rate(four.loc[1913, name], four.loc[2022, name], 109):.2%} a year")
g_aus = growth_rate(four.loc[1913, "Australia"], four.loc[2022, "Australia"], 109)
what_if = constant_growth(four.loc[1913, "Argentina"], g_aus, 109)
print(f"Argentina at Australia's rate: {what_if:,.0f} dollars, {what_if / four.loc[2022, 'Argentina']:.1f} times its actual level")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
panel = pd.read_csv(DATA_URL + "pwt_income.csv")
panel = panel[panel.in_sample & (panel.country != "Venezuela (Bolivarian Republic of)")]
last_year = panel[panel.year == 2023][["iso3", "gdp_pc"]]
for start_year in [1960, 2000]:
    pair = panel[panel.year == start_year][["iso3", "country", "gdp_pc"]].merge(last_year, on="iso3",
                                                                                suffixes=("_start", "_2023"))
    pair["growth"] = 100 * growth_rate(pair.gdp_pc_start, pair.gdp_pc_2023, 2023 - start_year)
    usa_row = pair[pair.country == "United States"].iloc[0]
    pair["log_start"] = np.log(pair.gdp_pc_start / usa_row.gdp_pc_start)
    pair["log_2023"] = np.log(pair.gdp_pc_2023 / usa_row.gdp_pc_2023)
    print(f"{start_year}-2023, {len(pair)} countries: correlation with the start level "
          f"{pair.growth.corr(pair.log_start):.2f}, with the 2023 level {pair.growth.corr(pair.log_2023):.2f}; "
          f"{(pair.growth > usa_row.growth).sum()} grew faster than the U.S. ({usa_row.growth:.2f}%)")
```

### Modeling problems

```python
# kind: widget
def world_doubling(n=0.015):
    """Fig. 3.4 with a finer slider: the doubling time of equation (4) for the growth rate n."""
    fig = population_two_scales(n)
    fig.update_layout(title=f"n = {100 * n:.2f}%: doubles every {doubling_time(n):.1f} years "
                            f"(Rule of 70: {70 / (100 * n):.1f})")
    return fig


interact(world_doubling,
         n=FloatSlider(value=0.015, min=0.003, max=0.025, step=0.0005, description="growth rate n", style=WIDE,
                       readout_format=".4f"));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
paths = [("7 to 8 billion", 7, 8, 12), ("8 to 9 billion", 8, 9, 15), ("8 to 10.3 billion", 8, 10.3, 63)]
for name, low, high, years in paths:
    n_path = growth_rate(low, high, years)
    print(f"{name}: n = {100 * n_path:.2f}% a year, doubling time {doubling_time(n_path):.1f} years "
          f"(Rule of 70: {70 / (100 * n_path):.1f})")
print(f"8 billion at the 7-to-8 rate for 63 years: {constant_growth(8, growth_rate(7, 8, 12), 63):.1f} billion")
```

```python
# kind: widget
interact(growth_rules_chart,
         period=IntRangeSlider(value=(1990, 2022), min=1950, max=2022, step=1, description="period", style=WIDE),
         country=Dropdown(options=["Bangladesh", "Ethiopia", "Niger", "Nigeria", "Pakistan"], value="Niger",
                          description="country", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for country_name in ["Niger", "Bangladesh"]:
    print(growth_rules_chart((1990, 2022), country_name).layout.title.text)
gY, gL_niger, gL_bangladesh, gy_niger = 0.0410, 0.0364, 0.0141, 0.0045
gy_rule = gY - gL_bangladesh                            # (b): ratio rule, GDP growth unchanged
gy_eq10 = gy_niger + (gL_niger - gL_bangladesh) / 3     # (c): equation (10), g_A and g_K unchanged
for name, rate in [("actual", gy_niger), ("(b) ratio rule", gy_rule), ("(c) equation (10)", gy_eq10)]:
    print(f"{name}: GDP per person grows {100 * rate:.2f}% a year and doubles in {doubling_time(rate):.0f} years")
```

```python
# kind: widget
interact(population_distribution,
         year=Dropdown(options=[1990, 2000, 2010, 2015, 2019, 2023], value=1990, description="year", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
poor_share = {}
for year in [1990, 2010, 2015, 2019, 2023]:
    shares_year = cumulative_shares(year)
    below = shares_year[shares_year.y_rel_us_2019 < 0.05]
    poor_share[year] = below.pop_millions.sum() / shares_year.pop_millions.sum()
    print(f"{year}: {poor_share[year]:.1%} of people below the line")
for first, last in [(1990, 2019), (2010, 2023)]:
    g_share = growth_rate(poor_share[first], poor_share[last], last - first)
    to_3 = np.log(0.03 / poor_share[last]) / np.log(1 + g_share)
    print(f"{first}-{last}: {100 * g_share:.2f}% a year, halves in {np.log(0.5) / np.log(1 + g_share):.1f} years, "
          f"3% in {last + to_3:.0f}, {constant_growth(poor_share[last], g_share, 2030 - last):.1%} in 2030")
print(below.sort_values("pop_millions").tail(5)[["country", "pop_millions", "y_rel_us_2019"]])
```
