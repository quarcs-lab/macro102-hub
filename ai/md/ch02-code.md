# Code: 2. Measuring the Macroeconomy

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch02-measuring-the-macroeconomy.html

## Learning goals

## Model overview

### Production, expenditure and income

### Real GDP: quantity indexes and chain weighting

### Price indexes and inflation

### Comparing countries: exchange rates and purchasing power parity

## Model in code

### Setup

```python
# kind: folded
# @title Setup: libraries, chart colors and the data location
# Text after a "#" is a comment: Python ignores it, it is there for human readers.

# Step 1: load the libraries. `import` loads a library, a toolbox written by
# other people, and `as pd` gives pandas the short nickname pd, so the code stays short.
import numpy as np                    # numbers and arrays
import pandas as pd                   # data tables
import plotly.express as px           # quick charts from data tables
import plotly.graph_objects as go     # charts built piece by piece
import plotly.io as pio               # settings shared by every chart
# menus, buttons and sliders for the interactive figures
from ipywidgets import interact, ToggleButtons, Dropdown, SelectMultiple, FloatSlider, IntSlider

# Step 2: one light blue/green look for every chart
BLUE, TEAL, GREEN, GRAY = "#16528c", "#008070", "#7fb23a", "#8a96a3"
pio.templates.default = "plotly_white"
# the same chart size in Colab and on the website
pio.templates["plotly_white"].layout.update(width=860, height=480)
px.defaults.color_discrete_sequence = [BLUE, TEAL, GREEN, "#5aa0d8", "#0b4f47", "#e0a33b"]
WIDE = {"description_width": "initial"}         # show the full widget labels

# Step 3, Colab only: let Plotly charts appear inside the interactive widgets.
# `try` runs the indented lines; if the import fails (we are not in Colab),
# `except` skips them.
try:
    import google.colab
    google.colab.output.enable_custom_widget_manager()
except ImportError:
    pass                                        # not running in Colab: nothing to do

# Step 4: the data files of this chapter live in the book's GitHub repository
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch02/"
```

```python
# kind: folded
# @title Helper for the website versions (run this cell; you do not need to read it)
def slider_figure(make_figure, name, values, start, label=None):
    """Join precomputed versions of a figure with one slider (the website cannot run Python).

    Arguments
        make_figure : the function that draws the figure, e.g. changes_chart
        name        : the argument the slider moves, e.g. "base_year"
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
    """One line per country of a long table, leaving out the countries in `skip`.

    Arguments
        data    : a long table with one row per country and year (columns country, x, y)
        y       : the column to draw
        skip    : the countries to leave out
        x       : the column on the horizontal axis
        fmt     : the number format of the hover text, e.g. ".1f"
        markers : True to draw a dot at every point of the line
    Returns
        a dictionary: each country's name and its list of traces (one line in its color)
    """
    # Step 1: go through the table one country at a time
    extra = {}
    for name, part in data.groupby("country"):
        if name not in skip:
            # Step 2: one line for this country, in its COLORS color, with hover text
            extra[name] = [go.Scatter(x=part[x], y=part[y], name=name,
                                      mode="lines+markers" if markers else "lines",
                                      line=dict(color=COLORS[name], width=2),
                                      hovertemplate=f"<b>{name}</b><br>%{{x}}: %{{y:{fmt}}}<extra></extra>")]
    return extra


def country_menu(fig, extra, countries):
    """Add the extra countries' lines hidden, and a menu that shows one group of them.

    The groups are the G7, the G20, the OECD and each world region. The traces already in
    fig (the textbook's) stay as they are, and the slider steps only switch those.

    Arguments
        fig       : a Plotly figure with the textbook's countries
        extra     : the other countries' lines, from country_traces
        countries : a table with one row per country (columns country, region, g7, g20, oecd)
    Returns
        the same figure, with the extra lines hidden and the group menu above the plot
    """
    # Step 1: add every extra line, hidden, and remember whose line it is
    n = len(fig.data)                           # the number of textbook traces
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
    # Step 3: one button per group; each switches only the extra lines, `rest`
    rest, autoscale = list(range(n, len(fig.data))), {"yaxis.autorange": True}
    buttons = [dict(label="Textbook only", method="update",
                    args=[{"visible": [False] * len(owner)}, autoscale, rest])]
    for label, members in groups.items():
        visible = [o in set(members) for o in owner]
        # leave out a group with no country in the data
        if any(visible):
            buttons.append(dict(label=f"+ {label} ({sum(visible)})", method="update",
                                args=[{"visible": visible}, autoscale, rest]))
    # Step 4: put the menu above the plot, at the right
    menu = dict(type="dropdown", buttons=buttons, active=0, x=1, xanchor="right", y=1.02, yanchor="bottom")
    fig.update_layout(updatemenus=list(fig.layout.updatemenus) + [menu], margin=dict(t=110))
    # Step 5: make every slider step switch only the textbook traces, the first n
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
    """Like slider_figure, but with a dropdown menu: one precomputed figure per value.

    Arguments
        make_figure : the function that draws the figure, e.g. composition_chart
        name        : the argument the menu sets, e.g. "country"
        values      : the values of that argument to precompute (e.g. the countries)
        start       : the value shown first
    Returns
        one Plotly figure with all versions and a menu that shows one at a time
    """
    # Step 1: draw the figure once for every value
    figures = [make_figure(**{name: v}) for v in values]
    fig = go.Figure(layout=figures[values.index(start)].layout)
    # Step 2: copy every trace into one figure; only the start value's are visible
    owner = []
    for i, f in enumerate(figures):
        for trace in f.data:
            trace.visible = (values[i] == start)
            fig.add_trace(trace)
            owner.append(i)
    # Step 3: one menu entry per value: its traces, title, labels, shapes and axes
    buttons = []
    for i, f in enumerate(figures):
        layout = {"title": f.layout.title.to_plotly_json(),
                  "annotations": [a.to_plotly_json() for a in f.layout.annotations],
                  "shapes": [s.to_plotly_json() for s in f.layout.shapes],
                  "yaxis": f.layout.yaxis.to_plotly_json(),
                  "xaxis": f.layout.xaxis.to_plotly_json()}
        # a second vertical axis (Fig. 2)
        if "yaxis2" in f.layout.to_plotly_json():
            layout["yaxis2"] = f.layout.yaxis2.to_plotly_json()
        buttons.append(dict(label=str(values[i]), method="update",
                            args=[{"visible": [o == i for o in owner]}, layout]))
    # Step 4: put the menu above the plot, at the right
    menu = dict(type="dropdown", buttons=buttons, active=values.index(start), x=1, xanchor="right", y=1.02,
                yanchor="bottom")
    fig.update_layout(updatemenus=[menu], margin=dict(t=110))
    return fig
```

### The model as functions

```python
# kind: model
# `def` creates a function. Its inputs are the arguments in parentheses, and
# `return` gives back the result. The text in triple quotes describes the function.
def share(part, total):
    """Share of a part in a total, in percent.

    Tables 2.1 and 2.2, and the shares of equation (2):  share = 100 * part / total

    Arguments
        part  : the part, e.g. consumption or compensation
        total : the total, e.g. GDP
    Returns
        the share of the part in the total, in percent
    """
    return 100 * part / total


def gdp_value(prices, quantities):
    """Value of production: price times quantity, added over all goods.

    Equation (4) and the indexes of equation (5) use it:  value = sum over i of p_i * q_i
    With each year's own prices it is nominal GDP; with fixed prices, real GDP.

    Arguments
        prices     : the price of each good, p_i
        quantities : the quantity of each good, q_i
    Returns
        the value of production, in dollars
    """
    # multiply good by good; `.sum()` adds up all the values of a column or a row
    return (prices * quantities).sum()


def chain_growth(g_laspeyres, g_paasche):
    """Chain-weighted growth of real GDP.

    Equation (6):  g_chain = (g_L + g_P) / 2

    Arguments
        g_laspeyres : the Laspeyres growth rate, g_L (at the starting prices)
        g_paasche   : the Paasche growth rate, g_P (at the ending prices)
    Returns
        the chain-weighted growth rate, g_chain
    """
    # the simple average of the two growth rates
    return (g_laspeyres + g_paasche) / 2
```

```python
# kind: model
def to_dollars(gdp_local, exchange_rate):
    """GDP in dollars at the market exchange rate.

    The first step of equation (8):  GDP in dollars = GDP in local currency / e

    Arguments
        gdp_local     : GDP in the local currency, e.g. trillions of yuan
        exchange_rate : the exchange rate e, units of local currency per dollar
    Returns
        GDP in dollars
    """
    return gdp_local / exchange_rate


def at_common_prices(gdp_dollars, relative_price_level):
    """Real GDP at U.S. prices.

    Equation (8):  real GDP at U.S. prices = GDP in dollars / (price level / U.S. price level)

    Arguments
        gdp_dollars          : GDP in dollars, from to_dollars
        relative_price_level : the country's price level relative to the U.S. (U.S. = 1)
    Returns
        real GDP at U.S. prices, in dollars
    """
    # where goods are cheap (a relative price level below 1), the same dollars buy more
    return gdp_dollars / relative_price_level
```

