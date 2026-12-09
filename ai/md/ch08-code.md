# Code: 8. Inflation

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch08-inflation.html

## Learning goals

## Model overview

### Measuring inflation

### The quantity theory of money

### Real and nominal interest rates: the Fisher equation

### Who gains and who loses from inflation

### Seigniorage and the fiscal causes of high inflation

## Model in code

### Setup

```python
# kind: folded
# @title Setup: libraries, chart colors and the data location
# Text after a "#" is a comment: Python ignores it, it is there for human readers.

# Step 1: load the libraries. `import` loads a library, a toolbox written by
# other people, and `as pd` gives it a short nickname, so the code stays short.
import numpy as np                    # numbers and arrays
import pandas as pd                   # data tables
import plotly.express as px           # quick charts from data tables
import plotly.graph_objects as go     # charts built piece by piece
import plotly.io as pio               # settings shared by every chart
# sliders, buttons and lists for the interactive figures
from ipywidgets import interact, FloatSlider, ToggleButtons, Dropdown, SelectMultiple

# Step 2: one light blue/green look for every chart
BLUE, TEAL, GREEN, GRAY = "#16528c", "#008070", "#7fb23a", "#8a96a3"
ORANGE = "#e0a33b"                    # a fourth color for the country comparisons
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
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch08/"
```

```python
# kind: folded
# @title Helper for the website versions (run this cell; you do not need to read it)
def slider_figure(make_figure, name, values, start, label=None):
    """Join precomputed versions of a figure with one slider (the website cannot run Python).

    Arguments
        make_figure : the function that draws the figure
        name        : the argument the slider moves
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
    """Tag Bolivia's lines (meta="BOL") and hide them until clicked in the legend."""
    for trace in fig.data:
        if (trace.name or "").startswith("Bolivia"):
            trace.meta = "BOL"
            trace.visible = "legendonly"
    return fig


def tag_bolivia(fig):
    """Tag Bolivia's lines (meta="BOL") and keep their visibility as it is."""
    for trace in fig.data:
        if (trace.name or "").startswith("Bolivia"):
            trace.meta = "BOL"
    return fig
```

```python
# kind: folded
# @title Helpers for the website's country legends (run this cell; you do not need to read it)
def legend_only(fig, keep):
    """Start every trace not named in `keep` hidden, but in the legend: one click shows it.

    Slider steps keep the choice, so a slider never switches on all countries at once.

    Arguments
        fig  : a Plotly figure with one trace per country (and perhaps a slider)
        keep : the names of the traces drawn at the start
    Returns
        the same figure, with the visibility set in the figure and in every slider step
    """
    # Step 1: hide every trace that is not kept, but leave it in the legend
    names = [t.name for t in fig.data]
    for t in fig.data:
        if t.visible is not False and t.name not in keep:
            t.visible = "legendonly"
    # Step 2: make every slider step keep the same choice
    for slider in fig.layout.sliders:
        steps = []
        for step in slider.steps:
            # a trace the step hides stays hidden; one it shows is drawn only if kept
            shown = []
            for name, v in zip(names, step.args[0]["visible"]):
                shown.append(v if (v is False or name in keep) else "legendonly")
            steps.append(dict(method=step.method, label=step.label, args=[{"visible": shown}, step.args[1]]))
        # replace the old steps by the new ones
        slider.steps = steps
    return fig


def scale_buttons(fig, ratio_ticks, start="linear"):
    """Add buttons that switch the vertical axis between a linear and a ratio scale.

    The axis then fits whatever countries are shown.

    Arguments
        fig         : the figure to add the buttons to
        ratio_ticks : the tick values of the ratio (log) scale
        start       : the scale shown first, "linear" or "ratio"
    Returns
        the same figure, with the two buttons
    """
    # Step 1: the two buttons; each sets the axis type and refits the axis
    linear = dict(label="linear scale", method="relayout",
                  args=[{"yaxis.type": "linear", "yaxis.autorange": True, "yaxis.tickvals": None}])
    ratio = dict(label="ratio scale", method="relayout",
                 args=[{"yaxis.type": "log", "yaxis.autorange": True, "yaxis.tickvals": ratio_ticks}])
    # Step 2: the starting scale comes first, then the buttons go in the top left corner
    buttons = [linear, ratio] if start == "linear" else [ratio, linear]
    fig.update_layout(updatemenus=[dict(type="buttons", direction="right", x=0.01, y=0.98, xanchor="left",
                                        yanchor="top", buttons=buttons)])
    fig.update_yaxes(autorange=True)
    return fig
```

### The model as functions

```python
# kind: model
# `def` creates a function. Its inputs are the arguments in parentheses.
# The text in triple quotes describes the function.
def price_level(M, V, Y):
    """The price level that solves the quantity equation M V = P Y.

    Equation (4):  P* = M V / Y

    Arguments
        M : the money supply, M-bar
        V : the velocity of money, V-bar
        Y : real GDP, Y-bar
    Returns
        the price level, P*
    """
    # `return` gives back the result: the quantity equation solved for P
    return M * V / Y


# `g_V=0.0` gives g_V a default value, used whenever we do not pass one:
# velocity is constant unless we say otherwise
def qt_inflation(g_M, g_Y, g_V=0.0):
    """Inflation from the quantity theory, in growth rates (percent).

    Equations (5) and (6):  pi* = g_M + g_V - g_Y, and pi* = g_M - g_Y when g_V = 0

    Arguments
        g_M : the growth rate of money, g-bar_M (percent)
        g_Y : the growth rate of real GDP, g-bar_Y (percent)
        g_V : the growth rate of velocity (percent; 0 when velocity is constant)
    Returns
        the inflation rate, pi* (percent)
    """
    # money growth beyond the growth of the goods it buys becomes inflation
    return g_M + g_V - g_Y
```

```python
# kind: model
def nominal_rate(R, pi):
    """The nominal interest rate, from the Fisher equation (percent).

    Equation (7):  i = R + pi

    Arguments
        R  : the real interest rate (percent)
        pi : the inflation rate (percent)
    Returns
        the nominal interest rate, i (percent)
    """
    # lenders ask for the real return plus compensation for inflation
    return R + pi


def real_rate(i, pi):
    """The real interest rate, from the Fisher equation (percent).

    Equation (8):  R = i - pi

    Arguments
        i  : the nominal interest rate (percent)
        pi : the inflation rate (percent)
    Returns
        the real interest rate, R (percent)
    """
    # the nominal return minus what inflation takes away
    return i - pi
```

```python
# kind: model
def simulate_prices(g_M=5.0, g_Y=3.0, V=2.0, years=5):
    """Money, real GDP and the price level year by year, with constant growth rates.

    Equation (4) in every year:  P_t = M_t V / Y_t, and inflation is the growth rate of P_t

    Arguments
        g_M   : the growth rate of money, g-bar_M (percent)
        g_Y   : the growth rate of real GDP, g-bar_Y (percent)
        V     : the velocity of money, V-bar
        years : the number of years after the starting year
    Returns
        a table with the columns year, M, Y, P and inflation (percent)
    """
    # Step 1: Islandia's starting year
    M, Y = 100.0, 200.0
    # Step 2: one row per year. `rows.append([...])` adds one row to the list,
    # then money and real GDP grow for the next year
    rows = []
    for t in range(years + 1):
        rows.append([t, M, Y, price_level(M, V, Y)])
        M = M * (1 + g_M / 100)
        Y = Y * (1 + g_Y / 100)
    # Step 3: `pd.DataFrame(rows, columns=[...])` turns the list into a table;
    # `.pct_change()` is the change from the previous row, as a fraction
    path = pd.DataFrame(rows, columns=["year", "M", "Y", "P"])
    path["inflation"] = 100 * path.P.pct_change()
    return path
```

### Checking the key results

```python
# kind: model
# Step 1: 35 years of 2% inflation. `range(35)` counts 0, 1, ..., 34, so the `for`
# loop runs its indented line 35 times; `P = P * 1.02` replaces the old P by the new
P = 100.0
for year in range(35):
    P = P * 1.02                                  # one more year of 2% inflation
# Step 2: the price level and the rule of 70. An f-string, f"... {P:.1f}", puts
# a value into the text; ":.1f" means "one decimal"
print(f"Price level after 35 years at 2%: {P:.1f}  (rule of 70: doubling in 70 / 2 = {70 / 2:.0f} years)")
# Step 3: average inflation from the two ends, exactly and with logs
# (`np.log` is the natural logarithm)
print(f"Average inflation from the two ends: {100 * ((P / 100) ** (1 / 35) - 1):.3f}%")
print(f"Log shortcut, (ln P_T - ln P_0) / T:  {100 * (np.log(P) - np.log(100)) / 35:.3f}%")
# Step 4: equation (2), a price and a fixed pension in the dollars of another year
print(f"A 50-dollar item at P = 100 costs {50 * 200 / 100:.0f} dollars at P = 200   (equation 2)")
print(f"A fixed pension of 1,000 dollars buys what {1000 * 100 / P:.0f} dollars bought 35 years earlier")
```

```python
# kind: model
# Step 1: the baseline price level, and with money doubled (equation 4)
P_base = price_level(M=100, V=2, Y=200)
print(f"Baseline: P* = {P_base:.2f};  money doubled to 200: P* = {price_level(200, 2, 200):.2f}")
# Step 2: P* with one parameter 1% higher, relative to the baseline
change_M = price_level(100 * 1.01, 2, 200) / P_base - 1
change_V = price_level(100, 2 * 1.01, 200) / P_base - 1
change_Y = price_level(100, 2, 200 * 1.01) / P_base - 1
# ":+.3f" also shows the sign
print(f"1% more money:    P* changes by {100 * change_M:+.3f}%")
print(f"1% more velocity: P* changes by {100 * change_V:+.3f}%")
print(f"1% more real GDP: P* changes by {100 * change_Y:+.3f}%")
# Step 3: neutrality: doubling money doubles the wage and the price of bread
wage, bread = 30.0, 3.0                           # dollars per hour, dollars per loaf
print(f"Real wage before: {wage / bread:.0f} loaves an hour;  after doubling: {2 * wage / (2 * bread):.0f} loaves an hour")
```

```python
# kind: model
# five years of 5% money growth and 3% real GDP growth, rounded to three decimals
simulate_prices().round(3)
```

```python
# kind: model
# Step 1: for each rate of money growth, the inflation of the last simulated year
# (`.iloc[-1]` picks the last row), the exact rate and the shortcut of equation (6)
for g_M in (5, 6, 100):
    simulated = simulate_prices(g_M=g_M).inflation.iloc[-1]
    exact = 100 * ((1 + g_M / 100) / 1.03 - 1)
    print(f"Money growth {g_M:3d}%: simulated {simulated:7.3f}%, exact {exact:7.3f}%, equation (6) {qt_inflation(g_M, 3):5.1f}%")
# Step 2: equation (5), with velocity falling 1% a year
print(f"Velocity falling 1% a year, equation (5): inflation {qt_inflation(5, 3, g_V=-1):.1f}%")
```

```python
# kind: model
# Step 1: one saved dollar's return in goods, exactly
goods_today = 100 / 1.00                          # 100 dollars at P = 1
goods_next_year = 100 * 1.04 / 1.02               # 104 dollars at P = 1.02
print(f"Exact real return on a 4% deposit with 2% inflation: {100 * (goods_next_year / goods_today - 1):.2f}%")
# Step 2: equation (7) against the exact (1 + R)(1 + pi) - 1
print(f"Equation (7), R = 2%, pi = 2%: i = {nominal_rate(2, 2):.1f}%;  exact (1+R)(1+pi) - 1 = {100 * (1.02 * 1.02 - 1):.2f}%")
# Step 3: equation (8) at low and at very high inflation. The loop walks through
# pairs: first i = 4 and pi = 2, then i = 14 and pi = 72
for i, pi in ((4, 2), (14, 72)):
    exact = 100 * ((1 + i / 100) / (1 + pi / 100) - 1)
    print(f"i = {i}%, pi = {pi}%: R = {real_rate(i, pi):+.2f}% by equation (8), {exact:+.2f}% exact")
# Step 4: the long run, equation (7) with the inflation of equation (6)
print(f"Long run, R = 2%: i* = {nominal_rate(2, qt_inflation(5, 3)):.0f}% with 5% money growth, "
      f"{nominal_rate(2, qt_inflation(6, 3)):.0f}% with 6%")
```

