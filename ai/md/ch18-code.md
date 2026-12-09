# Code: 18. The Government and the Macroeconomy

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch18-the-government-and-the-macroeconomy.html

## Learning goals

## Model overview

### The flow budget constraint

### The intertemporal budget constraint

### The debt-GDP ratio and sustainability

### Saving, investment and crowding out

### The arithmetic of rising health spending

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
# menus, buttons and sliders for the interactive figures
from ipywidgets import interact, Dropdown, ToggleButtons, FloatSlider, SelectMultiple, fixed

# Step 2: one light blue/green look for every chart
BLUE, TEAL, GREEN, GRAY = "#16528c", "#008070", "#7fb23a", "#8a96a3"
# extra colors for the five-country charts
LIGHT_BLUE, DARK_TEAL, ORANGE = "#5aa0d8", "#0b4f47", "#e0a33b"
pio.templates.default = "plotly_white"
# the same chart size in Colab and on the website
pio.templates["plotly_white"].layout.update(width=860, height=480)
px.defaults.color_discrete_sequence = [BLUE, TEAL, GREEN, LIGHT_BLUE, DARK_TEAL]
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
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch18/"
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
# @title Helpers for Bolivia's lines (run this cell; you do not need to read it)
# Bolivia's series (bolivia.csv: IMF and World Bank), and its color
BOLIVIA = pd.read_csv(DATA_URL + "bolivia.csv")
BOLIVIA_COLOR = "#d52b1e"


def bolivia_series(series, last=2031):
    """One of Bolivia's series in bolivia.csv, years as labels, up to `last`."""
    rows = BOLIVIA[(BOLIVIA.series == series) & (BOLIVIA.date <= last)]
    values = rows.set_index("date").value
    # a missing year after a gap (1954 in the debt series) breaks the line there
    gaps = [y + 1 for y in values.index[:-1] if y + 1 not in values.index]
    values = values.reindex(sorted(set(values.index) | set(gaps)))
    return values.rename_axis("year")


def hide_bolivia(fig):
    """Tag Bolivia's lines (meta="BOL") and hide them until clicked in the legend."""
    for trace in fig.data:
        if (trace.name or "").startswith("Bolivia"):
            trace.meta = "BOL"
            trace.visible = "legendonly"
    return fig


def add_bolivia_line(fig, values, name, dash="solid", yaxis="y", color=BOLIVIA_COLOR):
    """Add one of Bolivia's series (a Series with years as labels) as a line.

    The line is hidden until clicked in the legend; `yaxis="y2"` puts it on the
    chart's second axis.
    """
    fig.add_trace(
        go.Scatter(
            x=values.index,
            y=values,
            name=name,
            mode="lines",
            legendgroup=name,
            yaxis=yaxis,
            showlegend=True,
            line=dict(color=color, width=2, dash=dash),
        )
    )
    return hide_bolivia(fig)


def add_bolivia_projection(fig, series, name, color=BOLIVIA_COLOR):
    """Bolivia's series up to 2025, then dashed: the IMF projection to 2031."""
    values = bolivia_series(series)
    add_bolivia_line(fig, values.loc[:2025], name, color=color)
    add_bolivia_line(fig, values.loc[2025:], name, "dash", color=color)
    fig.data[-1].showlegend = False     # one legend entry for both parts
    return fig
```

```python
# kind: folded
# @title Helper for Bolivia's points that stand alone (run this cell)
def mark_lone_points(fig):
    """Give Bolivia's points with no neighbor to join (such as 1953) a dot."""
    for trace in fig.data:
        if not (trace.name or "").startswith("Bolivia") or trace.y is None:
            continue
        has = [v is not None and v == v for v in trace.y]   # False for a gap
        before = [False] + has[:-1]         # does the point before have a value?
        after = has[1:] + [False]           # does the point after have a value?
        lone = [h and not b and not a for h, b, a in zip(has, before, after)]
        if any(lone):
            trace.mode = "lines+markers"
            trace.marker.size = [6 if k else 0 for k in lone]
            trace.marker.color = trace.line.color
    return fig
```

```python
# kind: folded
# @title Helpers for the legends of Bolivia's lines (run this cell)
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


