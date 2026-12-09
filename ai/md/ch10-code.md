# Code: 10. The Great Recession and the Covid-19 Pandemic: A First Look

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch10-the-great-recession-and-the-covid-19-pandemic-a-first-look.html

## Learning goals

## Model overview

### Measuring booms, busts and recoveries

### Balance sheets and leverage

### Bank runs and liquidity crises

### Interest rate spreads: a thermometer of fear

### Short-run output and the cost of a slump

### The components of GDP in a recession

### Lives lost and their value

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
# menus, buttons, lists and sliders for the interactive figures
from ipywidgets import interact, Dropdown, ToggleButtons, SelectMultiple, FloatSlider, IntSlider

# Step 2: one light blue/green look for every chart
BLUE, TEAL, GREEN, GRAY = "#16528c", "#008070", "#7fb23a", "#8a96a3"
# an extra color for the six-country comparison
ORANGE = "#e0a33b"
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
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch10/"
```

```python
# kind: folded
# @title Helper for the website versions (run this cell; you do not need to read it)
def slider_figure(make_figure, name, values, start, label=None):
    """Join precomputed versions of a figure with one slider (the website cannot run Python).

    Arguments
        make_figure : the function that draws the figure, e.g. housing_chart
        name        : the argument the slider moves, e.g. "bust"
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
    # Bolivia's line of each step (meta="BOL") waits in the legend until it is clicked
    bolivia = [trace.meta == "BOL" for trace in fig.data]
    for trace, bol in zip(fig.data, bolivia):
        if bol and trace.visible:
            trace.visible = "legendonly"
    # Step 3: one slider step per value: its curves, title, labels and shapes
    steps = []
    for i, f in enumerate(figures):
        layout = {"title": f.layout.title.to_plotly_json(),
                  "annotations": [a.to_plotly_json() for a in f.layout.annotations],
                  "shapes": [s.to_plotly_json() for s in f.layout.shapes]}
        visible = [o == i for o in owner]
        # the other steps' Bolivia lines stay off (False), this step's in the legend
        visible = ["legendonly" if v and b else v for v, b in zip(visible, bolivia)]
        steps.append(dict(method="update", label=str(values[i]), args=[{"visible": visible}, layout]))
    fig.update_layout(sliders=[dict(active=first, steps=steps, pad=dict(t=60),
                                    currentvalue=dict(prefix=(label or name) + " = "))])
    return fig


def hide_bolivia(fig):
    """Tag Bolivia's lines (meta="BOL") and hide them until clicked in the legend."""
    for trace in fig.data:
        # `.startswith("Bolivia")` is True for the names that begin with "Bolivia"
        if (trace.name or "").startswith("Bolivia"):
            trace.meta = "BOL"
            trace.visible = "legendonly"
    return fig
```

### The model as functions

```python
# kind: model
# `def` creates a function. Its inputs are the arguments in parentheses, and
# `return` gives back the result. The text in triple quotes describes the function.
def percent_change(new, old):
    """Percent change from an old value to a new one.

    Equation (1):  %change = 100 (X_t / X_s - 1)

    Arguments
        new : the value at the later date, X_t
        old : the value at the earlier date, X_s
    Returns
        the percent change from old to new
    """
    return 100 * (new / old - 1)


def peak_to_trough(series, start, end):
    """The highest point between start and end, the lowest point after it, and the fall in percent.

    Equation (1) from the peak to the trough:  fall = 100 (X_trough / X_peak - 1)

    Arguments
        series     : a pandas Series with dates as row labels
        start, end : the first and the last date of the search window
    Returns
        the peak date, the trough date and the percent change between them
    """
    # Step 1: for a Series with dates as row labels, `series[start:end]` keeps
    # the rows between the two dates
    window = series[start:end]
    # Step 2: `.idxmax()` gives the date of the largest value, `.idxmin()` the date
    # of the smallest
    peak = window.idxmax()                      # date of the highest value
    # date of the lowest value after the peak
    trough = window[peak:].idxmin()
    # Step 3: a function can return several results at once, separated by commas
    return peak, trough, percent_change(window[trough], window[peak])


def low_to_high(series, start, end):
    """The opposite measure: the highest point, the lowest point before it, and the rise.

    For a series that rises in a recession, such as the unemployment rate of Fig. 9

    Arguments
        series     : a pandas Series with dates as row labels
        start, end : the first and the last date of the search window
    Returns
        the low date, the high date and the rise, in the units of the series
    """
    window = series[start:end]
    high = window.idxmax()                      # date of the highest value
    low = window[:high].idxmin()                # date of the lowest value before it
    # the rise is a difference, not a percent change: percentage points for a rate
    return low, high, window[high] - window[low]
```

```python
# kind: model
def annual_growth(factor, years):
    """Average growth rate per year when a series is multiplied by `factor` in `years` years.

    Equation (2):  g = (X_T / X_0)^(1/T) - 1

    Arguments
        factor : how many times the series is multiplied, X_T / X_0
        years  : the number of years, T
    Returns
        the average growth rate per year, g (a decimal)
    """
    # `**` means "to the power of"
    return factor ** (1 / years) - 1


def rise_needed(fall):
    """Percent rise needed to undo a fall.

    Equation (3):  rise needed = 100 f / (1 - f)

    Arguments
        fall : the fraction lost from the peak, f (a decimal, e.g. 0.357)
    Returns
        the rise, in percent, that climbs back to the peak
    """
    # what is left after the fall, 1 - f, must grow by f / (1 - f) to get back to 1
    return 100 * fall / (1 - fall)
```

```python
# kind: model
def net_worth(assets, liabilities):
    """Equity, or net worth: what the owners keep after all debts are repaid.

    Equation (5):  E = A - D

    Arguments
        assets      : total assets, A
        liabilities : total liabilities, D
    Returns
        net worth, E
    """
    # assets minus what is owed to others
    return assets - liabilities


def leverage(liabilities, equity):
    """The leverage ratio: dollars borrowed per dollar of the owners' money.

    Equation (5):  l = D / E

    Arguments
        liabilities : total liabilities, D
        equity      : net worth, E
    Returns
        the leverage ratio, l (ell)
    """
    # liabilities per dollar of net worth
    return liabilities / equity
```

```python
# kind: model
def run_loss(withdrawals, cash, discount):
    """Loss from selling illiquid assets at a discount to pay withdrawals beyond the cash.

    Equation (9):  loss = delta (W - R) / (1 - delta), and 0 when W <= R

    Arguments
        withdrawals : the deposits withdrawn, W
        cash        : cash and reserves, R
        discount    : the fire-sale discount, delta (a decimal)
    Returns
        the loss from the fire sales
    """
    # `if` runs its indented line only when the condition is true. A `return`
    # inside it leaves the function early with that result: the cash covers the run.
    if withdrawals <= cash:
        return 0.0
    # sell (W - R) / (1 - delta) of assets to raise W - R in cash;
    # the loss is delta times that
    return discount * (withdrawals - cash) / (1 - discount)
```

```python
# kind: model
def gdp_loss(index):
    """Cumulative GDP loss, in percent of one year's GDP.

    Equation (12):  GDP loss = (1/4) sum over the quarters q of max(0, 100 - I_q)

    Arguments
        index : quarterly output as an index, 100 at the old level (an array or Series)
    Returns
        the cumulative loss, in percent of one year's GDP
    """
    # `np.maximum(a, 0)` replaces every negative number by 0, so quarters above the
    # old level count as no loss; dividing by 4 turns quarters into years
    return np.maximum(100 - index, 0).sum() / 4
```

### Checking the key results

```python
# kind: model
# Step 1: equation (2) for real house prices, 1996 to 2006 (Fig. 1).
# An f-string, f"... {value:.2f}", puts a value into the text; ":.2f" shows two
# decimals and ":+.1f" one decimal with its sign. `np.log` is the natural logarithm.
factor, years = 1.72, 10
g = annual_growth(factor, years)
print(f"Equation (2): g = {100 * g:.2f}% a year;  shortcut ln(factor) / T = {100 * np.log(factor) / years:.2f}%")
# compounding g for 10 years must give the factor back
print(f"Compounded for 10 years: (1 + g)^10 = {(1 + g) ** years:.4f}   (the factor was {factor})")

# Step 2: equation (3). A `for` loop repeats its indented lines once for each
# element of a list, here three falls.
for fall in [0.10, 0.357, 0.517]:
    rise = rise_needed(fall)
    back = 100 * (1 - fall) * (1 + rise / 100)   # start at 100, fall, then rise
    print(f"Fall {100 * fall:4.1f}%: rise needed {rise:5.1f}%;  100 -> {100 * (1 - fall):.1f} -> {back:.1f}")

# Step 3: prices 9% higher than 12 months earlier, as a log change and as a percent
# change; `np.exp` is the exponential function e^x, used by equation (4)
ratio = 1.09
log_change = 100 * np.log(ratio)
print(f"Log change {log_change:.3f}; percent change {100 * (ratio - 1):.3f}; equation (4) gives "
      f"{100 * (np.exp(log_change / 100) - 1):.3f}; approximation {log_change + log_change ** 2 / 200:.3f}")
```

```python
# kind: model
# Step 1: the bank of Table 10.3. `pd.Series({...})` builds a list of numbers with
# labels from a dictionary, a set of `key: value` pairs in curly braces.
assets = pd.Series({"Loans": 1000, "Investments": 900, "Cash and reserves": 100})
liabilities = pd.Series({"Deposits": 1000, "Short-term debt": 400, "Long-term debt": 400})
# Step 2: equation (5); `.sum()` adds up all the values
equity = net_worth(assets.sum(), liabilities.sum())
# Step 3: show them; in an f-string, "{x:,}" adds thousands separators and
# "{x:.0f}" rounds to 0 decimals
print(f"Total assets {assets.sum():,}, total liabilities {liabilities.sum():,}, net worth {equity:,}")
print(f"Leverage = {liabilities.sum():,} / {equity} = {leverage(liabilities.sum(), equity):.0f}")
print(f"Capital ratio = {100 * equity / assets.sum():.0f}% of assets; reserves = "
      f"{100 * assets['Cash and reserves'] / liabilities['Deposits']:.0f}% of deposits")
```

```python
# kind: model
# The investments rise from 900 to 1,000, or fall to 600; the liabilities stay
# the same, so net worth absorbs the whole change
for new_investments in [1000, 600]:
    new_equity = net_worth(assets.sum() - assets["Investments"] + new_investments, liabilities.sum())
    print(f"Investments {assets['Investments']} -> {new_investments}: return "
          f"{percent_change(new_investments, assets['Investments']):+.1f}%, net worth {equity} -> {new_equity}, "
          f"return to the owners {percent_change(new_equity, equity):+.1f}%")
```

```python
# kind: model
# A house of 500,000 dollars with a mortgage of 400,000: the owner's equity is 100,000
house, mortgage = 500_000, 400_000
for price_change in [10, -10, -20]:
    # the house price changes, the mortgage does not
    new_equity = net_worth(house * (1 + price_change / 100), mortgage)
    print(f"House price {price_change:+d}%: equity {house - mortgage:,} -> {new_equity:,.0f} "
          f"({percent_change(new_equity, house - mortgage):+.0f}%)")
```

```python
# kind: model
# Step 1: assets 1% higher; equation (6) predicts a (1 + l) % change in net worth
A, D = assets.sum(), liabilities.sum()
L = leverage(D, equity)
print(f"Assets +1%: net worth changes by {percent_change(net_worth(1.01 * A, D), equity):+.1f}%;  "
      f"equation (6): {(1 + L) * 1:+.1f}%")
# Step 2: equation (7), the fall f* = 1 / (1 + l) that wipes out net worth,
# for this bank and for a bank with a leverage of 35
for L_bank in [L, 35]:
    f_star = 1 / (1 + L_bank)
    # a bank of the same size with leverage L_bank
    E_bank = A / (1 + L_bank)
    left = net_worth((1 - f_star) * A, A - E_bank)
    print(f"Leverage {L_bank:.0f}: wipe-out fall {100 * f_star:.1f}%; net worth after that fall {left:.1f}")

# Step 3: equation (8), the sales that bring leverage back to l after a loss
x = 10                                           # a loss of 10 billion dollars
# the sales: the assets after the loss minus the target, (1 + l) times net worth
sales = (A - x) - (1 + L) * (equity - x)
new_A, new_D = A - x - sales, D - sales          # the cash from the sales repays debt
print(f"Loss {x}: sales needed {sales:.0f} (equation (8): {L * x:.0f}); "
      f"leverage after the sales {leverage(new_D, net_worth(new_A, new_D)):.1f}")
```

```python
# kind: model
# Step 1: the bank's cash R and deposits, and runs of growing size at a discount of 25%
R, deposits = assets["Cash and reserves"], liabilities["Deposits"]
for W in [100, 400, 700, 1000]:
    loss = run_loss(W, R, 0.25)
    print(f"Withdrawals {W:5,}: loss {loss:6.1f}, net worth left {equity - loss:7.1f}")

# Step 2: the two thresholds, the critical discount of a full run and the critical
# run at a discount of 25%; the loss at each must equal the net worth
d_star = equity / (equity + deposits - R)
W_star = R + equity * (1 - 0.25) / 0.25
print(f"Full run: critical discount {100 * d_star:.1f}%, loss {run_loss(deposits, R, d_star):.1f} = net worth {equity}")
print(f"Discount 25%: critical run {W_star:.0f} ({100 * W_star / deposits:.0f}% of deposits), "
      f"loss {run_loss(W_star, R, 0.25):.1f} = net worth {equity}")
```

```python
# kind: model
# A safe rate of 1% and two probabilities of default, p
i_safe = 0.01
for p in [0.003, 0.032]:
    i_loan = (1 + i_safe) / (1 - p) - 1          # from (1 - p)(1 + i) = 1 + i_safe
    print(f"Default probability {100 * p:.1f}%: loan rate {100 * i_loan:.2f}%, spread {100 * (i_loan - i_safe):.2f} "
          f"points; expected payoff {(1 - p) * (1 + i_loan):.4f} vs T-bill {1 + i_safe:.4f}")
```

```python
# kind: model
# Step 1: the made-up slump. `np.linspace(92, 100, 9)` gives 9 evenly spaced numbers
# from 92 to 100: 2019Q4 = 100, then 92 at the trough, back to 100 after 8 quarters.
path = np.linspace(92, 100, 9)
print(f"Straight-line slump: equation (12) gives {gdp_loss(path):.2f}; the triangle rule gives {0.5 * 8 * 2:.2f}")

# Step 2: short-run output of Fig. 8, in percent of potential. `parse_dates=[...]`
# turns text such as "2007-12-01" into real dates, and `.set_index("date")` makes
# the dates the row labels.
short_run = pd.read_csv(DATA_URL + "fig10-8.csv", parse_dates=["date"]).set_index("date").short_run_output
# Step 3: the loss of each slump; 100 + short-run output is output with potential = 100
for name, start, end in [("Great Recession", "2008-01-01", "2017-12-01"),
                         ("Covid-19", "2020-01-01", "2021-12-01")]:
    window = short_run[start:end]
    print(f"{name}: lowest short-run output {window.min():.1f}%; "
          f"loss against potential {gdp_loss(100 + window):.1f}% of a year's GDP")
