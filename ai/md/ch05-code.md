# Code: 5. The Solow Growth Model

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html

## Learning goals

## Model overview

### The basic Solow model

### Adding population growth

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
# sliders and buttons for the interactive figures
from ipywidgets import interact, interact_manual, FloatSlider, ToggleButtons, Dropdown, fixed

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
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch05/"
```

```python
# kind: folded
# @title Helper for the website versions (run this cell; you do not need to read it)
def slider_figure(make_figure, name, values, start, label=None):
    """Join precomputed versions of a figure with one slider (the website cannot run Python).

    Arguments
        make_figure : the function that draws the figure, e.g. solow_diagram
        name        : the argument the slider moves, e.g. "s"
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
# @title Helper for Bolivia's point in the scatters (run this cell; no need to read it)
# Bolivia's name in the Penn World Table files
BOLIVIA = "Bolivia (Plurinational State of)"


def bolivia_ring(x, y):
    """Bolivia's point as a red ring, hidden until clicked in the legend.

    Arguments
        x, y : Bolivia's coordinates (columns of its rows)
    Returns
        a Plotly trace, tagged meta="BOL"
    """
    return go.Scatter(
        x=list(x),
        y=list(y),
        mode="markers",
        name="Bolivia",
        meta="BOL",
        visible="legendonly",
        marker=dict(symbol="circle-open", color="#c0392b", size=18, line_width=3),
    )
```

```python
# kind: folded
# @title Helper for the website versions with many countries (run this cell; you do not need to read it)
def country_menu(fig, shown, regions, label="Textbook countries"):
    """Draw the countries in `shown` and put every other country one click away in the legend.

    With more than 40 countries, a menu above the plot chooses the region whose countries the legend lists.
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
                visible.append("legendonly")            # Bolivia: in every legend
            elif trace.name not in regions:
                visible.append(True if trace.visible is None else trace.visible)   # not a country: as it was
            elif group is None or regions[trace.name] == group:
                visible.append("legendonly")    # in this region: a click away
            else:
                visible.append(False)                   # another region: hidden
        buttons.append(dict(label=group, method="restyle", args=[{"visible": visible}]))
    # Step 3: start with the first entry, and add the menu when there is more than one
    for trace, v in zip(fig.data, buttons[0]["args"][0]["visible"]):
        trace.visible = v
    if len(groups) > 1:
        menu = dict(type="dropdown", buttons=buttons, x=1, xanchor="right", y=1.02, yanchor="bottom")
        fig.update_layout(updatemenus=list(fig.layout.updatemenus) + [menu], margin=dict(t=110))
    return fig
```

### The model as functions

```python
# kind: model
# `def` creates a function. Its inputs are the arguments in parentheses.
# `A=1.0` gives A a default value, used whenever we do not pass one.
# The text in triple quotes describes the function.
def output(k, A=1.0):
    """Output per person, from the production function.

    Equation (1):  y = A k^(1/3)

    Arguments
        k : capital per person
        A : productivity, A-bar (1 unless we pass another value)
    Returns
        output per person, y
    """
    # `return` gives back the result; `**` means "to the power of"
    return A * k ** (1 / 3)
```

```python
# kind: model
def steady_state_k(s, d, A=1.0, n=0.0):
    """Steady-state capital per person, k*.

    Equation (3), or (9) with population growth:  k* = (s A / (n + d))^(3/2)

    Arguments
        s : investment rate, s-bar
        d : depreciation rate, d-bar
        A : productivity, A-bar
        n : population growth rate, n-bar (0 in the basic model)
    Returns
        steady-state capital per person, k*
    """
    # investment s A k^(1/3) equals (n + d) k exactly at k*; solving for k gives:
    return (s * A / (n + d)) ** (3 / 2)


def steady_state_y(s, d, A=1.0, n=0.0):
    """Steady-state output per person, y*.

    Equation (4), or (9) with population growth:  y* = A^(3/2) (s / (n + d))^(1/2)

    Arguments
        s : investment rate, s-bar
        d : depreciation rate, d-bar
        A : productivity, A-bar
        n : population growth rate, n-bar (0 in the basic model)
    Returns
        steady-state output per person, y*
    """
    # the same as output(steady_state_k(s, d, A, n), A), written as one formula
    return A ** (3 / 2) * (s / (n + d)) ** (1 / 2)
```

### Checking the key results

```python
# kind: model
# Islandia's steady state, from equation (3) and then equation (1)
k_star = steady_state_k(s=0.4, d=0.1)
y_star = output(k_star)

# An f-string, f"... {value:.2f}", puts a value into the text;
# ":.2f" means "two decimals".
print(f"Steady-state capital per person k* = {k_star:.2f}")
print(f"Steady-state output per person  y* = {y_star:.2f}")
# equation (4) must give the same y* as the line above
print(f"Check with equation (4):        y* = {steady_state_y(s=0.4, d=0.1):.2f}")
# consumption is what is not invested, c* = (1 - s) y*
print(f"Consumption per person          c* = {(1 - 0.4) * y_star:.2f}")
# both sides of equation (5), K/Y = s/d
print(f"Capital-output ratio, eq. (5): k*/y* = {k_star / y_star:.2f}   and s/d = {0.4 / 0.1:.2f}")
print(f"Real interest rate (1/3)(d/s):   r* = {100 * 0.1 / (3 * 0.4):.1f}%")
```

```python
# kind: model
# Step 1: start far below the steady state
k = 1.0

# Step 2: apply equation (2) once a year. `range(300)` counts 0, 1, ..., 299,
# so the `for` loop runs its indented lines 300 times.
# `if year in (10, 50, 100)` is true only in those years.
for year in range(300):
    if year in (10, 50, 100):
        print(f"Year {year:3d}: k = {k:.3f}")
    # new k = old k + investment - depreciation
    k = k + 0.4 * output(k) - 0.1 * k

# Step 3: compare the end point with the formula
print(f"Year 300: k = {k:.3f}   (formula: k* = {steady_state_k(s=0.4, d=0.1):.3f})")
```

```python
# kind: model
# Step 1: y* at Islandia's values
base = steady_state_y(s=0.4, d=0.1, A=1.0)

# Step 2: y* with one parameter 1% higher, relative to the base (0.005 = 0.5%)
change_s = steady_state_y(s=0.4 * 1.01, d=0.1, A=1.0) / base - 1
change_A = steady_state_y(s=0.4, d=0.1, A=1.0 * 1.01) / base - 1
change_d = steady_state_y(s=0.4, d=0.1 * 1.01, A=1.0) / base - 1

# Step 3: show them in percent; ":+.3f" shows the sign and three decimals
print(f"1% higher s: y* changes by {100 * change_s:+.3f}%")
print(f"1% higher A: y* changes by {100 * change_A:+.3f}%")
print(f"1% higher d: y* changes by {100 * change_d:+.3f}%")
```

```python
# kind: model
# Islandia's steady state, the benchmark for "how far from k*"
k_star = steady_state_k(s=0.4, d=0.1)

# For capital at 50%, 95% and 150% of the steady state, compute the growth
# rate of k in two ways; ":.0%" shows a share as a percentage
for share in (0.5, 0.95, 1.5):
    k = share * k_star
    direct = (0.4 * output(k) - 0.1 * k) / k        # equation (2): net investment / k
    formula = 0.1 * ((k_star / k) ** (2 / 3) - 1)   # equation (6)
    print(f"k = {share:.0%} of k*: growth of k = {100 * direct:+.2f}% (direct), {100 * formula:+.2f}% (eq. 6)")
```

```python
# kind: model
# y* with 2% and with 3% population growth (equation 9); n + d is 0.10 and then 0.11
y_n2 = steady_state_y(s=0.4, d=0.08, n=0.02)
y_n3 = steady_state_y(s=0.4, d=0.08, n=0.03)
print(f"n = 2%: y* = {y_n2:.3f}")
print(f"n = 3%: y* = {y_n3:.3f}   ({100 * (y_n3 / y_n2 - 1):+.1f}%)")
```

### Drawing tools

```python
# kind: folded
# @title Drawing tool: a curve with its name on the plot
def add_curve(fig, k, y, label, color, y_max, dash="solid", row=None, col=None):
    """Draw one curve of a Solow diagram and write its name at its last point inside the axes.

    Arguments
        fig      : the figure to draw on
        k, y     : the points of the curve (arrays)
        label    : the curve's name, e.g. "Investment, s·y"
        color    : its color, e.g. TEAL
        y_max    : the top of the vertical axis
        dash     : "solid" or "dash"
        row, col : the panel to draw in (only for figures with two panels, Figs. 5 and 7)
    """
    # Step 1: keep the part of the curve below the top of the axes. `y <= y_max`
    # gives True or False for each point; `k[inside]` keeps the points where it is True.
    inside = y <= y_max
    fig.add_trace(go.Scatter(x=k[inside], y=y[inside], name=label, mode="lines",
                             line=dict(color=color, width=3, dash=dash)), row=row, col=col)
    # [-1] is the last element: the last point inside the axes
    k_end, y_end = k[inside][-1], y[inside][-1]

    # Step 2: is another name already close by? (`abs` is the absolute value)
    for old in fig.layout.annotations:
        if old.showarrow is False and old.xref != "paper":
            if abs(old.y - y_end) < y_max / 12 and abs(old.x - k_end) < k[-1] / 3:
                # yes: a bare `return` leaves the function early, without a name
                return

    # Step 3: write the name right after the curve's last point: level with it when
    # the curve reaches the right edge, just below the top if it leaves through the top
    if inside[-1]:
        anchor = "middle"
    else:
        anchor = "top"
    fig.add_annotation(x=k_end, y=y_end, text=label, showarrow=False, xanchor="left", yanchor=anchor,
                       xshift=5, font=dict(color=color, size=13), row=row, col=col)