```python
# kind: model
# Step 1: a surprise. The loan's rate is fixed before inflation is known
# the rate is set when everyone expects 2% inflation
contract = nominal_rate(R=2, pi=2)
for pi in (2, 8):
    print(f"Loan at {contract:.0f}%, inflation turns out {pi}%: real return {real_rate(contract, pi):+.1f}%")
# Step 2: a 25% tax on nominal interest, with inflation expected
tau, R = 0.25, 2
for pi in (2, 8):
    # expected inflation: i moves one for one with pi
    i = nominal_rate(R, pi)
    # tax on all of i, then subtract inflation; the formula must give the same
    after_tax = (1 - tau) * i - pi
    formula = (1 - tau) * R - tau * pi
    print(f"pi = {pi}%: i = {i}%, after-tax real return {after_tax:+.2f}% (formula {formula:+.2f}%), "
          f"effective tax rate {100 * (R - after_tax) / R:.0f}%")
```

```python
# kind: model
# Step 1: one year of Islandia with currency as the money
V_cash = 12                                       # nominal GDP / currency
# currency and real GDP: P = 100 x 12 / 1200 = 1
M, Y = 100.0, 1200.0
# one year of 5% money growth and 3% real growth
M_next, Y_next = M * 1.05, Y * 1.03
P_next = price_level(M_next, V_cash, Y_next)
# Step 2: the new money as a share of GDP: directly, by equation (10), and its shortcut
direct = 100 * (M_next - M) / (P_next * Y_next)
exact = 100 * 0.05 / (1.05 * V_cash)
shortcut = (qt_inflation(5, 3) + 3) / V_cash
print(f"Price level next year: {P_next:.4f} (inflation {100 * (P_next - 1):.2f}%)")
print(f"New money: {direct:.3f}% of GDP directly, {exact:.3f}% exact, {shortcut:.3f}% by the shortcut")
```

```python
# kind: model
# Step 1: the money growth that pays for the deficit (step 4), and its inflation
# the deficit to be paid with new money, as a share of GDP
sigma = 0.05
g_M = sigma * V_cash / (1 - sigma * V_cash)
pi = (1 + g_M) / 1.03 - 1
print(f"Money growth needed: {100 * g_M:.0f}%;  inflation: {100 * pi:.0f}%")
print(f"Check, equation (10): new money = {100 * g_M / ((1 + g_M) * V_cash):.2f}% of GDP")
# Step 2: seigniorage at ever faster money growth, and the ceiling 1 / V
# money growth of 100%, 1,000% and 10,000% a year
for growth_rate in (1.0, 10.0, 100.0):
    share = 100 * growth_rate / ((1 + growth_rate) * V_cash)
    print(f"Money growth {100 * growth_rate:7,.0f}%: seigniorage {share:.2f}% of GDP")
print(f"Ceiling 1 / V: {100 / V_cash:.2f}% of GDP")
```

### Drawing and data tools

```python
# kind: folded
# @title Data tool: the list of countries
# read the file into a table and show its first five rows
countries = pd.read_csv(DATA_URL + "countries.csv")
# Bolivia's series for Figs. 3 and 5 (columns series, date, value)
bolivia = pd.read_csv(DATA_URL + "bolivia.csv")


def bolivia_series(name):
    """One of Bolivia's series in bolivia.csv, with the years as row labels."""
    rows = bolivia[bolivia.series == name]
    return pd.Series(rows.value.values, index=rows.date.astype(int), name=name)


countries.head()
```

```python
# kind: folded
# @title Drawing tool: the palette of 44 country colors
# Step 1: `PALETTE = []` starts an empty list, and `.append` adds one color at a time
# the colors too pale on white
LIGHT = ["#F7E1A0", "#E2E2E2", "#FBE426", "#16FF32", "#1CFFCE", "#2ED9FF"]
PALETTE = []
# Plotly's 24 dark colors, all but one medium blue
for c in px.colors.qualitative.Dark24:
    if c != "#2E91E5":
        PALETTE.append(c)
# Step 2: the 20 Alphabet colors that are not too pale: 44 in all
for c in px.colors.qualitative.Alphabet:
    if c not in LIGHT:
        PALETTE.append(c)
# Step 3: the medium blue, too close to the U.S. navy, is used last
PALETTE.append("#2E91E5")
```

```python
# kind: folded
# @title Drawing tool: the first free color
def first_free(used, taken):
    """The palette color least used in `used`, preferring one that no country has taken yet.

    Arguments
        used  : the colors of the countries shown together with this one (the group-mates)
        taken : the colors of all countries that already have one
    Returns
        one color of PALETTE
    """
    # Step 1: the first color that is free everywhere. `return` inside a loop
    # stops the function at the first color that fits
    for c in PALETTE:
        if c not in used and c not in taken:
            return c
    # Step 2: none is free: the color least used by the group-mates.
    # `used.count(c)` counts how often c appears in the list `used`, and
    # `reversed(PALETTE)` walks through the palette from its last color
    best = PALETTE[-1]
    # from the end, far from the colors always on show
    for c in reversed(PALETTE):
        if used.count(c) < used.count(best):
            best = c                    # a big group shares out the colors evenly
    return best
```

```python
# kind: folded
# @title Drawing tool: a color for every country
def group_colors(names, groups, fixed=None):
    """Give each country a color that no other country in its groups uses, as far as the palette allows.

    Arguments
        names  : every country
        groups : the lists of countries shown together (the menu views)
        fixed  : {country: color} for the textbook's countries, so the default view keeps the book's colors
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
        # Step 3: the first free color for this country
        colors[name] = first_free(used, list(colors.values()))
    return colors
```

```python
# kind: folded
# @title Drawing tool: the colors of the inflation figures
# Step 1: the textbook's countries keep the chapter's colors
BOOK_COLORS = {"United States": BLUE, "Argentina": TEAL, "Brazil": GREEN, "Russia": ORANGE,
               "Mexico": "#5aa0d8", "Nigeria": "#0b4f47", "Venezuela": "#b5651d"}
# Step 2: the G20 economies, shown together in Fig. 1: these 18,
# the United States and the European Union
G20 = ["Argentina", "Australia", "Brazil", "Canada", "China", "France", "Germany", "India",
       "Indonesia", "Italy", "Japan", "Mexico", "Russia", "Saudi Arabia", "South Africa", "South Korea",
       "Turkey", "United Kingdom"]
# Step 3: a color for every country, and three of them as a test
INFLATION_COLORS = group_colors(sorted(countries.country), [G20 + ["United States"]], BOOK_COLORS)
print(INFLATION_COLORS["United States"], INFLATION_COLORS["Argentina"], INFLATION_COLORS["Japan"])
```

## Measuring inflation

### Fig. 1: The inflation rate in the United States

```python
# kind: model
# Load the data of Fig. 1. `pd.read_csv` reads a data file into a DataFrame, a
# table with named columns; `.head()` shows its first five rows
us = pd.read_csv(DATA_URL + "fig8-1.csv")
us.head()
```

```python
# kind: model
# The price level implied by the inflation rates: 100 in 1959, then times
# (1 + pi/100) every year. `.cumprod()` is the cumulative product: its first value
# is the first number, its second value the product of the first two, and so on
us["price_level"] = 100 * (1 + us.inflation_cpi / 100).cumprod()
# `.tail()` shows the last five rows
us.tail()
```

```python
# kind: model
# Load the panel: CPI inflation of 200 economies since 1960, one row per economy and
# year
panel = pd.read_csv(DATA_URL + "inflation_panel.csv")
panel.head()
```

```python
# kind: model
# Compare the WDI's U.S. inflation with the textbook's series.
# Step 1: `panel[panel.country == "United States"]` keeps the rows where the
# condition is true; `set_index("year")` uses the years as row labels, so that the
# two series line up year by year when we subtract them
wdi_us = panel[panel.country == "United States"].set_index("year").inflation
book_us = us.set_index("year").inflation_cpi
# Step 2: the years each series covers, and the largest gap in the years they share
print(
    f"WDI: {wdi_us.index.min()}-{wdi_us.index.max()};  "
    f"fig8-1.csv: {book_us.index.min()}-{book_us.index.max()}"
)
print(
    "Largest difference in the years they share: "
    f"{(wdi_us - book_us).abs().max():.2f} points"
)
```

```python
# kind: model
# Step 1: the textbook's U.S. series, with the panel's column names
us_rows = us[["year", "inflation_cpi"]].rename(columns={"inflation_cpi": "inflation"})
us_rows["country"] = "United States"
# Step 2: every other country from the panel, then the U.S. rows.
# `pd.concat([a, b])` stacks two tables that have the same columns
all_inflation = pd.concat(
    [panel[panel.country != "United States"], us_rows],
    ignore_index=True,
)
# Step 3: the menu of countries. `.unique()` lists each name once, and `sorted(...)`
# puts the names in alphabetical order
CHOICES = sorted(all_inflation.country.unique())
print(len(CHOICES), "economies to choose from")
```

