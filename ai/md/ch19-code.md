# Code: 19. International Trade

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch19-international-trade.html

## Learning goals

## Model overview

### The trade balance and the national income identity

### Saving, investment and the trade balance

### Net foreign assets and the intertemporal budget constraint

### Gains from exchange: two islands, two goods

### Trade across time: Oddtopia and Eventopia

### Comparative advantage: the North and the South

### Free migration: moving workers instead of goods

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
import plotly.graph_objects as go     # charts built piece by piece
import plotly.io as pio               # settings shared by every chart
# sliders, buttons and menus for the interactive figures
from ipywidgets import interact, IntSlider, FloatSlider, ToggleButtons, Dropdown, SelectMultiple, fixed

# Step 2: one light blue/green look for every chart
BLUE, TEAL, GREEN, GRAY = "#16528c", "#008070", "#7fb23a", "#8a96a3"
pio.templates.default = "plotly_white"
# the same chart size in Colab and on the website
pio.templates["plotly_white"].layout.update(width=860, height=480)
px.defaults.color_discrete_sequence = [BLUE, TEAL, GREEN, "#5aa0d8", "#0b4f47"]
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
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch19/"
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
    owner = []                          # which precomputed figure each trace is from
    for i, f in enumerate(figures):
        for trace in f.data:
            trace.visible = (i == first)
            # Bolivia's lines wait in the legend of the shown step
            if (trace.name or "").startswith("Bolivia"):
                trace.meta = "BOL"
                trace.visible = "legendonly" if i == first else False
            fig.add_trace(trace)
            owner.append(i)
    # Step 3: one slider step per value: its curves, title, labels and shapes
    steps = []
    for i, f in enumerate(figures):
        layout = {"title": f.layout.title.to_plotly_json(),
                  "annotations": [a.to_plotly_json() for a in f.layout.annotations],
                  "shapes": [s.to_plotly_json() for s in f.layout.shapes]}
        visible = []
        for o, trace in zip(owner, fig.data):
            shown = (o == i)
            if shown and trace.meta == "BOL":
                shown = "legendonly"        # Bolivia stays one click away
            visible.append(shown)
        steps.append(dict(method="update", label=str(values[i]), args=[{"visible": visible}, layout]))
    fig.update_layout(sliders=[dict(active=first, steps=steps, pad=dict(t=60),
                                    currentvalue=dict(prefix=(label or name) + " = "))])
    return fig
```

```python
# kind: folded
# @title Helpers for the many-country website versions (run this cell; you do not need to read it)
# Step 1: two fixed groups of countries for the menus
G7 = ["U.S.", "Japan", "Germany", "France", "United Kingdom", "Italy", "Canada"]
EMERGING = ["China", "India", "Brazil", "Russia", "Mexico", "Indonesia", "Türkiye", "South Africa",
            "Saudi Arabia", "Argentina"]


def country_groups(regions, book):
    """The menu groups: the textbook's countries, the G7, large emerging economies, the World Bank regions.

    Arguments
        regions : a table with one row per country and the columns country and region
        book    : the countries the textbook shows
    Returns
        a dictionary from each group's name to its list of countries
    """
    # Step 2: the three fixed groups first, then one group per region, A to Z
    groups = {"Textbook": list(book), "G7": G7, "Large emerging": EMERGING}
    for region in sorted(regions.region.unique()):
        # the countries whose region is this one
        groups[region] = list(regions[regions.region == region].country)
    return groups


def group_menu(fig, groups, start, title):
    """Show one group of countries at a time, chosen from a menu above the chart.

    A trace belongs to the country named before ', ' in its legendgroup. Each group gets a y range that covers
    its values; in groups of more than 15 countries it leaves out extreme outliers (double-click the chart to
    show them).

    Arguments
        fig    : a Plotly figure with the traces of every country
        groups : the menu groups, from country_groups
        start  : the group shown first
        title  : the chart's title
    Returns
        the same figure, with the menu
    """
    # Step 3: the country of each trace
    owners = [t.legendgroup.split(", ")[0] for t in fig.data]
    # Step 4: one menu entry per group: its traces and a y range that fits them
    buttons = []
    for name, members in groups.items():
        visible = [o in members for o in owners]   # the traces of this group
        # Bolivia waits in the legend when its group is not chosen
        shown = []
        for o, v in zip(owners, visible):
            shown.append("legendonly" if o == "Bolivia" and not v else v)
        # all their y values, without the missing ones (or a single 0 if none)
        ys = np.concatenate([np.asarray(t.y, dtype=float) for t, v in zip(fig.data, visible) if v]
                            or [np.zeros(1)])
        ys = ys[np.isfinite(ys)] if np.isfinite(ys).any() else np.zeros(1)
        lo, hi = ys.min(), ys.max()
        # large groups: leave out extreme outliers
        if len(set(o for o, v in zip(owners, visible) if v)) > 15:
            q5, q95 = np.percentile(ys, [5, 95])
            lo, hi = max(lo, q5 - 0.3 * (q95 - q5)), min(hi, q95 + 0.3 * (q95 - q5))
        pad = 0.06 * (hi - lo) + 0.5                # a little room above and below
        buttons.append(dict(label=name, method="update",
                            args=[{"visible": shown},
                                  {"yaxis.range": [lo - pad, hi + pad], "yaxis.autorange": False}]))
    # Step 5: start with the group `start`, and put the menu above the chart
    first = list(groups).index(start)
    for t, v in zip(fig.data, buttons[first]["args"][0]["visible"]):
        t.visible = v
    # Bolivia's traces are tagged, for the page switch ?show=BOL, and listed last
    # in the legend (`legendrank` orders the entries; the others have 1000)
    for t, o in zip(fig.data, owners):
        if o == "Bolivia":
            t.meta = "BOL"
            t.legendrank = 2000
    # the title, the start group's y range and the menu at the top left
    fig.update_layout(title=title, yaxis_range=buttons[first]["args"][1]["yaxis.range"], yaxis_tickvals=None,
                      margin=dict(t=115), updatemenus=[dict(buttons=buttons, active=first, direction="down",
                                                             x=0, y=1.02, xanchor="left", yanchor="bottom")])
    return fig
```

```python
# kind: folded
# @title Helper for the website versions with a menu of countries (run this cell; you do not need to read it)
def menu_figure(make_figure, name, values, start):
    """Like slider_figure, but with a drop-down menu; each choice also sets its own y-axis range.

    Arguments
        make_figure : the function that draws the figure
        name        : the argument the menu sets
        values      : the values of that argument to precompute
        start       : the value shown first
    Returns
        one Plotly figure with all versions and a menu that shows one at a time
    """
    # Step 1: draw the figure once for every value, and copy every trace into one figure
    figures = [make_figure(**{name: v}) for v in values]
    fig = go.Figure(layout=figures[values.index(start)].layout)
    owner = []                          # which precomputed figure each trace is from
    for i, f in enumerate(figures):
        for trace in f.data:
            trace.visible = (values[i] == start)
            fig.add_trace(trace)
            owner.append(i)
    # Step 2: one menu entry per value: its traces, title and y range
    buttons = []
    for i, f in enumerate(figures):
        # the version's own y range, or Plotly's automatic one if it has none
        rng = f.layout.yaxis.range
        layout = {"title": f.layout.title.to_plotly_json(), "yaxis.autorange": rng is None,
                  "yaxis.range": list(rng) if rng is not None else None}
        buttons.append(dict(label=str(values[i]), method="update",
                            args=[{"visible": [o == i for o in owner]}, layout]))
    # Step 3: the menu at the top left, starting at the value `start`
    fig.update_layout(margin=dict(t=115), updatemenus=[dict(buttons=buttons, active=values.index(start),
                                                            direction="down", x=0, y=1.02, xanchor="left",
                                                            yanchor="bottom")])
    # Step 4: tag the traces of a "Bolivia" choice, for the page switch ?show=BOL
    for o, trace in zip(owner, fig.data):
        if str(values[o]).startswith("Bolivia"):
            trace.meta = "BOL"
    return fig
```

```python
# kind: folded
# @title Helpers for Bolivia's lines (run this cell; you do not need to read it)
# Bolivia's series for the U.S. charts (bolivia.csv), and its color
BOLIVIA = pd.read_csv(DATA_URL + "bolivia.csv")
BOLIVIA_COLOR = "#d52b1e"


def bolivia_series(series):
    """One of Bolivia's series in bolivia.csv, with the years as labels."""
    rows = BOLIVIA[BOLIVIA.series == series]
    return rows.set_index("date").value.rename_axis("year")


def hide_bolivia(fig):
    """Tag Bolivia's lines (meta="BOL") and hide them until clicked in the legend."""
    for trace in fig.data:
        if (trace.name or "").startswith("Bolivia"):
            trace.meta = "BOL"
            trace.visible = "legendonly"
    return fig


def add_bolivia_line(fig, series, name, dash="solid", own_scale=False):
    """Add one of Bolivia's series as a line, hidden until clicked in the legend.

    Arguments
        fig       : the figure to draw on
        series    : the name of the series in bolivia.csv
        name      : the line's name in the legend, starting with "Bolivia"
        dash      : "solid", "dash" or "dot"
        own_scale : True draws the line on a hidden second axis with its own
                    scale, for a series far outside the chart's range
    Returns
        the same figure
    """
    values = bolivia_series(series)
    fig.add_trace(
        go.Scatter(
            x=values.index,
            y=values,
            name=name,
            mode="lines",
            yaxis="y2" if own_scale else "y",
            showlegend=True,
            line=dict(color=BOLIVIA_COLOR, width=2, dash=dash),
        )
    )
    if own_scale:
        fig.update_layout(yaxis2=dict(overlaying="y", visible=False))
    return hide_bolivia(fig)


def legend_inside(fig, x=0.01, y=0.99, xanchor="left", yanchor="top"):
    """Put the legend inside a corner of the chart, so the chart keeps its width."""
    fig.update_layout(
        legend=dict(
            x=x,
            y=y,
            xanchor=xanchor,
            yanchor=yanchor,
            bgcolor="rgba(0,0,0,0)",
            title_text="",
        )
    )
    return fig
```

### The model as functions

```python
# kind: model
# `def` creates a function. Its inputs are the arguments in parentheses, and
# `return` gives back the result. The text in triple quotes describes it.
# The same function works for single numbers and for whole columns of a data
# table, because pandas does arithmetic on every row at once.
def share_of_gdp(x, gdp):
    """Any variable as a percent of GDP, as in Fig. 1.

    Fig. 1:  100 x / Y

    Arguments
        x   : the variable, e.g. exports EX or the trade balance NX
        gdp : GDP, Y
    Returns
        x as a percent of GDP
    """
    return 100 * x / gdp


def net_exports(exports, imports):
    """The trade balance (net exports).

    Fig. 2:  NX = EX - IM

    Arguments
        exports : exports, EX
        imports : imports, IM
    Returns
        net exports, NX (negative for a trade deficit)
    """
    return exports - imports


def net_exports_from_uses(Y, C, I, G):
    """The national income identity solved for net exports.

    Equation (1):  NX = Y - (C + I + G)

    Arguments
        Y : output, GDP
        C, I, G : consumption, investment and government purchases
    Returns
        net exports, NX: what is produced minus what is used at home
    """
    return Y - (C + I + G)


def trade_balance_share(c, i, g):
    """Net exports as a percent of GDP, from the GDP shares of C, I and G.

    Equation (2):  100 nx = 100 (1 - c - i - g)

    Arguments
        c, i, g : C, I and G as fractions of GDP
    Returns
        net exports as a percent of GDP
    """
    # equation (1) with Y = 1, so that NX is already a share of GDP
    return 100 * net_exports_from_uses(1, c, i, g)


def share_of_us_gdp(share, gdp, gdp_us):
    """Rescale a share of a country's own GDP to a share of U.S. GDP.

    Fig. 3, second bar:  share * Y / Y_US

    Arguments
        share  : a variable as a percent of the country's own GDP
        gdp    : the country's GDP
        gdp_us : U.S. GDP, in the same units
    Returns
        the same variable as a percent of U.S. GDP
    """
    return share * gdp / gdp_us
```

```python
# kind: model
def domestic_saving(I, NX):
    """Domestic saving, S = Y - C - G, from investment and the trade balance.

    Equation (4) solved for S:  S = I + NX

    Arguments
        I  : investment
        NX : net exports
    Returns
        domestic saving, S
    """
    return I + NX


def net_capital_outflow(S, I):
    """The trade balance as saving minus investment.

    Equation (4):  NX = S - I

    Arguments
        S : domestic saving
        I : investment
    Returns
        net exports, NX: what the country lends abroad (borrows, if negative)
    """
    return S - I


def period_average(data, start, end):
    """The simple average over the years start to end, as in Fig. 4.

    Fig. 4:  the average of each column over a window of years

    Arguments
        data       : a table whose rows are years
        start, end : the first and the last year of the window
    Returns
        one average per column
    """
    # `data.loc[start:end]` keeps the rows from start to end, both included,
    # and `.mean()` averages them, one average per column
    return data.loc[start:end].mean()


