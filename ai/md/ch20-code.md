# Code: 20. Exchange Rates and International Finance

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch20-exchange-rates-and-international-finance.html

## Learning goals

## Model overview

### Exchange rates in the long run: the law of one price and PPP

### Why real exchange rates drift: the Balassa-Samuelson effect

### Exchange rates in the short run: uncovered interest parity

### Fixed exchange rates and the policy trilemma

### The open-economy IS curve

### The open economy in the AS/AD model

### The arithmetic of the euro crisis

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
# sliders, buttons and lists for the interactive figures
from ipywidgets import interact, FloatSlider, IntSlider, ToggleButtons, Dropdown, SelectMultiple, fixed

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
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch20/"
```

```python
# kind: folded
# @title Helper for the website versions (run this cell; you do not need to read it)
def slider_figure(make_figure, name, values, start, label=None):
    """Join precomputed versions of a figure with one slider (the website cannot run Python).

    Arguments
        make_figure : the function that draws the figure, e.g. the one of Fig. 4
        name        : the argument the slider moves, e.g. "b_nx"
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


# Bolivia's color in the charts that add it to a fixed set of lines (outside the
# palette of the country charts, so no other country changes color)
BOLIVIA_COLOR = "#c0392b"


def hide_bolivia(fig):
    """Tag Bolivia's lines (meta="BOL") and hide them until clicked in the legend."""
    for trace in fig.data:
        if (trace.name or "").startswith("Bolivia"):
            trace.meta = "BOL"
            trace.visible = "legendonly"
    return fig
```

```python
# kind: folded
# @title Helpers for the many-country website versions (run this cell; you do not need to read it)
def compact(y):
    """Round to 4 significant digits, so that the saved figure stays small.

    Arguments
        y : the values of one line (None or NaN for a gap)
    Returns
        the rounded values as a list, with None for every gap
    """
    # `v != v` is True only for NaN, the code for a missing value
    return [None if v is None or v != v else float(f"{v:.4g}") for v in y]


def slim(trace):
    """Make a line smaller: rounded y values, and one hover label for the whole line.

    The hover label comes from the trace name instead of one text per point.

    Arguments
        trace : one line of a Plotly figure
    Returns
        the same line, smaller
    """
    # Step 1: round the y values
    trace.y = compact(trace.y)
    # Step 2: if each point's hover text is just the line's name, use the name once
    if trace.hovertext is not None and len(trace.hovertext) > 0 and trace.hovertext[0] == trace.name:
        trace.hovertext = None
        trace.hovertemplate = trace.hovertemplate.replace("%{hovertext}", "%{fullData.name}")
    return trace


def legend_only(fig, keep):
    """Show the traces named in keep; list the others in the legend only, so a click adds them.

    Arguments
        fig  : a Plotly figure with one trace per country
        keep : the names of the traces drawn at the start
    Returns
        the same figure, with smaller traces
    """
    for trace in fig.data:
        # drawn, or "legendonly": listed in the legend, a click away
        trace.visible = True if trace.name in keep else "legendonly"
        slim(trace)
    return fig


def data_slider(make_figure, name, values, start, title, label=None, **fixed):
    """A slider whose steps replace the y data of every line, so that legend clicks are kept.

    Lines are matched by name, and lines missing at the start value are added empty.

    Arguments
        make_figure : the function that draws the figure
        name        : the argument the slider moves, e.g. "base"
        values      : the values of that argument to precompute
        start       : the value shown first
        title       : the title, a text with {} where the slider value goes
        label       : the slider's label (the argument name if None)
        fixed       : further arguments, passed to make_figure unchanged
    Returns
        one Plotly figure with a slider
    """
    # Step 1: draw the figure once for every value
    figures = {v: make_figure(**{name: v}, **fixed) for v in values}
    # the y data of every line for every value, saved before Step 2 empties some lines
    all_ys = {v: {t.name: compact(t.y) for t in figures[v].data} for v in values}
    fig = go.Figure(layout=figures[start].layout)
    # Step 2: one line per name; a line missing at the start value is added empty
    for v in [start] + list(values):
        for t in figures[v].data:
            if t.name not in [u.name for u in fig.data]:
                t.y = t.y if v == start else [None] * len(t.y)
                fig.add_trace(slim(t))
    # Step 3: one slider step per value: the new y data of every line, the new title
    steps = []
    for v in values:
        ys = all_ys[v]
        new_y = [ys.get(t.name, [None] * len(t.y)) for t in fig.data]
        steps.append(dict(method="update", label=str(v),
                          args=[{"y": new_y}, {"title.text": title.format(v)}]))
    fig.update_layout(title=title.format(start), sliders=[dict(
        active=values.index(start), steps=steps, pad=dict(t=60), currentvalue=dict(prefix=(label or name) + " = "))])
    return fig
```

```python
# kind: folded
# @title Helper: groups of countries for the website menus (run this cell; you do not need to read it)
# Step 1: two groups of countries that the data files do not list
G7 = ["Canada", "France", "Germany", "Italy", "Japan", "United Kingdom", "United States"]
EMERGING = ["Argentina", "Brazil", "China", "India", "Indonesia", "Mexico", "Russia", "Saudi Arabia",
            "South Africa", "Türkiye"]


def country_groups(names, book, book_label, regions=True):
    """The groups of the website menus, for the countries that have data.

    The groups are the textbook's countries, the G7, the euro area, the large emerging economies
    and the World Bank regions. It uses `country_info`, read in the drawing and data tools.

    Arguments
        names      : the countries that have data
        book       : the textbook's countries
        book_label : the menu's name for them, e.g. "Textbook: Japan"
        regions    : True to add one group per World Bank region
    Returns
        a dictionary {group name: list of countries}, without empty groups
    """
    # Step 2: the countries with data, and the euro members among them
    info = country_info[country_info.country.isin(names)]
    euro = list(info[info.euro_since.notna() | (info.country == "Euro area")].country)
    groups = {book_label: list(book), "G7": [c for c in G7 if c in set(names)], "Euro area": euro,
              "Large emerging economies": [c for c in EMERGING if c in set(names)]}
    # Step 3: one group per World Bank region
    if regions:
        for region in sorted(info.region.unique()):
            if region != "Euro area":
                groups[region] = list(info[info.region == region].country)
    # leave out the empty groups
    return {k: v for k, v in groups.items() if v}
```

```python
# kind: folded
# @title Helper: a figure with a menu of country groups (run this cell; you do not need to read it)
def menu_figure(make_figure, options, categories=False):
    """Precompute make_figure for every menu option and join the figures with a dropdown menu.

    With categories=True (bar charts) each option also sets the order and the range of the x-axis.

    Arguments
        make_figure : the function that draws the figure
        options     : maps each menu label to a list of countries, or to a dict of keyword arguments
        categories  : True for bar charts, with one bar per country
    Returns
        one Plotly figure with all versions and a menu that shows one at a time
    """
    # Step 1: draw the figure once for every menu option
    labels = list(options)
    figures = [make_figure(**options[g]) if isinstance(options[g], dict) else make_figure(tuple(options[g]))
               for g in labels]
    # Step 2: copy every line into one figure; only the first option's are visible
    fig = go.Figure(layout=figures[0].layout)
    owner = []                          # which precomputed figure each trace is from
    shown = []                          # how each trace looks when its option is chosen
    for i, f in enumerate(figures):
        for trace in f.data:
            # drawn (True), or "legendonly" for Bolivia's line, a click away
            if trace.visible is None:
                shown.append(True)
            else:
                shown.append(trace.visible)
            trace.visible = shown[-1] if i == 0 else False
            fig.add_trace(slim(trace))
            owner.append(i)
    # Step 3: one menu button per option: its lines, title, axes, shapes and notes
    buttons = []
    for i, f in enumerate(figures):
        layout = {"title.text": f.layout.title.text, "yaxis.type": f.layout.yaxis.type or "linear",
                  "yaxis.range": f.layout.yaxis.range, "yaxis.tickvals": f.layout.yaxis.tickvals,
                  "yaxis.autorange": f.layout.yaxis.range is None,
                  "shapes": [s.to_plotly_json() for s in f.layout.shapes],
                  "annotations": [a.to_plotly_json() for a in f.layout.annotations]}
        # a bar chart also gets the order of its bars and the range of its x-axis
        if categories:
            names = list(dict.fromkeys(x for t in f.data for x in t.x))
            layout.update({"xaxis.categoryorder": "array", "xaxis.categoryarray": names,
                           "xaxis.range": [-0.5, len(names) - 0.5]})
            # the first option is the one shown at the start
            if i == 0:
                fig.update_xaxes(categoryorder="array", categoryarray=names, range=[-0.5, len(names) - 0.5])
        # the chosen option's traces as they were drawn, all others hidden
        visible = [shown[k] if o == i else False for k, o in enumerate(owner)]
        buttons.append(dict(label=labels[i], method="update",
                            args=[{"visible": visible}, layout]))
    # Step 4: the menu sits above the plot, at the left
    fig.update_layout(margin=dict(t=110), updatemenus=[dict(buttons=buttons, active=0, x=0, y=1.02,
                                                            xanchor="left", yanchor="bottom")])
    return fig
```

```python
# kind: folded
# @title Helper: Bolivia in every menu view (run this cell; you do not need to read it)
def with_bolivia(make_figure):
    """make_figure, with Bolivia's line in the legend of every menu view.

    A group without Bolivia gets Bolivia's line, hidden until clicked in the legend;
    a group with Bolivia (Latin America & Caribbean) draws it as before.

    Arguments
        make_figure : the function that draws the figure for a tuple of countries
    Returns
        a function that draws the same figure, with Bolivia's line added
    """
    def draw(countries):
        # Step 1: the figure of the group, as before
        fig = make_figure(countries)
        if "Bolivia" in countries:
            # Step 2a: Bolivia is in the group: tag its line, which stays drawn
            for trace in fig.data:
                if (trace.name or "").startswith("Bolivia"):
                    trace.meta = "BOL"
        else:
            # Step 2b: Bolivia's own figure gives its line, legend-only (hide_bolivia);
            # the title and the axes stay those of the group
            extra = hide_bolivia(make_figure(("Bolivia",)))
            fig.add_traces(extra.data)
        return fig
    return draw
```

```python
# kind: folded
# @title Helper: Bolivia's option in the bar menus (run this cell; no need to read it)
def tag_bolivia_bars(make_figure):
    """make_figure, with the bars of a view that includes Bolivia tagged meta="BOL".

    The bar-chart menus offer Bolivia as an option of its own; the tag lets the
    ?show=BOL link find that option.

    Arguments
        make_figure : the function that draws the bar chart for a tuple of countries
    Returns
        a function that draws the same bar chart, tagged when Bolivia is in it
    """
    def draw(countries, **more):
        fig = make_figure(countries, **more)
        if "Bolivia" in countries:
            for trace in fig.data:
                trace.meta = "BOL"
        return fig
    return draw
```

### The model as functions

```python
# kind: model
# Step 1: the baseline. Names in capital letters, such as `R_BAR`, are constants:
# we set them once and never change them.
# marginal product of capital r-bar (%), interest sensitivities b_i and b_nx
R_BAR, B_I, B_NX = 5.0, 1.0, 1.0
# inflation target pi-bar (%), policy response m-bar, Phillips-curve slope nu-bar
PI_BAR, M_BAR, NU_BAR = 2.0, 0.5, 1.0
# the foreign rate minus r-bar in periods 1 to A_LAST; T_MAX periods are simulated
RW_GAP, A_LAST, T_MAX = 2.0, 9, 20


# Step 2: the functions. `def` creates a function, a named recipe: its inputs
# are the arguments in parentheses, and `return` gives back the result.
def long_run_exchange_rate(P_w, P):
    """The long-run nominal exchange rate, E-bar.

    Equation (2):  E = P_w / P   (foreign currency per dollar)

    Arguments
        P_w : the foreign price level (Mainland's), in foreign currency per basket
        P   : the U.S. price level (Islandia's), in dollars per basket
    Returns
        the long-run exchange rate E, in foreign currency per dollar
    """
    # the exchange rate at which a basket costs the same in both countries
    return P_w / P


def real_exchange_rate(E, P, P_w):
    """The real exchange rate: the foreign goods needed to buy one U.S. good.

    Equation (3):  RER = E P / P_w

    Arguments
        E   : the nominal exchange rate, foreign currency per dollar
        P   : the U.S. price level, in dollars
        P_w : the foreign price level, in foreign currency
    Returns
        the real exchange rate, RER (1 when the law of one price holds)
    """
    return E * P / P_w


# `R_w=R_BAR` gives an argument a default value, used whenever we do not pass one;
# `b_nx=B_NX` does the same for the interest sensitivity of net exports.
def net_exports(R, R_w=R_BAR, a_nx=0.0, b_nx=B_NX):
    """Net exports, in percent of potential output.

    Equation (10):  NX/Y = a_nx - b_nx (R - R_w)

    Arguments
        R    : the U.S. real interest rate (%)
        R_w  : the foreign real interest rate, R-bar^w (%), r-bar unless we pass another value
        a_nx : the net-exports shock, a-bar_nx (% of potential output)
        b_nx : the interest sensitivity of net exports, b-bar_nx
    Returns
        net exports NX/Y, in percent of potential output
    """
    # a higher U.S. rate than abroad makes the dollar dearer and lowers net exports
    return a_nx - b_nx * (R - R_w)


def foreign_shock(R_w, b_nx=B_NX, r_bar=R_BAR):
    """The part of the demand shock a-bar that comes from abroad.

    Equation (11), its foreign term:  b_nx (R_w - r_bar)

    Arguments
        R_w   : the foreign real interest rate (%)
        b_nx  : the interest sensitivity of net exports, b-bar_nx
        r_bar : the marginal product of capital, r-bar (%)
    Returns
        the shock to a-bar, in percent of potential output
    """
    return b_nx * (R_w - r_bar)
```

```python
# kind: model
def is_curve(R, a=0.0, b_i=B_I, b_nx=B_NX, r_bar=R_BAR):
    """The open-economy IS curve: short-run output for a given real interest rate.

    Equation (11):  Y~ = a - (b_i + b_nx) (R - r_bar), in percent

    Arguments
        R     : the U.S. real interest rate (%)
        a     : the demand shock, a-bar (0 in the baseline)
        b_i   : the interest sensitivity of investment, b-bar_i
        b_nx  : the interest sensitivity of net exports, b-bar_nx
        r_bar : the marginal product of capital, r-bar (%)
    Returns
        short-run output Y~, in percent
    """
    # trade adds b_nx to the slope, so the open-economy IS curve is flatter
    return a - (b_i + b_nx) * (R - r_bar)


def ad_output(pi, a=0.0, m=M_BAR, b=B_I + B_NX):
    """The AD curve with the open-economy b: short-run output for a given inflation rate.

    Equation (12):  Y~ = a - b m (pi - pi_bar)

    Arguments
        pi : inflation (%)
        a  : the demand shock, a-bar
        m  : the policy response, m-bar
        b  : the interest sensitivity of spending, b-bar = b_i + b_nx
    Returns
        short-run output Y~, in percent
    """
    return a - b * m * (pi - PI_BAR)


def as_inflation(Y, pi_e, nu=NU_BAR):
    """The AS curve of Chapter 13: inflation for a given short-run output.

    Equation (13), second part:  pi = pi_e + nu Y~

    Arguments
        Y    : short-run output Y~ (%)
        pi_e : expected inflation, last period's inflation (%)
        nu   : the Phillips-curve slope, nu-bar
    Returns
        inflation pi (%)
    """
    return pi_e + nu * Y


def solve_asad(pi_e, a=0.0, m=M_BAR, b=B_I + B_NX, nu=NU_BAR):
    """Short-run output and inflation in one period, where the AD and AS curves cross.

    Equation (13):  Y~ = (a - b m (pi_e - pi_bar)) / (1 + b m nu),  pi = pi_e + nu Y~

    Arguments
        pi_e : expected inflation, last period's inflation (%)
        a    : the demand shock, a-bar
        m    : the policy response, m-bar
        b    : the interest sensitivity of spending, b-bar = b_i + b_nx
        nu   : the Phillips-curve slope, nu-bar
    Returns
        two numbers: short-run output Y~ and inflation pi
    """
    # Step 1: output where the two curves cross
    Y = (a - b * m * (pi_e - PI_BAR)) / (1 + b * m * nu)
    # Step 2: inflation from the AS curve; `return Y, ...` gives back two results
    return Y, as_inflation(Y, pi_e, nu)
```

```python
# kind: model
def quantity_price(M, V, Y):
    """The long-run price level of the quantity theory, which leads to equation (2).

    The quantity theory:  P = M V / Y

    Arguments
        M : the money supply, M-bar
        V : the velocity of money, V-bar
        Y : real output, Y-bar
    Returns
        the price level P
    """
    return M * V / Y


def bs_price_level(P_T, A_T, A_N, theta=0.5):
    """The price level of the Balassa-Samuelson model, behind equation (6).

    P = P_T^theta P_N^(1-theta), with P_N from equal wages: P_T A_T = P_N A_N

    Arguments
        P_T   : the price of traded goods
        A_T   : productivity in traded goods
        A_N   : productivity in nontraded goods
        theta : the weight of traded goods in the price level
    Returns
        the price level P
    """
    # Step 1: a worker's output in the traded sector is worth P_T A_T: the wage
    wage = P_T * A_T
    # Step 2: the same wage is paid in the nontraded sector
    P_N = wage / A_N
    # Step 3: the price level weights traded and nontraded prices by theta and 1 - theta
    return P_T ** theta * P_N ** (1 - theta)
```

```python
# kind: model
def uip_exchange_rate(E_anchor, i, i_w, years=1):
    """Today's exchange rate from uncovered interest parity.

    Equation (7), applied `years` times:  E = E_anchor ((1 + i) / (1 + i_w))^years

    Arguments
        E_anchor : the exchange rate investors expect at the end, E^e
        i, i_w   : the U.S. and the foreign interest rate (%)
        years    : how many years the gap between them lasts
    Returns
        today's exchange rate E
    """
    # the rates are in percent, so i / 100 is the rate as a share
    return E_anchor * ((1 + i / 100) / (1 + i_w / 100)) ** years


def defend_peg_rate(i_w, expected_fall):
    """The interest rate that keeps uncovered interest parity when the peg may fall.

    Equation (7), solved for i, with E fixed today and expected to fall by `expected_fall` %

    Arguments
        i_w           : the foreign interest rate (%)
        expected_fall : the devaluation markets expect (%)
    Returns
        the interest rate i that defends the peg (%)
    """
    E_ratio = 1 / (1 - expected_fall / 100)              # E_fix / E_expected
    # equation (7): 1 + i = (1 + i_w) E_fix / E_expected
    return 100 * ((1 + i_w / 100) * E_ratio - 1)