```python
# kind: model
def price_index(rates):
    """The price level implied by a series of inflation rates (Fig. 1).

    Equation (1) turned around:  P_t+1 = (1 + pi_t / 100) P_t, starting at 100 in the
    year before the first rate

    Arguments
        rates : inflation rates in percent, year by year
    Returns
        the price level in each year (100 in the year before the first rate)
    """
    # the cumulative product of the growth factors 1 + pi/100
    return 100 * (1 + rates / 100).cumprod()


def inflation_data(view, countries):
    """The rows of the chosen countries, with their price levels when needed (Fig. 1).

    Arguments
        view      : "inflation rate" or "price level"
        countries : the names of the chosen countries
    Returns
        a table with one row per country and year, sorted by country and year (with a
        price_level column for the price-level view)
    """
    # Step 1: the chosen countries' rows. `.isin(countries)` is True for the rows
    # whose country is in the list; `.copy()` makes a separate table, so that adding
    # a column does not touch all_inflation
    data = all_inflation[all_inflation.country.isin(countries)]
    data = data.sort_values(["country", "year"]).copy()
    # Step 2: the price level, country by country.
    # `groupby("country").inflation.transform(price_index)` runs price_index
    # separately on each country's rates and puts the results back in the rows
    if view != "inflation rate":
        data["price_level"] = data.groupby("country").inflation.transform(price_index)
    return data
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, the inflation-rate view
PRICE_TICKS = [100, 200, 400, 800, 1600]         # the ticks of the price-level axis
CAPS = [15, 30, 60, 120, 250, 500]               # possible tops of the inflation axis


def axis_top(value, caps):
    """The smallest number in caps that is at least value.

    The top of a vertical axis that rises in steps; the largest cap when none is big
    enough.

    Arguments
        value : the largest number the axis must show
        caps  : the possible tops, from small to large
    Returns
        the top of the axis
    """
    # `if` runs its indented line only when the condition is true, and `return`
    # inside the loop stops the function at the first cap that fits
    for cap in caps:
        if value <= cap:
            return cap
    return caps[-1]


def rate_view(data):
    """The inflation rates of the chosen countries, one line per country.

    Draws Fig. 1 (inspired by Fig. 8.1 in Jones), the inflation-rate view; the top of
    the axis rises in steps.

    Arguments
        data : the chosen countries' rows (inflation_data)
    Returns
        fig   : a Plotly figure
        title : its title, about the highest peak among the countries
    """
    # Step 1: one line per country. `px.line(..., color="country")` draws one line
    # per country, and `color_discrete_map` fixes each country's color
    top = axis_top(data.inflation.max(), CAPS)
    fig = px.line(
        data,
        x="year",
        y="inflation",
        color="country",
        hover_name="country",
        color_discrete_map=INFLATION_COLORS,
        labels={
            "year": "Year",
            "inflation": "Inflation rate (percent)",
            "country": "Country",
        },
    )
    fig.update_traces(line=dict(width=2))
    # one country: an area chart, as in the textbook
    if data.country.nunique() == 1:
        fig.update_traces(fill="tozeroy")
    # Step 2: a dashed zero line, and the axis from a little below zero to its top
    fig.add_hline(y=0, line_dash="dash", line_color=GRAY)
    fig.update_yaxes(range=[-2 * top / 15, top])
    # Step 3: the title. `data.loc[data.inflation.idxmax()]` is the row with the
    # highest inflation
    peak = data.loc[data.inflation.idxmax()]
    title = (
        f"{peak.country}: inflation peaked at {peak.inflation:,.1f}% "
        f"in {peak.year:.0f}"
    )
    if peak.inflation > top:
        title = (
            f"{peak.country}: inflation peaked at {peak.inflation:,.0f}% "
            f"in {peak.year:.0f} (axis cut at {top}%)"
        )
    elif data.country.nunique() == 1:
        title = title + f"; {data.year.iloc[-1]}: {data.inflation.iloc[-1]:.1f}%"
    return fig, title
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, the price-level view
def level_view(data):
    """The price levels of the chosen countries, on a ratio scale.

    Draws Fig. 1 (inspired by Fig. 8.1 in Jones), the price-level view: 100 in the year
    before each country's first rate.

    Arguments
        data : the chosen countries' rows, with their price levels (inflation_data)
    Returns
        fig   : a Plotly figure
        title : its title, about the largest rise in prices
    """
    # Step 1: one line per country; with `log_y=True` the vertical axis is a ratio
    # scale
    fig = px.line(
        data,
        x="year",
        y="price_level",
        color="country",
        log_y=True,
        hover_name="country",
        color_discrete_map=INFLATION_COLORS,
        labels={
            "year": "Year",
            "price_level": "Price level (start = 100, ratio scale)",
            "country": "Country",
        },
    )
    fig.update_traces(line=dict(width=3))
    # Step 2: the vertical axis. `tickvals` chooses the numbers printed on it, and the
    # `range` of a ratio axis is given in powers of 10 (`np.log10(80)`)
    top = data.price_level.max()
    if top < 1500:
        fig.update_yaxes(tickvals=PRICE_TICKS, range=[np.log10(80), np.log10(1500)])
    else:
        # one tick per power of ten, printed as 10^2, 10^3, ...
        fig.update_yaxes(
            dtick=1,
            exponentformat="power",
            range=[np.log10(80), np.log10(2 * top)],
        )
    # Step 3: the title: how many times prices rose in the country with the highest
    # level, from the year before its first rate
    peak = data.loc[data.price_level.idxmax()]
    start = data[data.country == peak.country].year.min() - 1
    # `a if c else b` is a when c is true, b otherwise: huge factors as powers of 10
    factor = (
        f"{peak.price_level / 100:,.3g}"
        if peak.price_level < 1e8
        else f"about 10^{np.log10(peak.price_level / 100):.0f}"
    )
    return fig, (
        f"{peak.country}: prices rose {factor}-fold from {start} to {peak.year:.0f}"
    )
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, the inflation rate or the price level
def inflation_chart(view="inflation rate", countries=("United States",)):
    """CPI inflation, or the price level it adds up to, for the chosen countries.

    Draws Fig. 1 (inspired by Fig. 8.1 in Jones).

    Arguments
        view      : "inflation rate" or "price level"
        countries : the names of the countries to show
    Returns
        a Plotly figure
    """
    # Step 1: the data (inflation_data); nothing chosen: show the textbook's country
    if len(countries) == 0:
        countries = ("United States",)
    data = inflation_data(view, countries)
    # Step 2: one of the two views; `if ... else` runs one block or the other
    if view == "inflation rate":
        fig, title = rate_view(data)
    else:
        fig, title = level_view(data)
    fig.update_layout(title=title, legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 1 with buttons and a list. `interact` calls inflation_chart and redraws its
# figure every time you change a widget. `ToggleButtons` shows one button per
# option, and the function receives the text of the chosen button. `SelectMultiple`
# is a list from which you can pick several countries: hold Ctrl (Cmd on a Mac) and
# click; the function receives the names as a tuple, a list that cannot be changed.
# The `;` at the end only hides an extra line of text.
interact(
    inflation_chart,
    view=ToggleButtons(options=["inflation rate", "price level"], description="show"),
    countries=SelectMultiple(options=CHOICES, value=["United States"], rows=8,
                             description="countries"),
);
```

```python
# kind: website
# @title Website version: Fig. 1 with buttons for the two views and the G20 economies
# Step 1: both views with the G20 economies, and both views of the textbook
rate_fig, level_fig = (
    inflation_chart("inflation rate", G20 + ["United States", "Bolivia"]),
    inflation_chart("price level", G20 + ["United States", "Bolivia"]),
)
book_rate, book_level = (
    inflation_chart("inflation rate"),
    inflation_chart("price level"),
)
# Step 2: every line in one figure; the price-level lines start hidden
fig = go.Figure(layout=book_rate.layout)
# the United States first in the legend, Bolivia last
US_FIRST = ["United States"] + G20 + ["Bolivia"]
rate_traces = [t for c in US_FIRST for t in rate_fig.data if t.name == c]
level_traces = [t for c in US_FIRST for t in level_fig.data if t.name == c]
for t in rate_traces:
    fig.add_trace(t)
for t in level_traces:
    fig.add_trace(t.update(visible=False))
legend_only(fig, ["United States"])
tag_bolivia(fig)                            # Bolivia waits in the legend
# Step 3: the lines a button shows: the United States drawn, the others in the legend
n = len(rate_fig.data)
shown = []
for t in rate_traces:
    shown.append(True if t.name == "United States" else "legendonly")
# Step 4: the title, axis and zero line of each view
LOG_TICKS = PRICE_TICKS + [10 ** k for k in range(4, 17)]
rate_layout = {"title.text": book_rate.layout.title.text, "yaxis.type": "linear",
               "yaxis.autorange": True, "yaxis.tickvals": None, "yaxis.dtick": None,
               "yaxis.title.text": book_rate.layout.yaxis.title.text,
               "shapes": [s.to_plotly_json() for s in book_rate.layout.shapes]}
level_layout = {"title.text": book_level.layout.title.text, "yaxis.type": "log",
                "yaxis.autorange": True, "yaxis.tickvals": LOG_TICKS,
                "yaxis.title.text": book_level.layout.yaxis.title.text, "shapes": []}
fig.update_yaxes(autorange=True)            # the axis fits the countries you switch on
# Step 5: the two buttons, in the top-left corner
fig.update_layout(updatemenus=[dict(
    type="buttons", direction="right", x=0.01, y=0.98, xanchor="left", yanchor="top",
    buttons=[
        # each button shows its view's lines and sets its title and axis
        dict(label="inflation rate", method="update",
             args=[{"visible": shown + [False] * n}, rate_layout]),
        dict(label="price level", method="update",
             args=[{"visible": [False] * n + shown}, level_layout]),
    ],
)])
fig
```

```python
# kind: model
# The textbook's numbers. With the years as row labels, `rate.loc[1960:1964]` keeps
# the rows from 1960 to 1964 and `rate[1980]` picks one number
rate = us.set_index("year").inflation_cpi
print(f"Average 1960-1964:  {rate.loc[1960:1964].mean():.2f}%")
print(f"Peak:               {rate.max():.2f}% in {rate.idxmax()}")
print(f"Average 2000-2019:  {rate.loc[2000:2019].mean():.2f}%")
# the deflation of 2009, the Covid-19 peak of 2022, and the latest year
print(
    f"2009: {rate[2009]:.2f}%   2022: {rate[2022]:.2f}%   "
    f"{rate.index[-1]}: {rate.iloc[-1]:.2f}%"
)
```

```python
# kind: model
# Table 8.1: the CPI with 2022 = 100 and with 2025 = 100, in selected years
cpi = pd.read_csv(DATA_URL + "us_cpi.csv").set_index("year").cpi
years = [1900, 1930, 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2022, 2025]
# rescale: divide by the base year's CPI and multiply by 100
table = pd.DataFrame(
    {
        "CPI, 2022 = 100": 100 * cpi[years] / cpi[2022],
        "CPI, 2025 = 100": 100 * cpi[years] / cpi[2025],
    }
)
# the textbook's column, to compare (it has no 2025)
table["Textbook (2022 = 100)"] = [
    2.78, 5.71, 8.23, 10.12, 13.27, 28.15, 44.66, 58.84, 74.51, 100.00, None,
]
table.round(2)
```

```python
# kind: model
def in_dollars_of(price, year, to_year=2025):
    """The value of `price` dollars of `year`, in dollars of `to_year` (Table 8.1).

    Equation (2): multiply by the ratio of the two price levels, P_to_year / P_year

    Arguments
        price   : a price in dollars of `year`
        year    : the year of the price
        to_year : the year whose dollars we want
    Returns
        the same price in dollars of to_year
    """
    # more dollars when prices rose from year to to_year
    return price * cpi[to_year] / cpi[year]


# Step 1: gasoline at 27 cents in 1950, in dollars of 2022 and of 2025
print(
    f"27 cents of 1950 = {in_dollars_of(0.27, 1950, 2022):.2f} dollars of 2022 = "
    f"{in_dollars_of(0.27, 1950):.2f} dollars of 2025"
)
print(f"Prices rose {100 * (cpi[2025] / cpi[2022] - 1):.1f}% from 2022 to 2025")
# Step 2: Mr. Gambino's pension: 10,000 dollars of 1983 in dollars of 1970
print(
    f"A 10,000-dollar pension of 1970 bought in 1983 what "
    f"{in_dollars_of(10000, 1983, 1970):,.0f} dollars bought in 1970"
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 2: The percentage of countries experiencing high inflation

```python
# kind: model
# Load the data of Fig. 2: the share of countries with inflation above 25 percent,
# and the number of countries with data, in each year
high = pd.read_csv(DATA_URL + "fig8-2.csv")
high.head()
```

```python
# kind: model
# Step 1: the WDI rows only, the data behind Fig. 8.2
wdi = panel[panel.source == "WDI"]
# Step 2: the share above 25 percent in each year. `wdi.inflation > 25` is a column
# of True/False values; its `.mean()` is the share of True values (True counts as 1,
# False as 0), and `groupby(wdi.year)` computes this share separately for each year
share_25 = 100 * (wdi.inflation > 25).groupby(wdi.year).mean()
# Step 3: compare with the file of Fig. 8.2
print(
    "Largest difference from fig8-2.csv: "
    f"{(share_25.values - high.share_above_25_pct.values).max():.3f} points"
)
```

```python
# kind: model
# The groups to choose from: the world, the OECD members and the seven regions
GROUPS = ["World", "OECD members"] + sorted(countries.region.unique())


def group_share(threshold, group):
    """The share of a group's economies with inflation above a threshold (Fig. 2).

    The share in each year is the percentage of the group's economies with data that
    have inflation above `threshold`, as in Fig. 8.2.

    Arguments
        threshold : the inflation threshold (percent)
        group     : "World", "OECD members" or a World Bank region
    Returns
        a table with one row per year: year, share (percent), economies (the number of
        economies with data) and group
    """
    # Step 1: the codes of the group's members
    if group == "World":
        members = countries.iso3
    elif group == "OECD members":
        members = countries.iso3[countries.oecd]
    else:
        members = countries.iso3[countries.region == group]
    # Step 2: the members' rows: the codes that are in `members`
    sub = wdi[wdi.iso3.isin(members)]
    # Step 3: the share above the threshold in each year;
    # `.reset_index(name="share")` turns the years back into a column
    above = (sub.inflation > threshold).groupby(sub.year).mean()
    share = (100 * above).reset_index(name="share")
    # `.size()` counts the rows of each group: the economies with data in each year
    share["economies"] = sub.groupby("year").size().values
    share["group"] = group
    return share