def accumulate(start_value, flows):
    """Net foreign assets with no interest: the starting value plus each year's trade balance.

    Equation (5) with r-bar = 0:  F_t = F_(t-1) + NX_t

    Arguments
        start_value : net foreign assets before the first year, F_0
        flows       : the trade balances NX_t, one row per year
    Returns
        net foreign assets F_t at the end of each year
    """
    # `.cumsum()` is the cumulative sum: row by row, the sum of all values so far
    return start_value + flows.cumsum()
```

```python
# kind: model
def debt_ratio_steady_state(nx, g, r=0.0):
    """Long-run net foreign assets as a share of GDP, f*.

    Equation (7):  f* = (1 + g) nx / (g - r)

    Arguments
        nx : the trade balance as a fraction of GDP (negative for a deficit)
        g  : the growth rate of nominal GDP, g-bar
        r  : the return on foreign assets, r-bar (0 unless we pass another value)
    Returns
        long-run net foreign assets as a fraction of GDP, f*
    """
    # `r=0.0` gives r a default value, used whenever we do not pass one
    return (1 + g) * nx / (g - r)
```

```python
# kind: model
def autarky(x, z, L):
    """Table 19.3: a closed economy whose L workers each make x apples or z computers.

    Equations (9) and (8):  w = x,  p = x / z,  c_A = w / 2,  c_C = w / (2 p)

    Arguments
        x : apples per worker
        z : computers per worker
        L : the number of workers
    Returns
        the economy's row of Table 19.3: wage, price, consumption and production
    """
    # the wage in apples: what a worker makes in the apple sector (equation 9)
    w = x
    # the price of a computer: both sectors must pay the same wage (equation 9)
    p = x / z
    # `pd.Series({...})` builds a list of numbers with labels from a dictionary
    # of label: value pairs
    return pd.Series({"Wage, w (apples)": w,
                      "Price of a computer, p (apples)": p,
                      "Apples per person": w / 2,          # equation (8), apples cost 1
                      "Computers per person": w / 2 / p,   # equation (8)
                      "Workers making apples (%)": 50,
                      "Workers making computers (%)": 50,
                      "Apples produced": L / 2 * x,
                      "Computers produced": L / 2 * z})
```

```python
# kind: model
def free_trade(x_n, z_n, L_n, x_s, z_s, L_s):
    """Table 19.4: the North makes only computers, the South only apples, and they trade.

    Equations (10) and (8):  p = L_s x_s / (L_n z_n),  w_n = z_n p,  w_s = x_s

    Arguments
        x_n, z_n, L_n : apples or computers per worker, and workers, in the North
        x_s, z_s, L_s : the same for the South
    Returns
        Table 19.4: a table with one column per country
    """
    # Step 1: world production, with each country fully specialized
    computers = L_n * z_n                      # world production of computers
    apples = L_s * x_s                         # world production of apples
    # Step 2: the world price and the wages
    # equation (10): half of world spending goes to each good
    p = apples / computers
    w_n, w_s = z_n * p, x_s                    # wages in apples
    # Step 3: each country's column, as in autarky
    north = pd.Series({"Wage, w (apples)": w_n, "Price of a computer, p (apples)": p,
                       "Apples per person": w_n / 2, "Computers per person": w_n / 2 / p,
                       "Workers making apples (%)": 0, "Workers making computers (%)": 100,
                       "Apples produced": 0, "Computers produced": computers})
    south = pd.Series({"Wage, w (apples)": w_s, "Price of a computer, p (apples)": p,
                       "Apples per person": w_s / 2, "Computers per person": w_s / 2 / p,
                       "Workers making apples (%)": 100, "Workers making computers (%)": 0,
                       "Apples produced": apples, "Computers produced": 0})
    # `pd.DataFrame({...})` builds a table from a dictionary of columns
    return pd.DataFrame({"North": north, "South": south})
```

### Checking the key results

```python
# kind: model
# Step 1: output, consumption, investment, government purchases and taxes
Y, C, I, G, T = 100, 70, 20, 15, 12
# Step 2: equation (1). An f-string, f"... {value:.0f}", puts a value into
# the text; ":.0f" means no decimals and ":.1f" one decimal.
NX = net_exports_from_uses(Y, C, I, G)
print(f"Equation (1): NX = {Y} - ({C} + {I} + {G}) = {NX}, or {share_of_gdp(NX, Y):.0f}% of GDP")
# equation (2), from the shares c = C/Y, i = I/Y and g = G/Y
print(f"Equation (2): 100 (1 - c - i - g) = {trade_balance_share(C / Y, I / Y, G / Y):.1f}% of GDP")
# Step 3: equation (3), the three kinds of saving add up to investment
private, government, foreign = Y - T - C, T - G, -NX
print(f"Equation (3): private {private} + government {government} + foreign {foreign} "
      f"= {private + government + foreign}, and I = {I}")
# Step 4: equation (4), with domestic saving = private + government saving
S = private + government
print(f"Equation (4): S - I = {S} - {I} = {net_capital_outflow(S, I)}, the same as NX = {NX}")
print(f"... and back again: S = I + NX = {domestic_saving(I, NX)}")
# Step 5: the economy uses more than it makes
print(f"Domestic uses C + I + G = {C + I + G} > Y = {Y}: a trade deficit")
```

```python
# kind: model
# Step 1: two economies, the rest of the world three times as large
gdp_us, gdp_row = 100, 300
NX_us = -3
NX_row = -NX_us                         # every U.S. import is a rest-of-world export
# Step 2: the surplus as a share of its own GDP and of U.S. GDP (Fig. 3)
row_share = share_of_gdp(NX_row, gdp_row)
print(f"World trade balance: {NX_us + NX_row}")
print(f"Rest of the world: a surplus of {row_share:.0f}% of its own GDP, "
      f"or {share_of_us_gdp(row_share, gdp_row, gdp_us):.0f}% of U.S. GDP")
```

```python
# kind: model
# Step 1: the loan; a list in square brackets holds the two trade balances
r = 0.05
trade_balance = [-50, 50 * (1 + r)]     # borrow 50, then repay 50 plus interest
F = 0.0                                 # no foreign assets at the start
present_value = 0.0
# Step 2: one pass per year. `range(1, 3)` counts 1, 2, so the `for` loop runs
# its indented lines twice. A list is numbered from 0, so `trade_balance[t - 1]`
# is the trade balance of year t. `x = x + ...` replaces the old value of x
# with the new one, and `**` means "to the power of".
for t in range(1, 3):
    F = (1 + r) * F + trade_balance[t - 1]                     # equation (5)
    present_value = present_value + trade_balance[t - 1] / (1 + r) ** t
    print(f"Year {t}: NX = {trade_balance[t - 1]:+.1f}, F = {F:+.2f}")
# Step 3: equation (6) with F_0 = 0
print(f"Present value of the trade balances = {present_value:.6f}   (equation 6: -F0 = 0)")
```

```python
# kind: model
# For three pairs of the growth rate g and the return r, apply equation (5)
# divided by GDP for 1,000 years; ":.0%" shows a share as a percentage
for g, r in [(0.04, 0.0), (0.05, 0.0), (0.04, 0.02)]:
    f = 0.0                                          # start with no foreign assets
    for year in range(1000):
        f = (1 + r) / (1 + g) * f + (-0.03)          # equation (5) divided by GDP
    # the end point of the simulation next to equation (7)
    print(f"g = {g:.0%}, r = {r:.0%}: simulated f = {100 * f:.1f}% of GDP, "
          f"formula = {100 * debt_ratio_steady_state(-0.03, g, r):.1f}%")
```

```python
# kind: model
# Step 1: what each island has, per person
bananas_1, fish_1 = 200, 800                     # island 1, per person
bananas_2, fish_2 = 800, 200                     # island 2, per person
# the fish that island 1 swaps for bananas, one for one
q = (fish_1 - bananas_1) / 2
# Step 2: what each island eats after the swap
print(f"Island 1 swaps {q:.0f} fish for {q:.0f} bananas")
print(f"Island 1 eats {bananas_1 + q:.0f} bananas and {fish_1 - q:.0f} fish; "
      f"island 2 eats {bananas_2 - q:.0f} bananas and {fish_2 + q:.0f} fish")
# Step 3: `min(a, b)` is the smaller of two numbers: the number of complete meals
print(f"Meals per person on island 1: {min(bananas_1, fish_1)} without trade, "
      f"{min(bananas_1 + q, fish_1 - q):.0f} with trade")
```

```python
# kind: model
# Step 1: the harvests of the two islands, one row per year
wheat = pd.DataFrame({"year": [1, 2, 3, 4, 5, 6],
                      "Oddtopia harvest": [100, 0, 100, 0, 100, 0],
                      "Eventopia harvest": [0, 100, 0, 100, 0, 100]})
# Step 2: the `for` loop repeats the indented lines for each island in the list;
# `island + " harvest"` glues two pieces of text into a column name
for island in ["Oddtopia", "Eventopia"]:
    # each island eats half of the world harvest, every year
    wheat[island + " consumption"] = 50
    # equation (1) with I = G = 0: NX = Y - C
    wheat[island + " trade balance"] = net_exports_from_uses(wheat[island + " harvest"],
                                                             wheat[island + " consumption"], 0, 0)
    # equation (5) with r = 0: the sum of past trade balances
    wheat[island + " is owed"] = accumulate(0, wheat[island + " trade balance"])
# Step 3: `.T` turns the table on its side, so that the years become columns,
# as in the textbook
wheat.set_index("year").T
```

```python
# kind: model
# Step 1: compare with the textbook. `==` compares the two row by row, giving
# True or False, and `.all()` is True only when every row is True.
book_balance = [50, -50, 50, -50, 50, -50]      # Oddtopia's row of Table 19.1
same = (wheat["Oddtopia trade balance"] == book_balance).all()
print(f"Oddtopia's trade balance equals Table 19.1: {same}")
# Step 2: the world's trade balance in every year
world = wheat["Oddtopia trade balance"] + wheat["Eventopia trade balance"]
print(f"The two trade balances add to zero in every year: {(world == 0).all()}")
# Step 3: equation (6) with r = 0; `.iloc[0]` is the first row
for island in ["Oddtopia", "Eventopia"]:
    print(f"{island}: sum of trade balances {wheat[island + ' trade balance'].sum()} (equation 6 with r = 0), "
          f"consumption always {wheat[island + ' consumption'].iloc[0]}")
```

```python
# kind: model
# Table 19.2: apples or computers per worker, and the number of workers
x_n, z_n, L_n = 160, 16, 100        # North
x_s, z_s, L_s = 100, 2, 400         # South
# absolute advantage: how many times more productive the North is
print(f"North / South productivity: apples {x_n / x_s:.1f} times, computers {z_n / z_s:.0f} times")
# comparative advantage: the cost of a computer in apples
print(f"Apples given up for one computer: North {x_n / z_n:.0f}, South {x_s / z_s:.0f}")
```

```python
# kind: model
# Step 1: Table 19.3, one column per country
table_19_3 = pd.DataFrame({"North": autarky(x_n, z_n, L_n), "South": autarky(x_s, z_s, L_s)})
# Step 2: the textbook's numbers, in the same rows
book_19_3 = pd.DataFrame({"North": [160, 10, 80, 8, 50, 50, 8000, 800],
                          "South": [100, 50, 50, 1, 50, 50, 20000, 400]}, index=table_19_3.index)
# Step 3: `pd.concat([...], axis=1, keys=[...])` places the two tables next to
# each other under two headings
pd.concat([table_19_3, book_19_3], axis=1, keys=["Notebook", "Textbook"])
```

```python
# kind: model
# Table 19.4: complete specialization and the world price of equation (10)
table_19_4 = free_trade(x_n, z_n, L_n, x_s, z_s, L_s)
table_19_4
```

```python
# kind: model
# Step 1: world demand = consumption per person times the number of people;
# ":,.0f" shows no decimals and a comma between thousands
demand_computers = (table_19_4.loc["Computers per person"] * [L_n, L_s]).sum()
demand_apples = (table_19_4.loc["Apples per person"] * [L_n, L_s]).sum()
print(f"Computers: demand {demand_computers:,.0f} = supply {table_19_4.loc['Computers produced'].sum():,.0f}")
print(f"Apples:    demand {demand_apples:,.0f} = supply {table_19_4.loc['Apples produced'].sum():,.0f}")
# Step 2: condition (11), the world price between the two autarky prices
p_world = table_19_4.loc["Price of a computer, p (apples)", "North"]
print(f"Condition (11): autarky price South {x_s / z_s:.0f} > world price {p_world:.0f} > autarky price North "
      f"{x_n / z_n:.0f}: {x_s / z_s > p_world > x_n / z_n}")
# Step 3: world output under autarky and with trade
print(f"World output: {table_19_3.loc['Apples produced'].sum():,.0f} apples and "
      f"{table_19_3.loc['Computers produced'].sum():,.0f} computers under autarky, "
      f"{table_19_4.loc['Apples produced'].sum():,.0f} and {table_19_4.loc['Computers produced'].sum():,.0f} with trade")