```

```python
# kind: model
def shock_list(size, last=A_LAST):
    """The demand shocks of Fig. 5, one value per period.

    The shock has the given size in periods 1, ..., last and is zero afterwards, for T_MAX periods.

    Arguments
        size : the size of the shock, a-bar
        last : the last period of the shock
    Returns
        a list of T_MAX shocks
    """
    # `values = []` starts an empty list, and `values.append(x)` adds x at its end.
    # `for t in range(1, T_MAX + 1)` repeats the indented lines for t = 1, ..., 20.
    values = []
    for t in range(1, T_MAX + 1):
        if t <= last:
            values.append(size)
        else:
            values.append(0.0)
    return values


def simulate(a_list, m=M_BAR, b=B_I + B_NX, nu=NU_BAR):
    """The AS/AD model, solved period by period.

    Equation (13) in every period; period 0 is the steady state (Y~ = 0, pi = pi_bar).

    Arguments
        a_list : the demand shock of each period (from shock_list)
        m      : the policy response, m-bar
        b      : the interest sensitivity of spending, b-bar = b_i + b_nx
        nu     : the Phillips-curve slope, nu-bar
    Returns
        a table with one row per period: the shock, expected inflation, output and inflation
    """
    # Step 1: period 0. `dict(period=0, Y=0.0)` is a dictionary, a set of named
    # values, and `rows` is a list of them, one per period.
    rows = [dict(period=0, a=0.0, pi_e=PI_BAR, Y=0.0, pi=PI_BAR)]
    # Step 2: each period, solve equation (13)
    for t in range(1, len(a_list) + 1):
        # adaptive expectations: `rows[-1]["pi"]` is the value named "pi" in the
        # last element of the list, last period's inflation
        pi_e = rows[-1]["pi"]
        Y, pi = solve_asad(pi_e, a_list[t - 1], m, b, nu)
        rows.append(dict(period=t, a=a_list[t - 1], pi_e=pi_e, Y=Y, pi=pi))
    # Step 3: `pd.DataFrame(rows)` turns the list of dictionaries into a table,
    # one row per dictionary
    return pd.DataFrame(rows)
```

### Checking the key results

```python
# kind: model
# Step 1: the law of one price. A chip costs 92 euros in Germany and 100 dollars
# in the U.S.
E = long_run_exchange_rate(P_w=92.0, P=100.0)
# An f-string, f"... {E:.2f}", puts a value into the text; ":.2f" means
# "two decimals", and ":+.1f" also shows the sign.
print(f"Law of one price: E = {E:.2f} euros per dollar")
print(f"Real exchange rate at that E: {real_exchange_rate(E, 100.0, 92.0):.2f}; at E = 1.00: "
      f"{real_exchange_rate(1.0, 100.0, 92.0):.2f}")
# Step 2: net exports and the IS curve when R rises from 5% to 6%
print(f"Net exports when R rises from 5% to 6%: {net_exports(6.0):+.1f}% of potential output")
print(f"IS curve at R = 6%: Y~ = {is_curve(6.0):+.1f}% (without the trade channel: {is_curve(6.0, b_nx=0.0):+.1f}%)")
# Step 3: a foreign rate 2 points above r-bar is a demand shock at home.
# `Y, pi = solve_asad(...)` unpacks the two results into two variables.
a = foreign_shock(R_BAR + RW_GAP)
Y, pi = solve_asad(PI_BAR, a)
print(f"Foreign rate 2 points above r_bar: a = {a:.1f}; first period Y~ = {Y:+.2f}%, inflation = {pi:.2f}%")
```

```python
# kind: model
# Step 1: both price levels from the quantity theory, and the exchange rate
P_us = quantity_price(M=100.0, V=2.0, Y=2.0)              # 100 dollars per basket
P_de = quantity_price(M=92.0, V=2.0, Y=2.0)               # 92 euros per basket
E_base = long_run_exchange_rate(P_de, P_us)
# Step 2: U.S. money doubled, and U.S. money up 1 percent
E_double = long_run_exchange_rate(P_de, quantity_price(M=200.0, V=2.0, Y=2.0))
E_plus1 = long_run_exchange_rate(P_de, quantity_price(M=101.0, V=2.0, Y=2.0))
# Step 3: compare with the predictions; the real exchange rate should not move
print(f"Baseline: E = {E_base:.3f} euros per dollar")
print(f"U.S. money doubled: E = {E_double:.3f}  (ratio {E_double / E_base:.3f}, predicted 0.5)")
print(f"U.S. money up 1%:   E changes by {100 * (E_plus1 / E_base - 1):+.3f}%  (predicted about -1%)")
print(f"Real exchange rate in all three cases: {real_exchange_rate(E_base, P_us, P_de):.3f}, "
      f"{real_exchange_rate(E_double, 2 * P_us, P_de):.3f}, {real_exchange_rate(E_plus1, 1.01 * P_us, P_de):.3f}")
```

```python
# kind: model
# Step 1: U.S. dollars and Japanese yen per basket in year 0
P, P_w = 100.0, 25000.0
E_start = long_run_exchange_rate(P_w, P)
# Step 2: a `for` loop repeats its indented lines, here once for each year
# 1, 2, ..., 25 given by `range(1, 26)`
for year in range(1, 26):
    E_last = long_run_exchange_rate(P_w, P)
    # `P = P * 1.04` replaces the old value of P by the new one
    P = P * 1.04                        # 4% inflation in the United States
    P_w = P_w * 1.02                    # 2% inflation in Japan
    E_now = long_run_exchange_rate(P_w, P)
    # print the first and the last year; `np.log` is the natural logarithm
    if year in (1, 25):
        growth = 100 * (np.log(E_now) - np.log(E_last))
        print(f"Year {year:2d}: E = {E_now:6.1f} yen per dollar, log growth {growth:+.2f}% "
              f"(equation 4: {2 - 4:+.0f}%), RER = {real_exchange_rate(E_now, P, P_w):.3f}")
# Step 3: the change over 25 years against the exact ratio of the inflation rates
print(f"After 25 years E is {E_now / E_start:.3f} times its start; (1.02/1.04)^25 = {(1.02 / 1.04) ** 25:.3f}")
```

```python
# kind: model
# Step 1: the exchange rate and the U.S. price of traded goods; abroad, the
# traded goods cost the same once converted
E_now, P_T_home = 0.92, 100.0
P_T_abroad = E_now * P_T_home               # the law of one price for traded goods
# Step 2: the real exchange rate from the two price levels, with U.S.
# traded-goods productivity 2 and every other productivity 1
step_by_step = real_exchange_rate(E_now, bs_price_level(P_T_home, A_T=2.0, A_N=1.0),
                                  bs_price_level(P_T_abroad, A_T=1.0, A_N=1.0))
# Step 3: the closed form of equation (6), with theta = 1/2
closed_form = ((2.0 / 1.0) / (1.0 / 1.0)) ** (1 - 0.5)
print(f"RER step by step: {step_by_step:.4f}   equation (6): {closed_form:.4f}")
# a 3-point gap a year raises the RER by about 1.5% a year when theta = 1/2
print(f"Productivity gap of 3 points a year for 24 years, theta = 1/2: RER x {1.015 ** 24:.2f}")
```

```python
# kind: model
# Step 1: a U.S. rate of 6% against 5% abroad, for a gap of 1 year and of 5 years
for years in (1, 5):
    E_now = uip_exchange_rate(0.92, i=6.0, i_w=5.0, years=years)
    jump = 100 * (E_now / 0.92 - 1)                 # the jump of E, in percent
    print(f"Gap lasting {years} year(s): E = {E_now:.4f}, a jump of {jump:+.2f}% (equation 8: {years * 1.0:+.1f}%)")
# Step 2: after the jump, a dollar bond and a euro bond pay the same in dollars
E_now = uip_exchange_rate(0.92, i=6.0, i_w=5.0)
print(f"Return in dollars: at home {1.06:.4f}; abroad {E_now * 1.05 / 0.92:.4f}  (equal, as UIP requires)")
```

```python
# kind: model
# the rate that defends the peg: with no fall expected, and with a 10% fall expected
print(f"Credible peg, no fall expected: i = {defend_peg_rate(5.0, 0.0):.2f}%  (equation 9: i = i_w = 5%)")
print(f"Devaluation of 10% expected:    i = {defend_peg_rate(5.0, 10.0):.2f}%  (rough rule: 5 + 10 = 15%)")
```

```python
# kind: model
# Step 1: the U.S. and the foreign real interest rate (%)
R, R_w = 6.0, 7.0
# Step 2: the spending shares, in percent of potential output
consumption = 60.0
investment = 20.0 - B_I * (R - R_BAR)           # investment falls when R rises
government = 20.0
trade = net_exports(R, R_w=R_w)                 # equation (10)
by_pieces = consumption + investment + government + trade - 100
# Step 3: the sum against equation (11), and the slope with and without trade
print(f"Shares: C {consumption:.0f} + I {investment:.0f} + G {government:.0f} + NX {trade:+.0f} - 100 = {by_pieces:+.1f}%")
print(f"Equation (11): Y~ = {is_curve(R, a=foreign_shock(R_w)):+.1f}%")
print(f"Slope check: a 1-point rise in R moves Y~ by {is_curve(R + 1) - is_curve(R):+.1f} (open) "
      f"and {is_curve(R + 1, b_nx=0.0) - is_curve(R, b_nx=0.0):+.1f} (closed)")
```

```python
# kind: model
# Step 1: the foreign shock, b m, and the resting point x* of the inflation gap
a, bm = foreign_shock(R_BAR + RW_GAP), (B_I + B_NX) * M_BAR
x_star = a / bm                                 # resting point of the inflation gap
pi_e = PI_BAR
# Step 2: ten periods; each period expects last period's inflation
for t in range(1, 11):
    if t <= A_LAST:
        Y, pi = solve_asad(pi_e, a)
    else:
        Y, pi = solve_asad(pi_e, 0.0)           # the shock ends after period 9
    # x_t from step 3, valid while the shock lasts
    formula = x_star - x_star / (1 + bm * NU_BAR) ** t
    if t in (1, 2, 9):
        print(f"Period {t:2d}: Y~ = {Y:+.3f}%, pi = {pi:.3f}%   (step 3: pi = {PI_BAR + formula:.3f}%)")
    pi_e = pi
# Step 3: period 10, and a check that the last point lies on the AD curve
print(f"Period 10: Y~ = {Y:+.3f}%, pi = {pi:.3f}%   (the shock has ended: a recession)")
print(f"On the AD curve? {ad_output(pi, 0.0):+.3f} = {Y:+.3f}")
```

```python
# kind: model
# Step 1: equation (14), the yield on a bond with a 3% default probability
i_risky = 100 * ((1 + 0.02) / (1 - 0.03) - 1)
print(f"Risky yield: {i_risky:.2f}%, spread {i_risky - 2:.2f} points (equation 14: about 3)")
# Step 2: the interest bill at 100% debt, at a rate of 2% and of 6%
print(f"Interest bill at 100% debt: {100 * 2 / 100:.0f}% of GDP at 2%, {100 * 6 / 100:.0f}% of GDP at 6%")
# Step 3: equation (15), unit labor costs over ten years
ulc_south = (1.04 / 1.01) ** 10                 # wages +4%, productivity +1% a year
# wages and productivity both +1.5% a year
ulc_germany = (1.015 / 1.015) ** 10
print(f"Unit labor cost after 10 years: south x {ulc_south:.3f}, Germany x {ulc_germany:.3f}")
print(f"South's real exchange rate vs Germany: x {ulc_south / ulc_germany:.3f}  (equation 15: about 1.03^10 = {1.03 ** 10:.3f})")
```

```python
# kind: model
# Fig. 5's shock, a-bar = 2 in periods 1 to 9. `.loc[[0, 1, 2, ...]]` picks the
# rows of those periods, and `.round(3)` shows three decimals.
simulate(shock_list(2.0)).loc[[0, 1, 2, 8, 9, 10, 11]].round(3)
```

### Drawing and data tools

```python
# kind: folded
# @title Drawing tools: curves, points and arrows
def add_curve(fig, x, y, label, color, x_range, y_range, dash="solid"):
    """Draw one curve and write its label at its last point inside the axes.

    No label is written if label is "". A label such as "AS<sub>8</sub>" uses HTML to write AS with a
    subscript 8.

    Arguments
        fig              : the figure to draw on
        x, y             : the points of the curve (arrays)
        label            : the curve's name, e.g. "IS"
        color            : its color, e.g. TEAL
        x_range, y_range : the two axes, each as [lowest, highest]
        dash             : "solid" or "dash"
    """
    # Step 1: the curve, without a legend entry
    fig.add_trace(go.Scatter(x=x, y=y, mode="lines", name=label, showlegend=False,
                             line=dict(color=color, width=3, dash=dash)))
    # Step 2: the points inside both axes. `(x >= 0) & (y <= 8)` is True where both
    # conditions hold, and `x[inside]` keeps the values where `inside` is True.
    inside = (x >= x_range[0]) & (x <= x_range[1]) & (y >= y_range[0]) & (y <= y_range[1])
    # Step 3: the label at the last point inside; `[-1]` takes the last of them
    if inside.any() and label != "":
        fig.add_annotation(x=x[inside][-1], y=y[inside][-1], text=label, showarrow=False,
                           xanchor="left", yanchor="bottom", font=dict(color=color, size=14))


def add_point(fig, x, y, label, x0, y0, guides=True):
    """Mark the point (x, y) with a dot and a label, and dashed guides to the axes.

    Arguments
        fig    : the figure to draw on
        x, y   : the point
        label  : its letter, e.g. "B"
        x0, y0 : where the axes start, so the guides end there
        guides : True to draw the dashed lines to the axes
    """
    # Step 1: the dashed guides, from the vertical axis to the point and down
    if guides:
        fig.add_trace(go.Scatter(x=[x0, x, x], y=[y, y, y0], mode="lines", showlegend=False, hoverinfo="skip",
                                 line=dict(color="black", width=1, dash="dash")))
    # Step 2: the dot and its letter
    fig.add_trace(go.Scatter(x=[x], y=[y], mode="markers+text", text=[label], textposition="top right",
                             name=label, showlegend=False, textfont=dict(size=16),
                             marker=dict(color="black", size=10)))


def add_arrow(fig, x0, y0, x1, y1, color="black"):
    """Draw an arrow from (x0, y0) to (x1, y1), in axis units.

    Arguments
        fig    : the figure to draw on
        x0, y0 : where the arrow starts
        x1, y1 : where it points
        color  : its color
    """
    # nothing if the two points almost coincide. `add_annotation` with `axref="x"`
    # and `ayref="y"` draws an arrow from (`ax`, `ay`) to (`x`, `y`) in axis units.
    if abs(x1 - x0) + abs(y1 - y0) > 0.15:
        fig.add_annotation(x=x1, y=y1, ax=x0, ay=y0, xref="x", yref="y", axref="x", ayref="y", text="",
                           showarrow=True, arrowhead=3, arrowwidth=2, arrowcolor=color)
```

```python
# kind: folded
# @title Data tool: the list of countries
# Step 1: read the list of economies
country_info = pd.read_csv(DATA_URL + "countries.csv")
# Step 2: Bolivia's series for the charts of a fixed set of countries (one row per
# series and date; Bolivia's lines are hidden until clicked in the legend)
bolivia = pd.read_csv(DATA_URL + "bolivia.csv")
# Step 3: show four economies; `isin` keeps the rows whose country is in the list
country_info[country_info.country.isin(["Japan", "Germany", "Mexico", "Euro area"])]
```

```python
# kind: folded
# @title Color tool: a palette of 44 colors
# Step 1: the colors that are too pale on a white background
LIGHT = ["#F7E1A0", "#E2E2E2", "#FBE426", "#16FF32", "#1CFFCE", "#2ED9FF"]
# Step 2: `px.colors.qualitative.Dark24` and `.Alphabet` are lists of colors that
# Plotly provides, 24 + 26 colors; we keep 44 of them
PALETTE = []
for color in px.colors.qualitative.Dark24 + px.colors.qualitative.Alphabet:
    if color not in LIGHT and color != "#2E91E5":
        PALETTE.append(color)
# Step 3: Dark24's medium blue goes last: it is close to the book's navy
PALETTE.append("#2E91E5")
```

```python
# kind: folded
# @title Color tool: a color for every country
def group_colors(names, groups, fixed=None):
    """A color for each country that no other country in its groups uses, as far as the palette allows.

    Arguments
        names  : every country to color
        groups : the lists of countries shown together (the menu views)
        fixed  : {country: color} for the textbook's countries (None for no fixed colors)
    Returns
        a dictionary {country: color}
    """
    # Step 1: start from the fixed colors, and color the other countries A to Z
    colors = dict(fixed or {})
    for name in sorted(names):
        if name in colors:
            continue
        # Step 2: `score` gives every color a cost, lower is better: 1 for each country
        # that already uses it, 10 for each one in a large group (Europe has more
        # countries than there are colors) and 100 for each one in a group small enough
        # to avoid any clash
        score = {}
        for color in PALETTE:
            # 1 per country using it anywhere
            score[color] = list(colors.values()).count(color)
        for group in groups:
            if name in group:
                # `a if test else b` gives a when the test is True, b otherwise
                weight = 100 if len(group) <= len(PALETTE) else 10
                for other in group:
                    if colors.get(other) in score:
                        score[colors[other]] += weight
        # Step 3: `min(PALETTE, key=score.get)` picks the color with the lowest cost
        # (the first one on ties)
        best = min(PALETTE, key=score.get)
        # no free color: `PALETTE[::-1]`, the list in reverse order, starts the search
        # from the end of the list, so the leftovers take the last, rarely used colors
        if score[best] >= 10:
            best = min(PALETTE[::-1], key=score.get)
        colors[name] = best
    return colors
```

```python
# kind: folded
# @title Drawing tool: round ticks for a ratio-scale axis
def ratio_ticks(low, high):
    """Round tick values between low and high for a ratio-scale axis.

    Arguments
        low, high : the two ends of the axis
    Returns
        a list of tick values, or None (Plotly's own ticks) beyond a factor of 10
    """
    # Step 1: over a factor of 10 or more, Plotly's own ticks are fine
    if high / low >= 10:
        return None
    # Step 2: every round number between low and high
    ticks = []
    for power in range(-3, 6):
        for step in [1, 1.2, 1.5, 2, 2.5, 3, 4, 5, 6, 7, 8, 9]:
            if low <= step * 10 ** power <= high:
                ticks.append(round(step * 10 ** power, 6))
    return ticks