### Checking the key results

```python
# kind: model
# Step 1: each producer's sales and purchases. `pd.Series({...})` builds one
# labeled column from a dictionary: the keys become the labels.
revenue = pd.Series({"farm": 40, "mill": 70, "bakery": 120})
# each buys the output of the one before
inputs = pd.Series({"farm": 0, "mill": 40, "bakery": 70})
# Step 2: value added; subtracting two Series subtracts the values with the same label
value_added = revenue - inputs
print(value_added)
# Step 3: equation (1): the sum of value added equals the final sales
print(f"Sum of value added:   ${value_added.sum()}")
print(f"Final sales (bread):  ${revenue['bakery']}")
print(f"Sum of all revenues:  ${revenue.sum()}   (counts the grain three times and the flour twice)")
```

```python
# kind: model
# Step 1: Islandia's income in one year, in billions
gdi, taxes, proprietors, compensation = 100.0, 7.0, 9.0, 54.0
# Step 2: the labor share in two ways
theta = compensation / (gdi - taxes - proprietors)                  # equation (3)
# proprietors' income split by theta
split = (compensation + theta * proprietors) / (gdi - taxes)
# Step 3: both give the same share; compensation / GDI alone is too low
print(f"Labor share, equation (3):                 {theta:.4f}")
print(f"Labor share with proprietors split:        {split:.4f}")
print(f"Simple share, compensation / GDI:          {compensation / gdi:.4f}   (lower)")
```

```python
# kind: model
# Prices and quantities of the two goods, one row per year.
# `pd.DataFrame({...}, index=[...])` builds a table from a dictionary: each key
# becomes a column, and the `index` gives the row labels.
prices = pd.DataFrame({"apples": [1, 2, 3], "computers": [900, 1000, 1000]}, index=[2025, 2026, 2027])
quantities = pd.DataFrame({"apples": [500, 500, 550], "computers": [5, 5, 6]}, index=[2025, 2026, 2027])
prices
```

```python
# kind: model
# Step 1: nominal GDP, each year at its own prices. `prices.loc[2026]` picks the
# row for 2026. An f-string, f"... {x:,.0f}", puts a value into the text: ","
# adds thousands separators, ".0f" shows no decimals, ".1%" a percentage.
for year in [2025, 2026, 2027]:
    print(f"Nominal GDP in {year}: ${gdp_value(prices.loc[year], quantities.loc[year]):,.0f}")

# Step 2: growth 2026-2027, nominal and at fixed prices; multiplying two rows,
# `prices.loc[2026] * quantities.loc[2027]`, multiplies the matching columns
g_nominal = gdp_value(prices.loc[2027], quantities.loc[2027]) / gdp_value(prices.loc[2026], quantities.loc[2026]) - 1
# Laspeyres: at the 2026 prices; Paasche: at the 2027 prices
g_laspeyres = gdp_value(prices.loc[2026], quantities.loc[2027]) / gdp_value(prices.loc[2026], quantities.loc[2026]) - 1
g_paasche = gdp_value(prices.loc[2027], quantities.loc[2027]) / gdp_value(prices.loc[2027], quantities.loc[2026]) - 1
g_chain = chain_growth(g_laspeyres, g_paasche)              # equation (6)
# Step 3: the numbers of Table 2.4
print(f"Real GDP in 2027 at 2026 prices: ${gdp_value(prices.loc[2026], quantities.loc[2027]):,.0f}")
print(f"Real GDP in 2026 at 2027 prices: ${gdp_value(prices.loc[2027], quantities.loc[2026]):,.0f}")
print(f"Growth 2026-2027: nominal {g_nominal:.1%}, Laspeyres {g_laspeyres:.1%}, "
      f"Paasche {g_paasche:.1%}, chain-weighted {g_chain:.1%}")
# Step 4: chained real GDP in 2026, going back one year from 2027 (nominal GDP $7,650)
print(f"Chained real GDP in 2026, benchmarked to 2027: ${7650 / (1 + g_chain):,.0f}")
# the rule of thumb of equation (7)
print(f"Inflation (nominal growth minus real growth):  {g_nominal - g_chain:.1%}")
```

```python
# kind: model
# Step 1: prices and quantities of the two years, and the spending shares
p0, p1 = prices.loc[2026], prices.loc[2027]
q0, q1 = quantities.loc[2026], quantities.loc[2027]
s0 = p0 * q0 / gdp_value(p0, q0)                 # spending shares in 2026
s1 = p1 * q1 / gdp_value(p1, q1)                 # spending shares in 2027
growth_i = q1 / q0 - 1                           # growth of each good's quantity
# Step 2: equation (5), both sides for each index
print(f"Shares of computers: {s0['computers']:.3f} in 2026, {s1['computers']:.3f} in 2027")
print(f"Laspeyres: direct {g_laspeyres:.4%}   share-weighted average {(s0 * growth_i).sum():.4%}")
print(f"Paasche:   direct {g_paasche:.4%}   harmonic form          {1 / (s1 / (1 + growth_i)).sum() - 1:.4%}")
# Step 3: every price 50% higher, so relative prices are unchanged
p_scaled = 1.5 * p0
g_scaled = gdp_value(p_scaled, q1) / gdp_value(p_scaled, q0) - 1
print(f"Paasche when all prices rise by the same factor: {g_scaled:.4%} (= Laspeyres)")
```

```python
# kind: model
# Step 1: the price indexes; `x ** 0.5` is the square root of x (Fisher)
price_laspeyres = gdp_value(p1, q0) / gdp_value(p0, q0)
price_paasche = gdp_value(p1, q1) / gdp_value(p0, q1)
price_fisher = (price_laspeyres * price_paasche) ** 0.5
g_fisher = ((1 + g_laspeyres) * (1 + g_paasche)) ** 0.5 - 1
# Step 2: each price index times the matching quantity index gives nominal growth
print(f"Nominal growth factor:                     {1 + g_nominal:.5f}")
print(f"Paasche price x Laspeyres quantity:        {price_paasche * (1 + g_laspeyres):.5f}")
print(f"Laspeyres price x Paasche quantity:        {price_laspeyres * (1 + g_paasche):.5f}")
print(f"Fisher price x Fisher quantity:            {price_fisher * (1 + g_fisher):.5f}")
print(f"Real growth: chain-weighted {g_chain:.4%}, Fisher {g_fisher:.4%}")
# Step 3: exact inflation, (1 + pi) = (1 + nominal growth) / (1 + real growth)
exact = (1 + g_nominal) / (1 + g_chain) - 1
print(f"Inflation: rule of thumb {g_nominal - g_chain:.2%}, exact {exact:.2%}, "
      f"Fisher price index {price_fisher - 1:.2%}")
# Step 4: the cross term pi * g that equation (7) leaves out
print(f"Cross term pi x g: {exact * g_chain:.2%}  ->  {exact:.2%} + {g_chain:.2%} + {exact * g_chain:.2%} "
      f"= {exact + g_chain + exact * g_chain:.2%}")
```

```python
# kind: model
# Step 1: 1% a quarter, compounded over four quarters
quarterly = 0.01
print(f"1% a quarter, compounded: {(1 + quarterly) ** 4 - 1:.4%} a year (simple rule: {4 * quarterly:.0%})")
# Step 2: the average annual growth rate when prices double in 10 years
g_bar = 2 ** (1 / 10) - 1
print(f"Prices double in 10 years: average growth {g_bar:.3%} a year")
print(f"Check: (1 + {g_bar:.5f})^10 = {(1 + g_bar) ** 10:.4f}")
```

```python
# kind: model
# China's GDP in dollars, then at U.S. prices, equation (8)
# 95.1 trillion yuan, 6.91 yuan per dollar (2019)
china_dollars = to_dollars(95.1, 6.91)
# goods in China cost 68.4% of U.S. prices
china_ppp = at_common_prices(china_dollars, 0.684)
# both as a share of U.S. GDP, $20.6 trillion
print(f"China at the exchange rate: ${china_dollars:.1f} trillion, {china_dollars / 20.6:.0%} of U.S. GDP")
print(f"China at common prices:     ${china_ppp:.1f} trillion, {china_ppp / 20.6:.0%} of U.S. GDP")
```

```python
# kind: model
# Step 1: the PPP shortcut, yuan that buy what one dollar buys in the U.S.
ppp = 6.91 * 0.684
print(f"PPP factor: {ppp:.3f} yuan per dollar; 95.1 / PPP = ${95.1 / ppp:.2f} trillion (= {china_ppp:.2f})")
# Step 2: the log split of the gap; `np.log` is the natural logarithm
gap_exchange, gap_prices = np.log(china_dollars / 20.6), np.log(0.684)
print(f"Log gap at the exchange rate {gap_exchange:.4f} - log relative price level {gap_prices:.4f} "
      f"= {gap_exchange - gap_prices:.4f};  log gap at common prices {np.log(china_ppp / 20.6):.4f}")
# Step 3: the yuan weakens by 1 percent
e_new = 6.91 * 1.01
dollars_new = to_dollars(95.1, e_new)
# China's relative price level falls with e
ppp_new = at_common_prices(dollars_new, ppp / e_new)
print(f"1% weaker yuan: GDP in dollars {dollars_new / china_dollars - 1:+.2%}, "
      f"at common prices {ppp_new / china_ppp - 1:+.2%}")
```