```

```python
# kind: model
# Step 1: free trade with z_n 1% higher
better = free_trade(x_n, z_n * 1.01, L_n, x_s, z_s, L_s)
# Step 2: the rows and countries to compare, as (row, country) pairs
items = [("Price of a computer, p (apples)", "North"), ("Wage, w (apples)", "North"),
         ("Apples per person", "North"), ("Computers per person", "North"),
         ("Apples per person", "South"), ("Computers per person", "South")]
# Step 3: the percent change of each; `row, country = item` unpacks a pair
for item in items:
    row, country = item
    change = better.loc[row, country] / table_19_4.loc[row, country] - 1
    print(f"{country}, {row}: {100 * change:+.2f}%")
```

```python
# kind: model
# the North under autarky with all 500 workers; migrants and natives fare alike
migration = autarky(x_n, z_n, L_n + L_s)
table_19_5 = pd.DataFrame({"Born in the North": migration, "Migrants from the South": migration})
table_19_5
```

```python
# kind: model
# Step 1: the three arrangements, each as a table with the columns North and South
regimes = {"Autarky": table_19_3, "Free trade": table_19_4,
           "Free migration": pd.DataFrame({"North": migration, "South": migration})}
# Step 2: one row per arrangement; `for name in regimes` goes through the
# dictionary's names, and `rows.append(...)` adds a row to the list
rows = []
for name in regimes:
    t = regimes[name]
    rows.append([name, t.loc["Apples per person", "North"], t.loc["Computers per person", "North"],
                 t.loc["Apples per person", "South"], t.loc["Computers per person", "South"]])
# Step 3: the rows as a table
pd.DataFrame(rows, columns=["Regime", "North: apples", "North: computers",
                            "South: apples", "South: computers"])
```

```python
# kind: model
# Step 1: the transfer, shared among the 100 northerners
fee = 30                                                       # apples per migrant
north_apples = migration["Apples per person"] + fee * L_s / L_n
migrant_apples = migration["Apples per person"] - fee
computers_each = migration["Computers per person"]
# Step 2: each group's bundle next to its free-trade bundle
print(f"Northerner: {north_apples:.0f} apples, {computers_each:.0f} computers "
      f"(free trade: {table_19_4.loc['Apples per person', 'North']:.0f} and "
      f"{table_19_4.loc['Computers per person', 'North']:.0f})")
print(f"Migrant:    {migrant_apples:.0f} apples, {computers_each:.0f} computers "
      f"(free trade: {table_19_4.loc['Apples per person', 'South']:.0f} and "
      f"{table_19_4.loc['Computers per person', 'South']:.0f})")
# Step 3: the apples eaten add up to the apples produced
print(f"Apples eaten {L_n * north_apples + L_s * migrant_apples:,.0f} = apples produced "
      f"{migration['Apples produced']:,.0f}")
```

## Some basic facts about trade

### Fig. 1: U.S. import and export shares of GDP

```python
# kind: model
# Load the U.S. data of Figs. 1, 2 and 6, in billions of current dollars.
# `.set_index("year")` makes the years the row labels, so that `us.loc[2006]` is
# the row of 2006 and `us.exports` is one column, a Series with years as labels.
# `NaN` ("not a number") marks a missing value: the investment position starts
# only in 1976.
us = pd.read_csv(DATA_URL + "us_trade.csv").set_index("year")
us.tail()
```

```python
# kind: model
# Step 1: exports and imports as percent of GDP, 100 EX / Y and 100 IM / Y
shares = pd.DataFrame({
    "Exports": share_of_gdp(us.exports, us.gdp),
    "Imports": share_of_gdp(us.imports, us.gdp),
})
# the first and the last year of the data
first, last = shares.index[0], shares.index[-1]

# Step 2: the check against the figure's data file: the largest gap, in points
check = pd.read_csv(DATA_URL + "fig19-1.csv").set_index("year")
print(
    "Largest difference from fig19-1.csv: "
    f"{(shares.Exports - check.exports_share).abs().max():.4f} points"
)
shares.loc[[1950, 1957, 1976, 2006, 2022, 2025]].round(2)
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, U.S. exports and imports as shares of GDP
# Step 1: `px.line` with a list `y=[...]` draws one line per column
fig = px.line(
    shares.reset_index(),
    x="year",
    y=["Exports", "Imports"],
    color_discrete_sequence=[BLUE, GREEN],
    labels={"year": "Year", "value": "Percent of GDP", "variable": "Series"},
    title=(
        f"{first}–{last}: U.S. exports rose from {shares.Exports[first]:.1f}% to "
        f"{shares.Exports[last]:.1f}% of GDP, imports from "
        f"{shares.Imports[first]:.1f}% to {shares.Imports[last]:.1f}%"
    ),
)
fig.update_traces(line_width=3)

# Step 2: instead of a legend, the textbook writes the names next to the lines.
# `fig.add_annotation` puts a text at a point; `xshift` (and `yshift` up or down)
# moves it by a number of pixels, here 6 to the right of the line's end
fig.add_annotation(
    x=last,
    y=shares.Imports[last],
    text="Imports",
    showarrow=False,
    xanchor="left",
    xshift=6,
    font=dict(size=15, color=GREEN),
)
fig.add_annotation(
    x=last,
    y=shares.Exports[last],
    text="Exports",
    showarrow=False,
    xanchor="left",
    xshift=6,
    font=dict(size=15, color=BLUE),
)

# Step 3: the textbook's axes
fig.update_xaxes(range=[1948, 2033])
fig.update_yaxes(range=[2, 18.5], tickvals=[4, 6, 8, 10, 12, 14, 16, 18])

# Step 4: Bolivia's exports and imports (World Bank), hidden until clicked in
# the legend; they are much larger shares, so they get their own scale, and each
# name gives the line's range. Only Bolivia's lines are in the legend
fig.update_traces(showlegend=False)
for series, dash in [("exports", "solid"), ("imports", "dash")]:
    values = bolivia_series(series)
    name = (f"Bolivia: {series} (own scale, "
            f"{values.min():.0f}–{values.max():.0f}%)")
    add_bolivia_line(fig, series, name, dash, own_scale=True)
# the own scale is 3 times the left one, so both put zero at the same height
fig.update_layout(yaxis2=dict(range=[3 * 2, 3 * 18.5]))
legend_inside(fig)
fig.show()
```

```python
# kind: model
# Step 1: the 1950s, and 2022, the textbook's last year.
# `.idxmax()` gives the label (here the year) of the largest value
fifties = shares.loc[1950:1959]
print(
    f"1950s: highest export share {fifties.Exports.max():.2f}% "
    f"({fifties.Exports.idxmax()}), "
    f"highest import share {fifties.Imports.max():.2f}%"
)
print(
    f"2022, the textbook's last year: exports {shares.Exports[2022]:.2f}%, "
    f"imports {shares.Imports[2022]:.2f}%"
)

# Step 2: since when have imports been above exports? `~` means "not": `~above`
# is True in the years when imports were not above exports
above = shares.Imports > shares.Exports
print(
    "Imports have been above exports every year since "
    f"{above[~above].index.max() + 1}"
)

# Step 3: openness, exports + imports as a percent of GDP
openness = shares.Exports + shares.Imports
print(
    f"Exports + imports: {openness[1950]:.1f}% of GDP in 1950, "
    f"{openness.max():.1f}% at the peak ({openness.idxmax()}), "
    f"{openness[last]:.1f}% in {last}"
)
```

```python
# kind: model
# Step 1: load the World Bank data (percent of GDP) and the groups of each economy
world = pd.read_csv(DATA_URL + "wdi_trade.csv")
regions = pd.read_csv(DATA_URL + "countries.csv")   # region and income group

# Step 2: compare the U.S. rows with the BEA data of Fig. 1: the WDI copy the
# BEA's numbers, so the two should agree. Subtracting two Series lines them up by
# their labels (the years), and a year that one of them lacks gives NaN, which
# `.max()` skips
us_wdi = world[world.country == "U.S."].set_index("year")
gap = max(
    (us_wdi.exports - shares.Exports).abs().max(),
    (us_wdi.imports - shares.Imports).abs().max(),
)
# `.nunique()` counts the different values in a column
print(
    f"{world.country.nunique()} economies, {world.year.min()}-{world.year.max()}; "
    f"the U.S. rows start in {us_wdi.index.min()} and differ from the BEA data "
    f"by at most {gap:.2f} points"
)
world.head()
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, the palette of country colors
# too pale on a white background
LIGHT = ["#F7E1A0", "#E2E2E2", "#FBE426", "#16FF32", "#1CFFCE", "#2ED9FF"]
# 24 + 26 colors of two Plotly palettes, 44 of them kept
PALETTE = []
for color in px.colors.qualitative.Dark24 + px.colors.qualitative.Alphabet:
    if color not in LIGHT and color != "#2E91E5":
        PALETTE.append(color)
# Dark24's medium blue goes last: it is close to the book's navy
PALETTE.append("#2E91E5")
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, a color for every economy
def group_colors(names, groups, fixed=None):
    """Give each country a color that no other country in its groups uses.

    As far as the palette allows: when no color is free, the country gets the least
    used one, searched from the end of the palette.

    Arguments
        names  : the countries to color
        groups : the lists of countries shown together (the menu views)
        fixed  : {country: color} for the textbook countries, or None
    Returns
        a dictionary {country: color}
    """
    # start from a copy of the fixed colors (or an empty dictionary)
    colors = dict(fixed or {})
    for name in sorted(names):
        if name in colors:
            continue                    # `continue` skips to the next country
        # Step 1: `score` gives every color a cost (lower is better): 1 for each
        # country that already uses it anywhere
        score = {}
        for color in PALETTE:
            score[color] = list(colors.values()).count(color)
        # Step 2: 10 for each country of a large group that uses it (Europe has
        # more countries than there are colors), and 100 for each one of a group
        # small enough to avoid any clash. `a if test else b` gives a when the
        # test is True and b otherwise; `colors.get(other)` is None for a country
        # without a color yet
        for group in groups:
            if name in group:
                weight = 100 if len(group) <= len(PALETTE) else 10
                for other in group:
                    if colors.get(other) in score:
                        score[colors[other]] += weight
        # Step 3: `min(PALETTE, key=score.get)` picks the color with the lowest
        # cost (the first one on ties)
        best = min(PALETTE, key=score.get)
        # no free color: the least used one, searching from the end of the list
        # (`PALETTE[::-1]` is the list in reverse order), so that the leftovers
        # take the last, rarely used colors
        if score[best] >= 10:
            best = min(PALETTE[::-1], key=score.get)
        colors[name] = best
    return colors


# The color of every economy; the U.S. keeps the book's blue
COLORS = group_colors(
    regions.country,
    country_groups(regions, ["U.S."]).values(),
    {"U.S.": BLUE},
)
```

```python
# kind: drawing
# @title Drawing code: Figs. 1 to 6, the textbook's axis range when the data fit
def fit_range(values, book_range):
    """The textbook's axis range if every value fits in it, otherwise None.

    With None, Plotly chooses a range that shows every value.

    Arguments
        values     : the values drawn on the axis
        book_range : [lowest, highest], the textbook's range
    Returns
        book_range, or None
    """
    # every value between the lowest and the highest end of the textbook's range
    if values.min() >= book_range[0] and values.max() <= book_range[1]:
        return book_range
    # some value would fall off the chart: let Plotly choose
    return None
```

```python
# kind: model
# The flows that the buttons of the figure can show
FLOWS = {
    "Exports and imports": ["Exports", "Imports"],
    "Exports": ["Exports"],
    "Imports": ["Imports"],
}


def trade_shares_data(countries, flow):
    """The data of Fig. 1 for any economies, and the openness of each.

    Openness: exports + imports, percent of GDP, in each economy's latest year.

    Arguments
        countries : the economies to show
        flow      : a key of FLOWS, the flows to show
    Returns
        rows     : the chosen economies' rows of `world`
        long     : the flows to draw, one row per economy, year and flow
        openness : each economy's exports + imports in its latest year
    """
    # Step 1: `.isin(countries)` is True for the rows whose economy is in the
    # list; `.rename(columns={...})` gives the columns readable names
    rows = world[world.country.isin(countries)].rename(
        columns={"exports": "Exports", "imports": "Imports"}
    )
    # Step 2: `.melt(...)` stacks the export and import columns into one column
    # `share`, with a new column `flow` that says which is which
    long = rows.melt(
        id_vars=["country", "year"],
        value_vars=FLOWS[flow],
        var_name="flow",
        value_name="share",
    )
    # Step 3: `.groupby("country").last()` keeps each economy's last row with
    # both flows; openness is exports + imports in that year
    last = rows.dropna(subset=["Exports", "Imports"]).groupby("country").last()
    openness = last.Exports + last.Imports
    return rows, long, openness