```

```python
# kind: folded
# @title Drawing tool: an arrow along the capital axis
def add_arrow(fig, k_from, k_to, height):
    """Draw an arrow along the k-axis from k_from to k_to (none if the two are the same).

    Arguments
        fig    : the figure to draw on
        k_from : where capital starts
        k_to   : where capital goes
        height : the height of the arrow on the vertical axis
    """
    # draw it only if the two points are visibly apart
    if abs(k_to - k_from) > 0.1:
        fig.add_annotation(x=k_to, y=height, ax=k_from, ay=height, xref="x", yref="y", axref="x", ayref="y",
                           showarrow=True, arrowhead=3, arrowwidth=2, arrowcolor=GREEN)
```

```python
# kind: folded
# @title Drawing tools: fixed axes that widen only when needed
def axis_end(top, end):
    """The end of a fixed axis, doubled until the highest point fits on the chart.

    Arguments
        top : the highest point to show, e.g. k*
        end : the usual end of the axis
    Returns
        the end of the axis: `end`, or a doubled value if `top` would fall off
    """
    # a `while` loop repeats as long as its condition is true: here, as long as
    # the point would fall off the chart, double the axis
    while top > 0.95 * end:
        end = 2 * end
    return end


def k_axis(k_end):
    """The k-axis of a Solow diagram, from 0 to k_end, with round ticks and none at 0 (the corner).

    Arguments
        k_end : the end of the axis (from axis_end)
    Returns
        the axis settings, for fig.update_layout(xaxis=...)
    """
    # `//` divides and drops the remainder; ticks 5 apart on the usual axis, 0 to 20
    step = 5 * (k_end // 20)
    # list(range(5, 21, 5)) is [5, 10, 15, 20], the ticks of the usual axis
    return dict(title="Capital per person, k", range=[0, k_end], tickvals=list(range(step, k_end + 1, step)))
```

## The Solow diagram and the steady state

### Fig. 1: The Solow diagram

```python
# kind: model
def solow_point(s, d, A, k0):
    """The steady state, and net investment at a starting point (Fig. 1).

    Equations (3) and (2):  k* = (s A / d)^(3/2),  net investment = s A k0^(1/3) - d k0

    Arguments
        s  : investment rate, s-bar
        d  : depreciation rate, d-bar
        A  : productivity, A-bar
        k0 : starting capital per person, k0
    Returns
        k_star : steady-state capital per person, k*
        net    : net investment at k0 (positive: capital grows; negative: it shrinks)
    """
    k_star = steady_state_k(s, d, A)
    # investment minus depreciation at k0: the change in capital, equation (2)
    net = s * output(k0, A) - d * k0
    return k_star, net
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, the Solow diagram
def solow_diagram(s=0.4, d=0.1, A=1.0, k0=2.7):
    """The Solow diagram: investment s*y and depreciation d*k against k.

    Draws Fig. 1 (adapted from Fig. 5.1 in Jones), with the net investment bar at k0
    and an arrow that shows where capital moves.

    Arguments
        s  : investment rate, s-bar
        d  : depreciation rate, d-bar
        A  : productivity, A-bar
        k0 : starting capital per person, k0
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (solow_point)
    k_star, net = solow_point(s, d, A, k0)
    # rounded for the title; + 0.0 turns "-0.000" into "0.000"
    net = round(net, 3) + 0.0

    # Step 2: fixed axes, so that you can see the curves move when a parameter
    # changes. 0 to 20, wider only when k* would fall off the chart
    k_end = axis_end(k_star, 20)
    # `np.linspace(0, k_end, 200)`: 200 evenly spaced values of k from 0 to k_end,
    # the points at which we draw the curves
    k = np.linspace(0, k_end, 200)
    # the top of the vertical axis, higher only when needed
    y_max = axis_end(d * max(k0, k_star), 2.2)

    # Step 3: `go.Figure()` starts an empty chart, and each `add_trace` adds one
    # curve or set of points (`add_curve` calls it and writes the curve's name)
    fig = go.Figure()
    add_curve(fig, k, s * output(k, A), "Investment, s·y", TEAL, y_max)
    add_curve(fig, k, d * k, "Depreciation, d·k", BLUE, y_max)
    # the green bar: net investment at k0, from d*k0 up to s*y0
    fig.add_trace(
        go.Scatter(
            x=[k0, k0],
            y=[d * k0, s * output(k0, A)],
            name="Net investment at k0",
            mode="lines",
            line=dict(color=GREEN, width=5),
        )
    )
    # the steady state: a black dot labeled k*
    fig.add_trace(
        go.Scatter(
            x=[k_star],
            y=[d * k_star],
            name="Steady state",
            mode="markers+text",
            text=["k*"],
            textposition="top left",
            marker=dict(color="black", size=11),
        )
    )
    # an arrow on the k-axis (`add_arrow` draws it with `add_annotation`, which
    # writes a piece of text or an arrow on the chart): from k0 toward k*
    add_arrow(fig, k0, k_star, 0.05)

    # Step 4: the title reports k* and net investment at k0
    fig.update_layout(
        title=f"k* = {k_star:.2f}   |   net investment at k0 = {k0:.1f}: {net:+.3f}",
        xaxis=k_axis(k_end),
        yaxis=dict(title="Investment and depreciation", range=[0, y_max]),
        showlegend=False,
        margin=dict(r=150),            # room on the right for the curve names
    )
    return fig
```

```python
# kind: widget
# Fig. 1 with sliders. `interact` turns each argument of solow_diagram into a
# slider, and draws the figure again every time you move one. The `;` at the end
# only hides an extra line of text.
interact(
    solow_diagram,
    s=FloatSlider(value=0.4, min=0.1, max=0.6, step=0.05,
                  description="investment rate s", style=WIDE),
    d=FloatSlider(value=0.1, min=0.05, max=0.2, step=0.01,
                  description="depreciation rate d", style=WIDE),
    A=FloatSlider(value=1.0, min=0.5, max=1.5, step=0.1,
                  description="productivity A", style=WIDE),
    k0=FloatSlider(value=2.7, min=0.5, max=19.5, step=0.1,
                   description="starting capital k0", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 1 with a precomputed slider for the investment rate
# one picture of Fig. 1 per value of s; the slider shows one at a time
slider_figure(
    solow_diagram,
    "s",
    [0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6],     # the values of s
    start=0.4,
    label="investment rate s",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 2: The Solow diagram with output

```python
# kind: model
def steady_state_uses(s, d, A):
    """The steady state, and the two uses of its output (Fig. 2).

    Equations (3) and (1), then y* = s y* + c*:  consumption c* = (1 - s) y*

    Arguments
        s : investment rate, s-bar
        d : depreciation rate, d-bar
        A : productivity, A-bar
    Returns
        k_star, y_star : steady-state capital and output per person, k* and y*
        i_star, c_star : steady-state investment and consumption per person
    """
    # the steady state, equations (3) and (1)
    k_star = steady_state_k(s, d, A)
    y_star = output(k_star, A)
    # every unit of output is either invested or consumed
    i_star = s * y_star
    c_star = (1 - s) * y_star
    return k_star, y_star, i_star, c_star
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, the Solow diagram with output
def solow_with_output(s=0.4, d=0.1, A=1.0):
    """The Solow diagram with output: y, s*y and d*k, with consumption at k*.

    Draws Fig. 2 (adapted from Fig. 5.2 in Jones).

    Arguments
        s : investment rate, s-bar
        d : depreciation rate, d-bar
        A : productivity, A-bar
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (steady_state_uses)
    k_star, y_star, i_star, c_star = steady_state_uses(s, d, A)

    # Step 2: fixed axes. 0 to 20, wider only when k* would fall off the chart
    k_end = axis_end(k_star, 20)
    k = np.linspace(0, k_end, 200)
    # 0 to 3, higher only when y* would fall off the chart
    y_max = axis_end(y_star, 3.0)

    # Step 3: the three curves
    fig = go.Figure()
    add_curve(fig, k, output(k, A), "Output, y", GREEN, y_max)
    add_curve(fig, k, s * output(k, A), "Investment, s·y", TEAL, y_max)
    add_curve(fig, k, d * k, "Depreciation, d·k", BLUE, y_max)

    # Step 4: consumption in the steady state: the black bar from s*y* up to y*
    fig.add_trace(
        go.Scatter(
            x=[k_star, k_star],
            y=[s * y_star, y_star],
            name="Consumption, c*",
            mode="lines+markers",
            line=dict(color="black", width=4),
        )
    )
    # its label, halfway up the bar
    fig.add_annotation(
        x=k_star,
        y=(1 + s) / 2 * y_star,
        text="c*",
        showarrow=False,
        xanchor="left",
        xshift=6,
    )

    # Step 5: the title reports y* and its two uses
    fig.update_layout(
        title=(
            f"y* = {y_star:.2f}   investment = {i_star:.2f}   "
            f"consumption c* = {c_star:.2f}"
        ),
        xaxis=k_axis(k_end),
        yaxis=dict(title="Output, investment, depreciation", range=[0, y_max]),
        showlegend=False,
        margin=dict(r=150),            # room on the right for the curve names
    )
    return fig
```

```python
# kind: widget
# Fig. 2 with sliders: the investment rate goes up to 0.9, to find the s that
# gives the highest consumption
interact(
    solow_with_output,
    s=FloatSlider(value=0.4, min=0.1, max=0.9, step=0.05,
                  description="investment rate s", style=WIDE),
    d=FloatSlider(value=0.1, min=0.05, max=0.2, step=0.01,
                  description="depreciation rate d", style=WIDE),
    A=FloatSlider(value=1.0, min=0.5, max=1.5, step=0.1,
                  description="productivity A", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 2 with a precomputed slider for the investment rate
# one picture of Fig. 2 per value of s
slider_figure(
    solow_with_output,
    "s",
    [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7],     # the values of s
    start=0.4,
    label="investment rate s",
)
```

```python
# kind: model
# Your turn: try it here

```

## Does the model fit the data?

### Fig. 3: Explaining capital across countries

```python
# kind: model
# Load the data of Fig. 3. `pd.read_csv` reads a data file into a DataFrame, a
# table with named columns; `.head()` shows its first five rows, always a good
# first look at new data.
capital = pd.read_csv(DATA_URL + "fig5-3.csv")
capital.head()
```

```python
# kind: model
def predicted_ky(s_percent, d):
    """The capital-output ratio that the Solow model predicts (Fig. 3).

    Equation (5):  K*/Y* = s / d

    Arguments
        s_percent : investment rate, s-bar, in percent (as in the data)
        d         : depreciation rate, d-bar
    Returns
        the steady-state capital-output ratio, K*/Y*
    """
    # the data give s in percent: divide by 100 first
    return (s_percent / 100) / d
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, the data and the model line K/Y = s/d
def capital_output_chart(d=0.07):
    """The capital-output ratio against the investment rate, with the model line.

    Draws Fig. 3 (inspired by Fig. 5.3 in Jones): one point per country, and the line
    K/Y = s/d of equation (5).

    Arguments
        d : depreciation rate of the model line, d-bar
    Returns
        a Plotly figure
    """
    # Step 1: one point per country; hover over a point to see its name
    fig = px.scatter(
        capital,
        x="inv_rate_avg_1990_2023",
        y="ky_2023",
        hover_name="country",
        labels={
            "inv_rate_avg_1990_2023":
                "Investment rate, s (percent, 1990–2023 average)",
            "ky_2023": "Capital-output ratio, K/Y (2023)",
        },
    )
    # Step 2: the model line, for investment rates from 0 to 55 percent
    s = np.linspace(0, 55, 100)
    add_curve(fig, s, predicted_ky(s, d), "Solow: K/Y = s/d", TEAL, 7)
    # Bolivia's point, ringed: a click away in the legend
    bolivia = capital[capital.country == BOLIVIA]
    fig.add_trace(bolivia_ring(bolivia.inv_rate_avg_1990_2023, bolivia.ky_2023))
    # Step 3: fixed axes, so that the line visibly turns when d changes
    fig.update_layout(
        title=f"Data and the Solow prediction with d = {d:.2f}",
        xaxis=dict(range=[0, 55], tickvals=[10, 20, 30, 40, 50]),
        yaxis_range=[0, 7],
        margin=dict(r=150),            # room on the right for the line's name
    )
    return fig
```

```python
# kind: widget
# Fig. 3 with a slider for the depreciation rate of the model line
interact(
    capital_output_chart,
    d=FloatSlider(value=0.07, min=0.03, max=0.15, step=0.01,
                  description="depreciation rate d", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 3 with a precomputed slider for the depreciation rate
# Step 1: one picture of Fig. 3 per value of d
fig = slider_figure(
    capital_output_chart,
    "d",
    [0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.1, 0.12],     # the values of d
    start=0.07,
    label="depreciation rate d",
)
# Step 2: Bolivia's ring waits in the legend for every d (hide_bolivia_steps)
hide_bolivia_steps(fig)
```

```python
# kind: model
# Your turn: try it here

```

```python
# kind: model
# Load the panel: GDP per person and the investment rate of every country and year
panel = pd.read_csv(DATA_URL + "pwt_panel.csv")
# `panel[panel.year == 2023]` keeps only the rows where the condition is true:
# the countries in 2023 that have a value of GDP per person
latest = panel[panel.year == 2023].dropna(subset=["gdp_pc"])
# `.sort_values("gdp_pc")` sorts the rows from poorest to richest
latest.sort_values("gdp_pc").head()
```

```python
# kind: model
# Step 1: drop Venezuela, then sort the countries of 2023 from poorest to richest;
# `.head(5)` and `.tail(5)` keep the first and the last five rows
panel = panel[panel.country != "Venezuela (Bolivarian Republic of)"]
latest = panel[panel.year == 2023].dropna(subset=["gdp_pc"]).sort_values("gdp_pc")
poorest, richest = latest.head(5), latest.tail(5)

# Step 2: the average investment rate since 1990 of each country.
# `groupby("country")` splits the table by country, and `.inv_rate.mean()`
# averages the investment rate within each country
investment = panel[panel.year >= 1990].groupby("country").inv_rate.mean()

# Step 3: the two ratios of equation (7), rich over poor
income_ratio = richest.gdp_pc.mean() / poorest.gdp_pc.mean()
s_ratio = investment[richest.country].mean() / investment[poorest.country].mean()

# Step 4: show them. `", ".join(...)` glues a list of names into one line of
# text, with commas in between
print("Five richest:", ", ".join(richest.country))
print("Five poorest:", ", ".join(poorest.country))
print(f"Income ratio, rich / poor:         {income_ratio:.0f}")
print(f"Investment-rate ratio, rich / poor: {s_ratio:.1f}")
# investment explains (s_rich / s_poor)^(1/2); productivity explains the rest
print(f"Factor explained by investment:     {s_ratio ** 0.5:.1f}")
print(f"Factor left for productivity:       {income_ratio / s_ratio ** 0.5:.0f}")
```

```python
# kind: model
# The eight largest investment rates in the table: `.nlargest(8, "inv_rate")`
# keeps the eight rows with the largest `inv_rate`, sorted from the top
panel.nlargest(8, "inv_rate")[["country", "year", "inv_rate"]]
```

## Experiments: more investment, faster depreciation

### Fig. 4: An increase in the investment rate

```python
# kind: drawing
# @title Drawing code: Fig. 4, an increase in the investment rate
def increase_in_s(s=0.4, s_new=0.6, d=0.1, A=1.0):
    """The Solow diagram when the investment rate rises from s to s_new.

    Draws Fig. 4 (adapted from Fig. 5.4 in Jones): the investment curve shifts up, and
    capital moves from the old steady state k* to the new one, k**.

    Arguments
        s     : old investment rate, s-bar
        s_new : new investment rate, s-bar'
        d     : depreciation rate, d-bar
        A     : productivity, A-bar
    Returns
        a Plotly figure
    """
    # Step 1: the old and the new steady state, equation (3)
    k_old, k_new = steady_state_k(s, d, A), steady_state_k(s_new, d, A)

    # Step 2: fixed axes. 0 to 25, wider only when a steady state would fall off
    k_end = axis_end(max(k_old, k_new), 25)
    k = np.linspace(0, k_end, 200)
    y_max = axis_end(d * max(k_old, k_new), 2.75)

    # Step 3: the curves; the new ones first, so that their names win a tight spot
    fig = go.Figure()
    add_curve(fig, k, s_new * output(k, A), "s′·y (new)", TEAL, y_max)
    add_curve(fig, k, d * k, "Depreciation, d·k", BLUE, y_max)
    add_curve(fig, k, s * output(k, A), "s·y (old)", GRAY, y_max, dash="dash")

    # Step 4: the two steady states, labeled where no curve passes
    if k_new > k_old:
        places = ["bottom right", "top left"]
    else:
        places = ["top left", "bottom right"]
    fig.add_trace(
        go.Scatter(
            x=[k_old, k_new],
            y=[d * k_old, d * k_new],
            name="k* (old) and k** (new)",
            mode="markers+text",
            text=["k*", "k**"],
            textposition=places,
            marker=dict(color="black", size=11),
        )
    )
    # an arrow on the k-axis, from k* to k**
    add_arrow(fig, k_old, k_new, 0.08)

    # Step 5: the title reports both steady states and their ratio
    fig.update_layout(
        title=(
            f"k* = {k_old:.2f}  →  k** = {k_new:.2f}   "
            f"(k**/k* = {k_new / k_old:.2f})"
        ),
        xaxis=k_axis(k_end),
        yaxis=dict(title="Investment and depreciation", range=[0, y_max]),
        showlegend=False,
        margin=dict(r=150),            # room on the right for the curve names
    )
    return fig
```

```python
# kind: widget
# Fig. 4 with sliders for the old and the new investment rate
interact(
    increase_in_s,
    s=FloatSlider(value=0.4, min=0.1, max=0.8, step=0.05,
                  description="old investment rate s", style=WIDE),
    s_new=FloatSlider(value=0.6, min=0.1, max=0.8, step=0.05,
                      description="new investment rate s'", style=WIDE),
    d=FloatSlider(value=0.1, min=0.05, max=0.2, step=0.01,
                  description="depreciation rate d", style=WIDE),
    A=FloatSlider(value=1.0, min=0.5, max=1.5, step=0.1,
                  description="productivity A", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 4 with a precomputed slider for the new investment rate
# one picture of Fig. 4 per value of s'
slider_figure(
    increase_in_s,
    "s_new",
    [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8],     # the values of s'
    start=0.6,
    label="new investment rate s'",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 5: Output after an increase in the investment rate

```python
# kind: model
def simulate(s_old=0.4, s_new=0.4, d_old=0.1, d_new=0.1, destroyed=0.0,
             A=1.0, change_year=2030, first_year=2015, last_year=2115):
    """Output per person, year by year, when something changes in change_year.

    Equation (2) applied once a year. The economy starts in its old steady state.
    From change_year on, the investment rate is s_new and the depreciation rate is
    d_new; in change_year a share `destroyed` of the capital stock is lost.

    Arguments
        s_old, s_new : investment rate before and from change_year, s-bar and s-bar'
        d_old, d_new : depreciation rate before and from change_year, d-bar and d-bar'
        destroyed    : the share of capital lost in change_year (0: none)
        A            : productivity, A-bar
        change_year  : the year of the change
        first_year, last_year : the first and the last year of the simulation
    Returns
        years  : the years, first_year to last_year
        y_path : output per person in each of those years (an array)
    """
    # Step 1: the years; `np.arange(2015, 2116)` gives the whole years 2015 to 2115
    years = np.arange(first_year, last_year + 1)
    # start in the old steady state
    k = steady_state_k(s_old, d_old, A)

    # Step 2: one pass of the `for` loop per year. `y_path = []` starts an empty
    # list, and `y_path.append(...)` adds one more number to its end
    y_path = []
    for year in years:
        # this year's parameters: the old ones before the change, the new ones from it
        if year < change_year:
            s, d = s_old, d_old
        else:
            s, d = s_new, d_new
        if year == change_year:
            k = k * (1 - destroyed)            # an earthquake or a war destroys capital
        y_path.append(output(k, A))
        # capital accumulation, equation (2): next year's k
        k = k + s * output(k, A) - d * k
    return years, np.array(y_path)
```

```python
# kind: model
def rise_in_s(s_new=0.6, s=0.4, d=0.1):
    """The experiment of Fig. 5: the investment rate rises from s to s_new in 2030.

    Equation (2) year by year (simulate), and the new steady state, equation (3).

    Arguments
        s_new : new investment rate, s-bar'
        s     : old investment rate, s-bar
        d     : depreciation rate, d-bar
    Returns
        years, y    : the years 2015-2115 and output per person in each
        k_new       : the new steady-state capital per person, k**
        growth_2031 : the growth rate of output per person in 2031, in percent
    """
    years, y = simulate(s_old=s, s_new=s_new, d_old=d, d_new=d)
    # the new steady state; the simulation approaches it
    k_new = steady_state_k(s_new, d)
    # y[15] is 2030 and y[16] is 2031
    growth_2031 = 100 * (y[16] / y[15] - 1)
    return years, y, k_new, growth_2031
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, panel (a), the Solow diagram before and after
def diagram_after_s(fig, s, s_new, d, k_new, y_old):
    """Panel (a) of Fig. 5: the Solow diagram with output, old and new.

    Short curve names: output y, the new investment curve s'y, depreciation dk and
    the old investment curve sy (dashed); dots at the old and the new steady state.

    Arguments
        fig      : the two-panel figure; panel (a) is row 1, column 1
        s, s_new : old and new investment rate, s-bar and s-bar'
        d        : depreciation rate, d-bar
        k_new    : the new steady state, k**
        y_old    : output per person in the old steady state, y*
    """
    # capital per person on the horizontal axis, 0 to 25
    k = np.linspace(0, 25, 200)
    # the curves; 3.4 is the top of the vertical axis
    add_curve(fig, k, output(k), "y", GREEN, 3.4, row=1, col=1)
    add_curve(fig, k, s_new * output(k), "s′·y", TEAL, 3.4, row=1, col=1)
    add_curve(fig, k, d * k, "d·k", BLUE, 3.4, row=1, col=1)
    add_curve(fig, k, s * output(k), "s·y", GRAY, 3.4, dash="dash", row=1, col=1)
    # the old and the new steady state, y* and y**
    fig.add_trace(
        go.Scatter(
            x=[steady_state_k(s, d), k_new],
            y=[y_old, output(k_new)],
            name="y* and y**",
            mode="markers+text",
            text=["y*", "y**"],
            textposition=["top left", "bottom right"],
            marker=dict(color="black", size=10),
        ),
        row=1,
        col=1,
    )
    # the horizontal axis of panel (a)
    fig.update_xaxes(
        title_text="Capital per person, k",
        range=[0, 25],
        tickvals=[5, 10, 15, 20, 25],
        row=1,
        col=1,
    )
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, the two panels
def output_after_s(s_new=0.6, scale="ratio"):
    """The Solow diagram with output (a) and output over time (b) when s rises in 2030.

    Draws Fig. 5 (adapted from Fig. 5.5 in Jones).

    Arguments
        s_new : new investment rate, s-bar' (the old one is 0.4)
        scale : "ratio" or "linear", the vertical scale of panel (b)
    Returns
        a Plotly figure
    """
    # Step 1: the experiment (rise_in_s)
    s, d = 0.4, 0.1                    # old investment rate and depreciation rate
    years, y, k_new, growth_2031 = rise_in_s(s_new, s, d)
    growth_2031 = round(growth_2031, 1) + 0.0          # + 0.0 avoids "-0.0"

    # Step 2: `make_subplots(rows=1, cols=2)` makes two panels side by side;
    # `row=..., col=...` tells `add_trace` which panel to draw in
    fig = make_subplots(
        rows=1,
        cols=2,
        horizontal_spacing=0.14,
        subplot_titles=("(a) Solow diagram", "(b) Output over time"),
    )
    diagram_after_s(fig, s, s_new, d, k_new, y[0])
    # panel (b): output per person, year by year
    path = go.Scatter(
        x=years,
        y=y,
        name="Output per person over time",
        line=dict(color=GREEN, width=3),
    )
    fig.add_trace(path, row=1, col=2)

    # Step 3: the axes of panel (b). On a log axis Plotly wants the limits as
    # powers of ten, which is why we write `np.log10(...)`
    fig.update_xaxes(
        title_text="Year",
        range=[2015, 2115],
        tickvals=[2030, 2050, 2070, 2090, 2110],
        row=1,
        col=2,
    )
    if scale == "ratio":
        fig.update_yaxes(
            type="log",
            range=[np.log10(1.0), np.log10(3.4)],
            tickvals=[1.5, 2, 2.5, 3],
            row=1,
            col=2,
        )
    else:
        fig.update_yaxes(range=[1.0, 3.4], row=1, col=2)

    # Step 4: the title reports y*, y** and the growth rate in 2031
    fig.update_layout(
        title=(
            f"y* = {y[0]:.2f} → y** = {output(k_new):.2f}   |   "
            f"growth in 2031: {growth_2031:+.1f}%"
        ),
        showlegend=False,
        yaxis_range=[0, 3.4],          # yaxis is panel (a), yaxis2 is panel (b)
    )
    return fig
```

```python
# kind: widget
# Fig. 5 with a slider for the new investment rate. `ToggleButtons` shows its
# options as buttons: here the vertical scale of panel (b)
interact(
    output_after_s,
    s_new=FloatSlider(value=0.6, min=0.2, max=0.8, step=0.05,
                      description="new investment rate s'", style=WIDE),
    scale=ToggleButtons(options=["ratio", "linear"], description="vertical scale"),
);
```

```python
# kind: website
# @title Website version: Fig. 5 with a precomputed slider and buttons for the scale
# Step 1: one picture of Fig. 5 per value of s'
fig = slider_figure(
    output_after_s,
    "s_new",
    [0.3, 0.4, 0.5, 0.6, 0.7, 0.8],     # the values of s'
    start=0.6,
    label="new investment rate s'",
)
# Step 2: two buttons switch panel (b), `yaxis2`, between a ratio and a linear scale
fig.update_layout(
    updatemenus=[
        dict(
            type="buttons",
            direction="right",
            x=0.99,
            y=0.02,
            xanchor="right",
            yanchor="bottom",
            buttons=[
                dict(
                    label="ratio scale",
                    method="relayout",
                    args=[{"yaxis2.type": "log",
                           "yaxis2.range": [np.log10(1.0), np.log10(3.4)]}],
                ),
                dict(
                    label="linear scale",
                    method="relayout",
                    args=[{"yaxis2.type": "linear", "yaxis2.range": [1.0, 3.4]}],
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

### Fig. 6: A rise in the depreciation rate

```python
# kind: drawing
# @title Drawing code: Fig. 6, a rise in the depreciation rate
def increase_in_d(d=0.1, d_new=0.15, s=0.4, A=1.0):
    """The Solow diagram when the depreciation rate rises from d to d_new.

    Draws Fig. 6 (adapted from Fig. 5.6 in Jones): the depreciation line rotates up,
    and capital falls from the old steady state k* to the new one, k**.

    Arguments
        d     : old depreciation rate, d-bar
        d_new : new depreciation rate, d-bar'
        s     : investment rate, s-bar
        A     : productivity, A-bar
    Returns
        a Plotly figure
    """
    # Step 1: the old and the new steady state, equation (3)
    k_old, k_new = steady_state_k(s, d, A), steady_state_k(s, d_new, A)

    # Step 2: fixed axes. 0 to 20, wider only when a steady state would fall off
    k_end = axis_end(max(k_old, k_new), 20)
    k = np.linspace(0, k_end, 200)
    y_max = axis_end(s * output(max(k_old, k_new), A), 2.4)

    # Step 3: the curves; the new line first, so that its name wins a tight spot
    fig = go.Figure()
    add_curve(fig, k, s * output(k, A), "Investment, s·y", TEAL, y_max)
    add_curve(fig, k, d_new * k, "d′·k (new)", BLUE, y_max)
    add_curve(fig, k, d * k, "d·k (old)", GRAY, y_max, dash="dash")

    # Step 4: the two steady states, labeled where no curve passes
    if k_new < k_old:
        places = ["bottom right", "top left"]
    else:
        places = ["top left", "bottom right"]
    fig.add_trace(
        go.Scatter(
            x=[k_old, k_new],
            y=[d * k_old, d_new * k_new],
            name="k* (old) and k** (new)",
            mode="markers+text",
            text=["k*", "k**"],
            textposition=places,
            marker=dict(color="black", size=11),
        )
    )
    # an arrow on the k-axis, from k* to k**
    add_arrow(fig, k_old, k_new, 0.06)

    # Step 5: the title reports both steady states and their ratio
    fig.update_layout(
        title=(
            f"k* = {k_old:.2f}  →  k** = {k_new:.2f}   "
            f"(k**/k* = {k_new / k_old:.2f})"
        ),
        xaxis=k_axis(k_end),
        yaxis=dict(title="Investment and depreciation", range=[0, y_max]),
        showlegend=False,
        margin=dict(r=150),            # room on the right for the curve names
    )
    return fig
```

```python
# kind: widget
# Fig. 6 with sliders for the old and the new depreciation rate
interact(
    increase_in_d,
    d=FloatSlider(value=0.1, min=0.05, max=0.25, step=0.01,
                  description="old depreciation rate d", style=WIDE),
    d_new=FloatSlider(value=0.15, min=0.05, max=0.25, step=0.01,
                      description="new depreciation rate d'", style=WIDE),
    s=FloatSlider(value=0.4, min=0.1, max=0.6, step=0.05,
                  description="investment rate s", style=WIDE),
    A=FloatSlider(value=1.0, min=0.5, max=1.5, step=0.1,
                  description="productivity A", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 6 with a precomputed slider for the new depreciation rate
# one picture of Fig. 6 per value of d'
slider_figure(
    increase_in_d,
    "d_new",
    [0.06, 0.08, 0.1, 0.12, 0.15, 0.18, 0.2],     # the values of d'
    start=0.15,
    label="new depreciation rate d'",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 7: Output after an increase in the depreciation rate

```python
# kind: model
def rise_in_d(d_new=0.15, s=0.4, d=0.1):
    """The experiment of Fig. 7: the depreciation rate rises from d to d_new in 2030.

    Equation (2) year by year (simulate), and the new steady state, equation (3).

    Arguments
        d_new : new depreciation rate, d-bar'
        s     : investment rate, s-bar
        d     : old depreciation rate, d-bar
    Returns
        years, y    : the years 2015-2115 and output per person in each
        k_new       : the new steady-state capital per person, k**
        growth_2031 : the growth rate of output per person in 2031, in percent
    """
    years, y = simulate(s_old=s, s_new=s, d_old=d, d_new=d_new)
    # the new steady state; the simulation approaches it
    k_new = steady_state_k(s, d_new)
    # y[15] is 2030 and y[16] is 2031
    growth_2031 = 100 * (y[16] / y[15] - 1)
    return years, y, k_new, growth_2031
```

```python
# kind: drawing
# @title Drawing code: Fig. 7, panel (a), the Solow diagram before and after
def diagram_after_d(fig, s, d, d_new, k_new, y_old):
    """Panel (a) of Fig. 7: the Solow diagram with output, old and new.

    Short curve names: output y, investment sy, the new depreciation line d'k and the
    old one dk (dashed); dots at the old and the new steady state.

    Arguments
        fig      : the two-panel figure; panel (a) is row 1, column 1
        s        : investment rate, s-bar
        d, d_new : old and new depreciation rate, d-bar and d-bar'
        k_new    : the new steady state, k**
        y_old    : output per person in the old steady state, y*
    """
    # capital per person on the horizontal axis, 0 to 25
    k = np.linspace(0, 25, 200)
    # the curves; 3.4 is the top of the vertical axis
    add_curve(fig, k, output(k), "y", GREEN, 3.4, row=1, col=1)
    add_curve(fig, k, s * output(k), "s·y", TEAL, 3.4, row=1, col=1)
    add_curve(fig, k, d_new * k, "d′·k", BLUE, 3.4, row=1, col=1)
    add_curve(fig, k, d * k, "d·k", GRAY, 3.4, dash="dash", row=1, col=1)
    # the old and the new steady state, y* and y**
    fig.add_trace(
        go.Scatter(
            x=[steady_state_k(s, d), k_new],
            y=[y_old, output(k_new)],
            name="y* and y**",
            mode="markers+text",
            text=["y*", "y**"],
            textposition=["top left", "bottom right"],
            marker=dict(color="black", size=10),
        ),
        row=1,
        col=1,
    )
    # the horizontal axis of panel (a)
    fig.update_xaxes(
        title_text="Capital per person, k",
        range=[0, 25],
        tickvals=[5, 10, 15, 20, 25],
        row=1,
        col=1,
    )
```

```python
# kind: drawing
# @title Drawing code: Fig. 7, the two panels
def output_after_d(d_new=0.15, scale="ratio"):
    """The Solow diagram with output (a) and output over time (b) when d rises in 2030.

    Draws Fig. 7 (adapted from Fig. 5.7 in Jones).

    Arguments
        d_new : new depreciation rate, d-bar' (the old one is 0.1)
        scale : "ratio" or "linear", the vertical scale of panel (b)
    Returns
        a Plotly figure
    """
    # Step 1: the experiment (rise_in_d)
    s, d = 0.4, 0.1                    # investment rate and old depreciation rate
    years, y, k_new, growth_2031 = rise_in_d(d_new, s, d)
    growth_2031 = round(growth_2031, 1) + 0.0          # + 0.0 avoids "-0.0"

    # Step 2: two panels side by side
    fig = make_subplots(
        rows=1,
        cols=2,
        horizontal_spacing=0.14,
        subplot_titles=("(a) Solow diagram", "(b) Output over time"),
    )
    diagram_after_d(fig, s, d, d_new, k_new, y[0])
    # panel (b): output per person, year by year
    path = go.Scatter(
        x=years,
        y=y,
        name="Output per person over time",
        line=dict(color=GREEN, width=3),
    )
    fig.add_trace(path, row=1, col=2)

    # Step 3: the axes of panel (b), ratio or linear
    fig.update_xaxes(
        title_text="Year",
        range=[2015, 2115],
        tickvals=[2030, 2050, 2070, 2090, 2110],
        row=1,
        col=2,
    )
    if scale == "ratio":
        fig.update_yaxes(
            type="log",
            range=[np.log10(1.0), np.log10(2.9)],
            tickvals=[1.5, 2, 2.5],
            row=1,
            col=2,
        )
    else:
        fig.update_yaxes(range=[1.0, 2.9], row=1, col=2)

    # Step 4: the title reports y*, y** and the growth rate in 2031
    fig.update_layout(
        title=(
            f"y* = {y[0]:.2f} → y** = {output(k_new):.2f}   |   "
            f"growth in 2031: {growth_2031:+.1f}%"
        ),
        showlegend=False,
        yaxis_range=[0, 3.4],          # yaxis is panel (a), yaxis2 is panel (b)
    )
    return fig
```

```python
# kind: widget
# Fig. 7 with a slider for the new depreciation rate and buttons for the scale
interact(
    output_after_d,
    d_new=FloatSlider(value=0.15, min=0.05, max=0.25, step=0.01,
                      description="new depreciation rate d'", style=WIDE),
    scale=ToggleButtons(options=["ratio", "linear"], description="vertical scale"),
);
```

```python
# kind: website
# @title Website version: Fig. 7 with a precomputed slider and buttons for the scale
# Step 1: one picture of Fig. 7 per value of d'
fig = slider_figure(
    output_after_d,
    "d_new",
    [0.06, 0.08, 0.1, 0.12, 0.15, 0.18, 0.2],     # the values of d'
    start=0.15,
    label="new depreciation rate d'",
)
# Step 2: two buttons switch panel (b), `yaxis2`, between a ratio and a linear scale
fig.update_layout(
    updatemenus=[
        dict(
            type="buttons",
            direction="right",
            x=0.99,
            y=0.02,
            xanchor="right",
            yanchor="bottom",
            buttons=[
                dict(
                    label="ratio scale",
                    method="relayout",
                    args=[{"yaxis2.type": "log",
                           "yaxis2.range": [np.log10(1.0), np.log10(2.9)]}],
                ),
                dict(
                    label="linear scale",
                    method="relayout",
                    args=[{"yaxis2.type": "linear", "yaxis2.range": [1.0, 2.9]}],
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

## Transition dynamics in the data

### Fig. 8: Growth rates in the OECD

```python
# kind: model
def growth_since(start, end=2023):
    """One row per country: GDP per person in `start`, and its growth up to `end`.

    Average annual growth, in percent:  100 ((end value / start value)^(1 / years) - 1)

    Arguments
        start : the starting year
        end   : the last year
    Returns
        a table: the country, its OECD flag, GDP per person in both years, the
        average annual growth rate and the starting year
    """
    # Step 1: GDP per person in the first and in the last year
    first = panel[panel.year == start][["iso3", "country", "oecd", "gdp_pc"]]
    last = panel[panel.year == end][["iso3", "gdp_pc"]]
    # Step 2: `merge` joins the two tables on the country code `iso3`, much like
    # matching rows by ID in a spreadsheet; the suffixes name the two GDP columns
    table = first.merge(last, on="iso3", suffixes=("_start", "_end")).dropna()
    # Step 3: the average annual growth rate, in percent
    table["growth"] = 100 * (
        (table.gdp_pc_end / table.gdp_pc_start) ** (1 / (end - start)) - 1
    )
    table["start_year"] = start
    return table


# One table per starting year. After the loop, `pd.concat(tables)` stacks the
# list of tables on top of each other into one long table.
tables = []
for start in [1960, 1970, 1980, 1990, 2000]:
    tables.append(growth_since(start))
growth = pd.concat(tables)
growth.head()
```

```python
# kind: model
# The 38 members, the year each joined, and whether it is in the textbook's figure.
# `~` means "not": here, the members that the textbook's figure leaves out
members = pd.read_csv(DATA_URL + "oecd_members.csv")
members[~members.in_textbook]
```

```python
# kind: model
# Today's members only: `growth.iso3.isin(members.iso3)` keeps the rows whose
# country code is in the members' list
oecd = growth[growth.iso3.isin(members.iso3)].copy()
# `.map(...)` replaces each value of a column using a dictionary, here True and
# False by readable group names
oecd["group"] = oecd.oecd.map(
    {True: "OECD in the textbook (24)", False: "Joined the OECD later"}
)
```

```python
# kind: drawing
# @title Drawing code: Fig. 8, growth rates in the OECD
# Step 1: one point per country, one picture per starting year
fig = px.scatter(
    oecd,
    x="gdp_pc_start",
    y="growth",
    hover_name="country",
    color="group",                          # each group: its own color and line
    color_discrete_map={
        "OECD in the textbook (24)": BLUE,
        "Joined the OECD later": "#e0a33b",
    },
    animation_frame="start_year",           # the play button and the slider
    trendline="ols",                        # a least-squares line per group
    trendline_options=dict(log_x=True),     # fitted to the log of GDP per person
    log_x=True,                             # a ratio scale for GDP per person
    range_x=[1000, 120000],
    range_y=[-1, 7],
    labels={
        "gdp_pc_start":
            "GDP per person in the starting year (2021 dollars, ratio scale)",
        "growth": "Average annual growth to 2023 (percent)",
        "start_year": "Starting year",
    },
    title="Within the OECD, the countries that started poorer grew faster",
)
# Step 2: hide the later members until you click their name in the legend.
# `update_traces(selector=...)` changes only the traces of that group, and
# "legendonly" hides them
fig.update_traces(
    selector=dict(legendgroup="Joined the OECD later"),
    visible="legendonly",
)
fig.update_layout(legend_title_text="")
# Step 3: Bolivia, not an OECD member, as its own point outside the groups and
# their lines, a click away in the legend; each animation frame (`frame.data`)
# moves it to the frame's starting year
bolivia = growth[growth.country == BOLIVIA]
start = bolivia[bolivia.start_year == int(fig.frames[0].name)]
fig.add_trace(bolivia_ring(start.gdp_pc_start, start.growth))
for frame in fig.frames:
    one = bolivia[bolivia.start_year == int(frame.name)]
    frame.data = frame.data + (
        go.Scatter(x=list(one.gdp_pc_start), y=list(one.growth)),
    )
fig.show()
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 9: Growth rates around the world

```python
# kind: model
# Step 1: a readable group name for the legend
growth["group"] = growth.oecd.map({True: "OECD", False: "Rest of the world"})

# Step 2: the least-squares line through all countries, one per starting year.
# `groupby("start_year")` takes one starting year at a time; `np.polyfit` fits a
# straight line against `np.log10` of GDP per person (the axis is a ratio scale).
x_line = np.array([300, 400000])                   # the two ends of the line
complete = growth.dropna(subset=["gdp_pc_start", "growth"])
# starting year -> the line's two y values
world_line = {}
for year, data in complete.groupby("start_year"):
    slope, intercept = np.polyfit(np.log10(data.gdp_pc_start), data.growth, 1)
    world_line[str(year)] = intercept + slope * np.log10(x_line)
```

```python
# kind: drawing
# @title Drawing code: Fig. 9, growth rates around the world
# Step 1: one point per country, one picture per starting year
fig = px.scatter(
    growth,
    x="gdp_pc_start",
    y="growth",
    color="group",
    hover_name="country",
    animation_frame="start_year",
    log_x=True,
    range_x=[300, 400000],
    range_y=[-6, 10],
    labels={
        "gdp_pc_start":
            "GDP per person in the starting year (2021 dollars, ratio scale)",
        "growth": "Average annual growth to 2023 (percent)",
        "group": "Countries",
        "start_year": "Starting year",
    },
    title="Across the world, catch-up is far weaker than within the OECD",
)
# Step 2: the gray line of the first starting year, in the first picture
fig.add_scatter(
    x=x_line,
    y=world_line[fig.frames[0].name],
    mode="lines",
    line_color=GRAY,
    name="All countries: least-squares line",
)
# Step 3: the line of each starting year in its animation frame (`frame.data`),
# so that the line moves when you press play
for frame in fig.frames:
    frame.data = frame.data + (go.Scatter(x=x_line, y=world_line[frame.name]),)
# Step 4: Bolivia's point, ringed, a click away in the legend, in every frame
bolivia = growth[growth.country == BOLIVIA]
start = bolivia[bolivia.start_year == int(fig.frames[0].name)]
fig.add_trace(bolivia_ring(start.gdp_pc_start, start.growth))
for frame in fig.frames:
    one = bolivia[bolivia.start_year == int(frame.name)]
    frame.data = frame.data + (
        go.Scatter(x=list(one.gdp_pc_start), y=list(one.growth)),
    )
fig.show()
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 10: Investment in South Korea and the Philippines

```python
# kind: drawing
# @title Drawing code: Fig. 10, short country names for the title
SHORT_NAMES = {
    "Republic of Korea": "South Korea",
    "Russian Federation": "Russia",
    "D.R. of the Congo": "DR Congo",
    "Taiwan, Province of China": "Taiwan",
    "China, Hong Kong SAR": "Hong Kong",
    "Lao People's DR": "Laos",
    "U.R. of Tanzania": "Tanzania",
    "Syrian Arab Republic": "Syria",
    "Republic of Moldova": "Moldova",
    "United States": "U.S.",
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
# @title Drawing code: Fig. 10, the palette of country colors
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
# @title Drawing code: Fig. 10, a color for every country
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
# @title Drawing code: Fig. 10, the region groups and the colors
# each country's World Bank region; `.set_index("country").region` gives each
# country's region with the countries as labels
regions = pd.read_csv(DATA_URL + "regions.csv").set_index("country").region
# the textbook's countries and their colors
INV_BOOK = {"Republic of Korea": BLUE, "Philippines": TEAL, "United States": GREEN}
# one group per region view: the textbook's three, plus the countries of the region.
# `regions[regions == region].index` lists the countries of one region, and
# `list(INV_BOOK)` lists the keys of the dictionary
INV_GROUPS = []
for region in sorted(regions.unique()):
    INV_GROUPS.append(list(INV_BOOK) + list(regions[regions == region].index))
INV_COLORS = group_colors(sorted(panel.country.unique()), INV_GROUPS, INV_BOOK)
```

```python
# kind: model
def investment_data(country_a, country_b):
    """The investment rates of Fig. 10: two countries and the United States.

    Arguments
        country_a, country_b : the two countries to compare (names as in `panel`)
    Returns
        names    : the chosen countries, each once, without the United States
        chosen   : their rows of `panel` with data, and those of the United States
        averages : each country's average investment rate since 1990, in percent
        missing  : the countries with no investment data
    """
    # Step 1: each country once (you might pick the same country twice, or the
    # United States, which is always drawn)
    names, missing = [], []
    for name in [country_a, country_b]:
        if name != "United States" and name not in names:
            names.append(name)
    # Step 2: their rows; `panel.country.isin([...])` keeps the rows whose country
    # is in the list
    chosen = panel[panel.country.isin(names + ["United States"])]
    chosen = chosen.dropna(subset=["inv_rate"])
    # Step 3: each country's average investment rate since 1990, and the countries
    # that have no data at all
    averages = {}
    for name in names + ["United States"]:
        recent = chosen[(chosen.country == name) & (chosen.year >= 1990)].inv_rate
        averages[name] = recent.mean()
        if name not in set(chosen.country):
            missing.append(name)
    return names, chosen, averages, missing
```

```python
# kind: drawing
# @title Drawing code: Fig. 10, investment in two countries and the U.S.
def investment_chart(country_a="Republic of Korea", country_b="Philippines"):
    """The investment rates of two countries and the United States, 1950-2023.

    Draws Fig. 10 (inspired by Fig. 5.10 in Jones).

    Arguments
        country_a, country_b : the two countries drawn next to the United States
    Returns
        a Plotly figure
    """
    # Step 1: the data (investment_data), and a title with each average since 1990
    names, chosen, averages, missing = investment_data(country_a, country_b)
    title = "Average investment rate since 1990:"
    for name in names + ["United States"]:
        title = title + f" {short(name)} {averages[name]:.0f}%,"
    # `.rstrip(",")` removes the last comma
    title = title.rstrip(",")
    if missing:
        short_missing = []
        for name in missing:
            short_missing.append(short(name))
        title = f"No investment data for {' and '.join(short_missing)}"

    # Step 2: one line per country, each in its own color
    fig = px.line(
        chosen,
        x="year",
        y="inv_rate",
        color="country",
        category_orders={"country": names + ["United States"]},
        color_discrete_map=INV_COLORS,
        labels={"inv_rate": "Investment rate (percent of GDP)", "year": "Year"},
    )
    # Bolivia, when chosen, under its short name in the legend and the hover box
    for trace in fig.data:
        if trace.name == BOLIVIA:
            trace.update(
                name="Bolivia",
                hovertemplate=trace.hovertemplate.replace(BOLIVIA, "Bolivia"),
            )

    # Step 3: the textbook's 0-60 percent, widened in steps for the few countries
    # that invest more. `a if condition else b` gives a when the condition is true
    # and b otherwise; `np.ceil` rounds up
    top = 60
    biggest = chosen.inv_rate.max()
    if biggest > 57:
        top = 100 if biggest <= 95 else 100 * np.ceil(biggest / 95)
    fig.update_layout(
        title=title,
        yaxis_range=[min(0, chosen.inv_rate.min() - 2), top],
        xaxis=dict(range=[1950, 2023], tickvals=[1960, 1980, 2000, 2020]),
        legend_title_text="",
    )
    return fig
```

```python
# kind: widget
# Fig. 10 with two menus. A `Dropdown` is a menu, here of every country in the
# data: `.unique()` keeps each name once, and `sorted(...)` puts them A to Z
countries = sorted(panel.country.unique())
# Each choice is a (label, name) pair: the menu shows Bolivia under its short name
choices = []
for name in countries:
    label = "Bolivia" if name == BOLIVIA else name
    choices.append((label, name))
interact(
    investment_chart,
    country_a=Dropdown(options=choices, value="Republic of Korea",
                       description="country A", style=WIDE),
    country_b=Dropdown(options=choices, value="Philippines",
                       description="country B", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 10 with every country (region menu and legend)
# Step 1: one line per country with data, each in its own color
fig = px.line(
    panel.dropna(subset=["inv_rate"]),
    x="year",
    y="inv_rate",
    color="country",
    color_discrete_map=INV_COLORS,
    labels={"inv_rate": "Investment rate (percent of GDP)", "year": "Year"},
)
# Step 2: the title of the default chart, and the textbook's axes
fig.update_layout(
    title=investment_chart().layout.title.text,
    yaxis_range=[0, 60],
    legend_title_text="",
    xaxis=dict(range=[1950, 2023], tickvals=[1960, 1980, 2000, 2020]),
)
# Step 3: draw the textbook's three countries; the region menu adds the others
country_menu(fig, ["Republic of Korea", "Philippines", "United States"], regions)
# Step 4: Bolivia under its short name, waiting in the legend of every menu
# entry (hide_bolivia)
for trace in fig.data:
    if trace.name == BOLIVIA:
        trace.update(
            name="Bolivia",
            legendgroup="Bolivia",
            hovertemplate=trace.hovertemplate.replace(BOLIVIA, "Bolivia"),
        )
hide_bolivia(fig)
```

```python
# kind: model
# Step 1: the investment rates since 1990 (computed for Fig. 3's Key numbers) and
# GDP per person in 2023; `.iloc[0]` takes the value of the first (only) row
s_kor, s_usa = investment["Republic of Korea"], investment["United States"]
y_kor = latest[latest.country == "Republic of Korea"].gdp_pc.iloc[0]
y_usa = latest[latest.country == "United States"].gdp_pc.iloc[0]

# Step 2: equation (7) with equal depreciation rates: the investment part, and
# then the productivity ratio that explains the rest
investment_part = (s_kor / s_usa) ** 0.5
# solve equation (7) for A_Korea / A_US
A_ratio = ((y_kor / y_usa) / investment_part) ** (2 / 3)
print(f"Investment rates since 1990: Korea {s_kor:.1f}%, United States {s_usa:.1f}%")
print(f"Investment part of eq. (7):  {investment_part:.2f}")
print(f"Actual income ratio, 2023:   {y_kor / y_usa:.2f}")
print(f"Implied productivity ratio:  {A_ratio:.2f}")
```

```python
# kind: model
# Your turn: try it here

```

## Population growth

### Fig. 11: The Solow diagram with population growth

```python
# kind: drawing
# @title Drawing code: Fig. 11, the Solow diagram with population growth
def solow_with_population(s=0.4, n=0.02, d=0.08, A=1.0):
    """The Solow diagram with population growth: s*y against the line (n + d)*k.

    Draws Fig. 11 (adapted from Fig. 5.11 in Jones).

    Arguments
        s : investment rate, s-bar
        n : population growth rate, n-bar
        d : depreciation rate, d-bar
        A : productivity, A-bar
    Returns
        a Plotly figure
    """
    # Step 1: the steady state with population growth, equation (9)
    k_star = steady_state_k(s, d, A, n=n)
    y_star = output(k_star, A)

    # Step 2: fixed axes. 0 to 20, wider only when k* would fall off the chart
    k_end = axis_end(k_star, 20)
    k = np.linspace(0, k_end, 200)
    y_max = axis_end(s * y_star, 2.2)

    # Step 3: the curves; the dashed gray line is the case without population growth
    fig = go.Figure()
    add_curve(fig, k, s * output(k, A), "Investment, s·y", TEAL, y_max)
    add_curve(fig, k, (n + d) * k, "(n + d)·k", BLUE, y_max)
    add_curve(fig, k, d * k, "d·k", GRAY, y_max, dash="dash")
    # the steady state: a black dot labeled k*
    fig.add_trace(
        go.Scatter(
            x=[k_star],
            y=[(n + d) * k_star],
            name="Steady state",
            mode="markers+text",
            text=["k*"],
            textposition="top left",
            marker=dict(color="black", size=11),
        )
    )

    # Step 4: the title reports k*, y* and the growth rate of total GDP, n
    fig.update_layout(
        title=(
            f"k* = {k_star:.2f}   y* = {y_star:.2f}   |   "
            f"total GDP grows at n = {100 * n:.1f}% a year"
        ),
        xaxis=k_axis(k_end),
        yaxis=dict(title="Investment and (n + d)·k", range=[0, y_max]),
        showlegend=False,
        margin=dict(r=150),            # room on the right for the curve names
    )
    return fig
```

```python
# kind: widget
# Fig. 11 with sliders; population growth moves in steps of 0.005, shown with
# three decimals (`readout_format=".3f"`)
interact(
    solow_with_population,
    s=FloatSlider(value=0.4, min=0.1, max=0.6, step=0.05,
                  description="investment rate s", style=WIDE),
    n=FloatSlider(value=0.02, min=0.0, max=0.05, step=0.005,
                  description="population growth n", style=WIDE,
                  readout_format=".3f"),
    d=FloatSlider(value=0.08, min=0.03, max=0.15, step=0.01,
                  description="depreciation rate d", style=WIDE),
    A=FloatSlider(value=1.0, min=0.5, max=1.5, step=0.1,
                  description="productivity A", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 11 with a precomputed slider for population growth
# one picture of Fig. 11 per value of n
slider_figure(
    solow_with_population,
    "n",
    [0.0, 0.01, 0.02, 0.03, 0.04, 0.05],     # the values of n
    start=0.02,
    label="population growth n",
)
```

```python
# kind: model
# Your turn: try it here

```

## A disaster: the earthquake

### Fig. 12: The Solow diagram after an earthquake

```python
# kind: model
def earthquake_capital(destroyed, s=0.4, d=0.1, A=1.0):
    """Capital per person before and right after an earthquake (Fig. 12).

    Equation (3) for k*, then k0 = (1 - destroyed) k*; no parameter changes.

    Arguments
        destroyed : the share of the capital stock destroyed
        s         : investment rate, s-bar
        d         : depreciation rate, d-bar
        A         : productivity, A-bar
    Returns
        k_star : capital per person before the earthquake, the steady state k*
        k0     : capital per person right after it
    """
    k_star = steady_state_k(s, d, A)
    # the earthquake destroys a share of the capital stock
    k0 = (1 - destroyed) * k_star
    return k_star, k0
```

```python
# kind: drawing
# @title Drawing code: Fig. 12, the jump from k* to k0
def mark_earthquake(fig, k_star, k0, A):
    """Mark the earthquake on the Solow diagram of Fig. 12.

    Two dots on the output curve, y* before and y0 after, and a red arrow along the
    k-axis from k* to k0.

    Arguments
        fig    : the figure to draw on
        k_star : capital per person before the earthquake, k*
        k0     : capital per person right after it
        A      : productivity, A-bar
    """
    # output before and after: two dots on the output curve
    fig.add_trace(
        go.Scatter(
            x=[k_star, k0],
            y=[output(k_star, A), output(k0, A)],
            name="Output before and after",
            mode="markers+text",
            text=["y*", "y0"],
            textposition="top left",
            marker=dict(color="black", size=11),
        )
    )
    # the red arrow: the jump from k* to k0, drawn in the units of the axes
    fig.add_annotation(
        x=k0,
        y=0.15,
        ax=k_star,
        ay=0.15,
        xref="x",
        yref="y",
        axref="x",
        ayref="y",
        showarrow=True,
        arrowhead=3,
        arrowwidth=2,
        arrowcolor="crimson",
        text="earthquake",
    )
```

```python
# kind: drawing
# @title Drawing code: Fig. 12, the Solow diagram after an earthquake
def earthquake_diagram(destroyed=0.5):
    """The Solow diagram when an earthquake moves the economy from k* to k0.

    Draws Fig. 12 (adapted from Fig. 5.12 in Jones); no curve shifts.

    Arguments
        destroyed : the share of the capital stock destroyed
    Returns
        a Plotly figure
    """
    # Step 1: the parameters do not change; capital before and after
    s, d, A = 0.4, 0.1, 1.0
    k_star, k0 = earthquake_capital(destroyed, s, d, A)
    k = np.linspace(0, 14, 200)

    # Step 2: the three curves; 2.7 is the top of the vertical axis
    fig = go.Figure()
    add_curve(fig, k, output(k, A), "Output, y", GREEN, 2.7)
    add_curve(fig, k, s * output(k, A), "Investment, s·y", TEAL, 2.7)
    add_curve(fig, k, d * k, "Depreciation, d·k", BLUE, 2.7)
    # Step 3: output before and after, and the jump from k* to k0
    mark_earthquake(fig, k_star, k0, A)

    # Step 4: the title reports the fall in capital and in output
    fig.update_layout(
        title=(
            f"k falls from {k_star:.1f} to {k0:.1f};  "
            f"output falls to {output(k0) / output(k_star):.0%} of y*"
        ),
        xaxis=dict(
            title="Capital per person, k",
            range=[0, 14],
            tickvals=[2, 4, 6, 8, 10, 12, 14],
        ),
        yaxis=dict(title="Output, investment, depreciation", range=[0, 2.7]),
        showlegend=False,
        margin=dict(r=150),            # room on the right for the curve names
    )
    return fig
```

```python
# kind: widget
# Fig. 12 with a button: `interact_manual` adds one, so nothing happens until
# you press it; `.options(manual_name=...)` sets the text on the button
earthquake = interact_manual.options(manual_name="Earthquake!")
earthquake(
    earthquake_diagram,
    destroyed=FloatSlider(value=0.5, min=0.1, max=0.9, step=0.1,
                          description="share of capital destroyed", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 12 with a precomputed slider for the share destroyed
# one picture of Fig. 12 per share of capital destroyed
slider_figure(
    earthquake_diagram,
    "destroyed",
    [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9],     # the shares
    start=0.5,
    label="share of capital destroyed",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 13: Output per person after an earthquake

```python
# kind: model
def earthquake_recovery(destroyed):
    """Output per person when an earthquake destroys capital in 2030 (Fig. 13).

    Equation (2) year by year (simulate), from the steady state.

    Arguments
        destroyed : the share of the capital stock destroyed in 2030
    Returns
        years, y : the years 2015-2115 and output per person in each
        fall     : the fall in output in 2030, in percent of y*
        back     : the years after 2030 in which output is back within 1% of y*
    """
    years, y = simulate(destroyed=destroyed)
    # y[0] is the steady state y* (2015) and y[15] is output in 2030
    fall = 100 * (1 - y[15] / y[0])
    # a boolean array is True where both conditions hold; `years[...]` keeps those
    back = years[(years > 2030) & (y >= 0.99 * y[0])]
    return years, y, fall, back
```

```python
# kind: drawing
# @title Drawing code: Fig. 13, output per person after an earthquake
def output_after_earthquake(destroyed=0.5, scale="ratio"):
    """Output per person over time when an earthquake destroys capital in 2030.

    Draws Fig. 13 (adapted from Fig. 5.13 in Jones).

    Arguments
        destroyed : the share of the capital stock destroyed in 2030
        scale     : "ratio" or "linear", the vertical scale
    Returns
        a Plotly figure
    """
    # Step 1: the recovery (earthquake_recovery)
    years, y, fall, back = earthquake_recovery(destroyed)

    # Step 2: output over time, and the steady state as a dashed line
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=years,
            y=y,
            name="Output per person",
            line=dict(color=GREEN, width=3),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=[2015, 2115],
            y=[y[0], y[0]],
            name="Steady state y*",
            mode="lines",
            line=dict(color=GRAY, dash="dash"),
        )
    )

    # Step 3: a ratio or a linear vertical scale
    if scale == "ratio":
        fig.update_yaxes(
            type="log",
            range=[np.log10(0.8), np.log10(2.2)],
            tickvals=[1, 1.5, 2],
        )
    else:
        fig.update_yaxes(range=[0.8, 2.2])

    # Step 4: the title reports the fall and the first year back near y*
    fig.update_layout(
        title=(
            f"Output falls by {fall:.0f}% in 2030 and is back "
            f"within 1% of y* in {back[0]}"
        ),
        xaxis=dict(
            title="Year",
            range=[2015, 2115],
            tickvals=[2030, 2050, 2070, 2090, 2110],
        ),
        yaxis_title="Output per person, y",
    )
    return fig
```

```python
# kind: widget
# Fig. 13 with a slider for the share destroyed and buttons for the scale
interact(
    output_after_earthquake,
    destroyed=FloatSlider(value=0.5, min=0.1, max=0.9, step=0.1,
                          description="share of capital destroyed", style=WIDE),
    scale=ToggleButtons(options=["ratio", "linear"], description="vertical scale"),
);
```

```python
# kind: website
# @title Website version: Fig. 13 with a precomputed slider and buttons for the scale
# Step 1: one picture of Fig. 13 per share of capital destroyed
fig = slider_figure(
    output_after_earthquake,
    "destroyed",
    [0.1, 0.3, 0.5, 0.7, 0.9],     # the shares
    start=0.5,
    label="share of capital destroyed",
)
# Step 2: two buttons switch the vertical axis between a ratio and a linear scale
fig.update_layout(
    updatemenus=[
        dict(
            type="buttons",
            direction="right",
            x=0.99,
            y=0.02,
            xanchor="right",
            yanchor="bottom",
            buttons=[
                dict(
                    label="ratio scale",
                    method="relayout",
                    args=[{"yaxis.type": "log",
                           "yaxis.range": [np.log10(0.8), np.log10(2.2)]}],
                ),
                dict(
                    label="linear scale",
                    method="relayout",
                    args=[{"yaxis.type": "linear", "yaxis.range": [0.8, 2.2]}],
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

## Concluding remarks

## Practice problems

### Conceptual problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
inv_factor = (24.9 / 4.9) ** 0.5                    # (a) equation (4) with A and d fixed
income_factor = 2439 / 666                           # (b) the actual rise in y
A_factor = (income_factor / inv_factor) ** (2 / 3)
print(f"(a) investment factor: {inv_factor:.2f}")
print(f"(b) income factor: {income_factor:.2f}, implied productivity factor: {A_factor:.2f}")
print(f"(c) investment share of the rise in ln y: {np.log(inv_factor) / np.log(income_factor):.2f}")
```

### Data-based problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
pwt = pd.read_csv(DATA_URL + "pwt_panel.csv")
groups = pd.read_csv(DATA_URL + "regions.csv")
rows = pwt[(pwt.year >= 1990) & (pwt.inv_rate <= 100)]        # drop implausible rates (Fig. 3)
groups["s"] = groups.iso3.map(rows.groupby("iso3").inv_rate.mean())
by_group = groups.groupby("income_group").s.median().sort_values()
print(by_group.round(1))

groups["y"] = groups.iso3.map(pwt[pwt.year == 2023].set_index("iso3").gdp_pc)
y_by_group = groups.groupby("income_group").y.median()
print(f"Ratio of median GDP per person, high / low income, 2023: {y_by_group['High income'] / y_by_group['Low income']:.0f}")
print(f"Ratio that investment alone explains (equation 7): {(by_group['High income'] / by_group['Low income']) ** 0.5:.2f}")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
ky = pd.read_csv(DATA_URL + "fig5-3.csv")
ky["d_implied"] = (ky.inv_rate_avg_1990_2023 / 100) / ky.ky_2023       # equation (5) solved for d
pwt = pd.read_csv(DATA_URL + "pwt_panel.csv")
rows_1990 = pwt[pwt.year == 1990][["iso3", "gdp_pc"]]
rows_2023 = pwt[pwt.year == 2023][["iso3", "gdp_pc"]]
both = rows_1990.merge(rows_2023, on="iso3", suffixes=("_1990", "_2023"))
both["growth"] = 100 * ((both.gdp_pc_2023 / both.gdp_pc_1990) ** (1 / 33) - 1)
ky = ky.merge(both[["iso3", "growth"]], on="iso3").sort_values("d_implied")
print(f"Median implied depreciation rate: {ky.d_implied.median():.3f}")
print(ky.head(5)[["country", "d_implied", "growth"]].round(3).to_string(index=False))
print(ky.tail(5)[["country", "d_implied", "growth"]].round(3).to_string(index=False))
print(f"Correlation of growth and the implied rate: {ky.growth.corr(ky.d_implied):.2f}")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
pwt = pd.read_csv(DATA_URL + "pwt_panel.csv")
pwt = pwt[pwt.country != "Venezuela (Bolivarian Republic of)"]       # implausible 2023 value (Fig. 3)
rates = pwt[(pwt.year >= 1990) & (pwt.inv_rate <= 100)].groupby("iso3").inv_rate.mean()
rows_1990 = pwt[pwt.year == 1990][["iso3", "gdp_pc"]]
rows_2023 = pwt[pwt.year == 2023][["iso3", "gdp_pc"]]
cc = rows_1990.merge(rows_2023, on="iso3", suffixes=("_1990", "_2023")).dropna()
cc["growth"] = 100 * ((cc.gdp_pc_2023 / cc.gdp_pc_1990) ** (1 / 33) - 1)
cc["log_y1990"] = np.log(cc.gdp_pc_1990)
cc["s"] = cc.iso3.map(rates)
cc = cc.dropna()
high = cc[cc.s >= cc.s.median()]
low = cc[cc.s < cc.s.median()]
print(f"All countries ({len(cc)}):     slope {np.polyfit(cc.log_y1990, cc.growth, 1)[0]:.2f}")
print(f"High investment ({len(high)}): slope {np.polyfit(high.log_y1990, high.growth, 1)[0]:.2f}")
print(f"Low investment ({len(low)}):  slope {np.polyfit(low.log_y1990, low.growth, 1)[0]:.2f}")
```

### Modeling problems

```python
# kind: widget
interact(solow_diagram,
         s=FloatSlider(value=0.4, min=0.3, max=0.6, step=0.02, description="investment rate s", style=WIDE),
         d=FloatSlider(value=0.1, min=0.1, max=0.15, step=0.01, description="depreciation rate d", style=WIDE),
         A=fixed(1.0), k0=fixed(8.0));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
c_without = (1 - 0.4) * steady_state_y(s=0.4, d=0.12)
c_with = (1 - 0.48) * steady_state_y(s=0.48, d=0.12)
print(f"k* without the subsidy: {steady_state_k(s=0.4, d=0.12):.2f}")
print(f"c* without the subsidy: {c_without:.3f}   with the subsidy: {c_with:.3f}")
```

```python
# kind: widget
interact(output_after_s,
         s_new=FloatSlider(value=0.44, min=0.41, max=0.56, step=0.01, description="new investment rate s'", style=WIDE),
         scale=ToggleButtons(options=["ratio", "linear"], description="vertical scale"));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
s_target = 0.4 * 1.1 ** 2                              # (a) from equation (4)
years, y_path = simulate(s_old=0.4, s_new=s_target)
halfway = years[y_path >= 2.1][0]                      # (c) the first year with half of the gain
print(f"(a) s' = {s_target:.3f} gives y** = {steady_state_y(s=s_target, d=0.1):.3f}")
print(f"(c) half of the gain is reached in {halfway}, {halfway - 2030} years after the change")
print(f"(d) s' for a 20% gain: {0.4 * 1.2 ** 2:.3f}")
```

```python
# kind: widget
interact(solow_with_population,
         s=FloatSlider(value=0.3, min=0.25, max=0.4, step=0.01, description="investment rate s", style=WIDE),
         n=FloatSlider(value=0.024, min=0.01, max=0.03, step=0.001, description="population growth n", style=WIDE, readout_format=".3f"),
         d=fixed(0.05), A=fixed(1.0));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for n_growth in (0.024, 0.010):
    k_ss = steady_state_k(s=0.3, d=0.05, n=n_growth)
    y_ss = steady_state_y(s=0.3, d=0.05, n=n_growth)
    newcomers = n_growth * k_ss / (0.3 * y_ss)           # (a) the share of investment that equips newcomers
    print(f"(a) n = {n_growth:.3f}: k* = {k_ss:.2f}, y* = {y_ss:.3f}, newcomers' share {100 * newcomers:.1f}%")
s_same = 0.3 * (0.024 + 0.05) / (0.010 + 0.05)
print(f"(b) s = {s_same:.2f} with n = 0.024 gives y* = {steady_state_y(s=s_same, d=0.05, n=0.024):.3f}")
```

```python
# kind: widget
interact(solow_with_output,
         s=FloatSlider(value=0.42, min=0.25, max=0.5, step=0.01, description="investment rate s", style=WIDE),
         d=fixed(0.1), A=fixed(1.0));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
years, y_path = simulate(s_old=0.42, s_new=1 / 3)
c_path = []
for i in range(len(years)):
    if years[i] < 2030:
        c_path.append((1 - 0.42) * y_path[i])
    else:
        c_path.append((1 - 1 / 3) * y_path[i])
c_path = np.array(c_path)
print(f"Before the cut: c = {c_path[0]:.3f}")
print(f"2030: c = {c_path[15]:.3f}   2050: c = {c_path[35]:.3f}   2115: c = {c_path[-1]:.3f}")
print(f"Lowest c from 2030 on: {c_path[15:].min():.3f}")
```