def bolivia_legend(fig, x=0.99, y=0.01, xanchor="right", yanchor="bottom"):
    """Give Bolivia's lines a legend of their own, in an empty corner of the chart.

    The chart's own legend stays as it was; Bolivia's entries sit in a second,
    transparent legend inside the plot, where they cover no line.
    """
    for trace in fig.data:
        if (trace.name or "").startswith("Bolivia"):
            trace.legend = "legend2"
    fig.update_layout(
        legend2=dict(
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

```python
# kind: folded
# @title Helpers for Bolivia's rows in the tables of the chapter (run this cell)
def with_bolivia(data, column, series):
    """A multi-country table plus Bolivia's rows of one series (region Americas).

    Bolivia is in none of the OECD and IMF files of the chapter, so its rows come
    from bolivia.csv (IMF WEO and World Bank), up to 2025.
    """
    values = bolivia_series(series, last=2025)
    rows = pd.DataFrame({
        "iso3": "BOL",
        "country": "Bolivia",
        "year": values.index,
        column: values.values,
        "region": "Americas",
    })
    # drop old Bolivian rows first, so that running the cell twice changes nothing
    return pd.concat([data[data.country != "Bolivia"], rows], ignore_index=True)


def bolivia_budget():
    """Bolivia's rows for the table `finance` (Figs. 1 and 5 for any country).

    General government revenue, spending and balance (IMF WEO) up to 2025, and
    gross capital formation, public and private (World Bank), which stands in
    for private investment: Bolivia publishes no private investment series.
    """
    rows = pd.concat(
        {
            "revenue": bolivia_series("revenue", last=2025),
            "spending": bolivia_series("spending", last=2025),
            "balance": bolivia_series("balance", last=2025),
            "private_investment": bolivia_series("investment", last=2025),
        },
        axis=1,
    ).reset_index()
    rows.insert(0, "iso3", "BOL")
    rows.insert(1, "country", "Bolivia")
    rows["region"] = "Americas"
    return rows
```

### The model as functions

```python
# kind: model
# `def` creates a function. Its inputs are the arguments in parentheses.
# The text in triple quotes describes the function. Rates are decimals: 5% is 0.05.
def next_debt(B, G, T, i):
    """Next period's debt, from the flow budget constraint.

    Equation (2):  B_{t+1} = (1 + i) B_t + G_t - T_t

    Arguments
        B : debt at the start of the period, B_t
        G : spending except interest, G_t
        T : taxes, T_t
        i : nominal interest rate on the debt
    Returns
        the debt at the start of the next period, B_{t+1}
    """
    # `return` gives back the result: old debt with interest, plus the primary deficit
    return (1 + i) * B + G - T


def primary_deficit(G, T):
    """Primary deficit: spending minus taxes, leaving out the interest payments.

    Equation (2), its last term:  primary deficit = G_t - T_t

    Arguments
        G : spending except interest, G_t
        T : taxes, T_t
    Returns
        the primary deficit (negative for a primary surplus)
    """
    # interest on the debt is left out
    return G - T


def total_deficit(G, T, i, B):
    """Total deficit: spending plus the interest on the debt, minus taxes.

    Equation (2), rearranged:  total deficit = G_t + i B_t - T_t = B_{t+1} - B_t

    Arguments
        G : spending except interest, G_t
        T : taxes, T_t
        i : nominal interest rate on the debt
        B : debt at the start of the period, B_t
    Returns
        the total deficit, the number newspapers quote
    """
    # the primary deficit plus this year's interest bill i B
    return G + i * B - T


def pdv(first, second, i):
    """Present discounted value of an amount in period 1 and one in period 2.

    Equation (3), each side:  pdv = first + second / (1 + i)

    Arguments
        first  : the amount in period 1
        second : the amount in period 2
        i      : nominal interest rate, used to discount period 2
    Returns
        the present discounted value, in period-1 money
    """
    # an amount in period 2 is worth 1 / (1 + i) of it today
    return first + second / (1 + i)
```

```python
# kind: model
def next_debt_ratio(b, i, g, d):
    """Next year's debt-GDP ratio.

    Equation (5):  b_t = (1 + i) / (1 + g) b_{t-1} + d_t

    Arguments
        b : last year's debt ratio, b_{t-1} (percent of GDP)
        i : nominal interest rate on the debt
        g : growth rate of nominal GDP
        d : this year's primary deficit, d_t (percent of GDP)
    Returns
        this year's debt ratio, b_t (percent of GDP)
    """
    # the old ratio grows by the factor a = (1 + i) / (1 + g), then d adds to it
    return (1 + i) / (1 + g) * b + d


def debt_ratio_path(b, i, g, deficits):
    """The debt ratio after each year of a list of primary deficits.

    Equation (5), applied once a year:  b_t = (1 + i) / (1 + g) b_{t-1} + d_t

    Arguments
        b        : the starting debt ratio, b_0 (percent of GDP)
        i        : nominal interest rate on the debt
        g        : growth rate of nominal GDP
        deficits : the primary deficit of each year, d_1, d_2, ... (percent of GDP)
    Returns
        a list with the debt ratio at the end of each year
    """
    # Step 1: `path = []` starts an empty list
    path = []
    # Step 2: the `for` loop runs its indented lines once for each deficit in the
    # list; each pass replaces b by next year's ratio, and `path.append(b)` adds
    # it at the end of the list
    for d in deficits:
        b = next_debt_ratio(b, i, g, d)
        path.append(b)
    return path


def debt_change_parts(debt, deficit, start, end):
    """Split the change in the debt ratio from start to end into primary deficits and the rest.

    Equation (6), summed over the years:  b_end - b_start = sum of d_t + sum of (i - g) / (1 + g) b_{t-1}

    Arguments
        debt    : the debt ratio, a Series with years as row labels
        deficit : the primary deficit ratio, a Series with years as row labels
        start   : the first year
        end     : the last year
    Returns
        the change in the ratio, the part from primary deficits, and the rest (interest minus growth)
    """
    # Step 1: the change in the ratio over the whole period
    change = debt[end] - debt[start]
    # Step 2: `.loc[start + 1:end]` keeps the years start + 1 to end (both included),
    # and `.sum()` adds up their primary deficits
    from_deficits = deficit.loc[start + 1:end].sum()
    # Step 3: what deficits do not explain is the interest-minus-growth term
    return change, from_deficits, change - from_deficits
```

```python
# kind: model
def stabilizing_surplus(b, i, g):
    """The primary surplus that keeps the debt ratio constant.

    Equation (7):  -d = (i - g) / (1 + g) b

    Arguments
        b : the debt ratio to hold (percent of GDP)
        i : nominal interest rate on the debt
        g : growth rate of nominal GDP
    Returns
        the stabilizing primary surplus, -d (percent of GDP)
    """
    # the surplus pays just the part of the interest that growth does not cover
    return (i - g) / (1 + g) * b


def steady_state_ratio(d, i, g):
    """The steady-state debt ratio for a constant primary deficit.

    Equation (8):  b* = (1 + g) / (g - i) d

    Arguments
        d : the constant primary deficit (percent of GDP; negative for a surplus)
        i : nominal interest rate on the debt
        g : growth rate of nominal GDP
    Returns
        the steady-state debt ratio, b* (percent of GDP)
    """
    # with i < g the ratio settles here; with i > g it is a tipping point
    return (1 + g) / (g - i) * d


def private_and_foreign_saving(investment, government_saving):
    """The saving of households, firms and foreigners that investment needs.

    Equation (9), solved for private plus foreign saving:  (Y - T - C) + (IM - EX) = I - (T - G)

    Arguments
        investment        : investment, I
        government_saving : government saving, T - G
    Returns
        private plus foreign saving
    """
    # whatever the government does not save, others must save for investment
    return investment - government_saving
```

### Checking the key results

```python
# kind: model
# Step 1: the rates, and the starting debt and GDP
i, g = 0.05, 0.04                      # interest rate and GDP growth rate
# debt in cases (a) and (b), and GDP, trillions of dollars
B_a, B_b, Y = 5.0, 5.0, 20.0
# Step 2: follow both cases for three years. An f-string, f"... {value:.3f}",
# puts a value into the text; ":.3f" means "three decimals".
for year in [1, 2, 3]:
    # case (b): taxes cover spending of 4.0 and the interest
    T_b = 4.0 + i * B_b
    print(f"Year {year}: (a) primary deficit {primary_deficit(4.0, 4.0):.2f}, total {total_deficit(4.0, 4.0, i, B_a):.3f}"
          f"   (b) primary deficit {primary_deficit(4.0, T_b):.2f}, total {total_deficit(4.0, T_b, i, B_b):.2f}")
    # equation (2): the new debt replaces the old one in each case
    B_a = next_debt(B_a, G=4.0, T=4.0, i=i)
    B_b = next_debt(B_b, G=4.0, T=T_b, i=i)
    Y = (1 + g) * Y                    # GDP grows by g
    print(f"   debt (a) {B_a:.3f} = {100 * B_a / Y:.2f}% of GDP,  debt (b) {B_b:.3f} = {100 * B_b / Y:.2f}% of GDP")
```

```python
# kind: model
# Step 1: the initial debt (trillions of dollars), the interest rate and the policies
B1, i = 25.0, 0.05
G1, G2, T1 = 7.0, 7.0, 5.0
# Step 2: equation (2) for period 1 gives the debt at the start of period 2
B2 = next_debt(B1, G1, T1, i)
# equation (2) for period 2 with B3 = 0: period-2 taxes repay everything
T2 = (1 + i) * B2 + G2
print(f"B2 = {B2:.2f}, so the period-2 taxes must be T2 = {T2:.2f} trillion dollars")
# Step 3: both sides of equation (3), then equation (4)
print(f"Uses:    pdv of spending {pdv(G1, G2, i):.3f} + initial debt {(1 + i) * B1:.3f} = "
      f"{pdv(G1, G2, i) + (1 + i) * B1:.3f}")
print(f"Sources: pdv of taxes {pdv(T1, T2, i):.3f}")
print(f"Equation (4): pdv of the budget balances {pdv(T1 - G1, T2 - G2, i):.3f} = (1 + i) B1")
```

```python
# kind: model
# Step 1: period-2 taxes after a tax cut of 1 in period 1
T2_cut = (1 + i) * next_debt(B1, G1, T1 - 1.0, i) + G2
print(f"A tax cut of 1.00 in period 1 raises T2 by {T2_cut - T2:.2f}")

# Step 2: three periods, with taxes of 5 in periods 1 and 2
G3, T2_three = 7.0, 5.0
# the debt at the start of period 3
B3 = next_debt(next_debt(B1, G1, T1, i), G2, T2_three, i)
# with B4 = 0, period-3 taxes repay everything
T3 = (1 + i) * B3 + G3
# Step 3: both sides of the three-period constraint, in present value
uses = G1 + G2 / (1 + i) + G3 / (1 + i) ** 2 + (1 + i) * B1
sources = T1 + T2_three / (1 + i) + T3 / (1 + i) ** 2
print(f"Three periods: T3 = {T3:.3f}, pdv of uses {uses:.3f}, pdv of taxes {sources:.3f}")
```

```python
# kind: model
# Step 1: equation (5) with a balanced primary budget for three years
case_a = debt_ratio_path(25.0, 0.05, 0.04, [0, 0, 0])
print("Debt ratio, case (a):", np.round(case_a, 2))
# Step 2: its growth rate, exact and approximate (equation 6),
# and with a balanced total budget
print(f"Growth of the ratio: {100 * (case_a[0] / 25.0 - 1):.2f}% a year = 1.05 / 1.04 - 1")
print(f"Equation (6), exact: {100 * (0.05 - 0.04) / 1.04:.2f}%,  approximate i - g: {100 * (0.05 - 0.04):.2f}%")
print(f"Balanced total budget: the ratio changes by {100 * (1 / 1.04 - 1):.2f}% a year (about -g = -4%)")
```

```python
# kind: model
# Step 1: the surplus of equation (7). `[-s] * 31` repeats the list 31 times:
# the same surplus in every year; `[-1]` is the last element of a list.
s = stabilizing_surplus(99.5, 0.05, 0.04)
print(f"i = 5%, g = 4%: stabilizing surplus {s:.3f}% of GDP; ratio after 31 years "
      f"{debt_ratio_path(99.5, 0.05, 0.04, [-s] * 31)[-1]:.2f}%")

# Step 2: i < g, a deficit of 2% every year: simulated path and equation (8)
b_star = steady_state_ratio(2.0, 0.03, 0.04)
simulated = debt_ratio_path(99.5, 0.03, 0.04, [2.0] * 31)[-1]
closed_form = b_star + (1.03 / 1.04) ** 31 * (99.5 - b_star)
print(f"i = 3%, d = 2%: b* = {b_star:.1f}%; after 31 years {simulated:.2f}% (simulated), {closed_form:.2f}% (equation 8)")

# Step 3: i > g with a surplus of 1% of GDP (a deficit of -1): b* is a tipping point
b_tip = steady_state_ratio(-1.0, 0.05, 0.04)
print(f"i = 5%, surplus 1%: tipping point b* = {b_tip:.1f}%")
# start just below and just above it
for start in [99.5, 108.5]:
    print(f"   start at {start}%: after 31 years {debt_ratio_path(start, 0.05, 0.04, [-1.0] * 31)[-1]:.1f}%")
```

```python
# kind: model
# Step 1: equation (5) with i = 4% and with i = 5%
base = next_debt_ratio(99.5, 0.04, 0.04, 2.0)
higher_i = next_debt_ratio(99.5, 0.05, 0.04, 2.0)
print(f"One point more interest: the ratio rises by {higher_i - base:.3f} more points: b / (1 + g) / 100, about b / 100")

# Step 2: the same real rates with 0% and 4% inflation
for pi in [0.0, 0.04]:
    i_nominal = (1 + 0.01) * (1 + pi) - 1                  # Fisher equation, exact
    g_nominal = (1 + 0.02) * (1 + pi) - 1                  # the same for GDP growth
    print(f"inflation {100 * pi:.0f}%: i = {100 * i_nominal:.2f}%, g = {100 * g_nominal:.2f}%, ratio after 10 years "
          f"{debt_ratio_path(99.5, i_nominal, g_nominal, [1.0] * 10)[-1]:.3f}%")
```

```python
# kind: model
# Step 1: the example economy, and the national income identity
Y, C, I, G, EX, IM, T = 100.0, 67.0, 18.0, 20.0, 11.0, 16.0, 17.0
print(f"National income identity: C + I + G + EX - IM = {C + I + G + EX - IM:.1f} = Y")
# Step 2: the three kinds of saving add up to investment (equation 9)
private, government, foreign = Y - T - C, T - G, IM - EX
print(f"Saving: private {private:.1f} + government {government:.1f} + foreign {foreign:.1f} "
      f"= {private + government + foreign:.1f} = I")
print(f"Private + foreign saving from our function: {private_and_foreign_saving(I, government):.1f}")

# Step 3: a tax cut of 1, half of it saved: investment falls by 0.5 (equation 10)
new_government, new_private = government - 1.0, private + 0.5
print(f"After the tax cut: investment = {new_private + new_government + foreign:.1f} (change "
      f"{new_private + new_government + foreign - I:+.1f})")
```

```python
# kind: model
# Step 1: start from a health share of 5 percent of GDP
h = 5.0
# apply equation (11) for 70 years: cost per recipient grows 1 point faster
for year in range(70):
    h = h * (1 + 0.03) / (1 + 0.02)
# Step 2: the share after 70 years, and its exact yearly growth
print(f"Health share after 70 years: {h:.2f}% of GDP ({h / 5.0:.2f} times the start)")
print(f"Exact yearly growth of the share: {100 * (1.03 / 1.02 - 1):.3f}% (about g_c - g_y = 1%)")
```

### Drawing and data tools

```python
# kind: folded
# @title Data tools: averages over a period, and dollars per person
def period_mean(series, start, end):
    """Average of a Series with years as row labels, from start to end (both included).

    Arguments
        series : a Series with years as row labels
        start  : the first year
        end    : the last year
    Returns
        the average over those years
    """
    # keep the years start to end, then average them
    return series.loc[start:end].mean()


def add_period_means(fig, data, columns, colors, start, end):
    """Shade the years start-end and draw each column's average over them (Figs. 1 and 5).

    Arguments
        fig        : the figure to draw on
        data       : the data table, with years as row labels
        columns    : the columns to average
        colors     : one color per column
        start, end : the first and last year of the period
    Returns
        the same figure, with the shaded band and the dotted averages
    """
    # Step 1: `fig.add_vrect` shades a band between two x values
    fig.add_vrect(x0=start - 0.5, x1=end + 0.5, fillcolor=GRAY, opacity=0.15, line_width=0)
    # Step 2: `zip(columns, colors)` hands over one (column, color) pair at a time;
    # `fig.add_shape(type="line", ...)` draws a straight line at each average
    for column, color in zip(columns, colors):
        mean = period_mean(data[column], start, end)
        fig.add_shape(type="line", x0=start - 0.5, x1=end + 0.5, y0=mean, y1=mean,
                      line=dict(color=color, width=3, dash="dot"))
    return fig


def per_person(percent_of_gdp, gdp_billions, population_millions):
    """Dollars per person of a budget line given in percent of GDP (Table 18.1).

    Arguments
        percent_of_gdp      : the budget line, in percent of GDP
        gdp_billions        : GDP, billions of dollars
        population_millions : the population, millions
    Returns
        the budget line in dollars per person
    """
    # share of GDP times GDP in dollars, divided by the number of people
    return percent_of_gdp / 100 * gdp_billions * 1e9 / (population_millions * 1e6)
```

```python
# kind: folded
# @title Data tools: actual data followed by the CBO projection
def actual_and_projection(data, names):
    """Long table for Figs. 6 and 7: one row per year and series, actual data and CBO projection.

    FY2025 is repeated in the projection, so that the dashed line starts where the solid line ends.

    Arguments
        data  : the wide table, with the columns year, projection (0 or 1) and the series
        names : maps each column to the name shown in the chart
    Returns
        the long table, with the columns year, series, percent and segment
    """
    # Step 1: `melt` turns the wide table (one column per series) into a long one
    # (one row per year and series), the shape Plotly Express likes
    long = data.rename(columns=names).melt(id_vars=["year", "projection"], value_vars=list(names.values()),
                                           var_name="series", value_name="percent")
    # Step 2: `.map({0: ..., 1: ...})` replaces each 0 or 1 by its label
    long["segment"] = long.projection.map({0: "actual", 1: "CBO projection"})
    # Step 3: `.copy()` makes an independent copy of FY2025, now part of the projection
    joint = long[long.year == 2025].copy()
    joint["segment"] = "CBO projection"
    # Step 4: `pd.concat([a, b])` stacks the two tables
    return pd.concat([long, joint]).sort_values(["series", "segment", "year"])


def one_legend_entry(fig):
    """Plotly Express names each trace 'series, segment': keep one legend entry per series.

    Arguments
        fig : a figure made from the table of actual_and_projection
    Returns
        the same figure, with one legend entry per series
    """
    for trace in fig.data:
        # `rsplit(", ", 1)` cuts a name such as "Revenues, actual" at its last comma
        series, segment = trace.name.rsplit(", ", 1)
        # actual and projected lines share a name; only the actual one is in the legend
        trace.update(name=series, legendgroup=series, showlegend=(segment == "actual"))
    return fig
```

## U.S. spending, revenue and debt

### Fig. 1: U.S. federal government revenue and spending

```python
# kind: model
# Load the data of Fig. 1: federal spending and revenue, percent of GDP.
# `pd.read_csv` reads a data file into a table; `.tail(3)` shows its last three rows
revenue_spending = pd.read_csv(DATA_URL + "fig18-1.csv")
revenue_spending.tail(3)
```

```python
# kind: model
# Step 1: readable column names, which then appear in the legend.
# `rename(columns={...})` renames columns, and `set_index("year")` makes the years
# the row labels, as `period_mean` needs
named = revenue_spending.rename(
    columns={"spending_gdp_pct": "Spending", "revenue_gdp_pct": "Revenue"}
)
by_year = named.set_index("year")
# Step 2: the periods of the menu. `PERIODS` is a dictionary: each name (the key)
# gives a pair of years (the value)
PERIODS = {
    "FY1934–1939": (1934, 1939),
    "FY1950–1969": (1950, 1969),
    "FY1970–1997": (1970, 1997),
    "FY1998–2001": (1998, 2001),
    "FY2002–2025": (2002, 2025),
    "FY1975–2024": (1975, 2024),
}


def budget_averages(period):
    """Average federal spending and revenue over one period of the menu (Fig. 1).

    The averages, in percent of GDP, that the dotted lines and the title of Fig. 1
    report. Their gap is the average deficit of the period.

    Arguments
        period : the name of a period in PERIODS, such as "FY1950–1969"
    Returns
        start, end        : the first and the last fiscal year of the period
        spending, revenue : average spending and revenue over those years (% of GDP)
    """
    # `start, end = PERIODS[period]` unpacks the pair of years
    start, end = PERIODS[period]
    # `period_mean` averages a series from start to end
    spending = period_mean(by_year.Spending, start, end)
    revenue = period_mean(by_year.Revenue, start, end)
    return start, end, spending, revenue
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, federal spending and revenue
def budget_chart(period="FY1950–1969"):
    """Federal spending and revenue (% of GDP), with their averages over one period.

    Draws Fig. 1 (inspired by Fig. 18.1 in Jones): the two lines, the textbook's
    dashed lines at 18 and 20 percent, and the averages of the period as dotted lines.

    Arguments
        period : the name of a period in PERIODS, such as "FY1950–1969"
    Returns
        a Plotly figure
    """
    # Step 1: the averages of the period (budget_averages)
    start, end, spending, revenue = budget_averages(period)
    # Step 2: one line per column, spending in blue and revenue in green
    fig = px.line(
        named,
        x="year",
        y=["Spending", "Revenue"],
        color_discrete_sequence=[BLUE, GREEN],
        labels={
            "year": "Fiscal year",
            "value": "Percentage of GDP",
            "variable": "Series",
        },
        title=(
            f"{period}: spending averaged {spending:.1f}% and revenue "
            f"{revenue:.1f}% of GDP"
        ),
    )
    fig.update_traces(line_width=3)
    # Step 3: the textbook's dashed reference lines; `fig.add_hline` draws a
    # horizontal line across the chart
    for level in [18, 20]:
        fig.add_hline(y=level, line=dict(color="black", width=1, dash="dash"))
    # Step 4: the shaded period and its dotted averages
    add_period_means(fig, by_year, ["Spending", "Revenue"], [BLUE, GREEN], start, end)
    # Step 5: fixed axes, and the legend in the top right corner
    fig.update_xaxes(range=[1930, 2028])
    fig.update_yaxes(range=[0, 46], tickvals=[5, 10, 15, 20, 25, 30, 35, 40, 45])
    fig.update_layout(
        legend=dict(x=0.99, y=0.99, xanchor="right", yanchor="top"),
        legend_title_text="",
    )
    # Step 6: Bolivia's general government, all levels (IMF WEO, calendar
    # years), hidden until clicked in the legend
    spending_bo = bolivia_series("spending", last=2025)
    add_bolivia_line(fig, spending_bo, "Bolivia: spending, all government (IMF)")
    revenue_bo = bolivia_series("revenue", last=2025)
    add_bolivia_line(fig, revenue_bo, "Bolivia: revenue, all government (IMF)", "dash")
    bolivia_legend(fig)                 # in the empty bottom right corner
    return fig
```

```python
# kind: widget
# Fig. 1 with a menu. `interact` calls budget_chart again whenever you choose
# another period in the `Dropdown` menu, and shows the figure it returns. The `;`
# at the end only hides an extra line of text.
interact(
    budget_chart,
    period=Dropdown(options=list(PERIODS), value="FY1950–1969",
                    description="period", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 1 with a precomputed slider for the period
# one picture of Fig. 1 per period; the slider shows one at a time
slider_figure(
    budget_chart,
    "period",
    ["FY1934–1939", "FY1950–1969", "FY1970–1997", "FY1998–2001",
     "FY2002–2025", "FY1975–2024"],     # the periods of the menu
    start="FY1950–1969",
    label="period",
)
```

```python
# kind: model
# The key numbers of Fig. 1, in percent of GDP.
# Step 1: the peak of spending; `.max()` is the largest value and `.idxmax()` its
# row label, the fiscal year
print(
    f"Highest spending: {by_year.Spending.max():.1f}% of GDP "
    f"in FY{by_year.Spending.idxmax()}"
)
print(f"Revenue in FY1944: {by_year.Revenue[1944]:.1f}% of GDP")
print(
    f"Average revenue, FY1934-1939: "
    f"{period_mean(by_year.Revenue, 1934, 1939):.1f}% of GDP"
)
# Step 2: the fiscal years in which revenue reached 20 percent of GDP;
# `.tolist()` turns them into a plain Python list
print(
    "Fiscal years with revenue of 20% of GDP or more:",
    by_year.index[by_year.Revenue >= 20].tolist(),
)
print(
    f"FY2025: spending {by_year.Spending[2025]:.1f}%, "
    f"revenue {by_year.Revenue[2025]:.1f}% of GDP"
)
```

```python
# kind: model
# Load the OECD data: the general government budgets of 42 countries
finance = pd.read_csv(DATA_URL + "gov_finance.csv")
# the last three years of the United States
finance[finance.country == "United States"].tail(3)
```

```python
# kind: model
# The countries of the menu. `.dropna(subset=["revenue"])` drops the rows in
# which revenue is missing, and `sorted(... .unique())` lists every remaining
# country once, in alphabetical order
FINANCE_COUNTRIES = sorted(finance.dropna(subset=["revenue"]).country.unique())


def country_budget(country):
    """The general government spending and revenue of one country (Fig. 1).

    The OECD data of one country, in percent of GDP, for the years with both values.

    Arguments
        country : the country's name, as in FINANCE_COUNTRIES
    Returns
        the country's rows, with the columns renamed Spending and Revenue
    """
    # Step 1: the country's rows; `.dropna(subset=["revenue", "spending"])` drops the
    # years in which one of the two is missing
    rows = finance[finance.country == country].dropna(subset=["revenue", "spending"])
    # Step 2: readable names, which then appear in the legend
    return rows.rename(columns={"spending": "Spending", "revenue": "Revenue"})
```

```python
# kind: drawing
# @title Drawing code: Fig. 1 for any country, general government budgets
# Bolivia (IMF WEO, not OECD), for Bolivian readers: added to the table and to
# the menu (bolivia_budget)
finance = pd.concat(
    [finance[finance.country != "Bolivia"], bolivia_budget()],
    ignore_index=True,
)
if "Bolivia" not in FINANCE_COUNTRIES:
    FINANCE_COUNTRIES = sorted(FINANCE_COUNTRIES + ["Bolivia"])


def budget_by_country(country="United States"):
    """General government spending and revenue (% of GDP, OECD) of one country.

    Draws Fig. 1 for any country (inspired by Fig. 18.1 in Jones), with the
    averages over all its years in the title.

    Arguments
        country : the country's name, as in FINANCE_COUNTRIES
    Returns
        a Plotly figure
    """
    # Step 1: the country's data (country_budget)
    rows = country_budget(country)
    # Step 2: the title reports the averages over all years with data
    title = f"{country}: no OECD data on government revenue and spending"
    if len(rows) > 0:
        title = (
            f"{country}, {rows.year.min()}–{rows.year.max()}: spending averaged "
            f"{rows.Spending.mean():.1f}%, revenue {rows.Revenue.mean():.1f}% of GDP"
        )
    # Step 3: the two lines
    fig = px.line(
        rows,
        x="year",
        y=["Spending", "Revenue"],
        color_discrete_sequence=[BLUE, GREEN],
        labels={"year": "Year", "value": "Percentage of GDP", "variable": "Series"},
        title=title,
    )
    fig.update_traces(line_width=3)
    # Step 4: the same fixed axes for every country, and the legend above the chart
    fig.update_xaxes(range=[1958, 2027])
    fig.update_yaxes(range=[0, 70], tickvals=[10, 20, 30, 40, 50, 60, 70])
    fig.update_layout(
        legend=dict(orientation="h", x=0.99, y=1.02, xanchor="right", yanchor="bottom"),
        legend_title_text="",
    )
    return fig
```

```python
# kind: widget
# Fig. 1 for any country, with a menu of the 38 countries
interact(
    budget_by_country,
    country=Dropdown(options=FINANCE_COUNTRIES, value="United States",
                     description="country", style=WIDE),
);
```

```python
# kind: helper
# @title Helper for the website versions with a country menu (no need to read it)
def dropdown_figure(make_figure, options, start):
    """Precompute make_figure(option) for every option and join them with a menu.

    The website cannot run Python, so a figure with a country menu gets this
    precomputed version (Figs. 1 and 5 for any country).

    Arguments
        make_figure : the function that draws the figure for one option
        options     : the options of the menu, such as the country names
        start       : the option shown first
    Returns
        one Plotly figure with all versions, and a menu that shows one at a time
    """
    # Step 1: draw the figure once for every option
    figures = [make_figure(o) for o in options]
    first = options.index(start)
    # Step 2: copy every trace into one figure; only the start option's are visible
    fig = go.Figure(layout=figures[first].layout)
    owner = []                      # which precomputed figure each trace comes from
    for i, f in enumerate(figures):
        for trace in f.data:
            trace.visible = (i == first)
            # the traces of a "Bolivia" choice are tagged, for the switch ?show=BOL
            if str(options[i]).startswith("Bolivia"):
                trace.meta = "BOL"
            fig.add_trace(trace)
            owner.append(i)
    # Step 3: one menu entry per option: its traces, title, axis, labels and shapes
    buttons = []
    for i, f in enumerate(figures):
        layout = {
            "title": f.layout.title.to_plotly_json(),
            "yaxis.range": f.layout.yaxis.range,
            "annotations": [a.to_plotly_json() for a in f.layout.annotations],
            "shapes": [s.to_plotly_json() for s in f.layout.shapes],
        }
        buttons.append(
            dict(
                label=str(options[i]),
                method="update",
                args=[{"visible": [o == i for o in owner]}, layout],
            )
        )
    # Step 4: the menu sits above the top left corner of the chart
    fig.update_layout(
        updatemenus=[
            dict(
                type="dropdown",
                active=first,
                buttons=buttons,
                x=0,
                y=1.02,
                xanchor="left",
                yanchor="bottom",
            )
        ],
        margin=dict(t=110),
    )
    return fig
```

```python
# kind: website
# @title Website version: general government budgets in 38 countries, country menu
# one precomputed chart per country, joined by a menu
dropdown_figure(budget_by_country, FINANCE_COUNTRIES, start="United States")
```

```python
# kind: model
# Load the federal budget lines of every fiscal year since 1940
budget = pd.read_csv(DATA_URL + "federal_budget.csv")
# the rows from 2023 on, and the columns of Table 18.1's totals
budget[budget.year >= 2023][
    ["year", "release", "gdp_billions", "population_millions", "total_spending",
     "total_revenue", "balance"]
]
```

```python
# kind: model
# The lines of Table 18.1: each column of the file (the key) and its name (the value)
LINES = {
    "total_spending": "Total expenditures",
    "health": "Health (including Medicare)",
    "social_security": "Social Security",
    "defense": "National defense",
    "income_security": "Income security",
    "net_interest": "Net interest",
    "other_spending": "Other spending",
    "total_revenue": "Total revenues",
    "individual_income_tax": "Individual income taxes",
    "social_insurance_tax": "Social insurance and retirement receipts",
    "corporate_income_tax": "Corporate income taxes",
    "other_revenue": "Other revenues",
    "balance": "Budget balance (deficit < 0)",
}


def budget_table(year, release="actual (FY2027 Budget)"):
    """Table 18.1 for one fiscal year: each line in percent of GDP and per person.

    Arguments
        year    : the fiscal year
        release : the OMB release, "actual (FY2027 Budget)" or
                  "estimate (FY2024 Budget)"
    Returns
        a table with one row per line of LINES, in percent of GDP and in dollars
        per person
    """
    # Step 1: the row of that year and release. `&` keeps the rows where both
    # conditions are true, and `.iloc[0]` takes the first of them
    row = budget[(budget.year == year) & (budget.release == release)].iloc[0]
    table = pd.DataFrame({"Percent of GDP": row[list(LINES)].astype(float)})
    # Step 2: dollars per person (per_person); `round(-2)` rounds to the nearest 100
    table["Dollars per person"] = per_person(
        table["Percent of GDP"], row.gdp_billions, row.population_millions
    ).round(-2)
    # Step 3: the readable names as row labels
    return table.rename(index=LINES)
```

```python
# kind: model
# Step 1: the textbook's Table 18.1, in percent of GDP and in dollars per person
book = pd.DataFrame(
    {
        "Textbook 2023, %": [23.9, 6.4, 5.1, 3.1, 3.0, 2.5, 3.9, 18.0, 8.7, 6.3, 2.0,
                             0.9, -5.9],
        "Textbook 2023, dollars": [19100, 5100, 4000, 2400, 2400, 2000, 3100, 14400,
                                   7000, 5000, 1600, 800, -4700],
    },
    index=list(LINES.values()),
)
# Step 2: the OMB estimate the textbook used, the actual 2023 numbers, and 2025
estimate = budget_table(2023, "estimate (FY2024 Budget)")
actual = budget_table(2023)
latest = budget_table(2025)
# Step 3: `pd.concat([...], axis=1)` puts the columns side by side; `.rename(...)`
# gives each column its own name
table = pd.concat(
    [
        book,
        estimate["Percent of GDP"].rename("2023 estimate, %"),
        actual["Percent of GDP"].rename("2023 actual, %"),
        latest["Percent of GDP"].rename("2025, %"),
        latest["Dollars per person"].rename("2025, dollars"),
    ],
    axis=1,
)
table.round(1)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 2: Federal debt and deficits in the United States

```python
# kind: model
# Load the data of Fig. 2: the debt and the budget balance, percent of GDP
debt_deficit = pd.read_csv(DATA_URL + "fig18-2.csv")
debt_deficit[debt_deficit.year.between(1937, 1942)]
```

```python
# kind: model
# The debt ratio with the fiscal years as row labels: the title of Fig. 2 and the
# debt projection of Fig. 6 read their values from it
debt_by_year = debt_deficit.set_index("year").debt_public_gdp_pct
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, the two lines and their labels
# Step 1: the budget balance, a green line on the left axis
fig = px.line(
    debt_deficit,
    x="year",
    y="surplus_gdp_pct",
    labels={"year": "Fiscal year", "surplus_gdp_pct": "Surplus or deficit (% of GDP)"},
    title=(
        f"Federal debt: {debt_by_year[1946]:.1f}% of GDP in FY1946, "
        f"{debt_by_year[2025]:.1f}% in FY2025"
    ),
)
fig.update_traces(line=dict(color=GREEN, width=3), name="Surplus or deficit")
# Step 2: the debt ratio, a blue line. `fig.add_trace(go.Scatter(..., yaxis="y2"))`
# adds a line that uses a second vertical axis
fig.add_trace(
    go.Scatter(
        x=debt_deficit.year,
        y=debt_deficit.debt_public_gdp_pct,
        yaxis="y2",
        name="Debt-GDP ratio",
        line=dict(color=BLUE, width=3),
    )
)
# the dashed line at zero
fig.add_hline(y=0, line=dict(color="black", width=1, dash="dash"))
# Step 3: the names of the two lines. `fig.add_annotation` writes a label at a
# point of the chart; `<br>` starts a new line
fig.add_annotation(
    x=1985,
    y=29,
    text="Debt held by the public, % of GDP (right axis)",
    showarrow=False,
    font=dict(color=BLUE, size=14),
)
# the `;` at the end hides the chart here: the next cell shows it, with its axes
fig.add_annotation(
    x=1966,
    y=-12,
    text="Budget balance, % of GDP<br>(left axis)",
    showarrow=False,
    font=dict(color=GREEN, size=14),
);
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, the two vertical axes
# Bolivia (IMF), hidden until clicked in the legend: its budget balance on the
# left axis and its gross debt on the right axis. Only Bolivia's lines are in
# the legend, inside the bottom right corner
fig.update_traces(showlegend=False)
balance_bo = bolivia_series("balance", last=2025)
add_bolivia_line(fig, balance_bo, "Bolivia: budget balance (IMF, left axis)")
debt_bo = bolivia_series("gross_debt_history")
add_bolivia_line(fig, debt_bo, "Bolivia: gross debt (IMF, right axis)", "dash", "y2")
mark_lone_points(fig)                   # the lone 1953 value gets a dot
legend_inside(fig, x=0.99, y=0.01, xanchor="right", yanchor="bottom")
# In `update_layout`, `yaxis2=dict(overlaying="y", side="right", ...)` puts the
# second axis on the right, over the same plot. The ranges put the zeros of both
# axes at the same height, so the dashed line marks zero on both.
fig.update_layout(
    showlegend=True,
    hovermode="x unified",
    yaxis=dict(
        title="Surplus or deficit (% of GDP)",
        range=[-32, 48],
        tickvals=[-30, -20, -10, 0, 10],
    ),
    yaxis2=dict(
        title="Debt-GDP ratio (%)",
        overlaying="y",
        side="right",
        range=[-80, 120],
        tickvals=[0, 20, 40, 60, 80, 100, 120],
        showgrid=False,
    ),
)
fig.update_xaxes(range=[1930, 2028])
fig.show()
```

```python
# kind: model
# Step 1: load Fig. 6's file and join it to Fig. 2's.
# `merge(..., on="year")` joins two tables row by row, matching the years; rows
# whose year is missing in one of them are dropped, so the result starts in FY1950
projections = pd.read_csv(DATA_URL + "fig18-6.csv")
history = debt_deficit.merge(projections[projections.projection == 0], on="year")
# Step 2: the primary deficit (spending excluding interest minus revenue), and the
# interest paid (the total deficit minus the primary deficit)
history["primary_deficit"] = history.spending_ex_interest - history.revenue
history["net_interest"] = -history.surplus_gdp_pct - history.primary_deficit
# Step 3: the years of the textbook's Exercise 3
years = history.set_index("year")
years.loc[
    [1985, 1999, 2006, 2010, 2025],
    ["surplus_gdp_pct", "primary_deficit", "net_interest"],
].round(2)
```

```python
# kind: model
# The change in the debt ratio over four episodes, split as in equation (6)
EPISODES = [(1950, 1974), (1981, 1993), (2001, 2008), (2007, 2025)]
for start, end in EPISODES:
    change, from_deficits, rest = debt_change_parts(
        years.debt_public_gdp_pct, years.primary_deficit, start, end
    )
    # `:+6.1f`: a sign and one decimal, six characters wide, so the columns line up
    print(
        f"FY{start}-{end}: debt ratio {change:+6.1f} points = primary deficits "
        f"{from_deficits:+6.1f} + interest minus growth {rest:+6.1f}"
    )
```

```python
# kind: model
# Load the IMF's gross debt: one row per country and year
gross = pd.read_csv(DATA_URL + "gross_debt.csv")
gross.head(3)
```

```python
# kind: drawing
# @title Drawing code: Figs. 2, 4 and 8, country colors and the title text
# 48 distinct colors: `px.colors.qualitative.Dark24` is a list of 24 colors, and
# `+` joins two lists
PALETTE = px.colors.qualitative.Dark24 + px.colors.qualitative.Light24


def country_colors(names, fixed):
    """One fixed color per country, so that a country keeps its color.

    A country keeps its color when we add or remove other countries (Figs. 2, 4
    and 8 for any countries).

    Arguments
        names : the names of all countries of a chart
        fixed : the countries whose colors are given, such as the textbook's
    Returns
        a dictionary with one color per country
    """
    colors = {}
    # Bolivia gets its own color, so that the other countries keep theirs
    others = []
    for name in sorted(names):
        if name != "Bolivia":
            others.append(name)
    colors["Bolivia"] = BOLIVIA_COLOR
    # `enumerate` numbers the countries as the loop runs (0, 1, 2, ...), and
    # `i % len(PALETTE)` is the remainder of the division, which starts again at 0
    # when the colors run out
    for i, name in enumerate(others):
        colors[name] = PALETTE[i % len(PALETTE)]
    # `colors.update(fixed)` overwrites some entries of the dictionary: the
    # textbook's countries keep the colors of the book
    colors.update(fixed)
    return colors


def latest_text(data, column, time):
    """The latest value of each chosen country, for the title of a chart.

    Highest first; with 3 or more countries, only the maximum and the minimum.

    Arguments
        data   : the rows of the chosen countries
        column : the column to report, such as "gross_debt"
        time   : the time column, "year"
    Returns
        the text for the title, such as "latest: max ..., min ..."
    """
    # Step 1: nothing to report without countries
    if len(data) == 0:
        return "choose at least one country"
    # Step 2: `.groupby("country").tail(1)` keeps the last row of each country;
    # then we sort them, the highest value first
    last = data.sort_values(time).groupby("country").tail(1)
    last = last.sort_values(column, ascending=False)
    # Step 3: `.iloc[[0, -1]]` keeps the first and the last row: the max and the min
    words = ["", ""]
    if len(last) > 2:
        last, words = last.iloc[[0, -1]], ["max ", "min "]
    # Step 4: one piece of text per country; `for i, (_, row) in enumerate(...)`
    # numbers the rows that `.iterrows()` hands over one at a time
    parts = []
    for i, (_, row) in enumerate(last.iterrows()):
        parts.append(f"{words[i]}{row.country} {row[column]:.1f}")
    return "latest: " + ", ".join(parts)
```

```python
# kind: drawing
# @title Drawing code: Fig. 2 for any countries, gross government debt
# Bolivia (same IMF database), for Bolivian readers: added to the table
gross = with_bolivia(gross, "gross_debt", "gross_debt_history")
# one fixed color per country; the United States keeps the textbook's blue
GROSS_COLORS = country_colors(gross.country.unique(), {"United States": BLUE})


def gross_debt_chart(countries=("United States",)):
    """General government gross debt (percent of GDP, IMF) of the chosen countries.

    Draws Fig. 2 for any countries (inspired by Fig. 18.2 in Jones).

    Arguments
        countries : a tuple of country names, such as ("United States", "Japan")
    Returns
        a Plotly figure
    """
    # Step 1: the rows of the chosen countries; `.isin(countries)` is true for the
    # rows whose country is in the tuple
    chosen = gross[gross.country.isin(countries)]
    # Step 2: two fixed sizes for each axis
    top, start = 150, 1900
    if chosen.gross_debt.max() > 150:
        top = 300                   # a second, fixed scale for the most indebted
    if chosen.year.min() < 1900:
        start = 1800                # some series start in the 19th century
    # Step 3: one line per country, in its own color
    fig = px.line(
        chosen,
        x="year",
        y="gross_debt",
        color="country",
        hover_name="country",
        color_discrete_map=GROSS_COLORS,
        range_x=[start, 2027],
        range_y=[0, top],
        labels={
            "year": "Year",
            "gross_debt": "Percentage of GDP",
            "country": "Country",
        },
        title="Gross debt, % of GDP, " + latest_text(chosen, "gross_debt", "year"),
    )
    # Step 4: `list(range(50, top + 1, 50))` is the list of ticks 50, 100, ... up to
    # top: no 0 next to the first year
    fig.update_yaxes(tickvals=list(range(50, top + 1, 50)))
    fig.update_layout(legend_title_text="")
    # Step 5: Bolivia's lone 1953 value (before its gap) gets a dot
    return mark_lone_points(fig)
```

```python
# kind: widget
# Fig. 2 for any countries. `SelectMultiple` is a list in which you can pick
# several entries: hold Ctrl (Cmd on a Mac) and click. The function then receives
# a tuple of names, such as ("United States", "Japan").
interact(
    gross_debt_chart,
    countries=SelectMultiple(options=sorted(gross.country.unique()),
                             value=("United States",), rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: helper
# @title Helper for the multi-country website figures (no need to read it)
G7 = ["Canada", "France", "Germany", "Italy", "Japan", "United Kingdom",
      "United States"]


def legend_menu(fig, data, shown):
    """Website version of a multi-country chart: a legend and group buttons.

    The countries in `shown` are drawn, every other country is one click away in the
    legend, and buttons show a group (the textbook's countries, the G7, a region,
    all). Traces that are not countries, such as averages, always stay visible.
    Used for Figs. 2, 4 and 8 for any countries.

    Arguments
        fig   : the chart with every country
        data  : the data table, with the columns country and region
        shown : the countries drawn at first
    Returns
        the same figure, with the buttons
    """
    # Step 1: the groups of the buttons: the textbook's countries, the G7, each
    # region and all countries
    countries = set(data.country)
    groups = {"Textbook": list(shown), "G7": G7}
    for region in sorted(data.region.unique()):
        groups[region] = list(data[data.region == region].country.unique())
    groups["All"] = list(countries)
    # Step 2: only the countries in `shown` are drawn; "legendonly" keeps the
    # others in the legend, one click away
    for trace in fig.data:
        if trace.name in countries and trace.name not in shown:
            trace.visible = "legendonly"
    # Step 3: one button per group: it draws the group's countries and every trace
    # that is not a country
    buttons = []
    for label, members in groups.items():
        visible = []
        for trace in fig.data:
            visible.append(
                True if trace.name not in countries or trace.name in members
                else "legendonly"
            )
        buttons.append(
            dict(label=label, method="restyle", args=[{"visible": visible}])
        )
    # Step 4: the buttons in one row above the top left corner of the chart
    fig.update_layout(
        updatemenus=[
            dict(
                type="buttons",
                direction="right",
                buttons=buttons,
                x=0,
                y=1.02,
                xanchor="left",
                yanchor="bottom",
                pad=dict(r=4, t=0),
            )
        ],
        margin=dict(t=120),
    )
    return fig
```

```python
# kind: website
# @title Website version: gross government debt in 48 countries (buttons and legend)
# Step 1: every country in one chart, on a taller canvas for the long legend
fig = gross_debt_chart(tuple(gross.country.unique()))
fig.update_layout(
    title="Gross government debt in 48 countries, percent of GDP (IMF)",
    height=560,
)
# Step 2: draw the United States; the buttons and the legend add the others
legend_menu(fig, gross, ["United States"])
# Step 3: Bolivia, tagged for the page switch ?show=BOL, waits in the legend
hide_bolivia(fig)
```

```python
# kind: model
# Your turn: try it here

```

## Spending and debt around the world

### Fig. 3: Government spending around the world, 2019

```python
# kind: model
# Load the data of Fig. 3: general government spending in 2019 and 2024
spending = pd.read_csv(DATA_URL + "fig18-3.csv")
spending
```

```python
# kind: model
# Step 1: `melt` stacks the two year columns into one column of values, with a
# new column, year, that says which year each value belongs to
bars = spending.melt(
    id_vars=["iso3", "country"],
    value_vars=["gov_spending_2019", "gov_spending_2024"],
    var_name="year",
    value_name="gov_spending",
)
# Step 2: readable names for the two years
bars["year"] = bars.year.map(
    {"gov_spending_2019": "2019 (textbook year)", "gov_spending_2024": "2024 (latest)"}
)
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, government spending in six countries
# Step 1: one bar per country and year. `barmode="group"` puts the bars of the two
# years side by side
fig = px.bar(
    bars,
    x="country",
    y="gov_spending",
    color="year",
    barmode="group",
    hover_name="country",
    color_discrete_sequence=[GREEN, LIGHT_BLUE],
    range_y=[0, 62],
    labels={"country": "Country", "gov_spending": "Percentage of GDP", "year": "Year"},
    title=(
        "General government spending: from 32% of GDP in Korea to 55% in France "
        "(2019)"
    ),
)
# Step 2: `texttemplate="%{y:.1f}"` writes each bar's value above it
fig.update_traces(texttemplate="%{y:.1f}", textposition="outside")
# Step 3: Bolivia's bars (IMF WEO), hidden until clicked in the legend;
# `offsetgroup` puts each one in the place of its year's bars
for year, color in [("2019 (textbook year)", GREEN), ("2024 (latest)", LIGHT_BLUE)]:
    fig.add_trace(
        go.Bar(
            x=["Bolivia"],
            y=[bolivia_series("spending")[int(year[:4])]],
            name=f"Bolivia, {year[:4]} (IMF)",
            offsetgroup=year,
            marker=dict(color=color, line=dict(color=BOLIVIA_COLOR, width=2)),
            texttemplate="%{y:.1f}",
            textposition="outside",
        )
    )
hide_bolivia(fig)
fig.update_layout(
    legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top"),
    legend_title_text="",
)
fig.show()
```

```python
# kind: model
# Step 1: the textbook's bars for 2019, percent of GDP
textbook = pd.Series(
    {"S. Korea": 33.9, "Japan": 38.9, "U.S.": 38.4, "U.K.": 40.8, "Sweden": 49.1,
     "France": 55.3}
)
# Step 2: today's values for 2019 next to them, and the revision
compare = spending.set_index("country")[["gov_spending_2019"]]
compare["textbook"] = textbook
compare["revision"] = compare.gov_spending_2019 - compare.textbook
compare.round(1)
```

```python
# kind: model
# Step 1: load the 38 OECD countries; 2025 has data for only 26 countries so far
oecd = pd.read_csv(DATA_URL + "gov_spending.csv")
oecd = oecd[oecd.year <= 2024]
EURO_FOUR = ["FRA", "DEU", "ITA", "ESP"]        # the textbook's euro-area examples
# Step 2: three groups of countries, one color each. `oecd.iso3.isin(EURO_FOUR)`
# is true for the rows whose code is in the list, and `oecd.loc[rows, "group"] = ...`
# changes the column group in those rows only
oecd["group"] = "Other OECD"
oecd.loc[oecd.iso3.isin(EURO_FOUR), "group"] = "France, Germany, Italy, Spain"
oecd.loc[oecd.iso3 == "USA", "group"] = "United States"
# Step 3: the countries in their 2019 order, from the smallest government.
# `.sort_values(...)` sorts a table, and `.tolist()` turns a column into a list
order = oecd[oecd.year == 2019].sort_values("gov_spending").country.tolist()
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, all OECD countries, 2007 to 2024
# Step 1: Bolivia (IMF WEO, not OECD), for Bolivian readers: its own group,
# hidden until clicked in the legend, at the right end of the chart
spending_bo = bolivia_series("spending", last=2024).loc[2007:]
bolivia_bars = pd.DataFrame({
    "country": "Bolivia",
    "year": spending_bo.index,
    "gov_spending": spending_bo.values,
    "group": "Bolivia (IMF)",
})
# Step 2: one bar per country. `animation_frame="year"` draws one chart per year
# and adds a play button and a slider; `category_orders` fixes the order of the
# countries on the x-axis
fig = px.bar(
    pd.concat([oecd, bolivia_bars], ignore_index=True),
    x="country",
    y="gov_spending",
    color="group",
    animation_frame="year",
    hover_name="country",
    category_orders={"country": order},
    range_y=[0, 65],
    color_discrete_map={
        "United States": BLUE,
        "France, Germany, Italy, Spain": TEAL,
        "Other OECD": GRAY,
        "Bolivia (IMF)": BOLIVIA_COLOR,
    },
    labels={
        "country": "Country",
        "gov_spending": "Percentage of GDP",
        "group": "Group",
        "year": "Year",
    },
    title="General government spending in the 38 OECD countries (in the 2019 order)",
)
hide_bolivia(fig)
# Step 3: the legend in the top left corner, and slanted country names
fig.update_layout(
    legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top"),
    legend_title_text="",
    xaxis_title=None,
    xaxis_tickangle=-60,
    height=600,
)
# Step 4: room for the slanted country names above the slider and the play button
fig.layout.sliders[0].pad.t = 100
fig.layout.updatemenus[0].pad.t = 110
fig.show()
```

```python
# kind: model
# Step 1: the U.S. in 2019, and its rank; `.rank()` numbers the values from the
# smallest (1) up
in_2019 = oecd[oecd.year == 2019]
print(
    f"U.S. 2019: {in_2019[in_2019.iso3 == 'USA'].gov_spending.iloc[0]:.1f}%, the "
    f"{int(in_2019.gov_spending.rank()[in_2019.iso3 == 'USA'].iloc[0])}th lowest of "
    f"{len(in_2019)} countries"
)
# Step 2: the average of the four euro-area countries in 2019 and in 2024
for year in [2019, 2024]:
    four = oecd[(oecd.year == year) & oecd.iso3.isin(EURO_FOUR)]
    print(
        f"{year}: average of France, Germany, Italy and Spain "
        f"{four.gov_spending.mean():.1f}%"
    )
# Step 3: Denmark, France and Sweden in 2019; `.to_string(index=False)` prints
# the table without its row labels
print(
    in_2019[in_2019.iso3.isin(["DNK", "FRA", "SWE"])][["country", "gov_spending"]]
    .to_string(index=False)
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 4: Debt-GDP ratios around the world

```python
# kind: model
# Load the data of Fig. 4: the net government debt of five countries, % of GDP
net_debt = pd.read_csv(DATA_URL + "fig18-4.csv")
net_debt.head(3)
```

```python
# kind: model
# Step 1: the names of the legend, for each column of the file
COUNTRIES = {
    "italy": "Italy",
    "japan": "Japan",
    "usa": "U.S.",
    "uk": "U.K.",
    "germany": "Germany",
    "japan_eo": "Japan, 1995–2005 (Economic Outlook)",
}
# Step 2: one long table, one row per country and year; `.dropna()` drops the
# missing years, such as those before a series starts
long = net_debt.rename(columns=COUNTRIES).melt(
    id_vars="year", var_name="country", value_name="net_debt"
).dropna()
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, net government debt in five countries
# Step 1: one line per country, in the textbook's colors
fig = px.line(
    long,
    x="year",
    y="net_debt",
    color="country",
    hover_name="country",
    range_y=[0, 175],
    color_discrete_map={
        "Italy": GREEN,
        "Japan": ORANGE,
        "U.S.": BLUE,
        "U.K.": LIGHT_BLUE,
        "Germany": DARK_TEAL,
        "Japan, 1995–2005 (Economic Outlook)": ORANGE,
    },
    labels={"year": "Year", "net_debt": "Percentage of GDP", "country": "Country"},
    title="Net government debt rose in four of the five countries after 2007",
)
fig.update_traces(line_width=3)
# Step 2: Japan's Economic Outlook series as a dotted line; `selector` picks the
# trace with that name
fig.update_traces(
    selector=dict(name="Japan, 1995–2005 (Economic Outlook)"),
    line_dash="dot",
)
# Bolivia's net debt (IMF WEO), hidden until clicked in the legend
net_debt_bo = bolivia_series("net_debt", last=2025)
add_bolivia_line(fig, net_debt_bo, "Bolivia (IMF)")
bolivia_legend(fig)                     # in the empty bottom right corner
# Step 3: fixed axes, and the legend in one row above the lines
fig.update_xaxes(range=[1994, 2026.5])
fig.update_yaxes(tickvals=[20, 40, 60, 80, 100, 120, 140, 160])
fig.update_layout(
    legend=dict(orientation="h", x=0.01, y=0.99, xanchor="left", yanchor="top"),
    legend_title_text="",
)
fig.show()
```

```python
# kind: model
# Japan's two series, and Italy and Germany in 2021, in percent of GDP
debt_table = net_debt.set_index("year")
print(
    f"Japan, Economic Outlook series: 1995 {debt_table.japan_eo[1995]:.1f}%, "
    f"2005 {debt_table.japan_eo[2005]:.1f}%"
)
# the peak of the balance-sheet series and its year (`.idxmax()`)
print(
    f"Japan, balance sheets: 2021 {debt_table.japan[2021]:.1f}%, peak "
    f"{debt_table.japan.max():.1f}% in {debt_table.japan.idxmax()}, "
    f"2023 {debt_table.japan[2023]:.1f}%"
)
print(
    f"Italy 2021: {debt_table.italy[2021]:.1f}%   "
    f"Germany 2021: {debt_table.germany[2021]:.1f}%"
)
```

```python
# kind: model
# Load the OECD net debt of 39 countries: one row per country and year
world_debt = pd.read_csv(DATA_URL + "net_debt.csv")
# the textbook's five countries, drawn first
BOOK_FIVE = ("Germany", "Italy", "Japan", "United Kingdom", "United States")
```

```python
# kind: drawing
# @title Drawing code: Fig. 4 for any countries, net government debt
# Bolivia (IMF WEO, not OECD), for Bolivian readers: added to the table
world_debt = with_bolivia(world_debt, "net_debt", "net_debt")
# one fixed color per country; the textbook's five keep the textbook's colors
NET_COLORS = country_colors(
    world_debt.country.unique(),
    {
        "Italy": GREEN,
        "Japan": ORANGE,
        "United States": BLUE,
        "United Kingdom": LIGHT_BLUE,
        "Germany": DARK_TEAL,
    },
)


def net_debt_chart(countries=BOOK_FIVE):
    """Net government debt (percent of GDP, OECD) of the chosen countries.

    Draws Fig. 4 for any countries (inspired by Fig. 18.4 in Jones).

    Arguments
        countries : a tuple of country names, such as BOOK_FIVE
    Returns
        a Plotly figure
    """
    # Step 1: the rows of the chosen countries
    chosen = world_debt[world_debt.country.isin(countries)]
    # Step 2: the textbook's scale, or a wider fixed one when a country leaves it
    low, high = 0, 175
    if chosen.net_debt.min() < 0 or chosen.net_debt.max() > 175:
        low, high = -100, 200       # a wider fixed scale, also for negative net debt
    if chosen.net_debt.min() < -100:
        low = -450                  # Norway owns more than four years of GDP
    # Step 3: one line per country, and a black line at zero
    fig = px.line(
        chosen,
        x="year",
        y="net_debt",
        color="country",
        hover_name="country",
        color_discrete_map=NET_COLORS,
        range_x=[1994, 2026.5],
        range_y=[low, high],
        labels={"year": "Year", "net_debt": "Percentage of GDP", "country": "Country"},
        title="Net debt, % of GDP, " + latest_text(chosen, "net_debt", "year"),
    )
    fig.update_traces(line_width=3)
    fig.add_hline(y=0, line=dict(color="black", width=1))
    fig.update_layout(legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 4 for any countries: hold Ctrl (Cmd on a Mac) and click to pick several
interact(
    net_debt_chart,
    countries=SelectMultiple(options=sorted(world_debt.country.unique()),
                             value=BOOK_FIVE, rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: net government debt in 39 countries (buttons and legend)
# Step 1: every country in one chart, on a taller canvas for the long legend
fig = net_debt_chart(tuple(world_debt.country.unique()))
fig.update_layout(
    title="Net government debt in 39 countries, percent of GDP (OECD)",
    height=560,
)
# Step 2: draw the textbook's five; the buttons and the legend add the others
legend_menu(fig, world_debt, list(BOOK_FIVE))
# Step 3: Bolivia, tagged for the page switch ?show=BOL, waits in the legend
hide_bolivia(fig)
```

```python
# kind: model
# Your turn: try it here

```

## Deficits and private investment

### Fig. 5: U.S. private investment and the budget deficit

```python
# kind: model
# Load the data of Fig. 5: investment and government saving, percent of GDP
saving = pd.read_csv(DATA_URL + "fig18-5.csv")
saving.head(3)
```

```python
# kind: model
# Step 1: readable names, which then appear in the legend
named_saving = saving.rename(
    columns={"investment_share": "Investment", "gov_saving_share": "Government saving"}
)
# Step 2: private plus foreign saving, equation (9): investment minus government
# saving
named_saving["Private + foreign saving"] = private_and_foreign_saving(
    named_saving.Investment, named_saving["Government saving"]
)
saving_by_year = named_saving.set_index("year")
# Step 3: the two periods of the buttons
SPLITS = {"1960–1979": (1960, 1979), "1980–2025": (1980, 2025)}


def saving_averages(period):
    """Average investment and government saving over one period (Fig. 5).

    The averages, in percent of GDP, that the dotted lines and the title of Fig. 5
    report.

    Arguments
        period : "1960–1979" or "1980–2025", a key of SPLITS
    Returns
        start, end : the first and the last year of the period
        I, S       : average investment and government saving (% of GDP)
    """
    start, end = SPLITS[period]
    # the averages of the two series over those years (period_mean)
    I = period_mean(saving_by_year.Investment, start, end)
    S = period_mean(saving_by_year["Government saving"], start, end)
    return start, end, I, S
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, investment and government saving
def saving_chart(period="1980–2025"):
    """Investment and government saving (% of GDP), with their period averages.

    Draws Fig. 5 (inspired by Fig. 18.5 in Jones). Private plus foreign saving is a
    third, dashed line, hidden until you click its name in the legend.

    Arguments
        period : "1960–1979" or "1980–2025", a key of SPLITS
    Returns
        a Plotly figure
    """
    # Step 1: the averages of the period (saving_averages)
    start, end, I, S = saving_averages(period)
    # Step 2: the three lines
    fig = px.line(
        named_saving,
        x="year",
        y=["Investment", "Government saving", "Private + foreign saving"],
        color_discrete_sequence=[BLUE, GREEN, GRAY],
        range_y=[-15, 35],
        labels={"year": "Year", "value": "Percentage of GDP", "variable": "Series"},
        title=(
            f"{period}: investment averaged {I:.1f}%, government saving "
            f"{S:.1f}% of GDP"
        ),
    )
    fig.update_traces(line_width=3)
    # Step 3: private + foreign saving is dashed, and hidden at first ("legendonly")
    fig.update_traces(
        selector=dict(name="Private + foreign saving"),
        visible="legendonly",
        line_dash="dash",
    )
    # Step 4: the dashed zero line, and the shaded period with its dotted averages
    fig.add_hline(y=0, line=dict(color="black", width=1, dash="dash"))
    add_period_means(fig, saving_by_year, ["Investment", "Government saving"],
                     [BLUE, GREEN], start, end)
    # Step 5: a fixed axis, and the legend in a box on the left
    fig.update_xaxes(range=[1959, 2026.5])
    fig.update_layout(
        legend=dict(
            x=0.01,
            y=0.57,
            xanchor="left",
            yanchor="top",
            bgcolor="rgba(255,255,255,0.8)",
        ),
        legend_title_text="",
    )
    # Step 6: Bolivia (World Bank and IMF), hidden until clicked in the legend:
    # its investment includes public investment (a proxy), and its budget
    # balance covers all levels of government
    investment_bo = bolivia_series("investment")
    add_bolivia_line(fig, investment_bo, "Bolivia: investment, all (proxy)")
    balance_bo = bolivia_series("balance", last=2025)
    add_bolivia_line(fig, balance_bo, "Bolivia: budget balance (IMF)", "dash")
    # their legend sits in the empty top left corner
    bolivia_legend(fig, x=0.01, y=0.99, xanchor="left", yanchor="top")
    return fig
```

```python
# kind: widget
# Fig. 5 with buttons: `ToggleButtons` shows each option as a button
interact(
    saving_chart,
    period=ToggleButtons(options=list(SPLITS), value="1980–2025",
                         description="averages over"),
);
```

```python
# kind: website
# @title Website version: Fig. 5 with a precomputed slider for the period
# one picture of Fig. 5 per period
slider_figure(
    saving_chart,
    "period",
    ["1960–1979", "1980–2025"],
    start="1980–2025",
    label="averages over",
)
```

```python
# kind: model
# Step 1: the correlations. `.diff()` takes the change from the previous year, and
# `a.corr(b)` is the correlation of two Series
I, S = saving_by_year.Investment, saving_by_year["Government saving"]
print(f"Correlation of the levels:            {I.corr(S):.2f}")
print(f"Correlation of the changes each year: {I.diff().corr(S.diff()):.2f}")
# Step 2: the averages before and after 1980
for start, end in SPLITS.values():
    print(
        f"{start}-{end}: investment {period_mean(I, start, end):.2f}%, "
        f"government saving {period_mean(S, start, end):.2f}%, "
        f"private + foreign saving "
        f"{period_mean(saving_by_year['Private + foreign saving'], start, end):.2f}%"
    )
```

```python
# kind: model
# The countries of the menu: those with a budget balance and private investment
BALANCE_COUNTRIES = sorted(
    finance.dropna(subset=["balance", "private_investment"]).country.unique()
)


def investment_and_balance(country):
    """Private investment and the budget balance of one country, and their correlation.

    The OECD data of one country, in percent of GDP, and the correlation of the
    yearly changes, as in the key numbers of Fig. 5.

    Arguments
        country : the country's name, as in BALANCE_COUNTRIES
    Returns
        rows : the country's years with both values, with the columns renamed
               "Private investment" and "Budget balance"
        corr : the correlation of the yearly changes of the two series
    """
    # Step 1: the country's years with both values, with readable names
    rows = finance[finance.country == country].dropna(
        subset=["balance", "private_investment"]
    )
    rows = rows.rename(
        columns={
            "private_investment": "Private investment",
            "balance": "Budget balance",
        }
    )
    # Step 2: the correlation of the yearly changes
    corr = rows["Private investment"].diff().corr(rows["Budget balance"].diff())
    return rows, corr
```

```python
# kind: drawing
# @title Drawing code: Fig. 5 for any country, investment and the budget balance
def crowding_out_chart(country="United States"):
    """Private investment and the general government budget balance (% of GDP).

    Draws Fig. 5 for any country (inspired by Fig. 18.5 in Jones), with the
    correlation of the yearly changes in the title.

    Arguments
        country : the country's name, as in BALANCE_COUNTRIES
    Returns
        a Plotly figure
    """
    # Step 1: the country's data and the correlation (investment_and_balance)
    rows, corr = investment_and_balance(country)
    # Step 2: a fixed scale, and a second, wider fixed one for the extreme years
    low, high = -20, 35
    if rows["Budget balance"].min() < -18 or rows["Private investment"].max() > 33:
        low, high = -35, 55
    # Step 3: the two lines
    fig = px.line(
        rows,
        x="year",
        y=["Private investment", "Budget balance"],
        color_discrete_sequence=[BLUE, GREEN],
        range_x=[1968, 2027],
        range_y=[low, high],
        labels={"year": "Year", "value": "Percentage of GDP", "variable": "Series"},
        title=(
            f"{country}, {rows.year.min()}–{rows.year.max()}: correlation of the "
            f"yearly changes {corr:.2f}"
        ),
    )
    fig.update_traces(line_width=3)
    # Bolivia: total investment (World Bank), public and private, stands in for
    # private investment, which Bolivia does not publish
    if country == "Bolivia":
        fig.update_traces(
            name="Investment, public and private (proxy)",
            selector=dict(name="Private investment"),
        )
    # Step 4: the dashed zero line, and the legend above the chart
    fig.add_hline(y=0, line=dict(color="black", width=1, dash="dash"))
    fig.update_layout(
        legend=dict(orientation="h", x=0.99, y=1.02, xanchor="right", yanchor="bottom"),
        legend_title_text="",
    )
    return fig
```

```python
# kind: widget
# Fig. 5 for any country, with a menu of the 36 countries
interact(
    crowding_out_chart,
    country=Dropdown(options=BALANCE_COUNTRIES, value="United States",
                     description="country", style=WIDE),
);
```

```python
# kind: website
# @title Website version: investment and the budget balance in 36 countries (menu)
# one precomputed chart per country, joined by a menu
dropdown_figure(crowding_out_chart, BALANCE_COUNTRIES, start="United States")
```

```python
# kind: model
# Your turn: try it here

```

## The fiscal problem of the twenty-first century

### Fig. 6: U.S. federal spending and revenues, 1950–2075

```python
# kind: model
# The last three years of Fig. 6's file (loaded for the key numbers of Fig. 2)
projections.tail(3)
```

```python
# kind: model
# Step 1: the three series of Fig. 6, and their names in the chart
SERIES = {
    "revenue": "Revenues",
    "spending_ex_interest": "Spending excluding interest",
    "ss_medicare_medicaid": "Social Security, Medicare, Medicaid",
}
# Step 2: the textbook's CBO 2002 projections, read from its figure every ten years
cbo_2002 = pd.DataFrame(
    {
        "year": [2010, 2020, 2030, 2040, 2050, 2060, 2070, 2075],
        "Revenues": [19.2, 19.0, 19.0, 19.0, 19.0, 19.0, 19.0, 19.0],
        "Spending excluding interest": [16.5, 18.5, 21.0, 22.7, 23.7, 25.2, 27.2, 28.2],
        "Social Security, Medicare, Medicaid": [8.8, 11.3, 13.9, 15.5, 16.5, 18.0,
                                                20.0, 21.1],
    }
)
# Step 3: one long table of actual data and CBO projection (actual_and_projection)
lines = actual_and_projection(projections, SERIES)
lines.head(3)
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, the actual and the projected lines
# Step 1: one color per series
COLORS_6 = {
    "Revenues": GREEN,
    "Spending excluding interest": DARK_TEAL,
    "Social Security, Medicare, Medicaid": BLUE,
}
# Step 2: the entitlement share of FY2025, for the title
entitlements_2025 = lines[
    (lines.year == 2025) & (lines.series == SERIES["ss_medicare_medicaid"])
].percent.iloc[0]
# Step 3: one line per series, solid for actual data and dashed for the projection
fig = px.line(
    lines,
    x="year",
    y="percent",
    color="series",
    line_dash="segment",
    hover_name="series",
    color_discrete_map=COLORS_6,
    line_dash_map={"actual": "solid", "CBO projection": "dash"},
    labels={
        "year": "Fiscal year",
        "percent": "Percentage of GDP",
        "series": "Series",
        "segment": "Data",
    },
    title=(
        f"Entitlements: {projections.ss_medicare_medicaid.iloc[0]:.1f}% of GDP "
        f"in 1950, {entitlements_2025:.1f}% in 2025, "
        f"{projections.ss_medicare_medicaid.iloc[-1]:.1f}% projected for 2056"
    ),
)
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, the CBO 2002 markers and the axes
# Step 1: one legend entry per series (one_legend_entry), and thicker lines
one_legend_entry(fig)
fig.update_traces(line_width=3)
# Step 2: the textbook's CBO 2002 projections as x markers, with one legend entry
for name, color in COLORS_6.items():
    fig.add_trace(
        go.Scatter(
            x=cbo_2002.year,
            y=cbo_2002[name],
            mode="markers",
            marker=dict(color=color, size=9, symbol="x"),
            name="CBO 2002 (textbook)",
            legendgroup="2002",
            showlegend=(name == "Revenues"),
        )
    )
# Step 3: Bolivia (IMF WEO, all levels of government), hidden until clicked in
# the legend; dashed after 2025, the IMF projection
add_bolivia_projection(fig, "revenue", "Bolivia: revenue (IMF)", "#8c1c13")
add_bolivia_projection(fig, "spending_ex_interest", "Bolivia: spending excl. interest")
bolivia_legend(fig)                     # in the empty bottom right corner
# Step 4: the gray band marks the projected years; fixed axes
fig.add_vrect(x0=2025, x1=2056, fillcolor=GRAY, opacity=0.12, line_width=0)
fig.update_xaxes(range=[1945, 2080])
fig.update_yaxes(range=[0, 31], tickvals=[5, 10, 15, 20, 25, 30])
fig.update_layout(
    # a transparent legend: Bolivia's lines of 1981-1983 show through it
    legend=dict(
        x=0.01,
        y=0.99,
        xanchor="left",
        yanchor="top",
        bgcolor="rgba(0,0,0,0)",
    ),
    legend_title_text="",
)
fig.show()
```

```python
# kind: model
# Step 1: CBO's projected years and their primary deficits, FY2026-2056
cbo = projections[projections.projection == 1]
cbo_deficits = (cbo.spending_ex_interest - cbo.revenue).tolist()
# Step 2: the starting point, the debt ratio of FY2025, and the history to draw
b_2025 = debt_by_year[2025]
debt_history = debt_deficit[debt_deficit.year >= 1940]


def projected_debt(i, g, cut):
    """The debt ratio after FY2025 under CBO's primary deficits minus a cut.

    Equation (5), applied once a year from FY2026 to FY2056 (debt_ratio_path), with
    the primary deficit of every year lowered by the same cut.

    Arguments
        i   : nominal interest rate on the debt, in percent
        g   : growth rate of nominal GDP, in percent
        cut : the cut in the primary deficit of every year, in percent of GDP
    Returns
        deficits : the primary deficit of each year after the cut (% of GDP)
        path     : the debt ratio at the end of each year (% of GDP)
    """
    # Step 1: the deficits after the cut, by raising taxes or cutting spending
    deficits = []
    for d in cbo_deficits:
        deficits.append(d - cut)
    # Step 2: equation (5) year by year; the rates in percent become decimals
    path = debt_ratio_path(b_2025, i / 100, g / 100, deficits)
    return deficits, path
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, the debt projection to FY2056
def debt_projection(i=4.0, g=4.0, cut=0.0):
    """The debt ratio up to FY2025, and its projection to FY2056.

    Draws the debt projection of Fig. 6 (inspired by the discussion of Fig. 18.6 in
    Jones): the history as a solid line, the projection as a dashed line.

    Arguments
        i   : nominal interest rate on the debt, in percent
        g   : growth rate of nominal GDP, in percent
        cut : the cut in the primary deficit of every year, in percent of GDP
    Returns
        a Plotly figure
    """
    # Step 1: the projection (projected_debt)
    deficits, path = projected_debt(i, g, cut)
    # Step 2: a fixed vertical axis, widened only when the debt ratio would leave it.
    # `max(path)` and `min(path)` are the largest and smallest values of the list,
    # and `max(250, ...)` is the larger of two numbers
    top = max(250, 1.05 * max(path))
    # below zero, the government owns more than it owes
    bottom = min(0, 1.1 * min(path))
    # Step 3: the history, a solid blue line
    fig = px.line(
        debt_history,
        x="year",
        y="debt_public_gdp_pct",
        range_y=[bottom, top],
        labels={
            "year": "Fiscal year",
            "debt_public_gdp_pct": "Debt held by the public (% of GDP)",
        },
        title=(
            f"Debt in FY2056: {path[-1]:.1f}% of GDP (FY2025: {b_2025:.1f}%), "
            f"average primary deficit {np.mean(deficits):.2f}%"
        ),
    )
    fig.update_traces(line=dict(color=BLUE, width=3))
    # Step 4: the projection, a dashed blue line, and a dotted line at the FY2025 level
    fig.add_trace(
        go.Scatter(
            x=cbo.year,
            y=path,
            name="Projection",
            line=dict(color=BLUE, width=3, dash="dash"),
            showlegend=False,
        )
    )
    fig.add_hline(y=b_2025, line=dict(color=GRAY, width=1, dash="dot"))
    # Step 5: the gray band marks the projected years
    fig.add_vrect(x0=2025, x1=2056, fillcolor=GRAY, opacity=0.12, line_width=0)
    fig.update_xaxes(range=[1938, 2058])
    # `[...] if top == 250 else None` is a one-line `if`: the list of ticks when the
    # axis has its usual size, and None (let Plotly choose) when it has grown
    fig.update_yaxes(tickvals=[50, 100, 150, 200, 250] if top == 250 else None)
    # Step 6: Bolivia's gross debt (IMF WEO), hidden until clicked in the legend;
    # dashed after 2025, the IMF projection (no deficit cut)
    add_bolivia_projection(fig, "gross_debt", "Bolivia: gross debt (IMF)")
    return legend_inside(fig)
```

```python
# kind: widget
# The debt projection with sliders for the interest rate, growth and the deficit cut
interact(
    debt_projection,
    i=FloatSlider(value=4.0, min=0.0, max=8.0, step=0.5,
                  description="interest rate i (%)", style=WIDE),
    g=FloatSlider(value=4.0, min=0.0, max=8.0, step=0.5,
                  description="nominal GDP growth g (%)", style=WIDE),
    cut=FloatSlider(value=0.0, min=0.0, max=4.0, step=0.5,
                    description="deficit cut (% of GDP)", style=WIDE),
);
```

```python
# kind: website
# @title Website version: the debt projection with a precomputed slider (i = g = 4%)
# one picture per deficit cut, with the default rates i = g = 4%
slider_figure(
    debt_projection,
    "cut",
    [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0],     # the values of the cut
    start=0.0,
    label="deficit cut (% of GDP)",
)
```

```python
# kind: model
# Step 1: CBO's projection for FY2056, in percent of GDP
cbo_2056 = cbo.set_index("year").loc[2056]
print(
    f"FY2056 (CBO): revenue {cbo_2056.revenue:.1f}%, spending excluding interest "
    f"{cbo_2056.spending_ex_interest:.1f}%, "
    f"entitlements {cbo_2056.ss_medicare_medicaid:.1f}% of GDP"
)
# Step 2: the projected primary deficits: their average and their sum
print(
    f"Average primary deficit FY2026-2056: {np.mean(cbo_deficits):.2f}% of GDP, "
    f"sum {np.sum(cbo_deficits):.1f} points"
)
# Step 3: the debt ratio in FY2056 for three interest rates, with g = 4%
for i in [3.0, 4.0, 5.0]:
    print(
        f"i = {i}%, g = 4%: debt in FY2056 "
        f"{debt_ratio_path(b_2025, i / 100, 0.04, cbo_deficits)[-1]:.1f}% of GDP"
    )
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 7: Components of federal spending, 1950–2075

```python
# kind: model
# Load the data of Fig. 7: the parts of federal spending, percent of GDP.
# `.isin([...])` keeps the rows whose year is in the list
components = pd.read_csv(DATA_URL + "fig18-7.csv")
components[components.year.isin([1950, 2000, 2025, 2056])]
```

```python
# kind: model
# The three parts and their names in the chart, then one long table of actual
# data and CBO projection (actual_and_projection)
PARTS = {
    "other_ex_interest": "All other spending",
    "social_security": "Social Security",
    "medicare_medicaid": "Medicare and Medicaid",
}
parts = actual_and_projection(components, PARTS)
```

```python
# kind: drawing
# @title Drawing code: Fig. 7, components of federal spending
# Step 1: one color per part
COLORS_7 = {
    "All other spending": DARK_TEAL,
    "Social Security": BLUE,
    "Medicare and Medicaid": ORANGE,
}
# Step 2: one line per part, solid for actual data and dashed for the projection
fig = px.line(
    parts,
    x="year",
    y="percent",
    color="series",
    line_dash="segment",
    hover_name="series",
    color_discrete_map=COLORS_7,
    line_dash_map={"actual": "solid", "CBO projection": "dash"},
    labels={
        "year": "Fiscal year",
        "percent": "Percentage of GDP",
        "series": "Series",
        "segment": "Data",
    },
    title="Medicare and Medicaid are projected to pass all other spending in 2041",
)
# one legend entry per part (one_legend_entry)
one_legend_entry(fig)
fig.update_traces(line_width=3)
# Bolivia's government health spending (WHO, via the World Bank), hidden until
# clicked in the legend
health_bo = bolivia_series("health_government")
add_bolivia_line(fig, health_bo, "Bolivia: government health spending")
bolivia_legend(fig)                     # in the empty bottom right corner
# Step 3: the gray band marks the projected years; fixed axes
fig.add_vrect(x0=2025, x1=2056, fillcolor=GRAY, opacity=0.12, line_width=0)
fig.update_xaxes(range=[1945, 2060])
fig.update_yaxes(range=[0, 20.5], tickvals=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20])
fig.update_layout(
    legend=dict(x=0.99, y=0.99, xanchor="right", yanchor="top"),
    legend_title_text="",
)
fig.show()
```

```python
# kind: model
# Step 1: Social Security and health spending in some years, percent of GDP
by_part = components.set_index("year")
print(
    f"Social Security: 2000 {by_part.social_security[2000]:.2f}%, "
    f"2025 {by_part.social_security[2025]:.2f}%, "
    f"2030 {by_part.social_security[2030]:.2f}%, "
    f"2056 {by_part.social_security[2056]:.2f}%"
)
print(
    f"Medicare and Medicaid: 2000 {by_part.medicare_medicaid[2000]:.2f}%, "
    f"2030 {by_part.medicare_medicaid[2030]:.2f}%, "
    f"2056 {by_part.medicare_medicaid[2056]:.2f}%"
)
# Step 2: the years in which health is above all other spending; the first of
# them is the crossing
crossing = by_part.index[by_part.medicare_medicaid > by_part.other_ex_interest]
print(f"First year in which health spending exceeds all other spending: {crossing[0]}")
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 8: Health spending as a share of GDP in five countries

```python
# kind: model
# Load the data of Fig. 8: health spending in five countries, percent of GDP.
# `.isna().sum()` counts the missing values of each column
health = pd.read_csv(DATA_URL + "fig18-8.csv")
health.isna().sum()
```

```python
# kind: model
# Step 1: the names of the legend, and one long table without the missing
# values, so that each line connects the years that do exist
NAMES_8 = {"usa": "U.S.", "germany": "Germany", "france": "France", "japan": "Japan",
           "uk": "U.K."}
health_long = health.rename(columns=NAMES_8).melt(
    id_vars="year", var_name="country", value_name="health_share"
).dropna()
# Step 2: the average of the other four, only in the years with all four;
# `.mean(axis=1)` averages across the columns, one value per year
other_four = health.dropna()[["germany", "france", "japan", "uk"]].mean(axis=1)
```

```python
# kind: drawing
# @title Drawing code: Fig. 8, health spending in five countries
# Step 1: one line per country, in the textbook's colors
fig = px.line(
    health_long,
    x="year",
    y="health_share",
    color="country",
    hover_name="country",
    range_y=[2, 20],
    color_discrete_map={
        "U.S.": BLUE,
        "Germany": DARK_TEAL,
        "France": GREEN,
        "Japan": ORANGE,
        "U.K.": LIGHT_BLUE,
    },
    labels={"year": "Year", "health_share": "Percent of GDP", "country": "Country"},
    title=(
        f"U.S. health spending: {health.usa.iloc[0]:.1f}% of GDP in 1970, "
        f"{health.usa.iloc[-1]:.1f}% in 2025"
    ),
)
fig.update_traces(line_width=3)
# Step 2: the average of the other four, a gray dotted line
fig.add_trace(
    go.Scatter(
        x=health.dropna().year,
        y=other_four,
        name="Average of the other four",
        line=dict(color=GRAY, width=2, dash="dot"),
    )
)
# Bolivia (WHO, via the World Bank), hidden until clicked in the legend
add_bolivia_line(fig, bolivia_series("health"), "Bolivia (WHO)")
# Step 3: fixed axes, and the legend in the top left corner
fig.update_xaxes(range=[1968, 2027])
fig.update_yaxes(tickvals=[4, 6, 8, 10, 12, 14, 16, 18, 20])
fig.update_layout(
    legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top"),
    legend_title_text="",
)
fig.show()
```

```python
# kind: model
# Step 1: the health shares of 1970 and 2025, one value per country
first_year = health.set_index("year").loc[1970]
last_year = health.set_index("year").loc[2025]
# Step 2: the average growth of the share over the 55 years, percent a year
growth = 100 * ((last_year / first_year) ** (1 / 55) - 1)
# Step 3: the table, with 2021 too
pd.DataFrame(
    {
        "1970": first_year,
        "2021": health.set_index("year").loc[2021],
        "2025": last_year,
        "Share growth, % a year": growth,
    }
).round(2)
```

```python
# kind: model
# Load the OECD health spending of 45 countries: one row per country and year
health_world = pd.read_csv(DATA_URL + "health_spending.csv")
# the textbook's five countries, drawn first
FIVE = ("France", "Germany", "Japan", "United Kingdom", "United States")
```

```python
# kind: drawing
# @title Drawing code: Fig. 8 for any countries, health spending
# Bolivia (WHO, via the World Bank; not OECD), for Bolivian readers: added
health_world = with_bolivia(health_world, "health_share", "health")
# one fixed color per country; the textbook's five keep the textbook's colors
HEALTH_COLORS = country_colors(
    health_world.country.unique(),
    {
        "United States": BLUE,
        "Germany": DARK_TEAL,
        "France": GREEN,
        "Japan": ORANGE,
        "United Kingdom": LIGHT_BLUE,
    },
)


def health_by_country(countries=FIVE):
    """Current health expenditure (percent of GDP, OECD) of the chosen countries.

    Draws Fig. 8 for any countries (inspired by Fig. 18.8 in Jones).

    Arguments
        countries : a tuple of country names, such as FIVE
    Returns
        a Plotly figure
    """
    # Step 1: the rows of the chosen countries
    chosen = health_world[health_world.country.isin(countries)]
    # Step 2: one line per country, on the textbook's scale
    fig = px.line(
        chosen,
        x="year",
        y="health_share",
        color="country",
        hover_name="country",
        color_discrete_map=HEALTH_COLORS,
        range_x=[1968, 2027],
        range_y=[0, 20],
        labels={"year": "Year", "health_share": "Percent of GDP", "country": "Country"},
        title=(
            "Health spending, % of GDP, "
            + latest_text(chosen, "health_share", "year")
        ),
    )
    fig.update_traces(line_width=3)
    # Step 3: the ticks, with no 0 next to the first year
    fig.update_yaxes(tickvals=[4, 8, 12, 16, 20])
    fig.update_layout(legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 8 for any countries: hold Ctrl (Cmd on a Mac) and click to pick several
interact(
    health_by_country,
    countries=SelectMultiple(options=sorted(health_world.country.unique()),
                             value=FIVE, rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: health spending in 45 countries (buttons and legend)
# Step 1: every country in one chart, on a taller canvas for the long legend
fig = health_by_country(tuple(health_world.country.unique()))
fig.update_layout(
    title="Health spending in 45 countries, percent of GDP (OECD)",
    height=560,
)
# Step 2: draw the textbook's five; the buttons and the legend add the others
legend_menu(fig, health_world, list(FIVE))
# Step 3: Bolivia, tagged for the page switch ?show=BOL, waits in the legend
hide_bolivia(fig)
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
fed = pd.read_csv(DATA_URL + "federal_budget.csv")
fed = fed[fed.release == "actual (FY2027 Budget)"].set_index("year")
cents = 100 * fed.net_interest / fed.total_revenue      # cents of interest per dollar of revenue
print(f"FY2025: {cents[2025]:.1f} cents of each dollar of revenue went to net interest")
print("The five highest years:")
print(cents.sort_values(ascending=False).head().round(1))
print(f"Lowest since 1980: {cents.loc[1980:].min():.1f} cents in FY{cents.loc[1980:].idxmin()}")
print("Net interest above defense in:", fed.index[fed.net_interest > fed.defense].tolist())
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
spend = pd.read_csv(DATA_URL + "gov_spending.csv")
debt_all = pd.read_csv(DATA_URL + "gross_debt.csv")
both = spend[spend.year == 2024].merge(debt_all[debt_all.year == 2024][["iso3", "gross_debt"]], on="iso3")
print(f"(a) {len(both)} countries, correlation {both.gov_spending.corr(both.gross_debt):.2f}")
big_low = both[(both.gov_spending > 47) & (both.gross_debt < 60)]
small_high = both[(both.gov_spending < 40) & (both.gross_debt > 100)]
print(big_low[["country", "gov_spending", "gross_debt"]].round(2).to_string(index=False))
print(small_high[["country", "gov_spending", "gross_debt"]].round(2).to_string(index=False))

fin_all = pd.read_csv(DATA_URL + "gov_finance.csv")
recent = fin_all[(fin_all.year >= 2000) & (fin_all.year <= 2024)]
average_balance = recent.groupby("iso3").balance.mean()
debt_2024 = debt_all[debt_all.year == 2024].set_index("iso3").gross_debt
pair = pd.concat([average_balance, debt_2024], axis=1).dropna()
print(f"(c) {len(pair)} countries, correlation {pair.balance.corr(pair.gross_debt):.2f}")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
fin_all = pd.read_csv(DATA_URL + "gov_finance.csv")
pre_covid = fin_all[(fin_all.year >= 2000) & (fin_all.year <= 2019)]
pre_covid = pre_covid.dropna(subset=["balance", "private_investment"])
means = pre_covid.groupby("country")[["balance", "private_investment"]].mean()
slope = np.polyfit(means.balance, means.private_investment, 1)[0]
print(f"{len(means)} countries: correlation {means.balance.corr(means.private_investment):.2f}, slope {slope:.2f}")
print("Largest deficits:")
print(means.sort_values("balance").head().round(1))
print("Highest investment rates:")
print(means.sort_values("private_investment", ascending=False).head(3).round(1))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
fed = pd.read_csv(DATA_URL + "federal_budget.csv")
fed = fed[fed.release == "actual (FY2027 Budget)"].set_index("year")
debt_end = pd.read_csv(DATA_URL + "fig18-2.csv").set_index("year").debt_public_gdp_pct
rates = pd.DataFrame({"Y": fed.gdp_billions, "b": debt_end})
rates["B"] = rates.b / 100 * rates.Y                          # debt at the end of the year, billions of dollars
rates["i"] = fed.net_interest * rates.Y / rates.B.shift(1)    # interest paid / debt at the start, percent
rates["g"] = 100 * (rates.Y / rates.Y.shift(1) - 1)
rates["d"] = -fed.balance - fed.net_interest                  # primary deficit, percent of GDP
rates["predicted"] = (1 + rates.i / 100) / (1 + rates.g / 100) * rates.b.shift(1) + rates.d   # equation (5)
rates = rates.loc[1950:2025]
gap = rates.i - rates.g
print(f"(a) i < g in {(gap < 0).sum()} of {len(rates)} years; average i - g {gap.mean():.2f} points")
for start in range(1950, 2030, 10):
    part = rates.loc[start:start + 9]
    print(f"(b) {start}s: i {part.i.mean():.2f}%, g {part.g.mean():.2f}%")
print(f"(c) FY2022: i {rates.i[2022]:.2f}%, g {rates.g[2022]:.2f}%, i - g {gap[2022]:.2f}; rank {int(gap.rank()[2022])} of {len(gap)}")
print(rates.loc[2019:2025, ["i", "g", "d", "b", "predicted"]].round(2))
```

### Modeling problems

```python
# kind: widget
b_france = gross[(gross.country == "France") & (gross.year == 2024)].gross_debt.iloc[0]


def eu_debt_rule(i=3.0, g=3.0, d=0.0):
    """Equation (5) for four years from France's 2024 debt ratio, with a constant primary deficit d."""
    path = [b_france] + debt_ratio_path(b_france, i / 100, g / 100, [d] * 4)
    rule = []
    for t in range(5):
        rule.append(b_france - t)                # the EU minimum: 1 point of GDP less each year
    average = round((path[-1] - b_france) / 4, 2) + 0.0
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=list(range(2024, 2029)), y=rule, mode="lines", name="EU rule: −1 point a year",
                             line=dict(color=GRAY, width=2, dash="dash")))
    fig.add_trace(go.Scatter(x=list(range(2024, 2029)), y=path, mode="lines+markers", name="Debt ratio",
                             line=dict(color=BLUE, width=3)))
    fig.update_layout(title=f"Average change {average:+.2f} points a year: {path[-1]:.2f}% of GDP in 2028",
                      xaxis=dict(title="Year", tickvals=[2024, 2025, 2026, 2027, 2028]),
                      yaxis=dict(title="Gross debt (% of GDP)", range=[90, 130]),
                      legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top"))
    return fig


interact(eu_debt_rule,
         i=FloatSlider(value=3.0, min=2.0, max=5.0, step=0.5, description="interest rate i (%)", style=WIDE),
         g=fixed(3.0),
         d=FloatSlider(value=0.0, min=-4.0, max=1.0, step=0.1, description="primary deficit d (% of GDP)",
                       style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for d in [-2.0, -2.08, -2.1]:
    path = debt_ratio_path(b_france, 0.04, 0.03, [d] * 4)
    print(f"d = {d}: debt in 2028 {path[-1]:.2f}%, average change {(path[-1] - b_france) / 4:.3f} points a year")
```

```python
# kind: widget
def growth_or_austerity(b0=100.0, g=3.0, d=0.0):
    """Equation (5) for 20 years with i = 4%: the debt ratio with growth g and a constant primary deficit d."""
    path = [b0] + debt_ratio_path(b0, 0.04, g / 100, [d] * 20)
    no_reform = [b0] + debt_ratio_path(b0, 0.04, 0.03, [0.0] * 20)
    end = round(path[-1], 1) + 0.0               # + 0.0 prints a tiny negative number as 0.0, not -0.0
    low, high = 0, 150
    if b0 > 100:
        high = 300                               # a second, fixed scale for high debts
    if min(path) < 10:
        low = -50                                # room below zero: the government may end up owning more than it owes
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=list(range(21)), y=no_reform, mode="lines", name="No reform (g = 3%, d = 0)",
                             line=dict(color=GRAY, width=2, dash="dash")))
    fig.add_trace(go.Scatter(x=list(range(21)), y=path, mode="lines", name="This plan",
                             line=dict(color=BLUE, width=3)))
    fig.update_layout(title=f"After 20 years: {end:.1f}% of GDP (no reform: {no_reform[-1]:.1f}%)",
                      xaxis=dict(title="Years from now", range=[0, 20]),
                      yaxis=dict(title="Debt (% of GDP)", range=[low, high]),
                      legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top"))
    return fig


interact(growth_or_austerity,
         b0=FloatSlider(value=100.0, min=20.0, max=200.0, step=1.0, description="starting debt b0", style=WIDE),
         g=FloatSlider(value=3.0, min=3.0, max=5.0, step=0.5, description="nominal growth g (%)", style=WIDE),
         d=FloatSlider(value=0.0, min=-2.0, max=1.0, step=0.5, description="primary deficit d", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for b0 in [50, 100, 103, 150]:
    plan_a = debt_ratio_path(b0, 0.04, 0.03, [-1.0] * 20)[-1]
    plan_b = debt_ratio_path(b0, 0.04, 0.04, [0.0] * 20)[-1]
    print(f"start {b0}%: Plan A {plan_a:.1f}%, Plan B {plan_b:.1f}%")
```

```python
# kind: widget
cbo_health = components[components.projection == 1].medicare_medicaid.tolist()   # FY2026-2056, % of GDP
cbo_path = debt_ratio_path(b_2025, 0.04, 0.04, cbo_deficits)                     # CBO's deficits, i = g = 4%


def health_and_debt(extra=0.0, i=4.0, g=4.0):
    """Equations (11) and (5): the debt ratio when health costs grow `extra` points a year faster than CBO's."""
    deficits = []
    for t in range(len(cbo_deficits)):
        share = cbo_health[t] * (1 + extra / 100) ** (t + 1)        # after the loop: the FY2056 share
        deficits.append(cbo_deficits[t] + share - cbo_health[t])
    path = debt_ratio_path(b_2025, i / 100, g / 100, deficits)
    fig = go.Figure()
    years = [2025] + cbo.year.tolist()           # start the lines at the FY2025 ratio
    fig.add_trace(go.Scatter(x=years, y=[b_2025] + cbo_path, mode="lines", name="CBO, i = g = 4%",
                             line=dict(color=GRAY, width=2, dash="dash")))
    fig.add_trace(go.Scatter(x=years, y=[b_2025] + path, mode="lines", name="This scenario",
                             line=dict(color=BLUE, width=3)))
    fig.update_layout(title=f"FY2056: debt {path[-1]:.1f}% of GDP, Medicare and Medicaid {share:.1f}% of GDP",
                      xaxis=dict(title="Fiscal year", range=[2025, 2057]),
                      yaxis=dict(title="Debt held by the public (% of GDP)", range=[0, 400],
                                 tickvals=[50, 100, 150, 200, 250, 300, 350, 400]),
                      legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top"))
    return fig


interact(health_and_debt,
         extra=FloatSlider(value=0.0, min=-2.0, max=2.0, step=0.25, description="extra cost growth", style=WIDE),
         i=FloatSlider(value=4.0, min=3.0, max=6.0, step=0.5, description="interest rate i (%)", style=WIDE),
         g=fixed(4.0));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for extra, i in [(0.0, 4.0), (1.0, 4.0), (0.0, 5.0), (-0.25, 4.0), (-0.5, 4.0), (-2.0, 4.0)]:
    fig = health_and_debt(extra, i)
    print(f"extra {extra:+.2f}, i = {i}%:", fig.layout.title.text)
debt_cbo = health_and_debt(0.0, 4.0).data[1].y[-1]     # the FY2056 end of the blue line, unrounded
print(f"Extra FY2056 debt: health costs +1 point {health_and_debt(1.0, 4.0).data[1].y[-1] - debt_cbo:.1f}, "
      f"i = 5% {health_and_debt(0.0, 5.0).data[1].y[-1] - debt_cbo:.1f} points of GDP")
```