```

```python
# kind: folded
# @title Drawing tool: a note on the countries without data
def missing_note(wanted, found):
    """A second, smaller title line naming the chosen countries that have no data.

    Arguments
        wanted : the chosen countries
        found  : the countries that have data
    Returns
        the extra title line, or '' if all have data
    """
    # Step 1: the chosen countries without data
    missing = []
    for name in wanted:
        if name not in set(found):
            missing.append(name)
    # Step 2: the note. In a Plotly title, `<br>` starts a new line and
    # `<sup>...</sup>` writes smaller text.
    if len(missing) == 0:
        return ""
    if len(missing) > 3:
        return f"<br><sup>no data for {len(missing)} of the chosen countries</sup>"
    # `", ".join(missing)` glues the names into one text, with ", " between them
    return "<br><sup>no data: " + ", ".join(missing) + "</sup>"
```

```python
# kind: folded
# @title Drawing tools: the highest and lowest values, and the order of the bars
def high_low(values, fmt=".0f"):
    """The countries with the highest and the lowest value, for the titles: 'A 12, B 3'.

    Arguments
        values : one value per country (a pandas Series with the countries as index)
        fmt    : the format code of the numbers, e.g. ".1f" for one decimal
    Returns
        the text, with one name only for one country
    """
    # In f"{value:{fmt}}" the format itself is a variable: fmt=".0f" shows no
    # decimals, ".1f" one. `idxmax()` gives the country with the highest value.
    text = f"{values.idxmax()} {values.max():{fmt}}"
    if len(values) > 1:
        text = text + f", {values.idxmin()} {values.min():{fmt}}"
    return text


def book_order(countries, book):
    """The textbook's countries in the textbook's order, then the others alphabetically.

    Arguments
        countries : the countries of a bar chart
        book      : the textbook's countries, in the textbook's order
    Returns
        the list of countries in that order
    """
    # Step 1: the textbook's countries first
    order = []
    for name in book:
        if name in countries:
            order.append(name)
    # Step 2: then the others, A to Z
    for name in sorted(countries):
        if name not in order:
            order.append(name)
    return order


# Try the tools: ticks from 67 to 142 and from 1 to 50, a missing country, and the
# highest and the lowest of three values
print(ratio_ticks(67, 142), ratio_ticks(1, 50), missing_note(("Japan", "Kosovo"), ["Japan"]))
print(high_low(pd.Series({"Japan": 2.4, "Switzerland": 2.2, "United States": 4.0}), ".1f"))
```

## Exchange rates in the long run

### Fig. 1: The U.S. exchange rate versus the yen and the euro

```python
# kind: model
# Load the data of Fig. 1. `parse_dates=["date"]` tells `read_csv` that the column
# `date` holds dates, so Plotly draws a proper time axis. `.tail()` shows the last
# five rows. The euro only exists since 1999, so the column `eur_per_usd` is empty
# (NaN, "not a number") before that.
fx = pd.read_csv(DATA_URL + "fig20-1.csv", parse_dates=["date"])
fx.tail()
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, the yen and the euro lines
# Step 1: the yen line, in blue
fig = px.line(
    fx,
    x="date",
    y="yen_per_usd",
    labels={"date": "Year", "yen_per_usd": "Yen per dollar"},
    title="Yen per dollar: 358 in 1971, 84 in 1995, between 76 and 162 since then",
)
fig.update_traces(line_color=BLUE, name="Yen per dollar")
# Step 2: `add_scatter(..., yaxis="y2")` adds the euro line on a second vertical axis
fig.add_scatter(
    x=fx.date,
    y=fx.eur_per_usd,
    name="Euros per dollar",
    yaxis="y2",
    line=dict(color=TEAL),
    showlegend=False,
)
# Step 2b: Bolivia's official rate, on a third, hidden scale of its own, from 1987,
# after the redenomination (the earlier rates are almost 0 in today's bolivianos);
# it waits in the legend until clicked (`hide_bolivia`)
bol_fx = bolivia[bolivia.series == "fx_monthly"]
bol_fx = bol_fx[bol_fx.date >= "1987-01-01"]
fig.add_scatter(
    x=pd.to_datetime(bol_fx.date),
    y=bol_fx.value,
    name="Bolivia (bolivianos per dollar, own scale)",
    yaxis="y3",
    line=dict(color=BOLIVIA_COLOR),
)
hide_bolivia(fig);  # the `;` keeps the chart hidden until the next cell completes it
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, two vertical scales and their labels
# Step 3: the two vertical axes. `yaxis2=dict(overlaying="y", side="right")` places
# the second one on the right; `hovermode="x unified"` shows both values of the
# month you point at in one box
fig.update_layout(
    hovermode="x unified",
    # the legend lists only Bolivia's line, in the empty bottom-left corner
    showlegend=True,
    legend=dict(x=0.01, y=0.02, xanchor="left", yanchor="bottom",
                bgcolor="rgba(0,0,0,0)"),
    # Bolivia's scale: no ticks (the hover box shows the values), from zero, so
    # that its line starts above the legend
    yaxis3=dict(overlaying="y", visible=False, rangemode="tozero"),
    xaxis=dict(range=["1970-01-01", "2028-01-01"]),
    yaxis=dict(
        title="Yen per dollar (left scale)",
        range=[50, 400],
        tickvals=[100, 200, 300, 400],
        color=BLUE,
    ),
    yaxis2=dict(
        title="Euros per dollar (right scale)",
        range=[0.6, 1.3],
        tickvals=[0.75, 1.0, 1.25],
        color=TEAL,
        overlaying="y",
        side="right",
        showgrid=False,
    ),
)
# Step 4: a label on each line says which axis it uses
fig.add_annotation(
    x="1990-01-01",
    y=320,
    text="yen line: left axis",
    showarrow=False,
    font=dict(color=BLUE, size=13),
)
fig.add_annotation(
    x="2021-06-01",
    y=1.22,
    yref="y2",
    text="euro line: right axis",
    showarrow=False,
    font=dict(color=TEAL, size=13),
)
fig.show()
```

```python
# kind: model
# The exchange rates in the months that the text mentions. `pd.to_datetime([...])`
# turns a list of texts into dates, so that they match the row labels
months = pd.to_datetime(
    [
        "1971-01-01",
        "1995-04-01",
        "1995-07-01",
        "2023-05-01",
        "1999-03-01",
        "2002-02-01",
        "2008-07-01",
        "2026-09-01",
    ]
)
# `fx.set_index("date")` uses the dates as row labels, and `.loc[months]` picks
# the rows by label
fx.set_index("date").loc[months].round(3)
```

```python
# kind: model
# Your turn: try it here

```

```python
# kind: model
# Load the monthly rates of 25 currencies against the dollar
fx_all = pd.read_csv(DATA_URL + "fx_monthly.csv")
# `.str[:4]` keeps the first four characters of each text (the year of "1999-01"),
# and `.astype(int)` turns them into numbers
fx_all["year"] = fx_all.date.str[:4].astype(int)
# adding text columns with `+` glues the texts together: "Japan (yen)"
fx_all["label"] = fx_all.country + " (" + fx_all.currency + ")"
fx_all.tail(3)
```

```python
# kind: model
def dollar_index_data(countries, base):
    """The price of a dollar in each chosen currency, as an index (Fig. 1).

    index = 100 x (currency per dollar) / (its average in the base year)

    Arguments
        countries : the countries (or currency areas) to show
        base      : the base year, in which every index is 100
    Returns
        picked : one row per currency and month, with the index in the column "index"
        title  : the chart's title: the highest and the lowest latest index, and the
                 currencies that have no data in the base year
    """
    # Step 1: the chosen currencies. `isin(countries)` is True in the rows whose
    # country is in the list
    picked = fx_all[fx_all.country.isin(countries)].copy()
    # Step 2: each currency's average in the base year: `groupby("country").mean()`
    # averages the base-year months of each country
    level = picked[picked.year == base].groupby("country").per_usd.mean()
    # Step 3: the index. `.map(level)` looks up that average for every row
    picked["index"] = (100 * picked.per_usd / picked.country.map(level)).round(1)
    # a currency with no data in the base year gets NaN, and `dropna` removes it
    picked = picked.dropna(subset=["index"])
    # Step 4: the title names the highest and the lowest latest index (`high_low`)
    latest = picked.groupby("country")["index"].last()     # each currency's last month
    title = f"No data in {base} for these currencies"
    if len(latest) > 0:
        title = f"Price of a dollar ({base} = 100), latest: " + high_low(latest)
    # `missing_note` adds the chosen currencies without data in the base year
    return picked, title + missing_note(countries, level.index)
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, the price of a dollar in any currency
# Bolivia's official rate (IMF, file bolivia.csv) joins the 25 currencies, in the
# same columns, from January 1985, so that the hyperinflation shows and no month
# rounds to 0.0 (the old-peso rates before it are almost 0 in today's bolivianos);
# `if` adds it only once, even when the cell runs again
if "Bolivia" not in set(fx_all.country):
    bol_fx = bolivia[bolivia.series == "fx_monthly"]
    bol_fx = bol_fx[bol_fx.date >= "1985-01-01"]
    bol_rows = pd.DataFrame(
        {
            "iso3": "BOL",
            "country": "Bolivia",
            "currency": "boliviano",
            "date": bol_fx.date.str[:7],
            "per_usd": bol_fx.value,
        }
    )
    bol_rows["year"] = bol_rows.date.str[:4].astype(int)
    bol_rows["label"] = "Bolivia (boliviano)"
    fx_all = pd.concat([fx_all, bol_rows], ignore_index=True)

# Every currency gets a fixed color (`group_colors`), all of them in one legend;
# Bolivia's color is outside the palette, so no other currency changes color
FX_COLORS = group_colors(
    fx_all.label.unique(),
    [list(fx_all.label.unique())],
    {
        "Japan (yen)": BLUE,
        "Euro area (euro)": TEAL,
        "Bolivia (boliviano)": BOLIVIA_COLOR,
    },
)


def dollar_index(countries=("Japan", "Euro area"), base=1999, scale="linear"):
    """The price of a dollar in any currencies, as an index (100 in the base year).

    Draws Fig. 1 for any currency (inspired by Fig. 20.1 in Jones).

    Arguments
        countries : the countries (or currency areas) to show
        base      : the base year, in which every index is 100
        scale     : "linear", or "ratio" for a ratio (log) scale
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (dollar_index_data)
    picked, title = dollar_index_data(countries, base)
    # Step 2: one line per currency, in its fixed color; `log_y=True` draws a ratio
    # scale, on which equal distances are equal percentage changes
    fig = px.line(
        picked,
        x="date",
        y="index",
        color="label",
        hover_name="label",
        color_discrete_map=FX_COLORS,
        log_y=(scale == "ratio"),
        title=title,
        labels={"date": "Year", "index": f"Price of a dollar ({base} = 100)"},
    )
    # Step 3: the dotted line at 100, the base year's price of a dollar.
    # `add_hline` draws a horizontal line across the whole figure
    fig.add_hline(y=100, line_dash="dot", line_color=GRAY)
    # round tick values on the ratio scale (`ratio_ticks`)
    if scale == "ratio" and len(picked) > 0:
        fig.update_yaxes(
            tickvals=ratio_ticks(picked["index"].min(), picked["index"].max())
        )
    # the axis starts in 1965, so that no tick label sits in the corner
    fig.update_layout(legend_title_text="", xaxis_range=["1965-01-01", "2027-06-01"])
    return fig
```

```python
# kind: widget
# Fig. 1 for any currency. `interact` turns each argument of dollar_index into a
# control and draws the figure again every time you change one: `SelectMultiple` is
# a list from which you can choose several items, `Dropdown` a menu and
# `ToggleButtons` a row of buttons. The `;` at the end only hides an extra line.
interact(
    dollar_index,
    countries=SelectMultiple(options=sorted(fx_all.country.unique()),
                             value=("Japan", "Euro area"), rows=8,
                             description="currencies", style=WIDE),
    base=Dropdown(options=[1971, 1985, 1999, 2010, 2020], value=1999,
                  description="base year", style=WIDE),
    scale=ToggleButtons(options=["linear", "ratio"], value="linear",
                        description="scale", style=WIDE),
);
```

```python
# kind: website
# @title Website version: all 25 currencies (click the legend) and scale buttons
# all 25 currencies; only the yen and the euro are drawn at the start
fig = dollar_index(tuple(fx_all.country.unique()), base=1999)
legend_only(fig, ["Japan (yen)", "Euro area (euro)"])
# Bolivia's line waits in the legend too, tagged for the ?show=BOL link
hide_bolivia(fig)
# two buttons above the chart. `updatemenus` adds buttons to the figure itself, and
# each button runs `relayout` with new axis settings, so it works on the website too
fig.update_layout(
    title="Price of a dollar in 25 currencies, 1999 = 100",
    margin=dict(t=110),
    updatemenus=[
        dict(
            type="buttons",
            direction="right",
            x=0,
            y=1.02,
            xanchor="left",
            yanchor="bottom",
            buttons=[
                dict(
                    label="linear scale",
                    method="relayout",
                    args=[{"yaxis.type": "linear", "yaxis.autorange": True}],
                ),
                dict(
                    label="ratio scale",
                    method="relayout",
                    args=[{"yaxis.type": "log", "yaxis.autorange": True}],
                ),
            ],
        )
    ],
)
fig
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 2: Inflation in the United States and Japan

```python
# kind: model
# Load the data of Fig. 2: consumer-price inflation, percent per year
inflation = pd.read_csv(DATA_URL + "fig20-2.csv")
inflation.tail()
```

```python
# kind: model
# From the wide shape to the long one. Step 1: the columns get country names
wide_to_long = inflation.rename(
    columns={"inflation_us": "United States", "inflation_jpn": "Japan"}
)
# Step 2: `melt(id_vars="year")` turns the country columns into rows: one row per
# year and country, with the old column name in `country` and the value in
# `inflation`. That long shape is what `px.line(..., color="country")` needs.
wide_to_long = wide_to_long.melt(
    id_vars="year",
    var_name="country",
    value_name="inflation",
)
wide_to_long.tail(3)
```

```python
# kind: model
# Load the World Bank's inflation data: one row per country and year
inflation_all = pd.read_csv(DATA_URL + "inflation_wdi.csv")
# how many economies, and which years
print(
    inflation_all.country.nunique(),
    "economies,",
    inflation_all.year.min(),
    "to",
    inflation_all.year.max(),
)
inflation_all[inflation_all.country == "Japan"].tail(3)
```

```python
# kind: model
def inflation_data(countries):
    """Inflation of the chosen countries, and the title of Fig. 2.

    The title reports the highest and the lowest mean inflation over 1971-2024.

    Arguments
        countries : the countries to show
    Returns
        picked : one row per country and year, inflation in percent
        title  : the chart's title, with the mean inflation rates
    """
    # Step 1: the chosen countries
    picked = inflation_all[inflation_all.country.isin(countries)]
    # Step 2: each country's mean inflation over 1971-2024
    span = picked[(picked.year >= 1971) & (picked.year <= 2024)]
    means = span.groupby("country").inflation.mean()
    # Step 3: the title names the highest and the lowest mean
    title = "No inflation data for these countries"
    if len(means) > 0:
        title = "Mean inflation 1971–2024 (%): " + high_low(means, ".1f")
    # a hyperinflation: the axis stops at 100 percent, and the title says so
    if len(picked) > 0 and picked.inflation.max() > 100:
        title = title + "; axis cut at 100"
    return picked, title + missing_note(countries, means.index)
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, inflation in any countries
# Step 1: the groups of the website menu, and a fixed color for every country
INFLATION_GROUPS = country_groups(
    inflation_all.country.unique(),
    ["United States", "Japan"],
    "Textbook: U.S. and Japan",
)
INFLATION_COLORS = group_colors(
    inflation_all.country.unique(),
    INFLATION_GROUPS.values(),
    {"United States": BLUE, "Japan": TEAL},
)


def inflation_chart(countries=("United States", "Japan")):
    """Consumer-price inflation of any countries, percent per year.

    Draws Fig. 2 (inspired by Fig. 20.2 in Jones) for any list of countries.

    Arguments
        countries : the countries to show
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (inflation_data)
    picked, title = inflation_data(countries)
    # Step 2: the top of the axis: at least 25 percent, at most 100
    top = 25.0
    if len(picked) > 0:
        top = min(max(25.0, 1.05 * picked.inflation.max()), 100.0)
    # Step 3: one line per country; `color_discrete_map` fixes each country's color
    fig = px.line(
        picked,
        x="year",
        y="inflation",
        color="country",
        hover_name="country",
        color_discrete_map=INFLATION_COLORS,
        title=title,
        labels={"year": "Year", "inflation": "Inflation (percent per year)"},
    )
    # the dashed line at zero: below it, prices fall
    fig.add_hline(y=0, line_dash="dash", line_color=GRAY)
    # Step 4: the bottom of the axis, at least 3 points below zero.
    # `a if c else b` is a when c is true, and b otherwise
    bottom = min(-3.0, picked.inflation.min() - 1) if len(picked) > 0 else -3.0
    # the axis starts in 1955, so that 1960 is not a tick label in the corner
    fig.update_layout(
        yaxis_range=[bottom, top],
        xaxis_range=[1955, 2026],
        legend_title_text="",
    )
    return fig