## Who buys GDP: the expenditure side

### Fig. 1: Composition of U.S. GDP

```python
# kind: model
# Load the data of Fig. 1. `pd.read_csv` reads a data file into a table (a
# DataFrame); `.tail()` shows its last five rows
shares = pd.read_csv(DATA_URL + "fig2-1.csv")
shares.tail()
```

```python
# kind: model
# Equation (2): the four shares of GDP must add up to 100 percent in every year
total = (
    shares.consumption_share
    + shares.investment_share
    + shares.government_share
    + shares.net_exports_share
)
print(
    "C + I + G + NX, as a percent of GDP: "
    f"between {total.min():.2f} and {total.max():.2f}"
)
```

```python
# kind: model
# The long table of Fig. 1: one row per component and year.
# Step 1: a readable name for each share column
NAMES = {
    "net_exports_share": "Net exports",
    "consumption_share": "Consumption",
    "investment_share": "Investment",
    "government_share": "Government purchases",
}
# Step 2: `.melt(id_vars="year")` turns the share columns into rows: the old column
# names go into a new column (`var_name`) and the numbers into another (`value_name`)
long = shares.melt(id_vars="year", var_name="series", value_name="share")
# Step 3: `.map(NAMES)` replaces each column name with its readable name, using the
# dictionary NAMES
long["component"] = long.series.map(NAMES)
long.head()
```

```python
# kind: model
# Load the World Bank's four shares for every country, and the list of countries
# with their region and their groups (G7, G20, OECD)
world = pd.read_csv(DATA_URL + "expenditure_world.csv")
countries = pd.read_csv(DATA_URL + "countries.csv")
# `world[world.country == "China"]` keeps only the rows where the condition is true
world[world.country == "China"].tail(3)
```

```python
# kind: model
# The U.S. investment and government shares in the two sources, side by side.
# `.set_index("year")` uses the years as row labels
bea = shares.set_index("year")
wb = world[world.country == "United States"].set_index("year")
# `pd.DataFrame({...})` builds a table from several columns, whose rows are matched
# by year; `.loc[[1970, 2000, 2024]]` keeps three years
pd.DataFrame(
    {
        "I, BEA": bea.investment_share,
        "I, World Bank": wb.investment,
        "G, BEA": bea.government_share,
        "G, World Bank": wb.government,
    }
).loc[[1970, 2000, 2024]].round(1)
```

```python
# kind: model
# The World Bank's column names, and the readable names we give them
WB_NAMES = {
    "consumption": "Consumption",
    "investment": "Investment",
    "government": "Government purchases",
    "net_exports": "Net exports",
}
BEA = "United States (BEA)"            # the menu entry for the BEA's U.S. data


def composition_data(country=BEA):
    """The expenditure shares of one country, as a long table (Fig. 1).

    The four shares of equation (2): C, I, G and NX as a percent of GDP, one row per
    component and year.

    Arguments
        country : BEA for the BEA's U.S. data, or a country of the World Bank file
    Returns
        a table with the columns year, share and component
    """
    # the BEA's U.S. data: the long table built above
    if country == BEA:
        return long
    # another country: its World Bank shares, made long in the same way
    data = world[world.country == country].melt(
        id_vars="year",
        value_vars=list(WB_NAMES),
        value_name="share",
    )
    data["component"] = data.variable.map(WB_NAMES)
    return data
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, the composition of GDP
# the order of the stack, from the bottom up, and a fixed color for each component
ORDER = ["Net exports", "Consumption", "Investment", "Government purchases"]
COLORS_GDP = {
    "Net exports": "#e0a33b",
    "Consumption": "#5aa0d8",
    "Investment": GREEN,
    "Government purchases": TEAL,
}
LABELS = {"year": "Year", "share": "Percent of GDP", "component": "Component"}


def composition_chart(style="stacked areas", country=BEA):
    """The expenditure shares of GDP, stacked or as separate lines.

    Draws Fig. 1 (inspired by Fig. 2.1 in Jones): the BEA's U.S. data, or the World
    Bank's data for any other country.

    Arguments
        style   : "stacked areas" or "separate lines"
        country : BEA for the BEA's U.S. data, or a country of the World Bank file
    Returns
        a Plotly figure
    """
    # Step 1: the data (composition_data) and the title
    data = composition_data(country)
    title = (
        "Since 1950: consumption ≈ 64%, government ≈ 20%, "
        "investment ≈ 17% of U.S. GDP"
    )
    if country != BEA:
        title = f"Composition of GDP in {country} (World Bank definitions)"

    # Step 2: `px.area` stacks the areas in the order of `category_orders`, and
    # `px.line` draws one line per component instead
    if style == "stacked areas":
        draw = px.area
    else:
        draw = px.line
    fig = draw(
        data,
        x="year",
        y="share",
        color="component",
        color_discrete_map=COLORS_GDP,         # a fixed color for each component
        category_orders={"component": ORDER},
        labels=LABELS,
        title=title,
    )
    # a dashed line at zero: below it, net exports are negative
    fig.add_hline(y=0, line_dash="dash", line_color="black", line_width=1)

    # Step 3: the axes grow in steps of 10 points for countries with unusual shares.
    # `data.groupby("year").share.sum()` adds up the four shares within each year
    # (the top of the stack), and `max(a, b)` is the larger of two numbers
    top = max(data.groupby("year").share.sum().max(), data.share.max())
    # `np.floor` and `np.ceil` round down and up, so `10 * np.ceil(x / 10)` is the
    # next multiple of 10 above x
    low = min(-10, 10 * np.floor(data.share.min() / 10))
    high = max(100, 10 * np.ceil(top / 10))
    fig.update_xaxes(range=[data.year.min(), 2025])
    fig.update_yaxes(range=[low, high])
    return fig
```

```python
# kind: widget
# Fig. 1 with buttons and a menu. `interact` draws the figure again whenever you
# change a widget. `ToggleButtons` is a row of buttons, one per option, and a
# `Dropdown` is a menu from which you choose one entry. The `;` at the end only
# hides an extra line of text.
interact(
    composition_chart,
    style=ToggleButtons(options=["stacked areas", "separate lines"],
                        description="chart", style=WIDE),
    country=Dropdown(options=[BEA] + sorted(world.country.unique()), value=BEA,
                     description="country"),
);
```

```python
# kind: website
# @title Website version: Fig. 1 with buttons for the style and a menu of countries
# Step 1: one precomputed figure per country of the G20 or the OECD, in a menu.
# `countries.g20 | countries.oecd` keeps the members of either group
members = countries[countries.g20 | countries.oecd].country
fig = dropdown_figure(
    composition_chart,
    "country",
    # those with data, and Bolivia last
    [BEA] + sorted(set(members) & set(world.country)) + ["Bolivia"],
    start=BEA,
)
# tag Bolivia's areas, the last ones; the menu draws them when chosen
for trace in fig.data[-len(composition_chart(country="Bolivia").data):]:
    trace.meta = "BOL"
# Step 2: two buttons switch the style: a "stackgroup" stacks the areas, None
# draws separate lines
fig.update_layout(
    updatemenus=list(fig.layout.updatemenus)
    + [
        dict(
            type="buttons",
            direction="right",
            x=0,
            xanchor="left",
            y=1.02,
            yanchor="bottom",
            buttons=[
                dict(label="stacked areas", method="restyle",
                     args=[{"stackgroup": "1"}]),
                dict(label="separate lines", method="restyle",
                     args=[{"stackgroup": None}]),
            ],
        )
    ]
)
fig
```

```python
# kind: model
# Averages and extremes of the four shares.
# `by_year.loc[1950:]` keeps the rows from 1950 on
by_year = shares.set_index("year")
print("Average shares, 1950-2025 (percent):")
print(by_year.loc[1950:].mean().round(1))
# `.idxmax()` returns the row label (here the year) of the largest value, and
# `.idxmin()` that of the smallest
print(
    f"Government purchases peaked at {by_year.government_share.max():.1f}% "
    f"in {by_year.government_share.idxmax()}"
)
print(
    f"Investment fell to {by_year.investment_share.min():.1f}% "
    f"in {by_year.investment_share.idxmin()}"
)
print(
    f"Deepest trade deficit: {by_year.net_exports_share.min():.1f}% "
    f"in {by_year.net_exports_share.idxmin()}"
)
# the latest year with positive net exports
print(
    "Last year with a trade surplus: "
    f"{by_year[by_year.net_exports_share > 0].index.max()}"
)
```

```python
# kind: model
# Load the national accounts lines, in billions of current dollars, one row per year
nipa = pd.read_csv(DATA_URL + "nipa_annual.csv").set_index("year")
nipa.loc[2022]
```