```

```python
# kind: drawing
# @title Drawing code: Fig. 1 for any economies
def trade_shares_world(countries=("U.S.",), flow="Exports and imports"):
    """Exports and imports, percent of GDP (World Bank WDI), for any economies.

    Draws Fig. 1 (inspired by Fig. 19.1 in Jones) for any list of economies.

    Arguments
        countries : the economies to show
        flow      : "Exports and imports", "Exports" or "Imports"
    Returns
        a Plotly figure
    """
    # Step 1: the data (trade_shares_data)
    rows, long, openness = trade_shares_data(countries, flow)
    if len(rows) == 0:
        return go.Figure(layout=dict(title="Choose at least one economy"))

    # Step 2: the title names two economies and counts the rest.
    # `", ".join(names)` glues a list of texts together
    names = []
    for name in openness.index[:2]:
        names.append(f"{name} {openness[name]:.0f}%")
    more = f" + {len(openness) - 2} more" if len(openness) > 2 else ""

    # Step 3: one line per economy and flow: `line_dash="flow"` draws exports
    # solid and imports dashed, and `color_discrete_map=COLORS` gives each
    # economy its own color, in Colab and on the website
    fig = px.line(
        long,
        x="year",
        y="share",
        color="country",
        line_dash="flow",
        hover_name="country",
        color_discrete_map=COLORS,
        labels={"year": "Year", "share": "Percent of GDP", "flow": "Flow"},
        title="Latest exports + imports, % of GDP: " + ", ".join(names) + more,
    )
    fig.update_traces(line_width=3)

    # Step 4: the axes: the textbook's range when the data fit in it
    fig.update_xaxes(range=[1955, 2027])         # 1960 sits away from the corner
    fig.update_yaxes(range=fit_range(long.share.dropna(), [2, 18.5]))
    fig.update_layout(legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 1 for any economies. `interact` turns each argument of trade_shares_world
# into a widget, and draws the figure again every time you change one; the `;` at
# the end only hides an extra line of text. `SelectMultiple` is a list from which
# you can choose several items: hold Ctrl (Cmd on a Mac) and click. Its `value` is
# the list chosen at the start, here only the United States, as in the textbook.
# `ToggleButtons` shows a row of buttons, one per choice
interact(
    trade_shares_world,
    countries=SelectMultiple(options=sorted(world.country.unique()), value=["U.S."],
                             rows=8, description="economies", style=WIDE),
    flow=ToggleButtons(options=list(FLOWS), value="Exports and imports",
                       description="flows"),
);
```

```python
# kind: website
# @title Website version: exports and imports of every economy, one group at a time
# Step 1: Fig. 1 with every economy
fig = trade_shares_world(tuple(world.country.unique()), "Exports and imports")
# Step 2: a menu above the chart shows one group of economies at a time
group_menu(
    fig,
    country_groups(regions, ["U.S."]),
    "Textbook",
    "Exports (solid) and imports (dashed), percent of GDP: choose a group in the menu",
)
```

```python
# kind: model
# Openness in 2024: exports + imports, percent of GDP, from least to most open
in_2024 = world[world.year == 2024].set_index("country")
openness_2024 = (in_2024.exports + in_2024.imports).sort_values()
# the U.S. rank: `.index("U.S.")` finds its place in the list, counting from 0
rank = list(openness_2024.index).index("U.S.") + 1
print(
    f"In 2024 the U.S. is number {rank} of {len(openness_2024)} economies, "
    "counting from the least open"
)
openness_2024.loc[
    ["U.S.", "Brazil", "China", "Japan", "India", "Germany", "Ireland", "Singapore"]
].round(1)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 2: The U.S. trade balance as a share of GDP

```python
# kind: model
# The trade balance NX = EX - IM, as a percent of GDP
us["trade_balance"] = share_of_gdp(net_exports(us.exports, us.imports), us.gdp)
# the check against the figure's data file: the largest gap, in points
check = pd.read_csv(DATA_URL + "fig19-2.csv").set_index("year")
print(
    "Largest difference from fig19-2.csv: "
    f"{(us.trade_balance - check.trade_balance_pct_gdp).abs().max():.4f} points"
)
us.trade_balance.loc[[1950, 1975, 1976, 1987, 2006, 2025]].round(2)
```

```python
# kind: model
def balance_window(start, end):
    """The average U.S. trade balance over a window of years, and its deficit years.

    Fig. 2:  the average of 100 NX / Y from start to end (period_average)

    Arguments
        start, end : the first and the last year of the window
    Returns
        start, end : the same two years, in order (start <= end)
        avg        : the average trade balance, percent of GDP
        deficits   : the number of years with a deficit, NX < 0
    """
    # `min(a, b)` and `max(a, b)` give the smaller and the larger of two numbers,
    # so the window stays valid even if the two sliders cross
    start, end = min(start, end), max(start, end)
    avg = period_average(us.trade_balance, start, end)
    # `(series < 0).sum()` counts the deficit years, because each True counts as 1
    deficits = (us.trade_balance.loc[start:end] < 0).sum()
    return start, end, avg, deficits
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, the U.S. trade balance
def trade_balance_chart(start=1976, end=2025):
    """The U.S. trade balance (percent of GDP), with its average from start to end.

    Draws Fig. 2 (inspired by Fig. 19.2 in Jones).

    Arguments
        start, end : the first and the last year of the shaded window
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (balance_window)
    start, end, avg, deficits = balance_window(start, end)

    # Step 2: the trade balance, year by year; the title reports the window
    fig = px.line(
        us.reset_index(),
        x="year",
        y="trade_balance",
        color_discrete_sequence=[BLUE],
        labels={"year": "Year", "trade_balance": "Percent of GDP"},
        title=(
            f"{start}–{end}: average trade balance {avg:+.2f}% of GDP, "
            f"deficits in {deficits} of {end - start + 1} years"
        ),
    )
    fig.update_traces(line_width=3)

    # Step 3: the zero line; `add_vrect` shades the window between two x values,
    # and `add_shape(type="line", ...)` draws the dotted average as one segment
    fig.add_hline(y=0, line_dash="dash", line_color="black", line_width=1)
    fig.add_vrect(x0=start, x1=end, fillcolor=GRAY, opacity=0.15, line_width=0)
    fig.add_shape(
        type="line",
        x0=start,
        x1=end,
        y0=avg,
        y1=avg,
        line=dict(color=TEAL, width=3, dash="dot"),
    )

    # Step 4: what the two sides of zero mean
    fig.add_annotation(
        x=1990,
        y=1.6,
        text="Above zero: exports > imports",
        showarrow=False,
        font=dict(size=13),
    )
    fig.add_annotation(
        x=1965,
        y=-4.5,
        text="Below zero: imports > exports",
        showarrow=False,
        font=dict(size=13),
    )

    # Step 5: the textbook's axes, with no tick label in the corner
    fig.update_xaxes(range=[1948, 2027])
    fig.update_yaxes(range=[-6.5, 2.5], tickvals=[-5, -4, -3, -2, -1, 0, 1, 2])

    # Step 6: Bolivia's trade balance (World Bank), hidden until clicked in the
    # legend; it swings much more, so its extremes run off the chart
    add_bolivia_line(fig, "trade_balance", "Bolivia")
    return legend_inside(fig)
```

```python
# kind: widget
# Fig. 2 with two sliders for the window. `IntSlider` is a slider for whole
# numbers
interact(
    trade_balance_chart,
    start=IntSlider(value=1976, min=1950, max=2025, step=1,
                    description="first year", style=WIDE),
    end=IntSlider(value=2025, min=1950, max=2025, step=1,
                  description="last year", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 2 with a precomputed slider for the first year
# one picture of Fig. 2 per first year; the last year stays 2025
slider_figure(
    trade_balance_chart,
    "start",
    [1950, 1960, 1976, 1990, 2000, 2010],     # the first years
    start=1976,
    label="first year",
)
```

```python
# kind: model
# Step 1: 1950 to 1975: the surplus years and the deficit years
tb = us.trade_balance
early = tb.loc[1950:1975]
print(
    f"1950-1975: surplus in {(early > 0).sum()} of {len(early)} years; "
    f"deficits in {list(early[early < 0].index)}"
)

# Step 2: the surplus years since 1976 (none), and the largest deficit;
# `.idxmin()` gives the year of the smallest value
print(f"Surplus years after 1975: {list(tb.loc[1976:][tb.loc[1976:] > 0].index)}")
print(f"Largest deficit: {tb.min():.2f}% of GDP in {tb.idxmin()}")

# Step 3: the range since 2000, and the recent average
print(
    f"2000-2022: from {tb.loc[2000:2022].min():.2f}% "
    f"to {tb.loc[2000:2022].max():.2f}% of GDP"
)
print(f"Average 2023-2025: {period_average(tb, 2023, 2025):.2f}% of GDP")

# Step 4: equation (1): C + I + G = Y - NX, here 100 - NX in percent of GDP
print(f"2006: domestic uses C + I + G were {100 - tb[2006]:.1f}% of GDP (equation 1)")
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, the dotted average line of each economy
def add_average(fig, series, name, start, end):
    """Draw the average of a yearly series from start to end as a dotted segment.

    The dotted lines of Fig. 2 for any economies; period_average gives the average.

    Arguments
        fig        : the Plotly figure to draw on
        series     : a yearly series, with the years as labels
        name       : the economy, for its color and its legend group
        start, end : the first and the last year of the window
    Returns
        the average (NaN when the window has no data)
    """
    avg = period_average(series, start, end)
    # NaN (no data in the window) is not equal to itself
    if avg == avg:
        # `go.Scatter(..., mode="lines")` with two points draws one straight
        # segment. `legendgroup=name` ties it to the economy's line, so that a
        # click on the legend hides both, and `showlegend=False` keeps it out of
        # the legend
        fig.add_trace(
            go.Scatter(
                x=[start, end],
                y=[avg, avg],
                mode="lines",
                name=name + ", average",
                legendgroup=name,
                showlegend=False,
                line=dict(color=COLORS[name], width=3, dash="dot"),
            )
        )
    return avg
```

```python
# kind: drawing
# @title Drawing code: Fig. 2 for any economies
def trade_balance_world(countries=("U.S.",), start=1976, end=2024):
    """The trade balance (percent of GDP, WDI) and its average from start to end.

    Draws Fig. 2 (inspired by Fig. 19.2 in Jones) for any economies.

    Arguments
        countries  : the economies to show
        start, end : the first and the last year of the averages
    Returns
        a Plotly figure
    """
    # Step 1: the window, in order even if the sliders cross, and the chosen rows
    start, end = min(start, end), max(start, end)
    rows = world[world.country.isin(countries)]

    # Step 2: one line per economy, in its own color
    fig = px.line(
        rows,
        x="year",
        y="trade_balance",
        color="country",
        hover_name="country",
        color_discrete_map=COLORS,
        labels={"year": "Year", "trade_balance": "Percent of GDP"},
    )
    fig.update_traces(line_width=3)

    # Step 3: each economy's dotted average (add_average), and its text for the
    # title
    names = []
    for name in sorted(set(rows.country)):
        series = rows[rows.country == name].set_index("year").trade_balance
        avg = add_average(fig, series, name, start, end)
        if avg == avg:
            # + 0.0 turns -0.0 into 0.0
            names.append(f"{name} {round(avg, 1) + 0.0:+.1f}%")
        else:
            names.append(f"{name}: no data")

    # Step 4: the title names two economies and counts the rest
    more = f" + {len(names) - 2} more" if len(names) > 2 else ""
    fig.update_layout(
        title=f"Average trade balance {start}–{end}: " + ", ".join(names[:2]) + more,
        legend_title_text="",
    )

    # Step 5: the zero line, the shaded window and the axes
    fig.add_hline(y=0, line_dash="dash", line_color="black", line_width=1)
    fig.add_vrect(x0=start, x1=end, fillcolor=GRAY, opacity=0.15, line_width=0)
    fig.update_xaxes(range=[1955, 2027])         # 1960 sits away from the corner
    fig.update_yaxes(range=fit_range(rows.trade_balance.dropna(), [-6.5, 2.5]))
    return fig
```

```python
# kind: widget
# Fig. 2 for any economies, with two sliders for the window of the averages
interact(
    trade_balance_world,
    countries=SelectMultiple(options=sorted(world.country.unique()), value=["U.S."],
                             rows=8, description="economies", style=WIDE),
    start=IntSlider(value=1976, min=1960, max=2025, step=1,
                    description="first year", style=WIDE),
    end=IntSlider(value=2024, min=1960, max=2025, step=1,
                  description="last year", style=WIDE),
);
```

```python
# kind: website
# @title Website version: the trade balance of every economy, 1976-2024 averages
# Step 1: Fig. 2 with every economy, and the averages over 1976-2024
fig = trade_balance_world(tuple(world.country.unique()), 1976, 2024)
# Step 2: a menu above the chart shows one group of economies at a time
group_menu(
    fig,
    country_groups(regions, ["U.S."]),
    "Textbook",
    "Trade balances, percent of GDP, with 1976–2024 averages (dotted): choose a group",
)
```

```python
# kind: model
# The average trade balance of the G7, 1976-2024. `.pivot(...)` turns the long
# table into a wide one: years as rows, countries as columns
g7_balance = world[world.country.isin(G7)].pivot(
    index="year",
    columns="country",
    values="trade_balance",
)
period_average(g7_balance, 1976, 2024).sort_values().round(2)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 3: The trade balance around the world

```python
# kind: model
# Load the nine textbook countries. A new column made from other columns is
# computed for every row at once: our function `trade_balance_share` applies
# 100 (1 - c - i - g), equation (2), to all 576 rows
pwt = pd.read_csv(DATA_URL + "pwt_trade.csv")
pwt["trade_balance"] = trade_balance_share(pwt.csh_c, pwt.csh_i, pwt.csh_g)
pwt.head()
```

```python
# kind: model
# Every economy of PWT 11.0, with the same trade balance
pwt_world = pd.read_csv(DATA_URL + "pwt_trade_world.csv")
pwt_world["trade_balance"] = trade_balance_share(
    pwt_world.csh_c, pwt_world.csh_i, pwt_world.csh_g
)
print(
    f"{pwt_world.country.nunique()} economies, "
    f"{pwt_world.year.min()}-{pwt_world.year.max()}"
)
```

```python
# kind: model
# The textbook's five countries of Fig. 3, in its order
FIG3 = ["U.S.", "Japan", "China", "France", "Germany"]


def book_order(countries, book, available):
    """The chosen countries with data, the textbook's first, and those without data.

    The textbook's countries come in its order, then the others from A to Z.

    Arguments
        countries : the chosen countries
        book      : the textbook's countries, in its order
        available : the countries that have data
    Returns
        order   : the chosen countries with data
        missing : the chosen countries without data
    """
    order, missing = [], []
    for name in list(book) + sorted(countries):
        # each chosen country once
        if name in countries and name not in order and name not in missing:
            if name in available:
                order.append(name)
            else:
                missing.append(name)
    # a function can `return` two results at once; the caller unpacks them into
    # two names: `order, missing = book_order(...)`
    return order, missing
```

```python
# kind: model
def world_balance_data(year, vintage, countries):
    """The two bars of Fig. 3 for each chosen country, in one year.

    Fig. 3:  100 NX / Y, and the same as a share of U.S. GDP, 100 NX / Y_US

    Arguments
        year      : the year
        vintage   : "PWT 11.0" or "PWT 10.01", the version of the table
        countries : the chosen countries
    Returns
        year    : the year shown (PWT 10.01 ends in 2019)
        bars    : one row per country: the trade balance as a percent of its own
                  GDP and as a percent of U.S. GDP
        missing : the chosen countries without data
    """
    # Step 1: the table of that version, and the year (PWT 10.01 ends in 2019)
    source = pwt_world if vintage == "PWT 11.0" else pwt
    year = min(year, source[source.vintage == vintage].year.max())
    rows = source[(source.year == year) & (source.vintage == vintage)]
    rows = rows.set_index("country")
    # Step 2: the chosen countries with data, the textbook's first
    order, missing = book_order(countries, FIG3, rows.index)
    one = rows.loc[order]
    # Step 3: the two bars: a share of own GDP, and a share of U.S. GDP
    bars = pd.DataFrame({
        "Share of own GDP": one.trade_balance,
        "Share of U.S. GDP": share_of_us_gdp(
            one.trade_balance, one.cgdpo, rows.loc["U.S.", "cgdpo"]
        ),
    })
    return year, bars, missing
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, the title
def world_title(year, vintage, bars, missing):
    """The title of Fig. 3: the U.S. deficit and the largest surplus.

    The surplus in percent of U.S. GDP; a note instead when a chosen country has no
    data.

    Arguments
        year    : the year shown
        vintage : the version of the Penn World Table
        bars    : the two bars of each country (world_balance_data)
        missing : the chosen countries without data
    Returns
        the title, a text
    """
    # Step 1: a note when some chosen country has no data, or none is chosen
    if missing:
        return f"{year}: no {vintage} data for " + ", ".join(missing[:3])
    if len(bars) == 0:
        return "Choose at least one country"
    # Step 2: the year and the U.S. deficit, in percent of U.S. GDP
    text = f"{year} ({vintage}): "
    if "U.S." in bars.index:
        text += f"U.S. deficit {-bars.loc['U.S.', 'Share of own GDP']:.1f}% of GDP; "
    # the country with the largest balance in percent of U.S. GDP; + 0.0 turns
    # -0.0 into 0.0
    top = bars["Share of U.S. GDP"].idxmax()
    value = round(bars.loc[top, "Share of U.S. GDP"], 2) + 0.0
    # Step 3: a surplus if the largest balance is positive, else a deficit
    if value > 0:
        return text + f"largest surplus {top}, {value:.2f}% of U.S. GDP"
    return text + f"smallest deficit {top}, {value:.2f}% of U.S. GDP"
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, the trade balance around the world
def world_balance_chart(year=2023, vintage="PWT 11.0", countries=FIG3):
    """The trade balance as a share of own GDP and of U.S. GDP, in one year.

    Draws Fig. 3 (inspired by Fig. 19.3 in Jones).

    Arguments
        year      : the year
        vintage   : "PWT 11.0" or "PWT 10.01", the version of the table
        countries : the countries to show
    Returns
        a Plotly figure
    """
    # Step 1: the two bars of each country (world_balance_data)
    year, bars, missing = world_balance_data(year, vintage, countries)

    # Step 2: `.melt(id_vars="country")` turns the two measure columns into rows,
    # one row per country and measure: the long shape that `px.bar` needs
    long = bars.reset_index().melt(
        id_vars="country",
        var_name="Measure",
        value_name="Percent",
    )

    # Step 3: with `color="Measure"` and `barmode="group"`, the two bars of each
    # country stand side by side
    fig = px.bar(
        long,
        x="country",
        y="Percent",
        color="Measure",
        barmode="group",
        hover_name="country",
        color_discrete_map={"Share of own GDP": BLUE, "Share of U.S. GDP": GREEN},
        labels={"country": "", "Percent": "Percent"},
        title=world_title(year, vintage, bars, missing),
    )
    fig.add_hline(y=0, line_color="black", line_width=1)

    # Step 4: the textbook's range, unless a bar does not fit
    book = fit_range(long.Percent, [-9, 12.5])
    if book:
        fig.update_yaxes(
            range=book,
            tickvals=[-8, -6, -4, -2, 0, 2, 4, 6, 8, 10, 12],
        )
    fig.update_layout(
        legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top", title="")
    )

    # Step 5: Bolivia's two bars (PWT 11.0), hidden until clicked in the legend
    if vintage == "PWT 11.0" and "Bolivia" not in countries:
        add_bolivia_bars(fig, year)
    return fig


def add_bolivia_bars(fig, year):
    """Bolivia's two bars of Fig. 3 (PWT 11.0), hidden until clicked in the legend.

    `offsetgroup` puts each bar in the place of the bars of the same measure.
    """
    _, bolivia, _ = world_balance_data(year, "PWT 11.0", ["Bolivia"])
    for measure in ["Share of own GDP", "Share of U.S. GDP"]:
        fig.add_trace(
            go.Bar(
                x=["Bolivia"],
                y=[bolivia.loc["Bolivia", measure]],
                name="Bolivia: " + measure[0].lower() + measure[1:],
                offsetgroup=measure,
                marker_color=BOLIVIA_COLOR,
                opacity=1 if measure == "Share of own GDP" else 0.5,
            )
        )
    return hide_bolivia(fig)
```

```python
# kind: widget
# Fig. 3 with a slider for the year, buttons for the version of the table and a
# list of countries (hold Ctrl, or Cmd on a Mac, and click to choose several)
interact(
    world_balance_chart,
    year=IntSlider(value=2023, min=1990, max=2023, step=1,
                   description="year", style=WIDE),
    vintage=ToggleButtons(options=["PWT 11.0", "PWT 10.01"], value="PWT 11.0",
                          description="data"),
    countries=SelectMultiple(options=sorted(pwt_world.country.unique()), value=FIG3,
                             rows=8, description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 3 with a precomputed slider for the year (PWT 11.0)
# one picture of Fig. 3 per year
slider_figure(
    world_balance_chart,
    "year",
    [2000, 2005, 2007, 2010, 2015, 2017, 2019, 2023],     # the years
    start=2023,
)
```

```python
# kind: model
# Step 1: the textbook's bars, read off its figure
book = pd.DataFrame(
    {
        "Share of own GDP": [-4.0, 1.8, 3.0, -2.9, 7.0],
        "Share of U.S. GDP": [-4.0, 0.45, 3.05, -0.45, 1.5],
    },
    index=FIG3,
)

# Step 2: next to them, the trade balance in PWT 10.01 (2017 and 2019) and in
# PWT 11.0 (2019)
compare = pd.DataFrame({"Textbook": book["Share of own GDP"]})
for year in [2017, 2019]:
    one = pwt[(pwt.year == year) & (pwt.vintage == "PWT 10.01")].set_index("country")
    compare[f"PWT 10.01, {year}"] = one.trade_balance
compare["PWT 11.0, 2019"] = (
    pwt[(pwt.year == 2019) & (pwt.vintage == "PWT 11.0")]
    .set_index("country")
    .trade_balance
)
compare.round(2)
```

```python
# kind: model
# The U.S. deficit and the other four balances, in percent of U.S. GDP
for vintage, year in [("PWT 10.01", 2017), ("PWT 11.0", 2023)]:
    one = pwt[(pwt.year == year) & (pwt.vintage == vintage)].set_index("country")
    one = one.loc[FIG3]
    in_us_gdp = share_of_us_gdp(one.trade_balance, one.cgdpo, one.loc["U.S.", "cgdpo"])
    print(
        f"{year} ({vintage}): U.S. deficit {-in_us_gdp['U.S.']:.2f}% of U.S. GDP; "
        f"surpluses of the other four together {in_us_gdp.drop('U.S.').sum():.2f}%"
    )
```

```python
# kind: model
# The number of economies with a trade deficit, in 1990 and in 2023
deficit_count = {}
for year in [1990, 2023]:
    one_year = pwt_world[pwt_world.year == year]
    deficit_count[year] = f"{(one_year.trade_balance < 0).sum()} of {len(one_year)}"
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, the trade balance of every economy on a map
# `px.choropleth` colors countries on a map. `locations="iso3"` tells it where
# each row belongs, using three-letter country codes; `animation_frame="year"`
# makes one frame per year; and `range_color` fixes the color scale, so that the
# colors mean the same in every year (balances beyond 20 percent of GDP, up or
# down, get the darkest color)
fig = px.choropleth(
    pwt_world,
    locations="iso3",
    color="trade_balance",
    hover_name="country",
    animation_frame="year",
    range_color=[-20, 20],
    color_continuous_scale="RdBu",          # red for deficits, blue for surpluses
    labels={"trade_balance": "Trade balance (% of GDP)", "year": "Year"},
    title=(
        f"Most economies run trade deficits: {deficit_count[1990]} in 1990, "
        f"{deficit_count[2023]} in 2023"
    ),
)
# Bolivia: a ring on the map, hidden until clicked in the legend
fig.add_trace(
    go.Scattergeo(
        locations=["BOL"],
        locationmode="ISO-3",
        mode="markers",
        name="Bolivia",
        showlegend=True,
        marker=dict(size=16, symbol="circle-open", color="black", line_width=3),
    )
)
hide_bolivia(fig)
fig.update_layout(
    coloraxis_colorbar=dict(title="% of GDP"),
    margin=dict(l=0, r=0, t=60, b=0),
)
legend_inside(fig, y=0.05, yanchor="bottom")
fig.show()
```

```python
# kind: model
# Your turn: try it here

```

## Trade and growth around the world

### Fig. 4: The trade balance in rapidly growing countries

```python
# kind: model
# The textbook's five fast-growing economies, and their rows of both PWT versions
FIG4 = ["China", "India", "Singapore", "Ireland", "S. Korea"]
fast = pwt[pwt.country.isin(FIG4)]


def fast_growers_data(start, end, vintage, countries):
    """The bars of Fig. 4: each economy's average trade balance over a window.

    Fig. 4:  the average of 100 NX / Y from start to end (period_average)

    Arguments
        start, end : the first and the last year of the window
        vintage    : "PWT 11.0" or "PWT 10.01", the version of the table
        countries  : the chosen economies
    Returns
        end     : the last year used (PWT 10.01 ends in 2019)
        avg     : each economy's average trade balance, percent of own GDP
        missing : the chosen economies without data
    """
    # Step 1: one row per year and one column per country, with `.pivot(...)`
    source = pwt_world if vintage == "PWT 11.0" else pwt
    wide = source[source.vintage == vintage].pivot(
        index="year",
        columns="country",
        values="trade_balance",
    )
    end = min(end, wide.index.max())                 # PWT 10.01 ends in 2019
    # Step 2: the chosen economies, the textbook's first: `wide[order]` keeps
    # their columns in that order, and period_average gives one average each
    order, missing = book_order(countries, FIG4, wide.columns)
    avg = period_average(wide[order], start, end)
    return end, avg, missing
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, the trade balance in rapidly growing countries
def fast_growers_chart(start=2000, end=2023, vintage="PWT 11.0", countries=FIG4):
    """The average trade balance (percent of own GDP) of fast-growing economies.

    Draws Fig. 4 (inspired by Fig. 19.4 in Jones), for the textbook's five or any
    chosen economies.

    Arguments
        start, end : the first and the last year of the averages
        vintage    : "PWT 11.0" or "PWT 10.01", the version of the table
        countries  : the economies to show
    Returns
        a Plotly figure
    """
    # Step 1: the averages (fast_growers_data), and the title
    end, avg, missing = fast_growers_data(start, end, vintage, countries)
    bars = avg.rename("average").reset_index()
    title = (
        f"{start}–{end} ({vintage}): {(avg > 0).sum()} of {len(avg)} economies "
        "ran trade surpluses on average"
    )
    if missing:
        title = f"{start}–{end}: no {vintage} data for " + ", ".join(missing[:3])

    # Step 2: one bar per economy; `text_auto=".1f"` writes each bar's value, with
    # one decimal, on the bar
    fig = px.bar(
        bars,
        x="country",
        y="average",
        text_auto=".1f",
        hover_name="country",
        color_discrete_sequence=[GREEN],
        labels={"country": "", "average": "Percent of own GDP"},
        title=title,
    )
    fig.add_hline(y=0, line_color="black", line_width=1)

    # Step 3: the textbook's range, unless a bar does not fit
    book = fit_range(avg.dropna(), [-5, 30])
    if book:
        fig.update_yaxes(range=book, tickvals=[0, 5, 10, 15, 20, 25, 30])

    # Step 4: Bolivia's bar (PWT 11.0), hidden until clicked in the legend
    if vintage == "PWT 11.0" and "Bolivia" not in countries:
        _, bolivia, _ = fast_growers_data(start, end, vintage, ["Bolivia"])
        fig.add_trace(
            go.Bar(
                x=["Bolivia"],
                y=[bolivia["Bolivia"]],
                name="Bolivia",
                showlegend=True,
                marker_color=BOLIVIA_COLOR,
                texttemplate="%{y:.1f}",
            )
        )
        hide_bolivia(fig)
        legend_inside(fig, x=0.99, xanchor="right")
    return fig
```

```python
# kind: widget
# Fig. 4 with sliders for the window, buttons for the version of the table and a
# list of countries; the first year stops at 2005 and the last starts at 2010
interact(
    fast_growers_chart,
    start=IntSlider(value=2000, min=1990, max=2005, step=1,
                    description="first year", style=WIDE),
    end=IntSlider(value=2023, min=2010, max=2023, step=1,
                  description="last year", style=WIDE),
    vintage=ToggleButtons(options=["PWT 11.0", "PWT 10.01"], value="PWT 11.0",
                          description="data"),
    countries=SelectMultiple(options=sorted(pwt_world.country.unique()), value=FIG4,
                             rows=8, description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 4 with a precomputed slider for the last year
# one picture of Fig. 4 per last year; the first year stays 2000, with PWT 11.0
slider_figure(
    fast_growers_chart,
    "end",
    [2010, 2015, 2017, 2019, 2023],     # the last years
    start=2023,
    label="last year",
)
```

```python
# kind: model
# The yearly trade balances of the five in PWT 11.0, and the rows of the lowest
# and the highest (`.idxmin()` and `.idxmax()` give their row labels)
annual = fast[fast.vintage == "PWT 11.0"]
low = annual.loc[annual.trade_balance.idxmin()]
high = annual.loc[annual.trade_balance.idxmax()]
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, the yearly trade balances of the five
# one line per country; the title reports the lowest and the highest balance
fig = px.line(
    annual,
    x="year",
    y="trade_balance",
    color="country",
    hover_name="country",
    color_discrete_sequence=[BLUE, GRAY, TEAL, GREEN, "#5aa0d8"],
    labels={
        "year": "Year",
        "trade_balance": "Percent of own GDP",
        "country": "Country",
    },
    title=(
        f"Yearly trade balances swing: {low.country} {low.trade_balance:.1f}% "
        f"in {low.year}, {high.country} {high.trade_balance:.1f}% in {high.year}"
    ),
)
fig.add_hline(y=0, line_color="black", line_width=1)
# Bolivia's yearly balance (PWT 11.0), hidden until clicked in the legend
bolivia_pwt = pwt_world[pwt_world.country == "Bolivia"]
fig.add_trace(
    go.Scatter(
        x=bolivia_pwt.year,
        y=bolivia_pwt.trade_balance,
        name="Bolivia",
        line=dict(color=BOLIVIA_COLOR, width=2),
    )
)
hide_bolivia(fig)
fig.update_yaxes(range=[-40, 60], tickvals=[-20, 0, 20, 40, 60])
fig.show()
```

```python
# kind: model
# Step 1: the textbook's bars, read off its figure
book4 = pd.Series([2.9, -0.4, 16.1, 22.8, 3.5], index=FIG4)
# Step 2: the five in PWT 10.01: one row per year, one column per country
wide10 = fast[fast.vintage == "PWT 10.01"].pivot(
    index="year",
    columns="country",
    values="trade_balance",
)
# Step 3: the averages over three windows, next to the textbook's bars
windows = pd.DataFrame({"Textbook": book4})
for start, end in [(2000, 2017), (2000, 2019), (1990, 2019)]:
    windows[f"PWT 10.01, {start}–{end}"] = period_average(wide10, start, end)
windows.round(2)
```

```python
# kind: model
def growth_rate(y, start, end):
    """The average annual growth rate between two years, in percent.

    The growth formula of Chapter 3:  100 ln(y_end / y_start) / (end - start)

    Arguments
        y          : a table whose rows are years (here one column per economy)
        start, end : the first and the last year
    Returns
        the average annual growth rate of each column, in percent
    """
    # `np.log` is the natural logarithm; the formula works on every column of the
    # wide table at once
    return 100 * np.log(y.loc[end] / y.loc[start]) / (end - start)


# Step 1: real GDP per person, then one row per year and one column per economy
pwt_world["gdp_per_person"] = pwt_world.rgdpna / pwt_world["pop"]
income = pwt_world.pivot(index="year", columns="country", values="gdp_per_person")
balance = pwt_world.pivot(index="year", columns="country", values="trade_balance")

# Step 2: growth and the average trade balance, 2000-2023, in one table;
# `.dropna()` drops the economies that miss either one
growers = pd.DataFrame({
    "growth": growth_rate(income, 2000, 2023),
    "trade_balance": period_average(balance, 2000, 2023),
}).dropna().reset_index()
growers.sort_values("trade_balance").head(7).round(1)
```

```python
# kind: model
# Step 1: set aside the economies whose average balance is beyond 40 percent of
# GDP, up or down, and say which
odd = growers[growers.trade_balance.abs() > 40]
print(f"Set aside: {', '.join(odd.country)}")
growers = growers[growers.trade_balance.abs() <= 40].copy()

# Step 2: a group for the legend (`.map({...})` replaces True and False by the
# group names), and a label for the textbook's five only:
# `np.where(test, a, b)` takes a where the test is True and b elsewhere
growers["group"] = growers.country.isin(FIG4).map(
    {True: "Textbook's five", False: "Other economies"}
)
growers["label"] = np.where(growers.country.isin(FIG4), growers.country, "")

# Step 3: the least-squares line of the trade balance against growth: its slope
# is the change in the trade balance per point of faster growth
slope, intercept = np.polyfit(growers.growth, growers.trade_balance, 1)
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, growth and the trade balance in every economy
# Step 1: one point per economy. `trendline="ols"` with
# `trendline_scope="overall"` fits one straight line through all the points,
# whatever their color
fig = px.scatter(
    growers,
    x="growth",
    y="trade_balance",
    color="group",
    text="label",
    hover_name="country",
    trendline="ols",
    trendline_scope="overall",
    color_discrete_map={"Textbook's five": GREEN, "Other economies": GRAY},
    labels={
        "growth": "Growth of GDP per person, 2000–2023 (% a year)",
        "trade_balance": "Average trade balance (% of GDP)",
        "group": "",
    },
    title=(
        f"{len(growers)} economies: 1 point faster growth, "
        f"{slope:+.1f} points of trade balance"
    ),
)
# Step 2: the labels above the points, and the fitted line in blue
fig.update_traces(textposition="top center", marker_size=9)
fig.update_traces(line=dict(color=BLUE, width=3), selector=dict(mode="lines"))
fig.add_hline(y=0, line_color="black", line_width=1)
# Step 3: a ring around Bolivia's point, hidden until clicked in the legend
bolivia_point = growers[growers.country == "Bolivia"]
fig.add_trace(
    go.Scatter(
        x=bolivia_point.growth,
        y=bolivia_point.trade_balance,
        mode="markers",
        name="Bolivia",
        marker=dict(
            size=18,
            symbol="circle-open",
            color=BOLIVIA_COLOR,
            line_width=3,
        ),
    )
)
hide_bolivia(fig)
fig.show()
# Step 4: below the chart, the correlation of growth and the trade balance, a
# number between -1 and +1 (`a.corr(b)` is the correlation of two columns)
print(f"Correlation: {growers.growth.corr(growers.trade_balance):.2f}")
```

```python
# kind: model
# Your turn: try it here

```

## The twin deficits

### Fig. 5: U.S. investment, budget deficit, and trade deficit

```python
# kind: model
# Load the three series of Fig. 5, percent of GDP
twin = pd.read_csv(DATA_URL + "fig19-5.csv").set_index("year")
twin.head()
```

```python
# kind: model
# Step 1: readable column names, which then appear in the legend;
# `.rename(columns={...})` renames the columns
named = twin.rename(
    columns={
        "investment_pct_gdp": "Investment",
        "budget_deficit_pct_gdp": "Budget deficit",
        "trade_deficit_pct_gdp": "Trade deficit",
    }
)
# Step 2: domestic saving S = I + NX, equation (4), with NX = -(trade deficit)
named["Domestic saving, S = I + NX"] = domestic_saving(
    named.Investment, -named["Trade deficit"]
)
# Step 3: check that S - I equals minus the trade deficit in every year
gap = net_capital_outflow(named["Domestic saving, S = I + NX"], named.Investment)
print(
    "S - I equals minus the trade deficit in every year: "
    f"{((gap + named['Trade deficit']).abs() < 1e-9).all()}"
)
named.loc[[1979, 1986, 2006, 2025]].round(2)
```

```python
# kind: model
# The episodes of the menu, each with its first and last year
EPISODES = {
    "1980s: 1979 to 1986": (1979, 1986),
    "2000s: 2000 to 2006": (2000, 2006),
    "Great Recession: 2007 to 2010": (2007, 2010),
    "Covid-19: 2019 to 2021": (2019, 2021),
}
# the four lines of the figure
LINES = ["Investment", "Budget deficit", "Trade deficit", "Domestic saving, S = I + NX"]


def episode_change(episode):
    """The change of each line of Fig. 5 over one episode, in points of GDP.

    Fig. 5:  the value in the last year minus the value in the first year

    Arguments
        episode : a key of EPISODES
    Returns
        start, end : the first and the last year of the episode
        change     : the change of each column of `named`, in points of GDP
    """
    start, end = EPISODES[episode]
    # `named.loc[end] - named.loc[start]` subtracts two rows, column by column
    change = named.loc[end] - named.loc[start]
    return start, end, change
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, U.S. investment, budget deficit and trade deficit
def twin_deficits_chart(episode="1980s: 1979 to 1986"):
    """Investment, the budget deficit and the trade deficit, percent of GDP.

    Draws Fig. 5 (inspired by Fig. 19.5 in Jones), with one episode shaded.

    Arguments
        episode : a key of EPISODES, the episode to shade
    Returns
        a Plotly figure
    """
    # Step 1: the changes over the episode (episode_change)
    start, end, change = episode_change(episode)

    # Step 2: the four lines; the title reports the changes
    fig = px.line(
        named.reset_index(),
        x="year",
        y=LINES,
        color_discrete_sequence=[TEAL, BLUE, GREEN, GRAY],
        labels={"year": "Year", "value": "Percent of GDP"},
        title=(
            f"{start}→{end}: budget deficit {change['Budget deficit']:+.1f}, "
            f"trade deficit {change['Trade deficit']:+.1f}, "
            f"investment {change['Investment']:+.1f} points"
        ),
    )
    # thick lines, and domestic saving thinner and dotted
    fig.update_traces(line_width=3)
    fig.update_traces(selector=dict(name=LINES[3]), line_width=2, line_dash="dot")

    # Step 3: the zero line, the shaded episode and the axes
    fig.add_hline(y=0, line_dash="dash", line_color="black", line_width=1)
    fig.add_vrect(x0=start, x1=end, fillcolor=GRAY, opacity=0.2, line_width=0)
    fig.update_xaxes(range=[1958, 2027])
    # room above the lines for the legend
    fig.update_yaxes(range=[-5, 28], tickvals=[0, 5, 10, 15, 20, 25])
    fig.update_layout(
        legend=dict(orientation="h", x=0.01, y=0.99, xanchor="left", yanchor="top"),
        legend_title_text="",
    )

    # Step 4: Bolivia's three lines (World Bank and IMF), hidden until clicked
    # in the legend; its largest trade surpluses run below the chart. One legend
    # entry, "Bolivia", shows or hides all three (`legendgroup`, one group per
    # episode); the hover names each line
    for series, dash in [("investment", "solid"), ("budget_deficit", "dash"),
                         ("trade_deficit", "dot")]:
        name = "Bolivia: " + series.replace("_", " ")
        add_bolivia_line(fig, series, name, dash)
        fig.update_traces(
            legendgroup="Bolivia, " + episode,
            showlegend=(series == "investment"),
            selector=dict(name=name),
        )
    fig.update_traces(name="Bolivia", selector=dict(name="Bolivia: investment"))
    return fig
```

```python
# kind: widget
# Fig. 5 with a menu of episodes. `Dropdown` is a menu, and `list(EPISODES)` lists
# the keys of the dictionary, the names of the episodes
interact(
    twin_deficits_chart,
    episode=Dropdown(options=list(EPISODES), value="1980s: 1979 to 1986",
                     description="episode", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 5 with a precomputed slider for the episode
# one picture of Fig. 5 per episode
slider_figure(
    twin_deficits_chart,
    "episode",
    [
        "1980s: 1979 to 1986",
        "2000s: 2000 to 2006",
        "Great Recession: 2007 to 2010",
        "Covid-19: 2019 to 2021",
    ],
    start="1980s: 1979 to 1986",
)
```

```python
# kind: model
# The average of each line by decade. `named.index // 10 * 10` turns each year
# into its decade (1987 becomes 1980): `//` divides and drops the remainder.
# `.groupby(...)` then puts the years of each decade together, and `.mean()`
# averages them
decades = named.groupby(named.index // 10 * 10).mean().round(2)
decades.index.name = "decade"
decades
```

```python
# kind: model
# Step 1: load the three lines for most economies, and keep the U.S. rows
twin_world = pd.read_csv(DATA_URL + "twin_deficits_world.csv")
us_world = twin_world[twin_world.country == "U.S."].set_index("year")
# Step 2: the U.S. rows next to the BEA data of Fig. 5, in four years
pd.DataFrame({
    "Investment, private (BEA)": named.Investment,
    "Investment, all (WDI)": us_world.investment,
    "Budget deficit, federal (BEA)": named["Budget deficit"],
    "Budget deficit, all governments (IMF)": us_world.budget_deficit,
    "Trade deficit (BEA)": named["Trade deficit"],
    "Trade deficit (WDI)": us_world.trade_deficit,
}).loc[[2007, 2009, 2020, 2024]].round(1)
```

```python
# kind: model
# Step 1: readable names for the three lines
WORLD_LINES = {
    "investment": "Investment",
    "budget_deficit": "Budget deficit",
    "trade_deficit": "Trade deficit",
}
# Step 2: the economies with both deficits in at least 5 years, for the menu
counts = twin_world.dropna(subset=["budget_deficit", "trade_deficit"])
counts = counts.groupby("country").year.count()
TWIN_COUNTRIES = sorted(counts[counts >= 5].index)


def twin_deficits_data(country):
    """The three lines of Fig. 5 for one economy, and the correlation of its deficits.

    Fig. 5:  r = the correlation of the budget and the trade deficit

    Arguments
        country : the economy
    Returns
        one  : its rows of `twin_world`, with readable column names
        both : the rows of the years with both deficits
        r    : the correlation of the two deficits, rounded to two decimals
    """
    # Step 1: the economy's rows, and the years that have both deficits
    one = twin_world[twin_world.country == country].rename(columns=WORLD_LINES)
    both = one.dropna(subset=["Budget deficit", "Trade deficit"])
    # Step 2: the correlation of the two columns; + 0.0 turns -0.0 into 0.0
    r = round(both["Budget deficit"].corr(both["Trade deficit"]), 2) + 0.0
    return one, both, r
```

```python
# kind: drawing
# @title Drawing code: Fig. 5 for any economy
def twin_deficits_world(country="U.S."):
    """Investment, the budget deficit and the trade deficit, percent of GDP.

    Draws Fig. 5 (inspired by Fig. 19.5 in Jones) for any economy.

    Arguments
        country : the economy
    Returns
        a Plotly figure
    """
    # Step 1: the data and the correlation (twin_deficits_data)
    one, both, r = twin_deficits_data(country)

    # Step 2: the three lines; the title reports the correlation
    fig = px.line(
        one,
        x="year",
        y=list(WORLD_LINES.values()),
        color_discrete_sequence=[TEAL, BLUE, GREEN],
        labels={"year": "Year", "value": "Percent of GDP"},
        title=(
            f"{country}, {both.year.min()}–{both.year.max()}: correlation of the "
            f"budget and trade deficits {r:+.2f}"
        ),
    )
    fig.update_traces(line_width=3)
    fig.add_hline(y=0, line_dash="dash", line_color="black", line_width=1)

    # Step 3: the axes. `.stack()` puts all the columns of a table into one long
    # column, so that fit_range sees every value of the three lines
    fig.update_xaxes(range=[1975, 2027])         # 1980 sits away from the corner
    fig.update_yaxes(
        range=fit_range(one[list(WORLD_LINES.values())].stack(), [-5, 28])
    )
    fig.update_layout(
        legend=dict(orientation="h", x=0, y=-0.15, xanchor="left", yanchor="top"),
        legend_title_text="",
    )
    return fig
```

```python
# kind: widget
# Fig. 5 for any economy, chosen from a menu
interact(
    twin_deficits_world,
    country=Dropdown(options=TWIN_COUNTRIES, value="U.S.",
                     description="economy", style=WIDE),
);
```

```python
# kind: website
# @title Website version: twin deficits in the G20 economies (menu)
# Step 1: the G20 economies
G20 = [
    "U.S.", "Argentina", "Australia", "Brazil", "Canada", "China", "France",
    "Germany", "India", "Indonesia", "Italy", "Japan", "Mexico", "Russia",
    "S. Korea", "Saudi Arabia", "South Africa", "Türkiye", "United Kingdom",
]
# Step 2: one picture of Fig. 5 per economy, chosen from a menu; Bolivia is the
# last choice, for Bolivian readers
menu_figure(twin_deficits_world, "country", G20 + ["Bolivia"], start="U.S.")
```

```python
# kind: model
# The correlation of the two deficits in six economies
twin_corr = {}
for country in ["U.S.", "Germany", "Japan", "Greece", "United Kingdom", "Australia"]:
    both = twin_world[twin_world.country == country].dropna(
        subset=["budget_deficit", "trade_deficit"]
    )
    twin_corr[country] = both.budget_deficit.corr(both.trade_deficit)
pd.Series(twin_corr).round(2)
```

```python
# kind: model
# Your turn: try it here

```

## Net foreign assets and foreign debt

### Fig. 6: Net international investment position of the United States

```python
# kind: model
# Step 1: three versions of the position, percent of GDP: the current data, the
# data of July 2023, and the 1976 position plus the sum of the later trade
# balances (accumulate, equation (5) with r-bar = 0)
niip = pd.DataFrame({
    "Current data": share_of_gdp(us.niip, us.gdp),
    "As published in July 2023 (the textbook)": share_of_gdp(
        us.niip_2023, us.gdp_2023
    ),
    "1976 position + sum of later trade balances": share_of_gdp(
        accumulate(us.niip[1976], us.net_exports.loc[1977:]), us.gdp
    ),
})

# Step 2: the check against the figure's data file: the largest gap, in points
check = pd.read_csv(DATA_URL + "fig19-6.csv").set_index("year")
print(
    "Largest difference from fig19-6.csv: "
    f"{(niip['Current data'] - check.niip_pct_gdp).abs().max():.4f} points"
)
niip.loc[[1980, 1988, 1989, 2008, 2019, 2021, 2022, 2025]].round(1)
```

```python
# kind: model
# Step 1: the long shape for the chart: one row per year and series
long = niip.reset_index().melt(
    id_vars="year",
    var_name="Series",
    value_name="Percent of GDP",
).dropna()
# Step 2: the current data, from 1976 on
current = niip["Current data"].dropna()
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, the three lines
# Step 1: one line per series; the title reports the first year as a net debtor
# and the latest net foreign debt
fig = px.line(
    long,
    x="year",
    y="Percent of GDP",
    color="Series",
    color_discrete_sequence=[BLUE, GRAY, TEAL],
    labels={"year": "Year"},
    title=(
        f"The U.S. turned net debtor in {current[current < 0].index.min()}; "
        f"its net foreign debt was {-current.iloc[-1]:.1f}% of GDP "
        f"in {current.index[-1]}"
    ),
)
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, the U.S. net international investment position
# Step 2: thick lines; the textbook's data dashed, the summed balances dotted
fig.update_traces(line_width=3)
fig.update_traces(
    selector=dict(name="As published in July 2023 (the textbook)"),
    line_dash="dash",
    line_width=2,
)
fig.update_traces(
    selector=dict(name="1976 position + sum of later trade balances"),
    line_dash="dot",
    line_width=2,
)
# Step 3: the zero line, and what its two sides mean
fig.add_hline(y=0, line_dash="dash", line_color=GRAY, line_width=1)
fig.add_annotation(
    x=2005,
    y=12,
    text="Above zero: U.S. owns more abroad",
    showarrow=False,
    font=dict(size=13),
)
fig.add_annotation(
    x=1985,
    y=-30,
    text="Below zero: foreigners own<br>more in the U.S.",    # <br>: a new line
    showarrow=False,
    font=dict(size=13),
)
# Step 4: the axes, and the legend in the bottom left corner, with a clear
# background so that Bolivia's line shows through it
fig.update_xaxes(range=[1970, 2030], tickvals=[1980, 1990, 2000, 2010, 2020, 2030])
fig.update_yaxes(range=[-85, 22], tickvals=[-80, -60, -40, -20, 0, 20])
fig.update_layout(
    legend=dict(
        x=0.01,
        y=0.02,
        xanchor="left",
        yanchor="bottom",
        title="",
        bgcolor="rgba(0,0,0,0)",
    )
)
# Step 5: Bolivia's position (External Wealth of Nations), hidden until clicked
# in the legend; its lows run off the chart. Its own legend ("legend2"), top left
add_bolivia_line(fig, "niip", "Bolivia")
fig.update_traces(legend="legend2", selector=dict(name="Bolivia"))
fig.update_layout(legend2=dict(x=0.01, y=0.99, bgcolor="rgba(0,0,0,0)"))
fig.show()
```

```python
# kind: model
# Step 1: the last year as a net creditor, and 2022 in both vintages
july_2023 = niip["As published in July 2023 (the textbook)"].dropna()
print(f"Last year as a net creditor: {current[current > 0].index.max()}")
print(
    f"2022: {current[2022]:.1f}% of GDP in current data, "
    f"{july_2023[2022]:.1f}% as published in July 2023"
)

# Step 2: the years with a debt above 60 percent of GDP, and the revision to
# 2021, in trillions of dollars (the data are in billions)
print(f"Years below -60% of GDP in current data: {list(current[current < -60].index)}")
print(
    "Revision to the 2021 position: "
    f"{(us.niip[2021] - us.niip_2023[2021]) / 1000:+.2f} trillion dollars"
)

# Step 3: the change in the position from 1976 to 2025, and the sum of the trade
# balances of 1977 to 2025
change, summed = us.niip[2025] - us.niip[1976], us.net_exports.loc[1977:2025].sum()
print(
    f"1976 to 2025: position {change / 1000:+.1f} trillion dollars; "
    f"sum of trade balances {summed / 1000:+.1f} trillion"
)
```

```python
# kind: model
# Step 1: load the net position of every economy, percent of GDP
niip_world = pd.read_csv(DATA_URL + "niip_world.csv")
ewn_us = niip_world[niip_world.country == "U.S."].set_index("year").niip
# Step 2: the U.S. position in three sources, side by side
pd.DataFrame({
    "BEA, current": current,
    "BEA, July 2023": july_2023,
    "External Wealth of Nations": ewn_us,
}).loc[[2010, 2019, 2020, 2021, 2022, 2023, 2024]].round(1)
```

```python
# kind: model
def niip_world_data(countries):
    """The data of Fig. 6 for any economies, and the latest position of each.

    The net international investment position: foreign assets minus foreign
    liabilities, percent of GDP (External Wealth of Nations).

    Arguments
        countries : the economies to show
    Returns
        rows   : the chosen economies' rows of `niip_world`
        latest : each economy's position in its latest year, percent of GDP
    """
    rows = niip_world[niip_world.country.isin(countries)]
    # each economy's last row: its latest year
    latest = rows.groupby("country").last().niip
    return rows, latest
```

```python
# kind: drawing
# @title Drawing code: Fig. 6 for any economies
def niip_world_chart(countries=("U.S.",)):
    """The net international investment position, percent of GDP, of any economies.

    Draws Fig. 6 (inspired by Fig. 19.6 in Jones) for any list of economies.

    Arguments
        countries : the economies to show
    Returns
        a Plotly figure
    """
    # Step 1: the data (niip_world_data)
    rows, latest = niip_world_data(countries)
    if len(rows) == 0:
        return go.Figure(layout=dict(title="Choose at least one economy"))

    # Step 2: the title names two economies, in whole percent (+ 0 turns -0
    # into 0), and counts the rest
    names = []
    for name in latest.index[:2]:
        names.append(f"{name} {round(latest[name]) + 0:+d}%")
    more = f" + {len(latest) - 2} more" if len(latest) > 2 else ""

    # Step 3: one line per economy, in its own color
    fig = px.line(
        rows,
        x="year",
        y="niip",
        color="country",
        hover_name="country",
        color_discrete_map=COLORS,
        labels={"year": "Year", "niip": "Percent of GDP"},
        title="Latest net foreign assets, % of GDP: " + ", ".join(names) + more,
    )
    fig.update_traces(line_width=3)
    fig.add_hline(y=0, line_dash="dash", line_color=GRAY, line_width=1)

    # Step 4: the axes: the textbook's range when the data fit in it
    fig.update_xaxes(range=[1965, 2027])         # 1970 sits away from the corner
    fig.update_yaxes(range=fit_range(rows.niip, [-100, 30]))
    fig.update_layout(legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 6 for any economies, chosen from a list
interact(
    niip_world_chart,
    countries=SelectMultiple(options=sorted(niip_world.country.unique()),
                             value=["U.S."], rows=8,
                             description="economies", style=WIDE),
);
```

```python
# kind: website
# @title Website version: the net investment position of every economy, by group
# Step 1: Fig. 6 with every economy
fig = niip_world_chart(tuple(niip_world.country.unique()))
# Step 2: a menu above the chart shows one group of economies at a time
group_menu(
    fig,
    country_groups(regions, ["U.S."]),
    "Textbook",
    "Net international investment position, percent of GDP: choose a group",
)
```

```python
# kind: model
# The positions in 2024: how many economies are net debtors, and a few of them
niip_2024 = niip_world[niip_world.year == 2024].set_index("country").niip
print(f"Net debtors in 2024: {(niip_2024 < 0).sum()} of {len(niip_2024)} economies")
niip_2024.loc[
    [
        "Norway", "Switzerland", "Japan", "Germany", "China",
        "United Kingdom", "Ireland", "U.S.", "Greece",
    ]
].round(1)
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
trade = pd.read_csv(DATA_URL + "wdi_trade.csv")
mexico = trade[trade.country == "Mexico"].set_index("year")
open_mexico = mexico.exports + mexico.imports
print(open_mexico.loc[[1993, 2024]].round(1).to_dict())
print(f"Growth factor: {open_mexico[2024] / open_mexico[1993]:.1f}")
print(f"Highest: {open_mexico.max():.1f}% of GDP in {open_mexico.idxmax()}")
for name in ["Canada", "U.S."]:
    one = trade[trade.country == name].set_index("year")
    print(name, (one.exports + one.imports).loc[[1993, 2024]].round(1).to_dict())
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
trade = pd.read_csv(DATA_URL + "wdi_trade.csv")
size = pd.read_csv(DATA_URL + "pwt_trade_world.csv")
open_2023 = trade[trade.year == 2023].copy()
open_2023["openness"] = open_2023.exports + open_2023.imports
size_2023 = size[size.year == 2023][["iso3", "cgdpo", "pop"]]
merged = open_2023.merge(size_2023, on="iso3").dropna(subset=["openness", "cgdpo", "pop"])
print(f"{len(merged)} economies")
log_open = np.log(merged.openness)
print(f"Correlation with log GDP: {log_open.corr(np.log(merged.cgdpo)):.2f}")
print(f"Correlation with log population: {log_open.corr(np.log(merged['pop'])):.2f}")
largest = merged.sort_values("pop", ascending=False).head(15)
print(f"Median openness: {largest.openness.median():.1f}% for the 15 most populous, {merged.openness.median():.1f}% for all")
print(largest[["country", "pop", "openness"]].round(1).to_string(index=False))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
deficits = pd.read_csv(DATA_URL + "twin_deficits_world.csv")
keep = deficits.country.isin(["Greece", "Portugal", "Spain"]) & deficits.year.isin([2007, 2013])
euro = deficits[keep].copy()
euro["private"] = euro.budget_deficit - euro.trade_deficit      # private saving minus investment
columns = ["country", "year", "budget_deficit", "trade_deficit", "private", "investment"]
print(euro[columns].sort_values(["country", "year"]).round(1).to_string(index=False))
```

### Modeling problems

```python
# kind: widget
def repayment_plan(deficit=5.0, years=3, r=0.0, repay_years=10):
    """Equations (5) and (6): trade deficits for some years, then equal surpluses that repay the debt (% of GDP)."""
    pv = 0.0
    for j in range(1, repay_years + 1):
        pv = pv + 1 / (1 + r / 100) ** j                       # present value of 1 a year (Appendix C.12)
    F, flows, assets = 0.0, [], []
    for t in range(1, years + repay_years + 1):
        nx = -deficit if t <= years else -assets[years - 1] / pv   # equation (6): the surpluses repay the debt
        F = (1 + r / 100) * F + nx                             # equation (5)
        flows.append(nx)
        assets.append(F)
    year = list(range(1, years + repay_years + 1))
    fig = go.Figure(go.Bar(x=year, y=flows, name="Trade balance, NX", marker_color=TEAL))
    fig.add_trace(go.Scatter(x=year, y=assets, mode="lines+markers", name="Net foreign assets, F",
                             line=dict(color=BLUE, width=3)))
    fig.update_layout(title=f"Surplus needed: {flows[-1]:.2f}% of GDP a year; peak debt {-assets[years - 1]:.1f}% of GDP",
                      xaxis=dict(title="Years after the storm", range=[0.3, 15.7]),
                      yaxis=dict(title="Percent of GDP", range=[-60, 12]),
                      legend=dict(x=0.99, y=0.03, xanchor="right", yanchor="bottom", bgcolor="rgba(255,255,255,0.8)"))
    return fig


interact(repayment_plan,
         deficit=FloatSlider(value=5.0, min=1.0, max=10.0, step=1.0, description="deficit, % of GDP", style=WIDE),
         years=IntSlider(value=3, min=1, max=5, step=1, description="years of deficits", style=WIDE),
         r=FloatSlider(value=0.0, min=0.0, max=6.0, step=0.5, description="interest rate r, %", style=WIDE),
         repay_years=fixed(10));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for rate in [0.0, 0.04, 0.01]:
    debt, pv = 0.0, 0.0
    for k in range(3):
        debt = (1 + rate) * debt + 5                     # equation (5), for the debt
    for j in range(1, 11):
        pv = pv + 1 / (1 + rate) ** j
    surplus = debt / pv                                  # equation (6)
    print(f"r = {rate:.0%}: debt {debt:.2f}% of GDP, surplus {surplus:.2f}% a year, {10 * surplus:.2f}% in total")
print(repayment_plan(5.0, 3, 4.0, 10).layout.title.text)
```

```python
# kind: widget
def debt_projection(nx=-3.0, g=4.0, r=0.0):
    """Equations (5) and (7): U.S. net foreign assets (% of GDP) if the trade balance stays at nx after 2025."""
    history = share_of_gdp(us.niip, us.gdp).dropna()                   # the BEA data of Fig. 6
    f_star = round(100 * debt_ratio_steady_state(nx / 100, g / 100, r / 100), 1) + 0.0    # equation (7)
    passed = "never above 100% of GDP" if f_star >= -100 else "above 100% of GDP only after 2125"
    ratio, path, years = history.iloc[-1] / 100, [], list(range(history.index[-1] + 1, 2126))
    for year in years:
        ratio = (1 + r / 100) / (1 + g / 100) * ratio + nx / 100       # equation (5) divided by GDP
        path.append(100 * ratio)
        if ratio < -1 and passed.endswith("2125"):
            passed = f"above 100% of GDP from {year}"
    low = -200 if min(path + [f_star]) > -190 else -700                 # a wider axis only for very large debts
    fig = go.Figure(go.Scatter(x=history.index, y=history, mode="lines", name="BEA data", line=dict(color=GRAY, width=3)))
    fig.add_trace(go.Scatter(x=years, y=path, mode="lines", name="Projection", line=dict(color=BLUE, width=3)))
    fig.add_trace(go.Scatter(x=[1900, 2200], y=[f_star, f_star], mode="lines", name="Long run, f*",
                             line=dict(color=TEAL, width=2, dash="dash")))
    fig.add_hline(y=-100, line_dash="dot", line_color=GRAY, line_width=1)
    fig.update_layout(title=f"Long run: f* = {f_star:.1f}% of GDP; net foreign debt {passed}",
                      xaxis=dict(title="Year", range=[1970, 2130]), yaxis=dict(title="Percent of GDP", range=[low, 20]),
                      legend=dict(x=0.01, y=0.02, xanchor="left", yanchor="bottom", bgcolor="rgba(255,255,255,0.8)"))
    return fig


interact(debt_projection,
         nx=FloatSlider(value=-3.0, min=-6.0, max=0.0, step=0.5, description="trade balance nx, % of GDP", style=WIDE),
         g=FloatSlider(value=4.0, min=3.0, max=7.0, step=0.5, description="nominal GDP growth g, %", style=WIDE),
         r=FloatSlider(value=0.0, min=0.0, max=2.0, step=0.5, description="return on the debt r, %", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
f_2025 = share_of_gdp(us.niip, us.gdp).dropna().iloc[-1] / 100
print(f"(a) f* = {100 * debt_ratio_steady_state(-0.03, 0.04):.1f}%; the balance that holds {100 * f_2025:.1f}% "
      f"is {100 * f_2025 * 0.04 / 1.04:.2f}% of GDP")
nx_max = -1.0 * (0.04 - 0.02) / (1 + 0.04)               # equation (7) solved for nx, with f* = -1
print(f"(b) largest deficit {-100 * nx_max:.2f}% of GDP; check: f* = "
      f"{100 * debt_ratio_steady_state(nx_max, 0.04, 0.02):.1f}%")
ratio, crossing = f_2025, 0
for year in range(2026, 2126):
    ratio = 1.02 / 1.03 * ratio - 0.03                     # equation (5) divided by GDP
    if ratio < -1 and crossing == 0:
        crossing = year
print(f"(c) f* = {100 * debt_ratio_steady_state(-0.03, 0.03, 0.02):.1f}%; the debt passes 100% of GDP in {crossing}")
```

```python
# kind: widget
def south_grows(L_s=400):
    """Equations (8) to (11): consumption per person with free trade, relative to autarky, for any size of the South."""
    closed = pd.DataFrame({"North": autarky(x_n, z_n, L_n), "South": autarky(x_s, z_s, L_s)})
    trade = free_trade(x_n, z_n, L_n, x_s, z_s, L_s)
    p = trade.loc["Price of a computer, p (apples)", "North"]
    labels, index, text = [], [], []
    for country in ["North", "South"]:
        for good in ["Apples", "Computers"]:
            amount = trade.loc[good + " per person", country]
            labels.append(f"{country}: {good.lower()}")
            index.append(100 * amount / closed.loc[good + " per person", country])
            text.append(f"{amount:.0f}" if good == "Apples" else f"{amount:.2f}")     # the amount per person
    fig = go.Figure(go.Bar(x=labels, y=[100, 100, 100, 100], name="Autarky", marker_color=GRAY))
    fig.add_trace(go.Bar(x=labels, y=index, name="Free trade", marker_color=GREEN, text=text, textposition="outside"))
    note = f"between the autarky prices {x_n / z_n:.0f} and {x_s / z_s:.0f}"             # condition (11)
    if p >= x_s / z_s:
        note = "the South's gain from trade is gone"
    fig.update_layout(title=f"L_s = {L_s}: a computer costs {p:.1f} apples, {note}", barmode="group",
                      yaxis=dict(title="Consumption per person, autarky = 100", range=[0, 600]),
                      legend=dict(x=0.99, y=0.98, xanchor="right", yanchor="top"))
    return fig


interact(south_grows, L_s=IntSlider(value=400, min=200, max=800, step=50, description="southern workers L_s", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for workers in [400, 600, 800]:
    world_trade = free_trade(x_n, z_n, L_n, x_s, z_s, workers)
    p = world_trade.loc["Price of a computer, p (apples)", "North"]
    north_apples = world_trade.loc["Apples per person", "North"]
    south_computers = world_trade.loc["Computers per person", "South"]
    print(f"L_s = {workers}: p = {p:.1f}, North apples {north_apples:.0f}, South computers {south_computers:.2f} "
          f"each and {workers * south_computers:.0f} in total")
print(f"Complete specialization for {L_n * x_n / x_s:.0f} < L_s < {L_n * z_n / z_s:.0f}")
```