```

```python
# kind: widget
# Fig. 2 for any countries: hold Ctrl (Cmd on a Mac) to choose several
interact(
    inflation_chart,
    countries=SelectMultiple(options=sorted(inflation_all.country.unique()),
                             value=("United States", "Japan"),
                             rows=8, description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 2 with a menu of country groups
# one picture of Fig. 2 per country group; the menu shows one at a time.
# `with_bolivia` adds Bolivia's line to the legend of every group, a click away
menu_figure(with_bolivia(inflation_chart), INFLATION_GROUPS)
```

```python
# kind: model
# Mean inflation in each period, and the gap between the two countries
for first, last in [(1971, 1995), (1996, 2024), (1971, 2024)]:
    span = inflation[(inflation.year >= first) & (inflation.year <= last)]
    us, jp = span.inflation_us.mean(), span.inflation_jpn.mean()
    print(f"{first}–{last}: United States {us:.2f}%, Japan {jp:.2f}%, "
          f"gap {us - jp:.2f} points a year")
```

```python
# kind: model
# Load every release of the Big Mac index since 2000
big_mac = pd.read_csv(DATA_URL + "big_mac.csv")
big_mac.head()
```

```python
# kind: model
# The economies of the textbook's Table 20.1, in its order
BOOK_ROWS = [
    "United States",
    "Norway",
    "Euro area",
    "Mexico",
    "China",
    "Japan",
    "South Africa",
    "India",
]


def big_mac_table(release="2022-07-01"):
    """Table 20.1: Big Mac prices in local currency and in dollars, for one release.

    The dollar price is the local price divided by the exchange rate; vs_US_percent
    compares it with the U.S. dollar price.

    Arguments
        release : the date of the release, e.g. "2022-07-01"
    Returns
        a table with one row per economy of Table 20.1
    """
    # Step 1: one release. `set_index("country")` uses the country names as row
    # labels, and `.loc[BOOK_ROWS]` picks the rows in the order of the list
    table = big_mac[big_mac.release == release].set_index("country").loc[BOOK_ROWS]
    # Step 2: dearer (+) or cheaper (-) than in the U.S., in percent. A new column
    # is created simply by assigning to it
    us_price = table.loc["United States", "dollar_price"]
    table["vs_US_percent"] = 100 * (table.dollar_price / us_price - 1)
    columns = ["local_price", "currency", "ex_rate", "dollar_price", "vs_US_percent"]
    return table[columns].round(2)
```

```python
# kind: model
# The release of July 2022, with the textbook's dollar prices in the last column
table = big_mac_table("2022-07-01")
table["textbook"] = pd.Series(
    {
        "United States": 5.15,
        "Norway": 6.26,
        "Euro area": 4.74,
        "Mexico": 3.43,
        "China": 3.56,
        "Japan": 2.83,
        "South Africa": 2.34,
        "India": 2.39,
    }
)
table
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 3: The real exchange rate for Japan

```python
# kind: model
# Load the data of Fig. 3: Japan's real exchange rate, Penn World Table, 1971 = 100
rer = pd.read_csv(DATA_URL + "fig20-3.csv")
rer.tail()
```

```python
# kind: model
# Step 1: yen per dollar, yearly average. `fx.date.dt.year` takes the year out of
# each date, and `groupby("year").yen_per_usd.mean()` averages the 12 months
fx["year"] = fx.date.dt.year
yen = fx.groupby("year").yen_per_usd.mean()

# Step 2: the consumer price levels, 1971 = 1. `.cumprod()` is the cumulative
# product: it multiplies the growth factors year after year, P_t = P_t-1 (1 + pi_t/100)
prices = inflation[inflation.year >= 1971].set_index("year")
growth_us = 1 + prices.inflation_us / 100
growth_jp = 1 + prices.inflation_jpn / 100
P_us = growth_us.cumprod() / growth_us.loc[1971]
P_jp = growth_jp.cumprod() / growth_jp.loc[1971]

# Step 3: the dollar price of Japanese goods relative to U.S. goods, (P_Japan / E) /
# P_US. Dividing two pandas series lines up their rows by year automatically
estimate = (P_jp / yen) / P_us
estimate = (100 * estimate / estimate.loc[1971]).dropna()  # index, 1971 = 100
estimate.loc[[1971, 1995, 2023, 2024]].round(1)
```

```python
# kind: model
# Step 1: the two measures side by side. `pd.DataFrame({...})` builds a table from a
# dictionary of series, one column each, lined up by year
compare = pd.DataFrame(
    {
        "Penn World Table (GDP prices)": rer.set_index("year").rer_jpn,
        "Our estimate (consumer prices)": estimate,
    }
)
compare.index.name = "year"
# Step 2: the long shape, without the years that one measure lacks
compare = compare.reset_index()
compare = compare.melt(id_vars="year", var_name="measure", value_name="rer").dropna()
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, the real exchange rate for Japan, two measures
# Step 1: one line per measure; `line_dash="measure"` draws them with different dash
# styles
fig = px.line(
    compare,
    x="year",
    y="rer",
    color="measure",
    line_dash="measure",
    hover_name="measure",
    color_discrete_sequence=[BLUE, TEAL],
    range_y=[50, 320],
    labels={
        "year": "Year",
        "rer": "Real exchange rate of Japan (1971 = 100)",
        "measure": "",
    },
    title="Japan's real exchange rate rose 2.5-fold from 1971 to 1995, then fell back",
)
# Step 2: the dotted line at the 1971 level, and the legend in the top right corner
fig.add_hline(y=100, line_dash="dot", line_color=GRAY)
fig.update_layout(legend=dict(x=0.99, y=0.99, xanchor="right", yanchor="top"))
# Step 3: Bolivia's real exchange rate, the same Penn World Table measure, 1971 = 100.
# `.astype(int)` turns the years, stored as text, into numbers
bol_rer = bolivia[bolivia.series == "rer_pwt"].copy()
bol_rer["year"] = bol_rer.date.astype(int)
bol_rer = bol_rer.set_index("year").value.loc[1971:]
fig.add_scatter(
    x=bol_rer.index,
    y=(100 * bol_rer / bol_rer.loc[1971]).round(1),
    name="Bolivia (Penn World Table)",
    line=dict(color=BOLIVIA_COLOR),
)
# it waits in the legend until clicked (`hide_bolivia`)
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# Step 1: the factor by which the law of one price moves the yen-dollar rate from
# 1971 to 1995: the product of the yearly factors (1 + pi_Japan/100) / (1 + pi_US/100).
# `.prod()` multiplies all the values of a series, here the 24 yearly factors
years = inflation[(inflation.year >= 1972) & (inflation.year <= 1995)]
ratio = ((1 + years.inflation_jpn / 100) / (1 + years.inflation_us / 100)).prod()
# Step 2: the 1995 rate that the law of one price predicts, and the actual one
print(f"Yen per dollar, 1971 average:                     {yen[1971]:.0f}")
print(f"1995 rate predicted by the law of one price:      {yen[1971] * ratio:.0f}")
print(f"Actual 1995 average:                              {yen[1995]:.0f}")
```

```python
# kind: model
# The latest release, for the economies with GDP data, sorted from the poorest
latest = big_mac[big_mac.release == big_mac.release.max()]
latest = latest.dropna(subset=["gdp_pc_2023"])
latest.sort_values("gdp_pc_2023").head(3)
```

```python
# kind: model
# Step 1: drop Venezuela
latest = latest[latest.iso3 != "VEN"].copy()
# Step 2: labels for the economies of Table 20.1 only. `.where(condition, "")` keeps
# a value where the condition holds and puts "" elsewhere
latest["label"] = latest.country.where(latest.country.isin(BOOK_ROWS), "")
# Step 3: each label above its point. `latest.loc[rows, "position"] = ...` changes
# one column in the chosen rows only: China's label goes below, off the fitted line
latest["position"] = "top center"
latest.loc[latest.country == "China", "position"] = "bottom center"
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, Big Mac prices and GDP per person
# Step 1: one point per economy. `log_x=True` puts GDP per person on a ratio scale,
# `trendline="ols"` adds the best-fitting straight line, and
# `trendline_options=dict(log_x=True)` fits that line to the logarithm of GDP, so
# that it is straight on the ratio scale
fig = px.scatter(
    latest,
    x="gdp_pc_2023",
    y="dollar_price",
    text="label",
    hover_name="country",
    log_x=True,
    trendline="ols",
    trendline_options=dict(log_x=True),
    range_x=[4000, 150000],
    range_y=[0, 10],
    labels={
        "gdp_pc_2023": "GDP per person, 2023 (2021 dollars, ratio scale)",
        "dollar_price": "Price of a Big Mac in dollars (July 2026)",
    },
    title="Big Macs cost more in richer countries: the Balassa-Samuelson effect",
)
# Step 2: teal points. `fig.data[0]` is the first trace of the figure (the points),
# and we give it one text position per point
fig.update_traces(marker=dict(size=9, color=TEAL))
fig.data[0].textposition = list(latest.position)
# Step 3: round tick values on both axes
fig.update_layout(
    xaxis=dict(
        tickvals=[5000, 10000, 20000, 50000, 100000],
        ticktext=["5k", "10k", "20k", "50k", "100k"],
    ),
    yaxis=dict(tickvals=[2, 4, 6, 8, 10]),
)
# Step 4: Bolivia has no McDonald's, so no Big Mac price. A proxy: the U.S. price
# times Bolivia's price level of GDP relative to the U.S. (Penn World Table, 2023)
us_price = latest[latest.iso3 == "USA"].dollar_price.iloc[0]
in_2023 = (bolivia.series == "rer_pwt") & (bolivia.date == "2023")
bol_level = bolivia[in_2023].value.iloc[0]
bol_gdp = bolivia[bolivia.series == "gdp_pc_pwt"].value.iloc[0]
fig.add_scatter(
    x=[bol_gdp],
    y=[round(us_price * bol_level, 2)],
    mode="markers",
    marker=dict(symbol="diamond", size=12, color=BOLIVIA_COLOR),
    name="Bolivia (proxy: U.S. Big Mac price × price level)",
    showlegend=True,
)
# it waits in the legend, in the empty top-left corner, until clicked (`hide_bolivia`)
fig.update_layout(
    legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top", bgcolor="rgba(0,0,0,0)")
)
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# Your turn: try it here

```

```python
# kind: model
# Load the real exchange rates of 185 economies, and look at Japan in three years
rer_all = pd.read_csv(DATA_URL + "rer_pwt.csv")
rer_all[(rer_all.country == "Japan") & (rer_all.year.isin([1971, 1995, 2023]))]
```

```python
# kind: model
def rer_data(countries, measure):
    """The real exchange rate of the chosen countries, and the title of the chart.

    The index divides each country's rer by its 1971 value; the level is rer x 100
    (the U.S. = 100 in every year).

    Arguments
        countries : the countries to show
        measure   : "index, 1971 = 100" or "level, U.S. = 100"
    Returns
        picked : one row per country and year, with the measure in the column "value"
        title  : the chart's title, with the highest and the lowest value in 2023
    """
    # Step 1: the chosen countries, and the measure
    picked = rer_all[rer_all.country.isin(countries)].copy()
    if measure == "index, 1971 = 100":
        # each country's 1971 value, looked up for every row with `.map(start)`
        start = picked[picked.year == 1971].set_index("country").rer
        picked["value"] = (100 * picked.rer / picked.country.map(start)).round(1)
        picked = picked[picked.year >= 1971]
    else:
        picked["value"] = (100 * picked.rer).round(1)    # the U.S. = 100 in every year
    picked = picked.dropna(subset=["value"])
    # Step 2: the title names the highest and the lowest value in 2023
    last = picked[picked.year == 2023].set_index("country").value
    title = "No data for these countries"
    if len(last) > 0:
        title = "Real exchange rate in 2023: " + high_low(last)
    return picked, title + missing_note(countries, picked.country.unique())
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, the real exchange rate of any countries
# Step 1: the website menu, and what each menu view shows (the countries with data in
# 1971, since the index needs a 1971 value)
RER_GROUPS = country_groups(rer_all.country.unique(), ["Japan"], "Textbook: Japan")
in_1971 = rer_all[(rer_all.year == 1971) & rer_all.rer.notna()].country.unique()
shown = country_groups(in_1971, ["Japan"], "Textbook: Japan")
# Step 2: a fixed color for every country; no two countries of a menu view share one
RER_COLORS = group_colors(
    rer_all.country.unique(),
    list(shown.values()) + list(RER_GROUPS.values()),
    {"Japan": BLUE},
)


def rer_chart(countries=("Japan",), measure="index, 1971 = 100"):
    """The price of a country's GDP relative to U.S. GDP (Penn World Table).

    Draws Fig. 3 for any countries (inspired by Fig. 20.3 in Jones).

    Arguments
        countries : the countries to show
        measure   : "index, 1971 = 100" or "level, U.S. = 100"
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (rer_data)
    picked, title = rer_data(countries, measure)
    # Step 2: one line per country, in its fixed color
    fig = px.line(
        picked,
        x="year",
        y="value",
        color="country",
        hover_name="country",
        color_discrete_map=RER_COLORS,
        title=title,
        labels={"year": "Year", "value": f"Real exchange rate ({measure})"},
    )
    # Step 3: the dotted line at 100; the axis starts in 1945, so that 1950 is not a
    # tick label in the corner
    fig.add_hline(y=100, line_dash="dot", line_color=GRAY)
    fig.update_layout(legend_title_text="", xaxis_range=[1945, 2025])
    return fig
```

```python
# kind: widget
# Fig. 3 for any countries, as an index or as a level
interact(
    rer_chart,
    countries=SelectMultiple(options=sorted(rer_all.country.unique()), value=("Japan",),
                             rows=8, description="countries", style=WIDE),
    measure=ToggleButtons(options=["index, 1971 = 100", "level, U.S. = 100"],
                          value="index, 1971 = 100", description="measure", style=WIDE),
);
```

```python
# kind: website
# @title Website version: the real exchange rate (index, 1971 = 100), country menu
# one picture per country group; the menu shows one at a time.
# `with_bolivia` adds Bolivia's line to the legend of every group, a click away
menu_figure(with_bolivia(rer_chart), RER_GROUPS)
```

```python
# kind: model
# Daily trade in foreign exchange against daily GDP, in billions of dollars
forex_per_day = 5000                         # billions of dollars traded per day
# U.S. GDP of 25 trillion dollars a year, per day
us_gdp_per_day = 25000 / 365
world_gdp_per_day = us_gdp_per_day / 0.15    # the U.S. produces about 15% of world GDP
print(f"U.S. GDP per day: {us_gdp_per_day:.0f} billion dollars")
print(f"Foreign exchange traded per day = {forex_per_day / us_gdp_per_day:.0f} "
      f"times U.S. daily GDP")
print(f"... and {forex_per_day / world_gdp_per_day:.0f} times world daily GDP")
```

## The open economy in the short-run model

### Fig. 4: Increasing interest rates and the IS curve

```python
# kind: model
def tightening_point(R_new, b_nx, b_i):
    """Output after the central bank raises R, and its two channels (Fig. 4).

    Equation (11) with a = 0:  Y~' = -(b_i + b_nx) (R' - r-bar)

    Arguments
        R_new : the new real interest rate, R' (%)
        b_nx  : the interest sensitivity of net exports, b-bar_nx
        b_i   : the interest sensitivity of investment, b-bar_i
    Returns
        Y_new  : short-run output at R', point B (%)
        invest : the fall through investment, -b_i (R' - r-bar)
        trade  : the fall through net exports, -b_nx (R' - r-bar)
    """
    # point B on the open-economy IS curve, equation (11)
    Y_new = is_curve(R_new, b_i=b_i, b_nx=b_nx)
    # the two channels; + 0.0 turns -0.0 into 0.0, so the title never shows "-0.0"
    invest = -b_i * (R_new - R_BAR) + 0.0
    trade = -b_nx * (R_new - R_BAR) + 0.0
    return Y_new, invest, trade
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, increasing interest rates and the IS curve
# Step 1: the real interest rates at which we draw the IS curves.
# `np.linspace(9, 2, 141)` gives 141 evenly spaced values from 9 down to 2
R_LINE = np.linspace(9, 2, 141)              # high to low: the label goes at R = 2
R_UP = np.linspace(2, 9, 141)                # low to high: the label goes at the top
X_IS, R_AXIS = [-11, 5], [2, 9]              # fixed axes: you see the curve turn


def tightening(R_new=6.0, b_nx=B_NX, b_i=B_I):
    """The IS curve when the central bank raises R from r-bar to R_new.

    Draws Fig. 4 (adapted from Fig. 20.4 in Jones): the economy moves along the IS
    curve from A to B. The dashed gray line is the IS curve without trade.

    Arguments
        R_new : the new real interest rate, R' (%)
        b_nx  : the interest sensitivity of net exports, b-bar_nx
        b_i   : the interest sensitivity of investment, b-bar_i
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (tightening_point)
    Y_new, invest, trade = tightening_point(R_new, b_nx, b_i)
    # Step 2: the IS curve without trade (dashed gray), then the open-economy one
    fig = go.Figure()
    if b_nx > 0:
        closed = is_curve(R_UP, b_i=b_i, b_nx=0.0)
        add_curve(fig, closed, R_UP, "IS without trade", GRAY, X_IS, R_AXIS, "dash")
    open_is = is_curve(R_LINE, b_i=b_i, b_nx=b_nx)
    add_curve(fig, open_is, R_LINE, "IS", BLUE, X_IS, R_AXIS)
    # Step 3: point A, and point B unless the rate does not change (B is then A)
    add_point(fig, 0.0, R_BAR, "A", X_IS[0], R_AXIS[0])
    if R_new != R_BAR:
        add_point(fig, Y_new, R_new, "B", X_IS[0], R_AXIS[0])
    # Step 4: the interest rate rises (arrow on the left) ...
    add_arrow(fig, X_IS[0] + 0.6, R_BAR, X_IS[0] + 0.6, R_new)
    # ... and output falls (arrow at the bottom)
    add_arrow(fig, 0.0, R_AXIS[0] + 0.3, Y_new, R_AXIS[0] + 0.3)
    # Step 5: the title reports the new output and its two channels
    fig.update_layout(
        title=(
            f"R′ = {R_new:.1f}%  →  Ỹ′ = {Y_new + 0.0:.1f}%   "
            f"(investment {invest:.1f}, net exports {trade:.1f})"
        ),
        xaxis=dict(
            title="Short-run output, Ỹ (percent)",
            range=X_IS,
            tickvals=list(range(-10, 5, 2)),
            zeroline=False,
        ),
        yaxis=dict(
            title="Real interest rate, R (percent)",
            range=R_AXIS,
            tickvals=list(range(3, 9)),
            zeroline=False,
        ),
    )
    return fig
```

```python
# kind: widget
# Fig. 4 with sliders; `FloatSlider` is a slider for decimal numbers
interact(
    tightening,
    R_new=FloatSlider(value=6.0, min=4.0, max=7.5, step=0.5,
                      description="new real interest rate R′ (%)", style=WIDE),
    b_nx=FloatSlider(value=1.0, min=0.0, max=2.0, step=0.25,
                     description="net-export sensitivity b̄ₙₓ", style=WIDE),
    b_i=FloatSlider(value=1.0, min=0.5, max=2.0, step=0.25,
                    description="investment sensitivity b̄ᵢ", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 4 with a precomputed slider for net-export sensitivity
# one picture of Fig. 4 per value of b_nx; the slider shows one at a time
slider_figure(
    tightening,
    "b_nx",
    [0.0, 0.5, 1.0, 1.5, 2.0],     # the values of b_nx
    start=1.0,
    label="net-export sensitivity b̄ₙₓ",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 5: An increase in foreign interest rates

```python
# kind: model
def foreign_shock_path(gap, b_nx, m):
    """The economy's path when the foreign real interest rate rises (Fig. 5).

    Equation (11): a-bar = b_nx (R_w - r-bar) in periods 1 to A_LAST, then
    equation (13) in every period (simulate)

    Arguments
        gap  : the foreign rate minus r-bar, R_w - r-bar (points)
        b_nx : the interest sensitivity of net exports, b-bar_nx
        m    : the policy response, m-bar
    Returns
        a    : the demand shock from abroad, a-bar
        b    : the interest sensitivity of spending, b-bar = b_i + b_nx
        path : one row per period: shock, expected inflation, output Y and inflation pi
    """
    # Step 1: equation (11): the demand shock from abroad
    a = foreign_shock(R_BAR + gap, b_nx)
    # Step 2: trade makes spending more sensitive to the interest rate
    b = B_I + b_nx
    # Step 3: the AS/AD model, period by period
    path = simulate(shock_list(a), m, b)
    return a, b, path
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, the AS and AD curves
# Step 1: where we draw the curves, the fixed axes, and the textbook's letters
Y_LINE = np.linspace(-6, 6, 121)                # output levels for the AS curves
PI_LINE = np.linspace(12, -4, 161)              # inflation, high to low, for AD
X_AD, PI_AXIS = [-3.5, 3.5], [-0.5, 7.5]        # fixed axes
LETTERS = {0: "A", 1: "B", 8: "C", 10: "D"}     # the textbook's letters, by period
FADED = "rgba(22,82,140,0.35)"                  # light blue: the AD curve not in force


def add_asad_curves(fig, a, pi_e, t, m, b):
    """Draw the AS curves (original and period t) and the AD curves of Fig. 5.

    The AD curve that holds in period t is drawn in full color, the other one faded.

    Arguments
        fig  : the figure to draw on
        a    : the demand shock from abroad, a-bar
        pi_e : expected inflation in period t (%)
        t    : the period shown
        m    : the policy response, m-bar
        b    : the interest sensitivity of spending, b-bar
    """
    # Step 1: the original AS curve, and the AS curve of period t unless it is the
    # same line; its label only when the two lines are far enough apart
    add_curve(fig, Y_LINE, as_inflation(Y_LINE, PI_BAR), "AS", TEAL, X_AD, PI_AXIS)
    if abs(pi_e - PI_BAR) > 0.05:
        label = f"AS<sub>{t}</sub>" if abs(pi_e - PI_BAR) > 0.6 else ""
        add_curve(fig, Y_LINE, as_inflation(Y_LINE, pi_e), label, TEAL, X_AD, PI_AXIS)
    # Step 2: the original AD curve, faded while the shock lasts (periods 1 to A_LAST)
    shock_on = 1 <= t <= A_LAST
    ad_label = f"AD = AD<sub>{t}</sub>" if t > A_LAST else "AD"
    ad_line = ad_output(PI_LINE, 0.0, m, b)
    ad_color = FADED if shock_on else BLUE
    add_curve(fig, ad_line, PI_LINE, ad_label, ad_color, X_AD, PI_AXIS)
    # Step 3: the shifted curve AD1, in full color while the shock lasts; no label
    # when it would sit on top of AD's
    if a != 0:
        label = "AD<sub>1</sub>" if abs(a) > 0.8 and abs(a / (b * m)) > 0.6 else ""
        ad1_line = ad_output(PI_LINE, a, m, b)
        ad1_color = BLUE if shock_on else FADED
        add_curve(fig, ad1_line, PI_LINE, label, ad1_color, X_AD, PI_AXIS)
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, the path of the economy
def add_path(fig, path, t):
    """Draw the economy's path up to period t, and the rest of the path in gray.

    Draws the path of Fig. 5: dots, arrows and the textbook's letters up to period t.

    Arguments
        fig  : the figure to draw on
        path : the simulated path (from simulate), one row per period
        t    : the period shown
    """
    # Step 1: the path still to come: gray dots on a dotted line
    future = path[path.period >= t]
    fig.add_trace(
        go.Scatter(
            x=future.Y,
            y=future.pi,
            mode="lines+markers",
            showlegend=False,
            hoverinfo="skip",
            line=dict(color=GRAY, width=1, dash="dot"),
            marker=dict(color=GRAY, size=5),
        )
    )
    # Step 2: an arrow from each period to the next, up to period t
    for s in range(1, t + 1):
        add_arrow(fig, path.Y[s - 1], path.pi[s - 1], path.Y[s], path.pi[s])
    # Step 3: the dots and the textbook's letters. A letter is left out when its
    # point lies within 0.3 points of output and 0.6 points of inflation of a point
    # that already has one (a small shock or a strong policy keeps B, C, D near A)
    written = []                                # the points that already carry a letter
    for s in range(t + 1):
        if s in LETTERS:
            letter = LETTERS[s]
            # `for x, y in written:` goes through a list of pairs and unpacks each
            # pair into x and y
            for x, y in written:
                if abs(path.Y[s] - x) < 0.3 and abs(path.pi[s] - y) < 0.6:
                    letter = ""                 # too close to a letter already written
            add_point(
                fig, path.Y[s], path.pi[s], letter, X_AD[0], PI_AXIS[0], guides=False
            )
            if letter != "":
                written.append((path.Y[s], path.pi[s]))
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, an increase in foreign interest rates
def foreign_rate_shock(gap=RW_GAP, t=10, b_nx=B_NX, m=M_BAR):
    """The AS/AD diagram in period t after the foreign real interest rate rises.

    Draws Fig. 5 (adapted from Fig. 20.5 in Jones): the foreign rate is gap points
    above r-bar in periods 1-9, and the economy moves from A to B, C and D.

    Arguments
        gap  : the foreign rate minus r-bar, R_w - r-bar (points)
        t    : the period shown
        b_nx : the interest sensitivity of net exports, b-bar_nx
        m    : the policy response, m-bar
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (foreign_shock_path). `path.loc[t]` is the
    # row of period t, and `now.pi` its value in the column pi
    a, b, path = foreign_shock_path(gap, b_nx, m)
    now = path.loc[t]
    # Step 2: the curves, then the path
    fig = go.Figure()
    add_asad_curves(fig, a, now.pi_e, t, m, b)
    add_path(fig, path, t)
    # Step 3: the title reports inflation and output in period t, and the shock
    fig.update_layout(
        title=(
            f"Period {t}: π = {now.pi:.2f}%, Ỹ = {round(now.Y, 2) + 0.0:+.2f}%   "
            f"(Rʷ − r̄ = {gap:.1f}, so ā = {a:.2f} in periods 1–{A_LAST})"
        ),
        xaxis=dict(
            title="Output, Ỹ (percent)",
            range=X_AD,
            tickvals=list(range(-3, 4)),
            zeroline=False,
        ),
        yaxis=dict(
            title="Inflation, π (percent)",
            range=PI_AXIS,
            tickvals=list(range(0, 8)),
            zeroline=False,
        ),
    )
    return fig
```

```python
# kind: widget
# Fig. 5 with sliders. `IntSlider` is a slider for whole numbers, here the period t
interact(
    foreign_rate_shock,
    gap=FloatSlider(value=2.0, min=0.0, max=3.0, step=0.5,
                    description="foreign rate gap Rʷ − r̄", style=WIDE),
    t=IntSlider(value=10, min=1, max=20, step=1,
                description="period t", style=WIDE),
    b_nx=FloatSlider(value=1.0, min=0.5, max=2.0, step=0.5,
                     description="net-export sensitivity b̄ₙₓ", style=WIDE),
    m=FloatSlider(value=0.5, min=0.5, max=2.0, step=0.25,
                  description="policy response m̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 5 with a precomputed slider for the period
# one picture of Fig. 5 per period; the slider shows one at a time
slider_figure(
    foreign_rate_shock,
    "t",
    [1, 2, 4, 8, 9, 10, 12, 20],     # the periods: A, B, the climb to C, D and after
    start=10,
    label="period t",
)
```

```python
# kind: model
# Your turn: try it here

```

## Exchange-rate regimes and the policy trilemma

### Fig. 6: The U.K.-U.S. exchange rate

```python
# kind: model
# Load the data of Fig. 6: pounds per dollar since 1791
uk = pd.read_csv(DATA_URL + "fig20-6.csv")
uk.head()
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, pounds per dollar and the gold parity
# Step 1: `px.area` draws a line and fills the area below it
fig = px.area(
    uk,
    x="year",
    y="gbp_per_usd",
    labels={"year": "Year", "gbp_per_usd": "Pounds per dollar"},
    range_x=[1785, 2030],
    range_y=[0.1, 0.9],
    title=(
        "Pounds per dollar: fixed under gold, steps under Bretton Woods, "
        "floating since 1973"
    ),
)
fig.update_traces(
    line_color=BLUE,
    fillcolor="rgba(138,150,163,0.25)",
    hovertemplate="%{x}: %{y:.3f} pounds",
)
# Step 2: the gold parity, 4.25 / 20.67 pounds per dollar. `add_hline` draws a
# horizontal line across the whole figure, and `annotation_text` writes a short
# text next to it
fig.add_hline(
    y=4.25 / 20.67,
    line_dash="dot",
    line_color=TEAL,
    annotation_text="gold parity 0.206",
    annotation_position="bottom right",
    annotation_font_color=TEAL,
);  # the `;` keeps the chart hidden until the next cell completes it
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, the three regimes
# Step 3: the Bretton Woods years, a shaded band (`add_vrect`)
fig.add_vrect(
    x0=1946,
    x1=1971,
    fillcolor=TEAL,
    opacity=0.12,
    line_width=0,
    annotation_text="Bretton Woods<br>1946–1971",
    annotation_position="top left",
)
# Step 4: the names of the gold era and the float
fig.add_annotation(
    x=1840,
    y=0.33,
    text="Gold era: one fixed parity",
    showarrow=False,
    font=dict(size=13),
)
fig.add_annotation(
    x=1990,
    y=0.86,
    text="Float since 1973",
    showarrow=False,
    font=dict(size=13),
)
# Step 5: Bolivia's official rate since 1950 on a hidden ratio scale of its own (from
# 0.00000015 bolivianos per dollar in 1950 to 6.91 from 2011); `.astype(int)` turns
# the years, stored as text, into numbers
bol_year = bolivia[bolivia.series == "fx_annual"]
fig.add_scatter(
    x=bol_year.date.astype(int),
    y=bol_year.value,
    name="Bolivia (bolivianos per dollar, own ratio scale)",
    yaxis="y2",
    line=dict(color=BOLIVIA_COLOR),
    showlegend=True,
    hovertemplate="%{x}: %{y:.3g} bolivianos<extra>Bolivia</extra>",
)
fig.update_layout(
    yaxis2=dict(overlaying="y", type="log", visible=False),
    legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top", bgcolor="rgba(0,0,0,0)"),
)
# it waits in the legend until clicked (`hide_bolivia`)
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# Step 1: the gold parity, from the two gold prices
print(f"Gold parity: 4.25 / 20.67 = {4.25 / 20.67:.4f} pounds per dollar")
# Step 2: the three regimes. A dictionary maps each name to a pair of years
REGIMES = {
    "Gold standard, 1880–1913": (1880, 1913),
    "Bretton Woods, 1951–1966": (1951, 1966),
    "Floating rates, 1974–2025": (1974, 2025),
}
# Step 3: the yearly changes. `.pct_change()` computes the percent change from one
# row (year) to the next
rate = uk.set_index("year").gbp_per_usd
changes = 100 * rate.pct_change()
# Step 4: each regime's average and typical yearly change: `.std()` is the standard
# deviation, the typical size of the changes. `first, last = REGIMES[name]` unpacks
# the pair of years
for name in REGIMES:
    first, last = REGIMES[name]
    print(f"{name}: average {rate.loc[first:last].mean():.3f} pounds per dollar, "
          f"typical yearly change {changes.loc[first:last].std():.2f}%")
```

```python
# kind: model
# Your turn: try it here

```

```python
# kind: model
# Load the dollar exchange rates of 17 countries since 1870, and look at 1913
fx_hist = pd.read_csv(DATA_URL + "fx_history.csv")
fx_hist[fx_hist.year == 1913].head(8)
```

```python
# kind: model
def history_data(countries, base):
    """The price of a dollar in 17 currencies since 1870, as an index (Fig. 6).

    index = 100 x (currency per dollar) / (its value in the base year)

    Arguments
        countries : the countries to show
        base      : the base year, in which every index is 100
    Returns
        picked : one row per country and year, with the index in the column "index"
        title  : the chart's title, with the highest and the lowest index in 2020
    """
    # Step 1: the chosen countries, and each one's rate in the base year
    picked = fx_hist[fx_hist.country.isin(countries)].copy()
    start = picked[picked.year == base].set_index("country").per_usd
    # Step 2: the index; a country with no rate in the base year drops out
    picked["index"] = 100 * picked.per_usd / picked.country.map(start)
    picked = picked.dropna(subset=["index"])
    # Step 3: the title names the highest and the lowest index in 2020
    last = picked[picked.year == 2020].set_index("country")["index"]
    title = f"No data in {base} for these countries"
    if len(last) > 0:
        title = f"Price of a dollar ({base} = 100) in 2020: " + high_low(last, ".3g")
    return picked, title + missing_note(countries, start.index)
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, 17 countries since 1870
# Bolivia's official rate since 1950 (IMF and Penn World Table, file bolivia.csv)
# joins the 17 countries; `if` adds it only once, even when the cell runs again
if "Bolivia" not in set(fx_hist.country):
    bol_year = bolivia[bolivia.series == "fx_annual"]
    bol_rows = pd.DataFrame(
        {
            "iso3": "BOL",
            "country": "Bolivia",
            "year": bol_year.date.astype(int),
            "per_usd": bol_year.value,
        }
    )
    fx_hist = pd.concat([fx_hist, bol_rows], ignore_index=True)

# Every country gets a fixed color, all of them in one legend; Bolivia's color is
# outside the palette, so no other country changes color
HIST_COLORS = group_colors(
    fx_hist.country.unique(),
    [list(fx_hist.country.unique())],
    {"United Kingdom": BLUE, "Bolivia": BOLIVIA_COLOR},
)


def history_chart(countries=("United Kingdom",), base=1913):
    """Currency units per dollar since 1870, index = 100 in the base year.

    Draws Fig. 6 for 17 countries (inspired by Fig. 20.6 in Jones), on a ratio scale.

    Arguments
        countries : the countries to show
        base      : the base year, in which every index is 100
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (history_data)
    picked, title = history_data(countries, base)
    # Step 2: one line per country, on a ratio scale
    fig = px.line(
        picked,
        x="year",
        y="index",
        color="country",
        hover_name="country",
        color_discrete_map=HIST_COLORS,
        log_y=True,
        range_x=[1865, 2025],
        title=title,
        labels={
            "year": "Year",
            "index": f"Price of a dollar ({base} = 100, ratio scale)",
        },
    )
    # Step 3: dotted lines in 1914 (the gold standard breaks down), 1945 and 1973
    for year in [1914, 1945, 1973]:
        fig.add_vline(x=year, line_dash="dot", line_color=GRAY)
    # round tick values on the ratio scale
    if len(picked) > 0:
        fig.update_yaxes(
            tickvals=ratio_ticks(picked["index"].min(), picked["index"].max())
        )
    fig.update_layout(legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 6 for any of the 17 countries, with a menu for the base year
interact(
    history_chart,
    countries=SelectMultiple(options=sorted(fx_hist.country.unique()),
                             value=("United Kingdom",), rows=8,
                             description="countries", style=WIDE),
    base=Dropdown(options=[1880, 1913, 1950, 1973], value=1913,
                  description="base year", style=WIDE),
);
```

```python
# kind: website
# @title Website version: 17 countries (click the legend) and a base-year slider
# one version per base year; the slider replaces the data of every line
fig = data_slider(
    history_chart,
    "base",
    [1880, 1913, 1950, 1973],
    start=1913,
    label="base year",
    title="Price of a dollar in 17 currencies, {} = 100 (ratio scale)",
    countries=tuple(fx_hist.country.unique()),
)
# only the U.K. is drawn at the start, and the axis fits the lines shown
legend_only(fig, ["United Kingdom"])
# Bolivia's line (from 1950, so with the base year 1950 or 1973) waits in the legend
hide_bolivia(fig)
fig.update_yaxes(autorange=True, tickvals=None)
fig
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 7: The policy trilemma in open economies

```python
# kind: model
# Step 1: the slope of uncovered interest parity, and the goal each regime gives up
ETA = 5.0          # percent change of E per point of interest gap (illustrative)
# the goal each regime gives up: the corner opposite its side of the triangle
LOST = {
    "floating exchange rate": "stable exchange rate",
    "currency board": "monetary autonomy",
    "capital controls": "free financial flows",
}


def trilemma_outcome(regime, di_world, di_need):
    """The policy trilemma as a model: what each regime does with its interest rate.

    Floating: di = di_need, %dE = ETA (di - di_w). Currency board: di = di_w, dE = 0.
    Capital controls: di = di_need, dE = 0.

    Arguments
        regime   : "floating exchange rate", "currency board" or "capital controls"
        di_world : the rise of the foreign interest rate, delta i^w (points)
        di_need  : the change in the interest rate the economy needs (points)
    Returns
        di   : the change in the domestic interest rate (points)
        dE   : the percent change in the exchange rate E
        lost : the goal the regime gives up
    """
    # Step 1: the interest rate
    if regime == "currency board":
        di = di_world                   # the peg forces the rate to follow abroad
    else:
        di = di_need                    # floating or capital controls: it chooses
    # Step 2: the exchange rate
    if regime == "floating exchange rate":
        dE = ETA * (di - di_world)      # free capital flows move the exchange rate
    else:
        dE = 0.0                        # fixed by the peg, or by rationing
    return di, dE + 0.0, LOST[regime]


# Step 2: the Fed raises its rate by 1 point, and the economy needs no change
print(trilemma_outcome("floating exchange rate", 1.0, 0.0))
print(trilemma_outcome("currency board", 1.0, 0.0))
```

```python
# kind: drawing
# @title Drawing code: Fig. 7, the geometry of the triangle
# Step 1: the three corners (x, y), one goal each
CORNERS = {
    "stable exchange rate": (1.0, 1.732),
    "monetary autonomy": (0.0, 0.0),
    "free financial flows": (2.0, 0.0),
}
# Step 2: each corner's label: x, y, its anchors and its text
CORNER_TEXT = {
    "stable exchange rate": (1.0, 1.83, "center", "bottom", "Exchange-rate stability"),
    "monetary autonomy": (
        -0.08, 0.0, "right", "middle", "Independent<br>interest rate"
    ),
    "free financial flows": (2.08, 0.0, "left", "middle", "Open capital<br>account"),
}
# Step 3: each side (a regime) joins two corners; then its label's x, y and angle
SIDES = {
    "floating exchange rate": (
        "monetary autonomy", "free financial flows", 1.0, -0.12, 0
    ),
    "currency board": (
        "stable exchange rate", "free financial flows", 1.57, 0.94, 51
    ),
    "capital controls": (
        "monetary autonomy", "stable exchange rate", 0.43, 0.94, -51
    ),
}
# Step 4: the label of each side
SIDE_TEXT = {
    "floating exchange rate": "Let the currency float",
    "currency board": "Hard peg: currency board, euro",
    "capital controls": "Peg behind capital controls",
}
```

```python
# kind: drawing
# @title Drawing code: Fig. 7, the sides of the triangle
def draw_sides(fig, regime):
    """Draw the filled triangle and its three sides, the chosen one thick and green.

    Draws the sides of Fig. 7, each with its label along it.

    Arguments
        fig    : the figure to draw on
        regime : "floating exchange rate", "currency board" or "capital controls"
    """
    # Step 1: the triangle. `fill="toself"` fills the shape that the points of the
    # trace enclose
    fig.add_trace(
        go.Scatter(
            x=[0, 2, 1, 0],
            y=[0, 0, 1.732, 0],
            fill="toself",
            fillcolor="#e6f5f1",
            mode="lines",
            line=dict(color=GRAY, width=2),
            showlegend=False,
            hoverinfo="skip",
        )
    )
    # Step 2: each side, from one corner to the other, with its label.
    # `textangle=51` turns a text by 51 degrees, so that it runs along a side
    for side in SIDES:
        start, end, x, y, angle = SIDES[side]
        chosen = side == regime
        fig.add_trace(
            go.Scatter(
                x=[CORNERS[start][0], CORNERS[end][0]],
                y=[CORNERS[start][1], CORNERS[end][1]],
                mode="lines",
                line=dict(color=GREEN if chosen else GRAY, width=9 if chosen else 2),
                name=SIDE_TEXT[side],
                showlegend=False,
            )
        )
        fig.add_annotation(
            x=x,
            y=y,
            text=SIDE_TEXT[side],
            textangle=angle,
            showarrow=False,
            font=dict(size=13, color=TEAL if chosen else GRAY),
        )
```

```python
# kind: drawing
# @title Drawing code: Fig. 7, the corners of the triangle
def draw_triangle(fig, regime):
    """Draw the trilemma triangle for one regime.

    Draws the triangle of Fig. 7: the chosen side thick and green (draw_sides), and
    the goal it gives up marked with a gray cross.

    Arguments
        fig    : the figure to draw on
        regime : "floating exchange rate", "currency board" or "capital controls"
    """
    # Step 1: the triangle and its sides
    draw_sides(fig, regime)
    # Step 2: each corner: a green dot for a goal kept, a gray cross for the one lost
    for goal in CORNERS:
        kept = goal != LOST[regime]
        fig.add_trace(
            go.Scatter(
                x=[CORNERS[goal][0]],
                y=[CORNERS[goal][1]],
                mode="markers",
                name=goal,
                showlegend=False,
                marker=dict(
                    size=20,
                    color=GREEN if kept else GRAY,
                    symbol="circle" if kept else "x",
                ),
            )
        )
        # its label. `xanchor="right"` makes a text end at its point instead of
        # being centered on it
        x, y, xanchor, yanchor, text = CORNER_TEXT[goal]
        fig.add_annotation(
            x=x,
            y=y,
            text=text,
            xanchor=xanchor,
            yanchor=yanchor,
            showarrow=False,
            font=dict(size=14, color="black" if kept else GRAY),
        )
```

```python
# kind: drawing
# @title Drawing code: Fig. 7, the policy trilemma
def trilemma(regime="floating exchange rate", di_world=1.0, di_need=0.0):
    """The policy trilemma: the regime's side of the triangle, and its outcome.

    Draws Fig. 7 (adapted from Fig. 20.7 in Jones). The foreign rate rises by
    di_world, and the economy needs its own rate to change by di_need.

    Arguments
        regime   : "floating exchange rate", "currency board" or "capital controls"
        di_world : the rise of the foreign interest rate, delta i^w (points)
        di_need  : the change in the interest rate the economy needs (points)
    Returns
        a Plotly figure
    """
    # Step 1: the outcome of the regime (trilemma_outcome)
    di, dE, lost = trilemma_outcome(regime, di_world, di_need)
    flows = "blocked" if regime == "capital controls" else "free"
    # Step 2: the triangle
    fig = go.Figure()
    draw_triangle(fig, regime)
    # Step 3: the readout in a box at the top right, an annotation with a border
    fig.add_annotation(
        x=2.72,
        y=1.97,
        xanchor="right",
        yanchor="top",
        showarrow=False,
        align="left",
        font=dict(size=13, color=BLUE),
        bordercolor=BLUE,
        borderpad=6,
        bgcolor="white",
        text=(
            f"Interest rate: {di:+.1f} pt<br>Exchange rate: {dE:+.1f}%<br>"
            f"Capital flows: {flows}"
        ),
    )
    # Step 4: `visible=False` hides the axes, and the small margin lets the triangle
    # fill the figure
    fig.update_xaxes(visible=False, range=[-0.75, 2.75])
    fig.update_yaxes(visible=False, range=[-0.38, 2.0])
    fig.update_layout(
        title=f"{regime.capitalize()}: Δi = {di:+.1f}, %ΔE = {dE:+.1f}; lost: {lost}",
        margin=dict(l=30, r=30, t=60, b=30),
    )
    return fig
```

```python
# kind: widget
# Fig. 7 with buttons for the regime and sliders for the two interest-rate changes
interact(
    trilemma,
    regime=ToggleButtons(options=["floating exchange rate", "currency board",
                                  "capital controls"],
                         value="floating exchange rate", description="regime",
                         style=WIDE),
    di_world=FloatSlider(value=1.0, min=-2.0, max=3.0, step=0.5,
                         description="foreign rate rise Δiʷ", style=WIDE),
    di_need=FloatSlider(value=0.0, min=-2.0, max=3.0, step=0.5,
                        description="rate change the economy needs", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 7 with a precomputed slider for the regime
# one picture of Fig. 7 per regime
fig = slider_figure(
    trilemma,
    "regime",
    ["floating exchange rate", "currency board", "capital controls"],
    start="floating exchange rate",
    label="regime",
)
fig.update_layout(height=580, margin=dict(b=130))   # room for the slider below
fig.layout.sliders[0].x = 0.1                       # keep the end labels inside
fig.layout.sliders[0].len = 0.8
fig
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 8: Depreciations during several currency crises

```python
# kind: model
# Load the data of Fig. 8: four currencies' dollar value, 1991 = 100
crises = pd.read_csv(DATA_URL + "fig20-8.csv")
crises.head()
```

```python
# kind: model
# The four crises in the long shape: one row per year and country, with the
# countries' names in place of the column names
CRISIS_NAMES = {
    "argentina": "Argentina",
    "korea": "South Korea",
    "mexico": "Mexico",
    "indonesia": "Indonesia",
}
long = crises.rename(columns=CRISIS_NAMES).melt(
    id_vars="year",
    var_name="country",
    value_name="index",
)
```

```python
# kind: drawing
# @title Drawing code: Fig. 8, the four crises and the three views
# Step 1: one line with dots per country, on the textbook's range
fig = px.line(
    long,
    x="year",
    y="index",
    color="country",
    hover_name="country",
    markers=True,
    range_x=[1990.5, 2004.5],
    range_y=[0, 120],
    labels={
        "year": "Year",
        "index": "Dollar value of the currency (1991 = 100)",
        "country": "",
    },
    title="Each crisis cost the currency about half or more of its 1991 dollar value",
)
fig.add_vline(x=2004, line_dash="dot", line_color=GRAY)   # the textbook's last year
# Step 2: the axis settings of the three views. On a log axis Plotly wants the
# range as powers of ten, which is why we write `np.log10(...)`
textbook = {
    "xaxis.range": [1990.5, 2004.5],
    "yaxis.type": "linear",
    "yaxis.range": [0, 120],
    "yaxis.tickvals": None,
}
latest_linear = {
    "xaxis.range": [1990.5, 2025.5],
    "yaxis.type": "linear",
    "yaxis.range": [0, 120],
    "yaxis.tickvals": None,
}
latest_ratio = {
    "xaxis.range": [1990.5, 2025.5],
    "yaxis.type": "log",
    "yaxis.tickvals": [0.1, 1, 10, 100],
    "yaxis.range": [float(np.log10(0.04)), float(np.log10(150))],
}
```

```python
# kind: drawing
# @title Drawing code: Fig. 8, Bolivia's line (hidden until clicked)
# Bolivia's boliviano, the same index from the IMF's end-of-year official rates
# (file bolivia.csv); `.astype(int)` turns the years, stored as text, into numbers
bol_eop = bolivia[bolivia.series == "fx_eop"].copy()
bol_eop["year"] = bol_eop.date.astype(int)
bol_eop = bol_eop.set_index("year").value.loc[1991:]
fig.add_scatter(
    x=bol_eop.index,
    y=(100 * bol_eop.loc[1991] / bol_eop).round(1),
    name="Bolivia",
    mode="lines+markers",
    line=dict(color=BOLIVIA_COLOR),
)
# it waits in the legend until clicked (`hide_bolivia`)
hide_bolivia(fig);  # the `;` keeps the chart hidden until the next cell
```

```python
# kind: drawing
# @title Drawing code: Fig. 8, buttons for the views
# Step 3: one button per view. `updatemenus` adds buttons to the figure itself, and
# each one runs `relayout` with its axis settings, so it works on the website too
fig.update_layout(
    margin=dict(t=120),
    updatemenus=[
        dict(
            type="buttons",
            direction="right",
            x=0,
            y=1.02,
            xanchor="left",
            yanchor="bottom",
            buttons=[
                dict(label="1991–2004 (textbook)", method="relayout", args=[textbook]),
                dict(label="1991–2025", method="relayout", args=[latest_linear]),
                dict(
                    label="1991–2025, ratio scale",
                    method="relayout",
                    args=[latest_ratio],
                ),
            ],
        )
    ],
)
fig.show()
```

```python
# kind: model
# The index in each crisis year, and the share of dollar value lost
moments = crises.set_index("year").rename(columns=CRISIS_NAMES)
for country, year in [
    ("Mexico", 1995),
    ("South Korea", 1997),
    ("Indonesia", 1998),
    ("Argentina", 2002),
]:
    value = moments.loc[year, country]
    print(f"{country}, {year}: index {value:.1f}, "
          f"a loss of {100 - value:.0f}% of the 1991 dollar value")
print(f"Argentina, 2025: index {moments.loc[2025, 'Argentina']:.2f}")
```

```python
# kind: model
# Your turn: try it here

```

```python
# kind: model
# Load the IMF's end-of-year exchange rates, and look at Thailand
fx_crisis = pd.read_csv(DATA_URL + "fx_crises.csv")
fx_crisis[fx_crisis.country == "Thailand"].head(9)
```

```python
# kind: model
# The textbook's four crises: the countries shown at the start
BOOK_CRISIS = ("Argentina", "South Korea", "Mexico", "Indonesia")


def crisis_data(countries, base):
    """The dollar value of each chosen currency, as an index (Fig. 8).

    index = 100 x (currency per dollar in the base year) / (currency per dollar),
    with end-of-year rates: a fall to 40 means the currency buys 40% of its dollars

    Arguments
        countries : the countries to show
        base      : the base year, in which every index is 100
    Returns
        picked : one row per country and year, with the index in the column "index"
        title  : the chart's title, with the deepest fall among the chosen currencies
    """
    # Step 1: the chosen countries, and each one's rate at the end of the base year
    picked = fx_crisis[fx_crisis.country.isin(countries)].copy()
    start = picked[picked.year == base].set_index("country").per_usd_eop
    # Step 2: the index; a country without a rate in the base year drops out
    picked["index"] = 100 * picked.country.map(start) / picked.per_usd_eop
    picked = picked.dropna(subset=["index"])
    # Step 3: the deepest fall among the chosen currencies, for the title
    low = picked.sort_values("index").head(1)
    title = f"No data at the end of {base} for these countries"
    if len(low) > 0:
        title = (f"Currencies vs the dollar ({base} = 100): "
                 f"lowest {low.country.iloc[0]}, "
                 f"{low['index'].iloc[0]:.3g} in {low.year.iloc[0]}")
    return picked, title + missing_note(countries, start.index)
```

```python
# kind: drawing
# @title Drawing code: Fig. 8, currency crises in any countries
# Step 1: the website menu, and what each menu view shows (the countries with a
# 1991 exchange rate)
CRISIS_GROUPS = country_groups(
    fx_crisis.country.unique(),
    BOOK_CRISIS,
    "Textbook: four crises",
)
in_1991 = fx_crisis[(fx_crisis.year == 1991) & fx_crisis.per_usd_eop.notna()]
in_1991 = in_1991.country.unique()
shown = country_groups(in_1991, BOOK_CRISIS, "Textbook: four crises")
# Step 2: a fixed color for every country; no two countries of a menu view share one
CRISIS_COLORS = group_colors(
    fx_crisis.country.unique(),
    list(shown.values()) + list(CRISIS_GROUPS.values()),
    {"Argentina": BLUE, "South Korea": TEAL, "Mexico": GREEN, "Indonesia": "#5aa0d8"},
)


def crisis_chart(countries=BOOK_CRISIS, base=1991, scale="linear"):
    """The dollar value of any currencies, index = 100 at the end of the base year.

    Draws Fig. 8 for any countries (inspired by Fig. 20.8 in Jones).

    Arguments
        countries : the countries to show
        base      : the base year, in which every index is 100
        scale     : "linear", or "ratio" for a ratio (log) scale
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (crisis_data)
    picked, title = crisis_data(countries, base)
    # Step 2: one line with dots per country, and a dotted line at the base year
    fig = px.line(
        picked,
        x="year",
        y="index",
        color="country",
        hover_name="country",
        markers=True,
        color_discrete_map=CRISIS_COLORS,
        log_y=(scale == "ratio"),
        range_x=[1987.5, 2025.5],
        title=title,
        labels={
            "year": "Year",
            "index": f"Dollar value of the currency ({base} = 100)",
        },
    )
    fig.add_vline(x=base, line_dash="dot", line_color=GRAY)
    # Step 3: the vertical axis: from 0 to at least 120 on the linear scale, round
    # tick values on the ratio scale
    if scale == "linear":
        y_range = [0, 120]
        if len(picked) > 0:
            y_range = [0, max(120, 1.05 * picked["index"].max())]
        fig.update_yaxes(range=y_range)
    elif len(picked) > 0:
        fig.update_yaxes(
            tickvals=ratio_ticks(picked["index"].min(), picked["index"].max())
        )
    fig.update_layout(legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 8 for any countries, with a slider for the base year (`IntSlider`)
interact(
    crisis_chart,
    countries=SelectMultiple(options=sorted(fx_crisis.country.unique()), rows=8,
                             description="countries",
                             value=("Argentina", "Indonesia", "Mexico", "South Korea"),
                             style=WIDE),
    base=IntSlider(value=1991, min=1990, max=2024, step=1,
                   description="base year", style=WIDE),
    scale=ToggleButtons(options=["linear", "ratio"], value="linear",
                        description="scale", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 8 (1991 = 100) with a menu of country groups
# The website calls crisis_chart through a small function, crisis_group, that fixes
# the base year at 1991 and uses the ratio scale for every group except the
# textbook's four countries.
def crisis_group(countries):
    """Fig. 8 for one group of countries, as the website menu shows it.

    The base year is 1991; the ratio scale is used beyond the textbook's four.

    Arguments
        countries : the countries of one menu group (a tuple)
    Returns
        a Plotly figure
    """
    return crisis_chart(
        countries, 1991, "linear" if countries == BOOK_CRISIS else "ratio"
    )


# one picture of Fig. 8 per country group; the menu shows one at a time.
# `with_bolivia` adds Bolivia's line to the legend of every group, a click away
menu_figure(with_bolivia(crisis_group), CRISIS_GROUPS)
```

## The euro crisis

### Fig. 9: 10-year government bond yields in Europe

```python
# kind: model
# Load the data of Fig. 9: monthly 10-year bond yields of Germany, Spain and Italy
yields = pd.read_csv(DATA_URL + "fig20-9.csv", parse_dates=["date"])
yields.tail(3)
```

```python
# kind: model
# Load the long file, and list the countries of each source
yields_all = pd.read_csv(DATA_URL + "yields_monthly.csv")
yields_all.groupby("source").country.unique()
```

```python
# kind: model
def yield_data(countries):
    """The bond yields of the chosen countries since 1995, and the title of Fig. 9.

    Arguments
        countries : the countries to show
    Returns
        picked : one row per country and month, the yield in percent
        title  : the chart's title, with the highest yield since 2008
    """
    # Step 1: the chosen countries from January 1995. Dates written as text, such
    # as "2011-11", sort and compare like dates
    since_1995 = yields_all.date >= "1995-01"
    picked = yields_all[yields_all.country.isin(countries) & since_1995]
    # Step 2: the highest yield since 2008, for the title
    peak = picked[picked.date >= "2008-01"].sort_values("yield").tail(1)
    title = "No bond yields for these countries"
    if len(peak) > 0:
        title = (f"10-year bond yields: highest since 2008 {peak.country.iloc[0]}, "
                 f"{peak['yield'].iloc[0]:.1f}% in {peak.date.iloc[0]}")
    return picked, title + missing_note(countries, picked.country.unique())
```

```python
# kind: drawing
# @title Drawing code: Fig. 9, bond yields in any countries
# Every country gets a fixed color, all of them in one legend
YIELD_COLORS = group_colors(
    yields_all.country.unique(),
    [list(yields_all.country.unique())],
    {"Germany": BLUE, "Spain": TEAL, "Italy": GREEN},
)


def yield_chart(countries=("Germany", "Spain", "Italy")):
    """10-year government bond yields of any countries, monthly, percent.

    Draws Fig. 9 for any countries (inspired by Fig. 20.9 in Jones).

    Arguments
        countries : the countries to show
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (yield_data)
    picked, title = yield_data(countries)
    # Step 2: the vertical axis: at least the textbook's -2 to 14.5 percent
    top = max(14.5, picked["yield"].max() + 1.5) if len(picked) > 0 else 14.5
    bottom = min(-2.0, picked["yield"].min() - 0.5) if len(picked) > 0 else -2.0
    # Step 3: one line per country, and the dashed line at zero
    fig = px.line(
        picked,
        x="date",
        y="yield",
        color="country",
        hover_name="country",
        color_discrete_map=YIELD_COLORS,
        title=title,
        range_y=[bottom, top],
        labels={"date": "Year", "yield": "10-year government bond yield (percent)"},
    )
    fig.add_hline(y=0, line_dash="dash", line_color=GRAY)
    # Step 4: dotted lines at the euro's start and at Draghi's promise. `yref="paper"`
    # places a label relative to the plot area (0 = bottom, 1 = top)
    for date, text in [("1999-01", "euro"), ("2012-07", "Draghi")]:
        fig.add_vline(x=date, line_dash="dot", line_color=GRAY)
        fig.add_annotation(
            x=date,
            y=0.97,
            yref="paper",
            text=text,
            showarrow=False,
            xanchor="left",
            font=dict(color=GRAY),
        )
    # Step 5: a tick every 2 points. `range(0, int(top), 2)` counts 0, 2, 4, ...
    # below top (`int` cuts off the decimals)
    ticks = list(range(0, int(top), 2)) if top <= 20 else None
    fig.update_layout(
        legend_title_text="",
        yaxis_tickvals=ticks,
        xaxis_range=["1992-07", "2027-01"],
    )
    return fig
```

```python
# kind: widget
# Fig. 9 for any countries
interact(
    yield_chart,
    countries=SelectMultiple(options=sorted(yields_all.country.unique()),
                             value=("Germany", "Italy", "Spain"),
                             rows=8, description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 9 with all 42 countries (click the legend)
# all 42 countries; only the textbook's three are drawn at the start
fig = yield_chart(tuple(yields_all.country.unique()))
legend_only(fig, ["Germany", "Spain", "Italy"])
# two buttons: the textbook's axis, or an axis that fits the lines shown
textbook = {"yaxis.range": [-2, 14.5], "yaxis.tickvals": list(range(0, 15, 2))}
fit = {"yaxis.autorange": True, "yaxis.tickvals": None}
fig.update_layout(
    title="10-year government bond yields (click a country in the legend to add it)",
    yaxis_range=[-2, 14.5],
    yaxis_tickvals=list(range(0, 15, 2)),
    margin=dict(t=110),
    updatemenus=[
        dict(
            type="buttons",
            direction="right",
            x=0,
            y=1.02,
            xanchor="left",
            yanchor="bottom",
            buttons=[
                dict(label="textbook range", method="relayout", args=[textbook]),
                dict(label="fit the lines shown", method="relayout", args=[fit]),
            ],
        )
    ],
)
fig
```

```python
# kind: model
# Step 1: the spreads of Spain and Italy over Germany, in percentage points
spreads = pd.DataFrame(
    {
        "Spain": yields.yield_es - yields.yield_de,
        "Italy": yields.yield_it - yields.yield_de,
    }
)
spreads.index = yields.date
# Step 2: the spreads in the months that the text mentions
dates = pd.to_datetime(
    [
        "1995-04-01",
        "1998-12-01",
        "2008-08-01",
        "2011-11-01",
        "2012-07-01",
        "2026-08-01",
    ]
)
spreads.loc[dates].round(2)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 10: Domestic bank lending in Europe

```python
# kind: model
# Load the data of Fig. 10: bank lending, percent of GDP, in four years
lending = pd.read_csv(DATA_URL + "fig20-10.csv")
lending
```

```python
# kind: model
# Load both World Bank series since 1990, and look at Spain in four years
credit_all = pd.read_csv(DATA_URL + "credit_wdi.csv")
credit_all[
    (credit_all.country == "Spain") & credit_all.year.isin([1998, 2007, 2021, 2023])
]
```

```python
# kind: model
# The textbook's six countries, and the four years of the bars with their labels
BOOK_LENDING = ("Greece", "Ireland", "Portugal", "Spain", "Italy", "Germany")
LENDING_YEARS = {1998: "1998", 2002: "2002", 2007: "2007", 2023: "2023 (latest)"}


def lending_data(countries):
    """Bank lending to the private sector of the chosen countries (Fig. 10).

    Bank lending in percent of GDP (the textbook's series, to 2021), and all private
    credit in 2023

    Arguments
        countries : the countries to show
    Returns
        picked : one row per country and year, lending in the column "credit"
        title  : the chart's title, with the largest rise from 1998 to 2007
    """
    # Step 1: the four years. `credit_all.year.isin(LENDING_YEARS)` keeps the years
    # that are keys of the dictionary
    in_years = credit_all.country.isin(countries) & credit_all.year.isin(LENDING_YEARS)
    picked = credit_all[in_years].copy()
    # Step 2: bank lending, the textbook's series. `picked.loc[latest, "credit"]`
    # replaces the values in the 2023 rows only, by all private credit
    picked["credit"] = picked.bank_credit
    latest = picked.year == 2023
    picked.loc[latest, "credit"] = picked.loc[latest, "private_credit"]
    picked = picked.dropna(subset=["credit"])
    # Step 3: the largest rise from 1998 to 2007, for the title
    wide = picked.pivot(index="country", columns="year", values="credit")
    title = "Bank lending in percent of GDP"
    has_both = 1998 in wide.columns and 2007 in wide.columns
    if has_both and (wide[2007] - wide[1998]).notna().any():
        rise = (wide[2007] - wide[1998]).dropna()
        title = (f"Bank lending, 1998–2007: largest rise {rise.idxmax()}, "
                 f"{round(rise.max()):+d} points of GDP")
    # Step 4: the years as labels, for the legend
    picked["year"] = picked.year.map(LENDING_YEARS)
    return picked, title + missing_note(countries, wide.index)
```

```python
# kind: drawing
# @title Drawing code: Fig. 10, bank lending in any countries
def lending_chart(countries=BOOK_LENDING):
    """Bank lending to the private sector, percent of GDP, in four years.

    Draws Fig. 10 for any countries (inspired by Fig. 20.10 in Jones).

    Arguments
        countries : the countries to show
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (lending_data)
    picked, title = lending_data(countries)
    # Step 2: the bars. `barmode="group"` puts the bars of the four years side by
    # side, and `category_orders` fixes the order of the countries and of the years
    fig = px.bar(
        picked,
        x="country",
        y="credit",
        color="year",
        barmode="group",
        hover_name="country",
        color_discrete_sequence=[BLUE, TEAL, GREEN, "#5aa0d8"],
        title=title,
        category_orders={
            "country": book_order(countries, BOOK_LENDING),
            "year": list(LENDING_YEARS.values()),
        },
        labels={"country": "", "credit": "Domestic bank lending (percent of GDP)"},
    )
    # Step 3: the vertical axis, from 0 to at least 200 percent
    top = max(200, 1.05 * picked.credit.max()) if len(picked) > 0 else 200
    fig.update_layout(yaxis_range=[0, top], legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 10 for any countries
interact(
    lending_chart,
    countries=SelectMultiple(options=sorted(credit_all.country.unique()),
                             value=BOOK_LENDING, rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 10 with a menu of country groups
# the menu's groups, without the World Bank regions
groups = country_groups(
    credit_all.country.unique(),
    BOOK_LENDING,
    "Textbook: six countries",
    regions=False,
)
# one more option at the end: Bolivia next to the textbook's six countries
groups["Bolivia and the textbook's six"] = list(BOOK_LENDING) + ["Bolivia"]
# one bar chart per group; each menu option also sets the order of the bars, and
# `tag_bolivia_bars` tags the bars of the Bolivia option
menu_figure(tag_bolivia_bars(lending_chart), groups, categories=True)
```

```python
# kind: model
# Step 1: the textbook's 2007 bars, typed in from its figure
book = pd.DataFrame(
    {
        "country": ["Greece", "Ireland", "Portugal", "Spain", "Italy", "Germany"],
        "textbook_2007": [84, 184, 159, 168, 96, 105],
    }
)
# Step 2: today's 2007 values next to them. `merge(..., on="country")` joins the two
# tables, matching their rows by country
revisions = lending[["country", "credit_gdp_2007"]].merge(book, on="country")
revisions["revision"] = revisions.credit_gdp_2007 - revisions.textbook_2007
revisions.round(1)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 11: Current account balances in Europe

```python
# kind: model
# Load the data of Fig. 11: current account balances, period averages
current = pd.read_csv(DATA_URL + "fig20-11.csv")
current
```

```python
# kind: model
# Load the IMF's current accounts: every economy and year since 1980
ca_all = pd.read_csv(DATA_URL + "current_account_imf.csv")
# the textbook's periods (the last one has the latest data): first and last year
CA_PERIODS = {
    "1993–1997": (1993, 1997),
    "2003–2007": (2003, 2007),
    "2008–2011": (2008, 2011),
    "2021–2025 (latest)": (2021, 2025),
}


def period_means(countries):
    """The current account of each country, averaged over each textbook period.

    The averages are the bars of Fig. 11.

    Arguments
        countries : the countries to average
    Returns
        a table with one row per country and period: country, period and balance
        (percent of GDP)
    """
    rows = []
    for label in CA_PERIODS:
        # Step 1: the years of one period. `groupby("country").ca_gdp.mean()`
        # averages the years of each country
        first, last = CA_PERIODS[label]
        in_span = (ca_all.year >= first) & (ca_all.year <= last)
        span = ca_all[ca_all.country.isin(countries) & in_span]
        means = span.groupby("country").ca_gdp.mean()
        # Step 2: `rows.append({...})` collects one dictionary per country and period
        for country in means.index:
            rows.append(
                {"country": country, "period": label, "balance": means[country]}
            )
    # Step 3: `pd.DataFrame(rows)` turns the list of dictionaries into a table
    return pd.DataFrame(rows, columns=["country", "period", "balance"])


# try it on Greece and Germany
period_means(["Greece", "Germany"]).round(2)
```

```python
# kind: model
# The textbook's six countries
BOOK_CA = ("Greece", "Ireland", "Italy", "Portugal", "Spain", "Germany")


def current_data(countries):
    """The period averages of the chosen countries, and the title of Fig. 11.

    Arguments
        countries : the countries to show
    Returns
        bars  : one row per country and period (period_means)
        title : the chart's title, with the lowest and the highest balance in 2003-2007
    """
    # Step 1: the period averages
    bars = period_means(countries)
    # Step 2: the lowest and the highest balance of the boom years, for the title
    boom = bars[bars.period == "2003–2007"].set_index("country").balance
    title = "Current account balances, percent of GDP"
    if len(boom) > 1:
        title = (f"Current accounts 2003–07: lowest {boom.idxmin()} {boom.min():.1f}%, "
                 f"highest {boom.idxmax()} {boom.max():+.1f}%")
    return bars, title + missing_note(countries, bars.country)
```

```python
# kind: drawing
# @title Drawing code: Fig. 11, current accounts in any countries
def current_chart(countries=BOOK_CA):
    """Current account balances, percent of GDP, averages over four periods.

    Draws Fig. 11 for any countries (inspired by Fig. 20.11 in Jones).

    Arguments
        countries : the countries to show
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (current_data)
    bars, title = current_data(countries)
    # Step 2: one group of bars per country, one bar per period
    fig = px.bar(
        bars,
        x="country",
        y="balance",
        color="period",
        barmode="group",
        hover_name="country",
        color_discrete_sequence=[BLUE, TEAL, GREEN, "#5aa0d8"],
        title=title,
        category_orders={
            "country": book_order(countries, BOOK_CA),
            "period": list(CA_PERIODS),
        },
        labels={"country": "", "balance": "Current account balance (percent of GDP)"},
    )
    # Step 3: the zero line (below it: borrowing abroad), and the vertical axis,
    # at least -14 to 14 percent
    fig.add_hline(y=0, line_color="black", line_width=1)
    low = min(-14, 1.1 * bars.balance.min()) if len(bars) > 0 else -14
    high = max(14, 1.1 * bars.balance.max()) if len(bars) > 0 else 14
    fig.update_layout(yaxis_range=[low, high], legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 11 for any countries
interact(
    current_chart,
    countries=SelectMultiple(options=sorted(ca_all.country.unique()),
                             value=BOOK_CA, rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 11 with a menu of country groups
# the menu's groups, without the World Bank regions
groups = country_groups(
    ca_all.country.unique(),
    BOOK_CA,
    "Textbook: six countries",
    regions=False,
)
# one more option at the end: Bolivia next to the textbook's six countries
groups["Bolivia and the textbook's six"] = list(BOOK_CA) + ["Bolivia"]
# one bar chart per group; each menu option also sets the order of the bars, and
# `tag_bolivia_bars` tags the bars of the Bolivia option
menu_figure(tag_bolivia_bars(current_chart), groups, categories=True)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 12: Government debt in Europe

```python
# kind: model
# Load the data of Fig. 12: government debt, percent of GDP, in four years
debt = pd.read_csv(DATA_URL + "fig20-12.csv")
debt
```

```python
# kind: model
# Load both measures, year by year, and look at France
debt_all = pd.read_csv(DATA_URL + "debt.csv")
debt_all[(debt_all.country == "France") & debt_all.year.isin([2007, 2017, 2025])]
```

```python
# kind: model
# The textbook's six countries, and the four years of the bars with their labels
BOOK_DEBT = ("France", "Germany", "Greece", "Ireland", "Italy", "Spain")
DEBT_YEARS = {2007: "2007", 2012: "2012", 2017: "2017", 2025: "2025 (latest)"}


def debt_data(countries, source):
    """Government debt of the chosen countries, OECD or IMF measure (Fig. 12).

    Arguments
        countries : the countries to show
        source    : "OECD" or "IMF"
    Returns
        picked : one row per country and year, the debt in percent of GDP
        column : the column that holds the chosen measure
        title  : the chart's title, with the largest rise from 2007 to 2012
    """
    # Step 1: the chosen measure, in the four years
    column = "debt_oecd" if source == "OECD" else "debt_imf"
    in_years = debt_all.country.isin(countries) & debt_all.year.isin(DEBT_YEARS)
    picked = debt_all[in_years].dropna(subset=[column])
    # Step 2: the largest rise from 2007 to 2012, for the title
    wide = picked.pivot(index="country", columns="year", values=column)
    title = f"Government debt ({source} measure), percent of GDP"
    has_both = 2007 in wide.columns and 2012 in wide.columns
    if has_both and (wide[2012] - wide[2007]).notna().any():
        rise = (wide[2012] - wide[2007]).dropna()
        title = (f"Government debt ({source}): largest rise 2007–2012 "
                 f"{rise.idxmax()}, {round(rise.max()):+d} points")
    # Step 3: the years as labels, for the legend
    picked = picked.assign(year=picked.year.map(DEBT_YEARS))
    return picked, column, title + missing_note(countries, wide.index)
```

```python
# kind: drawing
# @title Drawing code: Fig. 12, government debt in any countries
def debt_chart(countries=BOOK_DEBT, source="OECD"):
    """Government debt, percent of GDP, in four years (OECD or IMF measure).

    Draws Fig. 12 for any countries (inspired by Fig. 20.12 in Jones).

    Arguments
        countries : the countries to show
        source    : "OECD" or "IMF"
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (debt_data)
    picked, column, title = debt_data(countries, source)
    # Step 2: one group of bars per country, one bar per year
    fig = px.bar(
        picked,
        x="country",
        y=column,
        color="year",
        barmode="group",
        hover_name="country",
        color_discrete_sequence=[BLUE, TEAL, GREEN, "#5aa0d8"],
        title=title,
        category_orders={
            "country": book_order(countries, BOOK_DEBT),
            "year": list(DEBT_YEARS.values()),
        },
        labels={"country": "", column: f"Government debt, {source} (percent of GDP)"},
    )
    # Step 3: the vertical axis, from 0 to at least 210 percent
    top = max(210, 1.05 * picked[column].max()) if len(picked) > 0 else 210
    fig.update_layout(yaxis_range=[0, top], legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 12 for any countries, with buttons for the measure
interact(
    debt_chart,
    countries=SelectMultiple(options=sorted(debt_all.country.unique()),
                             value=BOOK_DEBT, rows=8,
                             description="countries", style=WIDE),
    source=ToggleButtons(options=["OECD", "IMF"], value="OECD",
                         description="measure", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 12 with a menu of country groups and measures
# the menu's groups, without the World Bank regions
groups = country_groups(
    debt_all.country.unique(),
    BOOK_DEBT,
    "Textbook six",
    regions=False,
)
# one menu option per group and measure
options = {}
for label in groups:
    options[label + ", OECD"] = {"countries": tuple(groups[label]), "source": "OECD"}
    options[label + ", IMF"] = {"countries": tuple(groups[label]), "source": "IMF"}
# the OECD measure misses most of the large emerging economies
del options["Large emerging economies, OECD"]
# one more option at the end: Bolivia next to the textbook's six (the OECD measure
# does not cover Bolivia)
options["Bolivia and the textbook six, IMF"] = {
    "countries": BOOK_DEBT + ("Bolivia",),
    "source": "IMF",
}
# `tag_bolivia_bars` tags the bars of the Bolivia option
menu_figure(tag_bolivia_bars(debt_chart), options, categories=True)
```

```python
# kind: model
def interest_bill(debt_ratio, R):
    """Yearly interest payments of a government, in percent of GDP.

    The interest bill is R D; in percent of GDP it is (D/Y) R, with both in percent

    Arguments
        debt_ratio : the debt-GDP ratio, D/Y (percent)
        R          : the interest rate (percent)
    Returns
        the interest bill, in percent of GDP
    """
    return debt_ratio * R / 100


# the bill on a debt of 100% of GDP, at five interest rates
for R in [1, 2, 5, 7, 10]:
    print(f"Debt of 100% of GDP at an interest rate of {R:2d}%: "
          f"interest of {interest_bill(100, R):4.1f}% of GDP a year")
```

```python
# kind: model
# Step 1: the bond yields of November 2011 and the debt ratios of 2012
november_2011 = yields.set_index("date").loc["2011-11-01"]
debt_2012 = debt.set_index("country").debt_gdp_2012
# Step 2: the interest bill of each country at that yield
print(f"Italy:   {debt_2012['Italy']:.0f}% of GDP at {november_2011.yield_it:.2f}% = "
      f"{interest_bill(debt_2012['Italy'], november_2011.yield_it):.1f}% of GDP a year")
print(f"Germany: {debt_2012['Germany']:.0f}% of GDP at {november_2011.yield_de:.2f}% = "
      f"{interest_bill(debt_2012['Germany'], november_2011.yield_de):.1f}"
      f"% of GDP a year")
```

```python
# kind: model
# Your turn: try it here

```

## Long-term competitiveness

### Fig. 13: Unit labor costs in Europe

```python
# kind: model
# Load the textbook's five countries (1995 = 100) and the OECD's 44 economies
# (2020 = 100), and look at Greece
ulc = pd.read_csv(DATA_URL + "fig20-13.csv")
ulc_all = pd.read_csv(DATA_URL + "ulc_oecd.csv")
ulc_all[(ulc_all.country == "Greece") & ulc_all.year.isin([1995, 2020, 2025])]
```

```python
# kind: model
# The textbook's five countries
BOOK_ULC = ("Greece", "Italy", "Spain", "France", "Germany")


def ulc_data(base, countries):
    """Unit labor costs of the chosen countries, index = 100 in the base year (Fig. 13).

    To move an index to a new base year, we divide each country's values by its own
    value in that year: index = 100 x ulc / ulc(base)

    Arguments
        base      : the base year, in which every index is 100
        countries : the countries to show
    Returns
        picked : one row per country and year, with the index in the column "index"
        title  : the chart's title, with the highest and the lowest index in 2025
    """
    # Step 1: the chosen countries, and each one's value in the base year
    picked = ulc_all[ulc_all.country.isin(countries)].copy()
    start = picked[picked.year == base].set_index("country").ulc
    # Step 2: the index; `.map(start)` looks up the base-year value of each row's
    # country
    picked["index"] = (100 * picked.ulc / picked.country.map(start)).round(1)
    picked = picked.dropna(subset=["index"])
    # Step 3: the title names the highest and the lowest index in 2025
    last = picked[picked.year == 2025].set_index("country")["index"]
    title = f"No unit labor costs in {base} for these countries"
    if len(last) > 0:
        title = f"Unit labor costs, {base} = 100, in 2025: " + high_low(last)
    return picked, title + missing_note(countries, start.index)
```

```python
# kind: drawing
# @title Drawing code: Fig. 13, unit labor costs in any countries
# Every country gets a fixed color, all of them in one legend
ULC_COLORS = group_colors(
    ulc_all.country.unique(),
    [list(ulc_all.country.unique())],
    {
        "Greece": GREEN,
        "Italy": "#0b4f47",
        "Spain": TEAL,
        "France": "#5aa0d8",
        "Germany": BLUE,
    },
)


def ulc_chart(base=1995, countries=BOOK_ULC):
    """Unit labor costs of any countries, each country's index = 100 in the base year.

    Draws Fig. 13 for any countries (inspired by Fig. 20.13 in Jones).

    Arguments
        base      : the base year, in which every index is 100
        countries : the countries to show
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (ulc_data)
    picked, title = ulc_data(base, countries)
    # Step 2: one line per country; `color_discrete_map` keeps each country's color
    # when the base year changes
    fig = px.line(
        picked,
        x="year",
        y="index",
        color="country",
        hover_name="country",
        color_discrete_map=ULC_COLORS,
        title=title,
        labels={"year": "Year", "index": f"Unit labor costs ({base} = 100)"},
    )
    fig.add_hline(y=100, line_dash="dot", line_color=GRAY)
    # Step 3: the textbook's axis, when all the lines fit in it
    if (len(picked) > 0 and picked["index"].min() >= 40
            and picked["index"].max() <= 220):
        fig.update_layout(
            yaxis_range=[40, 220],
            yaxis_tickvals=list(range(60, 221, 40)),
        )
    # the axis starts in 1987, so that 1990 is not a tick label in the corner
    fig.update_layout(legend_title_text="", xaxis_range=[1987, 2026])
    return fig
```

```python
# kind: widget
# Fig. 13 for any countries, with a menu for the base year
interact(
    ulc_chart,
    base=Dropdown(options=[1995, 1999, 2008, 2015], value=1995,
                  description="base year", style=WIDE),
    countries=SelectMultiple(options=sorted(ulc_all.country.unique()),
                             value=BOOK_ULC, rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 13 with all economies and a base-year slider
# one version per base year; the slider replaces the data of every line
fig = data_slider(
    ulc_chart,
    "base",
    [1995, 1999, 2008, 2015],
    start=1995,
    label="base year",
    title="Unit labor costs, {} = 100",
    countries=tuple(ulc_all.country.unique()),
)
# only the textbook's five are drawn at the start (click the legend to add others),
# and the axis fits the lines shown
legend_only(fig, list(BOOK_ULC))
fig.update_yaxes(autorange=True, tickvals=None)
fig
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 14: Total factor productivity in the United States and Europe

```python
# kind: model
# Load the textbook's six countries (2000 = 100) and the Penn World Table's TFP at
# constant national prices for 120 economies, and look at Italy
tfp = pd.read_csv(DATA_URL + "fig20-14.csv")
tfp_all = pd.read_csv(DATA_URL + "tfp_pwt.csv")
tfp_all[(tfp_all.country == "Italy") & tfp_all.year.isin([1990, 2000, 2023])]
```

```python
# kind: model
# The textbook's six countries
BOOK_TFP = ("United States", "Germany", "Japan", "France", "Spain", "Italy")


def tfp_data(countries):
    """Total factor productivity of the chosen countries, index 2000 = 100 (Fig. 14).

    index = 100 x rtfpna / rtfpna(2000), from 1990 on

    Arguments
        countries : the countries to show
    Returns
        picked : one row per country and year, with the index in the column "tfp"
        title  : the chart's title, with the highest and the lowest index in 2023
    """
    # Step 1: the chosen countries from 1990, and each one's value in 2000
    picked = tfp_all[tfp_all.country.isin(countries) & (tfp_all.year >= 1990)].copy()
    start = picked[picked.year == 2000].set_index("country").rtfpna
    # Step 2: the index, 2000 = 100
    picked["tfp"] = (100 * picked.rtfpna / picked.country.map(start)).round(1)
    picked = picked.dropna(subset=["tfp"])
    # Step 3: the title names the highest and the lowest index in 2023
    last = picked[picked.year == 2023].set_index("country").tfp
    title = "No TFP data for these countries"
    if len(last) > 0:
        title = "TFP, 2000 = 100, in 2023: " + high_low(last)
    return picked, title + missing_note(countries, start.index)
```

```python
# kind: drawing
# @title Drawing code: Fig. 14, TFP in any countries
# Step 1: the website menu, and a fixed color for every country
TFP_GROUPS = country_groups(
    tfp_all.country.unique(),
    BOOK_TFP,
    "Textbook: U.S. and Europe",
)
TFP_COLORS = group_colors(
    tfp_all.country.unique(),
    TFP_GROUPS.values(),
    {
        "United States": BLUE,
        "Germany": TEAL,
        "Japan": GRAY,
        "France": "#5aa0d8",
        "Spain": GREEN,
        "Italy": "#0b4f47",
    },
)


def tfp_chart(countries=BOOK_TFP):
    """Total factor productivity of any countries, index 2000 = 100, 1990-2023.

    Draws Fig. 14 for any countries (inspired by Fig. 20.14 in Jones).

    Arguments
        countries : the countries to show
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (tfp_data)
    picked, title = tfp_data(countries)
    # Step 2: one line per country, and the dotted line at 100
    fig = px.line(
        picked,
        x="year",
        y="tfp",
        color="country",
        hover_name="country",
        color_discrete_map=TFP_COLORS,
        title=title,
        labels={"year": "Year", "tfp": "Total factor productivity (2000 = 100)"},
    )
    fig.add_hline(y=100, line_dash="dot", line_color=GRAY)
    # Step 3: the textbook's axis, when all the lines fit in it
    if len(picked) > 0 and picked.tfp.min() >= 75 and picked.tfp.max() <= 120:
        fig.update_layout(yaxis_range=[75, 120])
    # the axis starts in 1987, so that 1990 is not a tick label in the corner
    fig.update_layout(legend_title_text="", xaxis_range=[1987, 2024])
    return fig
```

```python
# kind: widget
# Fig. 14 for any countries
interact(
    tfp_chart,
    countries=SelectMultiple(options=sorted(tfp_all.country.unique()),
                             value=BOOK_TFP, rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 14 with a menu of country groups
# one picture of Fig. 14 per country group; the menu shows one at a time.
# `with_bolivia` adds Bolivia's line to the legend of every group, a click away
menu_figure(with_bolivia(tfp_chart), TFP_GROUPS)
```

```python
# kind: model
# Step 1: the textbook's file, with country names as column names
TFP_NAMES = {
    "tfp_usa": "United States",
    "tfp_deu": "Germany",
    "tfp_jpn": "Japan",
    "tfp_fra": "France",
    "tfp_esp": "Spain",
    "tfp_ita": "Italy",
}
levels = tfp.set_index("year").rename(columns=TFP_NAMES)
# Step 2: average annual growth from first to last, in percent:
# (A_last / A_first)^(1 / years) - 1
for first, last in [(1990, 2003), (2003, 2019), (2000, 2019), (2000, 2023)]:
    growth = 100 * ((levels.loc[last] / levels.loc[first]) ** (1 / (last - first)) - 1)
    print(f"{first}–{last}:", growth.round(2).to_dict())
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
for fall in [5.0, 20.0]:
    exact = defend_peg_rate(5.25, fall)                    # equation (7) solved for i
    print(f"Expected devaluation {fall:.0f}%: i = {exact:.2f}% (rough rule: {5.25 + fall:.2f}%)")
```

### Data-based problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
ends = pd.read_csv(DATA_URL + "fx_crises.csv")
recent = ends[(ends.year >= 2010) & (ends.year <= 2025)].sort_values(["country", "year"]).copy()
recent["change"] = 100 * recent.groupby("country").per_usd_eop.pct_change()
volatility = recent.groupby("country").change.agg(["std", "count"])
volatility = volatility[volatility["count"] == 15].sort_values("std")
never = volatility[volatility["std"] == 0].index
print(len(volatility), "economies with all 15 changes;", len(never), "never changed their rate:")
print(", ".join(never))
print(volatility[(volatility["std"] > 0) & (volatility["std"] < 0.5)].round(2))
```

```python
# kind: model
denmark = ends[ends.country == "Denmark"].set_index("year").per_usd_eop
euro = ends[ends.country == "Euro area"].set_index("year").per_usd_eop
kroner_per_euro = (denmark / euro).loc[2010:2025]
print(f"Kroner per euro: lowest {kroner_per_euro.min():.3f}, highest {kroner_per_euro.max():.3f}")
print(f"Typical yearly change: against the euro {(100 * kroner_per_euro.pct_change()).std():.2f}%, "
      f"against the dollar {volatility.loc['Denmark', 'std']:.2f}% (the euro: {volatility.loc['Euro area', 'std']:.2f}%)")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
monthly = pd.read_csv(DATA_URL + "fx_monthly.csv")
monthly["year"] = monthly.date.str[:4].astype(int)
yearly = monthly.groupby(["country", "year"]).per_usd.mean()       # annual averages
cpi = pd.read_csv(DATA_URL + "inflation_wdi.csv")
us_mean = cpi[(cpi.country == "United States") & (cpi.year >= 2001) & (cpi.year <= 2024)].inflation.mean()
rows = []
for name in sorted(monthly.country.unique()):
    own = cpi[(cpi.country == name) & (cpi.year >= 2001) & (cpi.year <= 2024)]
    if (name, 2000) in yearly.index and (name, 2024) in yearly.index and len(own) == 24:
        g_E = 100 * np.log(yearly[(name, 2024)] / yearly[(name, 2000)]) / 24
        rows.append({"country": name, "g_E": g_E, "gap": own.inflation.mean() - us_mean})
ppp = pd.DataFrame(rows).set_index("country")
ppp["real"] = ppp.g_E - ppp.gap                                    # equation (5)
print(len(ppp), "currencies; correlation", round(ppp.g_E.corr(ppp.gap), 2),
      "; slope", round(np.polyfit(ppp.gap, ppp.g_E, 1)[0], 2))
print(ppp.sort_values("real").round(2).iloc[[0, 1, 2, -3, -2, -1]])
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
bonds = pd.read_csv(DATA_URL + "yields_monthly.csv")
debts = pd.read_csv(DATA_URL + "debt.csv")
accounts = pd.read_csv(DATA_URL + "current_account_imf.csv")
members = pd.read_csv(DATA_URL + "countries.csv")
early = members[(members.euro_since <= 2009) & (members.country != "Germany")].country
german = bonds[bonds.country == "Germany"].set_index("date")["yield"]
rows = []
for name in early:
    own = bonds[bonds.country == name].set_index("date")["yield"]
    spread = (own - german).loc["2010-01":"2012-12"]
    debt09 = debts[(debts.country == name) & (debts.year == 2009)].debt_imf.iloc[0]
    boom = accounts[(accounts.country == name) & (accounts.year >= 2003) & (accounts.year <= 2007)]
    rows.append({"country": name, "peak_spread": spread.max(), "debt_2009": debt09,
                 "ca_2003_07": boom.ca_gdp.mean()})
euro_crisis = pd.DataFrame(rows).set_index("country").sort_values("peak_spread")
print(euro_crisis.round(1))
print("all:", euro_crisis.corr().round(2).loc["peak_spread", ["debt_2009", "ca_2003_07"]].to_dict())
no_greece = euro_crisis.drop("Greece")
print("without Greece:", no_greece.corr().round(2).loc["peak_spread", ["debt_2009", "ca_2003_07"]].to_dict())
```

```python
# kind: model
portugal = bonds[bonds.country == "Portugal"].set_index("date")["yield"]
month = (portugal - german).loc["2010-01":"2012-12"].idxmax()
p = 1 - (1 + german[month] / 100) / (1 + portugal[month] / 100)      # equation (14), exact
print(f"{month}: Portugal {portugal[month]:.2f}%, Germany {german[month]:.3f}%, default probability {100 * p:.2f}%")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
bonds = pd.read_csv(DATA_URL + "yields_monthly.csv")
monthly = pd.read_csv(DATA_URL + "fx_monthly.csv")
us_yield = bonds[bonds.country == "United States"].set_index("date")["yield"]
jp_yield = bonds[bonds.country == "Japan"].set_index("date")["yield"]
yen_rate = monthly[monthly.country == "Japan"].set_index("date").per_usd
for first, last in [("2021-01", "2022-10"), ("2025-01", "2026-07")]:
    gap_first = us_yield[first] - jp_yield[first]
    gap_last = us_yield[last] - jp_yield[last]
    predicted = 10 * (gap_last - gap_first)                # equation (8) with n = 10
    actual = 100 * np.log(yen_rate[last] / yen_rate[first])
    print(f"{first} to {last}: gap {gap_first:.2f} -> {gap_last:.2f} points, yen {yen_rate[first]:.1f} -> "
          f"{yen_rate[last]:.1f}; predicted {predicted:+.1f}%, actual {actual:+.1f}%")
cpi = pd.read_csv(DATA_URL + "inflation_wdi.csv")
japan = cpi[cpi.country == "Japan"].set_index("year").inflation
print(f"Japanese inflation: {japan.loc[2001:2021].mean():.2f}% a year in 2001-2021, "
      f"{japan.loc[2022:2025].mean():.2f}% in 2022-2025")
```

### Modeling problems

```python
# kind: widget
def tightening_two_decimals(R_new=6.0, b_nx=B_NX):
    """Fig. 4 with b_i = 1, and its readout to two decimals for the half-point steps of b_nx."""
    fig = tightening(R_new, b_nx, B_I)
    invest = -B_I * (R_new - R_BAR) + 0.0                  # + 0.0 avoids printing -0.0
    trade = -b_nx * (R_new - R_BAR) + 0.0
    fig.update_layout(title=f"R′ = {R_new:.2f}%  →  Ỹ′ = {invest + trade + 0.0:.2f}%   "
                            f"(investment {invest:.2f}, net exports {trade:.2f})")
    return fig


interact(tightening_two_decimals,
         R_new=FloatSlider(value=6.0, min=5.0, max=8.0, step=0.5, description="new real interest rate R′ (%)", style=WIDE),
         b_nx=FloatSlider(value=1.0, min=0.0, max=2.0, step=0.5, description="net-export sensitivity b̄ₙₓ", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for b_nx in [1.0, 0.0, 0.5]:
    R_needed = R_BAR + 3 / (B_I + b_nx)                   # the rule, from equation (11) with a = 0
    print(f"b_nx = {b_nx}: R' = {R_needed:.2f}%, output {is_curve(R_needed, b_nx=b_nx):+.1f}%, "
          f"of which net exports {net_exports(R_needed, b_nx=b_nx):+.2f} points")
```

```python
# kind: widget
interact(foreign_rate_shock,
         gap=fixed(2.0),
         t=IntSlider(value=9, min=1, max=20, step=1, description="period t", style=WIDE),
         b_nx=fixed(1.0),
         m=FloatSlider(value=0.5, min=0.5, max=2.0, step=0.25, description="policy response m̄", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
shock = foreign_shock(R_BAR + 2.0)                         # a = 2 in periods 1 to 9
for m in [0.5, 0.75]:
    path = simulate(shock_list(shock), m=m)
    peak = path.pi.idxmax()
    print(f"m = {m}: peak inflation {path.pi.max():.2f}% in period {path.period[peak]}, "
          f"Y~ {path.Y[1]:+.2f}% in period 1 and {path.Y[10]:+.2f}% in period 10")
```

```python
# kind: widget
def trilemma_two_decimals(regime="floating exchange rate", di_world=1.0, di_need=0.0):
    """Fig. 7 with its readout to two decimals, for sliders that move in quarter points."""
    fig = trilemma(regime, di_world, di_need)
    di, dE, lost = trilemma_outcome(regime, di_world, di_need)
    flows = "blocked" if regime == "capital controls" else "free"
    fig.layout.annotations[-1].text = (f"Interest rate: {di:+.2f} pt<br>Exchange rate: {dE:+.2f}%<br>"
                                       f"Capital flows: {flows}")                  # the readout box
    fig.update_layout(title=f"{regime.capitalize()}: Δi = {di:+.2f}, %ΔE = {dE:+.2f}; lost: {lost}")
    return fig


interact(trilemma_two_decimals,
         regime=ToggleButtons(options=["floating exchange rate", "currency board", "capital controls"],
                              value="floating exchange rate", description="regime", style=WIDE),
         di_world=FloatSlider(value=1.0, min=0.0, max=5.0, step=0.25, description="Fed's rate rise Δiʷ (points)", style=WIDE),
         di_need=FloatSlider(value=0.0, min=0.0, max=5.0, step=0.25, description="euro area's own change (points)", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
rates = pd.read_csv(DATA_URL + "fig20-1.csv", parse_dates=["date"]).set_index("date")
dollars_per_euro = 1 / rates.eur_per_usd
before, after = dollars_per_euro["2021-12-01"], dollars_per_euro["2022-12-01"]
change = 100 * (after / before - 1)
print(f"Dollars per euro: {before:.4f} in Dec 2021, {after:.4f} in Dec 2022, a change of {change:+.2f}%")
model = trilemma_outcome("floating exchange rate", 4.25, 2.5)[1]
print(f"Model: {model:+.2f}%; the eta that matches the data: {-change / (4.25 - 2.5):.2f}")
low = dollars_per_euro.loc["2022-01-01":"2022-12-01"]
print(f"Lowest month of 2022: {low.idxmin().strftime('%Y-%m')}, {low.min():.4f} dollars per euro, "
      f"{100 * (low.min() / before - 1):+.1f}% since Dec 2021")
```
