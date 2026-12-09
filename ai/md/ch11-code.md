# Code: 11. The IS Curve

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch11-the-is-curve.html

## Learning goals

## Model overview

### The IS curve

### The multiplier

### Permanent income and consumption smoothing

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
# sliders and buttons for the interactive figures
from ipywidgets import interact, fixed, FloatSlider, IntSlider, ToggleButtons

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
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch11/"
```

```python
# kind: folded
# @title Helper for the website versions (run this cell; you do not need to read it)
def slider_figure(make_figure, name, values, start, label=None):
    """Join precomputed versions of a figure with one slider (the website cannot run Python).

    Arguments
        make_figure : the function that draws the figure, e.g. is_diagram
        name        : the argument the slider moves, e.g. "b"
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
# Islandia's baseline: no demand shock, b-bar = 2, r-bar = 5 percent
A_BAR, B_BAR, R_BAR = 0.0, 2.0, 5.0


# `def` creates a function. Its inputs are the arguments in parentheses.
# `b=B_BAR` gives b a default value, the constant above, used whenever we do not
# pass one. The text in triple quotes describes the function.
def is_curve(R, a=A_BAR, b=B_BAR, r_bar=R_BAR):
    """Short-run output on the IS curve, in percent of potential output.

    Equation (3):  Y~ = a - b (R - r_bar)

    Arguments
        R     : the real interest rate, in percent
        a     : the aggregate demand shock, a-bar
        b     : how strongly investment reacts to the interest rate, b-bar
        r_bar : the marginal product of capital, r-bar, in percent
    Returns
        short-run output, Y~, in percent
    """
    # `return` gives back the result: below potential when R is above r-bar
    return a - b * (R - r_bar)
```

```python
# kind: model
def investment_share(R, a_i=17.0, b=B_BAR, r_bar=R_BAR):
    """Investment in percent of potential output.

    Equation (2):  I/Ybar = a_i - b (R - r_bar)

    Arguments
        R     : the real interest rate, in percent
        a_i   : the normal investment share, a-bar_i, in percent
        b     : how strongly investment reacts to the interest rate, b-bar
        r_bar : the marginal product of capital, r-bar, in percent
    Returns
        investment in percent of potential output, I/Ybar
    """
    # investment falls by b points for every point that R rises above r-bar
    return a_i - b * (R - r_bar)


def demand_shock(a_c=65.0, a_i=17.0, a_g=20.0, a_ex=12.0, a_im=14.0):
    """The aggregate demand shock, a-bar, from the five shares (in percent).

    Equation (3):  a = a_c + a_i + a_g + a_ex - a_im - 100

    Arguments
        a_c, a_i, a_g : the normal shares of consumption, investment and government purchases
        a_ex, a_im    : the normal shares of exports and imports
    Returns
        the aggregate demand shock, a-bar, in percentage points
    """
    # zero when the normal shares add up to exactly potential output
    return a_c + a_i + a_g + a_ex - a_im - 100
```

### Checking the key results

```python
# kind: model
# Islandia's baseline demand shock, and the IS curve at R = 5% and R' = 6%.
# An f-string, f"... {value:.1f}", puts a value into the text;
# ":.1f" means "one decimal".
print(f"Demand shock with the baseline shares:  a = {demand_shock():.1f}")
print(f"R = r_bar = 5%:  Y~ = {is_curve(5.0):.1f}%,  investment = {investment_share(5.0):.1f}% of potential")
print(f"R' = 6%:         Y~ = {is_curve(6.0):.1f}%,  investment = {investment_share(6.0):.1f}% of potential")
```

```python
# kind: model
# Step 1: the baseline shares, in percent of potential output
a_c, a_g, a_ex, a_im = 65.0, 20.0, 12.0, 14.0
# Step 2: build output share by share at three interest rates.
# `for R in [4.0, 5.0, 7.0]:` runs the indented lines once for each number
# in the list, with R set to that number.
for R in [4.0, 5.0, 7.0]:
    I_share = investment_share(R)                    # equation (2)
    # equation (1), divided by potential output
    Y_share = a_c + I_share + a_g + a_ex - a_im
    # Step 3: compare with equation (3); ":+.0f" shows the sign and no decimals
    print(f"R = {R:.0f}%: I/Ybar = {I_share:.0f}%, Y/Ybar = {Y_share:.0f}%, so Y~ = {Y_share - 100:+.0f}%"
          f"   |   equation (3): Y~ = {is_curve(R):+.0f}%")
```

```python
# kind: model
# Step 1: illustrative tax revenue, in percent of potential output
taxes = 18.0
# output at potential and the interest rate at r-bar
Y_share, I_share = 100.0, investment_share(R_BAR)
# Step 2: the three kinds of saving of equation (4)
private = Y_share - taxes - a_c
government = taxes - a_g
foreign = a_im - a_ex
# Step 3: their sum must equal investment
print(f"Private saving {private:.0f} + government saving {government:+.0f} + foreign saving {foreign:+.0f}"
      f" = {private + government + foreign:.0f}")
print(f"Investment = {I_share:.0f}")
```

```python
# kind: model
# Step 1: short-run output at the baseline, R = r-bar
base = is_curve(R_BAR)
# Step 2: change one thing at a time; the predictions are in parentheses
print(f"R up 1 point:              {is_curve(R_BAR + 1) - base:+.1f}   (predicted -b = {-B_BAR:+.1f})")
print(f"r_bar up 1 point:          {is_curve(R_BAR, r_bar=R_BAR + 1) - base:+.1f}   (predicted +b = {B_BAR:+.1f})")
print(f"a_c up 1 point:            {is_curve(R_BAR, a=demand_shock(a_c=66.0)) - base:+.1f}   (predicted +1)")
print(f"a_im up 1 point:           {is_curve(R_BAR, a=demand_shock(a_im=15.0)) - base:+.1f}   (predicted -1)")
# a steeper or flatter curve still passes through R = r-bar at Y~ = a
print(f"b doubled, at R = r_bar:   {is_curve(R_BAR, b=2 * B_BAR) - base:+.1f}   (predicted 0)")
print(f"Slope of the curve in the diagram: dR/dY~ = -1/b = {-1 / B_BAR:.2f}")
```

```python
# kind: model
# Step 1: how much consumption reacts to short-run output, x-bar
x = 1 / 3
# R up 1 point: investment and output fall by b = 2 points
first_round = is_curve(R_BAR + 1)

# Step 2: add up 30 rounds. `range(1, 31)` counts 1, 2, ..., 30.
# `total = total + this_round` replaces the old value of total by the new one.
total, this_round = 0.0, first_round
for round_number in range(1, 31):
    total = total + this_round
    # `if ... in (1, 2, 3, 30)` is true only for those rounds
    if round_number in (1, 2, 3, 30):
        print(f"After round {round_number:2d}: Y~ = {total:.4f}%")
    # the next round: consumption falls by x times the last change
    this_round = x * this_round

# Step 3: compare with equation (5) and the geometric sum; `**` means "to the power of"
print(f"Equation (5): Y~ = {first_round / (1 - x):.4f}%   (multiplier 1/(1 - x) = {1 / (1 - x):.2f})")
print(f"Geometric sum of 30 terms, (1 - x**30) / (1 - x) = {(1 - x ** 30) / (1 - x):.6f}")
```

```python
# kind: model
# At two interest rates, equation (5) and the identity (1) must give the same gap
for R in [4.0, 6.0]:
    Y_tilde = is_curve(R) / (1 - x)                  # equation (5)
    C_share = a_c + x * Y_tilde                      # consumption now reacts to Y~
    # equation (1), divided by potential output
    Y_share = C_share + investment_share(R) + a_g + a_ex - a_im
    print(f"R = {R:.0f}%: equation (5) gives Y~ = {Y_tilde:+.3f}%; the identity gives Y/Ybar - 100 = {Y_share - 100:+.3f}%")
```

```python
# kind: model
# Step 1: an illustrative income stream over five periods, R = 2% as a decimal
rate = 0.02
incomes = [20.0, 40.0, 60.0, 40.0, 10.0]

# Step 2: the present values in equation (6). `incomes[t]` is the element at
# position t, counting from 0, and `len(incomes)` is the length of the list.
pv_income, pv_one = 0.0, 0.0
for t in range(len(incomes)):
    pv_income = pv_income + incomes[t] / (1 + rate) ** t
    pv_one = pv_one + 1 / (1 + rate) ** t            # present value of 1 every period
y_p = pv_income / pv_one                             # step 2
print(f"Permanent income y^p = {y_p:.3f} (average income: {sum(incomes) / len(incomes):.1f})")
print(f"Present value of income: {pv_income:.3f};  of y^p in every period: {y_p * pv_one:.3f}")

# Step 3: a windfall of 50,000 dollars; 2,000 periods stand in for "forever".
# ":,.0f" writes a number with commas between the thousands.
W = 50000.0
pv_interest = 0.0
for t in range(1, 2001):
    pv_interest = pv_interest + rate * W / (1 + rate) ** t
print(f"Windfall {W:,.0f}: consume {rate * W:,.0f} more per year; present value of that = {pv_interest:,.0f}")

# Step 4: a tax today or the same tax plus interest next year
tau = 1000.0
print(f"Tax of {tau:,.0f} today vs {(1 + rate) * tau:,.0f} next year: present values {tau:,.0f} and {(1 + rate) * tau / (1 + rate):,.0f}")
```

### Drawing tools

```python
# kind: folded
# @title Drawing tool: fixed axes that widen only when needed
# fixed axes (output from -EDGE to EDGE), so that you can see the curves move
EDGE, R_RANGE = 10, [0, 10]


def axis_edge(points, room=2.0):
    """Half-width of the output axis: EDGE, or wider (in steps of 2) if a point needs it.

    Arguments
        points : the output levels that must fit on the axis
        room   : the space to keep between the farthest point and the edge
    Returns
        the half-width of the output axis
    """
    # `np.abs` and `np.max` work on a whole list: the farthest point from zero
    far = np.max(np.abs(points))
    # `np.ceil` rounds up and `int` makes a whole number; `max(a, b)` is the larger
    return max(EDGE, 2 * int(np.ceil((far + room) / 2)))
```

```python
# kind: folded
# @title Drawing tools: an IS curve with its name at its lower end
def is_end(a=A_BAR, b=B_BAR, r_bar=R_BAR, edge=EDGE):
    """The lower end of an IS curve inside the axes, with room left for its name.

    The end is at R = 1, or 2 points before the edge of the output axis.

    Arguments
        a, b, r_bar : the IS curve's a-bar, b-bar and r-bar
        edge        : the half-width of the output axis
    Returns
        the point (Y~, R) where the curve ends
    """
    # `min(a, b)` is the smaller of the two
    Y_end = min(edge - 2.0, is_curve(1.0, a, b, r_bar))
    return Y_end, r_bar + (a - Y_end) / b     # the IS curve solved for R


def labels_crowd(a, b, r_bar, edge=EDGE):
    """True when the names of this IS curve and of the baseline curve would overlap.

    Arguments
        a, b, r_bar : the IS curve's a-bar, b-bar and r-bar
        edge        : the half-width of the output axis
    Returns
        True if the two lower ends are too close, False otherwise
    """
    Y1, R1 = is_end(edge=edge)
    Y2, R2 = is_end(a, b, r_bar, edge)
    # `abs(x)` is x without its sign; a wider axis squeezes the names together
    return abs(Y1 - Y2) < 1.2 * edge / EDGE and abs(R1 - R2) < 0.6


def add_is(fig, label, color, a=A_BAR, b=B_BAR, r_bar=R_BAR, dash="solid", edge=EDGE):
    """Draw an IS curve (output Y~ across, the real interest rate R up), named at its lower end.

    Arguments
        fig         : the figure to draw on, started with `go.Figure()`
        label       : the curve's name, e.g. "IS"
        color       : its color, e.g. BLUE
        a, b, r_bar : the IS curve's a-bar, b-bar and r-bar
        dash        : "solid" or "dash"
        edge        : the half-width of the output axis
    """
    # Step 1: the upper end is at R = 9.5, or at the left edge
    Y_top = max(0.5 - edge, is_curve(9.5, a, b, r_bar))
    # Step 2: `np.linspace` gives 101 evenly spaced output levels between the two ends
    Y = np.linspace(Y_top, is_end(a, b, r_bar, edge)[0], 101)
    # Step 3: `add_trace` adds a line to a chart started with `go.Figure()`. The
    # formula works on the whole array at once, so one line gives R at every output
    # level. `[""] * 100 + [label]` is 100 empty texts and the name, so with
    # mode="lines+text" only the last point shows it.
    fig.add_trace(go.Scatter(x=Y, y=r_bar + (a - Y) / b, mode="lines+text", text=[""] * 100 + [label],
                             textposition="bottom right", textfont=dict(size=15, color=color),
                             cliponaxis=False,
                             name=label, showlegend=False, line=dict(color=color, width=4, dash=dash)))
```

```python
# kind: folded
# @title Drawing tools: points, arrows and the axes of an IS diagram
def label_side(Y, Y_other):
    """Where to write a point's name, away from another curve.

    Arguments
        Y       : the output level of the point
        Y_other : where another curve passes at the same interest rate
    Returns
        "bottom left" if the other curve passes just to the right, "top right" otherwise
    """
    # `if` runs the indented line only when its condition is true
    if Y_other > Y:
        return "bottom left"
    return "top right"


def add_point(fig, Y, R, label, position="top right", edge=EDGE):
    """Mark the point (Y, R) with a dot, a label and dashed guides to both axes.

    Arguments
        fig      : the figure to draw on
        Y, R     : the point's output and real interest rate
        label    : the point's name
        position : where the name goes, e.g. from label_side
        edge     : the half-width of the output axis
    """
    # Step 1: dashed guides from the left axis to the point and down to the bottom
    fig.add_trace(go.Scatter(x=[-edge, Y, Y], y=[R, R, R_RANGE[0]], mode="lines", showlegend=False,
                             line=dict(color="black", width=1, dash="dash")))
    # Step 2: the dot and its name
    fig.add_trace(go.Scatter(x=[Y], y=[R], mode="markers+text", text=[label], textposition=position,
                             textfont=dict(size=16), showlegend=False, marker=dict(color="black", size=12)))


def add_arrow(fig, x0, y0, x1, y1):
    """Draw an arrow from (x0, y0) to (x1, y1) in axis units; nothing if they are the same.

    Arguments
        fig    : the figure to draw on
        x0, y0 : where the arrow starts
        x1, y1 : where it points
    """
    # `!=` means "is not equal to". `add_annotation` with axref="x" and ayref="y"
    # draws the arrow from (ax, ay) to (x, y), both in axis units.
    if (x0, y0) != (x1, y1):
        fig.add_annotation(x=x1, y=y1, ax=x0, ay=y0, xref="x", yref="y", axref="x", ayref="y", text="",
                           showarrow=True, arrowhead=3, arrowwidth=2, arrowcolor="black")


def is_axes(fig, title, edge=EDGE):
    """Fixed axes for every IS diagram (no tick in the bottom-left corner), with a title.

    Arguments
        fig   : the figure to set up
        title : the title, with a readout of the numbers
        edge  : the half-width of the output axis
    """
    # with edge = 10, list(range(2 - edge, edge + 1, 2)) is -8, -6, ..., 10
    fig.update_layout(title=title,
                      xaxis=dict(title="Short-run output, Ỹ (percent)", range=[-edge, edge],
                                 tickvals=list(range(2 - edge, edge + 1, 2)), zeroline=False),
                      yaxis=dict(title="Real interest rate, R (percent)", range=R_RANGE,
                                 tickvals=list(range(1, 11)), zeroline=False))
```

## Deriving the IS curve

### Fig. 1: Introducing the IS curve

```python
# kind: drawing
# @title Drawing code: Fig. 1, the IS curve and the economy at R
def introducing_is(R=5.0):
    """The IS curve, with the economy at the real interest rate R.

    Draws Fig. 1 (adapted from Fig. 11.1 in Jones). The title follows the chain of
    the chapter: R, then the investment share, then short-run output.

    Arguments
        R : the real interest rate, in percent
    Returns
        a Plotly figure
    """
    # Step 1: short-run output at R, on the IS curve (equation 3)
    Y = is_curve(R)

    # Step 2: the curve, and a dot (with no name) where the economy is
    fig = go.Figure()
    add_is(fig, "IS curve", BLUE)
    add_point(fig, Y, R, "")

    # Step 3: the title reports R, the investment share at R and output
    title = (
        f"R = {R:.1f}%  →  investment = {investment_share(R):.1f}% of Ȳ  "
        f"→  Ỹ = {Y:.1f}%"
    )
    is_axes(fig, title)
    return fig
```

```python
# kind: widget
# Fig. 1 with a slider. `interact` turns each argument of introducing_is into a
# slider, and draws the figure again every time you move one; `FloatSlider` is a
# slider for decimal numbers. The `;` at the end only hides an extra line of text.
interact(
    introducing_is,
    R=FloatSlider(value=5.0, min=1.0, max=9.0, step=0.5,
                  description="real interest rate R (%)", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 1 with a precomputed slider for the real interest rate
# one picture of Fig. 1 per value of R; the slider shows one at a time
slider_figure(
    introducing_is,
    "R",
    [2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0],     # the values of R
    start=5.0,
    label="real interest rate R (%)",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 2: The IS curve

```python
# kind: drawing
# @title Drawing code: Fig. 2, the IS curve and its three parameters
def is_diagram(a=A_BAR, b=B_BAR, r_bar=R_BAR):
    """The IS curve Y~ = a - b (R - r_bar), with the point where R = r_bar.

    Draws Fig. 2 (adapted from Fig. 11.2 in Jones). At R = r-bar the IS curve gives
    Y~ = a-bar. When a parameter differs from the baseline, the baseline curve IS
    stays behind as a dashed gray line, and the new curve is called IS'.

    Arguments
        a     : the aggregate demand shock, a-bar
        b     : the sensitivity of investment to the interest rate, b-bar
        r_bar : the marginal product of capital, r-bar, in percent
    Returns
        a Plotly figure
    """
    # Step 1: the curves. `(a, b, r_bar) != (A_BAR, B_BAR, R_BAR)` compares three
    # numbers at once: it is true as soon as one of them differs from the baseline
    fig = go.Figure()
    if (a, b, r_bar) != (A_BAR, B_BAR, R_BAR):
        old_label = "IS"
        if labels_crowd(a, b, r_bar):
            old_label = ""          # the two names would overlap: keep only the new one
        add_is(fig, old_label, GRAY, dash="dash")      # the baseline, dashed gray
        add_is(fig, "IS′", BLUE, a, b, r_bar)            # the new curve IS'
    else:
        add_is(fig, "IS", BLUE)

    # Step 2: the point where R = r-bar, so that Y~ = a-bar
    add_point(fig, a, r_bar, "R = r̄")

    # Step 3: the title writes out the IS equation with the chosen numbers
    title = (
        f"IS: Ỹ = {a:.2f} − {b:.2f} × (R − {r_bar:.2f});   "
        f"at R = r̄ = {r_bar:.2f}%, Ỹ = {a:.2f}%"
    )
    is_axes(fig, title)
    return fig
```

```python
# kind: widget
# Fig. 2 with sliders for the three parameters of the IS curve
interact(
    is_diagram,
    a=FloatSlider(value=0.0, min=-4.0, max=4.0, step=0.5,
                  description="demand shock ā", style=WIDE),
    b=FloatSlider(value=2.0, min=0.5, max=4.0, step=0.25,
                  description="sensitivity of investment b̄", style=WIDE),
    r_bar=FloatSlider(value=5.0, min=2.0, max=8.0, step=0.5,
                      description="marginal product of capital r̄ (%)", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 2 with a precomputed slider for the slope parameter b
# one picture of Fig. 2 per value of b
slider_figure(
    is_diagram,
    "b",
    [0.5, 1.0, 1.5, 2.0, 3.0, 4.0],     # the values of b
    start=2.0,
    label="sensitivity of investment b̄",
)
```

```python
# kind: model
# Your turn: try it here

```

## Using the IS curve

### Fig. 3: An increase in the real interest rate to R′

```python
# kind: drawing
# @title Drawing code: Fig. 3 (and Figs. 4, 7, 8, 9), the economy moves from A to B
def is_experiment(R_new=R_BAR, a_new=A_BAR, r_new=R_BAR, b=B_BAR):
    """One IS experiment: the economy moves from A (the baseline) to B.

    Draws Fig. 3, and also Figs. 4, 7, 8 and 9 (adapted from Fig. 11.3, 11.4 and
    11.7-11.9 in Jones). A is the baseline, R = r-bar and Y~ = 0; B is on the new IS
    curve, at the new interest rate. The defaults are the baseline: nothing changes.

    Arguments
        R_new : the new real interest rate, R', in percent
        a_new : the new demand shock, a-bar'
        r_new : the new marginal product of capital, r-bar', in percent
        b     : the sensitivity of investment to the interest rate, b-bar
    Returns
        a Plotly figure
    """
    # Step 1: output at B, on the new IS curve (equation 3)
    Y_B = is_curve(R_new, a_new, b, r_new)
    # the new curve at R = 7.5, where an arrow shows the shift
    Y_shift = is_curve(7.5, a_new, b, r_new)
    # widen the output axis only when needed
    edge = max(axis_edge([Y_B]), axis_edge([Y_shift], room=0.5))
    # true when the curve moves: one of its three parameters is not the baseline
    shifted = (a_new, r_new, b) != (A_BAR, R_BAR, B_BAR)

    # Step 2: the curves; when the curve moves, the old one stays as a dashed line
    fig = go.Figure()
    if shifted:
        old_label = "IS"
        if labels_crowd(a_new, b, r_new, edge):
            old_label = ""          # the two names would overlap: keep only the new one
        add_is(fig, old_label, GRAY, dash="dash", edge=edge)
        add_is(fig, "IS′", BLUE, a_new, b, r_new, edge=edge)
        add_arrow(fig, is_curve(7.5), 7.5, Y_shift, 7.5)      # the shift of the curve
    else:
        add_is(fig, "IS", BLUE, edge=edge)
    # a dotted guide: the new curve passes through the point Y~ = a', R = r-bar'
    if r_new != R_BAR:
        fig.add_shape(
            type="line",
            x0=-edge,
            y0=r_new,
            x1=a_new,
            y1=r_new,
            line=dict(color=GRAY, dash="dot"),
        )

    # Step 3: the points; A is on the old curve, B on the new one
    side_A = label_side(0.0, is_curve(R_BAR, a_new, b, r_new))
    add_point(fig, 0.0, R_BAR, "A", side_A, edge)
    if (Y_B, R_new) != (0.0, R_BAR):
        side_B = label_side(Y_B, is_curve(R_new))
        add_point(fig, Y_B, R_new, "B", side_B, edge)
    # the arrows: the change in the interest rate (left), the change in output
    add_arrow(fig, 0.7 - edge, R_BAR, 0.7 - edge, R_new)
    add_arrow(fig, 0.0, 0.6, Y_B, 0.6)

    # Step 4: the title reports the new values and the move from A to B
    title = (
        f"R′ = {R_new:.2f}%, ā′ = {a_new:.2f}, r̄′ = {r_new:.2f}%, b̄ = {b:.2f}:   "
        f"Ỹ = 0.00% → {Y_B:.2f}%  (A → B)"
    )
    is_axes(fig, title, edge)
    return fig
```

```python
# kind: widget
# Fig. 3 with sliders: the new interest rate R' starts at the textbook's 6 percent
interact(
    is_experiment,
    R_new=FloatSlider(value=6.0, min=2.0, max=8.0, step=0.5,
                      description="new interest rate R′ (%)", style=WIDE),
    a_new=FloatSlider(value=0.0, min=-4.0, max=4.0, step=0.5,
                      description="new demand shock ā′", style=WIDE),
    r_new=FloatSlider(value=5.0, min=3.0, max=7.0, step=0.25,
                      description="new marginal product r̄′ (%)", style=WIDE),
    b=FloatSlider(value=2.0, min=1.0, max=3.0, step=0.25,
                  description="sensitivity of investment b̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 3 with a precomputed slider for the new interest rate
# one picture of Fig. 3 per value of R'
slider_figure(
    is_experiment,
    "R_new",
    [5.0, 5.5, 6.0, 6.5, 7.0, 7.5, 8.0],     # the values of R'
    start=6.0,
    label="new interest rate R′ (%)",
)
```

```python
# kind: model
# Output at R = 5, 6 and 7 percent (equation 3), with b-bar = 2 and with b-bar = 3
for R in [5.0, 6.0, 7.0]:
    print(f"R = {R:.1f}%:  Y~ = {is_curve(R):.1f}%   "
          f"(with b = 3: {is_curve(R, b=3.0):.1f}%)")
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 4: An aggregate demand shock

```python
# kind: widget
# Fig. 4 with sliders: the new demand shock a' starts at 2
interact(
    is_experiment,
    R_new=FloatSlider(value=5.0, min=2.0, max=8.0, step=0.5,
                      description="new interest rate R′ (%)", style=WIDE),
    a_new=FloatSlider(value=2.0, min=-4.0, max=4.0, step=0.5,
                      description="new demand shock ā′", style=WIDE),
    r_new=FloatSlider(value=5.0, min=3.0, max=7.0, step=0.25,
                      description="new marginal product r̄′ (%)", style=WIDE),
    b=FloatSlider(value=2.0, min=1.0, max=3.0, step=0.25,
                  description="sensitivity of investment b̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 4 with a precomputed slider for the new demand shock
# one picture of Fig. 4 per value of a'
slider_figure(
    is_experiment,
    "a_new",
    [-2.0, -1.0, 0.0, 1.0, 2.0, 3.0, 4.0],     # the values of a'
    start=2.0,
    label="new demand shock ā′",
)
```

```python
# kind: model
def multiplier(x):
    """The multiplier of the IS curve.

    Equation (5): multiplier = 1 / (1 - x), when consumption rises by x for each
    point of short-run output Y~.

    Arguments
        x : the rise in consumption per point of Y~, x-bar (between 0 and 1)
    Returns
        the multiplier, 1 / (1 - x)
    """
    return 1 / (1 - x)


# the textbook's example
x = 1 / 3
# without the multiplier: a +2 demand shock, and R up by half a point (equation 3)
Y_shock, Y_rate = is_curve(R_BAR, a=2.0), is_curve(5.5)
print(f"x = 1/3:  multiplier = {multiplier(x):.2f}")
# with the multiplier, each effect is multiplied by 1 / (1 - x)
print(f"Demand shock a = +2:  Y~ = {Y_shock:.1f}% without, "
      f"{multiplier(x) * Y_shock:.1f}% with the multiplier")
print(f"R up by 0.5 point:   Y~ = {Y_rate:.1f}% without, "
      f"{multiplier(x) * Y_rate:.1f}% with the multiplier")
```

```python
# kind: model
# Your turn: try it here

```

## Microfoundations: consumption and fiscal policy

### Fig. 5: The life-cycle model of consumption

```python
# kind: model
def income_profile(age, y_low=1.0, y_high=7.5, retire=65):
    """Stylized income at each age (Fig. 5).

    Low until age 20, rising to a peak at age 50, flat until five years before
    retirement, and back to the low level at the retirement age.

    Arguments
        age    : one age, or an array of ages, in years
        y_low  : income when young and old
        y_high : peak income, from age 50
        retire : the retirement age
    Returns
        income at each age
    """
    # the corners of the profile: income at these ages
    ages = [0, 20, 50, retire - 5, retire, 200]
    incomes = [y_low, y_low, y_high, y_high, y_low, y_low]
    # `np.interp(age, ages, incomes)` draws straight lines between the points
    # (ages, incomes) and reads off the income at every `age`
    return np.interp(age, ages, incomes)


def lifetime_consumption(y_low=1.0, y_high=7.5, retire=65, T=80):
    """Life-cycle model: constant consumption equal to average income.

    Equation (6) with R = 0: lifetime consumption equals lifetime income, so the
    smooth consumption level is average income over a life of T years.

    Arguments
        y_low, y_high, retire : the income profile (income_profile)
        T                     : the length of life, in years
    Returns
        c      : consumption, the same every year
        saving : saving (+) or dissaving (-) in each year of life (an array)
    """
    # `np.arange(0, T) + 0.5` is 0.5, 1.5, ...: the middle of each year of life
    age = np.arange(0, T) + 0.5
    income = income_profile(age, y_low, y_high, retire)
    # `.mean()` is average income per year. A function can return two results at
    # once, separated by a comma: consumption, and saving each year
    return income.mean(), income - income.mean()
```

```python
# kind: model
# The baseline life: consumption, and the totals saved and dissaved
c, saving = lifetime_consumption()
print(f"Consumption every year: {c:.2f}")
# `saving[saving > 0]` keeps only the years in which saving is positive, and
# `.sum()` adds them up
print(f"Saved over the working years:            {saving[saving > 0].sum():.2f}")
print(f"Borrowed when young + dissaved when old: {-saving[saving < 0].sum():.2f}")
```

```python
# kind: model
def life_cycle_path(y_low, y_high, retire, T):
    """Income, consumption and the saving years over a lifetime (Fig. 5).

    The life-cycle model, equation (6) with R = 0: consumption c is average income
    (lifetime_consumption), and people save at the ages where income is at least c.

    Arguments
        y_low, y_high, retire : the income profile (income_profile)
        T                     : the length of life, in years
    Returns
        ages   : 801 ages from 0 to T, the points at which we draw
        income : income at each of those ages
        c      : consumption, the same every year
        saver  : the ages at which income is at least consumption (the saving years)
    """
    # Step 1: consumption, the same every year
    c, saving = lifetime_consumption(y_low, y_high, retire, T)
    # Step 2: income at 801 ages from 0 to T
    ages = np.linspace(0, T, 801)
    income = income_profile(ages, y_low, y_high, retire)
    # Step 3: `ages[income >= c]` keeps the ages at which income is at least c
    saver = ages[income >= c]
    return ages, income, c, saver
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, the shaded areas and the labels
def add_band(fig, lower, upper, ages, color):
    """Shade the area between two lines.

    Draws the shaded areas of Fig. 5: two invisible lines, and the color between them.

    Arguments
        fig   : the figure to draw on
        lower : the lower line, one value per age
        upper : the upper line, one value per age
        ages  : the ages, across
        color : the fill color
    """
    # Step 1: the lower line, invisible (width 0)
    fig.add_trace(
        go.Scatter(
            x=ages,
            y=lower,
            mode="lines",
            line=dict(width=0),
            showlegend=False,
            hoverinfo="skip",
        )
    )
    # Step 2: the upper line, also invisible. `fill="tonexty"` colors the area
    # between this line and the line drawn just before it
    fig.add_trace(
        go.Scatter(
            x=ages,
            y=upper,
            mode="lines",
            line=dict(width=0),
            showlegend=False,
            hoverinfo="skip",
            fill="tonexty",
            fillcolor=color,
        )
    )


def label_life_cycle(fig, c, y_low, y_high, retire, T):
    """Write the names of the two curves and of the three phases of life.

    Draws the labels of Fig. 5.

    Arguments
        fig                   : the figure to draw on
        c                     : consumption, the same every year
        y_low, y_high, retire : the income profile (income_profile)
        T                     : the length of life, in years
    """
    # Step 1: the curve names at the right end: consumption above, income below
    names = [(c, "Consumption", "bottom", TEAL), (y_low, "Income", "top", BLUE)]
    for y, text, side, color in names:
        fig.add_annotation(
            x=T,
            y=y,
            text=text,
            xanchor="right",
            yanchor=side,
            showarrow=False,
            font=dict(size=15, color=color),
        )
    # Step 2: the three phases, in the middle of each shaded area
    phases = [
        (10, (y_low + c) / 2, "Borrowing or<br>help from family"),
        ((50 + retire - 5) / 2, (c + y_high) / 2, "Saving"),
        ((retire + T) / 2, (y_low + c) / 2, "Dissaving<br>(using savings)"),
    ]
    for x, y, text in phases:
        fig.add_annotation(x=x, y=y, text=text, showarrow=False, font=dict(size=13))
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, the life-cycle model
def life_cycle(y_low=1.0, y_high=7.5, retire=65, T=80):
    """Income over a lifetime and the smooth consumption of the life-cycle model.

    Draws Fig. 5 (adapted from Fig. 11.5 in Jones): green for saving, blue for
    borrowing and dissaving.

    Arguments
        y_low  : income when young and old
        y_high : peak income, from age 50
        retire : the retirement age
        T      : the length of life, in years
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (life_cycle_path)
    ages, income, c, saver = life_cycle_path(y_low, y_high, retire, T)
    # `np.full(801, c)` is 801 copies of the number c: the flat consumption line
    flat = np.full(801, c)

    # Step 2: the shaded areas. `np.minimum(income, c)` takes the smaller of the two
    # at every age, so the blue band covers only the ages where income is below
    # consumption; `np.maximum` takes the larger, for the green band
    fig = go.Figure()
    add_band(fig, np.minimum(income, c), flat, ages, "rgba(90,160,216,0.35)")
    add_band(fig, flat, np.maximum(income, c), ages, "rgba(127,178,58,0.35)")

    # Step 3: income (solid) and consumption (dashed), then the labels
    fig.add_trace(
        go.Scatter(
            x=ages,
            y=income,
            name="Income",
            showlegend=False,
            line=dict(color=BLUE, width=4),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=ages,
            y=flat,
            name="Consumption",
            showlegend=False,
            line=dict(color=TEAL, width=4, dash="dash"),
        )
    )
    label_life_cycle(fig, c, y_low, y_high, retire, T)

    # Step 4: the title reports consumption and the saving years
    title = (
        f"Consumption = average income = {c:.2f} a year; "
        f"saving from age {saver.min():.0f} to {saver.max():.0f}"
    )
    fig.update_layout(
        title=title,
        xaxis=dict(
            title="Age in years",
            range=[0, 96],
            tickvals=list(range(10, 100, 10)),
        ),
        yaxis=dict(
            title="Income and consumption",
            range=[0, 10.5],
            tickvals=[2, 4, 6, 8, 10],
        ),
    )
    return fig
