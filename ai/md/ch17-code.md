# Code: 17. Investment

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch17-investment.html

## Learning goals

## Model overview

### Investment and the user cost of capital

### Taxes and the user cost

### From desired capital to investment

### The stock market: pricing a share

### Tobin's q: the stock market and investment

### Housing: the arbitrage equation for a house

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
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch17/"
```

```python
# kind: folded
# @title Helper for the website versions (run this cell; you do not need to read it)
def slider_figure(make_figure, name, values, start, label=None):
    """Join precomputed versions of a figure with one slider (the website cannot run Python).

    Arguments
        make_figure : the function that draws the figure, e.g. desired_capital_diagram
        name        : the argument the slider moves, e.g. "R"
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
```

### The model as functions

```python
# kind: model
# The constants and the four functions of the firm's choice of capital.
# Names in capitals, such as `A_BAR`, are constants that we set once and reuse.
# illustrative productivity A-bar and labor L: the baseline desired capital is K = 1
A_BAR, L_BAR = 0.3, 1.0


# `def` creates a function. Its inputs are the arguments in parentheses.
# `gpk=0.0` gives gpk a default value, used whenever we do not pass one.
# The text in triple quotes describes the function.
def user_cost(R, d, gpk=0.0, tau=0.0):
    """User cost of capital, uc.

    Equation (2), or (3) with a tax:  uc = (R + d - gpk) / (1 - tau)

    Arguments
        R   : real interest rate
        d   : depreciation rate, d-bar
        gpk : expected capital gain, the change in p_k over p_k (0 unless we pass one)
        tau : corporate tax rate (0 in the basic model)
    Returns
        the user cost of capital, uc
    """
    # `return` gives back the result: interest plus wear and tear minus the
    # capital gain, divided by the share of profits the firm keeps
    return (R + d - gpk) / (1 - tau)


def mpk(K, A=A_BAR, L=L_BAR):
    """Marginal product of capital, MPK.

    Equation (4):  MPK = (1/3) A (L/K)^(2/3)

    Arguments
        K : capital
        A : productivity, A-bar
        L : labor
    Returns
        the marginal product of capital, MPK
    """
    # `**` means "to the power of"; K may also be a whole array of capital stocks
    return A / 3 * (L / K) ** (2 / 3)


def desired_capital(uc, A=A_BAR, L=L_BAR):
    """Desired capital stock, where MPK equals the user cost.

    Equation (5):  K-desired = L (A / (3 uc))^(3/2)

    Arguments
        uc : user cost of capital
        A  : productivity, A-bar
        L  : labor
    Returns
        the desired capital stock, K-desired
    """
    # equation (4) set equal to uc and solved for K
    return L * (A / (3 * uc)) ** (3 / 2)


def investment_rate(uc, g_K=0.02, d=0.08):
    """Investment rate of a firm that keeps its desired capital, I/Y.

    Equation (7):  I/Y = (g_K + d) / (3 uc)

    Arguments
        uc  : user cost of capital
        g_K : growth rate of capital
        d   : depreciation rate, d-bar
    Returns
        the investment rate, I/Y
    """
    # new capital (g_K) plus replacement (d), divided by Y/K = 3 uc, equation (6)
    return (g_K + d) / (3 * uc)
```

```python
# kind: model
def stock_price(dividend, R, g=0.0):
    """Price of a share, p_s: the present value of its dividends.

    Equation (9):  p_s = dividend / (R - g)

    Arguments
        dividend : this year's dividend
        R        : real interest rate
        g        : growth rate of the dividend (0 unless we pass one)
    Returns
        the price of the share, p_s
    """
    # the dividend, discounted at the interest rate less the dividend's growth
    return dividend / (R - g)


def pe_ratio(payout, R, g):
    """Price-earnings ratio of a share.

    Equation (10):  p_s / earnings = (dividend / earnings) / (R - g)

    Arguments
        payout : the payout ratio, dividend / earnings
        R      : real interest rate
        g      : growth rate of the dividend
    Returns
        the price-earnings ratio, p_s / earnings
    """
    # equation (9) divided by earnings
    return payout / (R - g)


def tobin_q(K, R=0.02, d=0.08, A=A_BAR):
    """Tobin's q of a firm that owns only capital.

    Equation (12):  q = (MPK - d) / R

    Arguments
        K : the firm's capital
        R : real interest rate
        d : depreciation rate, d-bar
        A : productivity, A-bar
    Returns
        Tobin's q: the market value of the firm over the cost of its capital
    """
    # the return per unit of capital net of wear and tear, priced as a share with g = 0
    return (mpk(K, A) - d) / R
```

### Checking the key results

```python
# kind: model
# Check 1: the user cost without and with a 35% tax, and the arbitrage equation
# Step 1: the user cost, equations (2) and (3), and desired capital, equation (5)
uc_base = user_cost(R=0.02, d=0.08)
uc_tax = user_cost(R=0.02, d=0.08, tau=0.35)
K_base, K_tax = desired_capital(uc_base), desired_capital(uc_tax)

# Step 2: show the user costs. An f-string, f"... {value:.1%}", puts a value into
# the text; ":.1%" shows a share as a percentage with one decimal (0.1 is 10.0%).
print(f"User cost, no tax (equation 2):       {uc_base:.1%}")
print(f"User cost, 35% tax (equation 3):      {uc_tax:.1%}")
# Step 3: at desired capital, the bank and the machine pay the same (":.4f" shows
# four decimals); with the tax, the firm keeps only (1 - tau) of MPK
print(f"No tax:  bank pays R = 0.0200, capital pays MPK - d = {mpk(K_base) - 0.08:.4f}")
print(f"Tax:     bank pays R = 0.0200, capital pays (1 - tau) MPK - d = {(1 - 0.35) * mpk(K_tax) - 0.08:.4f}")
# Step 4: a capital gain lowers the user cost, a capital loss raises it
print(f"A capital gain of 2%: user cost {user_cost(0.02, 0.08, gpk=0.02):.1%}; a loss of 4%: {user_cost(0.02, 0.08, gpk=-0.04):.1%}")
```

```python
# kind: model
# Check 2: desired capital, the output-capital ratio and the elasticity -3/2
# Step 1: output at desired capital, Y = A K^(1/3) L^(2/3)
Y_base = A_BAR * K_base ** (1 / 3) * L_BAR ** (2 / 3)
# Step 2: MPK equals uc there (equation 5), and Y/K equals 3 uc (equation 6)
print(f"Desired capital K = {K_base:.3f}, MPK there = {mpk(K_base):.4f}, user cost = {uc_base:.4f}")
print(f"Y/K = {Y_base / K_base:.4f}   and   3 x uc = {3 * uc_base:.4f}")
# Step 3: desired capital with a 1% higher user cost; ":+.3f" also shows the sign
change_K = desired_capital(uc_base * 1.01) / K_base - 1
print(f"1% higher user cost: desired capital changes by {100 * change_K:+.3f}%   (elasticity -1.5)")
# Step 4: a 35% tax multiplies desired capital by (1 - tau)^(3/2)
print(f"35% tax: K falls by the factor {K_tax / K_base:.4f}   and   0.65^(3/2) = {0.65 ** 1.5:.4f}")
```

```python
# kind: model
# Check 3: the investment rate from the accumulation equation and from equation (7).
# `for tau in [0.0, 0.35]` runs the indented lines once for each tax rate in the list.
for tau in [0.0, 0.35]:
    # Step 1: the firm holds its desired capital at this tax rate
    uc = user_cost(0.02, 0.08, tau=tau)
    K_now = desired_capital(uc)
    # Step 2: the investment that grows capital by 2%, and output (L = 1)
    K_next = 1.02 * K_now                          # capital grows at g_K = 2 percent
    # accumulation equation K_next = I + (1 - d) K_now, solved for investment
    I = K_next - (1 - 0.08) * K_now
    Y = A_BAR * K_now ** (1 / 3)
    # Step 3: compare I/Y with equation (7)
    print(f"tau = {tau:.2f}: I/Y = {I / Y:.4f} (accumulation), {investment_rate(uc):.4f} (equation 7)")
```

```python
# kind: model
# The investment rate of equation (7) for three depreciation rates, with R = g_K = 2%
for d in [0.05, 0.08, 0.12]:
    print(f"d = {d:.2f}: I/Y = {investment_rate(user_cost(0.02, d), g_K=0.02, d=d):.4f}")
```

```python
# kind: model
# Check 4: the price of a share as the sum of its discounted dividends
# Step 1: the first dividend (dollars), the interest rate and the dividend's growth
D, R, g = 3.0, 0.05, 0.02
pv = 0.0                                           # the running total starts at zero

# Step 2: add up 2,000 years of dividends. `range(1, 2001)` counts 1, 2, ..., 2000,
# and `pv = pv + ...` adds one more term to the running total each year.
for t in range(1, 2001):
    # the dividend of year t, discounted to today
    pv = pv + D * (1 + g) ** (t - 1) / (1 + R) ** t
print(f"Sum of discounted dividends: {pv:.4f}   equation (9): {stock_price(D, R, g):.4f}")
print(f"No growth: {stock_price(D, R):.2f} dollars")

# Step 3: next year's price from the arbitrage equation, R p = dividend + change in p
p_now = stock_price(D, R, g)
p_next = (1 + R) * p_now - D
print(f"Price growth implied by arbitrage: {p_next / p_now - 1:.4f}   dividend growth g = {g:.4f}")
# Step 4: the P/E ratio of equation (10) when half of earnings is paid out
print(f"Model P/E ratio with a payout of 0.5: {pe_ratio(0.5, R, g):.1f}")
```

```python
# kind: model
# Check 5: Tobin's q, from the firm's market value and from equation (12),
# for a firm below, at and above its desired capital of 1
for K_firm in [0.5, 1.0, 1.2]:
    # the dividend (MPK - d) K, priced with equation (9) and g = 0
    V = (mpk(K_firm) - 0.08) * K_firm / 0.02
    print(f"K = {K_firm:.1f}: MPK = {mpk(K_firm):.4f}, V = {V:.3f}, q = V/K = {V / K_firm:.3f}, "
          f"equation (12): {tobin_q(K_firm):.3f}")
```

```python
# kind: model
# Check 6: the cottage's price, equation (13), and both sides of the arbitrage equation
# Step 1: rent (dollars a year), R, d-bar, tau, x-bar and expected price growth
rent, R, d, tau, x, gp = 6000, 0.04, 0.02, 0.3, 0.2, 0.02
P = rent / (tau * x * R + (1 - tau) * R + d - gp)  # equation (13)
# Step 2: the return from keeping the down payment in the bank
bank = R * x * P
# the return from buying the house: rent, minus wear and tear, plus the price
# gain, minus the after-tax interest on the mortgage
house = rent - d * P + gp * P - R * (1 - tau) * (1 - x) * P
# Step 3: show them; ":,.0f" adds thousands separators and shows no decimals
print(f"House price: {P:,.0f} dollars")
print(f"Bank: {bank:,.2f} dollars   House: {house:,.2f} dollars")
```

### Drawing tools

```python
# kind: folded
# @title Drawing tools: an empty diagram, and line names that never overlap
# the fixed axes of Figs. 1 and 2
K_RANGE, RETURN_RANGE = [0, 3], [0, 0.4]


def capital_figure(title):
    """An empty diagram: capital across, the return per unit of capital (percent) up.

    Arguments
        title : the chart's title
    Returns
        an empty Plotly figure with the fixed axes of Figs. 1 and 2
    """
    # `go.Figure()` starts an empty chart; the other tools add its lines
    fig = go.Figure()
    # fixed axes and no legend: every line carries its name on the plot
    fig.update_layout(title=title, showlegend=False,
                      xaxis=dict(title="Capital, K", range=K_RANGE, tickvals=[0.5, 1, 1.5, 2, 2.5, 3],
                                 zeroline=False),
                      yaxis=dict(title="Return per unit of capital", range=RETURN_RANGE,
                                 tickvals=[0, 0.1, 0.2, 0.3, 0.4], tickformat=".0%", zeroline=False))
    return fig


def add_label(fig, x, y, text, color, xanchor="left"):
    """Write a line's name at (x, y), unless another name already sits within 2 points of it.

    Arguments
        fig     : the figure to write on
        x, y    : where the name goes
        text    : the name
        color   : its color, e.g. BLUE
        xanchor : "left" or "right": which end of the name sits at x
    """
    # Step 1: a `for` loop over `fig.layout.annotations` looks at every name already
    # written (`abs` is the absolute value). If one is close, a bare `return` leaves
    # the function early, without writing this name.
    for old in fig.layout.annotations:
        if old.showarrow is False and abs(old.x - x) < 0.5 and abs(old.y - y) < 0.02:
            return
    # Step 2: no name close by: write this one
    fig.add_annotation(x=x, y=y, text=text, showarrow=False, xanchor=xanchor, yanchor="bottom",
                       font=dict(color=color, size=14))
```

```python
# kind: folded
# @title Drawing tools: the MPK curve, a user-cost line, a point and an arrow
def add_mpk(fig, A=A_BAR):
    """Draw the MPK curve of equation (4) and write its name next to its top-left end.

    Arguments
        fig : the figure to draw on
        A   : productivity, A-bar
    """
    # Step 1: `np.linspace(0.05, K_max, 300)` gives 300 evenly spaced capital stocks,
    # up to the right end of the x-axis, which `fig.layout.xaxis.range[1]` reads
    K_max = fig.layout.xaxis.range[1]
    K = np.linspace(0.05, K_max, 300)
    # `mpk` works on a whole array at once, so one call gives the whole curve
    MPK = mpk(K, A)
    # Step 2: keep the part inside the axes. `MPK <= RETURN_RANGE[1]` is True or False
    # for each point; `K[inside]` keeps the points where it is True.
    inside = MPK <= RETURN_RANGE[1]
    # `add_trace` adds one line to the chart
    fig.add_trace(go.Scatter(x=K[inside], y=MPK[inside], mode="lines", name="MPK",
                             line=dict(color=BLUE, width=3)))
    # Step 3: the name, next to the first point inside the axes (`[0]` is the first)
    add_label(fig, K[inside][0] + 0.05, MPK[inside][0] - 0.03, "MPK = (A/3)·(L/K)<sup>2/3</sup>", BLUE)


def add_level(fig, uc, label, color, dash="solid"):
    """Draw a flat user-cost line at the height uc and write its name at its right end.

    Arguments
        fig   : the figure to draw on
        uc    : the user cost, the height of the line
        label : the line's name
        color : its color, e.g. TEAL
        dash  : "solid" or "dash"
    """
    # Step 1: a flat line across the whole x-axis
    K_max = fig.layout.xaxis.range[1]
    fig.add_trace(go.Scatter(x=[0, K_max], y=[uc, uc], mode="lines", name=label,
                             line=dict(color=color, width=3, dash=dash)))
    # Step 2: its name, at the right end
    add_label(fig, K_max, uc, label, color, xanchor="right")


def add_point(fig, K, uc, label, anchor="left"):
    """Mark (K, uc) with a dot and a dashed guide down to the x-axis, labelled next to the guide.

    Arguments
        fig    : the figure to draw on
        K, uc  : the capital stock and the user cost at the point
        label  : the text next to the guide, e.g. "K<sup>desired</sup>"
        anchor : "left" or "right": the side of the guide the text sits on
    """
    # Step 1: the dashed guide, from the x-axis up to the point
    fig.add_trace(go.Scatter(x=[K, K], y=[0, uc], mode="lines", hoverinfo="skip",
                             line=dict(color="black", width=1, dash="dash")))
    # Step 2: the dot, and the label at the foot of the guide
    fig.add_trace(go.Scatter(x=[K], y=[uc], mode="markers", name=label,
                             marker=dict(color="black", size=11)))
    fig.add_annotation(x=K, y=0, text=label, showarrow=False, xanchor=anchor, yanchor="bottom",
                       font=dict(size=14))


def add_arrow(fig, x0, y0, x1, y1, text=""):
    """Draw an arrow from (x0, y0) to (x1, y1), with an optional text at its tail.

    Nothing is drawn if the two points almost coincide.

    Arguments
        fig    : the figure to draw on
        x0, y0 : the tail of the arrow
        x1, y1 : its head
        text   : the text at the tail ("" for none)
    """
    # draw it only if the two points are visibly apart
    if abs(x1 - x0) > 0.03 or abs(y1 - y0) > 0.005:
        fig.add_annotation(x=x1, y=y1, ax=x0, ay=y0, xref="x", yref="y", axref="x", ayref="y", text=text,
                           showarrow=True, arrowhead=3, arrowwidth=2, arrowcolor="black")
```

## How firms choose their capital stock

### Fig. 1: How much should a firm invest?

```python
# kind: model
def desired_capital_point(R, d, gpk, A, K0):
    """The user cost, desired capital, and the investment that reaches it (Fig. 1).

    Equations (2) and (5), then the capital accumulation equation K_1 = I + (1 - d) K0:
    investment = K-desired - (1 - d) K0

    Arguments
        R   : real interest rate, R
        d   : depreciation rate, d-bar
        gpk : expected capital gain, the change in p_k over p_k
        A   : productivity, A-bar
        K0  : the firm's starting capital, K0
    Returns
        uc         : the user cost of capital, equation (2)
        K_star     : the desired capital stock, where MPK equals uc (equation 5)
        investment : this year's investment that reaches K_star next year
    """
    uc = user_cost(R, d, gpk)
    K_star = desired_capital(uc, A)
    # investment that reaches K_star next year (capital accumulation)
    investment = K_star - (1 - d) * K0
    return uc, K_star, investment
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, how much should a firm invest?
def desired_capital_diagram(R=0.02, d=0.08, gpk=0.0, A=A_BAR, K0=0.5):
    """The firm's diagram: the MPK curve and the flat user-cost line.

    Draws Fig. 1 (adapted from Fig. 17.1 in Jones): the desired capital stock where the
    two lines cross, and an arrow from the starting capital K0 to it.

    Arguments
        R   : real interest rate, R
        d   : depreciation rate, d-bar
        gpk : expected capital gain, the change in p_k over p_k
        A   : productivity, A-bar
        K0  : the firm's starting capital, K0
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (desired_capital_point)
    uc, K_star, investment = desired_capital_point(R, d, gpk, A, K0)
    # `round(x, 2)` rounds to two decimals; + 0.0 turns a rounded -0.0 into 0.0,
    # so the title never shows "-0.00"
    I = round(investment, 2) + 0.0

    # Step 2: an empty diagram with fixed axes; the title reports the user cost,
    # K desired and the investment from K0
    fig = capital_figure(
        f"User cost {uc:.1%}  |  desired capital {K_star:.2f}  |  "
        f"investment from K0 = {K0:.1f}: {I:+.2f}"
    )
    # `if K_star > 2.6:` runs the indented line only when the condition is true:
    # with a very low user cost, `update_xaxes` widens the x-axis so that K desired
    # stays on it, and `tickvals=None` lets Plotly choose the tick marks
    if K_star > 2.6:
        fig.update_xaxes(range=[0, 1.15 * K_star], tickvals=None)

    # Step 3: the MPK curve, the teal user-cost line and the point where they cross
    add_mpk(fig, A)
    add_level(fig, uc, f"R + d − Δp/p = {uc:.1%}", TEAL)
    add_point(fig, K_star, uc, "K<sup>desired</sup>")
    # the arrow on the x-axis, from K0 to K desired
    add_arrow(fig, K0, 0.03, K_star, 0.03, text="K<sub>0</sub>")
    return fig