```

```python
# kind: model
# Step 1: real GDP and its components, one row per quarter, and the sign of each
# component in equation (13): imports get the sign -1
components = pd.read_csv(DATA_URL + "us_quarterly.csv", parse_dates=["date"]).set_index("date")
SIGN = {"consumption": 1, "investment": 1, "government": 1, "exports": 1, "imports": -1}
for name, peak, trough in [("Great Recession", "2007-10-01", "2009-04-01"),
                           ("Covid-19", "2019-10-01", "2020-04-01")]:
    # Step 2: `.loc["2007-10-01"]` picks the row of one date: the peak and the trough
    before, after = components.loc[peak], components.loc[trough]
    print(f"{name}: GDP {percent_change(after.gdp, before.gdp):+.2f}%")
    # Step 3: `SIGN.items()` hands the loop each key and its value
    total = 0
    for part, sign in SIGN.items():
        share = 100 * before[part] / before.gdp
        change = percent_change(after[part], before[part])
        # equation (13): the share in GDP times the percent change, with its sign
        contribution = sign * share * change / 100
        total = total + contribution
        print(f"   {part:12} share {share:4.1f}%, change {change:+6.1f}%, contribution {contribution:+.2f} points")
    # the sum should be close to the change in GDP
    print(f"   sum of the contributions {total:+.2f} points")
```

```python
# kind: model
# Step 1: the value of a statistical life V, the years ahead T and the discount rate r
V, T, r = 10e6, 40, 0.03
# Step 2: v without discounting, V / T, and with discounting at r
v_simple = V / T
v_discounted = r * V / (1 - (1 + r) ** -T)
# Step 3: `range(1, T + 1)` counts 1, 2, ..., T; on each pass of the loop,
# `present_value = present_value + ...` adds one more year to the total
present_value = 0
for t in range(1, T + 1):
    present_value = present_value + v_discounted / (1 + r) ** t
print(f"Value of a year of life: {v_simple:,.0f} dollars without discounting, {v_discounted:,.0f} at 3%")
print(f"Present value of {T} years at {v_discounted:,.0f}: {present_value:,.0f} dollars")
```

### Drawing and data tools

```python
# kind: folded
# @title Data tool: shade the NBER recessions
# Step 1: the peak and the trough of every recession since 1953, in months and quarters
recessions = pd.read_csv(DATA_URL + "recessions.csv",
                         parse_dates=["peak", "trough", "peak_quarter", "trough_quarter"])


def shade_recessions(fig, start="2000-01-01"):
    """Shade every NBER recession that ends after `start` (Figs. 2, 3, 7, 8 and 9).

    Arguments
        fig   : the figure to shade
        start : the first date of the chart; earlier recessions are skipped
    Returns
        the same figure, with one shaded band per recession
    """
    # `zip(recessions.peak, recessions.trough)` hands the loop one (peak, trough)
    # pair at a time
    for peak, trough in zip(recessions.peak, recessions.trough):
        # the `if` skips the recessions that ended before the chart starts
        if trough >= pd.Timestamp(start):
            # `fig.add_vrect` shades the band between two dates
            fig.add_vrect(x0=peak, x1=trough, fillcolor=BLUE, opacity=0.15, line_width=0)
    return fig


# Step 2: show the last three recessions
recessions.tail(3)
```

```python
# kind: folded
# @title Data tool: the economies and their regions
# one row per economy, with its region
countries = pd.read_csv(DATA_URL + "countries.csv")
countries.head()
```

```python
# kind: folded
# @title Data tools: Bolivia's series, for the U.S. charts and beyond the U.S.
# Bolivia's series, one row per series and date. The multi-country files keep their
# own economies; the charts add Bolivia from this file, hidden until it is clicked
bolivia = pd.read_csv(DATA_URL + "bolivia.csv")


def bolivia_series(name):
    """One of Bolivia's series in bolivia.csv, with the dates as row labels.

    Arguments
        name : the series, e.g. "unemployment_q"
    Returns
        a Series of values, with the dates (a year becomes its 1 January) as labels
    """
    rows = bolivia[bolivia.series == name]
    return pd.Series(rows.value.values, index=pd.to_datetime(rows.date), name=name)


def add_bolivia(panel, name, column):
    """A long data table with Bolivia's rows added, for the "Beyond the U.S." charts.

    Arguments
        panel  : a long data table, one row per country and date (or year)
        name   : Bolivia's series in bolivia.csv, e.g. "unemployment_q"
        column : the column of the table for its values, e.g. "unemployment_rate"
    Returns
        the table with Bolivia's rows, sorted by country and date
    """
    series = bolivia_series(name)
    rows = pd.DataFrame({"iso3": "BOL", "country": "Bolivia", column: series.values})
    # a yearly table has a `year` column, the others a `date` column
    key = "year" if "year" in panel.columns else "date"
    rows[key] = series.index.year if key == "year" else series.index
    both = pd.concat([panel, rows], ignore_index=True)
    return both.sort_values(["country", key], ignore_index=True)


def add_bolivia_line(fig, series, label, scale=None):
    """Add one of Bolivia's series to a U.S. chart, hidden until clicked in the legend.

    Arguments
        fig    : the chart
        series : Bolivia's values, with the dates as labels (from bolivia_series)
        label  : the name in the legend, starting with "Bolivia"
        scale  : None for the chart's own y-axis, or the range [bottom, top] of a
                 hidden second y-axis, Bolivia's own scale (hover to read it)
    Returns
        the same figure
    """
    fig.add_scatter(
        x=series.index,
        y=series.values,
        mode="lines",
        line=dict(color=ORANGE, width=1.5),
        name=label,
        yaxis="y" if scale is None else "y2",
    )
    if scale is not None:
        fig.update_layout(yaxis2=dict(overlaying="y", visible=False, range=scale))
    return hide_bolivia(fig)


def legend_inside(fig, x, y, xanchor="left", yanchor="top"):
    """Put the legend inside the plot, with a transparent background.

    A chart with one line has no legend; Bolivia's line gives it one. Inside the
    plot, in a corner that the lines leave empty, the legend keeps the plot as
    wide as before.

    Arguments
        fig     : the chart
        x, y    : the legend's position, as shares of the plot's width and height
        xanchor : the side of the legend that sits at x, "left" or "right"
        yanchor : the side of the legend that sits at y, "top", "middle" or "bottom"
    Returns
        the same figure
    """
    fig.update_layout(
        legend=dict(
            x=x,
            y=y,
            xanchor=xanchor,
            yanchor=yanchor,
            bgcolor="rgba(0,0,0,0)",
        )
    )
    return fig
```

```python
# kind: folded
# @title Data tool: a fixed color for every country
# Step 1: a long list of colors, three Plotly palettes joined with `+`
PALETTE = px.colors.qualitative.Dark24 + px.colors.qualitative.Alphabet + px.colors.qualitative.Light24
# Step 2: `enumerate(...)` hands over each country name with its position i
# (0, 1, 2, ...).
# `i % len(PALETTE)` is the remainder of the division, so the positions cycle
# through the list of colors.
COUNTRY_COLORS = {}
for i, name in enumerate(countries.country):
    COUNTRY_COLORS[name] = PALETTE[i % len(PALETTE)]
# Step 3: `.update({...})` overwrites some entries of a dictionary: the textbook's
# economies get the chapter's colors
COUNTRY_COLORS.update({"United States": BLUE, "United Kingdom": GREEN, "Euro area": TEAL,
                       "S. Korea": "#5aa0d8", "Sweden": ORANGE, "Germany": "#0b4f47"})
```

```python
# kind: folded
# @title Data tools: the chosen countries, and a note on those without data
def pick(panel, names, column):
    """Rows of the chosen countries that have a value in `column`, and the chosen countries without data.

    Arguments
        panel  : a long data table, one row per country and date
        names  : the chosen countries
        column : the variable to plot
    Returns
        the rows of the chosen countries with a value, and the list of chosen countries without data
    """
    # Step 1: `panel.country.isin(names)` is True for the rows of the chosen countries,
    # and `panel[column].notna()` for the rows with a value; `&` requires both
    chosen = panel[panel.country.isin(names) & panel[column].notna()]
    # Step 2: the chosen countries that have no row left
    missing = []
    for name in names:
        if name not in set(chosen.country):
            missing.append(name)
    return chosen, missing


def no_data_note(missing):
    """A second, smaller title line that names the chosen countries without data.

    Arguments
        missing : the chosen countries without data (from pick)
    Returns
        the extra title line, or an empty text when every country has data
    """
    # `", ".join(missing)` glues the names into one text, separated by commas.
    # In a Plotly title, <br> starts a new line and <sup>...</sup> writes smaller text.
    if missing:
        return "<br><sup>No data: " + ", ".join(missing) + "</sup>"
    return ""
```

```python
# kind: folded
# @title Data tools: the largest fall and the largest rise among the chosen countries
def largest_fall(chosen, column, start, end):
    """Among the chosen countries, the largest peak-to-trough fall between start and end.

    Arguments
        chosen     : the rows of the chosen countries (from pick)
        column     : the variable, e.g. "real_house_price"
        start, end : the search window
    Returns
        (country, peak date, trough date, percent change), or None if no country has data
    """
    # `None` means "nothing found yet"
    worst = None
    # `chosen.groupby("country")` visits one country at a time, with `rows`
    # holding its rows
    for name, rows in chosen.groupby("country"):
        series = rows.set_index("date")[column]
        # only countries with at least two values in the window
        if len(series[start:end]) > 1:
            peak, trough, change = peak_to_trough(series, start, end)
            # keep this country if its fall is the largest so far
            if worst is None or change < worst[3]:
                worst = (name, peak, trough, change)
    # (country, peak date, trough date, percent change)
    return worst


def largest_rise(chosen, column, start, end):
    """Among the chosen countries, the largest rise from a low to a later high between start and end.

    Arguments
        chosen     : the rows of the chosen countries (from pick)
        column     : the variable, e.g. "policy_rate"
        start, end : the search window
    Returns
        (country, low date, high date, rise in points), or None if no country has data
    """
    # the same steps as largest_fall, with low_to_high
    most = None
    for name, rows in chosen.groupby("country"):
        series = rows.set_index("date")[column]
        if len(series[start:end]) > 1:
            low, high, rise = low_to_high(series, start, end)
            # keep this country if its rise is the largest so far
            if most is None or rise > most[3]:
                most = (name, low, high, rise)
    # (country, low date, high date, rise in points)
    return most
```

```python
# kind: folded
# @title Helper for the website versions with all countries (run this cell; you do not need to read it)
def all_countries(make_figure, names, shown):
    """Draw make_figure(names) for every country; show only `shown` and add a menu by region.

    Arguments
        make_figure : the function that draws the chart, e.g. house_world
        names       : every country with data
        shown       : the countries drawn at the start (the textbook's view)
    Returns
        one Plotly figure with every country, the others one click away in the legend
    """
    # Step 1: draw every country, with the title of the textbook's view
    fig = make_figure(tuple(names))
    fig.update_layout(title=make_figure(tuple(shown)).layout.title)
    # Step 2: the menu entries: the textbook's view, all countries, and one per region
    region = dict(zip(countries.country, countries.region))
    choices = [("Textbook's view", list(shown)), ("All countries", list(names))]
    for r in ["Americas", "Europe", "Asia and Pacific", "Africa and Middle East"]:
        choices.append((r, [n for n in names if region.get(n) == r]))
    # each entry draws its countries and puts the others in the legend only. A line is
    # matched by its country (`legendgroup`), which stays "Bolivia" when the legend
    # name says more, e.g. "Bolivia (interbank rate, proxy)"
    buttons = []
    for label, members in choices:
        visible = [True if (t.legendgroup or t.name) in members else "legendonly"
                   for t in fig.data]
        buttons.append(dict(label=label, method="restyle", args=[{"visible": visible}]))
    # Step 3: start with the textbook's view, and make the page lighter: the country
    # name once in the hover text instead of once per point, months without the day
    # and time, and values rounded to 2 decimals
    for trace in fig.data:
        trace.visible = True if trace.name in shown else "legendonly"
        trace.hovertemplate = trace.hovertemplate.replace("%{hovertext}", trace.name)
        trace.hovertext = None
        if trace.x is not None and len(trace.x) > 0 and hasattr(trace.x[0], "strftime"):
            trace.x = [d.strftime("%Y-%m") for d in pd.to_datetime(trace.x)]
        trace.y = np.round(np.asarray(trace.y, dtype=float), 2)
    # Step 4: the y-axis follows the visible countries, and the menu goes above the plot
    fig.update_yaxes(autorange=True, tickmode="auto")
    fig.update_layout(margin=dict(t=120), legend=dict(title_text="Click to add"),
                      updatemenus=[dict(type="dropdown", direction="down", x=0, y=1.02, xanchor="left",
                                        yanchor="bottom", buttons=buttons, showactive=True)])
    # Step 5: tag Bolivia's line (meta="BOL"); it waits in the legend
    return hide_bolivia(fig)
```

## The Great Recession of 2007–2009

### Fig. 1: A bursting bubble in U.S. housing prices?

```python
# kind: model
# Load the data of Fig. 1: one row per month, with the date and the real index
housing = pd.read_csv(DATA_URL + "fig10-1.csv", parse_dates=["date"])
# `set_index("date")` makes the dates the row labels, and `.real_home_price_index`
# then picks one column as a Series, so that house["2005-12-01"] is one month
house = housing.set_index("date").real_home_price_index
# `.tail()` shows the last five rows
housing.tail()
```

```python
# kind: model
# The search window of each boom and bust. `BUSTS` is a dictionary: each name (the
# key) gives a pair of dates (the value), and `BUSTS[bust]` looks one up.
BUSTS = {
    "1970s boom and bust": ("1977-01-01", "1985-12-01"),
    "1980s boom and bust": ("1986-01-01", "1997-12-01"),
    "2000s boom and bust": ("2000-01-01", "2015-12-01"),
    "2020s so far": ("2021-01-01", "2026-07-01"),
}
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, the shaded bust with its dots and label
def mark_bust(fig, peak, trough, change):
    """Shade one boom and bust of Fig. 1, and mark its peak and its trough.

    The shading runs from the peak to the trough; a label in the top left corner
    reports the dates and the percent change.

    Arguments
        fig    : the chart of Fig. 1
        peak   : the date of the peak
        trough : the date of the trough
        change : the percent change from the peak to the trough
    """
    # Step 1: shade the bust; `fig.add_trace(go.Scatter(...))` adds one more set of
    # points to the chart, here the two black dots for the peak and the trough
    fig.add_vrect(x0=peak, x1=trough, fillcolor=TEAL, opacity=0.15, line_width=0)
    fig.add_trace(
        go.Scatter(
            x=[peak, trough],
            y=[house[peak], house[trough]],
            mode="markers",
            marker=dict(color="black", size=11),
            showlegend=False,
            name="Peak and trough",
        )
    )
    # Step 2: the label. With xref="paper" and yref="paper", its position is a share
    # of the plot area (0 = left or bottom, 1 = right or top), not a date or a value.
    # In an f-string, {peak:%b %Y} prints a date as "Dec 2005", and {change:+.1f}
    # a number with its sign
    fig.add_annotation(
        x=0.02,
        y=0.97,
        xref="paper",
        yref="paper",
        xanchor="left",
        yanchor="top",
        showarrow=False,
        text=(
            f"Shaded: {peak:%b %Y} to {trough:%b %Y}<br>"
            f"real prices {change:+.1f}%"
        ),
        font=dict(size=13),
    )
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, real home prices with one boom and bust
def housing_chart(bust="2000s boom and bust"):
    """The real home price index on a ratio scale, with one boom and bust shaded.

    Draws Fig. 1 (inspired by Fig. 10.1 in Jones). The fall from the peak to the
    trough is equation (1), measured by peak_to_trough.

    Arguments
        bust : the name of the episode, a key of BUSTS
    Returns
        a Plotly figure
    """
    # Step 1: the episode's window, then its peak, trough and percent change;
    # `start, end = ...` unpacks the pair of dates into two variables
    start, end = BUSTS[bust]
    peak, trough, change = peak_to_trough(house, start, end)

    # Step 2: the index as a line; `log_y=True` gives a ratio (log) scale
    fig = px.line(
        housing,
        x="date",
        y="real_home_price_index",
        log_y=True,
        labels={
            "date": "Year",
            "real_home_price_index": "Real home prices (1953 = 100)",
        },
        title=(
            f"{bust}: real home prices fell {-change:.1f}% "
            f"from {peak:%b %Y} to {trough:%b %Y}"
        ),
    )
    fig.update_traces(line=dict(color=BLUE, width=3))

    # Step 3: the shaded bust, its dots and its label (mark_bust)
    mark_bust(fig, peak, trough, change)

    # Step 4: fixed axes. `update_xaxes` sets the dates shown; on a ratio axis,
    # Plotly wants the range as powers of ten, so we pass np.log10(...)
    fig.update_xaxes(range=["1952-01-01", "2027-06-01"])
    fig.update_yaxes(
        tickvals=[100, 120, 140, 160, 180, 200],
        range=[np.log10(84), np.log10(250)],
    )
    return fig