```python
# kind: model
# The lines of Table 2.1: each column of nipa and its label in the table
EXPENDITURE = {
    "gdp": "Gross domestic product",
    "consumption": "Personal consumption expenditures",
    "motor_vehicles": "   Motor vehicles and parts",
    "food": "   Food",
    "housing": "   Housing",
    "medical": "   Medical care",
    "investment": "Gross private domestic investment",
    "structures": "   Structures (nonresidential)",
    "equipment": "   Equipment",
    "ipp": "   Intellectual property products",
    "residential": "   Residential",
    "government": "Government purchases",
    "defense": "   National defense",
    "net_exports": "Net exports of goods and services",
    "exports": "   Exports",
    "imports": "   Imports",
}
```

```python
# kind: model
def expenditure_table(year):
    """Table 2.1: the expenditure approach to U.S. GDP in one year.

    Each line in trillions of dollars, as a share of GDP (equation 2), and per person.

    Arguments
        year : the year of the table, e.g. 2022
    Returns
        a table with one row per line of EXPENDITURE, rounded to one decimal
    """
    # Step 1: the lines of that year, in billions of dollars
    row = nipa.loc[year, list(EXPENDITURE)]
    # Step 2: three columns; population is in thousands
    table = pd.DataFrame(
        {
            "Trillions of dollars": row / 1000,
            "Share of GDP (percent)": share(row, row["gdp"]),
            "Per person (dollars)": row * 1_000_000 / nipa.loc[year, "population"],
        }
    )
    # Step 3: the readable labels as row labels
    table.index = list(EXPENDITURE.values())
    return table.round(1)
```

```python
# kind: model
# Table 2.1 for 2022, with the textbook's shares in a last column
table_2022 = expenditure_table(2022)
table_2022["Textbook share"] = [
    100.0, 68.2, 2.7, 5.1, 11.8, 10.6, 18.0, 2.4,
    5.1, 5.5, 4.3, 17.3, 3.5, -3.9, 11.8, 15.7,
]
table_2022
```

```python
# kind: model
# GDP in 2022 in trillions of dollars, against the textbook's $25.5 trillion
gdp_2022 = nipa.loc[2022, "gdp"] / 1000
print(
    f"GDP in 2022: ${gdp_2022:.2f} trillion in our data, "
    "$25.5 trillion in the textbook "
    f"({gdp_2022 / 25.5 - 1:.1%} higher)"
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 2: Expenditure shares of U.S. GDP

```python
# kind: model
# Load the data of Fig. 2, and give the share columns short, readable names:
# `.rename(columns={...})` renames the columns with a dictionary, old -> new
recent = pd.read_csv(DATA_URL + "fig2-2.csv")
recent = recent.rename(
    columns={
        "consumption_share": "Consumption",
        "investment_share": "Investment",
        "government_share": "Government purchases",
        "net_exports_share": "Net exports",
    }
)
recent.head()
```

```python
# kind: model
def shares_data(country=BEA):
    """The expenditure shares of one country since 1970 (Fig. 2).

    The shares of equation (2), C, I, G and NX as a percent of GDP, one row per year.

    Arguments
        country : BEA for the BEA's U.S. data, or a country of the World Bank file
    Returns
        data        : one row per year, one column per component
        first, last : the first and the last row of data
    """
    # Step 1: the BEA's U.S. data, or the World Bank's data from 1970 on;
    # `.rename(columns=WB_NAMES)` gives the World Bank's columns our names
    data = recent
    if country != BEA:
        data = world[(world.country == country) & (world.year >= 1970)].rename(
            columns=WB_NAMES
        )
    # Step 2: `data.iloc[0]` is the first row and `data.iloc[-1]` the last
    first, last = data.iloc[0], data.iloc[-1]
    return data, first, last
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, the two vertical axes
def shares_layout(fig, data):
    """The two vertical axes of Fig. 2, the legend and the years.

    The left axis (I, G, NX) and the right axis (consumption) widen in steps of 10
    points when a country's shares do not fit.

    Arguments
        fig  : the figure of Fig. 2
        data : the shares drawn (shares_data)
    """
    # Step 1: the ranges, in steps of 10 points (`np.floor` and `np.ceil`, Fig. 1)
    others = data[["Government purchases", "Investment", "Net exports"]]
    low = min(-6, 10 * np.floor(others.min().min() / 10))
    high = max(46, 10 * np.ceil(others.max().max() / 10) + 20)
    c_low = min(36, 10 * np.floor(data.Consumption.min() / 10) - 30)
    c_high = max(70, 10 * np.ceil(data.Consumption.max() / 10))
    # Step 2: `a if condition else b` picks a when the condition is true: the
    # textbook's ticks for the U.S. ranges, Plotly's own otherwise.
    # `overlaying="y"` puts the second axis on top of the first one, and
    # `side="right"` puts its labels on the right; `fig.update_layout` sets them all
    fig.update_layout(
        yaxis=dict(
            range=[low, high],
            tickvals=[0, 5, 10, 15, 20, 25] if high == 46 else None,
        ),
        yaxis2=dict(
            title="Consumption (percent of GDP)",
            overlaying="y",
            side="right",
            range=[c_low, c_high],
            tickvals=[60, 64, 68] if c_low == 36 else None,
            showgrid=False,
        ),
        legend=dict(x=1.1),            # the legend clear of the right axis
        xaxis=dict(range=[1969, 2026]),
    )
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, the expenditure shares since 1970
def shares_chart(country=BEA):
    """The expenditure shares since 1970, with consumption on the right axis.

    Draws Fig. 2 (inspired by Fig. 2.2 in Jones): the BEA's U.S. data, or the World
    Bank's data for any other country.

    Arguments
        country : BEA for the BEA's U.S. data, or a country of the World Bank file
    Returns
        a Plotly figure
    """
    # Step 1: the data (shares_data); did the consumption share rise or fall?
    data, first, last = shares_data(country)
    verb = "rose" if last.Consumption > first.Consumption else "fell"

    # Step 2: `px.line` with a list of columns as `y` draws one line per column
    fig = px.line(
        data,
        x="year",
        y=["Government purchases", "Investment", "Net exports"],
        color_discrete_sequence=[TEAL, GREEN, "#e0a33b"],
        labels={
            "year": "Year",
            "value": "Share of GDP (percent)",
            "variable": "Component",
        },
        title=(
            f"{country}: consumption {verb} from {first.Consumption:.0f}% "
            f"to {last.Consumption:.0f}% of GDP, {first.year:.0f}–{last.year:.0f}"
        ),
    )
    # Step 3: `fig.add_trace(go.Scatter(...))` adds one more line, consumption, and
    # `yaxis="y2"` attaches it to a second vertical axis
    fig.add_trace(
        go.Scatter(
            x=data.year,
            y=data.Consumption,
            name="Consumption (right axis)",
            line=dict(color=BLUE, width=3),
            yaxis="y2",
        )
    )
    fig.add_hline(y=0, line_dash="dash", line_color="black", line_width=1)
    # Step 4: the two vertical axes (shares_layout)
    shares_layout(fig, data)
    return fig
```

```python
# kind: widget
# Fig. 2 with a menu of the countries that have World Bank data since 1970
since_1970 = world[world.year >= 1970]
interact(
    shares_chart,
    country=Dropdown(options=[BEA] + sorted(since_1970.country.unique()), value=BEA,
                     description="country"),
);
```

```python
# kind: website
# @title Website version: Fig. 2 with a menu of countries (the G20 and OECD members)
# one precomputed figure per country of the G20 or the OECD, in a menu, and
# Bolivia last
fig = dropdown_figure(
    shares_chart,
    "country",
    [BEA] + sorted(set(members) & set(world.country)) + ["Bolivia"],
    start=BEA,
)
# tag Bolivia's lines, the last ones; the menu draws them when chosen
for trace in fig.data[-len(shares_chart("Bolivia").data):]:
    trace.meta = "BOL"
fig
```

```python
# kind: model
# The four shares in 1970 and 2025, and the change between them
wide = recent.set_index("year")
pd.DataFrame(
    {
        "1970": wide.loc[1970],
        "2025": wide.loc[2025],
        "change": wide.loc[2025] - wide.loc[1970],
    }
).round(1)
```

```python
# kind: model
def share_changes(base_year=1970):
    """The change in each expenditure share since a base year (Fig. 2, changes).

    change = share in year t - share in base_year, in percentage points. The four
    changes add up to zero, because the four shares always add up to 100.

    Arguments
        base_year : the year the changes are measured from
    Returns
        long_changes : one row per component and year, with its change since base_year
        change_2025  : the change of each share from base_year to 2025
    """
    # Step 1: `wide.loc[base_year:] - wide.loc[base_year]` subtracts one row from
    # every row, column by column. `.reset_index()` turns the year labels back into
    # an ordinary column, which `melt` and Plotly need
    changes = (wide.loc[base_year:] - wide.loc[base_year]).reset_index()
    # Step 2: from wide to long, one row per component and year
    long_changes = changes.melt(
        id_vars="year",
        var_name="component",
        value_name="change",
    )
    # Step 3: the four changes from base_year to 2025, for the title
    change_2025 = wide.loc[2025] - wide.loc[base_year]
    return long_changes, change_2025