```

```python
# kind: widget
# Fig. 5 with sliders. `IntSlider` is a slider for whole numbers (years)
interact(
    life_cycle,
    y_low=FloatSlider(value=1.0, min=0.5, max=2.0, step=0.5,
                      description="income when young and old", style=WIDE),
    y_high=FloatSlider(value=7.5, min=5.0, max=10.0, step=0.5,
                       description="peak income (age 50)", style=WIDE),
    retire=IntSlider(value=65, min=55, max=75, step=1,
                     description="retirement age", style=WIDE),
    T=IntSlider(value=80, min=76, max=95, step=1,
                description="length of life T (years)", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 5 with a precomputed slider for the length of life
# one picture of Fig. 5 per value of T
slider_figure(
    life_cycle,
    "T",
    [76, 80, 85, 90, 95],     # the values of T
    start=80,
    label="length of life T (years)",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 6: Unemployment forecasts from the Congressional Budget Office

```python
# kind: model
# Load the data of Fig. 6. `pd.read_csv` reads a data file into a DataFrame, a
# table with named columns; `parse_dates=["date"]` turns text such as
# "2009-10-01" into real dates. `.head(12)` shows the first twelve rows
data = pd.read_csv(DATA_URL + "fig11-6.csv", parse_dates=["date"])
data.head(12)
```

```python
# kind: model
# The months with no unemployment rate. `.isna()` is true where a value is
# missing, and `data[...]` keeps the rows where the condition is true
data[data.unemployment_rate.isna()]
```

```python
# kind: model
# The forecast rows, with readable names for the legend. `dropna(subset=[...])`
# drops the rows where that column is missing (all but the October rows), and
# `rename(columns={...})` gives columns new names
forecast = data.dropna(subset=["cbo_no_stimulus"]).rename(
    columns={
        "cbo_no_stimulus": "No stimulus package",
        "cbo_low": "Low estimate",
        "cbo_high": "High estimate",
    }
)
forecast
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, the two windows and the actual rate
# the three forecast columns, one dashed line each
NAMES = ["No stimulus package", "Low estimate", "High estimate"]
# Bolivia's counterpart to the actual rate: INE's monthly unemployment rate
# (the CBO forecasts only the U.S.)
bolivia = pd.read_csv(DATA_URL + "bolivia.csv", parse_dates=["date"])
bolivia = bolivia[bolivia.series == "unemployment_m"]
# the two windows: (date range, unemployment range, ticks of the vertical axis)
VIEWS = {
    "2009–2016, as in the textbook": (
        ["2008-12-01", "2016-12-31"],
        [3.5, 10.5],
        [4, 5, 6, 7, 8, 9, 10],
    ),
    "2009–2026, all the data": (
        ["2008-12-01", "2026-12-31"],
        [2.5, 15.5],
        [3, 6, 9, 12, 15],
    ),
}


def add_actual_rate(fig):
    """Add the monthly unemployment rate and the CBO's long-run rate.

    Draws part of Fig. 6: the data as open circles, and a dotted line at 4.8 percent.

    Arguments
        fig : the figure to draw on
    """
    # Step 1: the actual monthly rate, open circles
    fig.add_trace(
        go.Scatter(
            x=data.date,
            y=data.unemployment_rate,
            name="Actual unemployment rate, monthly (BLS)",
            mode="markers",
            marker=dict(symbol="circle-open", color="black", size=6),
        )
    )
    # Step 2: the CBO's long-run rate, a dotted line from 2009 to 2019
    fig.add_trace(
        go.Scatter(
            x=["2009-10-01", "2019-10-01"],
            y=[4.8, 4.8],
            name="CBO long-run rate, 4.8%",
            mode="lines",
            line=dict(color="black", width=1, dash="dot"),
        )
    )
    # Step 3: Bolivia's monthly rate (INE, from October 2015), hidden until
    # you click it in the legend
    fig.add_trace(
        go.Scatter(
            x=bolivia.date,
            y=bolivia.value,
            name="Bolivia, unemployment, monthly (INE)",
            mode="lines",
            line=dict(color="#c8102e", width=1.5),
        )
    )
    hide_bolivia(fig)
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, the CBO forecasts and the actual rate
def cbo_chart(view="2009–2016, as in the textbook"):
    """The CBO's February 2009 forecasts and the actual monthly unemployment rate.

    Draws Fig. 6 (inspired by Fig. 11.6 in Jones), in one of the two windows of VIEWS.

    Arguments
        view : the window, a key of VIEWS
    Returns
        a Plotly figure
    """
    # Step 1: the date range, unemployment range and ticks of the window
    x_range, y_range, ticks = VIEWS[view]

    # Step 2: the three forecasts. `px.line` with a list `y=[...]` draws one line
    # per column
    fig = px.line(
        forecast,
        x="date",
        y=NAMES,
        markers=True,
        color_discrete_sequence=[BLUE, TEAL, GREEN],
        labels={
            "date": "Year",
            "value": "Unemployment rate (percent)",
            "variable": "Series",
        },
        title=(
            "Actual unemployment stayed above even the no-stimulus forecast "
            "through 2015"
        ),
    )
    fig.update_traces(line_dash="dash", line_width=3)     # forecasts are dashed

    # Step 3: the actual rate and the long-run rate (add_actual_rate)
    add_actual_rate(fig)
    # the Covid-19 peak, labeled only in the full window
    fig.add_annotation(
        x="2020-04-01",
        y=14.8,
        text="April 2020: 14.8%",
        showarrow=True,
        arrowhead=2,
        ax=-90,
        ay=0,
        visible=(view != "2009–2016, as in the textbook"),
    )

    # Step 4: the window; a tick every 2 years from 2010, the legend below
    fig.update_layout(
        xaxis=dict(range=x_range, dtick="M24", tick0="2010-01-01"),
        yaxis=dict(range=y_range, tickvals=ticks),
        height=540,
        legend=dict(orientation="h", y=-0.18, yanchor="top"),
    )
    return fig
```

```python
# kind: widget
# Fig. 6 with buttons. `ToggleButtons` shows one button per option, and cbo_chart
# receives the text of the chosen button
interact(
    cbo_chart,
    view=ToggleButtons(options=list(VIEWS), value="2009–2016, as in the textbook",
                       description="window"),
);
```

```python
# kind: website
# @title Website version: Fig. 6 with buttons for the textbook's window and all the data
# the textbook's window, then two buttons that switch the axes ("relayout") and
# show or hide the April 2020 label, annotations[0]
fig = cbo_chart()
book, full = VIEWS["2009–2016, as in the textbook"], VIEWS["2009–2026, all the data"]
fig.update_layout(
    margin=dict(t=120),        # room for the buttons between the title and the plot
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
                    label="2009–2016, as in the textbook",
                    method="relayout",
                    args=[{
                        "xaxis.range": book[0],
                        "yaxis.range": book[1],
                        "yaxis.tickvals": book[2],
                        "annotations[0].visible": False,
                    }],
                ),
                dict(
                    label="2009–2026, all the data",
                    method="relayout",
                    args=[{
                        "xaxis.range": full[0],
                        "yaxis.range": full[1],
                        "yaxis.tickvals": full[2],
                        "annotations[0].visible": True,
                    }],
                ),
            ],
        )
    ],
)
fig
```

```python
# kind: model
# Step 1: the monthly rate, labeled by date. `.set_index("date")` labels the rows
# by date, so `u.loc["2009"]` keeps the months of 2009
u = data.set_index("date").unemployment_rate
print(f"Average unemployment rate in 2009: {u.loc['2009'].mean():.2f}%")
# the first forecast row is the fourth quarter of 2009
print(f"CBO forecast for 2009 with no stimulus: "
      f"{forecast['No stimulus package'].iloc[0]:.1f}%")
# `.idxmax()` gives the date of the highest value
print(f"Highest rate 2009-2012: {u.loc['2009':'2012'].max():.1f}% "
      f"in {u.loc['2009':'2012'].idxmax():%B %Y}")
# `u[u <= 4.8]` keeps the months at or below the CBO's long-run rate
print(f"First month at or below 4.8%: {u[u <= 4.8].index[0]:%B %Y}")
# Step 2: fourth-quarter averages, October to December. `groupby(...)` puts the
# months of each year in one group, and `.mean()` averages each group (missing
# values are skipped, so each CBO column keeps its one October value)
fourth = data[data.date.dt.month >= 10]
q4 = fourth.groupby(fourth.date.dt.year)[
    ["unemployment_rate", "cbo_no_stimulus", "cbo_low", "cbo_high"]
].mean()
# Step 3: how far the actual rate was above the no-stimulus forecast
q4["actual minus no stimulus"] = q4.unemployment_rate - q4.cbo_no_stimulus
q4.loc[2009:2019].round(2)
```

```python
# kind: model
# Your turn: try it here

```

## Worked exercise: three shocks to the IS curve

### Fig. 7: A reduction in the real interest rate

```python
# kind: widget
# Fig. 7 with sliders: the new interest rate R' starts at 4 percent, below r-bar
interact(
    is_experiment,
    R_new=FloatSlider(value=4.0, min=2.0, max=8.0, step=0.5,
                      description="new interest rate R′ (%)", style=WIDE),
    a_new=FloatSlider(value=0.0, min=-4.0, max=4.0, step=0.5,
                      description="new demand shock ā′", style=WIDE),
    r_new=FloatSlider(value=5.0, min=3.0, max=7.0, step=0.25,
                      description="new marginal product r̄′ (%)", style=WIDE),
    b=FloatSlider(value=2.0, min=1.0, max=3.0, step=0.25,
                  description="sensitivity of investment b̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 7 with a precomputed slider for the new interest rate
# one picture of Fig. 7 per value of R'
slider_figure(
    is_experiment,
    "R_new",
    [2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0],     # the values of R'
    start=4.0,
    label="new interest rate R′ (%)",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 8: Pessimistic consumers

```python
# kind: model
# Pessimistic consumers: the consumption share falls from 65 to 63 percent
a_pessimistic = demand_shock(a_c=63.0)
# the new demand shock a-bar, and output at R = r-bar (equation 3)
print(f"a = {a_pessimistic:.1f}:  at R = r_bar, "
      f"Y~ = {is_curve(R_BAR, a=a_pessimistic):.1f}%")
```

```python
# kind: widget
# Fig. 8 with sliders: the new demand shock a' starts at -2, the textbook's fall
# in the consumption share
interact(
    is_experiment,
    R_new=FloatSlider(value=5.0, min=2.0, max=8.0, step=0.5,
                      description="new interest rate R′ (%)", style=WIDE),
    a_new=FloatSlider(value=-2.0, min=-4.0, max=4.0, step=0.5,
                      description="new demand shock ā′", style=WIDE),
    r_new=FloatSlider(value=5.0, min=3.0, max=7.0, step=0.25,
                      description="new marginal product r̄′ (%)", style=WIDE),
    b=FloatSlider(value=2.0, min=1.0, max=3.0, step=0.25,
                  description="sensitivity of investment b̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 8 with a precomputed slider for the new demand shock
# one picture of Fig. 8 per value of a'
slider_figure(
    is_experiment,
    "a_new",
    [-4.0, -3.0, -2.0, -1.0, 0.0],     # the values of a'
    start=-2.0,
    label="new demand shock ā′",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 9: Improvements in information technology

```python
# kind: widget
# Fig. 9 with sliders: the new marginal product r-bar' starts at 6 percent
interact(
    is_experiment,
    R_new=FloatSlider(value=5.0, min=2.0, max=8.0, step=0.5,
                      description="new interest rate R′ (%)", style=WIDE),
    a_new=FloatSlider(value=0.0, min=-4.0, max=4.0, step=0.5,
                      description="new demand shock ā′", style=WIDE),
    r_new=FloatSlider(value=6.0, min=3.0, max=7.0, step=0.25,
                      description="new marginal product r̄′ (%)", style=WIDE),
    b=FloatSlider(value=2.0, min=1.0, max=3.0, step=0.25,
                  description="sensitivity of investment b̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 9 with a precomputed slider for the new marginal product
# one picture of Fig. 9 per value of r-bar'
slider_figure(
    is_experiment,
    "r_new",
    [5.0, 5.5, 6.0, 6.5, 7.0],     # the values of r-bar'
    start=6.0,
    label="new marginal product r̄′ (%)",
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
unemp = pd.read_csv(DATA_URL + "fig11-6.csv", parse_dates=["date"]).set_index("date").unemployment_rate
for start, end in [("2009-01", "2012-12"), ("2020-01", "2020-12")]:
    peak = unemp.loc[start:end].idxmax()                 # the month with the highest rate
    after = unemp.loc[peak:]
    back = after[after <= 4.8].index[0]                  # the first month at or below 4.8 percent
    months = 12 * (back.year - peak.year) + (back.month - peak.month)
    speed = (unemp[peak] - unemp[back]) / months
    print(f"Peak {unemp[peak]:.1f}% in {peak:%B %Y}; at or below 4.8% from {back:%B %Y} ({unemp[back]:.1f}%)")
    print(f"   {months} months, an average fall of {speed:.2f} points per month")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
cbo = pd.read_csv(DATA_URL + "fig11-6.csv", parse_dates=["date"])
fourth_q = cbo[cbo.date.dt.month >= 10]                            # October, November and December
u_q4 = fourth_q.groupby(fourth_q.date.dt.year)[["unemployment_rate", "cbo_no_stimulus", "cbo_high"]].mean()
gaps = -2 * (u_q4 - 4.8)                                           # Okun's law with u_bar = 4.8 percent
gaps.columns = ["actual", "no stimulus", "high estimate"]
gaps["stimulus effect (high)"] = gaps["high estimate"] - gaps["no stimulus"]
gaps["actual minus high"] = gaps["actual"] - gaps["high estimate"]
gaps["actual minus no stimulus"] = gaps["actual"] - gaps["no stimulus"]
gaps.loc[2009:2015].round(2) + 0.0                                 # + 0.0 shows -0.0 as 0.0
```

```python
# kind: model
timing = gaps.loc[2009:2015]
print("Largest stimulus effect (high estimate):", timing["stimulus effect (high)"].idxmax())
print("Most negative actual minus no stimulus:", timing["actual minus no stimulus"].idxmin())
print(f"Correlation of the two: {timing['stimulus effect (high)'].corr(timing['actual minus no stimulus']):.2f}")
print(f"Correlation with actual minus high: {timing['stimulus effect (high)'].corr(timing['actual minus high']):.2f}")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
spending = pd.read_csv(DATA_URL + "spending_quarterly.csv", parse_dates=["date"]).set_index("date")
growth = (100 * (spending / spending.shift(4) - 1)).dropna()       # percent change from a year earlier
volatility = growth.std()
for name in ["gdp", "consumption", "investment"]:
    ratio = volatility[name] / volatility["gdp"]
    print(f"{name:12} standard deviation {volatility[name]:5.2f} points, {ratio:.2f} times GDP's")
```

```python
# kind: model
slump = growth[growth.gdp < 0]                                     # GDP lower than a year earlier
print(f"{len(slump)} quarters: consumption fell by more than GDP in {(slump.consumption < slump.gdp).sum()}, "
      f"investment in {(slump.investment < slump.gdp).sum()}")
print(slump[slump.consumption < slump.gdp].round(1))
calm = growth[(growth.index.year < 2020) | (growth.index.year > 2021)]
print((calm.std() / calm.std()["gdp"]).round(2))
```

### Modeling problems

```python
# kind: widget
interact(life_cycle,
         y_low=fixed(1.0), y_high=fixed(7.5),
         retire=IntSlider(value=65, min=60, max=75, step=1, description="retirement age", style=WIDE),
         T=IntSlider(value=80, min=80, max=95, step=1, description="length of life T (years)", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
baseline = lifetime_consumption()[0]                     # T = 80, retirement at 65
for retire in [65, 66, 67, 68]:
    c_new = lifetime_consumption(retire=retire, T=88)[0]
    print(f"T = 88, retire at {retire}: consumption {c_new:.2f}   (baseline {baseline:.2f})")
```

```python
# kind: widget
interact(is_experiment,
         R_new=FloatSlider(value=5.0, min=5.0, max=8.0, step=0.25, description="new interest rate R′ (%)", style=WIDE),
         a_new=fixed(3.0), r_new=fixed(5.0),
         b=FloatSlider(value=2.0, min=1.0, max=3.0, step=0.25, description="sensitivity of investment b̄", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for R_new in [6.0, 6.25, 6.5]:
    total = 0.0
    for b in [1.0, 2.0, 3.0]:
        gap = is_curve(R_new, a=3.0, b=b)                # equation (3) with r_bar = 5
        total = total + gap ** 2
    print(f"R' = {R_new:.2f}%: average squared output gap = {total / 3:.3f}")
```

```python
# kind: widget
interact(is_experiment,
         R_new=FloatSlider(value=5.0, min=4.5, max=6.5, step=0.25, description="new interest rate R′ (%)", style=WIDE),
         a_new=fixed(0.0),
         r_new=FloatSlider(value=5.75, min=4.5, max=6.5, step=0.25, description="new marginal product r̄′ (%)", style=WIDE),
         b=FloatSlider(value=2.0, min=1.0, max=3.0, step=0.25, description="sensitivity of investment b̄", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for b in [1.0, 2.0, 3.0]:
    hold = is_curve(5.0, b=b, r_bar=5.75)                # the central bank keeps R at 5 percent
    late = is_curve(5.25, b=b, r_bar=5.75)               # it sees only part of the rise in r_bar
    right = is_curve(5.75, b=b, r_bar=5.75)              # it follows r_bar one for one
    print(f"b = {b:.0f}: R = 5.00 -> Y~ = {hold:+.2f}%,  R = 5.25 -> {late:+.2f}%,  R = 5.75 -> {right:+.2f}%")
```

```python
# kind: widget
def is_with_multiplier(R_new=5.0, a=-2.0, x=0.33):
    """Equation (5) on the diagram of Fig. 3: the demand shock and the slope are both divided by 1 - x."""
    return is_experiment(R_new, a / (1 - x), R_BAR, B_BAR / (1 - x))


interact(is_with_multiplier,
         R_new=FloatSlider(value=5.0, min=3.5, max=5.5, step=0.5, description="real interest rate R′ (%)", style=WIDE),
         a=FloatSlider(value=-2.0, min=-2.5, max=0.0, step=0.5, description="demand shock ā", style=WIDE),
         x=FloatSlider(value=0.33, min=0.0, max=0.5, step=0.01, description="consumption response x̄", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for name, s in [("EU", 0.48), ("U.S.", 0.34)]:
    x_bar = 0.5 * (1 - s)                                # consumption response to short-run output
    at_5 = multiplier(x_bar) * is_curve(5.0, a=-2.0)     # equation (5) at R = r_bar
    at_4 = multiplier(x_bar) * is_curve(4.0, a=-2.0)     # equation (5) after a cut to 4 percent
    print(f"{name}: x = {x_bar:.2f}, multiplier {multiplier(x_bar):.2f}, Y~ = {at_5:.2f}% at R = 5, {at_4:.2f}% at R = 4")
```
