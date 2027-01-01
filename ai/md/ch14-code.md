# Code: 14. Financial Crises and the Short-Run Model

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch14-financial-crises-and-the-short-run-model.html

## Learning goals

## Model overview

### The IS/MP model with a financial friction

### The new AD curve: a financial friction in the AS/AD model

### Deflation and the zero lower bound

### Balance sheets, leverage and the policy responses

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
# sliders, buttons and country lists for the interactive figures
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
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch14/"
```

```python
# kind: folded
# @title Helper for the website versions (run this cell; you do not need to read it)
def slider_figure(make_figure, name, values, start, label=None):
    """Join precomputed versions of a figure with one slider (the website cannot run Python).

    Arguments
        make_figure : the function that draws the figure, e.g. one of the IS/MP diagrams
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
# @title Helper for Bolivia's lines (run this cell; you do not need to read it)
def hide_bolivia(fig):
    """Tag Bolivia's lines (meta="BOL") and hide them until clicked in the legend."""
    for trace in fig.data:
        if (trace.name or "").startswith("Bolivia"):
            trace.meta = "BOL"
            trace.visible = "legendonly"
    return fig


def hide_bolivia_in_slider(fig):
    """Keep Bolivia's lines of a slider figure in the legend, in every step."""
    # Step 1: which traces are Bolivia's
    bolivia = [(t.name or "").startswith("Bolivia") for t in fig.data]
    # Step 2: at the start, the shown step's Bolivia lines wait in the legend
    for trace, is_bolivia in zip(fig.data, bolivia):
        if is_bolivia:
            trace.meta = "BOL"
            if trace.visible:
                trace.visible = "legendonly"
    # Step 3: the same in every step of the slider
    for step in fig.layout.sliders[0].steps:
        visible = step.args[0]["visible"]
        new = ["legendonly" if v and b else v for v, b in zip(visible, bolivia)]
        step.args = [{"visible": new}, step.args[1]]
    return fig


def keep_bolivia_in_legend(fig):
    """After legend_menu: Bolivia's line stays in the legend under every menu entry."""
    # Step 1: which traces are Bolivia's; at the start they wait in the legend
    bolivia = [(t.name or "").startswith("Bolivia") for t in fig.data]
    hide_bolivia(fig)
    # Step 2: an entry that would hide Bolivia puts it in the legend instead
    for button in fig.layout.updatemenus[0].buttons:
        visible = button.args[0]["visible"]
        new = []
        for v, b in zip(visible, bolivia):
            new.append("legendonly" if b and v is False else v)
        button.args = [{"visible": new}]
    return fig


def name_bolivia(fig, names):
    """Give the lines of a Bolivia-only chart Bolivian names and tag them (meta="BOL").

    Arguments
        fig   : a figure that draws only Bolivia
        names : {old name: new name}; each new name starts with "Bolivia"
    Returns
        the same figure
    """
    for trace in fig.data:
        new = names[trace.name]
        # the hover box repeats the name: change it there too
        trace.hovertemplate = trace.hovertemplate.replace(trace.name, new)
        trace.name = new
        trace.meta = "BOL"
    return fig
```

```python
# kind: folded
# @title Helper for Bolivia's legend (run this cell; you do not need to read it)
def bolivia_legend(fig, x, y):
    """Put Bolivia's legend entries in a second legend, inside the plot at (x, y).

    The chart's own legend stays as it was; Bolivia's entries sit in an empty
    part of the plot, on a transparent background.

    Arguments
        fig : a figure with Bolivia's lines
        x   : the left edge of the legend, as a share of the plot's width
        y   : the bottom edge of the legend, as a share of the plot's height
    Returns
        the same figure
    """
    # Step 1: Bolivia's lines go to the second legend
    for trace in fig.data:
        if (trace.name or "").startswith("Bolivia"):
            trace.legend = "legend2"
    # Step 2: place it, with no background
    fig.update_layout(
        legend2=dict(
            x=x,
            y=y,
            xanchor="left",
            yanchor="bottom",
            bgcolor="rgba(0,0,0,0)",
        )
    )
    return fig
```

### The model as functions

```python
# kind: model
# Islandia's baseline. Names in capital letters, such as `R_BAR`, are constants:
# we set them once and never change them.
# Step 1: the IS curve: marginal product of capital r-bar = 2%,
# interest sensitivity b = 1
R_BAR, B_BAR = 2.0, 1.0
# the policy rule and the AS curve: inflation target 2%, policy response m = 1,
# Phillips slope nu = 0.5
PI_BAR, M_BAR, NU = 2.0, 1.0, 0.5
# 2008: the housing bust a' = -2 and a risk premium f = 4 points
A_HOUSING, F_CRISIS = -2.0, 4.0
# 1929: the Fed's hike of 3 points and the crash a' = -3
HIKE, A_CRASH = 3.0, -3.0


# Step 2: the IS/MP block, one function per equation.
# `def` creates a function. Its inputs are the arguments in parentheses.
# `a=0.0` gives a a default value, used whenever we do not pass one.
# The text in triple quotes describes the function.
def is_output(R, a=0.0):
    """Short-run output on the IS curve, in percent.

    The IS curve:  Y~ = a - b (R - r-bar). With R = R_ff + f from equation (1),
    this is equation (2).

    Arguments
        R : the real interest rate that firms and households pay, in percent
        a : the demand shock, a-bar (0 unless we pass another value)
    Returns
        short-run output, Y~, in percent
    """
    # `return` gives back the result
    return a - B_BAR * (R - R_BAR)


def is_rate(Y, a=0.0):
    """The IS curve solved for the real interest rate (used to draw the curve).

    Equation (2) solved for R:  R = r-bar + (a - Y~) / b

    Arguments
        Y : short-run output, Y~, in percent
        a : the demand shock, a-bar
    Returns
        the real interest rate R, in percent
    """
    # the same line as is_output, read from Y~ to R
    return R_BAR + (a - Y) / B_BAR


def borrowing_rate(R_ff, f=0.0):
    """The rate at which firms and households borrow.

    Equation (1):  R = R_ff + f

    Arguments
        R_ff : the (real) fed funds rate, in percent
        f    : the risk premium, f-bar, in percentage points
    Returns
        the borrowing rate R, in percent
    """
    # the banks add the premium on top of the central bank's rate
    return R_ff + f


def real_rate(i, pi):
    """The real interest rate, from the Fisher equation.

    Equation (8):  R = i - pi

    Arguments
        i  : the nominal interest rate, in percent
        pi : inflation, in percent
    Returns
        the real interest rate R, in percent
    """
    # the nominal rate minus what inflation takes away
    return i - pi
```

```python
# kind: model
def ad_output(pi, a=0.0, f=0.0, m=M_BAR):
    """Short-run output on the new AD curve.

    Equation (4):  Y~ = (a - b f) - b m (pi - pi-bar)

    Arguments
        pi : inflation, in percent
        a  : the demand shock, a-bar
        f  : the risk premium, f-bar
        m  : how hard the central bank reacts to inflation, m-bar
    Returns
        short-run output, Y~, in percent
    """
    # the friction enters exactly like a fall in demand, a - b f
    return a - B_BAR * f - B_BAR * m * (pi - PI_BAR)


def as_inflation(Y, pi_prev=PI_BAR):
    """Inflation on the AS curve (the Phillips curve).

    The AS curve, the second half of equation (5):  pi = pi_prev + nu Y~

    Arguments
        Y       : short-run output, Y~, in percent
        pi_prev : last period's inflation, in percent
    Returns
        this period's inflation, pi, in percent
    """
    # a boom (Y~ > 0) pushes inflation above last year's
    return pi_prev + NU * Y


def solve_asad(pi_prev, a=0.0, f=0.0, m=M_BAR):
    """This period's output and inflation, where the AD and AS curves cross.

    Equation (5):  Y~ = (a - b f - b m (pi_prev - pi-bar)) / (1 + b m nu),
                   pi = pi_prev + nu Y~

    Arguments
        pi_prev : last period's inflation, in percent
        a       : the demand shock, a-bar
        f       : the risk premium, f-bar
        m       : how hard the central bank reacts to inflation, m-bar
    Returns
        two numbers: short-run output Y~ and inflation pi, both in percent
    """
    # Step 1: output from the first half of equation (5)
    Y = (a - B_BAR * f - B_BAR * m * (pi_prev - PI_BAR)) / (1 + B_BAR * m * NU)
    # Step 2: inflation from the AS curve; a comma returns both numbers at once
    return Y, as_inflation(Y, pi_prev)
```

```python
# kind: model
def zlb_best_output(pi, a=0.0, f=0.0):
    """The highest output the central bank can reach with its nominal rate at zero.

    Equation (10):  Y~max = a - b f + b (r-bar + pi)

    Arguments
        pi : inflation, in percent
        a  : the demand shock, a-bar
        f  : the risk premium, f-bar
    Returns
        the best reachable short-run output, Y~max, in percent
    """
    # with i = 0 the real rate is -pi, so deflation (pi < 0) lowers the ceiling
    return a - B_BAR * f + B_BAR * (R_BAR + pi)


def net_worth_change(asset_fall, capital_ratio):
    """The percent change in a bank's net worth when its assets lose value.

    Equation (12):  change in net worth / net worth = -x / kappa

    Arguments
        asset_fall    : the fall in the value of the assets, x, in percent
        capital_ratio : net worth over assets, kappa (e.g. 0.07)
    Returns
        the change in net worth, in percent
    """
    # leverage magnifies the loss: a 7% capital ratio turns 1% into about 14%
    return -asset_fall / capital_ratio


def price_earnings(R, g):
    """The price-earnings ratio of a share.

    Equation (13):  P/E = 1 / (R - g)

    Arguments
        R : the interest rate used to discount profits, in percent
        g : the growth rate of profits, in percent
    Returns
        the price-earnings ratio, P/E
    """
    # divide by 100 to turn the percentages into shares
    return 1 / ((R - g) / 100)
```

### Checking the key results

```python
# kind: model
# Step 1: the cut that offsets the housing bust, and what firms pay once the crisis hits
R_ff = R_BAR + A_HOUSING / B_BAR
R = borrowing_rate(R_ff, F_CRISIS)

# Step 2: output at the three stages of Fig. 2. An f-string, f"... {value:.1f}",
# puts a value into the text; ":.1f" means "one decimal".
print(f"Housing bust, Fed does nothing (B):  Y~ = {is_output(R_BAR, A_HOUSING):.1f}%")
print(f"Fed cuts R_ff to {R_ff:.1f}% (C):          Y~ = {is_output(R_ff, A_HOUSING):.1f}%")
print(f"Risk premium f = 4, so R = {R:.1f}% (D):  Y~ = {is_output(R, A_HOUSING):.1f}%")
# equation (3): the fed funds rate that brings Y~ back to 0
print(f"Rate that restores Y~ = 0, eq. (3):  R_ff* = {R_BAR + A_HOUSING / B_BAR - F_CRISIS:.1f}%")

# Step 3: the AS/AD version. `Y, pi = solve_asad(...)` unpacks the two results
# of the function into two variables.
Y, pi = solve_asad(PI_BAR, A_HOUSING, F_CRISIS)
print(f"AS/AD, first year of the crisis:     Y~ = {Y:.1f}%, inflation = {pi:.1f}%")
```

```python
# kind: model
# Step 1: the crossing point from equation (5)
Y, pi = solve_asad(PI_BAR, A_HOUSING, F_CRISIS)
print(f"Equation (5): Y~ = {Y:.3f}, pi = {pi:.3f}")
# Step 2: the point must lie on the AD curve (4) and on the AS curve
print(f"AD curve (4) at this pi:  Y~ = {ad_output(pi, A_HOUSING, F_CRISIS):.3f}")
print(f"AS curve at this Y~:      pi = {as_inflation(Y):.3f}")
# Step 3: no premium, but a demand shock lower by b f: the same AD output
same = ad_output(pi, a=A_HOUSING - B_BAR * F_CRISIS, f=0.0)
print(f"AD with f = 4: {ad_output(pi, A_HOUSING, F_CRISIS):.3f};  "
      f"AD with f = 0 and a lowered by b f: {same:.3f}")
```

```python
# kind: model
# Step 1: long-run inflation, equation (6), and the factor of equation (7)
pi_C = PI_BAR + (A_HOUSING - B_BAR * F_CRISIS) / (B_BAR * M_BAR)     # equation (6)
factor = 1 / (1 + B_BAR * M_BAR * NU)
print(f"Long-run inflation, equation (6): pi_C = {pi_C:.2f}%")

# Step 2: solve year by year. `range(1, 9)` counts 1, 2, ..., 8, so the `for` loop
# runs its indented lines 8 times. `**` means "to the power of", and `{Y:6.2f}`
# shows two decimals in a space six characters wide, so that the columns line up.
pi_prev = PI_BAR                                  # inflation before the crisis
for t in range(1, 9):
    Y, pi = solve_asad(pi_prev, A_HOUSING, F_CRISIS)
    closed = pi_C + factor ** t * (PI_BAR - pi_C)                      # equation (7)
    print(f"Year {t}: Y~ = {Y:6.2f}%   pi = {pi:6.3f}% (year by year)   {closed:6.3f}% (equation 7)")
    # `pi_prev = pi` hands this year's inflation on to the next year
    pi_prev = pi
```

```python
# kind: model
# Step 1: the first year with the baseline premium and with one point more
Y0, pi0 = solve_asad(PI_BAR, A_HOUSING, F_CRISIS)
Y1, pi1 = solve_asad(PI_BAR, A_HOUSING, F_CRISIS + 1)
# Step 2: long-run inflation, equation (6), in both cases
pi_C0 = PI_BAR + (A_HOUSING - B_BAR * F_CRISIS) / (B_BAR * M_BAR)
pi_C1 = PI_BAR + (A_HOUSING - B_BAR * (F_CRISIS + 1)) / (B_BAR * M_BAR)
# Step 3: the differences; ":+.3f" shows the sign and three decimals
print(f"One more point of f: first-year output {Y1 - Y0:+.3f}, first-year inflation {pi1 - pi0:+.3f}")
print(f"                     long-run inflation {pi_C1 - pi_C0:+.3f}")
```

```python
# kind: model
# A `for` loop can also run over a few values written in parentheses,
# here three inflation rates
for pi in (2.0, 0.0, -2.0):
    # Step 1: nominal rate zero, then the Fisher equation (8) and the premium (1)
    R_floor = borrowing_rate(real_rate(0.0, pi), F_CRISIS)
    direct = is_output(R_floor, A_HOUSING)
    # Step 2: compare with equation (10), and show the nominal rate rule (9) asks for
    print(f"pi = {pi:+.0f}%: best output {direct:+.1f}% (step by step), "
          f"{zlb_best_output(pi, A_HOUSING, F_CRISIS):+.1f}% (equation 10); "
          f"rule (9) asks for i = {R_BAR + pi + M_BAR * (pi - PI_BAR):+.1f}%")
```

```python
# kind: model
# Step 1: the nominal rate the Fed kept (inflation was about zero)
i_fixed = R_BAR + HIKE
pi_prev = 0.0
# year 1: the crash, point C
Y_prev = is_output(real_rate(i_fixed, pi_prev), A_CRASH)
print(f"Year 1: Y~ = {Y_prev:6.2f}%")

# Step 2: years 2 to 4, each with last year's inflation
for year in range(2, 5):
    # last year's slump lowered inflation ...
    pi_prev = as_inflation(Y_prev, pi_prev)
    # ... which raises this year's real rate
    Y = is_output(real_rate(i_fixed, pi_prev), A_CRASH)
    print(f"Year {year}: Y~ = {Y:6.2f}%   ratio to last year = {Y / Y_prev:.2f}  "
          f"(equation 11: {1 + B_BAR * NU:.2f})")
    Y_prev = Y
```

```python
# kind: model
# Step 1: a bank with a 7% capital ratio; its liabilities stay fixed in dollars
bank_assets, bank_capital = 100.0, 7.0
bank_debts = bank_assets - bank_capital
# the assets lose 3%
new_capital = bank_assets * (1 - 0.03) - bank_debts
print(f"Leverage = {bank_debts / bank_capital:.1f}; net worth {bank_capital:.0f} -> {new_capital:.0f}: "
      f"{100 * (new_capital / bank_capital - 1):.1f}% (balance sheet), "
      f"{net_worth_change(3, 0.07):.1f}% (equation 12)")

# Step 2: profits of 1 next year, growing 2% a year, discounted at 7%.
# `total += ...` is short for `total = total + ...`: it adds one more term each
# time the loop runs.
total = 0.0
for year in range(1, 2001):
    total += 1.02 ** (year - 1) / 1.07 ** year
print(f"P/E: {total:.2f} (sum of 2,000 years), {price_earnings(7, 2):.2f} (equation 13); "
      f"with R = 8%: {price_earnings(8, 2):.2f}, "
      f"a change of {100 * (price_earnings(8, 2) / price_earnings(7, 2) - 1):.0f}%")

# Step 3: forward guidance, equation (14): the long rate averages the short rates
print(f"Forward guidance, equation (14): {(0 + 1 + 2 + 3) / 4:.2f}% -> {(0 + 0 + 0 + 2) / 4:.2f}%")
```

### Drawing and data tools

```python
# kind: folded
# @title Drawing tools: curves and their names
# Step 1: faded colors for the curves before a shock
FADED_TEAL, FADED_BLUE = "rgba(0,128,112,0.35)", "rgba(22,82,140,0.35)"