```

```python
# kind: drawing
# @title Drawing code: Fig. 2 (changes), the change in each share since a base year
CHANGE_COLORS = {
    "Consumption": BLUE,
    "Investment": GREEN,
    "Government purchases": TEAL,
    "Net exports": "#e0a33b",
}


def changes_chart(base_year=1970):
    """The change in each expenditure share since base_year, in percentage points.

    Draws Fig. 2, second view (inspired by Fig. 2.2 in Jones).

    Arguments
        base_year : the year the changes are measured from
    Returns
        a Plotly figure
    """
    # Step 1: the changes (share_changes)
    long_changes, c = share_changes(base_year)
    # Step 2: one line per component, on fixed axes
    fig = px.line(
        long_changes,
        x="year",
        y="change",
        color="component",
        color_discrete_map=CHANGE_COLORS,
        range_x=[1970, 2025],
        range_y=[-8, 10],
        labels={
            "year": "Year",
            "change": f"Change since {base_year} (percentage points)",
            "component": "Component",
        },
    )
    fig.add_hline(y=0, line_dash="dash", line_color="black", line_width=1)
    # Step 3: the title reports the four changes to 2025
    fig.update_layout(
        title=(
            f"{base_year}–2025: C {c['Consumption']:+.1f}, I {c['Investment']:+.1f}, "
            f"G {c['Government purchases']:+.1f}, NX {c['Net exports']:+.1f} points"
        )
    )
    # Step 4: Bolivia's four changes (World Bank shares), dotted, in the legend
    # only, on the same axis (its largest changes go off the chart)
    bolivia = world[(world.country == "Bolivia") & (world.year >= base_year)]
    bolivia = bolivia.set_index("year")[list(WB_NAMES)].rename(columns=WB_NAMES)
    for component, values in (bolivia - bolivia.iloc[0]).items():
        fig.add_trace(
            go.Scatter(
                x=values.index,
                y=values,
                name=f"Bolivia: {component.lower()}",
                legendgroup="Bolivia",
                line=dict(color=CHANGE_COLORS[component], dash="dot"),
            )
        )
    return hide_bolivia(fig)