def group_shares(threshold, groups):
    """The shares of Fig. 2 for several groups, and the first group's peak.

    Arguments
        threshold : the inflation threshold (percent)
        groups    : the names of the chosen groups
    Returns
        shares : one table with the rows of every group (group_share)
        peak   : the row of the first group's highest share
    """
    # Step 1: one table per group, stacked with `pd.concat`
    tables = []
    for group in groups:
        tables.append(group_share(threshold, group))
    shares = pd.concat(tables)
    # Step 2: the year in which the first group's share peaked
    first = shares[shares.group == groups[0]]
    peak = first.loc[first.share.idxmax()]
    return shares, peak
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, the share of economies with high inflation
# a color for each group; the World keeps the textbook's blue
GROUP_COLORS = group_colors(GROUPS, [GROUPS], {"World": BLUE})


def high_inflation_share(threshold=25, groups=("World",)):
    """The percentage of economies with inflation above `threshold` percent, by group.

    Draws Fig. 2 (inspired by Fig. 8.2 in Jones): one line per group.

    Arguments
        threshold : the inflation threshold (percent)
        groups    : the names of the groups to show
    Returns
        a Plotly figure
    """
    # Step 1: the numbers (group_shares); nothing chosen: the textbook's view
    if len(groups) == 0:
        groups = ("World",)
    shares, peak = group_shares(threshold, groups)
    # Step 2: one line per group; hover shows how many economies are behind a share
    fig = px.line(
        shares,
        x="year",
        y="share",
        color="group",
        hover_name="group",
        hover_data=["economies"],
        color_discrete_map=GROUP_COLORS,
        labels={"year": "Year", "share": "Fraction of countries (percent)"},
        title=(
            f"Inflation above {threshold}%: {groups[0]} peaked at "
            f"{peak.share:.1f}% in {peak.year:.0f}"
        ),
    )
    fig.update_traces(line=dict(width=2))
    # one group: an area chart, as in the textbook
    if len(groups) == 1:
        fig.update_traces(fill="tozeroy")
    # Step 3: the axis up to just above 100; no label in the bottom-left corner
    fig.update_yaxes(range=[0, 104], tickvals=[20, 40, 60, 80, 100])
    fig.update_layout(legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 2 with a menu and a list. A `Dropdown` is a menu: the function receives the
# option you pick
interact(
    high_inflation_share,
    threshold=Dropdown(options=[10, 25, 50, 100], value=25,
                       description="inflation above (percent)", style=WIDE),
    groups=SelectMultiple(options=GROUPS, value=["World"], rows=5,
                          description="groups"),
);
```

```python
# kind: website
# @title Website version: Fig. 2 with a precomputed slider for the threshold
def all_groups(threshold):
    """Fig. 2 with every group as a line, for the website.

    Draws Fig. 2 for one threshold, with all groups.

    Arguments
        threshold : the inflation threshold (percent)
    Returns
        a Plotly figure
    """
    return high_inflation_share(threshold, GROUPS)


# one picture of Fig. 2 per threshold; only the World is drawn at first, the other
# groups wait in the legend
fig = slider_figure(
    all_groups,
    "threshold",
    [10, 25, 50, 100],                  # the thresholds
    start=25,
    label="inflation above (percent)",
)
legend_only(fig, ["World"])
```

```python
# kind: model
# The textbook's description of Fig. 8.2, checked: the 1960s, the peak, the years
# since 2002, and the number of countries with data
print(f"1960s: at most {share_25.loc[1960:1969].max():.1f}% of countries")
print(f"Peak: {share_25.max():.1f}% in {share_25.idxmax()}")
print(
    f"2002-2025: at most {share_25.loc[2002:].max():.1f}% "
    f"(in {share_25.loc[2002:].idxmax()});  2025: {share_25[2025]:.1f}%"
)
print(
    f"Countries with data: {high.n_countries.iloc[0]} in 1960, "
    f"{high.n_countries.max()} at most, {high.n_countries.iloc[-1]} in 2025"
)
```

```python
# kind: model
# Your turn: try it here

```

## Testing the quantity theory

### Fig. 3: Money growth and inflation in the United States

```python
# kind: model
# Load the data of Fig. 3: average money growth and inflation in each U.S. decade
decades = pd.read_csv(DATA_URL + "fig8-3.csv")
decades.tail()
```

```python
# kind: model
# Load yearly money and prices for 18 economies. The table shows each country's
# first and last year and its number of years: `.agg([...])` computes several
# numbers per group, and `.T` turns the table on its side (rows become columns)
money_panel = pd.read_csv(DATA_URL + "money_prices_panel.csv")
money_panel.groupby("country").year.agg(["min", "max", "count"]).T
```

```python
# kind: model
def growth(x, start, end):
    """Average annual growth of x from start to end, in percent (Fig. 3).

    The formula above with any number of years:  g = (x_end / x_start)^(1 / n) - 1,
    with n = end - start

    Arguments
        x     : a series with the years as row labels (money or the CPI)
        start : the first year
        end   : the last year
    Returns
        the average annual growth rate (percent)
    """
    # `x ** (1 / n)` is the n-th root
    return 100 * ((x[end] / x[start]) ** (1 / (end - start)) - 1)


def periods(years=10, country="United States"):
    """Average money growth and inflation in periods of `years` years, for one country.

    The points of Fig. 3, one per period since 1870. The last period stops at the last
    year of data, and its label gets a *.

    Arguments
        years   : the length of the periods
        country : the country
    Returns
        a table: country, period (its label), start, end, money_growth, inflation
    """
    # Step 1: the country's rows, with the years as row labels
    data = money_panel[money_panel.country == country].set_index("year")
    last = data.index.max()
    rows = []
    # Step 2: one pass per period. `range(1870, last, years)` counts 1870,
    # 1870 + years, ... up to the year before `last`: the first year of each period
    for start in range(1870, last, years):
        # `min(a, b)` is the smaller number: the last period stops at the last year
        end = min(start + years, last)
        # skip periods that start or end in a gap (`and`: both must be true)
        if start in data.index and end in data.index:
            # a whole decade is labeled "1970s", any other period "1870–1875"
            label = (
                f"{start}s"
                if (years == 10 and end - start == 10)
                else f"{start}–{end}"
            )
            if end - start < years:
                label = label + "*"                       # * marks an unfinished period
            # Step 3: the period's average money growth and inflation
            rows.append([country, label, start, end,
                         growth(data.money, start, end), growth(data.cpi, start, end)])
    return pd.DataFrame(
        rows,
        columns=["country", "period", "start", "end", "money_growth", "inflation"],
    )
```

```python
# kind: model
# Our decades against fig8-3.csv, for money growth and for inflation
check = periods(10)
print(
    "Largest difference from fig8-3.csv: "
    f"{(check.money_growth - decades.money_growth).abs().max():.3f} (money), "
    f"{(check.inflation - decades.inflation).abs().max():.3f} (inflation)"
)
```

```python
# kind: model
# The textbook's decades get a label on the chart; JST_COUNTRIES are the 18 economies
KEY_DECADES = ["1870s", "1930s", "1940s", "1970s", "1980s", "2010s", "2020–2025*"]
JST_COUNTRIES = sorted(money_panel.country.unique())


def period_table(years, countries):
    """The periods of the chosen countries, split into points on the chart and beyond.

    The points of Fig. 3. The chart shows money growth and inflation from -10 to 70
    percent; the points beyond are listed in a note.

    Arguments
        years     : the length of the periods
        countries : the names of the chosen countries
    Returns
        inside : the periods on the chart, with a label column
        off    : the periods beyond the chart
    """
    # Step 1: the periods of every chosen country, stacked in one table
    tables = []
    for country in countries:
        tables.append(periods(years, country))
    table = pd.concat(tables, ignore_index=True)
    # Step 2: the points on the chart. `.between(a, b)` is True for values from a to b
    inside = table.money_growth.between(-10, 70) & table.inflation.between(-10, 70)
    # Step 3: labels for the textbook's U.S. decades (all U.S. periods of 20 years);
    # `.where(us_key, "")` keeps the period where us_key is True, and "" elsewhere
    us_key = (table.country == "United States") & (
        table.period.isin(KEY_DECADES) | (years == 20)
    )
    table["label"] = table.period.where(us_key, "")   # hover shows the other periods
    # `~inside` means "not inside": the points off the chart
    return table[inside], table[~inside]


def money_points(years, countries):
    """The points of Fig. 3, the average gap g_M - pi, and the correlation.

    The quantity theory, equation (5):  pi = g_M + g_V - g_Y, so the points lie below
    the 45-degree line by g_Y - g_V on average.

    Arguments
        years     : the length of the periods
        countries : the names of the chosen countries (the United States if none)
    Returns
        shown, off : the periods on the chart and beyond it (period_table)
        gap        : the average gap g_M - pi on the chart (points)
        r          : the correlation of money growth and inflation on the chart
    """
    # Step 1: the periods; nothing chosen: the United States
    shown, off = period_table(
        years, countries if len(countries) > 0 else ("United States",)
    )
    # Step 2: the average gap between money growth and inflation, about g_Y - g_V
    gap = (shown.money_growth - shown.inflation).mean()
    # Step 3: `.corr()` is the correlation of two columns: 1 for points on a rising
    # straight line, 0 for no relation
    r = shown.money_growth.corr(shown.inflation)
    return shown, off, gap, r
```

```python
# kind: model
# Bolivia, from bolivia.csv: World Bank broad money and CPI since 1960, added after
# the list of the 18 economies (so it is not one of them)
bolivia_money = pd.DataFrame({
    "country": "Bolivia",
    "money": bolivia_series("broad_money"),
    "cpi": bolivia_series("cpi"),
}).rename_axis("year").reset_index()
money_panel = pd.concat([money_panel, bolivia_money], ignore_index=True)
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, the 45-degree line and the quantity-theory line
def add_reference_lines(fig, xr, gap, off):
    """Add the two reference lines of Fig. 3, and a note on the points off the chart.

    The dotted 45-degree line pi = g_M, the dashed quantity-theory line
    pi = g_M - gap, a zero line, and a note that lists the points beyond the axes.

    Arguments
        fig : the figure of Fig. 3
        xr  : the range of the horizontal axis, [left, right]
        gap : the average gap g_M - pi (money_points)
        off : the periods beyond the axes (period_table)
    """
    # Step 1: the two lines, from one end of the horizontal axis to the other.
    # `go.Scatter(..., mode="lines")` is one line, and `add_trace` adds it
    g_M = np.array(xr)
    fig.add_trace(
        go.Scatter(
            x=g_M,
            y=g_M,
            mode="lines",
            name="π = g_M (45-degree line)",
            line=dict(color=GRAY, dash="dot"),
        )
    )
    # the quantity theory, equation (6) with the gap in place of g_Y
    fig.add_trace(
        go.Scatter(
            x=g_M,
            y=qt_inflation(g_M, gap),
            mode="lines",
            name=f"π = g_M − {gap:.1f}",
            line=dict(color=GREEN, width=3, dash="dash"),
        )
    )
    fig.add_hline(y=0, line_dash="dash", line_color=GRAY, line_width=1)
    # Step 2: one line of text per point off the chart; `.itertuples()` walks
    # through the rows one at a time
    notes = []
    for row in off.itertuples():
        notes.append(
            f"{row.country} {row.period}: money {row.money_growth:,.0f}%, "
            f"inflation {row.inflation:,.0f}%"
        )
    # Step 3: the note in the top-left corner; "<br>" starts a new line
    if len(notes) > 0:
        fig.add_annotation(
            x=0.01, y=0.98, xref="paper", yref="paper",
            xanchor="left", yanchor="top", align="left", showarrow=False,
            text="Off the chart:<br>" + "<br>".join(notes),
            font=dict(size=12),
        )
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, money growth against inflation
# a color for each of the 18 countries; the website lists all 18 together
MONEY_COLORS = group_colors(JST_COUNTRIES, [JST_COUNTRIES], BOOK_COLORS)
MONEY_COLORS["Bolivia"] = INFLATION_COLORS["Bolivia"]     # Bolivia's color of Fig. 1


def money_and_prices(years=10, countries=("United States",)):
    """Money growth against inflation, one point per period and country.

    Draws Fig. 3 (inspired by Fig. 8.3 in Jones), with the 45-degree line and the
    quantity-theory line.

    Arguments
        years     : the length of the periods
        countries : the names of the countries to show
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (money_points)
    shown, off, gap, r = money_points(years, countries)
    # Step 2: one point per period, colored by country, with the textbook's labels
    fig = px.scatter(
        shown,
        x="money_growth",
        y="inflation",
        color="country",
        text="label",
        hover_name="period",
        hover_data=["country"],
        color_discrete_map=MONEY_COLORS,
        labels={
            "money_growth": "Money growth (percent per year)",
            "inflation": "Inflation rate (percent per year)",
        },
        title=(
            f"{years}-year periods: correlation {r:.2f}, "
            f"average gap g_M − π = {gap:.1f} points"
        ),
    )
    fig.update_traces(
        marker=dict(size=11),
        textposition="top center",
        textfont=dict(size=11),
    )
    # Step 3: the axes widen once, when a country needs it
    wide = (
        shown.money_growth.max() > 18
        or shown.inflation.max() > 17
        or shown.inflation.min() < -5
    )
    xr, yr = ([-8, 70], [-10, 70]) if wide else ([-3, 18], [-5, 17])
    if wide:
        # zoomed out, the decade labels would pile up: hover instead
        fig.update_traces(mode="markers")
    # Step 4: the reference lines and the axes; `orientation="h"` lays the legend
    # out in a row, below the chart
    add_reference_lines(fig, xr, gap, off)
    fig.update_xaxes(range=xr)
    fig.update_yaxes(range=yr)
    fig.update_layout(
        legend=dict(orientation="h", y=-0.15, yanchor="top"),
        legend_title_text="",
    )
    return fig
```

```python
# kind: widget
# Fig. 3 with a menu for the length of the periods and a list of countries
interact(
    money_and_prices,
    years=Dropdown(options=[5, 10, 20], value=10,
                   description="years per period", style=WIDE),
    countries=SelectMultiple(options=JST_COUNTRIES + ["Bolivia"],
                             value=["United States"], rows=6,
                             description="countries"),
);
```

```python
# kind: website
# @title Website version: Fig. 3 with a precomputed slider for the length of periods
def money_website(years):
    """The textbook's U.S. figure, plus the periods of the other 17 countries.

    Draws Fig. 3 for the website: the other countries stay hidden until clicked.

    Arguments
        years : the length of the periods
    Returns
        a Plotly figure
    """
    # Step 1: Fig. 3 for the United States
    fig = money_and_prices(years)
    # Step 2: the periods of the other 17 countries, and of Bolivia (since 1960)
    tables = []
    for country in JST_COUNTRIES + ["Bolivia"]:
        if country != "United States":
            tables.append(periods(years, country))
    extra = px.scatter(
        pd.concat(tables),
        x="money_growth",
        y="inflation",
        color="country",
        hover_name="period",
        hover_data=["country"],
        color_discrete_map=MONEY_COLORS,
    )
    # Step 3: their points, a little smaller, go into Fig. 3
    for t in extra.data:
        fig.add_trace(t.update(marker_size=9))
    return fig


# Step 4: the names of the textbook view's traces, the ones drawn at the start
book_names = []
for t in money_and_prices(10).data:
    book_names.append(t.name)
# Step 5: one picture per length of the periods; the other countries wait in the legend
fig = slider_figure(
    money_website,
    "years",
    [5, 10, 20],                        # the lengths of the periods
    start=10,
    label="years per period",
)
legend_only(fig, book_names)
tag_bolivia(fig)                        # Bolivia: in the legend in the step shown
# the axes fit the countries you switch on
fig.update_xaxes(autorange=True)
fig.update_yaxes(autorange=True)
fig.update_layout(height=600)           # room for the legend below the plot ...
fig.layout.sliders[0].pad.t = 140       # ... and for the slider below the legend
fig
```

```python
# kind: model
# Step 1: load the money supply. `parse_dates=["date"]` turns text such as
# "2023-01-01" into real dates, which become the row labels
supply = pd.read_csv(DATA_URL + "money_supply.csv", parse_dates=["date"])
supply = supply.set_index("date")
# Step 2: January 2023 and the latest month. `.loc[[...]]` picks rows by their labels,
# and `.T` turns the table on its side
last = supply.index[-1]
table = supply.loc[[pd.Timestamp("2023-01-01"), last]].T
# `{last:%B %Y}` prints a date as "August 2026"
table.columns = ["January 2023", f"{last:%B %Y}"]
# Step 3: the textbook's numbers, to compare
table["Textbook (Jan. 2023)"] = [2300, 5300, 19600, 21300]
table.round(0)
```

```python
# kind: model
# The months from March to July 2020 (dates written as text work as row labels)
supply.loc["2020-03":"2020-07"]
```

```python
# kind: model
# Velocity, V = PY / M, from the quantity equation (3): nominal GDP divided by M2
yearly = pd.read_csv(DATA_URL + "us_money_annual.csv").set_index("year")
yearly["velocity"] = yearly.nominal_gdp / yearly.m2
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, the velocity of M2
# the velocity line, year by year; hover shows each year's value
fig = px.line(
    yearly.reset_index(),
    x="year",
    y="velocity",
    hover_name="year",
    labels={"year": "Year", "velocity": "Velocity of M2 (nominal GDP / M2)"},
    title="M2 velocity stayed near 1.8 until about 1990, then rose and fell",
)
fig.update_traces(line=dict(color=BLUE, width=3))
# no label in the bottom-left corner
fig.update_yaxes(range=[0, 2.5], tickvals=[0.5, 1, 1.5, 2, 2.5])
# Bolivia's velocity (nominal GDP / broad money, World Bank) was 2 to 10 before 1995,
# so it gets its own scale, on a hidden second axis from 0 to 12.5 (five times the
# U.S. axis, so both zeros are at the bottom); click it in the legend
bolivia_velocity = bolivia_series("velocity")
fig.add_trace(
    go.Scatter(
        x=bolivia_velocity.index,
        y=bolivia_velocity.values,
        name="Bolivia (nominal GDP / broad money, own scale 0 to 12.5)",
        mode="lines",
        yaxis="y2",
        line=dict(color=INFLATION_COLORS["Bolivia"], width=2),
    )
)
hide_bolivia(fig)
fig.update_layout(
    yaxis2=dict(overlaying="y", visible=False, range=[0, 12.5]),
    legend=dict(x=0.01, y=0.02, xanchor="left", yanchor="bottom"),
)
fig.show()
# M2 velocity in the years that the text below discusses, as {year: velocity}
print(
    yearly.velocity.loc[[1960, 1970, 1980, 1990, 1997, 2007, 2021, 2025]]
    .round(2)
    .to_dict()
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 4: Money growth and inflation around the world

```python
# kind: model
# Load the data of Fig. 4: average money growth and inflation by economy
world = pd.read_csv(DATA_URL + "fig8-4.csv")
world.head()
```

```python
# kind: model
# Six economies to look at closely: their averages and the years behind them
world[world.iso3.isin(["VEN", "COD", "GEO", "BRA", "JPN", "CHE"])][
    ["country", "money_growth_1990_2025", "inflation_1990_2025",
     "n_money_1990_2025", "n_infl_1990_2025"]
]
```

```python
# kind: model
def above_line(g_Y, period):
    """The columns of a period, and the economies above the quantity-theory line.

    Fig. 4 and equation (6):  pi = g_M - g_Y. An economy lies above the line when its
    inflation is higher than its money growth minus g_Y.

    Arguments
        g_Y    : the growth rate of real GDP in the line (percent)
        period : "1990–2025" or "1990–2021"
    Returns
        x, y     : the names of the money-growth and inflation columns of the period
        n_m, n_p : the names of the columns with the years behind each average
        above    : the number of economies above the line
    """
    # Step 1: the column names of the period, e.g. "money_growth_1990_2025"
    suffix = period.replace("–", "_")
    x, y = "money_growth_" + suffix, "inflation_" + suffix
    n_m, n_p = "n_money_" + suffix, "n_infl_" + suffix
    # Step 2: count the economies above the line (True counts as 1)
    above = (world[y] > qt_inflation(world[x], g_Y)).sum()
    return x, y, n_m, n_p, above
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, the labels and the ticks
# Step 1: the economies with a label. `.map(LABELS)` replaces each code with its
# label from the dictionary LABELS; codes that are not in it become empty (NaN), and
# `.fillna("")` turns those into empty text
LABELS = {
    "JPN": "Japan",
    "CHE": "Switzerland",
    "DNK": "Denmark",
    "TUR": "Turkey",
    "ARG": "Argentina",
    "RUS": "Russia",
    "GEO": "Georgia",
    "BRA": "Brazil",
    "AGO": "Angola",
    "COD": "Congo, Dem. Rep.",
    "VEN": "Venezuela",
    "UKR": "Ukraine",
}
world["label"] = world.iso3.map(LABELS).fillna("")
# Step 2: where each label goes: right of its point, except labels that would be
# cut off or overlap
POSITIONS = {"COD": "middle left", "BRA": "bottom right", "AGO": "top left"}
world["position"] = world.iso3.map(POSITIONS).fillna("middle right")
# Step 3: the ticks of the two ratio axes; no label in the bottom-left corner
MONEY_TICKS = [2, 4, 8, 16, 32, 64, 128, 256, 512]
INFLATION_TICKS = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048]


def add_bolivia_ring(fig, x, y):
    """Add a ring around Bolivia's point, hidden until clicked in the legend.

    Arguments
        fig  : the figure of Fig. 4
        x, y : the names of the columns on the two axes
    """
    bol = world[world.iso3 == "BOL"]
    ring = dict(
        size=18,
        color="rgba(0,0,0,0)",
        line=dict(color=INFLATION_COLORS["Bolivia"], width=3),
    )
    fig.add_trace(
        go.Scatter(
            x=bol[x],
            y=bol[y],
            mode="markers",
            name="Bolivia",
            hovertext=bol.country,
            marker=ring,
        )
    )
    hide_bolivia(fig)
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, money growth and inflation by economy
def world_money(g_Y=3.0, period="1990–2025"):
    """Average money growth and inflation by economy, with the line pi = g_M - g_Y.

    Draws Fig. 4 (inspired by Fig. 8.4 in Jones), with both axes on a ratio scale.

    Arguments
        g_Y    : the growth rate of real GDP in the quantity-theory line (percent)
        period : "1990–2025" or "1990–2021"
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (above_line)
    x, y, n_m, n_p, above = above_line(g_Y, period)
    # Step 2: one point per economy; `log_x` and `log_y` make both axes ratio scales
    fig = px.scatter(
        world,
        x=x,
        y=y,
        text="label",
        hover_name="country",
        log_x=True,
        log_y=True,
        hover_data=[n_m, n_p],                # years behind each average, on hover
        labels={
            x: f"Money growth, {period} average (percent, ratio scale)",
            y: "Inflation rate (percent, ratio scale)",
            n_m: "years of money data",
            n_p: "years of inflation data",
        },
        title=(
            f"π = g_M − g_Y with g_Y = {g_Y:.0f}%: "
            f"{above} of {len(world)} economies lie above the line"
        ),
    )
    fig.update_traces(
        marker=dict(color=TEAL, size=8),
        textposition=list(world.position),
        textfont=dict(color=BLUE, size=11),
    )
    # Step 3: the quantity-theory line. `np.geomspace(a, b, 200)` gives 200 numbers
    # from a to b that are evenly spaced on a ratio scale
    g_M = np.geomspace(g_Y + 0.4, 900, 200)
    fig.add_trace(
        go.Scatter(
            x=g_M,
            y=qt_inflation(g_M, g_Y),
            mode="lines",
            name=f"Quantity theory, π = g_M − {g_Y:.0f}",
            line=dict(color=GREEN, width=3, dash="dash"),
        )
    )
    # Bolivia's point, ringed; it waits in the legend until you click it
    add_bolivia_ring(fig, x, y)
    # Step 4: the axes (ranges in powers of 10), and the legend bottom right
    fig.update_xaxes(tickvals=MONEY_TICKS, range=[np.log10(1.5), np.log10(900)])
    fig.update_yaxes(tickvals=INFLATION_TICKS, range=[np.log10(0.3), np.log10(4000)])
    fig.update_layout(legend=dict(x=0.99, y=0.02, xanchor="right", yanchor="bottom"))
    return fig
```

```python
# kind: widget
# Fig. 4 with a slider for real GDP growth in the line, and buttons for the period
interact(
    world_money,
    g_Y=FloatSlider(value=3, min=0, max=8, step=1,
                    description="real GDP growth g_Y (percent)", style=WIDE),
    period=ToggleButtons(options=["1990–2025", "1990–2021"], description="period"),
);
```

```python
# kind: website
# @title Website version: Fig. 4 with a precomputed slider for real GDP growth
# one picture of Fig. 4 per value of g_Y
fig = slider_figure(
    world_money,
    "g_Y",
    [0, 1, 2, 3, 4, 5, 6, 7, 8],        # the values of g_Y
    start=3,
    label="real GDP growth g_Y (percent)",
)
# Bolivia's ring: in the legend in the step shown, hidden in the others
kept = [t.name for t in fig.data if not (t.name or "").startswith("Bolivia")]
legend_only(fig, kept)
tag_bolivia(fig)
fig
```

```python
# kind: model
# How well the quantity theory fits, in both periods. `np.log10` takes logarithms,
# the numbers behind a ratio scale: the correlation of the logs measures how close
# the points are to a straight line on the chart
for period in ["1990_2021", "1990_2025"]:
    g, p = world["money_growth_" + period], world["inflation_" + period]
    print(
        f"{period}: correlation of the logs {np.log10(g).corr(np.log10(p)):.2f}; "
        f"median gap g_M - pi {(g - p).median():.1f} points; "
        f"inflation above money growth in {(p > g).sum()} economies"
    )
# the middle half of each column: from the 25th to the 75th percentile
print(
    "Middle half of money growth:",
    world.money_growth_1990_2025.quantile([0.25, 0.75]).round(1).tolist(),
    " of inflation:",
    world.inflation_1990_2025.quantile([0.25, 0.75]).round(1).tolist(),
)
# the textbook's four examples, in the 1990-2021 averages
textbook = world.set_index("country").loc[
    ["Denmark", "Switzerland", "Turkiye", "Argentina"]
]
textbook[["money_growth_1990_2021", "inflation_1990_2021"]].round(1)
```

```python
# kind: model
# Your turn: try it here

```

## Real and nominal interest rates

### Fig. 5: Real and nominal interest rates in the United States

```python
# kind: model
# Load the data of Fig. 5: the 3-month Treasury-bill rate and CPI inflation
rates = pd.read_csv(DATA_URL + "fig8-5.csv")
rates.head()
```

```python
# kind: model
# The real rate by equation (8), R = i - pi, against the file's column
R = real_rate(rates.nominal_tbill_3m, rates.inflation_cpi)
print(
    "Largest difference from the file's real rate: "
    f"{(R - rates.real_rate).abs().max():.3f} points"
)
```

```python
# kind: model
# Load the 3-month rates of 50 economies, and show five rows of 2024
rates_panel = pd.read_csv(DATA_URL + "interest_rates_panel.csv")
rates_panel[rates_panel.year == 2024].head()
```

```python
# kind: model
# Bolivia, from bolivia.csv: the overnight interbank rate, a proxy for the 3-month
# rate, with World Bank CPI inflation; its name in the menu says so
bolivia_rates = pd.DataFrame({
    "country": "Bolivia (interbank rate, proxy)",
    "short_rate": bolivia_series("interbank_rate"),
    "inflation": bolivia_series("inflation"),
    "real_rate": bolivia_series("real_rate"),
}).rename_axis("year").reset_index().dropna(subset=["short_rate"])
rates_panel = pd.concat([rates_panel, bolivia_rates], ignore_index=True)


def country_rates(country):
    """One country's rates, and its number of years with a negative real rate (Fig. 5).

    Equation (8):  R = i - pi, the column real_rate of the file

    Arguments
        country : the name of the country
    Returns
        data     : the country's rows: year, short_rate (i), inflation (pi) and
                   real_rate (R)
        negative : the number of years with R < 0
    """
    data = rates_panel[rates_panel.country == country]
    # True counts as 1, so `.sum()` counts the years with a negative real rate
    negative = (data.real_rate < 0).sum()
    return data, negative
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, the steps of the vertical axis
RATE_RANGES = [[-10, 16], [-20, 32], [-40, 64], [-80, 128], [-200, 250]]


def rate_range(low, high):
    """The first range in RATE_RANGES that contains both low and high.

    The vertical axis of Fig. 5 widens in steps; the widest range when none is wide
    enough.

    Arguments
        low  : the lowest number the axis must show
        high : the highest number the axis must show
    Returns
        the range of the axis, [bottom, top]
    """
    # Step 1: the ranges, from narrow to wide: return the first one that fits
    for bottom, top in RATE_RANGES:
        if bottom <= low and high <= top:
            return [bottom, top]
    # Step 2: none fits: the widest one
    return RATE_RANGES[-1]
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, real and nominal interest rates
def interest_rates(country="United States"):
    """The nominal rate i, the real rate R = i - pi and inflation pi of one country.

    Draws Fig. 5 (inspired by Fig. 8.5 in Jones); inflation starts hidden, in the
    legend.

    Arguments
        country : the name of the country
    Returns
        a Plotly figure
    """
    # Step 1: the numbers (country_rates), with readable column names for the legend
    data, negative = country_rates(country)
    named = data.rename(
        columns={
            "short_rate": "Nominal rate, i",
            "real_rate": "Real rate, R = i − π",
            "inflation": "Inflation, π",
        }
    )
    # Step 2: one line per rate: a list of columns as `y` draws one line per column
    fig = px.line(
        named,
        x="year",
        y=["Nominal rate, i", "Real rate, R = i − π", "Inflation, π"],
        hover_name="year",
        color_discrete_sequence=[BLUE, GREEN, ORANGE],
        labels={"year": "Year", "value": "Percent"},
        title=(
            f"{country}: the real rate R = i − π was negative in {negative} of "
            f"{data.real_rate.count()} years"
        ),
    )
    fig.update_traces(line=dict(width=3))
    # inflation is dotted, and hidden until you click it in the legend
    fig.update_traces(
        selector=dict(name="Inflation, π"),
        visible="legendonly",
        line=dict(dash="dot"),
    )
    fig.add_hline(y=0, line_dash="dash", line_color=GRAY)
    # Step 3: the vertical axis widens in steps (rate_range); no label in the corner
    yr = rate_range(data[["short_rate", "inflation", "real_rate"]].min().min(),
                    data[["short_rate", "inflation", "real_rate"]].max().max())
    fig.update_yaxes(range=yr, tickvals=[-5, 0, 5, 10, 15] if yr == [-10, 16] else None)
    fig.update_xaxes(range=[1959, 2026])
    # Step 4: hover shows the three rates of a year; the legend goes below the chart
    fig.update_layout(
        hovermode="x unified",
        legend=dict(orientation="h", y=-0.15, yanchor="top"),
        legend_title_text="",
    )
    # Bolivia's lines carry the tag the website uses to find them
    if country.startswith("Bolivia"):
        fig.update_traces(meta="BOL")
    return fig
```

```python
# kind: widget
# Fig. 5 with a menu of 50 countries
interact(
    interest_rates,
    country=Dropdown(options=sorted(rates_panel.country.unique()),
                     value="United States", description="country", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 5 with a menu of 50 countries
# Step 1: Fig. 5 for every country
RATE_COUNTRIES = sorted(rates_panel.country.unique())
figures = {}
for c in RATE_COUNTRIES:
    figures[c] = interest_rates(c)
# Step 2: all their lines in one figure, only the United States drawn at first;
# `owner` remembers the country of each line
fig = go.Figure(layout=figures["United States"].layout)
owner = []
for c in RATE_COUNTRIES:
    for t in figures[c].data:
        if c != "United States":
            t.visible = False
        fig.add_trace(t)
        owner.append(c)
# Step 3: one menu entry per country: its lines, its title and its axis
buttons = []
for c in RATE_COUNTRIES:
    # the country's lines drawn (inflation in the legend), the others hidden
    shown = []
    for o, t in zip(owner, fig.data):
        shown.append(
            ("legendonly" if t.name == "Inflation, π" else True) if o == c else False
        )
    lay = figures[c].layout
    buttons.append(dict(label=c, method="update", args=[{"visible": shown}, {
        "title.text": lay.title.text,
        "yaxis.range": list(lay.yaxis.range),
        "yaxis.tickvals": lay.yaxis.tickvals,
    }]))
# Step 4: the menu in the top-left corner, set to the United States
fig.update_layout(
    updatemenus=[
        dict(buttons=buttons, active=RATE_COUNTRIES.index("United States"),
             x=0.01, y=0.98, xanchor="left", yanchor="top")
    ]
)
fig
```

```python
# kind: model
# The textbook's statements about Fig. 8.5, checked one by one
r = rates.set_index("year")
print(
    f"Highest nominal rate: {r.nominal_tbill_3m.max():.1f}% "
    f"in {r.nominal_tbill_3m.idxmax()}"
)
print(
    f"2009: nominal {r.nominal_tbill_3m[2009]:.2f}%, "
    f"inflation {r.inflation_cpi[2009]:.2f}%, real {r.real_rate[2009]:.2f}%"
)
# `.tolist()` turns the years into a plain list
print("Years with a negative real rate:", r.index[r.real_rate < 0].tolist())
print(
    f"Lowest real rate: {r.real_rate.min():.2f}% in {r.real_rate.idxmin()};  "
    f"{r.index[-1]}: {r.real_rate.iloc[-1]:.2f}%"
)
# the average over two spans; `.loc[:2022]` keeps the years up to 2022
print(
    f"Average real rate: 1960-2022 {r.real_rate.loc[:2022].mean():.2f}%, "
    f"1960-2007 {r.real_rate.loc[:2007].mean():.2f}%"
)
```

```python
# kind: model
# Your turn: try it here

```

## Hyperinflation and high inflation

### Fig. 6: Hyperinflations in Argentina, Brazil, and Russia

```python
# kind: model
# Load the data of Figs. 6 and 7: one column per country, renamed with capitals
hyper = pd.read_csv(DATA_URL + "fig8-6.csv")
hyper = hyper.rename(
    columns={"argentina": "Argentina", "brazil": "Brazil", "russia": "Russia"}
)
latam = pd.read_csv(DATA_URL + "fig8-7.csv")
latam = latam.rename(
    columns={"mexico": "Mexico", "nigeria": "Nigeria", "venezuela": "Venezuela"}
)
hyper.head()
```

```python
# kind: model
# Zimbabwe's rows from 2000 to 2009 (`&` joins conditions that must all be true)
panel[(panel.country == "Zimbabwe") & (panel.year >= 2000) & (panel.year <= 2009)]
```

```python
# kind: model
# Step 1: drop Zimbabwe's 2001-2008. `~` means "not": `panel[~bad]` keeps every row
# where `bad` is False
bad = (panel.country == "Zimbabwe") & (panel.year >= 2001) & (panel.year <= 2008)
clean = panel[~bad]
# Step 2: the textbook's files in the shape of the panel. `.melt(id_vars="year", ...)`
# turns the country columns into rows, one row per country and year; `.dropna()`
# drops the rows without a number
book = pd.concat(
    [
        hyper.melt(id_vars="year", var_name="country", value_name="inflation"),
        latam.melt(id_vars="year", var_name="country", value_name="inflation"),
    ]
).dropna()
# Step 3: the textbook's files, then every other country of the cleaned panel
paths = pd.concat(
    [book, clean[~clean.country.isin(book.country.unique())]],
    ignore_index=True,
)
# Step 4: each country's highest rate. HYPER: peaks above 500 percent; HIGH, the
# list of Fig. 7: peaks of 100 to 500 percent, and `|` adds the textbook's three
peaks = paths.groupby("country").inflation.max()
HYPER = sorted(peaks[peaks > 500].index)
HIGH = sorted(
    set(peaks[(peaks > 100) & (peaks <= 500)].index)
    | {"Mexico", "Nigeria", "Venezuela"}
)
print(len(HYPER), "economies with at least one year above 500%:", HYPER)
```

```python
# kind: model
def disinflation(data):
    """The highest peak among the chosen countries, and when it fell below 25 percent.

    The title of Figs. 6 and 7: the country, its peak, and the first later year with
    inflation below 25 percent (or the last year, if it is still above).

    Arguments
        data : the chosen countries' rows of `paths`
    Returns
        a line of text
    """
    # Step 1: the row with the highest inflation, and that country's rows
    top = data.loc[data.inflation.idxmax()]
    own = data[data.country == top.country]
    # Step 2: the later years with inflation below 25 percent
    later = own[(own.year > top.year) & (own.inflation < 25)]
    if len(later) > 0:
        return (
            f"{top.country}: {top.inflation:,.0f}% in {top.year:.0f}, "
            f"below 25% by {later.year.min():.0f}"
        )
    return (
        f"{top.country}: {top.inflation:,.0f}% in {top.year:.0f}, "
        f"still above 25% in {own.year.max():.0f}"
    )


def chosen_paths(countries, scale):
    """The rows of Figs. 6 and 7 for the chosen countries, and their title.

    Arguments
        countries : the names of the chosen countries (Argentina if none)
        scale     : "linear" or "ratio"
    Returns
        data  : the chosen countries' rows (only the positive rates on a ratio scale)
        title : the highest peak and when it ended (disinflation)
    """
    # Step 1: the chosen countries' rows, and the title
    chosen = countries if len(countries) > 0 else ("Argentina",)
    data = paths[paths.country.isin(chosen)]
    title = disinflation(data)
    # Step 2: a ratio scale cannot show zero or falling prices
    if scale == "ratio":
        data = data[data.inflation > 0]
    return data, title
```

```python
# kind: drawing
# @title Drawing code: Figs. 6 and 7, inflation on a linear or a ratio scale
# Step 1: the ticks of the two scales, and the possible tops of the linear axis
RATIO_TICKS = [0.3, 1, 3, 10, 30, 100, 300, 1000, 3000, 10000, 30000, 100000]
LINEAR_TICKS = [500, 1000, 1500, 2000, 2500, 3000]      # the textbook's linear scale
LINEAR_TOPS = [3500, 7000, 15000, 75000]
# a color for every country; the countries of each list get different colors
PATH_COLORS = group_colors(sorted(paths.country.unique()), [HYPER, HIGH], BOOK_COLORS)


def inflation_paths(countries=("Argentina", "Brazil", "Russia"), scale="linear"):
    """Inflation in the chosen countries, on a linear or a ratio scale.

    Draws Figs. 6 and 7 (inspired by Figs. 8.6 and 8.7 in Jones).

    Arguments
        countries : the names of the countries to show
        scale     : "linear" or "ratio"
    Returns
        a Plotly figure
    """
    # Step 2: the numbers (chosen_paths), then one line per country
    data, title = chosen_paths(countries, scale)
    fig = px.line(
        data,
        x="year",
        y="inflation",
        color="country",
        log_y=(scale == "ratio"),
        hover_name="country",
        color_discrete_map=PATH_COLORS,
        title=title,
        labels={
            "year": "Year",
            "inflation": "Inflation rate (percent)",
            "country": "Country",
        },
    )
    fig.update_traces(line=dict(width=3))
    # the dotted line at 500 percent, where hyperinflation starts
    fig.add_hline(y=500, line_dash="dot", line_color=GRAY,
                  annotation_text="500%: hyperinflation",
                  annotation_position="bottom left")
    # Step 3: the vertical axis, from the highest rate shown
    peak = data.inflation.max()
    if scale == "ratio":
        top = 5000 if peak < 5000 else 200000
        fig.update_yaxes(tickvals=RATIO_TICKS, range=[np.log10(0.1), np.log10(top)])
    else:
        top = axis_top(1.1 * peak, LINEAR_TOPS)
        fig.update_yaxes(tickvals=LINEAR_TICKS if top == 3500 else None,
                         range=[-top / 35, top])
    # Step 4: the years, and hover that shows every country of a year
    fig.update_xaxes(range=[1960, 2026])
    fig.update_layout(hovermode="x unified", legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 6 with a list of countries and buttons for the scale. With several widgets in
# one `interact` call, each argument of the function gets its own widget
interact(
    inflation_paths,
    countries=SelectMultiple(options=sorted(paths.country.unique()),
                             value=["Argentina", "Brazil", "Russia"],
                             rows=8, description="countries"),
    scale=ToggleButtons(options=["linear", "ratio"], description="vertical scale"),
);
```

```python
# kind: website
# @title Website version: Fig. 6 with scale buttons and the 31 hyperinflations
# Step 1: every hyperinflation, with the title of the default view
fig = inflation_paths(HYPER, "linear")
fig.update_layout(
    title=inflation_paths(("Argentina", "Brazil", "Russia"), "linear").layout.title
)
# Step 2: the textbook's three drawn, the others in the legend
legend_only(fig, ["Argentina", "Brazil", "Russia"])
hide_bolivia(fig)                       # Bolivia's 1985 peak: 11,750 percent
# no 1960 in the bottom-left corner
fig.update_xaxes(tickvals=[1970, 1980, 1990, 2000, 2010, 2020])
# Step 3: buttons for a linear or a ratio scale
scale_buttons(fig, RATIO_TICKS, start="linear")
```

```python
# kind: model
def money_printed(G, T, dB):
    """The new money the government must issue: the inflation tax.

    Equation (9) solved for Delta M:  Delta M = G - T - Delta B

    Arguments
        G  : government spending (percent of GDP)
        T  : taxes (percent of GDP)
        dB : new borrowing, Delta B (percent of GDP)
    Returns
        the new money, Delta M (percent of GDP)
    """
    # the spending that taxes and borrowing do not pay for
    return G - T - dB


# Step 1: a deficit of 5 percent of GDP, with and without new borrowing
print(
    "Spending 25% of GDP, taxes 20%, new borrowing 2%: "
    f"new money = {money_printed(25, 20, 2):.0f}% of GDP"
)
print(
    "If lenders stop lending (new borrowing 0%):        "
    f"new money = {money_printed(25, 20, 0):.0f}% of GDP"
)
# Step 2: the inflation tax: when prices double, money buys half as much
print(
    "Real value of 200 dollars of currency after prices double: "
    f"{200 / 2:.0f} dollars of today"
)
```

```python
# kind: model
# New currency each year, as a percentage of GDP. `.diff()` gives the change from
# the previous row: here, the currency added in each year
yearly["new_currency"] = 100 * yearly.currency.diff() / yearly.nominal_gdp
print(yearly.new_currency.loc[[1975, 1980, 2000, 2020, 2025]].round(2).to_dict())
print(
    f"Largest: {yearly.new_currency.max():.2f}% of GDP "
    f"in {yearly.new_currency.idxmax()}"
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 7: High inflation in Mexico, Nigeria, and Venezuela

```python
# kind: model
# The last nine years of the textbook's file of Fig. 8.7
latam.tail(9)
```

```python
# kind: model
# The economies whose inflation peaked between 100 and 500 percent, from the lowest
# peak to the highest; `.reset_index()` turns the country names back into a column
high_peaks = peaks[(peaks > 100) & (peaks <= 500)].sort_values().reset_index()
```

```python
# kind: drawing
# @title Drawing code: Fig. 7, the peaks of high inflation without hyperinflation
# one bar per economy; `orientation="h"` makes the bars horizontal, which leaves
# room for long country names
fig = px.bar(
    high_peaks,
    x="inflation",
    y="country",
    orientation="h",
    height=560,
    labels={"inflation": "Highest inflation rate (percent)", "country": ""},
    title=(
        f"{len(high_peaks)} economies peaked between 100% and 500%: "
        "high inflation, no hyperinflation"
    ),
)
fig.update_traces(marker_color=TEAL)
fig.show()
```

```python
# kind: widget
# Fig. 7: the same function as Fig. 6, with the textbook's three countries of
# Fig. 8.7, starting on the ratio scale
interact(
    inflation_paths,
    countries=SelectMultiple(options=sorted(paths.country.unique()),
                             value=["Mexico", "Nigeria", "Venezuela"],
                             rows=8, description="countries"),
    scale=ToggleButtons(options=["ratio", "linear"], description="vertical scale"),
);
```

```python
# kind: website
# @title Website version: Fig. 7 with scale buttons and the high-inflation countries
# Step 1: every country of the list HIGH, with the title of the default view
fig = inflation_paths(HIGH, "ratio")
fig.update_layout(
    title=inflation_paths(("Mexico", "Nigeria", "Venezuela"), "ratio").layout.title
)
# Step 2: the textbook's three drawn, the others in the legend; Bolivia, a
# hyperinflation of Fig. 6, is added last, for comparison
fig.add_trace(inflation_paths(("Bolivia",), "ratio").data[0])
legend_only(fig, ["Mexico", "Nigeria", "Venezuela"])
hide_bolivia(fig)
# no 1960 in the bottom-left corner
fig.update_xaxes(tickvals=[1970, 1980, 1990, 2000, 2010, 2020])
# Step 3: buttons for a ratio or a linear scale
scale_buttons(fig, RATIO_TICKS, start="ratio")
```

```python
# kind: model
# Venezuela's inflation since 2016, and its years above 500 percent; `.dropna()`
# drops the years without a number
v = latam.set_index("year").Venezuela.dropna()
print("Venezuela:", v.loc[2016:].round(0).to_dict())
print("Years above 500%:", v.index[v > 500].tolist())
# the peaks of Mexico and Nigeria, and the number of hyperinflations
print(
    f"Mexico's peak: {latam.Mexico.max():.1f}% "
    f"in {latam.year[latam.Mexico.idxmax()]}; "
    f"Nigeria's peak: {latam.Nigeria.max():.1f}% "
    f"in {latam.year[latam.Nigeria.idxmax()]}"
)
print(f"Economies with at least one year above 500% (cleaned panel): {len(HYPER)}")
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
price_rise = (1 + 0.0799) * (1 + 0.0413) * (1 + 0.0295)    # P_2024 / P_2021
on_target = 1.02 ** 3                                        # three years at 2%
print(f"Price level: +{100 * (price_rise - 1):.1f}% (on target: +{100 * (on_target - 1):.1f}%)")
print(f"Debt in 2021 dollars: {300000 / price_rise:,.0f} (on target: {300000 / on_target:,.0f})")
```

### Data-based problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
inflation_rows = pd.read_csv(DATA_URL + "inflation_panel.csv")
members = pd.read_csv(DATA_URL + "countries.csv")
oecd_inflation = inflation_rows[inflation_rows.country.isin(members.country[members.oecd])]
print(oecd_inflation.groupby("year").inflation.median().loc[2017:].round(2).to_dict())
for year in (2019, 2022):
    one_year = oecd_inflation[oecd_inflation.year == year]
    print(year, ":", (one_year.inflation > 5).sum(), "of", len(one_year), "members above 5%")
in_2022 = oecd_inflation[oecd_inflation.year == 2022].sort_values("inflation", ascending=False)
print(in_2022[["country", "inflation"]].head(4).round(1).to_string(index=False))
print(in_2022[["country", "inflation"]].tail(2).round(1).to_string(index=False))
print("Rank of the United States, from the top:", list(in_2022.country).index("United States") + 1)
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
rates_rows = pd.read_csv(DATA_URL + "interest_rates_panel.csv")
rates_2000_2019 = rates_rows[(rates_rows.year >= 2000) & (rates_rows.year <= 2019)]
averages = rates_2000_2019.groupby("country")[["short_rate", "inflation", "real_rate"]].mean()
print(len(averages), "economies")
print(f"Correlation: {averages.inflation.corr(averages.short_rate):.2f}")
slope, intercept = np.polyfit(averages.inflation, averages.short_rate, 1)
print(f"Slope {slope:.2f}, intercept {intercept:.2f}")
by_real_rate = averages.real_rate.sort_values()
print("Lowest:", by_real_rate.head(3).round(2).to_dict())
print("Highest:", by_real_rate.tail(3).round(2).to_dict())
same_rate = averages[averages.short_rate.round(2) == 1.69]
print(len(same_rate), "economies at 1.69%:", list(same_rate.index))
print(same_rate.sort_values("inflation")[["inflation", "real_rate"]].round(2))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
money_years = pd.read_csv(DATA_URL + "us_money_annual.csv").set_index("year")
money_years["velocity"] = money_years.nominal_gdp / money_years.m2
growth_rates = 100 * money_years[["m2", "nominal_gdp", "velocity"]].pct_change()
print(growth_rates.loc[2019:2025].round(2))
for year in (2020, 2023):
    m2_growth, gdp_growth, v_growth = growth_rates.loc[year] / 100
    print(f"{year}: shortcut {100 * (m2_growth + v_growth):.2f}%, exact {100 * ((1 + m2_growth) * (1 + v_growth) - 1):.2f}%, "
          f"nominal GDP {100 * gdp_growth:.2f}%")
cpi_years = pd.read_csv(DATA_URL + "us_cpi.csv").set_index("year").cpi
for name, series in (("M2", money_years.m2), ("nominal GDP", money_years.nominal_gdp),
                     ("velocity", money_years.velocity), ("CPI", cpi_years)):
    print(f"{name}: {100 * (series[2025] / series[2019] - 1):+.1f}% from 2019 to 2025")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
inflation_rows = pd.read_csv(DATA_URL + "inflation_panel.csv")
since_1990 = inflation_rows[inflation_rows.year >= 1990].copy()
since_1990["gross"] = 1 + since_1990.inflation / 100
venezuela = since_1990[since_1990.country == "Venezuela"]
price_factor = venezuela.gross.prod()
print(f"Venezuela {venezuela.year.min()}-{venezuela.year.max()} ({len(venezuela)} years): "
      f"arithmetic {venezuela.inflation.mean():,.1f}%, compound {100 * (price_factor ** (1 / len(venezuela)) - 1):.1f}%, "
      f"prices x {price_factor:.2g}")
by_country = since_1990.groupby("country")
averages_1990 = pd.DataFrame({"arithmetic": by_country.inflation.mean(),
                              "compound": 100 * (by_country.gross.prod() ** (1 / by_country.gross.count()) - 1)})
averages_1990["compound rank"] = averages_1990.compound.rank(ascending=False)
print(averages_1990.sort_values("arithmetic", ascending=False).head(5).round(1))
```

### Modeling problems

```python
# kind: widget
def target_calculator(g_M=11.0, g_Y=7.0, g_V=0.0):
    """Practice: inflation from equation (5), pi = g_M + g_V - g_Y, against a 4% target with a 2-6% band."""
    money = np.linspace(0, 25, 101)
    pi = qt_inflation(g_M, g_Y, g_V)
    exact = 100 * ((1 + g_M / 100) * (1 + g_V / 100) / (1 + g_Y / 100) - 1)
    fig = go.Figure()
    fig.add_hrect(y0=2, y1=6, fillcolor=GREEN, opacity=0.15, line_width=0,
                  annotation_text="target 4%, band 2–6%", annotation_position="top left")
    fig.add_hline(y=4, line_dash="dash", line_color=GREEN)
    fig.add_trace(go.Scatter(x=money, y=qt_inflation(money, g_Y, g_V), mode="lines", name="π = g_M + g_V − g_Y",
                             line=dict(color=BLUE, width=3)))
    fig.add_trace(go.Scatter(x=[g_M], y=[pi], mode="markers", name="your money growth", marker=dict(color=TEAL, size=12)))
    where = "inside" if 2 <= pi <= 6 else "outside"
    fig.update_layout(title=f"g_M = {g_M:.1f}%: inflation {round(pi, 1) + 0.0:.1f}% (exact {round(exact, 1) + 0.0:.1f}%), "
                            f"{where} the 2–6% band",
                      xaxis=dict(title="Money growth g_M (percent a year)", range=[0, 25]),
                      yaxis=dict(title="Inflation π (percent)", range=[-10, 20], tickvals=[-5, 0, 5, 10, 15]),
                      legend=dict(x=0.99, y=0.02, xanchor="right", yanchor="bottom"))
    return fig


interact(target_calculator,
         g_M=FloatSlider(value=11, min=5, max=20, step=0.5, description="money growth g_M (percent)", style=WIDE),
         g_Y=FloatSlider(value=7, min=4, max=9, step=0.5, description="real GDP growth g_Y (percent)", style=WIDE),
         g_V=FloatSlider(value=0, min=-3, max=3, step=0.5, description="velocity growth g_V (percent)", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for velocity in (-2.5, -2.0, 0.0, 2.0, 2.5):
    shortcut_pi = qt_inflation(11, 7, g_V=velocity)                      # equation (5)
    exact_pi = 100 * (1.11 * (1 + velocity / 100) / 1.07 - 1)
    print(f"g_V = {velocity:+.1f}%: inflation {shortcut_pi:.1f}% (exact {exact_pi:.1f}%), "
          f"inside the band: {2 <= shortcut_pi <= 6}")
```

```python
# kind: widget
def saver_calculator(pi=8.0, tau=0.3, R=2.0):
    """Practice: after-tax real return (1 - tau) i - pi with i = R + pi (equation (7)), and with an indexed tax."""
    inflation = np.linspace(0, 16, 65)
    after = (1 - tau) * nominal_rate(R, pi) - pi                     # tax on nominal interest
    indexed = (1 - tau) * R                                          # tax on real interest only
    fig = go.Figure()
    fig.add_hline(y=0, line_dash="dash", line_color=GRAY)
    fig.add_trace(go.Scatter(x=inflation, y=(1 - tau) * nominal_rate(R, inflation) - inflation, mode="lines",
                             name="tax on nominal interest", line=dict(color=BLUE, width=3)))
    fig.add_trace(go.Scatter(x=[0, 16], y=[indexed, indexed], mode="lines", name="tax on real interest (indexed)",
                             line=dict(color=GREEN, width=3, dash="dash")))
    fig.add_trace(go.Scatter(x=[pi, pi], y=[after, indexed], mode="markers", name="at this inflation rate",
                             marker=dict(color=TEAL, size=11)))
    fig.update_layout(title=f"π = {pi:.1f}%: after-tax real return {round(after, 2) + 0.0:.2f}% (indexed {indexed:.2f}%), "
                            f"effective tax {100 * (R - after) / R:.0f}%",
                      xaxis=dict(title="Inflation π (percent)", range=[0, 16]),
                      yaxis=dict(title="After-tax real return (percent)", range=[-8, 5], tickvals=[-6, -4, -2, 0, 2, 4]),
                      legend=dict(orientation="h", y=-0.15, yanchor="top"))
    return fig


interact(saver_calculator,
         pi=FloatSlider(value=8, min=0.5, max=15, step=0.5, description="inflation π (percent)", style=WIDE),
         tau=FloatSlider(value=0.3, min=0.1, max=0.5, step=0.05, description="tax rate τ (share)", style=WIDE),
         R=FloatSlider(value=2, min=1, max=4, step=0.5, description="real rate R (percent)", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
tax_share, real_r = 0.3, 2
for infl in (2, 8):
    i_nominal = nominal_rate(real_r, infl)
    print(f"pi = {infl}%: after-tax real return {(1 - tax_share) * i_nominal - infl:+.2f}%, "
          f"tax per 100 dollars {tax_share * i_nominal:.2f} (indexed {tax_share * (i_nominal - infl):.2f})")
```

```python
# kind: widget
def press_calculator(sigma=3.0, V=12.0, a=0.0):
    """Practice: seigniorage 100 g / [V (1 + g)^(1 + a)] (equation (10), velocity V (1 + g)^a) and a deficit sigma."""
    g = np.geomspace(0.01, 200, 400)                               # money growth: 1% to 20,000% a year
    fig = go.Figure(go.Scatter(x=100 * g, y=100 * g / (V * (1 + g) ** (1 + a)), mode="lines",
                               name="seigniorage", line=dict(color=BLUE, width=3)))
    fig.add_hline(y=sigma, line_dash="dash", line_color=GREEN, annotation_text=f"deficit: {sigma:.1f}% of GDP",
                  annotation_position="top left")
    rising = np.geomspace(0.001, 200 if a == 0 else 1 / a, 2001)    # seigniorage rises up to g = 1/a
    revenue = 100 * rising / (V * (1 + rising) ** (1 + a))
    best = 100 / V if a == 0 else revenue[-1]                       # the ceiling 1/V, or the peak at g = 1/a
    if sigma <= revenue[-1]:
        needed = np.interp(sigma, revenue, rising)                  # read the rising curve backwards
        pi = 100 * ((1 + needed) / 1.03 - 1)                        # exact quantity theory, real growth 3%
        fig.add_trace(go.Scatter(x=[100 * needed], y=[sigma], mode="markers", name="deficit paid",
                                 marker=dict(color=TEAL, size=12)))
        title = f"Deficit {sigma:.1f}% of GDP: money growth {100 * needed:,.0f}%, inflation {pi:,.0f}% a year"
    else:
        title = f"A deficit of {sigma:.1f}% of GDP cannot be paid: the press raises at most {best:.2f}%"
    fig.update_layout(title=title, yaxis=dict(title="Seigniorage (percent of GDP)", range=[0, 14], tickvals=[2, 4, 6, 8, 10, 12]),
                      xaxis=dict(type="log", title="Money growth g_M (percent a year, ratio scale)",
                                 range=[0, np.log10(20000)], tickvals=[1, 10, 100, 1000, 10000]))
    return fig


interact(press_calculator, sigma=FloatSlider(value=3, min=0.5, max=8, step=0.5, description="deficit (percent of GDP)", style=WIDE),
         V=FloatSlider(value=12, min=8, max=20, step=2, description="velocity of currency V", style=WIDE),
         a=Dropdown(options=[0, 0.5, 1, 2], value=0, description="velocity response a", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for root in (1, -1):
    g_root = (0.64 - root * (0.64 ** 2 - 4 * 0.18 ** 2) ** 0.5) / (2 * 0.18)
    print(f"money growth {100 * g_root:.1f}%, inflation {100 * ((1 + g_root) / 1.03 - 1):.1f}%, "
          f"seigniorage {100 * g_root / (12 * (1 + g_root) ** 2):.2f}% of GDP")
```