def axis_names(col):
    """The names Plotly gives the axes of a panel.

    Arguments
        col : the panel, 1 or 2
    Returns
        the names of its axes: "x" and "y" in panel 1, "x2" and "y2" in panel 2
    """
    # Step 2: panel 1 has plain names, the others end in their number
    if col == 1:
        return "x", "y"
    return f"x{col}", f"y{col}"


def add_label(fig, x, y, text, color, col=1):
    """Write a curve's name at (x, y), unless another name already sits close by.

    Arguments
        fig   : the figure to draw on
        x, y  : where the name goes, in axis units
        text  : the curve's name, e.g. "IS"
        color : its color, e.g. TEAL
        col   : the panel to write in
    """
    xref, yref = axis_names(col)
    # Step 3: a `for` loop over fig.layout.annotations looks at every name already
    # written; `abs` is the absolute value, and `return` inside the loop stops the
    # function early, so a name within 0.6 axis units is left out
    for old in fig.layout.annotations:
        if old.xref == xref and old.showarrow is False and abs(old.x - x) < 1.5 and abs(old.y - y) < 0.6:
            return
    # Step 4: no name close by: write this one
    fig.add_annotation(x=x, y=y, xref=xref, yref=yref, text=text, showarrow=False, xanchor="left",
                       yanchor="bottom", font=dict(color=color, size=14))


def add_curve(fig, x, y, label, color, box, dash="solid", col=1):
    """Draw a curve in a panel and write its name at its last point inside the axes.

    Arguments
        fig   : the figure to draw on
        x, y  : the points of the curve (arrays)
        label : the curve's name ("" for none)
        color : its color
        box   : the axes, (x range, y range)
        dash  : "solid" or "dash"
        col   : the panel to draw in
    """
    # Step 1: draw the curve; `row=1, col=col` picks the panel. The arrays x and y
    # usually come from `np.linspace(-7.5, 4.5, 121)`, 121 evenly spaced numbers,
    # put through a model function, which works on a whole array at once
    fig.add_trace(go.Scatter(x=x, y=y, mode="lines", name=label, showlegend=False,
                             line=dict(color=color, width=3, dash=dash)), row=1, col=col)
    # Step 2: which points lie inside the axes? `&` is true where both conditions
    # hold, and the right edge leaves room for the text
    (x0, x1), (y0, y1) = box
    inside = (x >= x0) & (x <= x1 - 1.2) & (y >= y0) & (y <= y1)
    # Step 3: `x[inside]` keeps the values where `inside` is true, and `[-1]`
    # takes the last of them: the name goes after the last point inside
    if inside.any() and label != "":
        add_label(fig, x[inside][-1], y[inside][-1], label, color, col)
```

```python
# kind: folded
# @title Drawing tools: points and arrows
def add_point(fig, x, y, label, box, guides="v", col=1, where="top right"):
    """Mark (x, y) with a dot and a letter, with dashed guides to the axes.

    Arguments
        fig    : the figure to draw on
        x, y   : the point, in axis units
        label  : its letter, e.g. "A"
        box    : the axes, (x range, y range)
        guides : "v" for a guide down to the x-axis, "both" for both axes, "none"
        col    : the panel to draw in
        where  : where the letter sits, e.g. "top right"
    """
    # Step 1: the dashed guides; by default one line, from the point down to the x-axis
    (x0, x1), (y0, y1) = box
    xs, ys = [x, x], [y, y0]
    # "both": from the y-axis across to the point, then down to the x-axis
    if guides == "both":
        xs, ys = [x0, x, x], [y, y, y0]
    # "none": no guides at all
    if guides != "none":
        fig.add_trace(go.Scatter(x=xs, y=ys, mode="lines", showlegend=False, hoverinfo="skip",
                                 line=dict(color="black", width=1, dash="dash")), row=1, col=col)
    # Step 2: the dot and its letter
    fig.add_trace(go.Scatter(x=[x], y=[y], mode="markers+text", text=[label], textposition=where,
                             name=label, showlegend=False, textfont=dict(size=16),
                             marker=dict(color="black", size=10)), row=1, col=col)


def add_arrow(fig, x0, y0, x1, y1, col=1):
    """Draw an arrow from (x0, y0) to (x1, y1) in axis units (none if the points almost coincide).

    Arguments
        fig    : the figure to draw on
        x0, y0 : where the arrow starts
        x1, y1 : where it points
        col    : the panel to draw in
    """
    # draw it only if the two points are visibly apart
    if abs(x1 - x0) + abs(y1 - y0) > 0.15:
        # the arrow's tip (x, y) and tail (ax, ay), both in the panel's axis units
        xref, yref = axis_names(col)
        fig.add_annotation(x=x1, y=y1, ax=x0, ay=y0, xref=xref, yref=yref, axref=xref, ayref=yref, text="",
                           showarrow=True, arrowhead=3, arrowwidth=2, arrowcolor="black")
```

```python
# kind: folded
# @title Drawing tools: the panels and their fixed axes
def model_figure(cols=1, titles=None):
    """An empty figure with one or more panels side by side.

    Arguments
        cols   : the number of panels
        titles : one short title per panel (None for no titles)
    Returns
        the empty Plotly figure
    """
    # `make_subplots(rows=1, cols=2)` creates a figure with two panels side by side,
    # and `add_trace(..., row=1, col=2)` then draws in the second panel
    return make_subplots(rows=1, cols=cols, subplot_titles=titles, horizontal_spacing=0.1)


def model_axes(fig, title, box, y_title, x_ticks, y_ticks, panels=1):
    """Fix the axes of every panel, so that you can see the curves move, and write the title.

    Arguments
        fig              : the figure
        title            : the title, with the readout of the sliders
        box              : the axes, (x range, y range)
        y_title          : the name of the vertical axis
        x_ticks, y_ticks : the tick values of the two axes
        panels           : the number of panels
    """
    # `fig.update_xaxes(..., row=1, col=col)` changes the horizontal axis of one
    # panel only, so the loop sets the axes panel by panel
    for col in range(1, panels + 1):
        fig.update_xaxes(title_text="Output, Ỹ (%)", range=box[0], tickvals=x_ticks, zeroline=False,
                         row=1, col=col)
        fig.update_yaxes(title_text=y_title, range=box[1], tickvals=y_ticks, zeroline=False, row=1, col=col)
    fig.update_layout(title=title)
```

```python
# kind: folded
# @title Data tools: recession shading and peak-to-trough falls
# Step 1: read the recession dates. `pd.read_csv` reads a data file into a
# DataFrame, a table with named columns, and `parse_dates=[...]` turns text
# such as "2007-12-01" into real dates.
recessions = pd.read_csv(DATA_URL + "recessions.csv", parse_dates=["peak", "trough"])


def shade_recessions(fig, start):
    """Shade every NBER recession, from peak to trough, that ends after the date start.

    Used in Figs. 4 and 6.

    Arguments
        fig   : the figure to draw on, with dates on the horizontal axis
        start : a date such as "1990-01-01"; recessions that end earlier are left out
    Returns
        the same figure, with the shading
    """
    # Step 2: `zip(recessions.peak, recessions.trough)` hands over one (peak, trough)
    # pair at a time, and the `if` skips recessions that end before `start`
    for peak, trough in zip(recessions.peak, recessions.trough):
        if trough >= pd.Timestamp(start):
            fig.add_vrect(x0=peak, x1=trough, fillcolor=BLUE, opacity=0.12, line_width=0)
    return fig


def peak_to_trough(data, column, start, end):
    """The peak of a series between two dates, the lowest value after it, and the fall.

    Used in Figs. 7 and 8.

    Arguments
        data       : a data table with a `date` column
        column     : the name of the series, e.g. "cape"
        start, end : the dates between which to look
    Returns
        three things: the peak row, the trough row and the fall in percent
    """
    # Step 3: keep the rows between the two dates; `&` requires both conditions
    window = data[(data.date >= start) & (data.date <= end)]
    # `.idxmax()` gives the row label of the largest value,
    # and `.loc[label]` picks that row
    peak = window.loc[window[column].idxmax()]
    # Step 4: the lowest value after the peak, and the fall from peak to trough
    after = window[window.date >= peak.date]
    trough = after.loc[after[column].idxmin()]
    return peak, trough, 100 * (1 - trough[column] / peak[column])


# Step 5: Bolivia's counterparts to the U.S. charts, one row per series and date,
# and one red for all of Bolivia's lines
bolivia = pd.read_csv(DATA_URL + "bolivia.csv")
BOLIVIA_COLOR = "#c0392b"


def bolivia_series(series):
    """One series of bolivia.csv, with its dates (or years) as the row labels.

    Arguments
        series : the series' name in bolivia.csv, e.g. "interbank_q"
    Returns
        a pandas Series
    """
    rows = bolivia[bolivia.series == series]
    return pd.Series(rows.value.values, index=rows.date.values)


def bolivia_line(values, name, dash="solid", yaxis="y"):
    """A line for a Bolivian series, ready for `fig.add_trace`.

    Arguments
        values : a Series from bolivia_series
        name   : the name in the legend; it starts with "Bolivia"
        dash   : the line style, "solid", "dash" or "dot"
        yaxis  : "y" for the chart's axis, "y2" for a hidden axis of its own
    Returns
        a Plotly line (go.Scatter)
    """
    # dates such as "2008-01-01" become dates; years such as "2009" numbers
    if len(values.index[0]) == 4:
        x = values.index.astype(int)
    else:
        x = pd.to_datetime(values.index)
    return go.Scatter(
        x=x,
        y=values.values,
        name=name,
        yaxis=yaxis,
        line=dict(color=BOLIVIA_COLOR, width=2, dash=dash),
    )


# Step 6: show the last three recessions of the file
recessions.tail(3)
```

```python
# kind: folded
# @title Color tool: a palette of 44 colors
# Step 1: the colors that are too pale on a white page
LIGHT = ["#F7E1A0", "#E2E2E2", "#FBE426", "#16FF32", "#1CFFCE", "#2ED9FF"]
# Step 2: `px.colors.qualitative.Dark24` and `Alphabet` are lists of colors that
# Plotly ships with: 24 dark colors ...
PALETTE = list(px.colors.qualitative.Dark24)
# ... and 20 more; `PALETTE.append(color)` adds a color at the end of the list
for color in px.colors.qualitative.Alphabet:
    if color not in LIGHT:
        PALETTE.append(color)
# Step 3: this blue is close to the U.S. navy: use it last
PALETTE.remove("#2E91E5")
PALETTE.append("#2E91E5")
```

```python
# kind: folded
# @title Color tool: one color for each country
def group_colors(names, groups, fixed=None):
    """A color for each country that no other country of its groups uses, as far as the palette allows.

    Arguments
        names  : the countries, in the order they get their colors
        groups : lists of countries shown together (the website menus)
        fixed  : {country: color} for the book's countries (None for none)
    Returns
        {country: color} for every country in names
    """
    colors = dict(fixed or {})
    for name in names:
        # a country with a fixed color keeps it; `continue` jumps to the next one
        if name in colors:
            continue
        # Step 1: the colors of the countries already shown with this one.
        # `colors.get(other)` is the color of `other`, or `None` if it has none yet.
        used = []
        for group in groups:
            if name in group:
                for other in group:
                    used.append(colors.get(other))
        # Step 2: free: not used in its groups; new: not used by any country
        free, new = [], []
        for color in PALETTE:
            if color not in used:
                free.append(color)
                if color not in colors.values():
                    new.append(color)
        # Step 3: `new + free + PALETTE` joins three lists and `[0]` takes the first
        # item: a color that no country uses yet if there is one, else one that no
        # country of the same groups uses
        colors[name] = (new + free + PALETTE)[0]
    return colors
```

```python
# kind: folded
# @title Drawing tool: an axis range that widens only when needed
def fit_axis(low, high, ranges):
    """The first range in the list that holds every value from low to high, else one that just fits.

    Arguments
        low, high : the lowest and highest values to show
        ranges    : a list of (bottom, top) ranges, narrowest first
    Returns
        the axis range [bottom, top]
    """
    # Step 1: `for bottom, top in ranges:` unpacks each pair of the list `ranges`
    for bottom, top in ranges:
        if bottom <= low and high <= top:
            return [bottom, top]
    # Step 2: no range is wide enough: add 5% of room on each side
    pad = 0.05 * (high - low)
    return [low - pad, high + pad]
```

```python
# kind: folded
# @title Helper for the multi-country website versions (run this cell; you do not need to read it)
def legend_menu(fig, shown, groups=None):
    """Website version of a country picker: the countries in `shown` are drawn, the others wait in the legend.

    Without groups, every other country is in the legend ('legendonly'), one click away, and a menu offers
    "Show all". With groups, the menu puts one group at a time in the legend. Traces that are not countries
    (showlegend=False) always stay visible. The y-axis rescales to what is shown.

    Arguments
        fig    : a Plotly figure with one trace per country
        shown  : the countries drawn at the start
        groups : {menu label: [countries]}, or None for one "Show all" entry
    Returns
        the same figure, with the visibility set and the menu
    """
    def visibility(members):
        """Whether each trace is drawn, in the legend only, or hidden.

        Arguments
            members : the countries put in the legend (None for all)
        Returns
            one value per trace: True, "legendonly" or False
        """
        out = []
        for t in fig.data:
            # not a country, or a country shown at the start: drawn
            if t.showlegend is False or t.name in shown:
                out.append(True)
            # in the group: a click away
            elif members is None or t.name in members:
                out.append("legendonly")
            else:
                out.append(False)
        return out
    # Step 1: the menu entries, the textbook view first
    if groups is None:
        buttons = [dict(method="restyle", label="Textbook view", args=[{"visible": visibility(None)}]),
                   dict(method="restyle", label="Show all", args=[{"visible": [True] * len(fig.data)}])]
    else:
        buttons = [dict(method="restyle", label="Textbook view", args=[{"visible": visibility([])}])]
        for label, members in groups.items():
            buttons.append(dict(method="restyle", label=label, args=[{"visible": visibility(members)}]))
    # Step 2: start with the textbook view, and make the website file smaller
    for trace, visible in zip(fig.data, buttons[0]["args"][0]["visible"]):
        trace.visible = visible
        compact(trace)
    # Step 3: let the y-axis rescale, and add the menu above the plot
    fig.layout.yaxis.range = None
    fig.update_yaxes(autorange=True)
    fig.update_layout(updatemenus=[dict(buttons=buttons, active=0, direction="down", x=1, y=1.02,
                                        xanchor="right", yanchor="bottom")], margin=dict(t=110))
    return fig


def compact(trace):
    """Shorter website files: dates without the time of day, values rounded to 2 decimals.

    Arguments
        trace : one curve of a Plotly figure, changed in place
    """
    # dates as plain text, e.g. "2008-09-01"
    if trace.x is not None and len(trace.x) > 0 and hasattr(trace.x[0], "strftime"):
        trace.x = pd.to_datetime(trace.x).strftime("%Y-%m-%d")
    # numbers with two decimals
    if trace.y is not None and np.asarray(trace.y).dtype.kind == "f":
        trace.y = np.round(np.asarray(trace.y), 2)


def region_groups(data):
    """The country groups of the website menus for long country lists, one per region.

    Arguments
        data : a data table with `country` and `region` columns
    Returns
        {"Add: " + region: [countries of the region, A to Z]}
    """
    groups = {}
    # one entry per region, with its countries sorted A to Z
    for region, rows in data.groupby("region"):
        groups["Add: " + region] = sorted(rows.country.unique())
    return groups
```

## Financial frictions in the short-run model

### Fig. 1: The spread between corporate bonds and 10-year Treasuries

```python
# kind: model
# Load the data of Fig. 1: one row per month, the two yields and their spread
spread = pd.read_csv(DATA_URL + "fig14-1.csv", parse_dates=["date"])
spread.head()
```

```python
# kind: model
# Step 1: readable names for the columns corporate_yield, treasury_10y and
# spread; they appear in the legend
names = {
    "corporate_yield": "Corporate bond yield",
    "treasury_10y": "10-year Treasury yield",
    "spread": "Spread",
}
# Step 2: the month with the largest spread. `.idxmax()` gives the row label of
# the largest value, and `.loc[label]` picks that row
peak = spread.loc[spread.spread.idxmax()]
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, the two yields and the spread
# Step 1: one line per column. `rename(columns=names)` gives the columns their
# readable names, and `list(names.values())` is the list of the new names.
# `px.line` draws a line chart from a DataFrame, one line per column of y
fig = px.line(
    spread.rename(columns=names),
    x="date",
    y=list(names.values()),
    color_discrete_sequence=[TEAL, "#5aa0d8", BLUE],
    labels={"date": "Year", "value": "Percent", "variable": "Series"},
    title="Corporate borrowing costs rose in 2008 while Treasury yields fell",
)
# Step 2: thin lines for the yields, a thick one for the spread;
# `selector=dict(name=...)` changes only the line with that name
fig.update_traces(line_width=2)
fig.update_traces(line_width=4, selector=dict(name="Spread"))
# an arrow and a label at the largest spread
fig.add_annotation(
    x=peak.date,
    y=peak.spread,
    text=f"Spread: {peak.spread:.1f} points ({peak.date:%b %Y})",
    ax=140,
    ay=-50,
    font=dict(size=13),
)
# Step 3: fixed axes. `hovermode="x unified"` shows all three values of a month
# in one hover box
fig.update_layout(
    yaxis=dict(range=[0, 10.5], tickvals=[2, 4, 6, 8, 10]),
    hovermode="x unified",
    legend_title_text="",
    legend=dict(x=0.99, y=0.99, xanchor="right", yanchor="top"),
)
fig.show()
```

```python
# kind: model
# Load the euro-area file: 10-year government bond yields and their spread over
# Germany, by country and month; here the first rows of Greece
euro = pd.read_csv(DATA_URL + "sovereign_spreads.csv", parse_dates=["date"])
euro[euro.country == "Greece"].head(3)
```

```python
# kind: model
# The four countries the textbook names: the countries shown at first
EURO_BOOK = ("Greece", "Ireland", "Italy", "Spain")