```

```python
# kind: widget
# Fig. 2 (changes) with a menu of base years
interact(
    changes_chart,
    base_year=Dropdown(options=[1970, 1980, 1990, 2000, 2010], value=1970,
                       description="base year", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 2 (changes) with a precomputed slider for the base year
# one picture per base year; the slider shows one at a time, and each keeps its
# own copy of Bolivia's lines in the legend only
fig = slider_figure(
    changes_chart,
    "base_year",
    [1970, 1980, 1990, 2000, 2010],     # the base years
    start=1970,
    label="base year",
)
hide_bolivia(fig)
```

```python
# kind: model
# Your turn: try it here

```

## Who earns GDP: labor's share

### Fig. 3: Labor's share of GDP

```python
# kind: model
# Load the data of Fig. 3: labor's share of GDP, one row per year
labor = pd.read_csv(DATA_URL + "fig2-3.csv")
labor.tail()
```

```python
# kind: model
# The labor share rebuilt from the national accounts lines (the equation above)
rebuilt = nipa.compensation / (
    nipa.gdi - nipa.taxes_less_subsidies - nipa.proprietors_income
)
print(
    f"Labor share in 2022: {rebuilt[2022]:.4f} rebuilt from nipa, "
    f"{labor[labor.year == 2022].labor_share.iloc[0]:.4f} in the figure file"
)
```

```python
# kind: model
# Load the Penn World Table's labor shares, one row per country and year
pwt = pd.read_csv(DATA_URL + "labor_share_world.csv")
# the U.S. series, with the years as row labels
us_pwt = pwt[pwt.country == "United States"].set_index("year").labor_share
print(f"{pwt.country.nunique()} countries, {pwt.year.min()}-{pwt.year.max()}")
print(
    f"U.S. 2019: {us_pwt[2019]:.3f} in the Penn World Table, "
    f"{labor.set_index('year').labor_share[2019]:.3f} in Fig. 3"
)
```

```python
# kind: drawing
# @title Drawing code: Figs. 3, 4 and 5, a color for every country
# Step 1: fixed colors for five countries
COLORS = {
    "United States": BLUE,
    "Germany": TEAL,
    "Japan": GREEN,
    "China": "#e0a33b",
    "United Kingdom": "#5aa0d8",
}
OTHER = px.colors.qualitative.Dark24        # 24 distinct colors for the other countries
# Step 2: `for i, name in enumerate(...)` hands over each name together with its
# position i (0, 1, 2, ...). `i % 24` is the remainder after dividing by 24, so
# the 24 colors repeat in turn; `if name not in COLORS:` skips the five above
for i, name in enumerate(countries.country):
    if name not in COLORS:
        COLORS[name] = OTHER[i % len(OTHER)]
```

```python
# kind: model
def labor_trend(start=1970):
    """The straight trend line through the U.S. labor share since start (Fig. 3).

    Least squares:  labor share = a + b * year, fitted to the years from start on.

    Arguments
        start : the first year of the trend
    Returns
        after     : the rows of the labor share from start on
        slope     : b, the change of the share per year (as a fraction)
        intercept : a
    """
    after = labor[labor.year >= start]
    # `np.polyfit(x, y, 1)` fits the best straight line y = a + b x through the
    # points (by least squares), and returns the slope b first, the intercept a second
    slope, intercept = np.polyfit(after.year, after.labor_share, 1)
    return after, slope, intercept
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, the lines of the chosen countries
def add_pwt_lines(fig, extra):
    """Add one line per chosen country of the Penn World Table to Fig. 3.

    Each country keeps its color from COLORS.

    Arguments
        fig   : the figure of Fig. 3
        extra : the rows of pwt for the chosen countries
    """
    # `for name, part in extra.groupby("country"):` hands over each country's name
    # and rows in turn, so each gets its own line
    for name, part in extra.groupby("country"):
        fig.add_trace(
            go.Scatter(
                x=part.year,
                y=part.labor_share,
                name=f"{name} (PWT)",
                line=dict(color=COLORS[name]),
            )
        )
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, labor's share of GDP
def labor_share_chart(start=1970, chosen=()):
    """Labor's share of GDP, 1950-2025, with a trend line from start.

    Draws Fig. 3 (inspired by Fig. 2.3 in Jones); other countries from the Penn World
    Table.

    Arguments
        start  : the first year of the trend line
        chosen : the countries to add, from the Penn World Table
    Returns
        a Plotly figure
    """
    # Step 1: the trend (labor_trend)
    after, slope, intercept = labor_trend(start)

    # Step 2: the U.S. labor share, a blue line with the area below it shaded
    fig = px.line(
        labor,
        x="year",
        y="labor_share",
        labels={"year": "Year", "labor_share": "Labor share of GDP"},
    )
    fig.update_traces(
        line=dict(color=BLUE, width=3),
        fill="tozeroy",
        fillcolor="rgba(22, 82, 140, 0.12)",
        name="Labor share (textbook)",
        showlegend=True,
    )
    # the trend line a + b * year, green and dashed
    fig.add_trace(
        go.Scatter(
            x=after.year,
            y=intercept + slope * after.year,
            name=f"Trend since {start}",
            line=dict(color=GREEN, width=3, dash="dash"),
        )
    )
    # Step 3: the chosen countries; `.isin(chosen)` keeps their rows
    extra = pwt[pwt.country.isin(chosen)]
    add_pwt_lines(fig, extra)

    # Step 4: the vertical axis widens in steps of 0.05 until every value fits.
    # `pd.concat([a, b])` stacks two columns into one: every value on the chart
    shown = pd.concat([labor.labor_share, extra.labor_share])
    low = 0.55 if shown.min() >= 0.55 else 0.05 * np.floor(shown.min() / 0.05)
    high = 0.75 if shown.max() <= 0.75 else 0.05 * np.ceil(shown.max() / 0.05)
    fig.update_xaxes(range=[1950, 2025])
    fig.update_yaxes(
        range=[low, high],
        tickvals=[0.6, 0.65, 0.7, 0.75] if low == 0.55 else None,  # no corner label
    )
    # Step 5: the title. The slope is per year, as a fraction: x 100 for
    # percentage points, x 10 for a decade
    fig.update_layout(
        title=(
            f"Labor share: trend since {start} is {1000 * slope:+.1f} "
            "percentage points per decade"
        )
    )
    return fig
```

```python
# kind: widget
# Fig. 3 with a menu for the start of the trend and a list of countries to add.
# `SelectMultiple` is a list from which you can pick several entries: hold Ctrl
# (Cmd on a Mac) and click to add or remove one
interact(
    labor_share_chart,
    start=Dropdown(options=[1950, 1960, 1970, 1980, 1990, 2000], value=1970,
                   description="trend from", style=WIDE),
    chosen=SelectMultiple(options=sorted(pwt.country.unique()), value=(), rows=8,
                          description="add (PWT)"),
);
```

```python
# kind: website
# @title Website version: Fig. 3 with a slider for the trend and a menu of countries
# Step 1: one picture per starting year of the trend
fig = slider_figure(
    labor_share_chart,
    "start",
    [1950, 1960, 1970, 1980, 1990, 2000],     # the starting years
    start=1970,
    label="trend from",
)
# Step 2: the menu that adds a group of countries from the Penn World Table
others = country_traces(pwt, "labor_share", ["Bolivia"], fmt=".3f")
country_menu(fig, others, countries)
# Step 3: Bolivia's line, in the legend only; it lies below this axis, so it has
# its own (hidden) scale, and its name gives its range
bolivia_share = pwt[pwt.country == "Bolivia"].labor_share
add_bolivia(
    fig,
    pwt,
    "labor_share",
    fmt=".3f",
    own_scale=(
        f"labor share, {bolivia_share.min():.2f}-{bolivia_share.max():.2f}"
    ),
)
```

```python
# kind: model
# The U.S. labor share: its average, its extremes and the years below 0.60
share_by_year = labor.set_index("year").labor_share
print(f"Average 1950-2025: {share_by_year.mean():.3f}")
print(
    f"Highest: {share_by_year.max():.3f} in {share_by_year.idxmax()}; "
    f"lowest: {share_by_year.min():.3f} in {share_by_year.idxmin()}"
)
print(
    f"Average 1950-1969: {share_by_year.loc[1950:1969].mean():.3f}; "
    f"average 2010-2025: {share_by_year.loc[2010:].mean():.3f}"
)
print("Years below 0.60:", list(share_by_year[share_by_year < 0.60].index))
```

```python
# kind: model
# Table 2.2 for 2022. The lines of the income approach: each column of nipa and
# its label in the table
INCOME = {
    "gdp": "Gross domestic product",
    "compensation": "Compensation of employees",
    "wages": "   Wages and salaries",
    "benefits": "   Benefits",
    "taxes_less_subsidies": "Taxes less subsidies on businesses",
    "net_operating_surplus": "Net operating surplus of businesses",
    "depreciation": "Depreciation of fixed capital",
}


def income_table(year):
    """Table 2.2: the income approach to U.S. GDP in one year.

    Each line in trillions of dollars, as a share of GDP, and per person.

    Arguments
        year : the year of the table, e.g. 2022
    Returns
        a table with one row per line of INCOME, rounded to one decimal
    """
    # Step 1: the lines of that year, in billions of dollars
    row = nipa.loc[year, list(INCOME)]
    # Step 2: three columns, as in Table 2.1; population is in thousands
    table = pd.DataFrame(
        {
            "Trillions of dollars": row / 1000,
            "Share of GDP (percent)": share(row, row["gdp"]),
            "Per person (dollars)": row * 1_000_000 / nipa.loc[year, "population"],
        }
    )
    table.index = list(INCOME.values())
    return table.round(1)


# the table for 2022, with the textbook's shares in a last column
income_2022 = income_table(2022)
income_2022["Textbook share"] = [100.0, 53.2, 43.9, 9.3, 6.5, 23.5, 16.8]
income_2022
```

```python
# kind: model
# The income lines of 2022 add up to GDI, which differs from GDP by the
# statistical discrepancy
y = nipa.loc[2022]
income_sum = (
    y.compensation + y.taxes_less_subsidies + y.net_operating_surplus + y.depreciation
)
print(f"Sum of the income lines: {income_sum:,.0f} billion")
print(
    f"GDI: {y.gdi:,.0f} billion;  GDP: {y.gdp:,.0f} billion;  "
    f"gap: {share(y.gdi - y.gdp, y.gdp):.2f}% of GDP"
)
```

```python
# kind: model
# Your turn: try it here

```

## Prices and inflation

### Fig. 4: The level of the GDP deflator

```python
# kind: model
# Load the data of Fig. 4 and the recession dates. `parse_dates=["date"]` tells
# pandas that the `date` column holds dates, not plain text: Plotly then draws a
# proper time axis, and we can pick rows by year
deflator = pd.read_csv(DATA_URL + "fig2-4.csv", parse_dates=["date"])
recessions = pd.read_csv(DATA_URL + "recessions.csv")
deflator.tail()
```

```python
# kind: drawing
# @title Drawing code: Figs. 4 and 5, the recession bands
def shade_recessions(fig):
    """Add a gray band for every NBER recession, as FRED does.

    Used by Figs. 4 and 5 (inspired by Figs. 2.4 and 2.5 in Jones).

    Arguments
        fig : a figure with dates on the horizontal axis
    Returns
        the same figure, with the bands
    """
    # `range(len(recessions))` gives the row numbers 0, 1, 2, ..., so the `for`
    # loop visits every recession once
    for i in range(len(recessions)):
        # `fig.add_vrect` draws a vertical band between two dates
        fig.add_vrect(
            x0=recessions.start[i],
            x1=recessions.end[i],
            fillcolor=GRAY,
            opacity=0.25,
            line_width=0,
        )
    return fig
```

```python
# kind: model
# Load the World Bank's deflators (2012 = 100) and their yearly inflation rates
deflators = pd.read_csv(DATA_URL + "deflator_world.csv")
# a date in the middle of each year: `.astype(str)` turns the years into text, so
# `+ "-07-01"` builds dates such as "2012-07-01", and `pd.to_datetime` turns that
# text into real dates
deflators["date"] = pd.to_datetime(deflators.year.astype(str) + "-07-01")   # mid-year
# check the rebasing: every deflator is 100 in 2012 (`.dropna()` drops the
# missing values)
print(
    "Every country's deflator in 2012:",
    deflators[deflators.year == 2012].deflator_2012_100.dropna().unique(),
)
deflators[deflators.country == "Japan"].tail(3)
```

```python
# kind: model
def deflator_data(chosen=()):
    """The chosen countries' deflators, and the rise of the U.S. price level (Fig. 4).

    The U.S. price level rose by the factor P(latest quarter) / P(1947 Q1), with P the
    GDP deflator of equation (4).

    Arguments
        chosen : the countries to add, e.g. ("Japan", "Turkey")
    Returns
        extra  : the rows of deflators for those countries, where a deflator exists
        factor : how many times the U.S. price level rose since 1947
    """
    # Step 1: the chosen countries' rows; `.dropna(subset=[...])` drops the rows
    # with no value in that column
    extra = deflators[deflators.country.isin(chosen)].dropna(
        subset=["deflator_2012_100"]
    )
    # Step 2: the latest U.S. value over the first one
    us_level = deflator.gdp_deflator_2012_100
    factor = us_level.iloc[-1] / us_level.iloc[0]
    return extra, factor
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, the vertical axis
def deflator_axis(fig, scale, extra):
    """The vertical axis of Fig. 4, wide enough for every value on the chart.

    It starts at 9 to 150 (linear) or 9 to 170 (ratio scale), and widens tenfold
    at a time until every value fits.

    Arguments
        fig   : the figure of Fig. 4
        scale : "linear" or "ratio"
        extra : the rows of the chosen countries (deflator_data)
    """
    # Step 1: every value on the chart, U.S. and chosen countries
    shown = pd.concat([deflator.gdp_deflator_2012_100, extra.deflator_2012_100])
    low, high = 9, (170 if scale == "ratio" else 150)
    # Step 2: a `while` loop repeats its indented lines as long as its condition is
    # true: the bottom shrinks tenfold until the smallest value fits above it, and
    # the top grows tenfold until the largest value fits below it
    while low > shown.min():
        low = low / 10
    while high < shown.max():
        high = high * 10
    # Step 3: on a log axis Plotly wants the limits as powers of ten (`np.log10`)
    if scale == "ratio":
        fig.update_yaxes(
            tickvals=[10, 20, 40, 80, 160] if (low, high) == (9, 170) else None,
            range=[np.log10(low), np.log10(high)],
        )
    else:
        fig.update_yaxes(range=[0, high])
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, the level of the GDP deflator
def deflator_chart(scale="linear", chosen=()):
    """The GDP deflator (2012 = 100): U.S. quarterly since 1947, other countries yearly.

    Draws Fig. 4 (inspired by Fig. 2.4 in Jones), with the recession bands.

    Arguments
        scale  : "linear" or "ratio", the vertical scale
        chosen : the countries to add, from the World Bank file
    Returns
        a Plotly figure
    """
    # Step 1: the data (deflator_data)
    extra, factor = deflator_data(chosen)

    # Step 2: the U.S. line; `log_y=True` draws a ratio scale
    fig = px.line(
        deflator,
        x="date",
        y="gdp_deflator_2012_100",
        log_y=(scale == "ratio"),
        labels={
            "date": "Quarter",
            "gdp_deflator_2012_100": "GDP deflator (index, 2012 = 100)",
        },
    )
    fig.update_traces(
        line=dict(color=BLUE, width=3),
        name="United States (quarterly)",
        showlegend=True,
    )
    # Step 3: one yearly line per chosen country, in its color
    for name, part in extra.groupby("country"):
        fig.add_trace(
            go.Scatter(
                x=part.date,
                y=part.deflator_2012_100,
                name=name,
                line=dict(color=COLORS[name]),
            )
        )
    # Step 4: the recession bands, the axis and the title
    shade_recessions(fig)
    deflator_axis(fig, scale, extra)
    fig.update_layout(
        title=f"The U.S. price level rose about {factor:.0f}-fold from 1947 to 2026"
    )
    return fig
```

```python
# kind: widget
# Fig. 4 with buttons for the vertical scale and a list of countries to add (those
# with a deflator)
interact(
    deflator_chart,
    scale=ToggleButtons(options=["linear", "ratio"], description="vertical scale",
                        style=WIDE),
    chosen=SelectMultiple(
        options=sorted(deflators.dropna(subset=["deflator_2012_100"]).country.unique()),
        value=(), rows=8, description="add countries"),
);
```

```python
# kind: website
# @title Website version: Fig. 4 with buttons for the scale and a menu of countries
# Step 1: the chart with its default settings
fig = deflator_chart()
# Step 2: two buttons switch the vertical axis between linear and log (ratio scale)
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
                dict(label="linear scale", method="relayout",
                     args=[{"yaxis.type": "linear", "yaxis.autorange": True}]),
                dict(label="ratio scale", method="relayout",
                     args=[{"yaxis.type": "log", "yaxis.autorange": True,
                            "yaxis.tickvals": None}]),
            ],
        )
    ]
)
# Step 3: the menu that adds a group of countries (yearly data)
yearly_levels = deflators.dropna(subset=["deflator_2012_100"])
country_menu(
    fig,
    country_traces(
        yearly_levels, "deflator_2012_100", ["Bolivia"], x="date", fmt=",.4g"
    ),
    countries,
)
# Step 4: Bolivia's line, in the legend only
add_bolivia(fig, yearly_levels, "deflator_2012_100", x="date", fmt=",.4g")
```

```python
# kind: model
# Average annual inflation in four periods. With dates as row labels,
# `level["1965"]` picks the four quarters of 1965, and `.mean()` averages them
level = deflator.set_index("date").gdp_deflator_2012_100
for start, end in [(1947, 1965), (1965, 1983), (1983, 2019), (2019, 2025)]:
    # the average annual growth rate: (end / start)^(1 / years) - 1
    yearly = (
        level[str(end)].mean() / level[str(start)].mean()
    ) ** (1 / (end - start)) - 1
    print(f"{start}-{end}: prices rose {yearly:.1%} a year on average")