```

```python
# kind: widget
# Fig. 1 with a menu. `interact` calls housing_chart and shows the figure it
# returns; `bust=Dropdown(...)` turns the argument `bust` into a menu (`list(BUSTS)`
# gives the names in the dictionary), and the figure is drawn again each time you
# pick an episode. The `;` at the end only hides an extra line of text.
interact(
    housing_chart,
    bust=Dropdown(options=list(BUSTS), value="2000s boom and bust",
                  description="boom and bust", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 1 with a precomputed slider for the boom and bust
# one picture of Fig. 1 per episode; the slider shows one at a time
slider_figure(
    housing_chart,
    "bust",
    ["1970s boom and bust", "1980s boom and bust", "2000s boom and bust",
     "2020s so far"],
    start="2000s boom and bust",
    label="episode",
)
```

```python
# kind: model
# Step 1: the drawdown, the fall from the latest record, in percent;
# `house.cummax()` is the highest value reached so far
drawdown = 100 * (house / house.cummax() - 1)
print(
    f"Largest drawdown since 1953: {drawdown.min():.1f}% "
    f"in {drawdown.idxmin():%b %Y}"
)
# Step 2: the textbook's dates as quarterly averages, 2006Q2 and 2012Q1, and the
# percent change between them (equation 1)
mid_2006 = house["2006-04-01":"2006-06-01"].mean()
early_2012 = house["2012-01-01":"2012-03-01"].mean()
print(
    "2006Q2 to 2012Q1 (quarterly averages): "
    f"{percent_change(early_2012, mid_2006):.1f}%"
)
# Step 3: the factor from 1996 to 2006, and the growth rate per year (equation 2)
factor = house["2006"].mean() / house["1996"].mean()
print(
    f"1996 to 2006 (annual averages): prices x {factor:.2f}, "
    f"or {100 * (factor ** (1 / 10) - 1):.1f}% a year"
)
```

```python
# kind: model
# Load the BIS house prices: one row per country and quarter (a long table)
house_panel = pd.read_csv(DATA_URL + "house_prices_panel.csv", parse_dates=["date"])
house_panel.tail(3)
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, house prices in the chosen countries
def house_world(names=("United States",)):
    """BIS real house prices (2010 = 100, ratio scale) in the chosen countries.

    Draws Fig. 1 beyond the U.S. (inspired by Fig. 10.1 in Jones), with the largest
    bust of 2000-15 among the chosen countries in the title.

    Arguments
        names : the chosen countries (a tuple of names)
    Returns
        a Plotly figure
    """
    # Step 1: the rows of the chosen countries, and the countries without data
    chosen, missing = pick(house_panel, names, "real_house_price")
    # Step 2: `color="country"` draws one line per country, and
    # `color_discrete_map=COUNTRY_COLORS` gives each its fixed color
    fig = px.line(
        chosen,
        x="date",
        y="real_house_price",
        color="country",
        log_y=True,
        hover_name="country",
        color_discrete_map=COUNTRY_COLORS,
        labels={
            "date": "Year",
            "real_house_price": "Real house prices (2010 = 100)",
            "country": "Country",
        },
    )
    # Step 3: the title reports the largest bust of 2000-15 (largest_fall)
    worst = largest_fall(chosen, "real_house_price", "2000-01-01", "2015-12-31")
    title = "No data between 2000 and 2015"
    if worst is not None:
        name, peak, trough, change = worst
        # `peak.quarter` is the quarter of a date, 1 to 4
        title = (
            f"Largest 2000–15 bust: {name}, {change:.1f}% "
            f"({peak.year}Q{peak.quarter} to {trough.year}Q{trough.quarter})"
        )
    fig.update_layout(title=title + no_data_note(missing))
    return fig
```

```python
# kind: widget
# Fig. 1 beyond the U.S., with a list of countries. `SelectMultiple` is a list from
# which you can pick several entries: hold Ctrl (Cmd on a Mac) and click. It hands
# the function a tuple of names, such as ("United States", "Spain").
interact(
    house_world,
    names=SelectMultiple(options=sorted(house_panel.country.unique()),
                         value=("United States",), rows=8, description="countries"),
);
```

```python
# kind: website
# @title Website version: house prices in every country (click a country to add it)
# every country at once, with only the U.S. shown at the start (all_countries)
all_countries(house_world, sorted(house_panel.country.unique()), ["United States"])
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 2: The Fed funds rate

```python
# kind: model
# Load the data of Fig. 2: the effective Fed funds rate, one row per month
fed = pd.read_csv(DATA_URL + "fig10-2.csv", parse_dates=["date"])
# the same rate as a Series, with the months as row labels
fed_rate = fed.set_index("date").fed_funds
fed.head()
```

```python
# kind: model
# The four periods of the menu: a name, then the first and the last month
PERIODS = {
    "2000–2026": ("2000-01-01", "2026-09-01"),
    "2004–06 hikes": ("2003-06-01", "2007-06-01"),
    "2007–08 cuts": ("2007-06-01", "2009-06-01"),
    "2022–23 hikes": ("2021-06-01", "2024-06-01"),
}
# Where Bolivia's legend entry sits in each period (x, y, yanchor): a spot that
# neither line crosses, so the entry never covers Bolivia's line
BOLIVIA_LEGEND = {
    "2000–2026": (0.39, 0.99, "top"),
    "2004–06 hikes": (0.01, 0.99, "top"),
    "2007–08 cuts": (0.01, 0.99, "top"),
    "2022–23 hikes": (0.01, 0.375, "middle"),
}


def lowest_and_highest(period):
    """The months of the lowest and the highest Fed funds rate in one period (Fig. 2).

    Arguments
        period : the name of the period, a key of PERIODS
    Returns
        low  : the month of the lowest rate in the period
        high : the month of the highest rate in the period
    """
    # Step 1: with the months as row labels, fed_rate[start:end] keeps the period
    start, end = PERIODS[period]
    window = fed_rate[start:end]
    # Step 2: `.idxmin()` and `.idxmax()` give the months of the smallest and the
    # largest value
    return window.idxmin(), window.idxmax()
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, the Fed funds rate over one period
def fed_chart(period="2000–2026"):
    """The effective Fed funds rate, with the recessions shaded, over one period.

    Draws Fig. 2 (inspired by Fig. 10.2 in Jones), with the lowest and the highest
    rate of the period in the title.

    Arguments
        period : the name of the period, a key of PERIODS
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the title (lowest_and_highest), and the period's dates
    low, high = lowest_and_highest(period)
    start, end = PERIODS[period]

    # Step 2: `px.area` draws a line with the area below it filled in
    fig = px.area(
        fed,
        x="date",
        y="fed_funds",
        labels={"date": "Year", "fed_funds": "Percent"},
        title=(
            f"{period}: lowest {fed_rate[low]:.2f}% ({low:%b %Y}), "
            f"highest {fed_rate[high]:.2f}% ({high:%b %Y})"
        ),
    )
    fig.update_traces(
        line=dict(color=BLUE, width=3),
        fillcolor="rgba(138, 150, 163, 0.3)",     # a light gray area
    )
    # Step 3: the recessions, with shade_recessions from "Model in code"
    shade_recessions(fig)

    # Step 4: `fig.update_xaxes(range=[a, b])` sets the dates shown: the period,
    # with six months of room before it and three after it
    fig.update_xaxes(
        range=[
            pd.Timestamp(start) - pd.DateOffset(months=6),
            pd.Timestamp(end) + pd.DateOffset(months=3),
        ]
    )
    # no 0 label: it would crowd the first year
    fig.update_yaxes(range=[0, 8], tickvals=[1, 2, 3, 4, 5, 6, 7])
    # Step 5: Bolivia's overnight interbank rate, a proxy (its central bank sets no
    # policy rate), hidden until it is clicked in the legend. It shares the
    # chart's axis, so its peaks above 8 percent go off the chart
    add_bolivia_line(
        fig,
        bolivia_series("interbank_rate"),
        "Bolivia (interbank rate, proxy)",
    )
    # Step 6: its legend entry inside the plot, at the period's empty spot
    x, y, yanchor = BOLIVIA_LEGEND[period]
    return legend_inside(fig, x, y, yanchor=yanchor)
```

```python
# kind: widget
# Fig. 2 with a menu of the four periods
interact(
    fed_chart,
    period=Dropdown(options=list(PERIODS), value="2000–2026",
                    description="period", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 2 with buttons for the four periods
# Step 1: the whole chart, and one button per period. A button moves the x-axis
# to its period and changes the title ("relayout" changes only the layout)
fig = fed_chart()
buttons = []
for name in PERIODS:
    zoomed = fed_chart(name)
    buttons.append(
        dict(
            label=name,
            method="relayout",
            args=[
                {
                    "xaxis.range": list(zoomed.layout.xaxis.range),
                    "title.text": zoomed.layout.title.text,
                    "legend.x": zoomed.layout.legend.x,
                    "legend.y": zoomed.layout.legend.y,
                    "legend.yanchor": zoomed.layout.legend.yanchor,
                }
            ],
        )
    )
# Step 2: the row of buttons, in the top right corner
fig.update_layout(
    updatemenus=[
        dict(
            type="buttons",
            direction="right",
            x=0.99,
            y=0.98,
            xanchor="right",
            yanchor="top",
            buttons=buttons,
        )
    ]
)
fig
```

```python
# kind: model
# Step 1: the effective rate in the months of the textbook's target changes
for month in ["2004-05-01", "2004-07-01", "2006-05-01", "2006-07-01"]:
    print(f"{pd.Timestamp(month):%b %Y}: {fed_rate[month]:.2f}%")
# Step 2: the highest rate while the target stayed near zero
print(
    "Highest rate from Jan 2009 to Nov 2015: "
    f"{fed_rate['2009-01-01':'2015-11-01'].max():.2f}%"
)
# Step 3: the first rise, and the latest month; `.iloc[-1]` picks the last value
# by its position
print(
    f"Dec 2015: {fed_rate['2015-12-01']:.2f}%   "
    f"Latest ({fed_rate.index[-1]:%b %Y}): {fed_rate.iloc[-1]:.2f}%"
)
```

```python
# kind: model
# Load the BIS policy rates: one row per country and month
rates_panel = pd.read_csv(DATA_URL + "policy_rates_panel.csv", parse_dates=["date"])
# Bolivia has no policy rate: add its overnight interbank rate, a proxy (add_bolivia)
rates_panel = add_bolivia(rates_panel, "interbank_rate", "policy_rate")
rates_panel.tail(3)
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, policy rates in the chosen countries
def policy_world(names=("United States",)):
    """BIS central bank policy rates (end of month) in the chosen countries.

    Draws Fig. 2 beyond the U.S. (inspired by Fig. 10.2 in Jones), with the largest
    rate hike of 2021-24 among the chosen countries in the title.

    Arguments
        names : the chosen countries (a tuple of names)
    Returns
        a Plotly figure
    """
    # Step 1: the rows of the chosen countries, and the countries without data
    chosen, missing = pick(rates_panel, names, "policy_rate")
    # Step 2: one line per country. `line_shape="hv"` draws each line as steps
    # (horizontal, then vertical): a policy rate stays put until the bank moves it
    fig = px.line(
        chosen,
        x="date",
        y="policy_rate",
        color="country",
        hover_name="country",
        color_discrete_map=COUNTRY_COLORS,
        line_shape="hv",
        labels={
            "date": "Year",
            "policy_rate": "Policy rate (percent)",
            "country": "Country",
        },
    )
    # Step 3: the title reports the largest hike of 2021-24 (largest_rise)
    most = largest_rise(chosen, "policy_rate", "2021-01-01", "2024-12-31")
    title = "No data for 2021–24"
    if most is not None:
        name, low, high, rise = most
        title = (
            f"Largest 2021–24 hike: {name}, +{rise:.2f} points "
            f"({low:%b %Y} to {high:%b %Y})"
        )
    # Step 4: `fig.add_hline` draws a horizontal line, here a dashed line at zero
    fig.add_hline(y=0, line_dash="dash", line_color="black", line_width=1)
    fig.update_layout(title=title + no_data_note(missing))
    # Step 5: Bolivia's line is its interbank rate, a proxy for a policy rate
    fig.update_traces(
        name="Bolivia (interbank rate, proxy)",
        selector=dict(name="Bolivia"),
    )
    return fig
```

```python
# kind: widget
# Fig. 2 beyond the U.S., with a list of countries (Ctrl- or Cmd-click to pick several)
interact(
    policy_world,
    names=SelectMultiple(options=sorted(rates_panel.country.unique()),
                         value=("United States",), rows=8, description="countries"),
);
```

```python
# kind: website
# @title Website version: policy rates in every country (click a country to add it)
# every country at once, with only the U.S. shown at the start
all_countries(policy_world, sorted(rates_panel.country.unique()), ["United States"])
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 3: Liquidity and risk shocks from interest rate spreads

```python
# kind: model
# Load the data of Fig. 3: two spreads, one row per month
spreads = pd.read_csv(DATA_URL + "fig10-3.csv", parse_dates=["date"])
spread = spreads.set_index("date")
# the rows with a missing value: `spreads.isna()` is True where a value is NaN,
# and `.any(axis=1)` is True for a row with at least one of them
spreads[spreads.isna().any(axis=1)].head(3)
```

```python
# kind: model
# `rename(columns={...})` gives the columns readable names, which then appear in
# the legend
named = spreads.rename(
    columns={
        "ted_spread": "TED spread: LIBOR minus T-bill",
        "cp_tbill_spread": "Commercial paper minus T-bill",
    }
)
# the month of the highest TED spread
peak_date = spread.ted_spread.idxmax()
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, the TED spread and the commercial-paper spread
# Step 1: `px.line` with a list `y=[...]` draws one line per column; the title
# reports the peak of the TED spread
fig = px.line(
    named,
    x="date",
    y=["TED spread: LIBOR minus T-bill", "Commercial paper minus T-bill"],
    color_discrete_sequence=[BLUE, TEAL],
    labels={"date": "Year", "value": "Percentage points", "variable": "Spread"},
    title=(
        "Banks stopped trusting each other: the TED spread reached "
        f"{spread.ted_spread.max():.2f} points"
    ),
)
# Step 2: a thick line for the TED spread and a thin one for the other;
# `selector=dict(name=...)` changes only the line with that name
fig.update_traces(selector=dict(name="TED spread: LIBOR minus T-bill"), line_width=3)
fig.update_traces(selector=dict(name="Commercial paper minus T-bill"), line_width=1.5)
# Step 3: `fig.add_annotation` writes a label with an arrow that points at the
# peak; `ax` and `ay` set where the label sits, in pixels from that point
fig.add_annotation(
    x=peak_date,
    y=spread.ted_spread.max(),
    text=f"Lehman Brothers fails:<br>{peak_date:%B %Y}",
    showarrow=True,
    arrowhead=2,
    ax=90,
    ay=10,
    font=dict(size=13),
)
# Step 4: the recessions, fixed axes, and the legend in the top right corner
shade_recessions(fig)
fig.update_xaxes(range=["1999-07-01", "2026-12-01"])
fig.update_yaxes(range=[0, 3.6], tickvals=[0.5, 1, 1.5, 2, 2.5, 3, 3.5])
fig.update_layout(
    legend=dict(
        x=0.99,
        y=0.99,
        xanchor="right",
        yanchor="top",
        bgcolor="rgba(255,255,255,0.8)",          # white, a little see-through
    )
)
fig.show()
```

```python
# kind: model
# Step 1: the TED spread in the calm phase and in the first year of stress
ted = spread.ted_spread
calm, stress = ted["2002-01-01":"2007-07-01"], ted["2007-08-01":"2008-08-01"]
print(
    f"Jan 2002 - Jul 2007: average {calm.mean():.2f}, "
    f"range {calm.min():.2f} to {calm.max():.2f} points"
)
print(
    f"Aug 2007 - Aug 2008: average {stress.mean():.2f}, "
    f"range {stress.min():.2f} to {stress.max():.2f} points"
)
# Step 2: the peak, and how closely the two spreads move together (a correlation
# of 1 would mean exactly together)
print(f"Peak: {ted.max():.2f} points in {ted.idxmax():%b %Y}")
print(
    "Correlation of the two spreads, 2000-2022: "
    f"{spread.ted_spread.corr(spread.cp_tbill_spread):.2f}"
)
# Step 3: the commercial-paper spread after LIBOR ended
recent = spread.cp_tbill_spread["2022-02-01":]
print(
    "Commercial-paper spread since Feb 2022: "
    f"highest {recent.max():.2f} points ({recent.idxmax():%b %Y})"
)
```

```python
# kind: model
# Load the OECD money-market spreads: one row per country and month
spreads_panel = pd.read_csv(
    DATA_URL + "interbank_spreads_panel.csv", parse_dates=["date"]
)
spreads_panel.tail(3)
```

```python
# kind: model
def crisis_peak(names):
    """The largest interbank spread of 2007-09 among the chosen countries (Fig. 3).

    Arguments
        names : the chosen countries (a tuple of names)
    Returns
        chosen  : the rows of the chosen countries that have a spread
        missing : the chosen countries without data
        top     : the row with the largest spread in 2007-09 (None if no data)
    """
    # Step 1: the rows of the chosen countries (pick, from "Model in code")
    chosen, missing = pick(spreads_panel, names, "spread")
    # Step 2: the crisis years; `chosen.date.dt.year.between(2007, 2009)` is True
    # for the dates in the years 2007 to 2009
    crisis = chosen[chosen.date.dt.year.between(2007, 2009)]
    top = None
    if len(crisis) > 0:
        # `.idxmax()` is the row label of the largest spread, and `.loc[...]` picks
        # that whole row, so top.country and top.date say where and when
        top = crisis.loc[crisis.spread.idxmax()]
    return chosen, missing, top
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, interbank spreads in the chosen countries
def spread_world(names=("United States",)):
    """The 3-month interbank rate minus the overnight rate, in the chosen countries.

    Draws Fig. 3 beyond the U.S. (inspired by Fig. 10.3 in Jones), with the largest
    spread of 2007-09 in the title.

    Arguments
        names : the chosen countries (a tuple of names)
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (crisis_peak)
    chosen, missing, top = crisis_peak(names)
    # Step 2: one line per country, in its fixed color
    fig = px.line(
        chosen,
        x="date",
        y="spread",
        color="country",
        hover_name="country",
        color_discrete_map=COUNTRY_COLORS,
        labels={
            "date": "Year",
            "spread": "Spread (percentage points)",
            "country": "Country",
        },
    )
    # Step 3: the title reports the largest spread of 2007-09
    title = "No data for 2007–09"
    if top is not None:
        title = (
            f"Largest spread in 2007–09: {top.country}, {top.spread:.2f} points "
            f"({top.date:%b %Y})"
        )
    # Step 4: the U.S. recessions, shaded
    shade_recessions(fig)
    fig.update_layout(title=title + no_data_note(missing))
    return fig
```

```python
# kind: widget
# Fig. 3 beyond the U.S., with a list of countries (Ctrl- or Cmd-click to pick several)
interact(
    spread_world,
    names=SelectMultiple(options=sorted(spreads_panel.country.unique()),
                         value=("United States",), rows=8, description="countries"),
);
```

```python
# kind: website
# @title Website version: interbank spreads in every country (click to add one)
# every country at once, with only the U.S. shown at the start
all_countries(spread_world, sorted(spreads_panel.country.unique()), ["United States"])
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 4: The S&P 500 stock price index (real)

```python
# kind: model
# Load the data of Fig. 4: the real S&P 500, one row per month
stocks = pd.read_csv(DATA_URL + "fig10-4.csv", parse_dates=["date"])
sp500 = stocks.set_index("date").sp500_real
stocks.tail(3)
```

```python
# kind: model
# The search window of each crash: a name, then the first and the last month
CRASHES = {
    "Dot-com bust, 2000–03": ("1999-01-01", "2003-12-01"),
    "Financial crisis, 2007–09": ("2007-01-01", "2009-12-01"),
    # ends before prices pass the January peak
    "Covid-19, 2020": ("2020-01-01", "2020-06-01"),
    "Rate hikes, 2022": ("2021-06-01", "2022-12-01"),
}
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, the real S&P 500 with one crash
def stock_chart(crash="Financial crisis, 2007–09"):
    """The real S&P 500 on a ratio scale, with one crash shaded and measured.

    Draws Fig. 4 (inspired by Fig. 10.4 in Jones). The fall from the peak to the
    trough is equation (1), measured by peak_to_trough.

    Arguments
        crash : the name of the crash, a key of CRASHES
    Returns
        a Plotly figure
    """
    # Step 1: the crash's window, then its peak, trough and percent change
    start, end = CRASHES[crash]
    peak, trough, change = peak_to_trough(sp500, start, end)

    # Step 2: the index as a filled area, on a ratio scale
    fig = px.area(
        stocks,
        x="date",
        y="sp500_real",
        log_y=True,
        labels={"date": "Year", "sp500_real": "Real stock price index (ratio scale)"},
        title=(
            f"{crash}: real stock prices fell {-change:.1f}% "
            f"from {peak:%b %Y} to {trough:%b %Y}"
        ),
    )
    fig.update_traces(
        line=dict(color=BLUE, width=3),
        fillcolor="rgba(138, 150, 163, 0.3)",
    )

    # Step 3: shade the crash, and mark its peak and trough with black dots
    fig.add_vrect(x0=peak, x1=trough, fillcolor=BLUE, opacity=0.15, line_width=0)
    fig.add_trace(
        go.Scatter(
            x=[peak, trough],
            y=[sp500[peak], sp500[trough]],
            mode="markers",
            marker=dict(color="black", size=10),
            showlegend=False,
            name="Peak and trough",
        )
    )

    # Step 4: fixed axes; each tick of the ratio scale doubles the one below it
    fig.update_xaxes(range=["1989-07-01", "2027-06-01"])
    fig.update_yaxes(
        tickvals=[640, 1280, 2560, 5120, 10240],
        range=[np.log10(700), np.log10(9500)],
    )
    return fig
```

```python
# kind: widget
# Fig. 4 with a menu of the four crashes
interact(
    stock_chart,
    crash=Dropdown(options=list(CRASHES), value="Financial crisis, 2007–09",
                   description="crash", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 4 with a precomputed slider for the crash
# one picture of Fig. 4 per crash
slider_figure(
    stock_chart,
    "crash",
    ["Dot-com bust, 2000–03", "Financial crisis, 2007–09", "Covid-19, 2020",
     "Rate hikes, 2022"],
    start="Financial crisis, 2007–09",
    label="crash",
)
```

```python
# kind: model
# Step 1: the textbook's dates, Nov 2007 to Mar 2009 (equation 1)
print(
    "Nov 2007 to Mar 2009: "
    f"{percent_change(sp500['2009-03-01'], sp500['2007-11-01']):.1f}%"
)
# Step 2: the monthly peak and trough of the crash
peak, trough, change = peak_to_trough(sp500, "2007-01-01", "2009-12-01")
print(f"Monthly peak {peak:%b %Y} to trough {trough:%b %Y}: {change:.1f}%")
# Step 3: March 2009 against the lowest month of 1997-1999; {x:,.0f} rounds to a
# whole number with thousands separators
print(
    f"March 2009 level {sp500[trough]:,.0f}; "
    f"lowest month of 1997-1999 {sp500['1997':'1999'].min():,.0f}"
)
# Step 4: the first month after the trough above the old peak
after = sp500[trough:]
print(
    f"Back above the {peak:%b %Y} level in "
    f"{after[after > sp500[peak]].index[0]:%b %Y}"
)
# Step 5: the fall from the record of August 2000
print(
    "Fall from the Aug 2000 record to Mar 2009: "
    f"{percent_change(sp500[trough], sp500['2000-08-01']):.1f}%"
)
```

```python
# kind: model
# Load the OECD real share prices: one row per country and month
stocks_panel = pd.read_csv(DATA_URL + "share_prices_panel.csv", parse_dates=["date"])
stocks_panel.tail(3)
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, real stock prices in the chosen countries
def stocks_world(names=("United States",)):
    """Real share prices (2015 = 100, ratio scale) in the chosen countries.

    Draws Fig. 4 beyond the U.S. (inspired by Fig. 10.4 in Jones), with the largest
    crash of 2007-09 among the chosen countries in the title.

    Arguments
        names : the chosen countries (a tuple of names)
    Returns
        a Plotly figure
    """
    # Step 1: the rows of the chosen countries, and the countries without data
    chosen, missing = pick(stocks_panel, names, "real_share_price")
    # Step 2: one line per country, in its fixed color, on a ratio scale
    fig = px.line(
        chosen,
        x="date",
        y="real_share_price",
        color="country",
        log_y=True,
        hover_name="country",
        color_discrete_map=COUNTRY_COLORS,
        labels={
            "date": "Year",
            "real_share_price": "Real stock prices (2015 = 100)",
            "country": "Country",
        },
    )
    # Step 3: the title reports the largest crash of 2007-09 (largest_fall)
    worst = largest_fall(chosen, "real_share_price", "2007-01-01", "2009-12-31")
    title = "No data for 2007–09"
    if worst is not None:
        name, peak, trough, change = worst
        title = (
            f"Largest 2007–09 crash: {name}, {change:.1f}% "
            f"({peak:%b %Y} to {trough:%b %Y})"
        )
    fig.update_layout(title=title + no_data_note(missing))
    return fig
```

```python
# kind: widget
# Fig. 4 beyond the U.S., with a list of countries (Ctrl- or Cmd-click to pick several)
interact(
    stocks_world,
    names=SelectMultiple(options=sorted(stocks_panel.country.unique()),
                         value=("United States",), rows=8, description="countries"),
);
```

```python
# kind: website
# @title Website version: real stock prices in every country (click to add one)
# every country at once, with only the U.S. shown at the start
all_countries(stocks_world, sorted(stocks_panel.country.unique()), ["United States"])
```

```python
# kind: model
# Your turn: try it here

```

## The Covid-19 pandemic

### Fig. 5: International Covid-19 deaths and lost GDP

```python
# kind: model
# Load the data of Fig. 5: one row per country
covid = pd.read_csv(DATA_URL + "fig10-5.csv")
covid.head()
```

```python
# kind: model
def death_columns(date):
    """The two columns of Fig. 5 for one date, and their correlation.

    Arguments
        date : "March 2023" (the textbook's date) or "August 2026" (the latest)
    Returns
        x : the column of deaths per million to that date
        y : the column of the GDP loss (equation 12) to the matching quarter
        r : the correlation of the two across countries (from -1 to 1)
    """
    # Step 1: deaths to March 2023 go with the GDP loss to 2022Q3, as in the textbook
    if date == "March 2023":
        x, y = "deaths_pm_2023_03_22", "gdp_loss_2022q3"
    else:
        x, y = "deaths_pm_2026_08_30", "gdp_loss_2026q2"
    # Step 2: the correlation; close to 0 means no straight-line relation
    r = covid[x].corr(covid[y])
    return x, y, r
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, which countries get a label, and where
# Step 1: only these countries get a label (hover shows them all).
# `.isin([...])` is True for the rows whose value is in a list, and
# `.where(condition, "")` keeps the name where it is True and puts "" elsewhere
LABELED = [
    "United States", "Spain", "United Kingdom", "Iceland", "Portugal", "Mexico",
    "Italy", "India", "Saudi Arabia", "China", "Japan", "S. Korea", "Norway",
    "Ireland", "Brazil", "Sweden", "Bulgaria", "Hungary", "Slovenia", "Germany",
]
covid["label"] = covid.country.where(covid.country.isin(LABELED), "")
# Step 2: where each label goes. `.map(SIDES)` looks up each country in the
# dictionary SIDES, and `.fillna("middle right")` gives every other country the
# usual place: labels move only where they would be cut off at the edge or overlap
# a neighbor
SIDES = {
    "Bulgaria": "middle left",
    "Hungary": "middle left",
    "Norway": "top right",
    "Japan": "top right",
    "United States": "bottom left",
}
covid["side"] = covid.country.map(SIDES).fillna("middle right")
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, Covid-19 deaths and lost GDP
def covid_chart(date="March 2023"):
    """Covid-19 deaths per million and the GDP loss, one dot per country.

    Draws Fig. 5 (inspired by Fig. 10.5 in Jones), with the deaths counted to
    `date` and their correlation with the GDP loss in the title.

    Arguments
        date : "March 2023" (the textbook's date) or "August 2026" (the latest)
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (death_columns)
    x, y, r = death_columns(date)
    # Step 2: one dot per country, with the name from the `label` column
    fig = px.scatter(
        covid,
        x=x,
        y=y,
        text="label",
        hover_name="country",
        color_discrete_sequence=[TEAL],
        labels={
            x: "Covid-19 deaths per million people",
            y: "GDP loss (percent of a year's GDP)",
        },
        title=(
            f"Deaths to {date}: more deaths did not mean more lost GDP "
            f"(correlation {r:.2f})"
        ),
    )
    # Step 3: bigger dots, and each label on its own side (the `side` column)
    fig.update_traces(
        marker_size=10,
        textposition=covid.side,
        textfont=dict(size=11, color=TEAL),
    )
    # Step 4: fixed axes, the same for both dates
    fig.update_xaxes(range=[0, 6300], tickvals=[1000, 2000, 3000, 4000, 5000, 6000])
    fig.update_yaxes(range=[0, 19.5], tickvals=[0, 2, 4, 6, 8, 10, 12, 14, 16, 18])
    # Step 5: Bolivia as a ring, hidden until it is clicked in the legend. Its GDP
    # comes from INE; for August 2026 its loss stops in 2024Q4, INE's latest quarter
    k = 0 if date == "March 2023" else 1
    fig.add_scatter(
        x=[bolivia_series("covid_deaths_pm").iloc[k]],
        y=[bolivia_series("gdp_loss").iloc[k]],
        mode="markers",
        marker=dict(color=ORANGE, size=16, symbol="circle-open", line_width=3),
        name="Bolivia" if k == 0 else "Bolivia (GDP loss to 2024Q4)",
    )
    # Step 6: its legend entry inside the plot, in the empty top right corner
    legend_inside(fig, 0.99, 0.99, xanchor="right")
    return hide_bolivia(fig)
```

```python
# kind: widget
# Fig. 5 with two buttons: `ToggleButtons` shows the two dates as a row of buttons
interact(
    covid_chart,
    date=ToggleButtons(options=["March 2023", "August 2026"], value="March 2023",
                       description="deaths counted to"),
);
```

```python
# kind: website
# @title Website version: Fig. 5 with a precomputed slider for the date
# one picture of Fig. 5 per date of the death count
slider_figure(
    covid_chart,
    "date",
    ["March 2023", "August 2026"],
    start="March 2023",
    label="deaths counted to",
)
```

```python
# kind: model
# Step 1: `set_index("country")` labels the rows by country, so that `.loc[...]`
# can pick rows by name
deaths = covid.set_index("country")
# Step 2: two new columns, each computed row by row from another column: one out
# of every X people died, X = 1,000,000 / deaths per million, and how many times
# the U.S. death rate is each country's
deaths["one_in"] = 1e6 / deaths.deaths_pm_2023_03_22
deaths["us_times_more"] = (
    deaths.loc["United States", "deaths_pm_2023_03_22"] / deaths.deaths_pm_2023_03_22
)
# Step 3: eight countries and four columns, rounded to one decimal
deaths.loc[
    ["United States", "Brazil", "United Kingdom", "Spain", "Italy", "Norway", "Japan",
     "S. Korea"],
    ["deaths_pm_2023_03_22", "one_in", "us_times_more", "gdp_loss_2022q3"]
].round(1)
```

```python
# kind: model
# The textbook's numbers: a life worth 10 million dollars, 40 years left to live,
# and 3 years of life expectancy lost
value_of_life, years_left, years_lost = 10e6, 40, 3
# the value of one year of life, without discounting
per_year = value_of_life / years_left
print(f"Value of one year of life: {per_year:,.0f} dollars")
print(
    "Three years of life expectancy lost: "
    f"{years_lost * per_year:,.0f} dollars per person"
)
```

```python
# kind: model
# The change in each country's death count between the two dates: a true
# cumulative count can only rise, so we list the countries where it fell
covid["rise"] = covid.deaths_pm_2026_08_30 - covid.deaths_pm_2023_03_22
covid[covid.rise < 0][
    ["country", "deaths_pm_2023_03_22", "deaths_pm_2026_08_30", "rise"]
]
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 6: GDP in select OECD countries

```python
# kind: model
# Load the data of Fig. 6: real GDP of six countries, one column per country
oecd = pd.read_csv(DATA_URL + "fig10-6.csv", parse_dates=["date"])
oecd.head(3)
```

```python
# kind: model
# Step 1: a readable name for each column code
NAMES = {
    "gdp_index_usa": "U.S.",
    "gdp_index_kor": "S. Korea",
    "gdp_index_swe": "Sweden",
    "gdp_index_deu": "Germany",
    "gdp_index_gbr": "U.K.",
    "gdp_index_esp": "Spain",
}
# Step 2: `melt(id_vars="date", ...)` stacks the country columns into two columns,
# `country` (the old column name) and `index` (its value)
long = oecd.melt(id_vars="date", var_name="country", value_name="index")
# Step 3: `.map({...})` replaces each code by its readable name, using the dictionary
long["country"] = long.country.map(NAMES)
long.tail(3)
```

```python
# kind: model
# Load the OECD panel: real GDP of 49 economies (2019Q4 = 100), one row per quarter
gdp_panel = pd.read_csv(DATA_URL + "gdp_quarterly_panel.csv", parse_dates=["date"])
# Bolivia is not in the OECD's file: add INE's GDP from bolivia.csv (add_bolivia)
gdp_panel = add_bolivia(gdp_panel, "gdp_index_q", "gdp_index")
gdp_panel.tail(3)
```

```python
# kind: model
# The textbook's six countries, shown at the start
BOOK_SIX = (
    "Germany", "S. Korea", "Spain", "Sweden", "United Kingdom", "United States"
)


def lowest_2020(names):
    """The lowest GDP index of 2020 in each of the chosen countries (Fig. 6).

    Arguments
        names : the chosen countries (a tuple of names)
    Returns
        chosen  : the rows of the chosen countries that have a GDP index
        missing : the chosen countries without data
        lowest  : each country's lowest index in 2020, from the deepest fall to
                  the mildest
    """
    # Step 1: the rows of the chosen countries (pick, from "Model in code")
    chosen, missing = pick(gdp_panel, names, "gdp_index")
    # Step 2: `groupby("country").gdp_index.min()` gives each country's lowest
    # index, and `.sort_values()` sorts them from small to large
    lowest = (
        chosen[chosen.date.dt.year == 2020]
        .groupby("country")
        .gdp_index.min()
        .sort_values()
    )
    return chosen, missing, lowest
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, GDP in the chosen countries since 2019Q4
def gdp_chart(names=BOOK_SIX):
    """Real GDP (index, 2019Q4 = 100) in the chosen countries, from 2019Q4 to today.

    Draws Fig. 6 (inspired by Fig. 10.6 in Jones), with the deepest and the mildest
    fall of 2020 in the title.

    Arguments
        names : the chosen countries (a tuple of names)
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (lowest_2020)
    chosen, missing, lowest = lowest_2020(names)
    # Step 2: one thick line per country, in its fixed color
    fig = px.line(
        chosen,
        x="date",
        y="gdp_index",
        color="country",
        hover_name="country",
        color_discrete_map=COUNTRY_COLORS,
        labels={
            "date": "Quarter",
            "gdp_index": "Real GDP (index, 2019Q4 = 100)",
            "country": "Country",
        },
    )
    fig.update_traces(line_width=3)
    # Step 3: the title. `.index[0]` is the country with the deepest fall and
    # `.index[-1]` the one with the mildest; `.iloc[0]` is the first value
    title = "No data for 2020"
    if len(lowest) > 0:
        title = f"Lowest point in 2020: {lowest.index[0]} {lowest.iloc[0] - 100:.1f}%"
    if len(lowest) > 1:
        title = title + f", {lowest.index[-1]} only {lowest.iloc[-1] - 100:.1f}%"
    # Step 4: a dashed line at the 2019Q4 level, and a dotted vertical line where
    # the textbook's data end (`fig.add_vline` draws a vertical line)
    fig.add_hline(y=100, line_dash="dash", line_color="black", line_width=1)
    fig.add_vline(x="2022-10-01", line_dash="dot", line_color=GRAY)
    fig.add_annotation(
        x="2022-10-01",
        y=80,
        text="The textbook's data end here",
        showarrow=False,
        xshift=95,
        font=dict(size=12, color=GRAY),
    )
    # Step 5: fixed axes: the textbook's range, or a wider one for fast growers
    fig.update_xaxes(range=["2019-09-01", "2026-06-01"])
    if chosen.gdp_index.max() < 117:
        fig.update_yaxes(
            range=[75, 119],
            tickvals=[80, 85, 90, 95, 100, 105, 110, 115],
        )
    else:
        fig.update_yaxes(
            range=[75, 155],
            tickvals=[80, 90, 100, 110, 120, 130, 140, 150],
        )
    fig.update_layout(title=title + no_data_note(missing))
    return fig
```

```python
# kind: widget
# Fig. 6 with a list of countries (Ctrl- or Cmd-click to pick several)
interact(
    gdp_chart,
    names=SelectMultiple(options=sorted(gdp_panel.country.unique()), value=BOOK_SIX,
                         rows=8, description="countries"),
);
```

```python
# kind: website
# @title Website version: Fig. 6 with every country (click a country to add it)
# every country at once, with only the textbook's six shown at the start
all_countries(gdp_chart, sorted(gdp_panel.country.unique()), list(BOOK_SIX))
```

```python
# kind: model
# One row per country: the lowest index, the first quarter back at 100, the GDP
# loss of equation (12) and the latest index
wide = oecd.set_index("date")
rows = []
for code, name in NAMES.items():
    level = wide[code]
    # Step 1: `level[level >= 100]` keeps the quarters at or above the 2019 level,
    # and `.index[0]` is the first of them (from 2020Q3 on)
    after = level["2020-07-01":]
    back = after[after >= 100].index[0]
    # Step 2: the loss, 2020Q1 to 2022Q3; `(100 - level).clip(lower=0)` replaces
    # negative numbers by 0, so quarters above the 2019 level count as no loss
    loss = (100 - level["2020-01-01":"2022-07-01"]).clip(lower=0).sum() / 4
    rows.append([name, level.min(), back.strftime("%Y-%m"), loss, level.iloc[-1]])
# Step 3: `pd.DataFrame(rows, columns=[...])` turns the list of rows into a table
table = pd.DataFrame(
    rows,
    columns=[
        "Country",
        "Lowest index",
        "Back at 100",
        "GDP loss to 2022Q3",
        "Index 2026Q2",
    ],
)
table.round(1)
```

```python
# kind: model
# Your turn: try it here

```

## Macroeconomic outcomes since 2007

### Fig. 7: Nonfarm employment in the U.S. economy

```python
# kind: model
# Load the data of Fig. 7: nonfarm employment in millions, one row per month
jobs = pd.read_csv(DATA_URL + "fig10-7.csv", parse_dates=["date"])
emp = jobs.set_index("date").nonfarm_emp
# the peak and the trough of employment in each recession, and the percent change
gr_peak, gr_trough, gr_change = peak_to_trough(emp, "2007-01-01", "2011-12-01")
cv_peak, cv_trough, cv_change = peak_to_trough(emp, "2020-01-01", "2020-12-01")
```

```python
# kind: drawing
# @title Drawing code: Fig. 7, nonfarm employment
# Step 1: employment as a filled area; the title reports the jobs lost, peak
# minus trough, in each recession
fig = px.area(
    jobs,
    x="date",
    y="nonfarm_emp",
    labels={"date": "Year", "nonfarm_emp": "Millions of jobs"},
    title=(
        f"Jobs lost: {emp[gr_peak] - emp[gr_trough]:.1f} million in 2008–10, "
        f"{emp[cv_peak] - emp[cv_trough]:.1f} million in two months of 2020"
    ),
)
fig.update_traces(
    line=dict(color=BLUE, width=3),
    fillcolor="rgba(138, 150, 163, 0.3)",
)
# Step 2: the recessions, shaded
shade_recessions(fig)
# Step 3: fixed axes. `rangeslider_visible=True` adds a small copy of the chart
# below it: drag its handles to zoom in on a period (this works on the website too)
fig.update_xaxes(range=["1999-07-01", "2026-12-01"], rangeslider_visible=True)
fig.update_yaxes(range=[125, 162], tickvals=[130, 135, 140, 145, 150, 155, 160])
# Step 4: Bolivia's employed persons (INE's household survey), hidden until it is
# clicked in the legend, on its own scale: a hidden second y-axis (hover to read
# it). `.asfreq("MS")` adds the months without a survey, so the line has a gap
add_bolivia_line(
    fig,
    bolivia_series("employment_m").asfreq("MS"),
    "Bolivia (employed persons, millions, own scale)",
    scale=[2, 8],
)
# Step 5: its legend entry inside the plot, in the empty top left corner
legend_inside(fig, 0.01, 0.99)
fig.show()
```

```python
# kind: model
# One row per recession. The list holds two pairs of dates, and the loop visits
# one pair at a time
rows = []
for peak, trough in [(gr_peak, gr_trough), (cv_peak, cv_trough)]:
    after = emp[trough:]
    # the first month at or above the old peak
    back = after[after >= emp[peak]].index[0]
    # months between two dates: 12 x (difference in years) + (difference in months)
    months = 12 * (back.year - peak.year) + back.month - peak.month
    rows.append(
        [
            peak.strftime("%Y-%m"),
            trough.strftime("%Y-%m"),
            emp[peak] - emp[trough],
            percent_change(emp[trough], emp[peak]),
            back.strftime("%Y-%m"),
            months,
        ]
    )
# the table, rounded to two decimals
pd.DataFrame(
    rows,
    columns=["Peak", "Trough", "Jobs lost (millions)", "Change (%)", "Back at peak",
             "Months from peak"],
).round(2)
```

```python
# kind: model
# Step 1: load employment from the labour force surveys, one row per country and
# quarter
jobs_panel = pd.read_csv(DATA_URL + "employment_panel.csv", parse_dates=["date"])
# Bolivia is not in the OECD's file: add INE's survey from bolivia.csv (add_bolivia)
jobs_panel = add_bolivia(jobs_panel, "employment_q", "employment")
# Step 2: each country's employment in 2019Q4, with the country names as labels
base = jobs_panel[jobs_panel.date == "2019-10-01"].set_index("country").employment
# Step 3: the index. `jobs_panel.country.map(base)` looks up the 2019Q4 value for
# every row, so each quarter is compared with the same country's 2019Q4; a country
# with no 2019Q4 value gets NaN
jobs_panel["index_2019q4"] = 100 * jobs_panel.employment / jobs_panel.country.map(base)
jobs_panel.tail(3)
```

```python
# kind: drawing
# @title Drawing code: Fig. 7, employment in the chosen countries
def jobs_world(names=("United States",)):
    """Household-survey employment (2019Q4 = 100) in the chosen countries.

    Draws Fig. 7 beyond the U.S. (inspired by Fig. 10.7 in Jones), with the largest
    Covid-19 fall in employment among the chosen countries in the title.

    Arguments
        names : the chosen countries (a tuple of names)
    Returns
        a Plotly figure
    """
    # Step 1: the rows of the chosen countries, and the countries without data
    chosen, missing = pick(jobs_panel, names, "index_2019q4")
    # Step 2: one line per country, in its fixed color
    fig = px.line(
        chosen,
        x="date",
        y="index_2019q4",
        color="country",
        hover_name="country",
        color_discrete_map=COUNTRY_COLORS,
        labels={
            "date": "Year",
            "index_2019q4": "Employment (index, 2019Q4 = 100)",
            "country": "Country",
        },
    )
    # Step 3: the title reports the largest fall from 2019Q4 to 2020 (largest_fall)
    worst = largest_fall(chosen, "index_2019q4", "2019-10-01", "2020-12-31")
    title = "No data for 2019–20"
    if worst is not None:
        name, peak, trough, change = worst
        title = (
            f"Largest Covid-19 fall in employment: {name}, {change:.1f}% "
            f"({peak.year}Q{peak.quarter} to {trough.year}Q{trough.quarter})"
        )
    # Step 4: a dashed line at the 2019Q4 level
    fig.add_hline(y=100, line_dash="dash", line_color="black", line_width=1)
    fig.update_layout(title=title + no_data_note(missing))
    return fig
```

```python
# kind: widget
# Fig. 7 beyond the U.S., with a list of countries (Ctrl- or Cmd-click to pick several)
interact(
    jobs_world,
    names=SelectMultiple(options=sorted(jobs_panel.country.unique()),
                         value=("United States",), rows=8, description="countries"),
);
```

```python
# kind: website
# @title Website version: employment in every country (click a country to add it)
# every country at once, with only the U.S. shown at the start
all_countries(jobs_world, sorted(jobs_panel.country.unique()), ["United States"])
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 8: U.S. short-run output, Ỹ

```python
# kind: model
# Load the data of Fig. 8: short-run output in two vintages, one row per quarter
gap = pd.read_csv(DATA_URL + "fig10-8.csv", parse_dates=["date"])
srun = gap.set_index("date")
gap.tail(3)
```

```python
# kind: model
# `rename(columns={...})` gives the two vintages readable names for the legend
named = gap.rename(
    columns={
        "short_run_output": "Data as of 2026",
        "short_run_output_vintage2023": "Data as published in 2023",
    }
)
```

```python
# kind: drawing
# @title Drawing code: Fig. 8, short-run output in two data vintages
# Step 1: one line per vintage
fig = px.line(
    named,
    x="date",
    y=["Data as of 2026", "Data as published in 2023"],
    color_discrete_sequence=[BLUE, GRAY],
    labels={
        "date": "Year",
        "value": "Short-run output, Ỹ (percent)",
        "variable": "Data vintage",
    },
    title="Below potential for years after 2009, for about a year after 2020",
)
# Step 2: today's data thick, the 2023 vintage dashed
fig.update_traces(selector=dict(name="Data as of 2026"), line_width=3)
fig.update_traces(
    selector=dict(name="Data as published in 2023"),
    line_dash="dash",
    line_width=2,
)
# Step 3: a dashed line at zero, where output equals potential, and the recessions
fig.add_hline(y=0, line_dash="dash", line_color="black", line_width=1)
shade_recessions(fig)
# Step 4: fixed axes, and the legend in the bottom left corner
fig.update_xaxes(range=["1999-07-01", "2026-12-01"])
fig.update_yaxes(range=[-12, 4.5], tickvals=[-10, -8, -6, -4, -2, 0, 2, 4])
# Step 5: Bolivia's output gap, estimated by the book from INE's GDP, hidden until
# it is clicked in the legend (its fall of 2020 goes below the chart)
add_bolivia_line(fig, bolivia_series("output_gap_q"), "Bolivia (estimated by the book)")
fig.update_layout(
    legend=dict(
        x=0.01,
        y=0.02,
        xanchor="left",
        yanchor="bottom",
        bgcolor="rgba(255,255,255,0.8)",          # white, a little see-through
    )
)
fig.show()
```

```python
# kind: model
# For each vintage: the depth of the two slumps, the mean of the 2010s, and the
# first quarter above zero after each slump
for column in ["short_run_output", "short_run_output_vintage2023"]:
    y = srun[column]
    after_2009, after_2020 = y["2009-07-01":], y["2020-07-01":]
    print(f"{column}:")
    print(
        f"  lowest 2008-09: {y['2008':'2009'].min():.2f}%   "
        f"lowest 2020: {y['2020'].min():.2f}%"
    )
    print(f"  mean 2010-2019: {y['2010':'2019'].mean():.2f}%")
    # `series[series > 0]` keeps the quarters with positive short-run output, and
    # `.index[0]` gives the first one
    print(
        "  first quarter above zero after 2009: "
        f"{after_2009[after_2009 > 0].index[0]:%Y-%m}; "
        f"after 2020: {after_2020[after_2020 > 0].index[0]:%Y-%m}"
    )
```

```python
# kind: model
# Load the OECD output gaps: one row per country and year, 1990 to 2027
gaps_panel = pd.read_csv(DATA_URL + "output_gap_panel.csv")
# Bolivia is not in the OECD's file: add the book's estimate (add_bolivia)
gaps_panel = add_bolivia(gaps_panel, "output_gap", "output_gap")
gaps_panel.tail(3)
```

```python
# kind: model
# Step 1: the OECD's U.S. gap by year, and the yearly average of the CBO-based
# short-run output of Fig. 8 (`groupby(srun.index.year)` groups the quarters by year)
us_oecd = (
    gaps_panel[gaps_panel.country == "United States"].set_index("year").output_gap
)
us_cbo = srun.short_run_output.groupby(srun.index.year).mean()
# Step 2: the two side by side, in six years; `pd.DataFrame({...})` makes a table
# with one column per entry of the dictionary
pd.DataFrame({"OECD": us_oecd, "CBO-based": us_cbo}).loc[
    [2009, 2010, 2019, 2020, 2022, 2025]
].round(2)
```

```python
# kind: model
def deepest_gap(names):
    """The deepest output gap since 2007 among the chosen countries (Fig. 8).

    Arguments
        names : the chosen countries (a tuple of names)
    Returns
        chosen  : the rows of the chosen countries that have an output gap
        missing : the chosen countries without data
        low     : the row with the most negative gap since 2007 (None if no data)
    """
    # Step 1: the rows of the chosen countries (pick, from "Model in code")
    chosen, missing = pick(gaps_panel, names, "output_gap")
    # Step 2: the row with the lowest gap since 2007
    since_2007 = chosen[chosen.year >= 2007]
    low = None
    if len(since_2007) > 0:
        low = since_2007.loc[since_2007.output_gap.idxmin()]
    return chosen, missing, low
```

```python
# kind: drawing
# @title Drawing code: Fig. 8, output gaps in the chosen countries
def gap_world(names=("United States",)):
    """OECD output gaps (percent of potential output) in the chosen countries.

    Draws Fig. 8 beyond the U.S. (inspired by Fig. 10.8 in Jones), with the deepest
    gap since 2007 in the title and the OECD's projections shaded.

    Arguments
        names : the chosen countries (a tuple of names)
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (deepest_gap)
    chosen, missing, low = deepest_gap(names)
    # Step 2: `x="year"` with `markers=True` draws one dot per year, joined by lines
    fig = px.line(
        chosen,
        x="year",
        y="output_gap",
        color="country",
        hover_name="country",
        markers=True,
        color_discrete_map=COUNTRY_COLORS,
        labels={
            "year": "Year",
            "output_gap": "Output gap, Ỹ (percent)",
            "country": "Country",
        },
    )
    # Step 3: the title reports the deepest gap since 2007
    title = "No data since 2007"
    if low is not None:
        title = (
            f"Deepest output gap since 2007: {low.country}, "
            f"{low.output_gap:.1f}% in {low.year}"
        )
    # Step 4: a dashed line at zero, and a gray band over the projection years, from
    # 2025.5 to 2027.5, so that it covers the dots of 2026 and 2027
    fig.add_hline(y=0, line_dash="dash", line_color="black", line_width=1)
    fig.add_vrect(x0=2025.5, x1=2027.5, fillcolor=GRAY, opacity=0.2, line_width=0)
    fig.add_annotation(
        x=2026.5,
        y=1,
        yref="paper",
        yanchor="top",
        text="OECD<br>projections",
        showarrow=False,
        font=dict(size=12, color=GRAY),
    )
    fig.update_layout(title=title + no_data_note(missing))
    return fig
```

```python
# kind: widget
# Fig. 8 beyond the U.S., with a list of countries (Ctrl- or Cmd-click to pick several)
interact(
    gap_world,
    names=SelectMultiple(options=sorted(gaps_panel.country.unique()),
                         value=("United States",), rows=8, description="countries"),
);
```

```python
# kind: website
# @title Website version: output gaps in every OECD country (click to add one)
# every country at once, with only the U.S. shown at the start
all_countries(gap_world, sorted(gaps_panel.country.unique()), ["United States"])
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 9: The U.S. unemployment rate

```python
# kind: model
# Load the data of Fig. 9: the unemployment rate, one row per month
unemployment = pd.read_csv(DATA_URL + "fig10-9.csv", parse_dates=["date"])
unemp = unemployment.set_index("date").unemp_rate
# `unemployment.date.between(a, b)` is True for the dates from a to b: here the
# months from August to December 2025
unemployment[unemployment.date.between("2025-08-01", "2025-12-01")]
```

```python
# kind: model
# The search window of each recession: a name, then the first and the last month
RISES = {
    "2001 recession": ("2000-01-01", "2003-12-01"),
    "Great Recession": ("2007-01-01", "2010-12-01"),
    "Covid-19 recession": ("2019-01-01", "2020-12-01"),
}
```

```python
# kind: drawing
# @title Drawing code: Fig. 9, the unemployment rate with the rise in one recession
def unemployment_chart(recession="Great Recession"):
    """The U.S. unemployment rate, with the rise in one recession marked.

    Draws Fig. 9 (inspired by Fig. 10.9 in Jones). The rise from the low to the high
    is measured by low_to_high, in percentage points.

    Arguments
        recession : the name of the recession, a key of RISES
    Returns
        a Plotly figure
    """
    # Step 1: the recession's window, then the low, the high and the rise
    start, end = RISES[recession]
    low, high, rise = low_to_high(unemp, start, end)

    # Step 2: the rate as a filled area, with the recessions shaded
    fig = px.area(
        unemployment,
        x="date",
        y="unemp_rate",
        labels={"date": "Year", "unemp_rate": "Percent"},
        title=(
            f"{recession}: unemployment rose from {unemp[low]:.1f}% ({low:%b %Y}) "
            f"to {unemp[high]:.1f}% ({high:%b %Y})"
        ),
    )
    fig.update_traces(
        line=dict(color=BLUE, width=3),
        fillcolor="rgba(138, 150, 163, 0.3)",
    )
    shade_recessions(fig)

    # Step 3: black dots at the low and the high, and the rise next to the high
    fig.add_trace(
        go.Scatter(
            x=[low, high],
            y=[unemp[low], unemp[high]],
            mode="markers",
            showlegend=False,
            marker=dict(color="black", size=10),
            name="Low and high",
        )
    )
    fig.add_annotation(
        x=high,
        y=unemp[high],
        text=f"+{rise:.1f} points",
        showarrow=True,
        arrowhead=2,
        ax=60,
        ay=-10,
        font=dict(size=13),
    )

    # Step 4: fixed axes
    fig.update_xaxes(range=["1999-07-01", "2026-12-01"])
    fig.update_yaxes(range=[3, 16], tickvals=[4, 6, 8, 10, 12, 14, 16])
    # Step 5: Bolivia's unemployment rate (INE's survey), quarterly, hidden until it is
    # clicked in the legend
    rate = bolivia_series("unemployment_q")
    add_bolivia_line(fig, rate, "Bolivia (unemployment, INE survey)")
    # Step 6: its legend entry inside the plot, in the empty top left corner
    return legend_inside(fig, 0.01, 0.99)
```

```python
# kind: widget
# Fig. 9 with a menu of the three recessions
interact(
    unemployment_chart,
    recession=Dropdown(options=list(RISES), value="Great Recession",
                       description="recession", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 9 with a precomputed slider for the recession
# one picture of Fig. 9 per recession
slider_figure(
    unemployment_chart,
    "recession",
    ["2001 recession", "Great Recession", "Covid-19 recession"],
    start="Great Recession",
    label="recession",
)
```

```python
# kind: model
# Load the quarterly U.S. data of Table 10.1, with the quarters as row labels
quarterly = pd.read_csv(
    DATA_URL + "us_quarterly.csv", parse_dates=["date"]
).set_index("date")
quarterly.head(3)
```

```python
# kind: model
# One column of changes per recession, from the NBER peak quarter to the trough;
# `zip(...)` hands the loop one (peak, trough) pair at a time
changes = {}
for peak, trough in zip(recessions.peak_quarter, recessions.trough_quarter):
    # `quarterly.loc[peak]` is a whole row, so percent_change (equation 1) works
    # on all the columns at once
    before, after = quarterly.loc[peak], quarterly.loc[trough]
    change = percent_change(after, before)
    # the unemployment rate changes in points, not percent
    change["unemployment"] = after.unemployment - before.unemployment
    # store this recession's changes under the year of its peak
    changes[peak.year] = change
# `pd.DataFrame(changes)` makes one column per recession
changes = pd.DataFrame(changes)
changes.round(1)
```

```python
# kind: model
# Step 1: the rows of the table, with readable names
ROWS = {
    "gdp": "GDP",
    "employment": "Nonfarm employment",
    "unemployment": "Unemployment rate (points)",
    "consumption": "Consumption",
    "investment": "Investment",
    "government": "Government purchases",
    "exports": "Exports",
    "imports": "Imports",
}
# Step 2: our table. `changes.iloc[:, :9]` keeps all rows and the first nine
# columns (1953 to 2001), and `.mean(axis=1)` averages across each row
table = pd.DataFrame(
    {
        "Previous (average)": changes.iloc[:, :9].mean(axis=1),
        "Great Recession": changes[2007],
        "Covid-19": changes[2019],
    }
)
table = table.loc[list(ROWS)].rename(index=ROWS)
```

```python
# kind: model
# Step 1: the textbook's Table 10.1
book = pd.DataFrame(
    {
        "Previous, textbook": [-1.7, -2.5, 2.5, 0.4, -14.4, 1.2, -1.5, -4.2],
        "Great Recession, textbook": [-4.7, -6.3, 4.5, -3.4, -34.0, 5.5, -10.3, -18.7],
        "Covid-19, textbook": [-9.6, -11.9, 9.4, -10.6, -16.5, 2.6, -24.1, -20.2],
    },
    index=table.index,
)
# Step 2: `pd.concat([a, b], axis=1)` puts two tables side by side
pd.concat([table.round(1), book], axis=1)
```

```python
# kind: model
# Step 1: the rise in unemployment in the Great Recession (low_to_high)
gr_low, gr_high, gr_rise = low_to_high(unemp, "2007-01-01", "2010-12-01")
# Step 2: our U.S. numbers next to the average crisis; `[2]` picks the third
# result of peak_to_trough, the percent change
crises = pd.DataFrame(
    {
        "U.S. 2007-09": [
            peak_to_trough(house, "2000-01-01", "2015-12-01")[2],
            peak_to_trough(sp500, "2007-01-01", "2009-12-01")[2],
            gr_rise,
            table.loc["GDP", "Great Recession"],
        ],
        "Average crisis (Table 10.2)": [-35, -56, 7, -9.3],
    },
    index=[
        "Real house prices (%)",
        "Real stock prices (%)",
        "Unemployment (points)",
        "Real GDP (%)",
    ],
)
crises.round(1)
```

```python
# kind: model
# Load the OECD unemployment rates: one row per country and month
unemp_panel = pd.read_csv(DATA_URL + "unemployment_panel.csv", parse_dates=["date"])
# Bolivia is not in the OECD's file: add INE's survey rate (add_bolivia)
unemp_panel = add_bolivia(unemp_panel, "unemployment_q", "unemployment_rate")
unemp_panel.tail(3)
```

```python
# kind: model
def highest_unemployment(names):
    """The highest unemployment rate among the chosen countries (Fig. 9).

    Arguments
        names : the chosen countries (a tuple of names)
    Returns
        chosen  : the rows of the chosen countries that have a rate
        missing : the chosen countries without data
        top     : the row with the highest rate (None if no data)
    """
    # Step 1: the rows of the chosen countries (pick, from "Model in code")
    chosen, missing = pick(unemp_panel, names, "unemployment_rate")
    # Step 2: the row with the highest rate
    top = None
    if len(chosen) > 0:
        top = chosen.loc[chosen.unemployment_rate.idxmax()]
    return chosen, missing, top
```

```python
# kind: drawing
# @title Drawing code: Fig. 9, unemployment rates in the chosen countries
def unemployment_world(names=("United States",)):
    """OECD harmonised unemployment rates in the chosen countries.

    Draws Fig. 9 beyond the U.S. (inspired by Fig. 10.9 in Jones), with the highest
    rate since 2000 in the title.

    Arguments
        names : the chosen countries (a tuple of names)
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (highest_unemployment)
    chosen, missing, top = highest_unemployment(names)
    # Step 2: one line per country, in its fixed color
    fig = px.line(
        chosen,
        x="date",
        y="unemployment_rate",
        color="country",
        hover_name="country",
        color_discrete_map=COUNTRY_COLORS,
        labels={
            "date": "Year",
            "unemployment_rate": "Unemployment rate (percent)",
            "country": "Country",
        },
    )
    # Step 3: the title reports the highest rate
    title = "No data"
    if top is not None:
        title = (
            f"Highest unemployment since 2000: {top.country}, "
            f"{top.unemployment_rate:.1f}% ({top.date:%b %Y})"
        )
    # Step 4: the U.S. recessions, shaded
    shade_recessions(fig)
    fig.update_layout(title=title + no_data_note(missing))
    return fig
```

```python
# kind: widget
# Fig. 9 beyond the U.S., with a list of countries (Ctrl- or Cmd-click to pick several)
interact(
    unemployment_world,
    names=SelectMultiple(options=sorted(unemp_panel.country.unique()),
                         value=("United States",), rows=8, description="countries"),
);
```

```python
# kind: website
# @title Website version: unemployment rates in every country (click to add one)
# every country at once, with only the U.S. shown at the start
all_countries(
    unemployment_world, sorted(unemp_panel.country.unique()), ["United States"]
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 10: Consumer price index inflation in the U.S., U.K., and euro area

```python
# kind: model
# Load the data of Fig. 10: 12-month inflation in three economies, one row per month
cpi = pd.read_csv(DATA_URL + "fig10-10.csv", parse_dates=["date"])
# the months with a missing value (NaN) in at least one column
cpi[cpi.isna().any(axis=1)]
```

```python
# kind: model
def percent_from_log(log_change):
    """Turn a log change into a percent change.

    Equation (4): if L = 100 ln(P_t / P_t-12), then P_t / P_t-12 = e^(L/100), and
    the percent change is 100 (e^(L/100) - 1)

    Arguments
        log_change : the log change, L = 100 ln(P_t / P_t-12)
    Returns
        the percent change, 100 (P_t / P_t-12 - 1)
    """
    # `np.exp` is e^x, and it works on a whole column at once
    return 100 * (np.exp(log_change / 100) - 1)


# Readable names for the columns of the three economies
AREAS = {
    "inflation_us": "U.S.",
    "inflation_uk": "U.K.",
    "inflation_euro_area": "Euro area",
}
# a check: for small changes the two measures are almost the same
print(
    f"Log change 2.00 -> percent change {percent_from_log(2.0):.2f};  "
    f"log change 10.00 -> {percent_from_log(10.0):.2f}"
)
```

```python
# kind: model
def inflation_rates(measure):
    """The three inflation series of Fig. 10 in one measure, and their 2022 peaks.

    Arguments
        measure : "log change" (as in the data) or "percent change" (equation 4)
    Returns
        data  : the table of Fig. 10, one column per economy (U.S., U.K., Euro area)
        peaks : the highest value of each column in 2022
    """
    # Step 1: readable column names, then the percent change if asked for
    data = cpi.rename(columns=AREAS)
    if measure == "percent change":
        for area in AREAS.values():
            data[area] = percent_from_log(data[area])
    # Step 2: `data.date.dt.year == 2022` is True for the months of 2022, so
    # `.max()` gives the highest value of each column in 2022
    peaks = data[data.date.dt.year == 2022].max()
    return data, peaks
```

```python
# kind: drawing
# @title Drawing code: Fig. 10, inflation in the U.S., the U.K. and the euro area
# a fixed color for each of the three economies (Figs. 10 and 11)
AREA_COLORS = {"U.S.": BLUE, "U.K.": GREEN, "Euro area": TEAL}


def inflation_chart(measure="log change"):
    """12-month CPI inflation in the U.S., the U.K. and the euro area, 2015-2026.

    Draws Fig. 10 (inspired by Fig. 10.10 in Jones), with the 2022 peaks in the
    title.

    Arguments
        measure : "log change" (as in the data) or "percent change" (equation 4)
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (inflation_rates)
    data, peaks = inflation_rates(measure)
    # Step 2: one thick line per economy; `.capitalize()` writes the first letter
    # of the measure in upper case
    fig = px.line(
        data,
        x="date",
        y=list(AREAS.values()),
        color_discrete_map=AREA_COLORS,
        labels={"date": "Year", "value": "Percent", "variable": "Economy"},
        title=(
            f"{measure.capitalize()}: 2022 peaks U.S. {peaks['U.S.']:.1f}%, "
            f"U.K. {peaks['U.K.']:.1f}%, euro area {peaks['Euro area']:.1f}%"
        ),
    )
    fig.update_traces(line_width=3)
    # Step 3: a dashed line at zero, fixed axes, and the legend in the top left
    fig.add_hline(y=0, line_dash="dash", line_color="black", line_width=1)
    fig.update_xaxes(range=["2014-10-01", "2026-12-01"])
    fig.update_yaxes(range=[-1.5, 12], tickvals=[0, 2, 4, 6, 8, 10, 12])
    fig.update_layout(
        legend=dict(
            x=0.01,
            y=0.99,
            xanchor="left",
            yanchor="top",
            bgcolor="rgba(255,255,255,0.8)",
        )
    )
    # Step 4: Bolivia, hidden until it is clicked in the legend. It shares the
    # chart's axis, so its inflation above 12 percent (2025) goes off the chart
    rate = bolivia_series("inflation_log")
    if measure == "percent change":
        rate = percent_from_log(rate)
    return add_bolivia_line(fig, rate, "Bolivia")
```

```python
# kind: widget
# Fig. 10 with two buttons: `ToggleButtons` shows the two measures as a row of buttons
interact(
    inflation_chart,
    measure=ToggleButtons(options=["log change", "percent change"], value="log change",
                          description="measure"),
);
```

```python
# kind: website
# @title Website version: Fig. 10 with a precomputed slider for the measure of inflation
# one picture of Fig. 10 per measure
slider_figure(
    inflation_chart,
    "measure",
    ["log change", "percent change"],
    start="log change",
    label="measure",
)
```

```python
# kind: model
# For each economy: the peak, the first month above 3 percent since 2020, and the
# latest value
by_date = cpi.set_index("date")
for column, area in AREAS.items():
    rate = by_date[column]
    above = rate["2020-01-01":][rate["2020-01-01":] > 3]
    # `.dropna()` drops the missing months, so that `.iloc[-1]` is the latest value
    print(
        f"{area:9} peak {rate.max():5.2f}% ({rate.idxmax():%b %Y}), percent change "
        f"{percent_from_log(rate.max()):5.2f}%; "
        f"first above 3%: {above.index[0]:%b %Y}; "
        f"latest {rate.dropna().iloc[-1]:.2f}% ({rate.dropna().index[-1]:%b %Y})"
    )
```

```python
# kind: model
# Load the inflation panel: 61 economies, one row per country and month
world_cpi = pd.read_csv(DATA_URL + "inflation_panel.csv", parse_dates=["date"])
# how many economies come from each source
world_cpi.groupby("source").country.nunique()
```

```python
# kind: model
# The textbook's three economies, shown at the start
BOOK_THREE = ("Euro area", "United Kingdom", "United States")
# Bolivia is not in the file: add its inflation from bolivia.csv (add_bolivia)
world_cpi = add_bolivia(world_cpi, "inflation_log", "inflation")


def highest_inflation(names):
    """The highest inflation rate of 2021-23 among the chosen countries (Fig. 10).

    Arguments
        names : the chosen countries (a tuple of names)
    Returns
        chosen  : the rows of the chosen countries that have an inflation rate
        missing : the chosen countries without data
        top     : the row with the highest rate in 2021-23 (None if no data)
    """
    # Step 1: the rows of the chosen countries (pick, from "Model in code")
    chosen, missing = pick(world_cpi, names, "inflation")
    # Step 2: the row with the highest rate in the years 2021 to 2023
    recent = chosen[chosen.date.dt.year.between(2021, 2023)]
    top = None
    if len(recent) > 0:
        top = recent.loc[recent.inflation.idxmax()]
    return chosen, missing, top
```

```python
# kind: drawing
# @title Drawing code: Figs. 10 and 11, the top of the y-axis
def axis_top(value, tops=(12, 25, 50, 100, 150)):
    """The smallest of a few fixed axis tops that is at least `value`.

    Fixed steps keep the axis still while you add countries with similar inflation.

    Arguments
        value : the highest value to show
        tops  : the possible tops, from small to large
    Returns
        the first top that is not below value (the largest top if none is)
    """
    # walk through the tops; `return` leaves the loop at the first one that fits
    for top in tops:
        if value <= top:
            return top
    return tops[-1]
```

```python
# kind: drawing
# @title Drawing code: Fig. 10, inflation in the chosen countries
def inflation_world(names=BOOK_THREE):
    """12-month CPI inflation in the chosen countries.

    Draws Fig. 10 beyond the textbook's economies (inspired by Fig. 10.10 in Jones),
    with the highest inflation of 2021-23 in the title.

    Arguments
        names : the chosen countries (a tuple of names)
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (highest_inflation)
    chosen, missing, top = highest_inflation(names)
    # Step 2: one line per country, in its fixed color
    fig = px.line(
        chosen,
        x="date",
        y="inflation",
        color="country",
        hover_name="country",
        color_discrete_map=COUNTRY_COLORS,
        labels={
            "date": "Year",
            "inflation": "Inflation (percent)",
            "country": "Country",
        },
    )
    # Step 3: the title reports the highest inflation of 2021-23
    title = "No data for 2021–23"
    if top is not None:
        title = (
            f"Highest inflation in 2021–23: {top.country}, {top.inflation:.1f}% "
            f"({top.date:%b %Y})"
        )
    # Step 4: a dashed line at zero, and fixed axes: the top from axis_top, and
    # room below zero for deflation too
    fig.add_hline(y=0, line_dash="dash", line_color="black", line_width=1)
    fig.update_xaxes(range=["2014-10-01", "2026-12-01"])
    y_top = axis_top(chosen.inflation.max())
    fig.update_yaxes(
        range=[min(-1.5 * y_top / 12, chosen.inflation.min() - 0.5), y_top]
    )
    fig.update_layout(title=title + no_data_note(missing))
    return fig
```

```python
# kind: widget
# Fig. 10 around the world, with a list of countries (Ctrl- or Cmd-click for several)
interact(
    inflation_world,
    names=SelectMultiple(options=sorted(world_cpi.country.unique()), value=BOOK_THREE,
                         rows=8, description="countries"),
);
```

```python
# kind: website
# @title Website version: inflation in every country (click a country to add it)
# every country at once, with only the textbook's three shown at the start
all_countries(inflation_world, sorted(world_cpi.country.unique()), list(BOOK_THREE))
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 11: Core inflation in the U.S., U.K., and euro area

```python
# kind: model
# Load the core inflation rates of Fig. 11, one row per month
core = pd.read_csv(DATA_URL + "fig10-11.csv", parse_dates=["date"])
# `merge(other, on="date")` joins two tables row by row, matching the dates: here
# the headline rates of Fig. 10 and the core rates
both = cpi.merge(core, on="date")
both.tail(3)
```

```python
# kind: model
# Step 1: the columns of the core and the headline rates of the three economies
CORE = {
    "U.S.": "core_inflation_us",
    "U.K.": "core_inflation_uk",
    "Euro area": "core_inflation_euro_area",
}
HEADLINE = {
    "U.S.": "inflation_us",
    "U.K.": "inflation_uk",
    "Euro area": "inflation_euro_area",
}
# Step 2: the menu: the textbook's view, then every country with core inflation.
# `dropna(subset=["core_inflation"])` drops the rows without core inflation, and
# `.country.unique()` lists the countries that remain
VIEWS = ["core, all three"] + sorted(
    world_cpi.dropna(subset=["core_inflation"]).country.unique()
)
# Step 3: Bolivia publishes no core index, so its view shows headline inflation only
BOLIVIA_VIEW = "Bolivia (headline only)"
VIEWS.append(BOLIVIA_VIEW)
```

```python
# kind: model
def core_view(view):
    """The data of one view of Fig. 11, and the number its title reports.

    Arguments
        view : "core, all three" or the name of one country (an entry of VIEWS)
    Returns
        data   : the table to draw
        series : the columns of data to draw
        number : the U.S. core peak (all three), or the largest 2022 gap between
                 headline and core inflation (one country; NaN without 2022 data)
    """
    # Step 1: the core rates of the three economies, with readable names
    if view == "core, all three":
        data = both.rename(
            columns={
                CORE["U.S."]: "U.S.",
                CORE["U.K."]: "U.K.",
                CORE["Euro area"]: "Euro area",
            }
        )
        series = ["U.S.", "U.K.", "Euro area"]
        number = both[CORE["U.S."]].max()
    # Step 2, for Bolivia: headline inflation only (no core index); `np.nan` is a
    # missing number
    elif view == BOLIVIA_VIEW:
        data = world_cpi[world_cpi.country == "Bolivia"].rename(
            columns={"inflation": "Bolivia, headline"}
        )
        series = ["Bolivia, headline"]
        number = np.nan
    # Step 3, for one country: headline and core inflation, and the gap between
    # them, which food and energy add to inflation
    else:
        data = world_cpi[world_cpi.country == view].rename(
            columns={"inflation": "Headline", "core_inflation": "Core"}
        )
        series = ["Headline", "Core"]
        number = (data.Headline - data.Core)[data.date.dt.year == 2022].max()
    return data, series, number
```

```python
# kind: drawing
# @title Drawing code: Fig. 11, core and headline inflation
def core_chart(view="core, all three"):
    """Core inflation in three economies, or headline and core inflation in one.

    Draws Fig. 11 (inspired by Fig. 10.11 in Jones).

    Arguments
        view : "core, all three" or the name of one country (an entry of VIEWS)
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (core_view)
    data, series, number = core_view(view)
    # Step 2: the colors and the title of the view; `pd.isna(number)` is True when
    # the number is missing, for a country with no 2022 data
    if view == "core, all three":
        colors = AREA_COLORS
        title = (
            f"Core inflation peaked at {number:.1f}% in the U.S., "
            "the highest of the three"
        )
    elif view == BOLIVIA_VIEW:
        colors = {"Bolivia, headline": GRAY}
        title = "Bolivia: headline inflation only (no core index is published)"
    else:
        colors = {"Headline": GRAY, "Core": COUNTRY_COLORS[view]}
        title = (
            f"{view}: in 2022, food and energy added up to {number:.1f} points "
            "to inflation"
        )
        if pd.isna(number):
            title = f"{view}: no headline and core inflation for 2022"
    # Step 3: one thick line per series, and a dashed line at zero
    fig = px.line(
        data,
        x="date",
        y=series,
        color_discrete_map=colors,
        title=title,
        labels={"date": "Year", "value": "Percent", "variable": "Inflation"},
    )
    fig.update_traces(line_width=3)
    # Bolivia's line carries the tag meta="BOL" (for the website's Bolivia switch)
    fig.update_traces(meta="BOL", selector=dict(name="Bolivia, headline"))
    fig.add_hline(y=0, line_dash="dash", line_color="black", line_width=1)
    # Step 4: fixed axes; the top is 12, or wider for high-inflation countries
    # (axis_top), and `.max().max()` is the largest value of all the columns
    fig.update_xaxes(range=["2014-10-01", "2026-12-01"])
    top = axis_top(data[series].max().max())
    fig.update_yaxes(range=[min(-1.5 * top / 12, data[series].min().min() - 0.5), top])
    fig.update_layout(
        legend=dict(
            x=0.01,
            y=0.99,
            xanchor="left",
            yanchor="top",
            bgcolor="rgba(255,255,255,0.8)",
        )
    )
    return fig
```

```python
# kind: widget
# Fig. 11 with a menu of the views: the textbook's three, or one country
interact(
    core_chart,
    view=Dropdown(options=VIEWS, value="core, all three", description="show",
                  style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 11 with a menu of the views (every country)
# Step 1: draw every view once
figures = []
for view in VIEWS:
    figures.append(core_chart(view))
# Step 2: copy every line into one figure; only the first view's lines are visible
fig = go.Figure(layout=figures[0].layout)
owner = []                                      # which view each trace belongs to
for i, f in enumerate(figures):
    for trace in f.data:
        trace.visible = (i == 0)
        # a lighter page: months only, and values rounded to 2 decimals
        trace.x = [d.strftime("%Y-%m") for d in pd.to_datetime(trace.x)]
        trace.y = np.round(np.asarray(trace.y, dtype=float), 2)
        fig.add_trace(trace)
        owner.append(i)
# Step 3: one menu entry per view: its lines, its title and its y-axis
buttons = []
for i, f in enumerate(figures):
    visible = [o == i for o in owner]
    buttons.append(
        dict(
            label=VIEWS[i],
            method="update",
            args=[
                {"visible": visible},
                {
                    "title.text": f.layout.title.text,
                    "yaxis.range": list(f.layout.yaxis.range),
                },
            ],
        )
    )
# Step 4: the menu, above the plot on the left
fig.update_layout(
    margin=dict(t=120),
    updatemenus=[
        dict(
            type="dropdown",
            direction="down",
            x=0,
            y=1.02,
            xanchor="left",
            yanchor="bottom",
            buttons=buttons,
        )
    ],
)
fig
```

```python
# kind: model
# For each economy: the core peak, the highest core rate of 2022, and the largest
# 2022 gap between headline and core inflation (food and energy)
by_date = both.set_index("date")
for area in ["U.S.", "U.K.", "Euro area"]:
    c, h = by_date[CORE[area]], by_date[HEADLINE[area]]
    gap = (h - c)["2022"]
    print(
        f"{area:9} core peak {c.max():.2f}% ({c.idxmax():%b %Y}); "
        f"highest 2022 core {c['2022'].max():.2f}%; "
        f"largest 2022 gap headline - core {gap.max():.2f} points "
        f"({gap.idxmax():%b %Y})"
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
record, low, back = 38915.87, 7054.98, 39098.68
fall = 1 - low / record
print(f"(a) fall {100 * fall:.1f}%, rise needed {rise_needed(fall):.1f}%")
factor = back / low
print(f"(b) factor {factor:.3f}: g = {100 * annual_growth(factor, 14.95):.1f}% a year, "
      f"shortcut {100 * np.log(factor) / 14.95:.1f}%")
print(f"(c) years at 5% a year: {np.log(record / low) / np.log(1.05):.1f}")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
i, i_safe = 0.2924, 0.0185
p = (i - i_safe) / (1 + i)
print(f"(b) p = {100 * p:.1f}% a year; approximation {100 * (i - i_safe):.1f}%")
R = 0.35
p_R = (i - i_safe) / ((1 + i) * (1 - R))
payoff = (1 - p_R) * (1 + i) + p_R * R * (1 + i)
print(f"(d) p = {100 * p_R:.1f}% a year; expected payoff {payoff:.4f} = safe payoff {1 + i_safe:.4f}")
```

### Data-based problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
world = pd.read_csv(DATA_URL + "inflation_panel.csv", parse_dates=["date"])
top = world.loc[world.inflation.idxmax()]
print(f"Highest: {top.country}, {top.date:%b %Y}, log change {top.inflation:.1f}")
print(f"Percent change, equation (4): {percent_from_log(top.inflation):.1f}%")
print(f"Approximation pi + pi^2 / 200: {top.inflation + top.inflation ** 2 / 200:.1f}%")
us = world[world.country == "United States"]
us_top = us.loc[us.inflation.idxmax()]
print(f"U.S. peak: {us_top.date:%b %Y}, log change {us_top.inflation:.2f}, percent change "
      f"{percent_from_log(us_top.inflation):.2f}%")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
quarterly = pd.read_csv(DATA_URL + "us_quarterly.csv", parse_dates=["date"]).set_index("date")
nber = pd.read_csv(DATA_URL + "recessions.csv", parse_dates=["peak", "trough", "peak_quarter", "trough_quarter"])
SIGN = {"consumption": 1, "investment": 1, "government": 1, "exports": 1, "imports": -1}
rows = []
for peak, trough in zip(nber.peak_quarter, nber.trough_quarter):
    before, after = quarterly.loc[peak], quarterly.loc[trough]
    row = {"peak": peak.year, "GDP (%)": percent_change(after.gdp, before.gdp)}
    for part, sign in SIGN.items():
        row[part] = sign * 100 * (after[part] - before[part]) / before.gdp     # share x change, equation (13)
    rows.append(row)
contrib = pd.DataFrame(rows).set_index("peak")
print(contrib.round(2))
print("Investment negative in", (contrib.investment < 0).sum(), "of", len(contrib), "recessions")
print("Investment alone below the GDP change in", (contrib.investment < contrib["GDP (%)"]).sum(), "recessions")
print(contrib.iloc[:9].mean().round(2))
print(contrib[list(SIGN)].idxmin(axis=1))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
gdp = pd.read_csv(DATA_URL + "gdp_quarterly_panel.csv", parse_dates=["date"])
workers = pd.read_csv(DATA_URL + "employment_panel.csv", parse_dates=["date"])
gdp_change = gdp[gdp.date == "2020-04-01"].set_index("country").gdp_index - 100       # index 2019Q4 = 100
before = workers[workers.date == "2019-10-01"].set_index("country").employment
after = workers[workers.date == "2020-04-01"].set_index("country").employment
q2 = pd.DataFrame({"gdp": gdp_change, "jobs": percent_change(after, before)}).dropna()
q2["ratio"] = q2.jobs / q2.gdp
print(len(q2), "economies; correlation", round(q2.gdp.corr(q2.jobs), 2))
print("median ratio", round(q2.ratio.median(), 2))
print(q2.sort_values("ratio").round(2).iloc[[0, 1, 2, 3, -4, -3, -2, -1]])
print(q2.loc[["United States", "Canada", "Germany", "Japan", "United Kingdom", "Spain"]].round(2))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
house_data = pd.read_csv(DATA_URL + "house_prices_panel.csv", parse_dates=["date"])
unemp_data = pd.read_csv(DATA_URL + "unemployment_panel.csv", parse_dates=["date"])
falls = {}
for name, rows in house_data.groupby("country"):
    series = rows.set_index("date").real_house_price
    if len(series["2005":"2014"]) == 40:                 # all 40 quarters of 2005-2014
        falls[name] = peak_to_trough(series, "2005-01-01", "2014-12-31")[2]
rises = {}
for name, rows in unemp_data.groupby("country"):
    series = rows.set_index("date").unemployment_rate
    if len(series["2007":"2014"]) == 96:                 # all 96 months of 2007-2014
        rises[name] = low_to_high(series, "2007-01-01", "2014-12-31")[2]
crisis = pd.DataFrame({"house_fall": falls, "unemp_rise": rises}).dropna().drop("Euro area")
print(len(crisis), "economies; correlation", round(crisis.house_fall.corr(crisis.unemp_rise), 2))
slope, intercept = np.polyfit(crisis.house_fall, crisis.unemp_rise, 1)
crisis["above_line"] = crisis.unemp_rise - (intercept + slope * crisis.house_fall)
print(f"slope {slope:.3f}, intercept {intercept:.2f}")
print(crisis.sort_values("above_line").round(1))
```

### Modeling problems

```python
# kind: widget
def slump_calculator(depth=15, quarters=4):
    """The cumulative GDP loss of a slump that climbs back in a straight line (equation 12)."""
    climb = np.linspace(100 - depth, 100, quarters + 1)          # from the trough back to the old level
    index = np.concatenate([[100.0], climb, np.full(28 - quarters, 100.0)])
    quarter = np.arange(len(index))                              # quarter 0 is the old peak
    unit = "quarters"
    if quarters == 1:
        unit = "quarter"
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=quarter, y=np.full(len(index), 100.0), mode="lines", name="Old level",
                             line=dict(color=GRAY, dash="dash")))
    fig.add_trace(go.Scatter(x=quarter, y=index, mode="lines+markers", fill="tonexty", name="Real GDP",
                             line=dict(color=BLUE, width=3), fillcolor="rgba(0, 128, 112, 0.25)"))
    fig.update_layout(title=f"Fall {depth}%, back in {quarters} {unit}: loss {gdp_loss(index):.1f}% of a year's GDP "
                            f"(triangle {0.5 * depth * quarters / 4:.1f})",
                      xaxis=dict(title="Quarters after the old peak", range=[-0.5, 29.5]),
                      yaxis=dict(title="Real GDP (old peak = 100)", range=[72, 103]))
    return fig


interact(slump_calculator,
         depth=IntSlider(value=15, min=1, max=25, step=1, description="fall in GDP (percent)", style=WIDE),
         quarters=IntSlider(value=4, min=1, max=24, step=1, description="quarters to climb back", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
strict = np.linspace(85, 100, 5)       # a 15 percent fall, back in 4 quarters
mild = np.linspace(95, 100, 17)        # a 5 percent fall, back in 16 quarters
print(f"strict {gdp_loss(strict):.3f}, mild {gdp_loss(mild):.3f}")
for depth in [16, 17]:
    print(f"strict with a {depth}% fall: {gdp_loss(np.linspace(100 - depth, 100, 5)):.3f}")
```

```python
# kind: widget
def run_calculator(withdrawals=140, cash=13.8, discount=0.17, equity=16.0):
    """A bank run with fire sales (equation 9): the net worth left after runs of every size."""
    runs = np.arange(0, 181, 1)
    left = []
    for W in runs:
        left.append(equity - run_loss(W, cash, discount))
    now = round(equity - run_loss(withdrawals, cash, discount), 1) + 0.0     # + 0.0: never print -0.0
    limit = "no run can sink it"
    if discount > 0:
        limit = f"it survives runs up to {cash + equity * (1 - discount) / discount:.1f}"
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=runs, y=left, mode="lines", name="Net worth left", line=dict(color=BLUE, width=3)))
    fig.add_trace(go.Scatter(x=[withdrawals], y=[now], mode="markers", name="This run",
                             marker=dict(color="black", size=11)))
    fig.add_hline(y=0, line_dash="dash", line_color="black", line_width=1)
    fig.update_layout(title=f"Run of {withdrawals}: net worth left {now:.1f} billion; {limit}",
                      xaxis=dict(title="Withdrawals W (billions of dollars)", range=[0, 180]),
                      yaxis=dict(title="Net worth left (billions)", range=[-100, 45]))
    return fig


interact(run_calculator,
         withdrawals=IntSlider(value=140, min=0, max=175, step=5, description="withdrawals W", style=WIDE),
         cash=FloatSlider(value=13.8, min=0, max=80, step=0.2, description="cash and reserves R", style=WIDE),
         discount=FloatSlider(value=0.17, min=0, max=0.3, step=0.01, description="fire-sale discount δ", style=WIDE),
         equity=FloatSlider(value=16.0, min=2, max=40, step=0.5, description="equity E", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
book, market, R, E = 91.32, 76.17, 13.80, 16.00          # SVB Financial Group, end of 2022, billions
print(f"(a) discount {100 * (1 - market / book):.1f}%; net worth at market prices {E - (book - market):.2f}")
for W in [40, 140]:
    print(f"(b) run {W}: loss {run_loss(W, 13.8, 0.17):.1f}, net worth left {16.0 - run_loss(W, 13.8, 0.17):.1f}")
print(f"(b) W* = {13.8 + 16.0 * 0.83 / 0.17:.1f}; with the exact discount {R + E * market / (book - market):.1f}")
print(f"(c) cash needed {140 - 16.0 * 0.83 / 0.17:.1f}; net worth left with cash of 62: {16.0 - run_loss(140, 62, 0.17):.2f}")
print(f"(c) run of 140 at zero discount: loss {run_loss(140, 13.8, 0):.1f}; cash and bonds {R + book + 26.07:.1f}")
```

```python
# kind: widget
def lockdown_calculator(cost=4.0, deaths_averted=500, years_saved=10, r=0.0):
    """Lost output against the value of the life-years a lockdown saves (lives lost and their value)."""
    V, T, income = 10e6, 40, 60_000               # value of a life, years left, income per person (hypothetical)
    v = V / T                                     # value of a year of life, without discounting
    if r > 0:
        v = r * V / (1 - (1 + r) ** -T)           # with discounting
    lost, saved = cost / 100 * income, deaths_averted / 1e6 * years_saved * v      # dollars per person
    verdict = "break-even"
    if round(saved) > round(lost):
        verdict = "worth it"
    if round(saved) < round(lost):
        verdict = "not worth it"
    top = 7500
    if max(lost, saved) > 7000:
        top = 30000                               # a wider axis only when a bar needs it
    fig = go.Figure(go.Bar(x=["Lost output", "Value of life-years saved"], y=[lost, saved], marker_color=[GRAY, TEAL],
                           text=[f"{lost:,.0f}", f"{saved:,.0f}"], textposition="outside", cliponaxis=False))
    fig.update_layout(title=f"Per person: lost output {lost:,.0f}, life-years saved {saved:,.0f} dollars: {verdict}",
                      yaxis=dict(title="Dollars per person", range=[0, top]))
    return fig


interact(lockdown_calculator,
         cost=FloatSlider(value=4.0, min=0.5, max=10, step=0.5, description="lost output (% of GDP)", style=WIDE),
         deaths_averted=IntSlider(value=500, min=0, max=2000, step=5, description="deaths averted (per million)", style=WIDE),
         years_saved=IntSlider(value=10, min=1, max=20, step=1, description="years of life per death", style=WIDE),
         r=FloatSlider(value=0.0, min=0, max=0.06, step=0.01, description="discount rate r", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
V, T, r, income = 10e6, 40, 0.03, 60_000
cost = 4 / 100 * income
for v in [V / T, r * V / (1 - (1 + r) ** -T)]:
    benefit = 500 / 1e6 * 10 * v
    print(f"v = {v:,.0f}: benefit {benefit:,.0f} vs cost {cost:,.0f}; break-even {1e6 * cost / (10 * v):.1f} per million")
```