def euro_spreads(countries):
    """The spreads of the countries picked, and the largest of them (Fig. 1).

    The spread is a country's 10-year yield minus Germany's: the premium investors
    ask for the risk of default.

    Arguments
        countries : the countries to keep, a list or tuple of names
    Returns
        data : the rows of those countries (empty if none is picked)
        top  : the row with the largest spread over Germany (None if data is empty)
    """
    # Step 1: `euro.country.isin(countries)` is true for the rows whose country is
    # in the list
    data = euro[euro.country.isin(countries)]
    # `data.empty` is true when no row is left
    if data.empty:
        return data, None
    # Step 2: the month and the country with the largest spread
    top = data.loc[data.spread_germany.idxmax()]
    return data, top
```

```python
# kind: drawing
# @title Drawing code: Fig. 1 for the euro area, the spreads over Germany
# Step 1: a fixed color for each of the textbook's four countries, and for every
# other country a color that no country shown with it uses
EURO_BOOK_COLORS = {
    "Greece": BLUE,
    "Ireland": TEAL,
    "Italy": GREEN,
    "Spain": PALETTE[0],
}
EURO_COLORS = group_colors(
    sorted(euro.country.unique()),
    [list(euro.country.unique())],
    EURO_BOOK_COLORS,
)


def spread_chart(countries=EURO_BOOK):
    """The 10-year government bond spreads over Germany, in percentage points.

    Draws Fig. 1 for the euro area (inspired by Fig. 14.1 in Jones): one line per
    country, and the largest spread in the title.

    Arguments
        countries : the countries to draw, a list or tuple of names
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (euro_spreads)
    data, top = euro_spreads(countries)
    if data.empty:
        return go.Figure(layout=dict(title="Pick at least one country"))
    # Step 2: one line per country, in its own color
    fig = px.line(
        data,
        x="date",
        y="spread_germany",
        color="country",
        color_discrete_map=EURO_COLORS,
        labels={
            "date": "Year",
            "spread_germany": "Spread over Germany (points)",
            "country": "Country",
        },
        title=(
            f"Largest spread over Germany: {top.country}, "
            f"{top.spread_germany:.1f} points in {top.date:%b %Y}"
        ),
    )
    # Step 3: a dashed line at zero: the yield of Germany
    fig.add_hline(y=0, line_dash="dash", line_color=GRAY)
    # Step 4: the narrowest of three fixed ranges that holds every spread
    y_range = fit_axis(
        data.spread_germany.min(),
        data.spread_germany.max(),
        [(-1.5, 6.5), (-1.5, 13), (-1.5, 30)],
    )
    fig.update_layout(
        xaxis_range=["1998-07-01", "2026-12-31"],
        yaxis_range=y_range,
        legend_title_text="",
    )
    return fig
```

```python
# kind: widget
# Fig. 1 for the euro area, with a country list. `interact` turns each argument of
# spread_chart into a control, and draws the figure again every time you change
# one; the `;` at the end only hides an extra line of text. `SelectMultiple` is a
# list in which you can pick several items: hold Ctrl (Cmd on a Mac) and click. It
# hands the function a tuple, a list in round brackets.
interact(
    spread_chart,
    countries=SelectMultiple(options=sorted(euro.country.unique()), value=EURO_BOOK,
                             rows=7, description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: the euro-area spreads, with every country in the legend
# draw every country, keep the title of the four textbook countries, and let the
# legend menu show only those four at first
fig = spread_chart(tuple(euro.country.unique()))
fig.update_layout(title=spread_chart().layout.title)
# no tick at 2000, next to the 0 of the vertical axis
fig.update_xaxes(
    tickvals=["2005-01-01", "2010-01-01", "2015-01-01", "2020-01-01", "2025-01-01"]
)
legend_menu(fig, shown=EURO_BOOK)
```

```python
# kind: model
# Step 1: the months before 2008, and the average of each year.
# `groupby(spread.date.dt.year)` puts the months of each year in one group, and
# `.mean()` averages each group
before = spread[spread.date < "2008-01-01"]
by_year = spread.groupby(spread.date.dt.year).mean(numeric_only=True)
# Step 2: the usual spread, and the largest one (peak, from Fig. 1)
print(f"Average spread 1996-2007: {before.spread.mean():.2f} points")
print(f"Largest spread: {peak.spread:.2f} points in {peak.date:%B %Y}")
# Step 3: the two yields in 2006 and 2008; `by_year.treasury_10y[2006]` is the
# 2006 average of that column
for year in [2006, 2008]:
    print(
        f"{year}: 10-year Treasury {by_year.treasury_10y[year]:.2f}%, "
        f"corporate bonds {by_year.corporate_yield[year]:.2f}%"
    )
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 2: A housing bubble and a financial crisis

```python
# kind: model
def housing_crisis_points(a_new, f):
    """The Fed's cut, the borrowing rate, and output at B and D (Fig. 2).

    The cut that brings output back to potential on IS':  R_ff = r-bar + a' / b.
    Equation (1):  R = R_ff + f. The IS curve then gives output at B and at D.

    Arguments
        a_new : the housing shock, a-bar'
        f     : the financial friction, f-bar, in percentage points
    Returns
        R_ff : the fed funds rate after the cut, in percent
        R    : the rate firms pay, R_ff + f, in percent
        Y_B  : output at B (the bust, no cut), in percent
        Y_D  : output at D (the bust, the cut and the friction), in percent
    """
    # Step 1: the cut that brings output back to potential on IS'
    R_ff = R_BAR + a_new / B_BAR
    # Step 2: equation (1): the rate firms pay
    R = borrowing_rate(R_ff, f)
    # Step 3: output on IS' at the old rate (B) and at the rate firms pay (D)
    Y_B, Y_D = is_output(R_BAR, a_new), is_output(R, a_new)
    return R_ff, R, Y_B, Y_D
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, one panel of the IS/MP diagram
# the fixed axes: output from -7.5 to 4.5, R from -4.5 to 9.5
IS_BOX = ([-7.5, 4.5], [-4.5, 9.5])
# the output levels at which we draw the curves
IS_Y = np.linspace(-7.5, 4.5, 121)


def draw_housing_panel(fig, col, a_new, R_ff, R):
    """One panel of Fig. 2: IS and IS', the MP lines, and the points A, B and C.

    Part of Fig. 2 (adapted from Fig. 14.2 in Jones). The MP lines sit at r-bar, at
    R_ff and, in panel (b) only, at R = R_ff + f.

    Arguments
        fig   : the figure to draw on
        col   : the panel, 1 for (a) or 2 for (b)
        a_new : the housing shock, a-bar'
        R_ff  : the fed funds rate after the cut, in percent
        R     : the rate firms pay, in percent
    """
    # Step 1: the new IS curve, and the old one faded
    add_curve(fig, IS_Y, is_rate(IS_Y, a_new), "IS′", TEAL, IS_BOX, col=col)
    add_curve(fig, IS_Y, is_rate(IS_Y), "IS", FADED_TEAL, IS_BOX, col=col)
    # Step 2: the MP lines are flat. `np.full_like(IS_Y, R)` makes an array as long
    # as IS_Y in which every value is R. Panel (b) adds MP'' at R = R_ff + f
    if col == 2:
        add_curve(fig, IS_Y, np.full_like(IS_Y, R), "MP″", BLUE, IS_BOX, col=col)
    # MP' is dark in panel (a) and faded in (b). `BLUE if col == 1 else FADED_BLUE`
    # picks the first value when the condition holds, the second otherwise
    add_curve(
        fig,
        IS_Y,
        np.full_like(IS_Y, R_ff),
        "MP′",
        BLUE if col == 1 else FADED_BLUE,
        IS_BOX,
        col=col,
    )
    add_curve(fig, IS_Y, np.full_like(IS_Y, R_BAR), "MP", FADED_BLUE, IS_BOX, col=col)
    # Step 3: A (the start), B (the bust, no cut) and C (the bust and the cut)
    add_point(fig, 0.0, R_BAR, "A", IS_BOX, col=col)
    add_point(fig, is_output(R_BAR, a_new), R_BAR, "B", IS_BOX, col=col)
    add_point(fig, 0.0, R_ff, "C", IS_BOX, col=col)
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, a housing bubble and a financial crisis
def housing_crisis(a_new=A_HOUSING, f=F_CRISIS):
    """A housing bust and the Fed's cut, then a financial crisis on top.

    Draws Fig. 2 (adapted from Fig. 14.2 in Jones): two IS/MP panels side by side,
    (a) the bust and the cut, (b) the same with the financial friction.

    Arguments
        a_new : the housing shock, a-bar'
        f     : the financial friction, f-bar, in percentage points
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (housing_crisis_points)
    R_ff, R, Y_B, Y_D = housing_crisis_points(a_new, f)
    # Step 2: two panels with the same curves and points
    fig = model_figure(
        2, ("(a) The housing bust and the Fed's cut", "(b) Add a financial crisis")
    )
    for col in [1, 2]:
        draw_housing_panel(fig, col, a_new, R_ff, R)
    # Step 3: the arrows. Panel (a): the Fed cuts its rate ...
    add_arrow(fig, -7.0, R_BAR, -7.0, R_ff, col=1)
    # ... and output returns to potential
    add_arrow(fig, Y_B, -3.8, 0.0, -3.8, col=1)
    # panel (b): the risk premium pushes R back up
    add_arrow(fig, -7.0, R_ff, -7.0, R, col=2)
    # Step 4: D, labeled bottom left so that it stays readable when it meets B or C
    add_point(fig, Y_D, R, "D", IS_BOX, col=2, where="bottom left")
    # Step 5: the title reports B, the cut, the rate firms pay and D
    title = (
        f"B: Ỹ = {Y_B:.1f}%;  the Fed cuts R<sup>ff</sup> to {R_ff:.1f}%;  "
        f"R = R<sup>ff</sup> + f̄ = {R:.1f}%, so D: Ỹ = {Y_D:.1f}%"
    )
    model_axes(
        fig,
        title,
        IS_BOX,
        "Real interest rate, R (%)",
        [-6, -4, -2, 0, 2, 4],
        [-4, -2, 0, 2, 4, 6, 8],
        panels=2,
    )
    return fig