```

```python
# kind: model
# Nominal and real GDP from 1995 to 2022, and the price level implied by
# equation (4): P = nominal GDP / real GDP
nominal_ratio = nipa.loc[2022, "gdp"] / nipa.loc[1995, "gdp"]
real_ratio = nipa.loc[2022, "real_gdp"] / nipa.loc[1995, "real_gdp"]
print(
    f"Nominal GDP: ${nipa.loc[1995, 'gdp'] / 1000:.1f} trillion (1995), "
    f"${nipa.loc[2022, 'gdp'] / 1000:.1f} trillion (2022)"
)
print(f"Nominal GDP grew by a factor of {nominal_ratio:.2f}")
print(f"Real GDP grew by a factor of    {real_ratio:.2f}")
print(f"So the price level grew by      {nominal_ratio / real_ratio:.2f}")
```

```python
# kind: model
# Growth rates in percent: nominal GDP, real GDP and the price level.
# `.pct_change()` computes the change from the previous row as a fraction, for
# every row at once; the first row has no previous row, so it gets `NaN` ("not a
# number")
growth = 100 * nipa[["gdp", "real_gdp"]].pct_change()
# the price level, nominal GDP / real GDP, equation (4)
growth["prices"] = 100 * (nipa.gdp / nipa.real_gdp).pct_change()
# equation (7): nominal growth is about price growth plus real growth
growth["prices + real"] = growth.prices + growth.real_gdp
growth.loc[2019:].round(2)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 5: The annual inflation rate using the GDP deflator

```python
# kind: model
# The two inflation rates of the deflator P, in percent.
# `.shift(4)` moves the column down by four rows, so that each quarter sits next to
# the value from one year earlier; the first four rows get `NaN`
year_ago = 100 * (level / level.shift(4) - 1)
# the change from the quarter before, turned into an annual rate
quarterly = 100 * ((level / level.shift(1)) ** 4 - 1)
rates = pd.DataFrame(
    {"change from a year ago": year_ago, "quarterly change, annual rate": quarterly}
)
rates.tail()
```

```python
# kind: model
# FRED's year-ago inflation rate, and the largest gap from ours
inflation = pd.read_csv(DATA_URL + "fig2-5.csv", parse_dates=["date"]).set_index("date")
gap = (year_ago.loc[inflation.index] - inflation.inflation_gdpdef).abs().max()
print(f"Largest difference from FRED's numbers: {gap:.4f} percentage points")
```

```python
# kind: model
def inflation_data(measure="change from a year ago", chosen=()):
    """The U.S. inflation rate, other countries' rates and the latest quarter (Fig. 5).

    The inflation rate of the GDP deflator, in percent: from a year ago, or the
    quarterly change at an annual rate.

    Arguments
        measure : "change from a year ago" or "quarterly change, annual rate"
        chosen  : the countries to add, from the World Bank file
    Returns
        series : the U.S. rate, one row per quarter (columns date and measure)
        extra  : the yearly rows of deflators for the chosen countries
        last   : the latest quarter's row of series
    """
    # Step 1: `.dropna()` drops the rows that hold `NaN`, here the first quarters
    series = rates[measure].dropna().reset_index()
    # Step 2: the chosen countries, where an inflation rate exists
    extra = deflators[deflators.country.isin(chosen)].dropna(subset=["inflation"])
    # Step 3: the latest quarter
    last = series.iloc[-1]
    return series, extra, last
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, the inflation rate
def inflation_chart(measure="change from a year ago", chosen=()):
    """Inflation of the GDP deflator since 1947, with recession bands.

    Draws Fig. 5 (inspired by Fig. 2.5 in Jones); other countries yearly.

    Arguments
        measure : "change from a year ago" or "quarterly change, annual rate"
        chosen  : the countries to add, from the World Bank file
    Returns
        a Plotly figure
    """
    # Step 1: the data (inflation_data)
    series, extra, last = inflation_data(measure, chosen)

    # Step 2: the U.S. line, and one yearly line per chosen country
    fig = px.line(
        series,
        x="date",
        y=measure,
        labels={"date": "Quarter", measure: "Inflation (percent)"},
    )
    fig.update_traces(
        line=dict(color=BLUE, width=2),
        name="United States (quarterly)",
        showlegend=True,
    )
    for name, part in extra.groupby("country"):
        fig.add_trace(
            go.Scatter(
                x=part.date,
                y=part.inflation,
                name=name,
                line=dict(color=COLORS[name]),
            )
        )
    # Step 3: a line at zero (below it, prices fall) and the recession bands
    fig.add_hline(y=0, line_color="black", line_width=1)
    shade_recessions(fig)

    # Step 4: the axis runs from -5 to 16 percent, and doubles at either end until
    # every value fits
    shown = pd.concat([series[measure], extra.inflation])
    low, high = -5, 16
    while low > shown.min():
        low = low * 2
    while high < shown.max():
        high = high * 2
    fig.update_yaxes(range=[low, high])
    # Step 5: the title; a date knows its parts: `last.date.year` is its year and
    # `last.date.quarter` its quarter (1 to 4)
    fig.update_layout(
        title=(
            f"Inflation, {measure}: {last[measure]:.1f}% "
            f"in {last.date.year} Q{last.date.quarter}"
        )
    )
    return fig
```

```python
# kind: widget
# Fig. 5 with buttons for the measure and a list of countries to add (those with
# an inflation rate)
interact(
    inflation_chart,
    measure=ToggleButtons(
        options=["change from a year ago", "quarterly change, annual rate"],
        description="measure", style=WIDE),
    chosen=SelectMultiple(
        options=sorted(deflators.dropna(subset=["inflation"]).country.unique()),
        value=(), rows=8, description="add countries"),
);
```

```python
# kind: website
# @title Website version: Fig. 5 with a slider for the measure and a menu of countries
# Step 1: one picture per inflation measure
fig = slider_figure(
    inflation_chart,
    "measure",
    ["change from a year ago", "quarterly change, annual rate"],
    start="change from a year ago",
    label="measure",
)
# Step 2: the menu that adds a group of countries (yearly data)
yearly_inflation = deflators.dropna(subset=["inflation"])
country_menu(
    fig,
    country_traces(yearly_inflation, "inflation", ["Bolivia"], x="date", fmt=",.1f"),
    countries,
)
# Step 3: Bolivia's line, in the legend only (its 1980s hyperinflation is off the
# chart)
add_bolivia(fig, yearly_inflation, "inflation", x="date", fmt=",.1f")
```