```

```python
# kind: widget
# Fig. 1 with sliders. `interact` turns each argument of desired_capital_diagram
# into a slider, and draws the figure again every time you move one. The `;` at
# the end only hides an extra line of text.
interact(
    desired_capital_diagram,
    R=FloatSlider(value=0.02, min=0.01, max=0.08, step=0.01,
                  description="interest rate R", style=WIDE),
    d=FloatSlider(value=0.08, min=0.05, max=0.15, step=0.01,
                  description="depreciation rate d", style=WIDE),
    gpk=FloatSlider(value=0.0, min=-0.04, max=0.04, step=0.01,
                    description="capital gain Δp/p", style=WIDE),
    A=FloatSlider(value=0.3, min=0.15, max=0.45, step=0.05,
                  description="productivity A", style=WIDE),
    K0=FloatSlider(value=0.5, min=0.1, max=2.5, step=0.1,
                   description="starting capital K0", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 1 with a precomputed slider for the interest rate
# one picture of Fig. 1 per value of R; the slider shows one at a time
slider_figure(
    desired_capital_diagram,
    "R",
    [0.01, 0.02, 0.03, 0.04, 0.05, 0.06],     # the values of R
    start=0.02,
    label="interest rate R",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 2: An increase in the corporate income tax

```python
# kind: model
def tax_effect(tau, R, d):
    """The user cost and desired capital without and with a corporate tax (Fig. 2).

    Equations (2) and (3), then (5):  uc = (R + d) / (1 - tau)

    Arguments
        tau : corporate income tax rate, tau
        R   : real interest rate, R
        d   : depreciation rate, d-bar
    Returns
        uc0, uc1 : the user cost without and with the tax
        K0, K1   : the desired capital stock without and with the tax
    """
    # the user cost without the tax (equation 2) and with it (equation 3)
    uc0, uc1 = user_cost(R, d), user_cost(R, d, tau=tau)
    # desired capital, where MPK equals each user cost (equation 5)
    K0, K1 = desired_capital(uc0), desired_capital(uc1)
    return uc0, uc1, K0, K1
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, an increase in the corporate income tax
def corporate_tax_diagram(tau=0.35, R=0.02, d=0.08):
    """The firm's diagram before and after a corporate income tax.

    Draws Fig. 2 (adapted from Fig. 17.2 in Jones): the user-cost line shifts up, and
    the desired capital stock falls.

    Arguments
        tau : corporate income tax rate, tau
        R   : real interest rate, R
        d   : depreciation rate, d-bar
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (tax_effect)
    uc0, uc1, K0, K1 = tax_effect(tau, R, d)

    # Step 2: an empty diagram; the title reports both user costs, both capital
    # stocks and the change of desired capital in percent
    fig = capital_figure(
        f"User cost {uc0:.1%} → {uc1:.1%}  |  "
        f"desired capital {K0:.2f} → {K1:.2f} ({K1 / K0 - 1:+.0%})"
    )
    # Step 3: the MPK curve, the new user-cost line, and the old one, dashed
    add_mpk(fig)
    add_level(fig, uc1, f"τ = {tau:.0%}: {uc1:.1%}", TEAL)
    add_level(fig, uc0, f"τ = 0: {uc0:.1%}", GRAY, dash="dash")
    # Step 4: the two desired capital stocks, and two arrows
    add_point(fig, K0, uc0, "K<sup>initial</sup>")
    add_point(fig, K1, uc1, "K<sup>desired</sup>", anchor="right")
    add_arrow(fig, 0.06, uc0, 0.06, uc1)          # the user cost shifts up
    add_arrow(fig, K0, 0.06, K1, 0.06)            # desired capital falls
    return fig
```

```python
# kind: widget
# Fig. 2 with a button. `interact_manual` works like `interact`, but adds a button:
# nothing is redrawn until you press it. `.options(manual_name=...)` sets the text
# on the button.
introduce = interact_manual.options(manual_name="Introduce the tax!")
introduce(
    corporate_tax_diagram,
    tau=FloatSlider(value=0.35, min=0.0, max=0.5, step=0.05,
                    description="corporate tax rate τ", style=WIDE),
    R=FloatSlider(value=0.02, min=0.01, max=0.06, step=0.01,
                  description="interest rate R", style=WIDE),
    d=FloatSlider(value=0.08, min=0.05, max=0.12, step=0.01,
                  description="depreciation rate d", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 2 with a precomputed slider for the corporate tax rate
# one picture of Fig. 2 per tax rate; 0.21 and 0.35 are the U.S. rates after and
# before 2018
slider_figure(
    corporate_tax_diagram,
    "tau",
    [0.0, 0.1, 0.2, 0.21, 0.3, 0.35, 0.4, 0.5],     # the values of tau
    start=0.35,
    label="corporate tax rate τ",
)
```

```python
# kind: model
# How many years with no investment take capital down to its new desired level?
# Step 1: desired capital without and with the 35% tax (equations 2, 3 and 5)
K_initial = desired_capital(user_cost(0.02, 0.08))
K_target = desired_capital(user_cost(0.02, 0.08, tau=0.35))
# Step 2: a `while` loop repeats its indented lines as long as its condition is
# true. Each pass is one year in which capital shrinks by the depreciation rate,
# and `years += 1` adds one to the counter
K, years = K_initial, 0
while K > K_target:
    K = (1 - 0.08) * K          # no new investment: capital accumulation with I = 0
    years += 1
# Step 3: show the result
print(
    f"Capital falls from {K_initial:.2f} to {K_target:.2f}: "
    f"{years} years with no investment at all"
)
```

```python
# kind: model
# The long-run investment rate I/Y of equation (7), without and with a 35% tax
s_before = investment_rate(user_cost(0.02, 0.08))
s_after = investment_rate(user_cost(0.02, 0.08, tau=0.35))
print(f"Investment rate I/Y without the tax: {s_before:.1%}")
# the ratio of the two rates is 1 - tau: I/Y is inversely proportional to uc
print(
    f"Investment rate I/Y with a 35% tax:  {s_after:.1%}  "
    f"(a fall by the factor 1 - tau = {s_after / s_before:.2f})"
)
```

```python
# kind: model
# Load the two tables. `pd.read_csv` reads a data file into a DataFrame, a table
# with named columns, and `.head()` shows its first rows.
taxes = pd.read_csv(DATA_URL + "corporate_tax.csv")    # OECD rates since 2000
book = pd.read_csv(DATA_URL + "table17-1-book.csv")    # Table 17.1 as printed
taxes.head()
```

```python
# kind: model
def tax_table(year=2022):
    """Table 17.1 for one year: tax rates and user costs.

    The U.S. user cost is fixed at 10 percent, which gives the user cost before taxes,
    10 (1 - tau_US) percent; each country's user cost is that number divided by
    1 - tau, as in equation (3).

    Arguments
        year : the year of the OECD tax rates, 2000 to 2026
    Returns
        a table with one row per country: the textbook's columns and this year's
    """
    # Step 1: the rows of one year. `taxes[taxes.year == year]` keeps only the rows
    # where the condition is true, and `.copy()` makes them a new table to which we
    # can add a column
    table = taxes[taxes.year == year].copy()
    # Step 2: the U.S. tax rate as a share (`.iloc[0]` takes the first value), and
    # the user cost before taxes
    tau_us = table[table.country == "United States"].cit_rate.iloc[0] / 100
    uc_no_tax = 0.10 * (1 - tau_us)
    # Step 3: each country's user cost, in percent: equation (3)
    table["user_cost"] = 100 * uc_no_tax / (1 - table.cit_rate / 100)
    # Step 4: `book.merge(..., on="country")` joins the two tables by matching the
    # country names, like a lookup in a spreadsheet
    table = book.merge(table[["country", "cit_rate", "user_cost"]], on="country")
    # Step 5: readable column names, and one decimal
    names = {
        "book_rate": "tax rate, book",
        "cit_rate": f"tax rate, {year}",
        "book_user_cost": "user cost, book",
        "user_cost": f"user cost, {year}",
    }
    return table.rename(columns=names).round(1)


# the table for 2022
table_2022 = tax_table(2022)
table_2022
```

```python
# kind: model
# The countries whose 2022 rate differs from the textbook's by more than 0.05 points
# (`.abs()` takes the absolute value of each difference)
different = table_2022[
    (table_2022["tax rate, 2022"] - table_2022["tax rate, book"]).abs() > 0.05
]
different
```

```python
# kind: widget
# Table 17.1 with a menu. A `Dropdown` is a menu: `interact` shows the table that
# tax_table returns, and builds it again whenever you choose another year.
interact(
    tax_table,
    year=Dropdown(options=list(range(2000, 2027)), value=2022,
                  description="year", style=WIDE),
);
```

```python
# kind: model
# The U.S. corporate tax rate since 2015
us = taxes[(taxes.country == "United States") & (taxes.year >= 2015)]
# `.T` turns the table on its side, so that the years run across
us.set_index("year")[["cit_rate"]].T
```

```python
# kind: model
# Your turn: try it here

```

## The stock market

### Fig. 3: The price-earnings ratio in the stock market

```python
# kind: model
# Load Shiller's monthly P/E ratio; `.tail(3)` shows the last three rows
cape = pd.read_csv(DATA_URL + "fig17-3.csv", parse_dates=["date"])
cape.tail(3)
```

```python
# kind: model
def pe_summary(R, g, payout):
    """The latest P/E ratio, its average, and the model ratio (Fig. 3).

    Equation (10):  P/E = payout / (R - g), which has no finite value when g >= R

    Arguments
        R      : real interest rate, R
        g      : growth rate of the dividend, g
        payout : the payout ratio, dividend / earnings
    Returns
        last    : the last row of `cape`, the latest month
        average : the average P/E ratio over all months since 1881
        model   : the model P/E ratio of equation (10), or None when g >= R
    """
    # `cape.iloc[-1]` is the last row of the table (`iloc` picks rows by position)
    last, average = cape.iloc[-1], cape.cape.mean()
    # `if R > g:` runs the indented line only when the condition holds, and `else:`
    # handles the other case. Equation (9) has no finite price when g >= R, so this
    # also keeps us from dividing by zero
    if R > g:
        model = pe_ratio(payout, R, g)
    else:
        model = None
    return last, average, model
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, the model line and its label
def add_pe_model(fig, R, g, payout, model, last):
    """Draw the teal model line of Fig. 3 and its label, when R > g.

    Arguments
        fig    : the figure to draw on
        R      : real interest rate, R
        g      : growth rate of the dividend, g
        payout : the payout ratio, dividend / earnings
        model  : the model P/E ratio (None when g >= R)
        last   : the last row of `cape`, the latest month
    Returns
        the text about the model for the title
    """
    model_text = "model: no finite price, because g ≥ R"
    if R > g:
        # the flat teal line at the model ratio, across all the years
        fig.add_trace(
            go.Scatter(
                x=[cape.date.iloc[0], last.date],
                y=[model, model],
                mode="lines",
                name="Model, equation (10)",
                line=dict(color=TEAL, width=3),
            )
        )
        model_text = f"model: {payout:.2f} / ({R:.1%} − {g:.2%}) = {model:.1f}"
        # a one-line if: `a if condition else b` gives a when the condition holds
        # and b otherwise. A model line above the chart is not visible: point up
        label = "Model" if model < 48 else "Model ↑"
        # its label at the right end; `min(model, 48)` keeps it inside the chart
        fig.add_annotation(
            x=last.date,
            y=min(model, 48),
            text=label,
            showarrow=False,
            xanchor="left",
            xshift=6,
            font=dict(color=TEAL, size=14),
        )
    return model_text
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, the price-earnings ratio in the stock market
def pe_chart(R=0.05, g=0.02, payout=0.5):
    """The P/E ratio, its average, and the model ratio payout / (R - g).

    Draws Fig. 3 (inspired by Fig. 17.3 in Jones), with the model line of
    equation (10).

    Arguments
        R      : real interest rate, R
        g      : growth rate of the dividend, g
        payout : the payout ratio, dividend / earnings
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (pe_summary)
    last, average, model = pe_summary(R, g, payout)

    # Step 2: `px.area` draws the P/E ratio as a line and fills the area below it
    fig = px.area(
        cape,
        x="date",
        y="cape",
        color_discrete_sequence=["#5aa0d8"],
        labels={"date": "Year", "cape": "P/E ratio"},
    )
    # the dashed black line: the average since 1881, and its label
    fig.add_trace(
        go.Scatter(
            x=[cape.date.iloc[0], last.date],
            y=[average, average],
            mode="lines",
            name="Average",
            line=dict(color="black", width=1.5, dash="dash"),
        )
    )
    fig.add_annotation(
        x="1981-01-01",
        y=average + 7,
        text=f"Mean 1881–{last.date.year}: {average:.1f}",
        showarrow=False,
        font=dict(size=14),
    )

    # Step 3: the model line (add_pe_model), then the title and fixed axes
    model_text = add_pe_model(fig, R, g, payout, model, last)
    fig.update_layout(
        title=f"P/E ratio {last.cape:.1f} in {last.date:%b %Y}  |  {model_text}",
        # up to 2041: room for the label on the right
        xaxis=dict(range=["1881-01-01", "2041-01-01"]),
        yaxis=dict(range=[0, 50], tickvals=[0, 10, 20, 30, 40, 50]),
        showlegend=False,
    )
    return fig
```

```python
# kind: widget
# Fig. 3 with sliders; `readout_format` sets how many decimals each slider shows
interact(
    pe_chart,
    R=FloatSlider(value=0.05, min=0.03, max=0.08, step=0.005,
                  description="interest rate R", style=WIDE, readout_format=".3f"),
    g=FloatSlider(value=0.02, min=0.0, max=0.04, step=0.0025,
                  description="dividend growth g", style=WIDE, readout_format=".4f"),
    payout=FloatSlider(value=0.5, min=0.3, max=0.8, step=0.05,
                       description="payout ratio", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 3 with a precomputed slider for dividend growth
# one picture of Fig. 3 per value of g; all of them below R = 5%
slider_figure(
    pe_chart,
    "g",
    [0.0, 0.01, 0.02, 0.025, 0.03, 0.035, 0.0375],     # the values of g
    start=0.02,
    label="dividend growth g",
)
```

```python
# kind: model
# Step 1: the average P/E ratio up to the textbook's last month, and up to today
book_sample = cape[cape.date <= "2023-03-01"]
print(
    f"Average P/E ratio, 1881 to March 2023: {book_sample.cape.mean():.1f}"
    "   (textbook: 17.4)"
)
print(f"Average P/E ratio, 1881 to {cape.date.iloc[-1]:%B %Y}: {cape.cape.mean():.1f}")
# Step 2: the peak month of 1929 and of 1999 (`idxmax` gives the row label of the
# largest value, and `.loc` picks that row)
for year in [1929, 1999]:
    top = cape.loc[cape[cape.date.dt.year == year].cape.idxmax()]
    print(f"Peak of {year}: {top.cape:.1f} in {top.date:%B %Y}")
```

```python
# kind: model
# The R - g implied by a P/E ratio: R - g = payout / (P/E), equation (10) turned around
last = cape.iloc[-1]
# for the long-run average and for the latest month
for name, ratio in [
    ("the long-run average", cape.cape.mean()),
    (f"{last.date:%B %Y}", last.cape),
]:
    print(
        f"P/E ratio of {ratio:.1f} ({name}): R - g = {0.5 / ratio:.2%} "
        "with a payout ratio of 0.5"
    )
```

```python
# kind: model
# Your turn: try it here

```

## Investment in the data

### Fig. 4: Components of private investment (as a share of GDP)

```python
# kind: model
# Load the three tables of Fig. 4: annual shares, recession dates, quarterly shares
invest = pd.read_csv(DATA_URL + "fig17-4.csv")
recessions = pd.read_csv(DATA_URL + "recessions.csv", parse_dates=["peak", "trough"])
quarterly = pd.read_csv(DATA_URL + "investment_quarterly.csv", parse_dates=["date"])
# Bolivia's counterparts (World Bank WDI), one row per series and year
bolivia = pd.read_csv(DATA_URL + "bolivia.csv")
invest.head()
```

```python
# kind: model
# Step 1: readable names for the columns; `.rename(columns=...)` renames columns
# with a dictionary
NAMES = {
    "total": "Total",
    "nonres_fixed": "Nonresidential fixed",
    "residential": "Residential",
    "inventories": "Inventory",
}
invest = invest.rename(columns=NAMES)

# Step 2: the long table. `.melt(id_vars="year")` turns a wide table into a long one:
# the column names go into a new column (`component`), the values into another
# (`share`)
annual_long = invest.melt(id_vars="year", var_name="component", value_name="share")
# `pd.to_datetime(...)` turns the year into a date (1 January), so that the years
# line up with the recession dates
annual_long["date"] = pd.to_datetime(annual_long.year.astype(str))

# Step 3: the same for the quarterly data since 1975
recent = quarterly[quarterly.date >= "1975-01-01"].rename(columns=NAMES)
quarterly_long = recent.melt(id_vars="date", var_name="component", value_name="share")
# the lowest quarter of 2009 (`idxmin` gives the row label of the smallest value)
low = recent.loc[recent[recent.date.dt.year == 2009].Total.idxmin()]
annual_long.head()
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, the colors and the recession bands
# one color per component, the same for every country
COLORS = {
    "Total": BLUE,
    "Nonresidential fixed": GREEN,
    "Residential": TEAL,
    "Inventory": "#5aa0d8",
}
# Bolivia's lines: one color, and a dash style per part
BOLIVIA_COLOR = "#c0392b"
# Bolivia's names: public and private investment together, a proxy
BOLIVIA_NAMES = {
    "gcf_gdp": "Bolivia: total, public and private (proxy)",
    "gfcf_gdp": "Bolivia: all fixed investment (proxy)",
    "inventories_gdp": "Bolivia: inventory",
}
BOLIVIA_DASHES = {"gcf_gdp": "solid", "gfcf_gdp": "dash", "inventories_gdp": "dot"}
# Bolivia's own legend: one row in the empty band at the bottom of the plot, with a
# transparent background, so the top legend keeps its one row
BOLIVIA_LEGEND = dict(
    orientation="h",
    x=0.01,
    y=0,
    xanchor="left",
    yanchor="bottom",
    font=dict(size=11),
    bgcolor="rgba(0,0,0,0)",
)


def shade_recessions(fig, start):
    """Shade every NBER recession that ends after the date start.

    Draws the recession bands of Fig. 4: one shaded rectangle from the peak to the
    trough of each recession.

    Arguments
        fig   : the figure to shade
        start : a date; the recessions that end before it are left out
    Returns
        the same figure
    """
    # `zip(a, b)` hands over one pair of values at a time, here the peak and the
    # trough of each recession
    for peak, trough in zip(recessions.peak, recessions.trough):
        if trough >= pd.Timestamp(start):
            # `add_vrect` shades a vertical band from x0 to x1
            fig.add_vrect(
                x0=peak,
                x1=trough,
                fillcolor=BLUE,
                opacity=0.12,
                line_width=0,
            )
    return fig
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, components of private investment
def components_chart(frequency="annual"):
    """Investment and its components, percent of GDP, with recessions shaded.

    Draws Fig. 4 (inspired by Fig. 17.4 in Jones), from the annual or the quarterly
    long table.

    Arguments
        frequency : "annual" or "quarterly"
    Returns
        a Plotly figure
    """
    # Step 1: the table and the title; the quarterly title reports the lowest quarter
    title = "Investment and its components: all of them fall in recessions"
    data = annual_long
    if frequency == "quarterly":
        title = (
            f"Quarterly data: total investment fell to {low.Total:.1f}% of GDP "
            f"in {low.date.year}Q{low.date.quarter}"
        )
        data = quarterly_long

    # Step 2: one line per component, in the colors of COLORS
    fig = px.line(
        data,
        x="date",
        y="share",
        color="component",
        color_discrete_map=COLORS,
        title=title,
        labels={"date": "Year", "share": "Percent of GDP", "component": "Component"},
    )
    # Step 3: the recession bands, and a black line at zero
    shade_recessions(fig, "1975-01-01")
    fig.add_hline(y=0, line_color="black", line_width=1)
    # Step 4: fixed axes, and the legend inside the chart at the top left, see-through
    # so Bolivia's highest years show behind it
    fig.update_layout(
        xaxis_range=["1975-01-01", "2026-12-31"],
        yaxis=dict(range=[-5, 25], tickvals=[0, 5, 10, 15, 20, 25]),
        legend=dict(
            orientation="h",
            x=0.01,
            y=0.99,
            title=None,
            bgcolor="rgba(0,0,0,0)",
        ),
    )
    # Step 5: Bolivia's annual lines, in the legend until clicked (hide_bolivia).
    # They get a second legend (`legend="legend2"`), one row in the empty band at
    # the bottom of the plot, so the top legend keeps one row and covers no line
    for series, name in BOLIVIA_NAMES.items():
        rows = bolivia[bolivia.series == series]
        fig.add_trace(
            go.Scatter(
                x=pd.to_datetime(rows.date.astype(str)),
                y=rows.value,
                name=name,
                line=dict(color=BOLIVIA_COLOR, width=2, dash=BOLIVIA_DASHES[series]),
                legend="legend2",
            )
        )
    fig.update_layout(legend2=BOLIVIA_LEGEND)
    return hide_bolivia(fig)
```

```python
# kind: widget
# Fig. 4 with buttons. A `ToggleButtons` widget shows one button per option; the
# function receives the option you click.
interact(
    components_chart,
    frequency=ToggleButtons(options=["annual", "quarterly"], value="annual",
                            description="data"),
);
```

```python
# kind: website
# @title Website version: Fig. 4 with a precomputed slider for annual or quarterly data
# one picture of Fig. 4 per option; the slider shows one at a time
fig = slider_figure(
    components_chart,
    "frequency",
    ["annual", "quarterly"],
    start="annual",
    label="data",
)
# Bolivia's lines stay in the legend, unclicked, in both steps
hide_bolivia_in_slider(fig)
```

```python
# kind: model
# Load the OECD data: one row per country and year, with the three parts of investment
world = pd.read_csv(DATA_URL + "investment_components.csv")
world.head(3)
```

```python
# kind: model
def country_components(country):
    """One country's investment and its parts, and its lowest and highest year.

    Private investment and its three parts, in percent of GDP, from the OECD's
    national accounts (the data of Fig. 4 for 35 countries).

    Arguments
        country : the country's name, as in `world`
    Returns
        long      : one row per year and component, in percent of GDP
        low, high : the rows of the years with the lowest and the highest total
    """
    # Step 1: the country's rows, with the names of Fig. 4
    rows = world[world.country == country].rename(columns=NAMES)
    # Step 2: the long table, one row per year and component
    long = rows.melt(
        id_vars=["iso3", "country", "year", "region"],
        var_name="component",
        value_name="share",
    )
    # Step 3: the years of the lowest and the highest total (`idxmin` and `idxmax`
    # give the row labels of the smallest and the largest value)
    low, high = rows.loc[rows.Total.idxmin()], rows.loc[rows.Total.idxmax()]
    return long, low, high
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, investment in one of 35 countries
def components_by_country(country="United States"):
    """Private investment and its parts in one country, percent of GDP (OECD, annual).

    Draws Fig. 4 for one country (inspired by Fig. 17.4 in Jones).

    Arguments
        country : the country's name, as in `world`
    Returns
        a Plotly figure
    """
    # Step 1: the data (country_components). Bolivia's numbers are a proxy (public
    # and private investment together), so its parts get their own names
    long, low, high = country_components(country)
    colors = COLORS
    if country == "Bolivia":
        names = {
            "Total": "Bolivia: total, public and private (proxy)",
            "Nonresidential fixed": "Bolivia: all fixed investment (proxy)",
            "Inventory": "Bolivia: inventory",
        }
        # `.dropna(...)` drops the empty residential rows
        long = long.dropna(subset=["share"])
        long["component"] = long.component.map(names)
        colors = {names[k]: COLORS[k] for k in names}
    # Step 2: the textbook's scale, or a second, fixed scale for the
    # high-investment countries
    top = 25
    if high.Total > 25:
        top = 55
    # Bolivia's investment peaks just under 25 percent: more room keeps its top
    # years clear of its two-row legend
    if country == "Bolivia":
        top = 35

    # Step 3: one line per component, in the colors of Fig. 4
    fig = px.line(
        long,
        x="year",
        y="share",
        color="component",
        color_discrete_map=colors,
        hover_name="country",
        labels={"year": "Year", "share": "Percent of GDP", "component": "Component"},
        title=f"{country}: investment from {low.Total:.1f}% ({low.year}) to "
              f"{high.Total:.1f}% ({high.year}) of GDP",
    )
    # Step 4: a black line at zero, fixed axes, and the legend at the top left
    fig.add_hline(y=0, line_color="black", line_width=1)
    fig.update_layout(
        xaxis_range=[1969, 2026],
        yaxis=dict(range=[-5, top]),
        legend=dict(orientation="h", x=0.01, y=0.99, title=None),
    )
    # Step 5: tag Bolivia's lines, so the page can find them
    if country == "Bolivia":
        fig.update_traces(meta="BOL")
    return fig
```

```python
# kind: widget
# Fig. 4 for one country, with a menu. A `Dropdown` is a menu from which you pick one
# entry; `sorted(world.country.unique())` lists every country once, in alphabetical
# order.
interact(
    components_by_country,
    country=Dropdown(options=sorted(world.country.unique()), value="United States",
                     description="country", style=WIDE),
);
```

```python
# kind: helper
# @title Helper for the website versions with a country menu (run it; no need to read)
def dropdown_figure(make_figure, options, start):
    """Precompute make_figure(option) for every option and join them with a menu.

    The website cannot run Python, so a figure with a country menu (Fig. 4 for 35
    countries) gets this precomputed version: the traces of every option, and a
    dropdown menu that shows one option's traces at a time.

    Arguments
        make_figure : the function that draws the figure for one option
        options     : the options of the menu, e.g. the country names
        start       : the option shown first
    Returns
        a Plotly figure with a dropdown menu
    """
    # Step 1: one figure per option; the one shown first gives the layout
    figures = [make_figure(o) for o in options]
    first = options.index(start)
    fig = go.Figure(layout=figures[first].layout)
    # Step 2: all their traces in one figure; only those of `start` are visible
    owner = []                  # which precomputed figure each trace comes from
    for i, f in enumerate(figures):
        for trace in f.data:
            trace.visible = (i == first)
            fig.add_trace(trace)
            owner.append(i)
    # Step 3: one menu entry per option: it shows that option's traces, with its
    # title, axis range, annotations and shapes
    buttons = []
    for i, f in enumerate(figures):
        layout = {
            "title": f.layout.title.to_plotly_json(),
            "yaxis.range": f.layout.yaxis.range,
            "annotations": [a.to_plotly_json() for a in f.layout.annotations],
            "shapes": [s.to_plotly_json() for s in f.layout.shapes],
        }
        buttons.append(dict(label=str(options[i]), method="update",
                            args=[{"visible": [o == i for o in owner]}, layout]))
    # Step 4: the menu above the chart, with room for it at the top
    menu = dict(type="dropdown", active=first, buttons=buttons, x=0, y=1.02,
                xanchor="left", yanchor="bottom")
    fig.update_layout(updatemenus=[menu], margin=dict(t=110))
    return fig
```

```python
# kind: website
# @title Website version: Fig. 4 for 35 countries, with a country menu
# one precomputed picture per country, joined by a menu (dropdown_figure)
dropdown_figure(
    components_by_country,
    sorted(world.country.unique()),
    start="United States",
)
```

```python
# kind: model
# The change of each part of investment, in points of GDP, in four recessions
# Step 1: one row per year; `.loc[year]` then picks the row of a year
table = invest.set_index("year")
# Step 2: for each episode, the change from the year before the recession to its
# worst year; `rows.append` adds it to the list
rows = []
for start, end in [(1979, 1982), (2000, 2002), (2006, 2009), (2019, 2020)]:
    change = table.loc[end] - table.loc[start]
    change["episode"] = f"{start} to {end}"
    rows.append(change)
# Step 3: the list of rows as one table, rounded to two decimals
pd.DataFrame(rows).set_index("episode").round(2)
```

```python
# kind: model
def house_price(rent, R, d, gp, tau, x):
    """The price of a house, from the arbitrage equation.

    Equation (13):  price = rent / (tau x R + (1 - tau) R + d - gp)

    Arguments
        rent : the rent, dollars a year
        R    : real interest rate, R
        d    : depreciation rate, d-bar
        gp   : the expected growth of the house price
        tau  : the tax rate at which mortgage interest can be deducted
        x    : the down payment as a share of the price, x-bar
    Returns
        the price of the house, in dollars
    """
    # the rent divided by the user cost of the house
    return rent / (tau * x * R + (1 - tau) * R + d - gp)


# Step 1: the baseline price (":,.0f" writes the thousands with commas)
base = house_price(6000, 0.04, 0.02, 0.02, 0.3, 0.2)
print(f"Baseline price (20% down payment, 2% price growth): {base:,.0f} dollars")
# Step 2: the change in the price when the down payment falls to 10 percent, and
# when expected price growth rises to 3 percent
print(
    "Down payment falls to 10%:          "
    f"{house_price(6000, 0.04, 0.02, 0.02, 0.3, 0.1) / base - 1:+.1%}"
)
print(
    "Expected price growth rises to 3%:  "
    f"{house_price(6000, 0.04, 0.02, 0.03, 0.3, 0.2) / base - 1:+.1%}"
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
rates = pd.read_csv(DATA_URL + "corporate_tax.csv")
wide = rates.pivot(index="country", columns="year", values="cit_rate")    # one row per country
rate_change = wide[2025] - wide[2000]
print(f"Average rate: {wide[2000].mean():.1f}% in 2000, {wide[2025].mean():.1f}% in 2025")
print(f"Cut: {(rate_change < 0).sum()}, unchanged: {(rate_change == 0).sum()}, raised: {(rate_change > 0).sum()}")
print("Raised:", list(rate_change[rate_change > 0].index))
print(f"Standard deviation: {wide[2000].std():.1f} points in 2000, {wide[2025].std():.1f} in 2025")
print(rate_change.sort_values().head(3).round(1))
```

```python
# kind: model
factor = ((1 - wide[2025] / 100) / (1 - wide[2000] / 100)) ** 1.5      # equations (3) and (5)
print(f"Median factor: {factor.median():.2f}")
print(factor.sort_values(ascending=False).head(3).round(2))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
housing = pd.read_csv(DATA_URL + "investment_quarterly.csv", parse_dates=["date"])
dates = pd.read_csv(DATA_URL + "recessions.csv", parse_dates=["peak", "trough"])
housing_falls, total_falls = 0, 0
for peak in dates.peak:
    before = housing[housing.date <= peak]         # every quarter up to the one with the peak
    now, year_ago = before.iloc[-1], before.iloc[-5]
    res = round(now.residential - year_ago.residential, 1) + 0.0
    tot = round(now.total - year_ago.total, 1) + 0.0
    if res < 0:
        housing_falls += 1
    if tot < 0:
        total_falls += 1
    print(f"Peak {peak:%b %Y}: residential {res:+.1f}, total {tot:+.1f} points of GDP")
print(f"Falls in the year before a peak: residential {housing_falls} of 12, total {total_falls} of 12")
```

```python
# kind: model
q2022 = housing[housing.date == "2022-01-01"].residential.iloc[0]
q2023 = housing[housing.date == "2023-01-01"].residential.iloc[0]
print(f"Residential share: {q2022:.1f}% in 2022Q1, {q2023:.1f}% in 2023Q1, change {q2023 - q2022:+.1f} points")
rest_2022 = housing[housing.date == "2022-01-01"].total.iloc[0] - q2022
rest_2023 = housing[housing.date == "2023-01-01"].total.iloc[0] - q2023
print(f"Rest of private investment: {rest_2022:.1f}% -> {rest_2023:.1f}% of GDP")
```

### Modeling problems

```python
# kind: widget
interact(desired_capital_diagram,
         R=fixed(0.02), d=fixed(0.08), A=fixed(A_BAR),
         gpk=FloatSlider(value=0.0, min=0.0, max=0.04, step=0.01, description="expected price rise Δp/p", style=WIDE),
         K0=FloatSlider(value=1.0, min=0.5, max=2.0, step=0.1, description="starting capital K0", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
uc_gain = user_cost(0.02, 0.08, gpk=0.03)
K_boom = desired_capital(uc_gain)
print(f"This year: user cost {uc_gain:.2f}, desired capital {K_boom:.3f}, investment {K_boom - 0.92 * 1.0:.3f}")
print(f"Next year: investment {desired_capital(user_cost(0.02, 0.08)) - 0.92 * K_boom:.3f}")
```

```python
# kind: widget
interact(pe_chart,
         R=FloatSlider(value=0.04, min=0.03, max=0.06, step=0.005, description="interest rate R", style=WIDE, readout_format=".3f"),
         g=FloatSlider(value=0.02, min=0.0, max=0.035, step=0.0025, description="dividend growth g", style=WIDE, readout_format=".4f"),
         payout=fixed(0.5));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
print(f"P/E ratio: {pe_ratio(0.5, 0.04, 0.0275):.1f} -> {pe_ratio(0.5, 0.05, 0.0275):.1f}")
print(f"Tobin's q at R = 3%: {tobin_q(1.0, R=0.03):.3f}")
print(f"New desired capital: {desired_capital(user_cost(0.03, 0.08)):.3f}")
```

```python
# kind: widget
def tax_revenue_diagram(tau=0.35):
    """Fig. 2 with output and the tax revenue tau x MPK x K at the desired capital stock in the title."""
    fig = corporate_tax_diagram(tau, R=0.02, d=0.08)
    K1 = desired_capital(user_cost(0.02, 0.08, tau=tau))
    Y1 = A_BAR * K1 ** (1 / 3) * L_BAR ** (2 / 3)
    revenue = tau * mpk(K1) * K1
    fig.update_layout(title=f"τ = {tau:.0%}  |  desired capital {K1:.2f}  |  output {Y1:.3f}  |  tax revenue {revenue:.4f}")
    return fig


interact(tax_revenue_diagram,
         tau=FloatSlider(value=0.35, min=0.05, max=0.7, step=0.05, description="corporate tax rate τ", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
Y_no_tax = A_BAR * desired_capital(user_cost(0.02, 0.08)) ** (1 / 3)
K35 = desired_capital(user_cost(0.02, 0.08, tau=0.35))
Y35 = A_BAR * K35 ** (1 / 3)
wage_loss = 2 / 3 * (Y_no_tax - Y35)
revenue_35 = 0.35 * mpk(K35) * K35
print(f"Output {Y_no_tax:.4f} -> {Y35:.4f}, wages fall by {wage_loss:.4f}, revenue {revenue_35:.4f}")
print(f"Wages lost per dollar of revenue: {wage_loss / revenue_35:.2f}")
```