```

```python
# kind: widget
# Fig. 2 with sliders for the housing shock and the financial friction.
# `FloatSlider` is a slider for decimal numbers: its value, range and step
interact(
    housing_crisis,
    a_new=FloatSlider(value=-2.0, min=-4.0, max=0.0, step=0.5,
                      description="housing shock ā′", style=WIDE),
    f=FloatSlider(value=4.0, min=0.0, max=6.0, step=0.5,
                  description="financial friction f̄ (points)", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 2 with a precomputed slider for the financial friction
# one picture of Fig. 2 per value of f
slider_figure(
    housing_crisis,
    "f",
    [0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0],     # the values of f
    start=4.0,
    label="financial friction f̄ (points)",
)
```

```python
# kind: model
# Step 1: the real fed funds rate that would bring output back to potential,
# equation (3), and the nominal rate it needs
pi = 2.0                                          # inflation before the crisis
needed = R_BAR + A_HOUSING / B_BAR - F_CRISIS     # restores Y~ = 0
print(
    f"Real fed funds rate needed: {needed:.1f}%, "
    f"a nominal rate of {needed + pi:.1f}%"
)
# Step 2: the best the Fed can do: a nominal rate of zero, so a real rate of -pi
# (the Fisher equation), and firms pay that plus the premium
lowest = real_rate(0.0, pi)
R = borrowing_rate(lowest, F_CRISIS)
print(
    f"Best the Fed can do: R_ff = {lowest:.1f}%, so R = {R:.1f}% "
    f"and Y~ = {is_output(R, A_HOUSING):.1f}%"
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 3: The financial crisis in the AS/AD framework

```python
# kind: model
# The number of periods we simulate after the shock
PERIODS = 15


def ad_inflation(Y, a=0.0, f=0.0, m=M_BAR):
    """The new AD curve solved for inflation (used to draw it).

    Equation (4) solved for pi:  pi = pi-bar + (a - b f - Y~) / (b m)

    Arguments
        Y : short-run output, Y~, in percent
        a : the demand shock, a-bar
        f : the risk premium, f-bar
        m : how hard the central bank reacts to inflation, m-bar
    Returns
        inflation on the AD curve, in percent
    """
    # the same line as ad_output, read from Y~ to pi
    return PI_BAR + (a - B_BAR * f - Y) / (B_BAR * m)


def crisis_path(a=A_HOUSING, f=F_CRISIS, m=M_BAR):
    """The AS/AD model period by period after a lasting shock (Fig. 3).

    Equation (5) once a period, with adaptive expectations: the inflation firms
    expect is last period's. Period 0 is the old steady state.

    Arguments
        a : the demand shock, a-bar
        f : the risk premium, f-bar
        m : how hard the central bank reacts to inflation, m-bar
    Returns
        a table with one row per period: period, pi_prev, Y and pi
    """
    # Step 1: period 0, the old steady state. `rows` is a list of dictionaries,
    # one per period
    rows = [dict(period=0, pi_prev=PI_BAR, Y=0.0, pi=PI_BAR)]
    # Step 2: periods 1 to PERIODS. `rows[-1]["pi"]` is the value named "pi" in
    # the last dictionary: last period's inflation
    for t in range(1, PERIODS + 1):
        pi_prev = rows[-1]["pi"]
        Y, pi = solve_asad(pi_prev, a, f, m)
        # `rows.append(dict(...))` adds one dictionary of named values to the list
        rows.append(dict(period=t, pi_prev=pi_prev, Y=Y, pi=pi))
    # Step 3: `pd.DataFrame(rows)` turns the list into a table, one row per period
    return pd.DataFrame(rows)


# the first five periods, rounded
crisis_path().head(5).round(2)
```

```python
# kind: model
def crisis_points(t, a, f, m):
    """The path, the long-run inflation at C, and the point D (Fig. 3).

    Equation (6):  pi_C = pi-bar + (a - b f) / (b m), where Y~ = 0 on AD'.
    D: today's AS curve (with period t's expected inflation) meets the old AD curve.

    Arguments
        t : the period shown
        a : the demand shock, a-bar
        f : the risk premium, f-bar
        m : how hard the central bank reacts to inflation, m-bar
    Returns
        path      : the table of crisis_path
        pi_C      : inflation at C, in percent
        Y_D, pi_D : output and inflation at D, in percent
    """
    # Step 1: the path, period by period
    path = crisis_path(a, f, m)
    # Step 2: the long run: Y~ = 0 on the new AD curve
    pi_C = PI_BAR + (a - B_BAR * f) / (B_BAR * m)
    # Step 3: D: no shocks (the old AD curve), and today's AS curve.
    # `path.loc[t]` is the row of period t
    Y_D, pi_D = solve_asad(path.loc[t].pi_prev, m=m)
    return path, pi_C, Y_D, pi_D
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, the axes and the path of the economy
# the fixed axes: output and inflation
AD_BOX = ([-7.5, 7.5], [-7.5, 5.5])
# the output levels at which we draw the curves
AD_Y = np.linspace(-7.5, 7.5, 151)


def add_crisis_path(fig, path, t, a, f, m):
    """The AD shift, the jump from A to B, then the slide along AD' up to period t.

    Part of Fig. 3 (adapted from Fig. 14.3 in Jones).

    Arguments
        fig  : the figure to draw on
        path : the table of crisis_path
        t    : the last period to draw
        a    : the demand shock, a-bar
        f    : the risk premium, f-bar
        m    : how hard the central bank reacts to inflation, m-bar
    """
    # Step 1: an arrow from the old AD curve down to AD', where the old curve
    # reaches 5% inflation (kept inside the axes)
    x = ad_output(5.0, m=m)
    add_arrow(fig, x, 5.0, x, max(ad_inflation(x, a, f, m), AD_BOX[1][0]))
    # Step 2: B, the jump in period 1, with guide lines to both axes
    add_point(fig, path.Y[1], path.pi[1], "B", AD_BOX, guides="both")
    # Step 3: one arrow and one unlabeled dot for each later period, up to t
    for s in range(2, t + 1):
        add_arrow(fig, path.Y[s - 1], path.pi[s - 1], path.Y[s], path.pi[s])
        add_point(fig, path.Y[s], path.pi[s], "", AD_BOX, guides="none")
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, the financial crisis in the AS/AD diagram
def crisis_asad(t=8, a=A_HOUSING, f=F_CRISIS, m=M_BAR):
    """The economy t periods into a lasting crisis, with the old and new AS and AD.

    Draws Fig. 3 (adapted from Fig. 14.3 in Jones).

    Arguments
        t : the period shown
        a : the demand shock, a-bar
        f : the risk premium, f-bar
        m : how hard the central bank reacts to inflation, m-bar
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (crisis_points), and the row of period t
    path, pi_C, Y_D, pi_D = crisis_points(t, a, f, m)
    now = path.loc[t]
    # Step 2: the new curves, and the old ones faded; today's AS curve uses
    # last period's inflation
    fig = model_figure()
    add_curve(fig, AD_Y, ad_inflation(AD_Y, a, f, m), "AD′", BLUE, AD_BOX)
    add_curve(fig, AD_Y, ad_inflation(AD_Y, m=m), "AD", FADED_BLUE, AD_BOX)
    add_curve(fig, AD_Y, as_inflation(AD_Y, now.pi_prev), "AS′", TEAL, AD_BOX)
    add_curve(fig, AD_Y, as_inflation(AD_Y), "AS", FADED_TEAL, AD_BOX)
    # Step 3: the path, then A (the start) and C (the long run)
    add_crisis_path(fig, path, t, a, f, m)
    add_point(fig, 0.0, PI_BAR, "A", AD_BOX, guides="both")
    add_point(fig, 0.0, pi_C, "C", AD_BOX, guides="both")
    # D, from period 2 on: where the economy would jump if the shocks ended
    if t > 1:
        add_point(fig, Y_D, pi_D, "D", AD_BOX, guides="none")
    # Step 4: the title; + 0.0 turns a rounded -0.0 into 0.0
    Y, pi = round(now.Y, 1) + 0.0, round(now.pi, 1) + 0.0
    title = (
        f"Period {t}: Ỹ = {Y:.1f}%, π = {pi:.1f}%   |   "
        f"long run at C: π = {pi_C:.1f}%"
    )
    model_axes(
        fig,
        title,
        AD_BOX,
        "Inflation, π (%)",
        [-6, -4, -2, 0, 2, 4, 6],
        [-6, -4, -2, 0, 2, 4],
    )
    return fig
```

```python
# kind: widget
# Fig. 3 with sliders. `IntSlider` is a slider for whole numbers, here the period t
interact(
    crisis_asad,
    t=IntSlider(value=8, min=1, max=15, step=1,
                description="period t", style=WIDE),
    a=FloatSlider(value=-2.0, min=-4.0, max=0.0, step=0.5,
                  description="housing shock ā", style=WIDE),
    f=FloatSlider(value=4.0, min=0.0, max=5.0, step=0.5,
                  description="financial friction f̄", style=WIDE),
    m=FloatSlider(value=1.0, min=1.0, max=2.0, step=0.25,
                  description="policy response m̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 3 with a precomputed slider for the period
# one picture of Fig. 3 per period
slider_figure(
    crisis_asad,
    "t",
    [1, 2, 3, 4, 6, 8, 12, 15],     # the periods
    start=8,
    label="period t",
)
```

```python
# kind: model
# Your turn: try it here

```

## Monetary policy, the output gap and money

### Fig. 4: The fed funds rate and the Taylor rule

```python
# kind: model
# Load the data of Fig. 4: one row per quarter; here the last three
taylor = pd.read_csv(DATA_URL + "fig14-4.csv", parse_dates=["date"])
taylor.tail(3)
```

```python
# kind: model
def taylor_rule(pi, Y, r_bar=2.0, weight=0.5):
    """The nominal interest rate that the Taylor rule recommends (Fig. 4).

    Equation (9) with m = x = 0.5:  i = r-bar + pi + 0.5 (pi - 2) + weight Y~

    Arguments
        pi     : inflation, in percent (a number or a column)
        Y      : short-run output, Y~, in percent
        r_bar  : the long-run real interest rate, r-bar, in percent
        weight : the weight on short-run output
    Returns
        the recommended nominal rate i, in percent
    """
    # the real rate r-bar, plus inflation, plus the responses to inflation and output
    return r_bar + pi + 0.5 * (pi - PI_BAR) + weight * Y


# Check: our rule against the column taylor_rbar2 of the data file
ours = taylor_rule(taylor.core_pce_inflation, taylor.short_run_output)
print(
    "Largest difference from the column taylor_rbar2: "
    f"{(ours - taylor.taylor_rbar2).abs().max():.4f} points"
)
```

```python
# kind: model
def taylor_gap(r_bar, weight):
    """The fed funds rate, the Taylor rule, and their gap in 2002-2006 (Fig. 4).

    Equation (9), quarter by quarter. The gap is the rule minus the actual rate,
    averaged over 2002-2006.

    Arguments
        r_bar  : the long-run real interest rate in the rule, r-bar, in percent
        weight : the weight on short-run output
    Returns
        chart : a table with the date, the actual rate and the rule
        gap   : the average gap in 2002-2006, in points, rounded to one decimal
    """
    # Step 1: the actual rate and the rule, side by side
    chart = pd.DataFrame({
        "date": taylor.date,
        "Actual fed funds rate": taylor.fed_funds,
        "Taylor rule": taylor_rule(
            taylor.core_pce_inflation, taylor.short_run_output, r_bar, weight
        ),
    })
    # Step 2: the quarters of 2002-2006; `&` requires both conditions
    boom = chart[(chart.date >= "2002-01-01") & (chart.date < "2007-01-01")]
    # Step 3: the average gap; + 0.0 turns a rounded -0.0 into 0.0
    diff = boom["Taylor rule"] - boom["Actual fed funds rate"]
    gap = round(diff.mean(), 1) + 0.0
    return chart, gap
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, the fed funds rate and the Taylor rule
def taylor_chart(r_bar=2.0, weight=0.5):
    """The actual fed funds rate and the rate the Taylor rule recommends.

    Draws Fig. 4, first panel (inspired by Fig. 14.4 in Jones).

    Arguments
        r_bar  : the long-run real interest rate in the rule, r-bar, in percent
        weight : the weight on short-run output
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (taylor_gap)
    chart, gap = taylor_gap(r_bar, weight)
    # Step 2: two lines, the actual rate and the rule
    fig = px.line(
        chart,
        x="date",
        y=["Actual fed funds rate", "Taylor rule"],
        color_discrete_sequence=[BLUE, GREEN],
        labels={"date": "Year", "value": "Percent", "variable": "Series"},
        title=(
            f"Taylor rule with r̄ = {r_bar:.1f}: "
            f"rule minus actual rate in 2002–2006 = {gap:+.1f} points"
        ),
    )
    fig.update_traces(line_width=3)
    # Step 3: a dashed line at zero, and the recessions shaded from 2000
    fig.add_hline(y=0, line_dash="dash", line_color=GRAY)
    shade_recessions(fig, "2000-01-01")
    # Step 4: fixed axes, and the legend at the top left
    fig.update_layout(
        xaxis_range=["1999-07-01", "2026-12-31"],
        legend_title_text="",
        yaxis=dict(range=[-5, 11.5], tickvals=[-4, -2, 0, 2, 4, 6, 8, 10]),
        legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top"),
    )
    # Step 5: Bolivia, in the legend until clicked: the interbank rate (a proxy, as
    # Bolivia sets no policy rate) and the rule with its headline inflation and the
    # output gap estimated by the book
    rule = taylor_rule(
        bolivia_series("inflation_q"), bolivia_series("output_gap_q"), r_bar, weight
    )
    rate_name = "Bolivia (interbank rate, proxy)"
    rule_name = "Bolivia (Taylor rule, book's gap)"
    fig.add_trace(bolivia_line(bolivia_series("interbank_q"), rate_name))
    fig.add_trace(bolivia_line(rule.dropna(), rule_name, dash="dash"))
    # Step 6: Bolivia's legend at the bottom, from 2010, where the chart is empty
    bolivia_legend(fig, x=0.37, y=0.02)
    return hide_bolivia(fig)
```

```python
# kind: widget
# Fig. 4 with sliders for r-bar and the weight on output
interact(
    taylor_chart,
    r_bar=FloatSlider(value=2.0, min=0.0, max=3.0, step=0.5,
                      description="r̄ in the rule (%)", style=WIDE),
    weight=FloatSlider(value=0.5, min=0.0, max=1.0, step=0.25,
                       description="weight on output", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 4 with a precomputed slider for r̄
# one picture of Fig. 4 per value of r-bar
fig = slider_figure(
    taylor_chart,
    "r_bar",
    [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0],     # the values of r-bar
    start=2.0,
    label="r̄ in the rule (%)",
)
# Bolivia's lines stay in the legend, unclicked, in every step
hide_bolivia_in_slider(fig)
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, the inputs of the rule (the lines)
# Step 1: two panels side by side, each with its title
inputs = make_subplots(
    rows=1,
    cols=2,
    subplot_titles=("Short-run output, Ỹ (%)", "Core PCE inflation, π (%)"),
)
# Step 2: left panel: short-run output with today's data (blue) ...
inputs.add_trace(
    go.Scatter(
        x=taylor.date,
        y=taylor.short_run_output,
        name="Short-run output, current data",
        line=dict(color=BLUE, width=3),
    ),
    row=1,
    col=1,
)
# ... and as it was measured in May 2023 (dashed gray)
inputs.add_trace(
    go.Scatter(
        x=taylor.date,
        y=taylor.short_run_output_vintage2023,
        name="Short-run output, data of May 2023",
        line=dict(color=GRAY, width=2, dash="dash"),
    ),
    row=1,
    col=1,
)
# Step 3: right panel: core PCE inflation (the `;` at the end hides the chart:
# the next cell finishes it)
inputs.add_trace(
    go.Scatter(
        x=taylor.date,
        y=taylor.core_pce_inflation,
        name="Core PCE inflation",
        line=dict(color=TEAL, width=3),
    ),
    row=1,
    col=2,
)
# Step 4: Bolivia: the output gap estimated by the book (left) and headline CPI
# inflation, a proxy for core inflation (right)
gap_name = "Bolivia (output gap, book)"
inflation_name = "Bolivia (CPI inflation, proxy)"
inputs.add_trace(bolivia_line(bolivia_series("output_gap_q"), gap_name), row=1, col=1)
inputs.add_trace(
    bolivia_line(bolivia_series("inflation_q"), inflation_name),
    row=1,
    col=2,
);
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, the inputs of the rule (axes and shading)
# Step 1: dotted reference lines: potential output (0) and the 2% target
inputs.add_hline(y=0, line_dash="dot", line_color=GRAY, row=1, col=1)
inputs.add_hline(y=2, line_dash="dot", line_color=GRAY, row=1, col=2)
# Step 2: the recessions shaded from 2000, and fixed axes in each panel
shade_recessions(inputs, "2000-01-01")
inputs.update_xaxes(range=["1999-07-01", "2026-12-31"])
inputs.update_yaxes(
    range=[-12, 3.5],
    tickvals=[-10, -8, -6, -4, -2, 0, 2],
    row=1,
    col=1,
)
inputs.update_yaxes(range=[-0.5, 6.5], tickvals=[0, 1, 2, 3, 4, 5, 6], row=1, col=2)
# Step 3: the title, and the legend below the chart
inputs.update_layout(
    title="The inputs of the rule: a deep slump after 2008, low inflation until 2021",
    legend=dict(orientation="h", y=-0.15),
)
# Step 4: Bolivia's lines wait in a legend of their own, at the bottom of the
# left panel, until clicked
bolivia_legend(inputs, x=0.02, y=0.02)
hide_bolivia(inputs)
inputs.show()
```

```python
# kind: model
# Load the file of 14 central banks and Bolivia: annual averages from 1999;
# here the last three years of the euro area
taylor_world = pd.read_csv(DATA_URL + "taylor_world.csv")
taylor_world[taylor_world.country == "Euro area"].tail(3)
```

```python
# kind: model
# Step 1: core inflation where it exists, headline inflation otherwise.
# `a.fillna(b)` keeps the values of a and fills its empty cells with the values
# of b in the same rows
taylor_world["inflation"] = taylor_world.core_inflation.fillna(
    taylor_world.headline_inflation
)
# Step 2: the years that use the fallback; `.isna()` is true for the empty cells
fallback = taylor_world[taylor_world.core_inflation.isna()]
print(f"Years that use headline inflation: {len(fallback)} of {len(taylor_world)}")
# `.agg(["min", "max", "count"])` computes three summaries of each group at once
print(fallback.groupby("country").year.agg(["min", "max", "count"]))
```

```python
# kind: helper
# @title Helper for the website country menus (run it; you do not need to read it)
def dropdown_figure(make_figure, name, values, start):
    """Precompute a figure for every value and join the results with a menu.

    Draws the website versions of Figs. 4 and 5 for other countries. Like
    slider_figure, but with a dropdown menu, and each choice also sets its own axis
    ranges.

    Arguments
        make_figure : the function that draws the figure, e.g. taylor_world_chart
        name        : the argument the menu sets, e.g. "country"
        values      : the values of that argument to precompute
        start       : the value shown first
    Returns
        one Plotly figure with all versions and a menu that shows one at a time
    """
    # Step 1: draw the figure once for every value
    figures = [make_figure(**{name: v}) for v in values]
    first = values.index(start)
    # Step 2: copy every trace into one figure; only the start value's are visible.
    # `compact` (from the data tools) shortens each trace for the website
    fig = go.Figure(layout=figures[first].layout)
    owner = []                          # which precomputed figure each trace is from
    for i, f in enumerate(figures):
        for trace in f.data:
            trace.visible = (i == first)
            compact(trace)
            fig.add_trace(trace)
            owner.append(i)
    # Step 3: one menu entry per value: its traces, its title and its axis ranges
    buttons = []
    for i, f in enumerate(figures):
        layout = {
            "title": f.layout.title.to_plotly_json(),
            "xaxis.range": f.layout.xaxis.range,
            "yaxis.range": f.layout.yaxis.range,
        }
        buttons.append(
            dict(
                method="update",
                label=str(values[i]),
                args=[{"visible": [o == i for o in owner]}, layout],
            )
        )
    # Step 4: the menu, above the chart at the right
    fig.update_layout(
        updatemenus=[
            dict(buttons=buttons, active=first, direction="down", x=1, y=1.02,
                 xanchor="right", yanchor="bottom")
        ],
        margin=dict(t=110),
    )
    return fig
```

```python
# kind: model
def taylor_world_gap(country, r_bar):
    """The policy rate, the Taylor rule, and their gap in 2022 for one central bank.

    Equation (9) with annual data (Fig. 4): inflation is core inflation (headline
    where core is missing), and short-run output is the OECD's output gap.

    Arguments
        country : the central bank's country, e.g. "Euro area"
        r_bar   : the long-run real interest rate in the rule, r-bar, in percent
    Returns
        chart : a table with the year, the policy rate and the rule
        diff  : the rule minus the policy rate in 2022, in points (None if no data)
    """
    # Step 1: the country's rows: the policy rate and the rule side by side
    data = taylor_world[taylor_world.country == country]
    chart = pd.DataFrame({
        "year": data.year,
        "Policy rate": data.policy_rate,
        "Taylor rule": taylor_rule(data.inflation, data.output_gap, r_bar),
    })
    # Step 2: 2022. `.dropna()` drops rows with an empty cell, so a year with no
    # rule or no policy rate counts as "no data"
    late = chart[chart.year == 2022].dropna()
    if late.empty:
        return chart, None
    # Step 3: the gap. `.iloc[0]` is the first (here the only) value of a column,
    # and + 0.0 turns a rounded -0.0 into 0.0
    diff = round(late["Taylor rule"].iloc[0] - late["Policy rate"].iloc[0], 1) + 0.0
    return chart, diff
```

```python
# kind: drawing
# @title Drawing code: Fig. 4 for 14 central banks, the policy rate and the rule
def taylor_world_chart(country="United States", r_bar=2.0):
    """The policy rate and the Taylor rule of one central bank, annual averages.

    Draws Fig. 4 for other central banks (inspired by Fig. 14.4 in Jones).

    Arguments
        country : the central bank's country, e.g. "Euro area"
        r_bar   : the long-run real interest rate in the rule, r-bar, in percent
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (taylor_world_gap), and the title's words
    chart, diff = taylor_world_gap(country, r_bar)
    gap = "no data for 2022"
    if diff is not None:
        gap = f"rule minus actual in 2022 = {diff:+.1f} points"
    # Step 2: two lines, with a dot for each year
    fig = px.line(
        chart,
        x="year",
        y=["Policy rate", "Taylor rule"],
        markers=True,
        color_discrete_sequence=[BLUE, GREEN],
        labels={"year": "Year", "value": "Percent", "variable": "Series"},
        title=f"{country}, r̄ = {r_bar:.1f}: {gap}",
    )
    fig.update_traces(line_width=3)
    # Bolivia: its "policy rate" is the interbank rate, a proxy
    if country == "Bolivia":
        names = {
            "Policy rate": "Bolivia (interbank rate, proxy)",
            "Taylor rule": "Bolivia (Taylor rule)",
        }
        name_bolivia(fig, names)
    fig.add_hline(y=0, line_dash="dash", line_color=GRAY)
    # Step 3: the narrowest of three fixed ranges that holds both lines
    low = min(chart["Policy rate"].min(), chart["Taylor rule"].min())
    high = max(chart["Policy rate"].max(), chart["Taylor rule"].max())
    fig.update_layout(
        xaxis_range=[1998.5, 2025.5],
        yaxis_range=fit_axis(low, high, [(-5, 11.5), (-10, 20), (-15, 30)]),
        legend_title_text="",
        legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top"),
    )
    return fig
```

```python
# kind: widget
# Fig. 4 for 14 central banks: a menu for the country, a slider for r-bar.
# `Dropdown` shows a menu of choices
interact(
    taylor_world_chart,
    country=Dropdown(options=sorted(taylor_world.country.unique()),
                     value="United States", description="central bank of", style=WIDE),
    r_bar=FloatSlider(value=2.0, min=0.0, max=3.0, step=0.5,
                      description="r̄ in the rule (%)", style=WIDE),
);
```

```python
# kind: website
# @title Website version: the Taylor rule for 14 central banks (r̄ = 2), country menu
# one picture per central bank, joined with a menu (dropdown_figure)
dropdown_figure(
    taylor_world_chart,
    "country",
    sorted(taylor_world.country.unique()),
    start="United States",
)
```

```python
# kind: model
# Step 1: the years at the zero lower bound, 2009-2015
zlb = taylor[(taylor.date >= "2009-01-01") & (taylor.date < "2016-01-01")]
print(f"Highest fed funds rate 2009-2015: {zlb.fed_funds.max():.2f}%")
# Step 2: what the rule asked for: the four quarters of 2009, then its lowest
# value in 2011-2015
print(
    "Taylor rule (r_bar = 2) in the four quarters of 2009:",
    taylor[taylor.date.dt.year == 2009].taylor_rbar2.round(2).tolist(),
)
rule_2011_2015 = taylor[(taylor.date >= '2011') & (taylor.date < '2016')].taylor_rbar2
print(f"Rule 2011-2015, lowest value: {rule_2011_2015.min():.2f}%")
# Step 3: the quarter with the highest rule rate
peak = taylor.loc[taylor.taylor_rbar2.idxmax()]
print(
    f"Highest rule rate: {peak.taylor_rbar2:.2f}% in {peak.date:%Y-%m}, "
    f"when the fed funds rate was {peak.fed_funds:.2f}%"
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 5: What happened to potential GDP?

```python
# kind: model
# Load the data of Fig. 5: actual GDP and two estimates of potential, by quarter
gdp = pd.read_csv(DATA_URL + "fig14-5.csv", parse_dates=["date"])
gdp.tail(3)
```

```python
# kind: model
# Readable names for the three columns; they appear in the legend
names = {
    "gdp_actual": "Actual GDP",
    "gdp_potential_latest": "Potential GDP, latest estimate",
    "gdp_potential_2007": "Potential GDP, 2007 estimate",
}
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, actual GDP and two estimates of potential GDP
# Step 1: one line per column
fig = px.line(
    gdp.rename(columns=names),
    x="date",
    y=list(names.values()),
    color_discrete_sequence=[BLUE, TEAL, GREEN],
    labels={
        "date": "Year",
        "value": "Trillions of 2017 dollars",
        "variable": "Series",
    },
    title="The output gap closed mostly because potential GDP was revised down",
)
fig.update_traces(line_width=3)
# Step 2: fixed axes, and one hover box for the three values of a quarter
fig.update_layout(
    yaxis=dict(range=[12.5, 25.5], tickvals=[14, 16, 18, 20, 22, 24]),
    hovermode="x unified",
    legend_title_text="",
    legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top"),
)
# Step 3: Bolivia, in the legend until clicked: real GDP and potential GDP
# (estimated by the book), 2007 = 100, on a hidden axis of their own (y2)
gdp_name = "Bolivia (real GDP, 2007 = 100, own scale)"
potential_name = "Bolivia (potential, estimated by the book, own scale)"
fig.add_trace(bolivia_line(bolivia_series("gdp_index_q"), gdp_name, yaxis="y2"))
fig.add_trace(
    bolivia_line(
        bolivia_series("potential_index_q"),
        potential_name,
        dash="dash",
        yaxis="y2",
    )
)
fig.update_layout(yaxis2=dict(overlaying="y", visible=False))
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# Load the OECD file: GDP and potential GDP (actual GDP in 2007 = 100), by
# country and year; here the last rows of Spain
potential_world = pd.read_csv(DATA_URL + "potential_world.csv")
potential_world[potential_world.country == "Spain"].tail(3)
```

```python
# kind: model
# The name of the trend line, in the legend and in each country's table
TREND = "Trend of 1997–2007, extended"


def old_trend(rows, start=1997, end=2007):
    """GDP if it had kept growing at its average 1997-2007 rate after 2007.

    A log-linear trend:  g = ln(x_end / x_start) / (end - start), and in each year t
    since end, trend = x_end exp(g (t - end))

    Arguments
        rows  : one country's rows, with the columns year and gdp
        start : the first year of the average growth rate
        end   : the last year of the average, where the trend starts
    Returns
        the trend, one value per row (empty before end)
    """
    # Step 1: `set_index("year")` makes the years the row labels, so x[2007] is
    # the GDP of 2007
    x = rows.set_index("year").gdp
    # Step 2: the average growth rate per year; `np.log` is the natural logarithm
    g = np.log(x[end] / x[start]) / (end - start)
    # Step 3: `np.exp` undoes `np.log`: after t years GDP is np.exp(g * t) times
    # larger. `rows.year - end` counts the years since 2007 (negative before it),
    # and `.where(rows.year >= end)` keeps the values from 2007 on and leaves the
    # earlier cells empty
    return (x[end] * np.exp(g * (rows.year - end))).where(rows.year >= end)
```

```python
# kind: model
def potential_world_gap(country):
    """GDP, potential GDP, the old trend, and the gap to the trend in 2019 (Fig. 5).

    The gap:  100 (GDP in 2019 / trend in 2019 - 1), in percent

    Arguments
        country : the country, e.g. "Spain"
    Returns
        chart : a table with the year, actual GDP, potential GDP and the trend
                (no trend when 1997 is missing)
        gap   : GDP in 2019 relative to the trend, in percent (None if no trend)
    """
    # Step 1: the country's rows from 1995 on, and the two series side by side
    rows = potential_world[
        (potential_world.country == country) & (potential_world.year >= 1995)
    ]
    chart = pd.DataFrame({
        "year": rows.year,
        "Actual GDP": rows.gdp,
        "Potential GDP (OECD, latest)": rows.potential_gdp,
    })
    # Step 2: no GDP for 1997, no trend. `1997 in rows.year.values` is true when
    # the country has data for 1997
    if 1997 not in rows.year.values:
        return chart, None
    # Step 3: the trend, then the gap in 2019
    chart[TREND] = old_trend(rows)
    y2019 = chart[chart.year == 2019].iloc[0]
    gap = 100 * (y2019["Actual GDP"] / y2019[TREND] - 1)
    return chart, gap
```

```python
# kind: drawing
# @title Drawing code: Fig. 5 for OECD countries, GDP, potential and the old trend
def potential_world_chart(country="United States"):
    """Actual GDP, the OECD's potential GDP and the 1997-2007 trend (2007 GDP = 100).

    Draws Fig. 5 for OECD countries (inspired by Fig. 14.5 in Jones).

    Arguments
        country : the country, e.g. "Spain"
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (potential_world_gap), and the title.
    # `'below' if gap < 0 else 'above'` picks one of two words
    chart, gap = potential_world_gap(country)
    title = f"{country}: no GDP data for 1997, so no trend"
    if gap is not None:
        title = (
            f"{country}: in 2019 GDP was {abs(gap):.1f}% "
            f"{'below' if gap < 0 else 'above'} its 1997–2007 trend"
        )
    # Step 2: one line per column of the table, the trend dashed
    lines = list(chart.columns[1:])
    fig = px.line(
        chart,
        x="year",
        y=lines,
        color_discrete_sequence=[BLUE, TEAL, GREEN],
        title=title,
        labels={
            "year": "Year",
            "value": "Index, actual GDP in 2007 = 100",
            "variable": "Series",
        },
    )
    fig.update_traces(line_width=3)
    fig.update_traces(line_dash="dash", selector=dict(name=TREND))
    # Bolivia: its potential GDP is the book's estimate, not the OECD's
    if country == "Bolivia":
        names = {
            "Actual GDP": "Bolivia (real GDP)",
            "Potential GDP (OECD, latest)": "Bolivia (potential, book estimate)",
            TREND: "Bolivia (" + TREND + ")",
        }
        name_bolivia(fig, names)
    # Step 3: the narrowest of four fixed ranges that holds every line
    y_range = fit_axis(
        chart[lines].min().min(),
        chart[lines].max().max(),
        [(60, 140), (40, 200), (20, 300), (20, 450)],
    )
    fig.update_layout(
        xaxis_range=[1994.5, 2025.5],
        yaxis_range=y_range,
        legend_title_text="",
        legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top"),
    )
    return fig
```

```python
# kind: widget
# Fig. 5 for OECD countries, with a menu for the country
interact(
    potential_world_chart,
    country=Dropdown(options=sorted(potential_world.country.unique()),
                     value="United States", description="country", style=WIDE),
);
```

```python
# kind: website
# @title Website version: GDP, potential and the old trend for OECD countries (menu)
# one picture per country, joined with a menu (dropdown_figure)
dropdown_figure(
    potential_world_chart,
    "country",
    sorted(potential_world.country.unique()),
    start="United States",
)
```

```python
# kind: model
def output_gap(actual, potential):
    """Short-run output: the percent gap between actual and potential GDP.

    Y~ = 100 (Y / Y-bar - 1)

    Arguments
        actual    : actual GDP, Y
        potential : potential GDP, Y-bar
    Returns
        short-run output, Y~, in percent
    """
    return 100 * (actual / potential - 1)


# Step 1: the gap with each estimate of potential, quarter by quarter
gdp["gap_latest"] = output_gap(gdp.gdp_actual, gdp.gdp_potential_latest)
gdp["gap_2007"] = output_gap(gdp.gdp_actual, gdp.gdp_potential_2007)
# Step 2: the average of each year, and five years of them
gaps = gdp.groupby(gdp.date.dt.year)[["gap_latest", "gap_2007"]].mean()
gaps.loc[[2007, 2009, 2010, 2015, 2017]].round(2)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 6: The growth rate of various money supply measures

```python
# kind: model
# Load the data of Fig. 6: the growth of currency, M1 and M2 over 12 months, by
# month; `.describe()` summarizes each column (count, mean, min, max, ...)
money = pd.read_csv(DATA_URL + "fig14-6.csv", parse_dates=["date"])
money.describe().round(1)
```

```python
# kind: model
# Step 1: the months whose growth compares the new M1 with the old one
broken = (money.date >= "2020-05-01") & (money.date <= "2021-04-01")
print(
    f"M1 growth from May 2020 to April 2021: {money.m1[broken].min():.0f}% "
    f"to {money.m1[broken].max():.0f}%"
)
# Step 2: blank them out: growth across the definition break is not money growth.
# `money.loc[broken, "m1"] = np.nan` replaces the values of column m1 in those
# rows with NaN, "not a number"; Plotly leaves a gap where a value is missing
money.loc[broken, "m1"] = np.nan
# Step 3: the months just before and just after the break
print(
    f"M1 growth in April 2020 and May 2021: "
    f"{money.m1[money.date == '2020-04-01'].iloc[0]:.1f}% and "
    f"{money.m1[money.date == '2021-05-01'].iloc[0]:.1f}%"
)
```

```python
# kind: model
# Readable names for the three measures; they appear in the legend
names = {"currency": "Currency", "m1": "M1", "m2": "M2"}
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, the growth of three money measures
# Step 1: one line per measure
fig = px.line(
    money.rename(columns=names),
    x="date",
    y=list(names.values()),
    color_discrete_sequence=[BLUE, TEAL, GREEN],
    labels={
        "date": "Year",
        "value": "Percent change over 12 months",
        "variable": "Measure",
    },
    title="All three money measures grew fast at the end of 2008 and in 2009",
)
fig.update_traces(line_width=2.5)
# Step 2: the recessions shaded from 1990, and a note on the gap in M1
shade_recessions(fig, "1990-01-01")
fig.add_annotation(
    x="2019-09-01",
    y=28.5,
    text="M1 redefined in May 2020:<br>growth across the break not shown",
    showarrow=False,
    xanchor="right",
    font=dict(size=12),
)
# Step 3: fixed axes, and the legend at the top left
fig.update_layout(
    yaxis=dict(range=[-15, 31], tickvals=[-10, -5, 0, 5, 10, 15, 20, 25, 30]),
    legend_title_text="",
    # a transparent legend, so Bolivia's line shows through it when clicked
    legend=dict(
        x=0.01,
        y=0.99,
        xanchor="left",
        yanchor="top",
        bgcolor="rgba(0,0,0,0)",
    ),
)
# Step 4: Bolivia, in the legend until clicked: the growth of base money and broad
# money (values beyond the fixed axis are off the chart)
base_name = "Bolivia (base money)"
broad_name = "Bolivia (broad money)"
fig.add_trace(bolivia_line(bolivia_series("base_money_growth"), base_name))
# broad money skips the 12 months across a break in the IMF series: a full run of
# months leaves them empty, so the line stops there instead of bridging the gap
broad = bolivia_series("broad_money_growth")
months = pd.date_range(broad.index[0], broad.index[-1], freq="MS")
broad = broad.reindex(months.strftime("%Y-%m-%d"))
fig.add_trace(bolivia_line(broad, broad_name, dash="dash"))
# Bolivia's legend at the bottom, from 2006, where the chart is empty
bolivia_legend(fig, x=0.43, y=0.02)
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# Load the World Bank file: broad money growth by country and year; here the
# last rows of the euro area
money_world = pd.read_csv(DATA_URL + "money_world.csv")
money_world[money_world.country == "Euro area"].tail(3)
```

```python
# kind: model
def money_growth_2009(countries):
    """The rows of the countries picked, and their broad money growth in 2009.

    For the title of Fig. 6 for other countries: the growth of the end-of-year
    stock of broad money over the previous one, in percent.

    Arguments
        countries : the countries to keep, a list or tuple of names
    Returns
        data   : the rows of those countries (empty if none is picked)
        growth : a list of (country, growth in 2009 in percent, or None if no data)
    """
    # Step 1: keep the rows of the countries picked
    data = money_world[money_world.country.isin(countries)]
    # Step 2: each country's growth in 2009, rounded to one decimal. `rows.empty`
    # is true when the filter finds no row: no value for 2009
    growth = []
    for name in countries:
        rows = data[(data.country == name) & (data.year == 2009)]
        if rows.empty:
            growth.append((name, None))
        else:
            # + 0.0 turns a rounded -0.0 into 0.0
            growth.append((name, round(rows.broad_money_growth.iloc[0], 1) + 0.0))
    return data, growth
```

```python
# kind: drawing
# @title Drawing code: Fig. 6 for other countries, broad money growth
# a color for every country that no other country of its region uses
MONEY_COLORS = group_colors(
    sorted(money_world.country.unique()),
    list(region_groups(money_world).values()),
    {"United States": BLUE},
)


def money_world_chart(countries=("United States",)):
    """Growth of broad money over each year, in percent, one line per country.

    Draws Fig. 6 for other countries (inspired by Fig. 14.6 in Jones).

    Arguments
        countries : the countries to draw, a list or tuple of names
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (money_growth_2009)
    data, growth = money_growth_2009(countries)
    if data.empty:
        return go.Figure(layout=dict(title="Pick at least one country"))
    # Step 2: the title names the first three countries. `", ".join(parts[:3])`
    # glues the first three texts of the list into one, with commas between them
    parts = []
    for name, g in growth:
        parts.append(f"{name} no data" if g is None else f"{name} {g:.1f}%")
    title = "Broad money growth in 2009: " + ", ".join(parts[:3])
    title = title + (" ..." if len(parts) > 3 else "")
    # Step 3: one line per country, with a dot for each year
    fig = px.line(
        data,
        x="year",
        y="broad_money_growth",
        color="country",
        color_discrete_map=MONEY_COLORS,
        markers=True,
        labels={
            "year": "Year",
            "broad_money_growth": "Growth over the year (%)",
            "country": "Country",
        },
        title=title,
    )
    fig.add_hline(y=0, line_dash="dash", line_color=GRAY)
    # Step 4: the narrowest of three fixed ranges that holds every value
    y_range = fit_axis(
        data.broad_money_growth.min(),
        data.broad_money_growth.max(),
        [(-15, 31), (-30, 62), (-100, 210)],
    )
    fig.update_layout(
        xaxis_range=[1989, 2026],
        yaxis_range=y_range,
        legend_title_text="",
    )
    return fig
```

```python
# kind: widget
# Fig. 6 for other countries, with a country list (Ctrl or Cmd and click to pick
# several)
interact(
    money_world_chart,
    countries=SelectMultiple(options=sorted(money_world.country.unique()),
                             value=("United States",), rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: broad money growth, one region at a time in the legend
# draw every country, keep the title of the default (the United States), and let
# a region menu fill the legend
fig = money_world_chart(tuple(money_world.country.unique()))
fig.update_layout(title=money_world_chart().layout.title)
legend_menu(fig, shown=["United States"], groups=region_groups(money_world))
# Bolivia waits in the legend under every menu entry
keep_bolivia_in_legend(fig)
```

```python
# kind: model
# Your turn: try it here

```

## Bubbles in stock and home prices

### Fig. 7: The price-earnings ratio in the stock market

```python
# kind: model
# Load the data of Fig. 7: Shiller's price-earnings ratio, by month since 1881
cape = pd.read_csv(DATA_URL + "fig14-7.csv", parse_dates=["date"])
cape.tail(3)
```

```python
# kind: model
def cape_average(since):
    """The months from the year since on, and the average price-earnings ratio.

    The dashed line of Fig. 7: the "normal" level the ratio has tended to return to.

    Arguments
        since : the first year of the average
    Returns
        recent  : the rows from the year since on
        average : the average price-earnings ratio over those months
    """
    # Step 1: `cape.date.dt.year >= since` is true for the months from the year
    # since on
    recent = cape[cape.date.dt.year >= since]
    # Step 2: their average
    average = recent.cape.mean()
    return recent, average
```

```python
# kind: drawing
# @title Drawing code: Fig. 7, the price-earnings ratio and its average
def cape_chart(since=1881):
    """The price-earnings ratio, and its average from the year since to today.

    Draws Fig. 7 (inspired by Fig. 14.7 in Jones).

    Arguments
        since : the first year of the average
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (cape_average)
    recent, average = cape_average(since)
    # Step 2: `px.area` draws a line and fills the area below it.
    # `cape.cape.iloc[-1]` is the last value of the column
    fig = px.area(
        cape,
        x="date",
        y="cape",
        color_discrete_sequence=["#5aa0d8"],
        labels={"date": "Year", "cape": "Price-earnings ratio"},
        title=(
            f"Price-earnings ratio: {cape.cape.iloc[-1]:.1f} in "
            f"{cape.date.iloc[-1]:%b %Y}; average since {since}: {average:.1f}"
        ),
    )
    # Step 3: the average: a dashed line from the year since to today
    fig.add_trace(
        go.Scatter(
            x=[recent.date.iloc[0], cape.date.iloc[-1]],
            y=[average, average],
            mode="lines",
            name=f"Average since {since}",
            line=dict(color=BLUE, width=2, dash="dash"),
        )
    )
    # Step 4: a label at the peaks of 1929 and 1999
    for year in [1929, 1999]:
        top = cape.loc[cape[cape.date.dt.year == year].cape.idxmax()]
        fig.add_annotation(
            x=top.date,
            y=top.cape,
            text=f"{top.date:%b %Y}: {top.cape:.1f}",
            ax=-60,
            ay=-25,
        )
    fig.update_layout(
        yaxis=dict(range=[0, 51], tickvals=[0, 10, 20, 30, 40, 50]),
        showlegend=False,
    )
    return fig
```

```python
# kind: widget
# Fig. 7 with a slider for the first year of the average, in steps of 10 years
interact(
    cape_chart,
    since=IntSlider(value=1881, min=1881, max=2001, step=10,
                    description="average since", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 7 with a precomputed slider for the start of the average
# one picture of Fig. 7 per first year of the average
slider_figure(
    cape_chart,
    "since",
    [1881, 1901, 1951, 1981, 2001],     # the first years
    start=1881,
    label="average since",
)
```

```python
# kind: model
# Each crash: the peak, the trough and the fall of the ratio (peak_to_trough)
for start, end in [("1929-01-01", "1932-12-31"), ("1999-01-01", "2009-12-31")]:
    top, bottom, fall = peak_to_trough(cape, "cape", start, end)
    print(
        f"Peak {top.cape:.1f} ({top.date:%b %Y}), "
        f"trough {bottom.cape:.1f} ({bottom.date:%b %Y}): "
        f"the ratio fell {fall:.0f}%"
    )
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 8: Real home prices in the United States

```python
# kind: model
# Load the data of Fig. 8, and call the index column "price"
homes = pd.read_csv(DATA_URL + "fig14-8.csv", parse_dates=["date"]).rename(
    columns={"real_home_price_1953_100": "price"}
)
# The four boom-and-bust episodes of the menu. A dictionary such as EPISODES
# stores named values: EPISODES[episode] gets the two dates of one episode
EPISODES = {
    "1970s boom": ("1975-01-01", "1984-12-31"),
    "1980s boom": ("1985-01-01", "1997-12-31"),
    "2000s bubble": ("2000-01-01", "2015-12-31"),
    "2020s boom": ("2020-01-01", "2026-12-31"),
}
```

```python
# kind: drawing
# @title Drawing code: Fig. 8, real home prices on a ratio scale
def home_prices(episode="2000s bubble"):
    """Real home prices on a ratio scale, with the peak and the trough of one episode.

    Draws Fig. 8 (inspired by Fig. 14.8 in Jones).

    Arguments
        episode : the episode, one of the names in EPISODES
    Returns
        a Plotly figure
    """
    # Step 1: the peak, the trough and the fall of the episode. The star in
    # `*EPISODES[episode]` unpacks the pair of dates into two arguments, start and end
    peak, trough, fall = peak_to_trough(homes, "price", *EPISODES[episode])
    # Step 2: the index. `log_y=True` gives a ratio scale, on which equal
    # percentage changes look equally tall
    fig = px.line(
        homes,
        x="date",
        y="price",
        log_y=True,
        color_discrete_sequence=[BLUE],
        labels={"date": "Year", "price": "Index, 1953 = 100 (ratio scale)"},
        title=(
            f"{episode}: real home prices fell {fall:.1f}% "
            f"from {peak.date:%b %Y} to {trough.date:%b %Y}"
        ),
    )
    fig.update_traces(line_width=3)
    # Step 3: the peak and the trough, two labeled dots
    fig.add_trace(
        go.Scatter(
            x=[peak.date, trough.date],
            y=[peak.price, trough.price],
            mode="markers+text",
            text=["Peak", "Trough"],
            textposition=["top center", "bottom center"],
            showlegend=False,
            marker=dict(color=TEAL, size=12),
        )
    )
    # Step 4: on a ratio scale, Plotly expects the range in powers of ten:
    # `np.log10(80)` is the power of ten that gives 80
    fig.update_yaxes(
        range=[np.log10(80), np.log10(220)],
        tickvals=[80, 100, 120, 140, 160, 180, 200],
    )
    return fig
```

```python
# kind: widget
# Fig. 8 with a menu for the episode
interact(
    home_prices,
    episode=Dropdown(options=list(EPISODES), value="2000s bubble",
                     description="episode", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 8 with a precomputed slider for the episode
# one picture of Fig. 8 per episode
slider_figure(
    home_prices,
    "episode",
    ["1970s boom", "1980s boom", "2000s bubble", "2020s boom"],
    start="2000s bubble",
    label="episode",
)
```

```python
# kind: model
# Load the BIS file: real home prices (2010 = 100), by country and quarter
homes_world = pd.read_csv(DATA_URL + "house_prices_world.csv", parse_dates=["date"])
homes_world.head(3)
```

```python
# kind: model
def largest_bust(countries):
    """The rows of the countries picked, and the largest bust after a 2000s peak.

    For each country, peak_to_trough finds the fall of real home prices after its
    peak in 2000-2015; we keep the largest of these falls (Fig. 8).

    Arguments
        countries : the countries to keep, a list or tuple of names
    Returns
        data  : the rows of those countries (empty if none is picked)
        worst : (country, peak row, trough row, fall in percent) of the largest
                bust, or None if no country's prices fell
    """
    # Step 1: keep the rows of the countries picked
    data = homes_world[homes_world.country.isin(countries)]
    # no bust found yet
    worst, fall_max = None, 0
    # Step 2: each country's bust in 2000-2015; keep it when it is the largest so far
    for name in countries:
        rows = data[
            (data.country == name)
            & (data.date >= "2000-01-01")
            & (data.date <= "2015-12-31")
        ]
        # a country with no rows in 2000-2015 has no bust to measure
        if not rows.empty:
            peak, trough, fall = peak_to_trough(
                rows, "real_price", "2000-01-01", "2015-12-31"
            )
            if fall > fall_max:
                fall_max = fall
                worst = (name, peak, trough, fall)
    return data, worst
```

```python
# kind: drawing
# @title Drawing code: Fig. 8 for other countries, real home prices
# a color for every country that no other country of its region uses
HOME_COLORS = group_colors(
    sorted(homes_world.country.unique()),
    list(region_groups(homes_world).values()),
    {"United States": BLUE},
)


def home_prices_world(countries=("United States",)):
    """BIS real home prices (2010 = 100, ratio scale) and the largest 2000s bust.

    Draws Fig. 8 for other countries (inspired by Fig. 14.8 in Jones).

    Arguments
        countries : the countries to draw, a list or tuple of names
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (largest_bust), and the title
    data, worst = largest_bust(countries)
    if data.empty:
        return go.Figure(layout=dict(title="Pick at least one country"))
    title = "No fall after a peak in 2000–2015"
    if worst is not None:
        name, peak, trough, fall = worst
        title = (
            f"Largest bust: {name}, real prices fell {fall:.1f}% "
            f"({peak.date:%Y} to {trough.date:%Y})"
        )
    # Step 2: one line per country, on a ratio scale
    fig = px.line(
        data,
        x="date",
        y="real_price",
        color="country",
        log_y=True,
        color_discrete_map=HOME_COLORS,
        labels={
            "date": "Year",
            "real_price": "Index, 2010 = 100 (ratio scale)",
            "country": "Country",
        },
        title=title,
    )
    # Step 3: the narrower of two fixed ranges that holds every value, in powers
    # of ten on the ratio scale
    low, high = fit_axis(
        data.real_price.min(), data.real_price.max(), [(50, 180), (20, 280)]
    )
    fig.update_yaxes(
        range=[np.log10(low), np.log10(high)],
        tickvals=[20, 30, 50, 70, 100, 150, 200, 250],
    )
    fig.update_layout(xaxis_range=["1969-01-01", "2026-12-31"], legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 8 for other countries, with a country list
interact(
    home_prices_world,
    countries=SelectMultiple(options=sorted(homes_world.country.unique()),
                             value=("United States",), rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: real home prices, one region at a time in the legend
# draw every country, keep the title of the default (the United States), and let
# a region menu fill the legend
fig = home_prices_world(tuple(homes_world.country.unique()))
fig.update_layout(title=home_prices_world().layout.title)
legend_menu(fig, shown=["United States"], groups=region_groups(homes_world))
```

```python
# kind: model
# Your turn: try it here

```

## The Fed's balance sheet and forward guidance

### Fig. 9: Financial assets of the Federal Reserve

```python
# kind: model
# Load the data of Fig. 9: the Fed's assets in five layers and in total, by week
assets = pd.read_csv(DATA_URL + "fig14-9.csv", parse_dates=["date"])
assets.tail(3)
```

```python
# kind: model
# Readable names for the five layers; they appear in the legend
names = {
    "long_term_treasuries": "Long-term Treasuries",
    "mbs_agency_debt": "Mortgage-backed securities",
    "short_term_treasuries": "Short-term Treasuries",
    "credit_market_facilities": "Credit-market facilities",
    "lending_and_other": "Lending to banks and other",
}
```

```python
# kind: drawing
# @title Drawing code: Fig. 9, the Fed's assets by type
# Step 1: `px.area` with a list y=[...] stacks one layer per column, in the order
# of the list; with five layers we pass five colors
fig = px.area(
    assets.rename(columns=names),
    x="date",
    y=list(names.values()),
    color_discrete_sequence=["#5aa0d8", TEAL, "#b9d7ef", "#0b4f47", GREEN],
    labels={"date": "Year", "value": "Billions of dollars", "variable": "Asset"},
    title=(
        "The Fed's assets grew tenfold: 0.9 trillion dollars in 2007, "
        "9 trillion in 2022"
    ),
)
# Step 2: a label for each round of purchases, at the top of the stack that week
for text, day in [
    ("QE1", "2009-03-04"),
    ("QE2", "2010-11-03"),
    ("QE3", "2012-09-12"),
    ("Covid-19", "2020-03-18"),
]:
    total = assets.total_assets[assets.date == day].iloc[0]
    fig.add_annotation(x=day, y=total, text=text, ax=-25, ay=-35, font=dict(size=13))
# Step 3: fixed axes with a comma for thousands (tickformat=","), legend top left
fig.update_layout(
    yaxis=dict(
        range=[0, 10000],
        tickvals=[2000, 4000, 6000, 8000, 10000],
        tickformat=",",
    ),
    legend_title_text="",
    legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top"),
)
# Step 4: Bolivia, in the legend until clicked: its central bank's assets in
# percent of GDP, on a hidden axis of their own (y2)
assets_name = "Bolivia (central bank assets, % of GDP, own scale)"
fig.add_trace(bolivia_line(bolivia_series("cb_assets_gdp"), assets_name, yaxis="y2"))
# its axis starts at 0 and reaches twice Bolivia's highest value, so the line stays
# in the lower half, below the legend
top = 2 * bolivia_series("cb_assets_gdp").max()
fig.update_layout(yaxis2=dict(overlaying="y", visible=False, range=[0, top]))
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# Load the BIS file: central bank assets in percent of GDP, by country and quarter
cb_world = pd.read_csv(DATA_URL + "cb_assets_world.csv", parse_dates=["date"])
cb_world.tail(3)
```

```python
# kind: model
# The economy shown at first
CB_BOOK = ("United States",)


def largest_balance_sheet(countries):
    """The rows of the economies picked, and the largest balance sheet (Fig. 9).

    Each central bank's total assets, in percent of its country's GDP.

    Arguments
        countries : the economies to keep, a list or tuple of names
    Returns
        data : the rows of those economies (empty if none is picked)
        top  : the row with the largest assets in percent of GDP (None if empty)
    """
    # Step 1: keep the rows of the economies picked
    data = cb_world[cb_world.country.isin(countries)]
    if data.empty:
        return data, None
    # Step 2: the quarter and the economy with the largest assets relative to GDP
    top = data.loc[data.assets_gdp.idxmax()]
    return data, top
```

```python
# kind: drawing
# @title Drawing code: Fig. 9 for other central banks, assets in percent of GDP
# Step 1: fixed colors for four large central banks, and for every other economy
# a color that no economy shown with it uses
CB_BOOK_COLORS = {
    "United States": BLUE,
    "Euro area": TEAL,
    "Japan": GREEN,
    "United Kingdom": PALETTE[0],
}
# (Bolivia, added later, gets its own red, so the other colors stay the same)
cb_names = sorted(cb_world.country[cb_world.country != "Bolivia"].unique())
CB_COLORS = group_colors(
    cb_names,
    [list(cb_world.country.unique())],
    CB_BOOK_COLORS,
)
CB_COLORS["Bolivia"] = BOLIVIA_COLOR


def cb_assets_chart(countries=CB_BOOK):
    """Central bank total assets in percent of GDP, and the largest of them.

    Draws Fig. 9 for other central banks (inspired by Fig. 14.9 in Jones).

    Arguments
        countries : the economies to draw, a list or tuple of names
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (largest_balance_sheet)
    data, top = largest_balance_sheet(countries)
    if data.empty:
        return go.Figure(layout=dict(title="Pick at least one country"))
    # Step 2: one line per economy
    fig = px.line(
        data,
        x="date",
        y="assets_gdp",
        color="country",
        color_discrete_map=CB_COLORS,
        labels={
            "date": "Year",
            "assets_gdp": "Central bank assets (% of GDP)",
            "country": "Country",
        },
        title=(
            f"Largest balance sheet: {top.country}, "
            f"{top.assets_gdp:.0f}% of GDP in {top.date:%Y}"
        ),
    )
    fig.update_traces(line_width=2.5)
    # Step 3: the narrowest of four fixed ranges that holds the largest value
    fig.update_layout(
        xaxis_range=["1999-07-01", "2026-12-31"],
        legend_title_text="",
        yaxis_range=fit_axis(
            0, data.assets_gdp.max(), [(0, 41), (0, 75), (0, 150), (0, 180)]
        ),
    )
    return fig
```

```python
# kind: widget
# Fig. 9 for other central banks, with a list of economies
interact(
    cb_assets_chart,
    countries=SelectMultiple(options=sorted(cb_world.country.unique()), value=CB_BOOK,
                             rows=8, description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: central bank assets, with every economy in the legend
# draw every economy, keep the title of the default (the United States), and let
# the legend menu show only it at first
fig = cb_assets_chart(tuple(cb_world.country.unique()))
fig.update_layout(title=cb_assets_chart().layout.title)
legend_menu(fig, shown=CB_BOOK)
# Bolivia waits in the legend under every menu entry
keep_bolivia_in_legend(fig)
```

```python
# kind: model
# Step 1: the monthly balance sheet, with the months ("2007-05") as row labels
sheet = pd.read_csv(DATA_URL + "fed_balance_sheet.csv").set_index("month")


def balance_sheet(month):
    """Table 14.1: the Fed's assets and liabilities in one month.

    "Other" is the total minus the items listed, on each side of the balance sheet.

    Arguments
        month : the month, e.g. "2007-05"
    Returns
        the eight lines of the table, in billions of dollars
    """
    row = sheet.loc[month]
    # the assets and the liabilities each add up to the total
    items = {
        "Assets: U.S. Treasuries": row.treasuries,
        "Assets: Mortgage-backed securities": row.mbs,
        "Assets: Other": row.total - row.treasuries - row.mbs,
        "Total assets": row.total,
        "Liabilities: Currency": row.currency,
        "Liabilities: Reserves": row.reserves,
        "Liabilities: Other": row.total - row.currency - row.reserves,
        "Total liabilities": row.total,
    }
    return pd.Series(items)


# Step 2: the table for May 2007, May 2015 and the latest month, next to the
# textbook's numbers; `table.insert(0, name, values)` adds a column at place 0
table = pd.DataFrame({
    "May 2007": balance_sheet("2007-05"),
    "May 2015": balance_sheet("2015-05"),
    sheet.index[-1]: balance_sheet(sheet.index[-1]),
})
table.insert(0, "May 2007, textbook", [790, 0, 116, 906, 814, 7, 85, 906])
table.insert(2, "May 2015, textbook", [2460, 1720, 340, 4520, 1360, 2600, 560, 4520])
table.round(0)
```

```python
# kind: model
# Step 1: total assets in May 2007 and May 2015, and the growth of currency
old, new = table.loc["Total assets", "May 2007"], table.loc["Total assets", "May 2015"]
currency = (
    table.loc["Liabilities: Currency", "May 2015"]
    - table.loc["Liabilities: Currency", "May 2007"]
)
# Step 2: the growth of the balance sheet, and the share paid for with currency
print(
    f"Total 2007 -> 2015: {old:.0f} -> {new:.0f} billion, "
    f"{new / old:.2f} times as large, +{new - old:.0f} billion"
)
print(
    "Share of the expansion paid for with new currency: "
    f"{100 * currency / (new - old):.1f}%"
)
# Step 3: the weekly peak of Fig. 9, against the first week of 2007
print(
    f"Total assets, weekly peak: {assets.total_assets.max():.0f} billion, "
    f"{assets.total_assets.max() / assets.total_assets[0]:.1f} times January 2007"
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 10: The fed funds rate: actual and expected

```python
# kind: model
# Load the data of Fig. 10: the actual rate and one expected path per June
paths = pd.read_csv(DATA_URL + "fig14-10.csv", parse_dates=["date"])
# the actual monthly rate, without the empty months
actual = paths[["date", "fed_funds"]].dropna()
# the path that markets expected in June 2009
paths[["date", "expected_2009_06"]].dropna()
```

```python
# kind: model
def realized_rate(day):
    """The actual fed funds rate in the month of day, as text.

    Arguments
        day : a date, e.g. the last month of a forecast
    Returns
        the rate, e.g. "0.21%", or "not known yet" for months after the data end
    """
    # Step 1: the row of that month. `date.to_period("M")` keeps only the month of
    # a date, so two dates of the same month compare equal
    later = actual[actual.date.dt.to_period("M") == day.to_period("M")]
    # Step 2: `later.empty` is true when the filter found no row
    if later.empty:
        return "not known yet"
    return f"{later.fed_funds.iloc[0]:.2f}%"


def forecast_end(year):
    """The last month of the forecast made in June of year, and its expected rate.

    Arguments
        year : the year of the forecast
    Returns
        end      : the last month of the expected path
        expected : the fed funds rate markets expected for that month, in percent
    """
    # the forecast's path, without the empty months
    path = paths[["date", f"expected_{year}_06"]].dropna()
    # `path.iloc[-1, 1]` picks a cell by position: the last row (-1) of the
    # second column (1)
    return path.date.iloc[-1], path.iloc[-1, 1]
```

```python
# kind: drawing
# @title Drawing code: Fig. 10, one expected path
def add_expected_path(fig, year, chosen):
    """One market forecast, made in June of year: thick if chosen, faint otherwise.

    Part of Fig. 10 (inspired by Fig. 14.10 in Jones).

    Arguments
        fig    : the figure to draw on
        year   : the year of the forecast
        chosen : True for the forecast the slider picks
    Returns
        the forecast's path, a table with the date and the expected rate
    """
    # Step 1: the path, without the empty months
    path = paths[["date", f"expected_{year}_06"]].dropna()
    # Step 2: a faint green dashed line, or a thick one for the chosen forecast
    width, color = 1.5, "rgba(127,178,58,0.45)"
    if chosen:
        width, color = 4, GREEN
    fig.add_trace(
        go.Scatter(
            x=path.date,
            y=path[f"expected_{year}_06"],
            mode="lines",
            name=f"Expected in June {year}",
            line=dict(color=color, width=width, dash="dash"),
        )
    )
    return path
```

```python
# kind: drawing
# @title Drawing code: Fig. 10, the fed funds rate, actual and expected
def expectations_chart(year=2009):
    """The actual fed funds rate, and the paths markets expected each June.

    Draws Fig. 10 (inspired by Fig. 14.10 in Jones).

    Arguments
        year : the year of the forecast to highlight
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the title (forecast_end; realized_rate below)
    end, expected = forecast_end(year)
    # Step 2: the actual rate, a thick blue line
    fig = px.line(
        actual,
        x="date",
        y="fed_funds",
        color_discrete_sequence=[BLUE],
        labels={"date": "Year", "fed_funds": "Percent"},
    )
    fig.update_traces(line_width=3, name="Actual fed funds rate")
    # Step 3: every June forecast, the chosen one thick
    for y in range(2008, 2027):
        add_expected_path(fig, y, y == year)
    # Step 4: a vertical line at the start of forward guidance, and its label
    fig.add_vline(x="2012-01-25", line_color="black", line_width=1)
    fig.add_annotation(
        x="2012-01-25",
        y=5.7,
        text="Jan 2012: the Fed says rates<br>stay low until late 2014",
        xanchor="left",
        ax=30,
        ay=0,
    )
    # Step 5: the title, and fixed axes
    fig.update_layout(
        title=(
            f"June {year}: markets expected {expected:.2f}% for {end:%b %Y}; "
            f"actual: {realized_rate(end)}"
        ),
        showlegend=False,
        xaxis_range=["2007-07-01", "2029-06-30"],
        yaxis=dict(range=[-0.3, 6.2], tickvals=[0, 1, 2, 3, 4, 5, 6]),
    )
    return fig
```

```python
# kind: widget
# Fig. 10 with a slider for the year of the forecast
interact(
    expectations_chart,
    year=IntSlider(value=2009, min=2008, max=2026, step=1,
                   description="forecast made in June", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 10 with a precomputed slider for the year of the forecast
# one picture of Fig. 10 per year of the forecast
slider_figure(
    expectations_chart,
    "year",
    [2008, 2009, 2010, 2011, 2012, 2013, 2015, 2018, 2021, 2022, 2024],
    start=2009,
    label="forecast made in June",
)
```

```python
# kind: model
# Each June forecast of 2009-2015: where it ended, and its error in that month
for year in range(2009, 2016):
    path = paths[["date", f"expected_{year}_06"]].dropna()
    end, expected = path.date.iloc[-1], path.iloc[-1, 1]
    # the actual rate in the forecast's last month
    real = actual[actual.date.dt.to_period("M") == end.to_period("M")].fed_funds.iloc[0]
    print(
        f"June {year}: expected {expected:.2f}% for {end:%b %Y}, actual {real:.2f}%, "
        f"error {expected - real:+.2f} points"
    )
```

```python
# kind: model
# Your turn: try it here

```

## The aftermath: a productivity slowdown?

### Fig. 11: U.S. total factor productivity

```python
# kind: model
# Load the data of Fig. 11: TFP in private business and in manufacturing, by year
tfp = pd.read_csv(DATA_URL + "fig14-11.csv")


def growth_rate(data, column, start, end):
    """Average annual growth in percent from year start to year end.

    g = 100 ln(x_end / x_start) / (end - start)

    Arguments
        data   : a data table with a year column
        column : the column to measure, e.g. "tfp_private_business"
        start  : the first year
        end    : the last year
    Returns
        the average annual growth rate, in percent
    """
    # `data.set_index("year")[column]` makes the years the row labels of the
    # column, so x[2004] is the value of 2004
    x = data.set_index("year")[column]
    # `np.log` is the natural logarithm
    return 100 * np.log(x[end] / x[start]) / (end - start)


# The last year with data in each sector; `.notna()` is true for the filled cells
LAST_PB = tfp.year[tfp.tfp_private_business.notna()].max()
LAST_MFG = tfp.year[tfp.tfp_manufacturing.notna()].max()
print(
    f"Private business 2004-{LAST_PB}: "
    f"{growth_rate(tfp, 'tfp_private_business', 2004, LAST_PB):.2f}% a year"
)
print(
    f"Manufacturing 2004-{LAST_MFG}: "
    f"{growth_rate(tfp, 'tfp_manufacturing', 2004, LAST_MFG):.2f}% a year"
)
```

```python
# kind: drawing
# @title Drawing code: Fig. 11, U.S. total factor productivity
def tfp_chart(start=2004):
    """TFP in private business and manufacturing (2009 = 100, ratio scale).

    Draws Fig. 11 (inspired by Fig. 14.11 in Jones), with the growth rates since
    start in the title and the years since start shaded.

    Arguments
        start : the first year of the growth rates
    Returns
        a Plotly figure
    """
    # Step 1: readable names, and the growth since start in each sector
    names = {
        "tfp_private_business": "Private business sector",
        "tfp_manufacturing": "Manufacturing",
    }
    g_pb = growth_rate(tfp, "tfp_private_business", start, LAST_PB)
    g_mfg = growth_rate(tfp, "tfp_manufacturing", start, LAST_MFG)
    # Step 2: one line per sector, on a ratio scale
    fig = px.line(
        tfp.rename(columns=names),
        x="year",
        y=list(names.values()),
        log_y=True,
        color_discrete_sequence=[BLUE, TEAL],
        labels={"year": "Year", "value": "TFP, 2009 = 100", "variable": "Sector"},
        title=(
            f"TFP growth since {start}: private business {g_pb:.2f}%, "
            f"manufacturing {g_mfg:.2f}% a year"
        ),
    )
    fig.update_traces(line_width=3)
    # Step 3: a light line at the 2009 level, and the years since start shaded
    fig.add_trace(
        go.Scatter(
            x=[1987, LAST_PB],
            y=[100, 100],
            mode="lines",
            name="2009 level",
            showlegend=False,
            line=dict(color="#5aa0d8", width=2),
        )
    )
    fig.add_vrect(x0=start, x1=LAST_PB, fillcolor=GREEN, opacity=0.12, line_width=0)
    # Step 4: fixed axes, in powers of ten on the ratio scale
    fig.update_yaxes(
        range=[np.log10(70), np.log10(122)],
        tickvals=[70, 80, 90, 100, 110, 120],
    )
    fig.update_layout(
        legend_title_text="",
        legend=dict(x=0.99, y=0.02, xanchor="right", yanchor="bottom"),
    )
    # Step 5: Bolivia's TFP (PWT, the whole economy), in the legend until clicked
    tfp_name = "Bolivia (TFP, Penn World Table, whole economy)"
    fig.add_trace(bolivia_line(bolivia_series("tfp_index"), tfp_name))
    return hide_bolivia(fig)
```

```python
# kind: widget
# Fig. 11 with a slider for the first year of the growth rates
interact(
    tfp_chart,
    start=IntSlider(value=2004, min=1987, max=2015, step=1,
                    description="growth since", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 11 with a precomputed slider for the start year
# one picture of Fig. 11 per first year of the growth rates
fig = slider_figure(
    tfp_chart,
    "start",
    [1987, 1995, 2000, 2004, 2010, 2015],     # the first years
    start=2004,
    label="growth since",
)
# Bolivia's line stays in the legend, unclicked, in every step
hide_bolivia_in_slider(fig)
```

```python
# kind: model
# Step 1: load the PWT file, and set each country's TFP to 100 in 2009. `base`
# holds one number per country, its 2009 value, with the country names as row
# labels
tfp_world = pd.read_csv(DATA_URL + "tfp_world.csv")
base = tfp_world[tfp_world.year == 2009].set_index("country").tfp
# `tfp_world.country.map(base)` looks up each row's country in base, so every
# row is divided by its own country's 2009 value
tfp_world["tfp_2009"] = 100 * tfp_world.tfp / tfp_world.country.map(base)
# Step 2: keep the years from 1980: the years of the textbook figure, and more
tfp_world = tfp_world[tfp_world.year >= 1980]
tfp_world.tail(3)
```

```python
# kind: model
def tfp_title(data, countries, start):
    """The title of Fig. 11 for other countries: the fastest and slowest TFP growth.

    Growth from start to 2023, with growth_rate, for each country picked.

    Arguments
        data      : the rows of the countries picked
        countries : the countries picked, a list or tuple of names
        start     : the first year of the growth rates
    Returns
        the title, as text
    """
    # Step 1: the growth of each country with data for start. `growth` is a
    # dictionary country -> growth rate; `start in rows.year.values` is true when
    # the country has data for the year start
    growth, missing = {}, []
    for name in countries:
        rows = data[data.country == name]
        if start in rows.year.values:
            # + 0.0 turns a rounded -0.00 into 0.00
            growth[name] = round(growth_rate(rows, "tfp_2009", start, 2023), 2) + 0.0
        else:
            missing.append(name)
    # Step 2: the fastest and the slowest. `max(growth, key=growth.get)` gives the
    # country with the largest value (`min` the smallest)
    title = f"TFP growth {start}–2023:"
    if growth:
        fast, slow = max(growth, key=growth.get), min(growth, key=growth.get)
        title = title + f" {fast} {growth[fast]:.2f}% a year"
        if slow != fast:
            title = title + f", {slow} {growth[slow]:.2f}%"
    # Step 3: the countries without data for start
    if missing:
        title = title + f" (no {start} data: " + ", ".join(missing) + ")"
    return title
```

```python
# kind: drawing
# @title Drawing code: Fig. 11 for other countries, TFP since 1980
# a color for every country that no other country of its region uses
TFP_COLORS = group_colors(
    sorted(tfp_world.country.unique()),
    list(region_groups(tfp_world).values()),
    {"United States": BLUE},
)


def tfp_world_chart(countries=("United States",), start=2004):
    """PWT TFP (2009 = 100, ratio scale), and its growth from start to 2023.

    Draws Fig. 11 for other countries (inspired by Fig. 14.11 in Jones).

    Arguments
        countries : the countries to draw, a list or tuple of names
        start     : the first year of the growth rates
    Returns
        a Plotly figure
    """
    # Step 1: keep the rows of the countries picked
    data = tfp_world[tfp_world.country.isin(countries)]
    if data.empty:
        return go.Figure(layout=dict(title="Pick at least one country"))
    # Step 2: one line per country, on a ratio scale; the title from tfp_title
    fig = px.line(
        data,
        x="year",
        y="tfp_2009",
        color="country",
        log_y=True,
        color_discrete_map=TFP_COLORS,
        labels={
            "year": "Year",
            "tfp_2009": "TFP, 2009 = 100 (ratio scale)",
            "country": "Country",
        },
        title=tfp_title(data, countries, start),
    )
    # Step 3: the years of the growth rates shaded
    fig.add_vrect(x0=start, x1=2023, fillcolor=GREEN, opacity=0.12, line_width=0)
    # Step 4: the narrowest of three fixed ranges that holds every value
    low, high = fit_axis(
        data.tfp_2009.min(), data.tfp_2009.max(), [(70, 125), (50, 150), (30, 250)]
    )
    fig.update_yaxes(
        range=[np.log10(low), np.log10(high)],
        tickvals=[30, 40, 50, 70, 80, 90, 100, 110, 120, 150, 200, 250],
    )
    fig.update_layout(xaxis_range=[1979, 2024], legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 11 for other countries: a country list, and a slider for the first year
interact(
    tfp_world_chart,
    countries=SelectMultiple(options=sorted(tfp_world.country.unique()),
                             value=("United States",), rows=8,
                             description="countries", style=WIDE),
    start=IntSlider(value=2004, min=1987, max=2015, step=1,
                    description="growth since", style=WIDE),
);
```

```python
# kind: website
# @title Website version: TFP since 1980, one region at a time in the legend
# draw every country with growth since 2004, keep the title of the default (the
# United States), and let a region menu fill the legend
fig = tfp_world_chart(tuple(tfp_world.country.unique()))
fig.update_layout(title=tfp_world_chart().layout.title)
legend_menu(fig, shown=["United States"], groups=region_groups(tfp_world))
# Bolivia waits in the legend under every menu entry
keep_bolivia_in_legend(fig)
```

```python
# kind: model
# Your turn: try it here

```

## The Great Depression in the short-run model

### Fig. 12: The Great Depression in the IS/MP framework

```python
# kind: model
def depression_steps(hike=HIKE, a_crash=A_CRASH, nu=NU):
    """Output, the real rate and inflation at the points A, B, C and D (Figs. 12-13).

    The textbook's worked exercise. B: the Fed raises i, so R = i - pi rises
    (equation 8). C: the crash shifts IS back. D: the slump lowers inflation
    through the Phillips curve, and with i fixed the real rate rises again.

    Arguments
        hike    : the Fed's rate hike, in percentage points
        a_crash : the crash shock, a-bar'
        nu      : the slope of the Phillips curve, nu-bar
    Returns
        a table with one row per point: point, Y, R, pi, and d_pi, the change in
        inflation of Fig. 13
    """
    # Step 1: B: inflation was about zero in the late 1920s; the Fed raises its
    # nominal rate, so the real rate rises
    pi_0 = 0.0
    i = R_BAR + pi_0 + hike
    R_B = real_rate(i, pi_0)
    # Step 2: C: the crash shifts the IS curve back
    Y_C = is_output(R_B, a_crash)
    # Step 3: D: the slump at C lowers inflation (Phillips curve); i stays fixed,
    # so deflation raises the real rate
    pi_D = pi_0 + nu * Y_C
    R_D = real_rate(i, pi_D)
    # Step 4: the four points in a table
    rows = [
        ("A", is_output(R_BAR), R_BAR, pi_0),
        ("B", is_output(R_B), R_B, pi_0),
        ("C", Y_C, R_B, pi_0),
        ("D", is_output(R_D, a_crash), R_D, pi_D),
    ]
    steps = pd.DataFrame(rows, columns=["point", "Y", "R", "pi"])
    # the change in inflation (Fig. 13); + 0.0 turns -0.0 into 0.0
    steps["d_pi"] = nu * steps.Y + 0.0
    return steps


# the four points with the textbook's numbers
depression_steps()
```

```python
# kind: drawing
# @title Drawing code: Figs. 12 and 13, the axes and the IS/MP diagram
# Step 1: the fixed axes of the two diagrams, and the output levels at which we
# draw the curves
DEP_BOX = ([-15.5, 3.5], [-1.5, 12.5])          # Fig. 12: output and the real rate
PC_BOX = ([-15.5, 3.5], [-11.5, 2.5])           # Fig. 13: output and the change in pi
DEP_Y = np.linspace(-15.5, 3.5, 191)
# the title of each step
STEP_NAMES = [
    "A: the late 1920s",
    "B: the Fed raises rates",
    "C: the stock market crash",
    "D: deflation",
]


def draw_depression_ismp(fig, steps, step, a_crash):
    """The IS/MP diagram of Fig. 12, from point A up to step.

    Part of Fig. 12 (adapted from Fig. 14.12 in Jones): IS (and IS' from step C
    on), one MP line per step, and the points up to step.

    Arguments
        fig     : the figure to draw on
        steps   : the table of depression_steps
        step    : the last step to draw, 0 (A) to 3 (D)
        a_crash : the crash shock, a-bar'
    """
    # Step 1: IS' from step C on, and the old IS curve (faded once IS' is there)
    if step >= 2:
        add_curve(fig, DEP_Y, is_rate(DEP_Y, a_crash), "IS′", TEAL, DEP_BOX)
    add_curve(
        fig,
        DEP_Y,
        is_rate(DEP_Y),
        "IS",
        FADED_TEAL if step >= 2 else TEAL,
        DEP_BOX,
    )
    # Step 2: the MP lines up to step: the current one dark, the others faded.
    # `reversed(lines)` goes through the list from the end, so the newest MP line
    # is drawn first and keeps its label
    lines = [("MP", steps.R[0], 0), ("MP′", steps.R[1], 1), ("MP″", steps.R[3], 3)]
    for name, R, first in reversed(lines):
        if first <= step:
            color = BLUE if R == steps.R[step] else FADED_BLUE
            add_curve(fig, DEP_Y, np.full_like(DEP_Y, R), name, color, DEP_BOX)
    # Step 3: the points up to step; D's label bottom left, readable when it meets C
    for s in range(step + 1):
        where = "bottom left" if s == 3 else "top right"
        add_point(fig, steps.Y[s], steps.R[s], steps.point[s], DEP_BOX, where=where)
```

```python
# kind: drawing
# @title Drawing code: Fig. 13, the Phillips curve diagram
def draw_depression_phillips(fig, steps, step, nu):
    """The Phillips curve diagram of Fig. 13, from point A up to step.

    Part of Fig. 13 (adapted from Fig. 14.13 in Jones): the Phillips curve, change
    in pi = nu Y~, and the points up to step.

    Arguments
        fig   : the figure to draw on
        steps : the table of depression_steps
        step  : the last step to draw, 0 (A) to 3 (D)
        nu    : the slope of the Phillips curve, nu-bar
    """
    # Step 1: the Phillips curve, and a dotted line where inflation does not change
    add_curve(fig, DEP_Y, nu * DEP_Y, "Phillips curve", GREEN, PC_BOX)
    fig.add_hline(y=0, line_dash="dot", line_color=GRAY)
    # Step 2: the points up to step; D's label below the curve, clear of C
    for s in range(step + 1):
        where = "bottom right" if s == 3 else "top right"
        add_point(fig, steps.Y[s], steps.d_pi[s], steps.point[s], PC_BOX, where=where)
    # Step 3: a note at the bottom right, away from the curve
    fig.add_annotation(
        x=3.3,
        y=-10.5,
        text=(
            "Below the dotted line, next year's<br>"
            "inflation is lower than this year's"
        ),
        showarrow=False,
        xanchor="right",
        font=dict(size=13),
    )
```

```python
# kind: drawing
# @title Drawing code: Figs. 12 and 13, the Great Depression step by step
def great_depression(step=3, hike=HIKE, a_crash=A_CRASH, nu=NU, diagram="IS/MP"):
    """The Great Depression step by step, in the IS/MP or the Phillips curve diagram.

    Draws Fig. 12 (adapted from Fig. 14.12 in Jones) or Fig. 13 (adapted from
    Fig. 14.13).

    Arguments
        step    : the last step to draw, 0 (A) to 3 (D)
        hike    : the Fed's rate hike, in percentage points
        a_crash : the crash shock, a-bar'
        nu      : the slope of the Phillips curve, nu-bar
        diagram : "IS/MP" (Fig. 12) or "Phillips curve" (Fig. 13)
    Returns
        a Plotly figure
    """
    # Step 1: the four points (depression_steps), and the row of step
    steps = depression_steps(hike, a_crash, nu)
    now = steps.loc[step]
    fig = model_figure()
    if diagram == "IS/MP":
        # Step 2: Fig. 12; the title reports output, the real rate and inflation
        draw_depression_ismp(fig, steps, step, a_crash)
        title = (
            f"{STEP_NAMES[step]}: Ỹ = {now.Y:.1f}%, R = {now.R:.1f}%, "
            f"π = {now.pi:.1f}%"
        )
        model_axes(
            fig,
            title,
            DEP_BOX,
            "Real interest rate, R (%)",
            [-15, -12, -9, -6, -3, 0, 3],
            [0, 2, 4, 6, 8, 10, 12],
        )
    else:
        # Step 3: Fig. 13; the title reports output and the change in inflation
        draw_depression_phillips(fig, steps, step, nu)
        title = (
            f"{STEP_NAMES[step]}: Ỹ = {now.Y:.1f}%, "
            f"change in inflation Δπ = {now.d_pi:.1f} points"
        )
        model_axes(
            fig,
            title,
            PC_BOX,
            "Change in inflation, Δπ (points)",
            [-15, -12, -9, -6, -3, 0, 3],
            [-10, -8, -6, -4, -2, 0, 2],
        )
    return fig
```

```python
# kind: widget
# Fig. 12 with sliders for the step and each shock, and buttons for the diagram.
# `ToggleButtons` shows one button per option, and the function receives the
# text of the chosen button
interact(
    great_depression,
    step=IntSlider(value=3, min=0, max=3, step=1,
                   description="step (0 = A, 3 = D)", style=WIDE),
    hike=FloatSlider(value=3.0, min=0.0, max=4.0, step=0.5,
                     description="Fed's rate hike (points)", style=WIDE),
    a_crash=FloatSlider(value=-3.0, min=-4.0, max=0.0, step=0.5,
                        description="crash shock ā′", style=WIDE),
    nu=FloatSlider(value=0.5, min=0.0, max=0.75, step=0.25,
                   description="Phillips slope ν̄", style=WIDE),
    diagram=ToggleButtons(options=["IS/MP", "Phillips curve"], value="IS/MP",
                          description="diagram"),
);
```

```python
# kind: website
# @title Website version: Fig. 12 with a precomputed slider for the step
# one picture of Fig. 12 per step, in the IS/MP diagram (the default)
slider_figure(
    great_depression,
    "step",
    [0, 1, 2, 3],     # A, B, C and D
    start=3,
    label="step (0 = A, 3 = D)",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 13: The Phillips curve and the Great Depression

```python
# kind: widget
# Fig. 13: the same sliders as Fig. 12, with the Phillips curve diagram selected
interact(
    great_depression,
    step=IntSlider(value=3, min=0, max=3, step=1,
                   description="step (0 = A, 3 = D)", style=WIDE),
    hike=FloatSlider(value=3.0, min=0.0, max=4.0, step=0.5,
                     description="Fed's rate hike (points)", style=WIDE),
    a_crash=FloatSlider(value=-3.0, min=-4.0, max=0.0, step=0.5,
                        description="crash shock ā′", style=WIDE),
    nu=FloatSlider(value=0.5, min=0.0, max=0.75, step=0.25,
                   description="Phillips slope ν̄", style=WIDE),
    diagram=ToggleButtons(options=["IS/MP", "Phillips curve"], value="Phillips curve",
                          description="diagram"),
);
```

```python
# kind: website
# @title Website version: Fig. 13 with a precomputed slider for the step
def phillips_view(step=3):
    """The Phillips curve diagram of great_depression, for the website.

    Draws Fig. 13 (adapted from Fig. 14.13 in Jones) at one step.

    Arguments
        step : the last step to draw, 0 (A) to 3 (D)
    Returns
        a Plotly figure
    """
    # the website slider moves only one argument, so we fix the diagram here
    return great_depression(step=step, diagram="Phillips curve")


# one picture of Fig. 13 per step
slider_figure(
    phillips_view,
    "step",
    [0, 1, 2, 3],     # A, B, C and D
    start=3,
    label="step (0 = A, 3 = D)",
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
pi_prev = 0.0                                  # inflation in period 1 of Fig. 3
for t in [2, 3]:
    Y = (A_HOUSING - B_BAR * F_CRISIS + B_BAR * (R_BAR + pi_prev)) / (1 - B_BAR * NU)
    pi = as_inflation(Y, pi_prev)
    print(f"Period {t}: Y~ = {Y:.1f}%, pi = {pi:.1f}%, equation (10) at this pi: "
          f"{zlb_best_output(pi, A_HOUSING, F_CRISIS):.1f}%")
    pi_prev = pi
print(f"Fig. 3, period 2: Y~ = {crisis_path().Y[2]:.1f}%, pi = {crisis_path().pi[2]:.1f}%")
```

### Data-based problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
spreads_eu = pd.read_csv(DATA_URL + "sovereign_spreads.csv", parse_dates=["date"])
for name in ["Greece", "Ireland", "Italy", "Portugal", "Spain"]:
    rows = spreads_eu[spreads_eu.country == name]
    before = rows[rows.date == "2012-07-01"].spread_germany.iloc[0]
    after = rows[rows.date == "2013-07-01"].spread_germany.iloc[0]
    print(f"{name}: {before:.2f} -> {after:.2f} points, change {after - before:+.2f} ({100 * (after / before - 1):.0f}%)")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
fed_assets = pd.read_csv(DATA_URL + "fig14-9.csv", parse_dates=["date"])
top = fed_assets.loc[fed_assets.total_assets.idxmax()]
later = fed_assets[fed_assets.date >= top.date]
low = later.loc[later.total_assets.idxmin()]
start = fed_assets[fed_assets.date == "2020-03-11"].total_assets.iloc[0]
share = 100 * (top.total_assets - low.total_assets) / (top.total_assets - start)
print(f"Peak: {top.total_assets:,.0f} billion on {top.date:%d %b %Y}")
print(f"Low after the peak: {low.total_assets:,.0f} billion on {low.date:%d %b %Y}")
print(f"11 Mar 2020: {start:,.0f} billion; share of the expansion reversed: {share:.1f}%")
```

```python
# kind: model
months = pd.read_csv(DATA_URL + "fed_balance_sheet.csv").set_index("month")
months["other"] = months.total - months.currency - months.reserves
change = months.loc["2025-12"] - months.loc["2022-04"]
print(change[["total", "currency", "reserves", "other"]].round(0))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
tfp_all = pd.read_csv(DATA_URL + "tfp_world.csv")
rows = []
for name in tfp_all.country.unique():
    data = tfp_all[tfp_all.country == name]
    rows.append({"country": name, "before": growth_rate(data, "tfp", 1995, 2004),
                 "after": growth_rate(data, "tfp", 2004, 2019)})
slow = pd.DataFrame(rows).set_index("country")
slow["change"] = slow.after - slow.before
g7 = ["Canada", "France", "Germany", "Italy", "Japan", "United Kingdom", "United States"]
print(slow.loc[g7].round(2) + 0.0)                 # + 0.0 turns a rounded -0.00 into 0.00
print(f"Slower after 2004: {(slow.change < 0).sum()} of {len(slow)} countries")
print(f"Median growth: {slow.before.median():.2f}% (1995-2004), {slow.after.median():.2f}% (2004-2019)")
print(slow.sort_values("change").head(5).round(2))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
rates = pd.read_csv(DATA_URL + "taylor_world.csv")
rates["inflation"] = rates.core_inflation.fillna(rates.headline_inflation)
rates["gap"] = taylor_rule(rates.inflation, rates.output_gap) - rates.policy_rate
houses = pd.read_csv(DATA_URL + "house_prices_world.csv", parse_dates=["date"])
rows = []
for name in rates.country.unique():
    boom = rates[(rates.country == name) & (rates.year >= 2002) & (rates.year <= 2006)].gap.mean()
    start = houses[(houses.country == name) & (houses.date == "2001-10-01")].real_price
    end = houses[(houses.country == name) & (houses.date == "2006-07-01")].real_price
    if len(start) == 1 and len(end) == 1 and not np.isnan(boom):
        rows.append({"country": name, "policy_gap": boom, "house_growth": 100 * (end.iloc[0] / start.iloc[0] - 1)})
both = pd.DataFrame(rows)
r = both.policy_gap.corr(both.house_growth)
print(both.sort_values("policy_gap").round(1).to_string(index=False))
print(f"{len(both)} economies: correlation {r:.2f}, squared {r ** 2:.2f}")
```

```python
# kind: model
others = both[both.country != "Israel"]
print(f"Without Israel: correlation {others.policy_gap.corr(others.house_growth):.2f}")
```

```python
# kind: model
for name in ["Germany", "Spain"]:
    start = houses[(houses.country == name) & (houses.date == "2001-10-01")].real_price.iloc[0]
    end = houses[(houses.country == name) & (houses.date == "2006-07-01")].real_price.iloc[0]
    print(f"{name}: real home prices {100 * (end / start - 1):+.1f}%")
```

### Modeling problems

```python
# kind: widget
interact(housing_crisis, a_new=fixed(-2.0),
         f=FloatSlider(value=4.0, min=0.0, max=5.0, step=0.5, description="financial friction f̄ (points)", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
R_ff = R_BAR + A_HOUSING / B_BAR                 # the Fed's cut of Fig. 2: 0 percent
for month, f in [("October 2008", 3.76), ("December 2009", 0.53)]:
    print(f"{month}: f = {f:.2f}, output at D = {is_output(borrowing_rate(R_ff, f), A_HOUSING):.2f}%")
```

```python
# kind: widget
interact(crisis_asad,
         t=IntSlider(value=1, min=1, max=15, step=1, description="period t", style=WIDE),
         a=fixed(-2.0), f=fixed(4.0),
         m=FloatSlider(value=1.0, min=1.0, max=2.0, step=0.25, description="policy response m̄", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for m in [1.0, 2.0]:
    path = crisis_path(m=m)
    close = path[(path.period >= 1) & (path.Y.abs() < 1)].period.iloc[0]
    pi_C = PI_BAR + (A_HOUSING - B_BAR * F_CRISIS) / (B_BAR * m)          # equation (6)
    i_1 = R_BAR + path.pi[1] + m * (path.pi[1] - PI_BAR)                 # equation (9) with x = 0
    print(f"m = {m:.0f}: Y1 = {path.Y[1]:.2f}%, pi1 = {path.pi[1]:.2f}%, pi_C = {pi_C:.2f}%, "
          f"within 1% in period {close}, total {path.Y[1:].sum():.2f}, i in period 1 = {i_1:+.2f}%")
```

```python
# kind: widget
interact(great_depression,
         step=IntSlider(value=3, min=0, max=3, step=1, description="step (0 = A, 3 = D)", style=WIDE),
         hike=fixed(3.0), a_crash=fixed(-3.0),
         nu=FloatSlider(value=0.5, min=0.0, max=0.75, step=0.05, description="Phillips slope ν̄", style=WIDE),
         diagram=ToggleButtons(options=["IS/MP", "Phillips curve"], value="IS/MP", description="diagram"));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for nu in [0.0, 0.25, 0.5, 0.75]:
    point_D = depression_steps(nu=nu).loc[3]
    first = (A_HOUSING - B_BAR * F_CRISIS) / (1 + B_BAR * M_BAR * nu)     # equation (5), period 1
    share = 1 / (1 + B_BAR * M_BAR * nu)                                 # equation (7)
    print(f"nu = {nu:.2f}: frozen rate, Y~ at D = {point_D.Y:.1f}%;  "
          f"with the rule, first year Y~ = {first:.2f}%, gap left each year {share:.2f}")
```