```python
# kind: model
# The highest and the lowest year-ago inflation in six periods. `.idxmax()` and
# `.idxmin()` give the date of each, and `:%Y-%m` shows it as year-month
yearly = year_ago.dropna()
for start, end in [("1948", "1950"), ("1950", "1952"), ("1973", "1976"),
                   ("1979", "1982"), ("2008", "2010"), ("2021", "2023")]:
    # the quarters from the start of `start` to the end of `end`
    part = yearly[start:end]
    print(
        f"{start}-{end}: highest {part.max():5.1f}% ({part.idxmax():%Y-%m}), "
        f"lowest {part.min():5.1f}% ({part.idxmin():%Y-%m})"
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
pwt_shares = pd.read_csv(DATA_URL + "labor_share_world.csv")
groups = pd.read_csv(DATA_URL + "countries.csv")
g7_names = groups[groups.g7].country
g7 = pwt_shares[pwt_shares.country.isin(g7_names) & pwt_shares.year.isin([1990, 2019])]
table = g7.pivot(index="country", columns="year", values="labor_share")
table["change"] = table[2019] - table[1990]
print(table.sort_values("change").round(3))
print("G7 countries where the share fell:", (table.change < 0).sum())
print(f"G7 average in 2019: {table[2019].mean():.3f}")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
accounts = pd.read_csv(DATA_URL + "nipa_annual.csv").set_index("year")
levels = pd.DataFrame({"nominal": accounts.gdp, "real": accounts.real_gdp})
levels["prices"] = levels.nominal / levels.real            # the GDP deflator, equation (4)
print("Percent change, 1929-1933:")
print((100 * (levels.loc[1933] / levels.loc[1929] - 1)).round(1))
growth_rates = 100 * levels.pct_change()
growth_rates["miss"] = growth_rates.nominal - (growth_rates.prices + growth_rates.real)
print(growth_rates[(growth_rates.nominal > 0) & (growth_rates.real < 0)].round(2) + 0.0)   # + 0.0: no -0.00
print(growth_rates.miss.abs().sort_values(ascending=False).head(3).round(2))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
ppp_data = pd.read_csv(DATA_URL + "ppp_world.csv")
y2024 = ppp_data[(ppp_data.year == 2024) & (ppp_data.country != "Euro area")].copy()
y2024["price_level"] = y2024.gdp_usd_bn / y2024.gdp_ppp_bn          # equation (8), solved
y2024["income"] = 1000 * y2024.gdp_ppp_bn / y2024.population_m      # dollars per person, PPP
log_income, log_price = np.log(y2024.income), np.log(y2024.price_level)
slope, intercept = np.polyfit(log_income, log_price, 1)
print(f"{len(y2024)} economies; correlation {np.corrcoef(log_income, log_price)[0, 1]:.2f}; slope {slope:.3f}")
y2024["rank_usd"] = y2024.gdp_usd_bn.rank(ascending=False)              # 1 = largest
y2024["rank_ppp"] = y2024.gdp_ppp_bn.rank(ascending=False)
print(y2024.nsmallest(10, "rank_ppp")[["country", "rank_usd", "rank_ppp", "price_level"]].round(2))
print(y2024[(y2024.rank_usd <= 10) & (y2024.rank_ppp > 10)][["country", "rank_usd", "rank_ppp"]])
print(y2024[(y2024.income > 60000) & (y2024.price_level < 0.55)][["country", "income", "price_level"]].round(2))
print(y2024[(y2024.income < 10000) & (y2024.price_level > 0.75)][["country", "income", "price_level"]].round(2))
```

### Modeling problems

```python
# kind: widget
def nominal_target(target=4.0, real_growth=2.0):
    """Inflation implied by a nominal-GDP growth target: exact, and by the rule of thumb of equation (7)."""
    inflation = round(100 * ((1 + target / 100) / (1 + real_growth / 100) - 1), 2) + 0.0
    rule = round(target - real_growth, 2) + 0.0
    fig = go.Figure(go.Bar(x=["Nominal GDP (target)", "Real GDP", "Inflation, exact", "Inflation, equation (7)"],
                           y=[target, real_growth, inflation, rule], marker_color=[BLUE, GREEN, TEAL, GRAY],
                           texttemplate="%{y:+.2f}%"))
    fig.add_hline(y=0, line_color="black", line_width=1)
    fig.update_layout(title=f"A {target:.1f}% target with {real_growth:+.1f}% real growth implies {inflation:.2f}% inflation",
                      yaxis=dict(title="Growth rate (percent a year)", range=[-8, 14]))
    return fig


interact(nominal_target,
         target=FloatSlider(value=4.0, min=0.0, max=8.0, step=0.5, description="nominal GDP target (%)", style=WIDE),
         real_growth=FloatSlider(value=2.0, min=-4.0, max=6.0, step=0.5, description="real GDP growth (%)", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for g_real in [2.0, -2.0, 3.5]:
    pi = 100 * (1.04 / (1 + g_real / 100) - 1)
    nominal = 100 * (1.02 * (1 + g_real / 100) - 1)
    print(f"real growth {g_real:+.1f}%: inflation under the target {pi:.2f}%, "
          f"nominal growth under 2% inflation {nominal:.2f}%")
```

```python
# kind: widget
def china_size(e=6.91, prices=0, output=0):
    """China's GDP in percent of U.S. GDP: at the exchange rate, at common prices (equation 8) and a 60/40 blend."""
    yuan_gdp = 95.1 * (1 + prices / 100) * (1 + output / 100)       # trillions of yuan (2019: 95.1)
    relative_price = 0.684 * (6.91 / e) * (1 + prices / 100)        # China's price level / U.S. price level
    dollars = to_dollars(yuan_gdp, e)
    common = at_common_prices(dollars, relative_price)
    sizes = [100 * dollars / 20.6, 100 * common / 20.6, 100 * (0.6 * dollars + 0.4 * common) / 20.6]
    fig = go.Figure(go.Bar(x=["At the exchange rate", "At common prices (PPP)", "IMF-style blend (60/40)"],
                           y=sizes, marker_color=[TEAL, GREEN, BLUE], texttemplate="%{y:.1f}"))
    fig.add_hline(y=100, line_dash="dash", line_color="black")
    fig.update_layout(title=f"{e:.2f} yuan per dollar; Chinese prices at {100 * relative_price:.1f}% of U.S. prices",
                      yaxis=dict(title="China's GDP (U.S. GDP = 100)", range=[0, 160]))
    return fig


interact(china_size,
         e=FloatSlider(value=6.91, min=6.0, max=8.0, step=0.01, description="yuan per dollar e", style=WIDE),
         prices=IntSlider(value=0, min=0, max=30, step=1, description="rise in yuan prices (%)", style=WIDE),
         output=IntSlider(value=0, min=0, max=40, step=1, description="rise in real output (%)", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for e_rate, price_rise, output_rise in [(6.91, 0, 0), (7.20, 0, 0), (6.91, 0, 26), (6.91, 0, 27), (6.91, 10, 0)]:
    bars = china_size(e_rate, price_rise, output_rise).data[0].y
    print(f"e = {e_rate}, prices +{price_rise}%, output +{output_rise}%: "
          f"{bars[0]:.1f}, {bars[1]:.1f}, {bars[2]:.1f} percent of U.S. GDP")
```

```python
# kind: widget
def base_year_bias(years=10, computer_price=-20, computer_growth=30):
    """Real growth in one year, at base-year prices and with chain weighting (equations 5 and 6)."""
    p_base = pd.Series({"services": 1.0, "computers": 1.0})
    q_base = pd.Series({"services": 98.0, "computers": 2.0})          # computers: 2% of base-year spending
    p_step = pd.Series({"services": 1.03, "computers": 1 + computer_price / 100})
    q_step = pd.Series({"services": 1.02, "computers": 1 + computer_growth / 100})
    p_now, q_now = p_base * p_step ** years, q_base * q_step ** years
    p_next, q_next = p_now * p_step, q_now * q_step
    g_fixed = gdp_value(p_base, q_next) / gdp_value(p_base, q_now) - 1
    g_laspeyres = gdp_value(p_now, q_next) / gdp_value(p_now, q_now) - 1
    g_paasche = gdp_value(p_next, q_next) / gdp_value(p_next, q_now) - 1
    g_chain = chain_growth(g_laspeyres, g_paasche)
    gap = round(100 * (g_fixed - g_chain), 2) + 0.0
    fig = go.Figure(go.Bar(x=["Base-year prices", "Laspeyres", "Paasche", "Chain-weighted"],
                           y=[100 * g_fixed, 100 * g_laspeyres, 100 * g_paasche, 100 * g_chain],
                           marker_color=[GRAY, TEAL, GREEN, BLUE], texttemplate="%{y:.2f}%"))
    fig.update_layout(title=f"Year {years} to {years + 1}: base-year prices give {100 * g_fixed:.2f}%, "
                            f"chained {100 * g_chain:.2f}% (gap {gap:+.2f} points)",
                      yaxis=dict(title="Growth of real GDP (percent)", range=[0, 45]))
    return fig


interact(base_year_bias,
         years=IntSlider(value=10, min=0, max=30, step=1, description="years since the base year", style=WIDE),
         computer_price=IntSlider(value=-20, min=-30, max=5, step=1, description="computer prices (% a year)", style=WIDE),
         computer_growth=IntSlider(value=30, min=0, max=40, step=5, description="computers bought (% a year)", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for years in [0, 4, 5, 10, 20]:
    print(years, base_year_bias(years).layout.title.text)
for computer_price in [-20, 0, 3, 5]:
    print(computer_price, base_year_bias(10, computer_price).layout.title.text)
```
