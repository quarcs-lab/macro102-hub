# Code: K. The Mundell-Fleming Model and Exchange Rate Crises

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/appK-the-mundell-fleming-model-and-exchange-rate-crises.html

## Learning goals

### A map of the appendix

## Why learn a classical model?

## Setup

```python
# kind: folded
# @title Setup: libraries, chart colors and the data location
# Step 1: load the libraries
import numpy as np                              # numbers and arrays
import pandas as pd                             # data tables
import plotly.express as px                     # quick charts from data tables
import plotly.graph_objects as go               # charts built piece by piece
import plotly.io as pio                         # settings shared by every chart
from plotly.subplots import make_subplots       # charts with several panels
from ipywidgets import interact, FloatSlider, IntSlider, Dropdown

# Step 2: one light blue/green look for every chart
BLUE, TEAL, GREEN, GRAY, RUST, GOLD = "#16528c", "#008070", "#7fb23a", "#8a96a3", "#c4651a", "#dcae1d"
pio.templates.default = "plotly_white"
# the same chart size in Colab and on the website
pio.templates["plotly_white"].layout.update(width=860, height=480)
px.defaults.color_discrete_sequence = [BLUE, TEAL, GREEN, RUST, "#8e5ea2", "#5aa0d8"]
WIDE = {"description_width": "initial"}         # show the full slider labels

# Step 3, Colab only: let Plotly charts appear inside the interactive widgets
try:
    import google.colab
    google.colab.output.enable_custom_widget_manager()
except ImportError:
    pass                                        # not running in Colab: nothing to do

# Step 4: the data files of this appendix live in the GitHub repository of the book
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/appK/"
```

```python
# kind: helper
# @title Helper for the website versions (run this cell; you do not need to read it)
def slider_figure(make_figure, name, values, start, label=None):
    """Join precomputed versions of a figure with one slider (the website cannot run Python)."""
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
        steps.append(dict(method="update", label=str(values[i]),
                          args=[{"visible": visible}, layout]))
    fig.update_layout(sliders=[dict(active=first, steps=steps, pad=dict(t=60),
                                    currentvalue=dict(prefix=(label or name) + " = "))])
    return fig
```

```python
# kind: helper
# @title Helper for the diagrams (run this cell; you do not need to read it)
Y_GRID = np.linspace(-9, 9, 181)                # output gaps for which we draw the curves


def curves_figure(title, curves, points, y_range=(-8, 9), x_range=(-9, 9)):
    """Curves in the plane of output and the interest rate.

    curves: (name, output values, interest rates, color, dash); points: (name, output, interest rate, color)
    """
    fig = go.Figure()
    for name, Y, i, color, dash in curves:
        Y, i = np.broadcast_arrays(np.asarray(Y, float), np.asarray(i, float))
        fig.add_scatter(x=Y, y=i, mode="lines", line=dict(color=color, dash=dash, width=3 if dash == "solid" else 2))
        # Write the name of the curve near its right end inside the frame
        inside = (Y > x_range[0]) & (Y < x_range[1] - 1.6) & (i > y_range[0] + 0.5) & (i < y_range[1] - 0.5)
        if name and inside.any():
            k = np.flatnonzero(inside)[-1]
            slope = i[k] - i[k - 1]                              # keep the name off the line itself
            falling = slope < -0.001
            shift = 9 if falling else 16 if slope > 0.001 else -11
            fig.add_annotation(x=Y[k], y=i[k], text=name, showarrow=False, xanchor="left" if falling else "right",
                               xshift=6 if falling else 0, yshift=shift, font=dict(color=color))
    for name, Y, i, color in points:
        fig.add_scatter(x=[Y], y=[i], mode="markers", marker=dict(size=13, color=color))
        fig.add_annotation(x=Y, y=i, text=name, showarrow=False, xanchor="right", xshift=-10, yshift=10,
                           font=dict(color=color))
    fig.update_layout(
        title=title, showlegend=False,
        xaxis=dict(title="Output gap, percent", range=x_range),
        yaxis=dict(title="Interest rate, change in points", range=y_range),
    )
    return fig
```

## The goods market

### Fig. 1: The goods market curve

```python
# kind: model
# Numbers of the economy, used in the whole appendix
B_I = 1.0          # investment falls by this much, percent of output, for 1 point of interest
B_E = 1 / 3        # net exports fall by this much when E rises by 1 percent
B_Y = 0.25         # imports rise by this much when output rises by 1 percent


def goods_output(i, demand=0.0, e=0.0):
    """Equation (1): output for an interest rate, a change in demand and a change in the currency."""
    return (demand - B_I * i - B_E * e) / (1 + B_Y)


def is_curve(Y, demand=0.0, e=0.0):
    """Equation (1) solved for the interest rate, to draw the curve."""
    return (demand - B_E * e - (1 + B_Y) * Y) / B_I


print(f"demand +4:         output {goods_output(0, demand=4):+.1f}")
print(f"interest rate +1:  output {goods_output(1):+.1f}")
print(f"currency -10%:     output {goods_output(0, e=-10):+.1f}")
```

```python
# kind: model
def is_figure(demand=0.0, e=-10.0):
    """Fig. 1: the goods market curve before and after a shock."""
    curves = [("before", Y_GRID, is_curve(Y_GRID), GRAY, "dash"),
              ("after", Y_GRID, is_curve(Y_GRID, demand, e), BLUE, "solid")]
    Y = goods_output(0, demand, e)
    title = f"At an unchanged interest rate,<br>output moves by {Y:+.1f} percent"
    return curves_figure(title, curves, [("", Y, 0, BLUE)])


is_figure()
```

```python
# kind: widget
interact(
    is_figure,
    demand=FloatSlider(value=0.0, min=-4, max=4, step=1, description="demand", style=WIDE),
    e=FloatSlider(value=-10.0, min=-20, max=20, step=5, description="change of E, percent", style=WIDE),
);
```

```python
# kind: website
# @title Website version: a slider for the exchange rate
slider_figure(is_figure, "e", [-20.0, -10.0, 0.0, 10.0, 20.0], start=-10.0, label="change of E, percent")
```

```python
# kind: model
# Your turn: try it here
```

## The money market

### Fig. 2: The money market curve

```python
# kind: model
PSI = 2.0          # people hold this much less money, in percent, for 1 point of interest


def lm_curve(Y, money=0.0, panic=0.0):
    """Equation (2): the interest rate at which people hold the existing money."""
    return (Y - money + panic) / PSI


print(f"output +4:           interest rate {lm_curve(4):+.1f}")
print(f"money +4:            interest rate {lm_curve(0, money=4):+.1f}")
print(f"money demand +4:     interest rate {lm_curve(0, panic=4):+.1f}")
```

```python
# kind: model
def lm_figure(money=4.0, panic=0.0):
    """Fig. 2: the money market curve after a change in the supply or the demand for money."""
    curves = [("before", Y_GRID, lm_curve(Y_GRID), GRAY, "dash"),
              ("fixed money", Y_GRID, lm_curve(Y_GRID, money, panic), TEAL, "solid"),
              ("fixed rate", Y_GRID, 0 * Y_GRID, RUST, "dot")]
    i = lm_curve(0, money, panic)
    title = f"At unchanged output, the interest<br>rate moves by {i:+.1f} points"
    return curves_figure(title, curves, [("", 0, i, TEAL)])


lm_figure()
```

```python
# kind: widget
interact(
    lm_figure,
    money=FloatSlider(value=4.0, min=-8, max=8, step=2, description="money, percent", style=WIDE),
    panic=FloatSlider(value=0.0, min=-8, max=8, step=2, description="money demand, percent", style=WIDE),
);
```

```python
# kind: website
# @title Website version: a slider for the quantity of money
slider_figure(lm_figure, "money", [-8.0, -4.0, 0.0, 4.0, 8.0], start=4.0, label="change of money, percent")
```

```python
# kind: model
# Your turn: try it here
```

## Output and the interest rate

### Fig. 3: Output and the interest rate at home

```python
# kind: model
def home_equilibrium(demand=0.0, money=0.0, e=0.0, bank="fixed money"):
    """Output and the interest rate where both markets clear, for a given exchange rate."""
    if bank == "fixed money":
        brake = B_I / PSI                                    # the reaction of the money market
        Y = (demand - B_E * e + brake * money) / (1 + B_Y + brake)
        return Y, lm_curve(Y, money)
    return goods_output(0, demand, e), 0.0                   # the bank keeps its interest rate


for bank in ("fixed money", "fixed rate"):
    Y, i = home_equilibrium(demand=4, bank=bank)
    print(f"demand +4, {bank}: output {Y:+.1f}, interest rate {i:+.1f}")
Y, i = home_equilibrium(money=4)
print(f"money +4:             output {Y:+.1f}, interest rate {i:+.1f}")
```

```python
# kind: model
def home_figure(demand=4.0, money=0.0, bank="fixed money"):
    """Fig. 3: the goods market and the money market in one diagram."""
    Y, i = home_equilibrium(demand, money, bank=bank)
    second = lm_curve(Y_GRID, money) if bank == "fixed money" else 0 * Y_GRID
    curves = [("", Y_GRID, is_curve(Y_GRID), GRAY, "dash"),
              ("goods", Y_GRID, is_curve(Y_GRID, demand), BLUE, "solid"),
              ("money", Y_GRID, second, TEAL, "solid")]
    title = f"Output {Y:+.1f} percent,<br>interest rate {i:+.1f} points"
    return curves_figure(title, curves, [("start", 0, 0, GRAY), ("new", Y, i, RUST)])


home_figure()
```

```python
# kind: widget
interact(
    home_figure,
    demand=FloatSlider(value=4.0, min=-6, max=6, step=1, description="demand", style=WIDE),
    money=FloatSlider(value=0.0, min=-8, max=8, step=2, description="money", style=WIDE),
    bank=Dropdown(options=["fixed money", "fixed rate"], description="central bank", style=WIDE),
);
```

```python
# kind: website
# @title Website version: a slider for demand
slider_figure(home_figure, "demand", [-6.0, -4.0, -2.0, 0.0, 2.0, 4.0, 6.0], start=4.0, label="demand, percent")
```

```python
# kind: model
# Your turn: try it here
```

## External balance and the mobility of capital

### Fig. 4: External balance and the width of the canal

```python
# kind: model
PERFECT = 1e6                                    # a very large reaction of foreign lenders


def bp_curve(Y, mobility=PERFECT, e=0.0, foreign=0.0):
    """Equation (3) with constant reserves: the interest rate that attracts enough lending.

    foreign: the foreign interest rate plus the premium minus the expected gain on the currency
    """
    return foreign + (B_E * e + B_Y * Y) / mobility


for b_k in (0.2, 0.5, 3, PERFECT):
    print(f"mobility {b_k:>9}: output +4 needs an interest rate of {bp_curve(4, b_k):+.2f}")
```

```python
# kind: model
def bp_figure(mobility=0.5, foreign=0.0):
    """Fig. 4: the external balance curve for one degree of capital mobility."""
    curves = [("low mobility", Y_GRID, bp_curve(Y_GRID, 0.2), GRAY, "dash"),
              ("perfect", Y_GRID, bp_curve(Y_GRID, PERFECT), GRAY, "dash"),
              ("yours", Y_GRID, bp_curve(Y_GRID, mobility, foreign=foreign), GREEN, "solid")]
    title = f"Output +4 needs an interest rate<br>of {bp_curve(4, mobility, foreign=foreign):+.1f} points"
    return curves_figure(title, curves, [("", 4, bp_curve(4, mobility, foreign=foreign), GREEN)])


bp_figure()
```

```python
# kind: widget
interact(
    bp_figure,
    mobility=Dropdown(options=[0.2, 0.5, 1.0, 3.0, 10.0], value=0.5, description="mobility", style=WIDE),
    foreign=FloatSlider(value=0.0, min=-3, max=3, step=1, description="foreign rate + premium", style=WIDE),
);
```

```python
# kind: website
# @title Website version: a slider for capital mobility
slider_figure(bp_figure, "mobility", [0.2, 0.5, 1.0, 3.0, 10.0], start=0.5, label="capital mobility")
```

```python
# kind: model
# Your turn: try it here
```

### The complete model in one function

```python
# kind: model
def mundell_fleming(regime, demand=0.0, money=0.0, panic=0.0, foreign_rate=0.0, premium=0.0, expected=0.0,
                    devaluation=0.0, stop=0.0, exports=0.0, mobility=PERFECT, bank_rate=None, returns=False):
    """Equations (1), (2) and (3) with the rule of the regime. All values are changes from the start.

    regime: "fixed" (E is given) or "flexible" (money is given, or the interest rate if bank_rate is a number)
    expected: expected change of E, percent; returns=True uses the rule of Chapter 20 instead
    exports: a boom abroad; it enters demand and net exports
    stop: foreign loans that end; use it with mobility=0, or other lenders fill the gap
    """
    if regime not in ("fixed", "flexible"):
        raise ValueError('regime must be "fixed" or "flexible"')
    if bank_rate is not None and mobility >= PERFECT and not returns:
        raise ValueError("with perfect mobility the bank can choose its rate only if returns=True")
    size = max(mobility, 1.0)                                # divide the third line by it: safer arithmetic
    A, b = np.zeros((4, 4)), np.zeros(4)                     # unknowns: Y, i, e, money
    A[0], b[0] = [1 + B_Y, B_I, B_E, 0], demand + exports    # goods market
    A[1], b[1] = [1, -PSI, 0, -1], -panic                    # money market
    A[2] = [-B_Y / size, mobility / size, -B_E / size, 0]    # external balance
    b[2] = (mobility * (foreign_rate + premium - expected) + stop - exports) / size
    if returns:                                              # people expect E to come back in N_YEARS
        A[2, 2] -= mobility / size / N_YEARS
    if regime == "fixed":
        A[3], b[3] = [0, 0, 1, 0], -devaluation
    elif bank_rate is None:
        A[3], b[3] = [0, 0, 0, 1], money
    else:
        A[3], b[3] = [0, 1, 0, 0], bank_rate
    Y, i, e, m = np.linalg.solve(A, b)
    return {"output": Y, "interest": i, "E": e, "money": m, "net exports": exports - B_E * e - B_Y * Y}


N_YEARS = 3.0                                                # years until E returns (Sections K.9 and K.15)
cases = {"tax cut, fixed rate": mundell_fleming("fixed", demand=4),
         "tax cut, flexible rate": mundell_fleming("flexible", demand=4),
         "more money, flexible rate": mundell_fleming("flexible", money=4)}
pd.DataFrame(cases).T.round(1) + 0.0                         # + 0.0 turns -0.0 into 0.0
```

## A fixed exchange rate

### Fig. 5: Fiscal policy and a devaluation with a fixed rate

```python
# kind: model
def regime_figure(regime, title, demand=0.0, money=0.0, devaluation=0.0, mobility=PERFECT):
    """The three curves before and after a policy. Dashed lines show the situation before."""
    new = mundell_fleming(regime, demand=demand, money=money, devaluation=devaluation, mobility=mobility)
    Y, i, e = new["output"], new["interest"], round(new["E"], 1) + 0.0
    curves = [("", Y_GRID, is_curve(Y_GRID), BLUE, "dash"),
              ("", Y_GRID, lm_curve(Y_GRID), TEAL, "dash"),
              ("goods", Y_GRID, is_curve(Y_GRID, demand, e), BLUE, "solid"),
              ("money", Y_GRID, lm_curve(Y_GRID, new["money"]), TEAL, "solid"),
              ("external", Y_GRID, bp_curve(Y_GRID, mobility, e), GREEN, "solid")]
    Y_text, m_text = round(Y, 1) + 0.0, round(new["money"], 1) + 0.0         # + 0.0 turns -0.0 into 0.0
    title = title + f"<br>output {Y_text:+.1f}, E {e:+.0f}, money {m_text:+.1f} percent"
    return curves_figure(title, curves, [("start", 0, 0, GRAY), ("new", Y, i, RUST)])


def fixed_figure(demand=4.0, devaluation=0.0):
    """Fig. 5: policy with a fixed exchange rate and perfect capital mobility."""
    return regime_figure("fixed", "Fixed rate:", demand=demand, devaluation=devaluation)


fixed_figure()
```

```python
# kind: widget
interact(
    fixed_figure,
    demand=FloatSlider(value=4.0, min=-4, max=4, step=1, description="demand", style=WIDE),
    devaluation=FloatSlider(value=0.0, min=0, max=20, step=5, description="devaluation, percent", style=WIDE),
);
```

```python
# kind: website
# @title Website version: a slider for demand
slider_figure(fixed_figure, "demand", [-4.0, -2.0, 0.0, 2.0, 4.0], start=4.0, label="demand, percent")
```

```python
# kind: model
# Your turn: try it here
```

## A flexible exchange rate

### Fig. 6: Monetary and fiscal policy with a flexible rate

```python
# kind: model
def flexible_figure(money=4.0, demand=0.0):
    """Fig. 6: policy with a flexible exchange rate and perfect capital mobility."""
    return regime_figure("flexible", "Flexible rate:", demand=demand, money=money)


flexible_figure()
```

```python
# kind: widget
interact(
    flexible_figure,
    money=FloatSlider(value=4.0, min=-4, max=4, step=1, description="money", style=WIDE),
    demand=FloatSlider(value=0.0, min=-4, max=4, step=1, description="demand", style=WIDE),
);
```

```python
# kind: website
# @title Website version: a slider for the quantity of money
slider_figure(flexible_figure, "money", [-4.0, -2.0, 0.0, 2.0, 4.0], start=4.0, label="money, percent")
```

```python
# kind: model
# Your turn: try it here
```

## Which policy, which shock, which regime?

### Fig. 7: Policy at every degree of capital mobility

```python
# kind: model
grid = np.round(10 ** np.linspace(-2, 2, 81), 4)          # from almost closed (0.01) to very open (100)
rows = []
for b_k in grid:
    rows.append([b_k, "tax cut, fixed rate", mundell_fleming("fixed", demand=4, mobility=b_k)["output"]])
    rows.append([b_k, "tax cut, flexible rate", mundell_fleming("flexible", demand=4, mobility=b_k)["output"]])
    rows.append([b_k, "more money, flexible rate", mundell_fleming("flexible", money=4, mobility=b_k)["output"]])
policy = pd.DataFrame(rows, columns=["mobility", "policy", "output"])

fig = px.line(policy, x="mobility", y="output", color="policy", log_x=True,
              labels={"mobility": "Capital mobility (logarithmic scale)", "output": "Output, percent", "policy": ""},
              title="The effect of a tax cut depends on<br>the regime and on mobility")
fig.update_layout(legend=dict(orientation="h", y=-0.2), xaxis=dict(tickvals=[0.01, 0.1, 1, 10, 100]))
fig
```

```python
# kind: model
# Your turn: try it here
```

### Four shocks under three rules

```python
# kind: model
def steady_rate(demand=0.0, foreign_rate=0.0, premium=0.0):
    """The interest rate that keeps output constant, from equations (1) and (7)."""
    return (demand + B_E * N_YEARS * (foreign_rate + premium)) / (B_I + B_E * N_YEARS)


SHOCKS = {"demand -4": dict(demand=-4), "foreign rate +2": dict(foreign_rate=2),
          "lending boom": dict(premium=-2), "money demand +4": dict(panic=4)}
rows = []
for name, shock in SHOCKS.items():
    fixed = mundell_fleming("fixed", **shock)
    money = mundell_fleming("flexible", returns=True, **shock)
    known = {k: v for k, v in shock.items() if k != "panic"}       # a panic does not call for a new rate
    bank = mundell_fleming("flexible", returns=True, bank_rate=steady_rate(**known), **shock)
    rows.append([name, fixed["output"], money["output"], bank["output"], bank["E"]])
columns = ["shock", "fixed rate", "flexible, fixed money", "flexible, bank moves its rate", "E in the last case"]
regimes = pd.DataFrame(rows, columns=columns)
regimes.set_index("shock").round(1) + 0.0
```

### Fig. 8: Which regime protects output?

```python
# kind: model
bars = regimes.drop(columns="E in the last case").melt("shock", var_name="rule", value_name="output")
bars["shock"] = bars["shock"].str.replace(" ", "<br>")              # one word on a line, so that phones can show them
fig = px.bar(bars, x="shock", y="output", color="rule", barmode="group",
             color_discrete_sequence=[BLUE, "#9cc7bf", TEAL],
             labels={"shock": "", "output": "Output, percent", "rule": ""},
             title="A flexible rate protects output if<br>the bank moves its interest rate")
fig.update_layout(legend=dict(orientation="h", y=-0.2))
fig.update_xaxes(tickangle=0)
fig
```

```python
# kind: model
# Your turn: try it here
```

### The trilemma as a result, and back to the arguments

## What people expect

### Fig. 9: The exchange rate overshoots

```python
# kind: model
def overshoot(m=4.0, n=3, psi=2.0):
    """Equation (8): the change of E on the first day, when money rises by m percent."""
    return -m * (1 + n / psi)


def overshoot_figure(m=4.0, n=3):
    """Fig. 9: E before the news, on the day of the news, and until prices have adjusted."""
    first_day = overshoot(m, n)
    fig = go.Figure()
    fig.add_scatter(x=[-1, 0, 0, n, 6], y=[0, 0, first_day, -m, -m], mode="lines", name="exchange rate E",
                    line=dict(color=BLUE, width=3))
    fig.add_scatter(x=[-1, n, n, 6], y=[0, 0, m, m], mode="lines", name="prices at home",
                    line=dict(color=TEAL, width=3))
    fig.add_hline(y=-m, line=dict(color=GRAY, dash="dot"))
    fig.update_layout(
        title=f"E falls by {-first_day:.1f} percent at once,<br>and by {m:.0f} percent in the end",
        xaxis=dict(title="Years after the news", range=[-1, 6]),
        yaxis=dict(title="Change, percent", range=[-28, 10]),
        legend=dict(orientation="h", y=-0.2))
    return fig


overshoot_figure()
```

```python
# kind: widget
interact(
    overshoot_figure,
    m=FloatSlider(value=4.0, min=0, max=8, step=1, description="money, percent", style=WIDE),
    n=IntSlider(value=3, min=1, max=5, description="years of fixed prices", style=WIDE),
);
```

```python
# kind: website
# @title Website version: a slider for the years in which prices are fixed
fig = slider_figure(overshoot_figure, "n", [1, 2, 3, 4, 5], start=3, label="years of fixed prices")
fig.update_layout(legend=dict(orientation="h", y=1.0, yanchor="bottom"), title_y=0.9, margin=dict(t=140))
fig
```

```python
# kind: model
# Your turn: try it here
```

## One model, four changes

## Reserves run out

### Fig. 10: The attack comes before the reserves are gone

```python
# kind: model
def attack_date(credit_growth, credit=40.0, psi=2.0, money=100.0):
    """Equation (9): the date of the attack, and the date at which reserves would end without it."""
    without_attack = np.log(money / credit) / credit_growth
    return max(without_attack - psi, 0.0), without_attack


def shadow_rate(t, credit_growth, credit=40.0, psi=2.0, money=100.0):
    """Equation (10): the exchange rate if the peg ended at time t. The peg is 100."""
    log_credit = np.log(credit / money) + credit_growth * t
    return 100 * np.exp(-(log_credit + psi * credit_growth))


for growth in (0.10, 0.15, 0.25):
    attack, slow_end = attack_date(growth)
    lost = 100 - 40 * np.exp(growth * attack)
    print(f"credit +{growth:.0%}: attack after {attack:.1f} years instead of {slow_end:.1f}; "
          f"{lost:.0f} leave in a day")
```

```python
# kind: drawing
# @title Drawing code: Fig. 10, reserves on the left, the two exchange rates on the right
def attack_figure(credit_growth=0.15, credit=40.0, psi=2.0):
    """Fig. 10: the drain of reserves and the shadow exchange rate."""
    attack, slow_end = attack_date(credit_growth, credit, psi)
    fig = make_subplots(cols=2, rows=1, horizontal_spacing=0.14, subplot_titles=("Reserves", "Exchange rate"))
    # Left panel: reserves with the attack (solid) and without it (dashed)
    t1, t2 = np.linspace(0, attack, 60), np.linspace(attack, slow_end, 40)
    fig.add_scatter(x=t2, y=100 - credit * np.exp(credit_growth * t2), mode="lines",
                    line=dict(color=GRAY, dash="dash"), row=1, col=1)
    fig.add_scatter(x=np.append(t1, [attack, 10]), y=np.append(100 - credit * np.exp(credit_growth * t1), [0, 0]),
                    mode="lines", line=dict(color=TEAL, width=3), row=1, col=1)
    # Right panel: the shadow rate, and the actual rate that follows the peg and then the shadow rate
    t = np.linspace(0, 10, 200)
    shadow = shadow_rate(t, credit_growth, credit, psi)
    fig.add_scatter(x=t, y=shadow, mode="lines", line=dict(color=GRAY, dash="dash"), row=1, col=2)
    fig.add_scatter(x=t, y=np.where(t < attack, 100, np.minimum(shadow, 100)), mode="lines",
                    line=dict(color=BLUE, width=3), row=1, col=2)
    fig.add_annotation(x=0.4, y=shadow[8], text="shadow rate", font=dict(color=GRAY), showarrow=False,
                       xanchor="left", yshift=12, row=1, col=2)
    for col in (1, 2):
        fig.add_vline(x=attack, line=dict(color=RUST, dash="dot"), row=1, col=col)
        fig.update_xaxes(title="Years", range=[0, 10], row=1, col=col)
    fig.update_yaxes(title="Money = 100", range=[0, 80], row=1, col=1)
    fig.update_yaxes(title="Peg = 100", range=[0, 260], row=1, col=2)
    title = f"The attack comes after {attack:.1f} years,<br>not after {slow_end:.1f}"
    if attack == 0:
        title = "The peg is too weak:<br>it ends on the first day"
    elif psi == 0:
        title = f"Nobody attacks: the reserves<br>last {slow_end:.1f} years"
    fig.update_layout(showlegend=False, title=title)
    return fig


attack_figure()
```

```python
# kind: widget
interact(
    attack_figure,
    credit_growth=FloatSlider(value=0.15, min=0.1, max=0.4, step=0.05, description="credit growth", style=WIDE),
    credit=FloatSlider(value=40.0, min=20, max=80, step=5, description="credit at the start", style=WIDE),
    psi=FloatSlider(value=2.0, min=0, max=4, step=0.5, description="reaction of money, ψ", style=WIDE),
);
```

```python
# kind: website
# @title Website version: a slider for the growth of credit
slider_figure(attack_figure, "credit_growth", [0.1, 0.15, 0.2, 0.25, 0.3], start=0.15, label="growth of credit a year")
```

```python
# kind: model
# Your turn: try it here
```

## Defend or quit

### Fig. 11: Safe, fragile, and doomed

```python
# kind: model
def defend(demand, fear=5.0):
    """Output if the central bank defends the peg while people expect a loss of `fear` percent."""
    return mundell_fleming("fixed", demand=demand, expected=-fear)["output"]


def zone(demand, fear=5.0, cost=5.0):
    """Equation (11): the government quits when output would fall below -cost."""
    if defend(demand, 0.0) < -cost:
        return "doomed"
    if defend(demand, fear) < -cost:
        return "fragile"
    return "safe"


for demand in (0, -3, -7):
    print(f"demand {demand:+d}: output {defend(demand, 0):+.1f} with trust, {defend(demand):+.1f} with fear: {zone(demand)}")
```

```python
# kind: model
def zones_figure(fear=5.0, cost=5.0):
    """Fig. 11: output with and without fear, and the zones of equation (11)."""
    grid = np.linspace(-10, 4, 141)
    doomed_below = -(1 + B_Y) * cost
    safe_above = doomed_below + B_I * fear
    fig = go.Figure()
    for left, right, color, name in ((-10, doomed_below, RUST, "doomed"), (doomed_below, safe_above, "#e3b23c", "fragile"),
                                     (safe_above, 4, GREEN, "safe")):
        fig.add_vrect(x0=left, x1=right, fillcolor=color, opacity=0.18, line_width=0)
        if right - left > 0.5:
            fig.add_annotation(x=(left + right) / 2, y=4.4, text=name, showarrow=False)
    fig.add_scatter(x=grid, y=grid / (1 + B_Y), mode="lines", name="with trust", line=dict(color=TEAL, width=3))
    fig.add_scatter(x=grid, y=(grid - B_I * fear) / (1 + B_Y), mode="lines", name="with fear",
                    line=dict(color=BLUE, width=3))
    fig.add_hline(y=-cost, line=dict(color="black", dash="dot"))
    title = f"Beliefs decide when demand is between<br>{doomed_below:.2f} and {safe_above:.2f} percent"
    if fear == 0:
        title = "Without fear, beliefs do not matter"
    fig.update_layout(
        title=title,
        xaxis=dict(title="Demand, percent", range=[-10, 4]),
        yaxis=dict(title="Output if the bank defends, percent", range=[-13, 5]),
        legend=dict(orientation="h", y=-0.2))
    return fig


zones_figure()
```

```python
# kind: widget
interact(
    zones_figure,
    fear=FloatSlider(value=5.0, min=0, max=8, step=1, description="feared loss, percent", style=WIDE),
    cost=FloatSlider(value=5.0, min=1, max=7, step=1, description="cost of quitting", style=WIDE),
);
```

```python
# kind: website
# @title Website version: a slider for the devaluation that people fear
fig = slider_figure(zones_figure, "fear", [0.0, 2.0, 5.0, 8.0], start=5.0, label="feared loss, percent")
fig.update_layout(legend=dict(x=0.99, y=0.02, xanchor="right", yanchor="bottom", orientation="v"))
fig
```

```python
# kind: model
# Your turn: try it here
```

## Lending stops

### Fig. 12: The same stop under three rules

```python
# kind: model
def stop_table(stop=3.0):
    """Output, the interest rate and E after a sudden stop, for three rules of the central bank."""
    rules = {"fixed rate": mundell_fleming("fixed", stop=stop, mobility=0),
             "flexible, fixed money": mundell_fleming("flexible", stop=stop, mobility=0),
             "flexible, bank keeps its rate": mundell_fleming("flexible", stop=stop, mobility=0, bank_rate=0.0)}
    return pd.DataFrame(rules).T.round(2) + 0.0


stop_table()
```

```python
# kind: model
def stop_figure(stop=3.0):
    """Fig. 12: output and the exchange rate after foreign lending has ended."""
    table = stop_table(stop)
    names = ["fixed<br>rate", "flexible,<br>fixed<br>money", "flexible,<br>bank keeps<br>its rate"]
    fig = go.Figure()
    fig.add_bar(x=names, y=table["output"], name="output", marker_color=BLUE)
    fig.add_bar(x=names, y=table["E"], name="exchange rate E", marker_color=RUST)
    fig.update_layout(
        title=f"A stop of {stop:.0f} percent of output costs<br>{abs(table['output'].iloc[0]):.0f} percent with a fixed rate",
        yaxis=dict(title="Change, percent", range=[-22, 8]), xaxis=dict(tickangle=0),
        legend=dict(orientation="h", y=1.02, yanchor="bottom"), margin=dict(t=140), title_y=0.9)
    return fig


stop_figure()
```

```python
# kind: widget
interact(stop_figure, stop=FloatSlider(value=3.0, min=0, max=5, step=1, description="stop, percent of output",
                                       style=WIDE));
```

```python
# kind: website
# @title Website version: a slider for the size of the stop
slider_figure(stop_figure, "stop", [1.0, 2.0, 3.0, 4.0, 5.0], start=3.0, label="stop, percent of output")
```

```python
# kind: model
# Your turn: try it here
```

### Why closed economies need larger falls

### Fig. 13: Five countries of Latin America after 1998

```python
# kind: model
# Calvo, Izquierdo and Talvi (2003): omega, and the fall in the real exchange rate that they publish, percent
countries = pd.DataFrame(
    {"country": ["Argentina", "Brazil", "Chile", "Colombia", "Ecuador"],
     "omega": [0.66, 0.56, 0.81, 0.70, 0.66],
     "published": [46.2, 52.5, 32.4, 43.0, 46.1]})


def required_fall(omega, strength=0.4):
    """Equation (14): the fall in the real exchange rate that closes the gap, percent."""
    x = (1 - omega) / strength
    return 100 * x / (1 + x)


countries["equation (14)"] = required_fall(countries["omega"]).round(1)
countries
```

```python
# kind: model
line = pd.DataFrame({"omega": np.linspace(0.4, 1, 61)})
line["fall"] = required_fall(line["omega"])
fig = px.line(line, x="omega", y="fall",
              labels={"omega": "Share of traded goods paid with own income, ω", "fall": "Required fall in RER, percent"},
              title="Countries that pay for less<br>need a larger depreciation")
fig.add_scatter(x=countries["omega"], y=countries["published"], mode="markers", marker=dict(color=RUST, size=11),
                showlegend=False, hovertext=countries["country"])
labels = {"Argentina": ("right", -8, -10), "Ecuador": ("left", 8, 10), "Brazil": ("left", 8, 10),
          "Chile": ("left", 8, 10), "Colombia": ("left", 8, 10)}
for name, omega, fall in zip(countries["country"], countries["omega"], countries["published"]):
    side, dx, dy = labels[name]
    fig.add_annotation(x=omega, y=fall, text=name, showarrow=False, xanchor=side, xshift=dx, yshift=dy)
fig
```

```python
# kind: model
# Your turn: try it here
```

### Why do all lenders leave at once?

## Debts in foreign money

### Fig. 14: When fear feeds itself

```python
# kind: model
BETA, PHI = 0.75, 0.75       # spending lost, and points of premium, for each percent of GDP of losses
CUSHION, F_MAX = 3.0, 8.0    # losses that nobody notices, and the highest premium


def premium(e, debt):
    """Equation (18): the premium when E changes by e percent. debt is a share of GDP."""
    return np.clip(PHI * (-debt * e - CUSHION), 0, F_MAX)


def outcomes(shock=2.0, debt=0.6, rate=0.0):
    """All equilibria after an outside shock that lowers E by `shock` percent, with the bank rate at `rate`."""
    calm = N_YEARS * rate - shock                                 # equation (7) with a premium of zero
    crisis = calm - N_YEARS * F_MAX                               # with the highest premium
    circle = N_YEARS * PHI * debt                                 # further fall for each percent of fall
    middle = (calm + N_YEARS * PHI * CUSHION) / (1 - circle) if circle != 1 else calm
    candidates = np.array([calm, middle, crisis])
    fits = np.isclose(candidates, calm - N_YEARS * premium(candidates, debt))    # does e reproduce itself?
    e = np.unique(candidates[fits].round(6))[::-1]                # the smallest fall first
    table = pd.DataFrame({"E": e, "premium": premium(e, debt)})
    demand = -B_I * (rate + table["premium"]) - (B_E - BETA * debt) * table["E"]
    table["output"] = demand / (1 + B_Y)                          # equation (16)
    return table.round(1) + 0.0


print(outcomes(shock=2, debt=0.2))
print(outcomes(shock=2, debt=0.6))
```

```python
# kind: model
def feedback_figure(debt=0.6, shock=2.0, rate=0.0):
    """Fig. 14: the fall in E that people see, and the fall that their fear produces."""
    fall = np.linspace(-15, 50, 651)
    produced = shock + N_YEARS * (premium(-fall, debt) - rate)
    found = outcomes(shock, debt, rate)
    fig = go.Figure()
    fig.add_scatter(x=fall, y=fall, mode="lines", name="both are equal", line=dict(color=GRAY, dash="dash"))
    fig.add_scatter(x=fall, y=produced, mode="lines", name="fall that fear produces", line=dict(color=RUST, width=3))
    fig.add_scatter(x=-found["E"], y=-found["E"], mode="markers", name="equilibrium",
                    marker=dict(color="black", size=12))
    word = "outcome" if len(found) == 1 else "outcomes"
    fig.update_layout(
        title=f"Debt of {debt:.0%} of GDP, shock of {shock:.0f} percent:<br>{len(found)} possible {word}",
        xaxis=dict(title="Fall in E that people see, percent", range=[-15, 50]),
        yaxis=dict(title="Fall in E that follows, percent", range=[-15, 50]),
        legend=dict(x=0.01, y=0.99))
    return fig


feedback_figure()
```

```python
# kind: widget
interact(
    feedback_figure,
    debt=FloatSlider(value=0.6, min=0, max=0.8, step=0.1, description="debt, share of GDP", style=WIDE),
    shock=FloatSlider(value=2.0, min=0, max=20, step=1, description="shock, percent", style=WIDE),
    rate=FloatSlider(value=0.0, min=0, max=3, step=0.5, description="bank rate, points", style=WIDE),
);
```

```python
# kind: website
# @title Website version: a slider for the debt in foreign money
slider_figure(feedback_figure, "debt", [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8], start=0.6, label="debt, share of GDP")
```

```python
# kind: model
# Your turn: try it here
```

### Fig. 15: The same shock with little and with much debt

```python
# kind: model
rows = []
for shock in (2, 10, 20):
    for debt in np.arange(0, 0.81, 0.02):
        worst = outcomes(shock, debt).iloc[-1]                # the last row has the largest fall in E
        rows.append([f"shock of {shock} percent", 100 * debt, worst["output"], worst["E"]])
debts = pd.DataFrame(rows, columns=["shock", "debt", "output", "E"])

fig = px.line(debts, x="debt", y="output", color="shock", hover_data=["E"],
              color_discrete_sequence=[GREEN, TEAL, BLUE],
              labels={"debt": "Debt in foreign money, percent of GDP", "output": "Output in the worst outcome, percent",
                      "shock": ""},
              title="With little debt a weaker currency helps;<br>with much debt it hurts")
fig.add_hline(y=0, line=dict(color="black", width=1))
fig.update_layout(legend=dict(orientation="h", y=-0.2))
fig
```

```python
# kind: model
# Your turn: try it here
```

## Latin America in 1982

```python
# kind: model
crises = pd.read_csv(DATA_URL + "crises.csv")                 # nine countries, 1979 to 2025
short_debt = pd.read_csv(DATA_URL + "short_term_debt.csv")    # percent of reserves, the year before a crisis

print(crises.groupby("country")["year"].agg(["min", "max", "count"]))
crises[(crises["country"] == "Mexico") & crises["year"].between(1980, 1984)]
```

```python
# kind: drawing
# @title Drawing code: the figure of the cases
CASES = {"Mexico 1982": ("Mexico", 1979, 1987, 1982), "Chile 1982": ("Chile", 1979, 1987, 1982),
         "Mexico 1994": ("Mexico", 1990, 1998, 1994), "Thailand 1997": ("Thailand", 1993, 2001, 1997),
         "South Korea 1997": ("South Korea", 1993, 2001, 1997), "Indonesia 1997": ("Indonesia", 1993, 2001, 1997),
         "Malaysia 1997": ("Malaysia", 1993, 2001, 1997), "Philippines 1997": ("Philippines", 1993, 2001, 1997),
         "Argentina 2001": ("Argentina", 1992, 2006, 2001), "Bolivia 2026": ("Bolivia", 2011, 2026, 2026)}


def case_figure(case="Mexico 1982"):
    """Five panels around a crisis, and the short-term debt of the year before it."""
    country, first, last, crisis = CASES[case]
    d = crises[(crises["country"] == country) & crises["year"].between(first, last)].copy()
    d["value"] = 100 * d.loc[d["year"] == crisis - 1, "per_usd"].iloc[0] / d["per_usd"]    # E, the year before = 100
    panels = [("ca_gdp", "Current account,<br>percent of GDP", BLUE), ("balance_gdp", "Budget balance,<br>percent of GDP", GRAY),
              ("reserves_bn", "Reserves, billions<br>(yellow: gold)", TEAL), ("growth", "Growth of<br>output, percent", GREEN),
              ("value", "Value of the<br>currency, index", RUST)]
    fig = make_subplots(rows=3, cols=2, vertical_spacing=0.13, horizontal_spacing=0.14,
                        subplot_titles=[p[1] for p in panels])
    for k, (column, name, color) in enumerate(panels):
        row, col = k // 2 + 1, k % 2 + 1
        if column == "value":
            fig.add_scatter(x=d["year"], y=d[column], mode="lines+markers", name=name, line=dict(color=color, width=3),
                            row=row, col=col)
        else:
            fig.add_bar(x=d["year"], y=d[column], name=name, marker_color=color, row=row, col=col)
        if column == "reserves_bn":                                      # gold on top of the foreign money
            fig.add_bar(x=d["year"], y=d["with_gold_bn"] - d["reserves_bn"], name="Gold", marker_color=GOLD, row=row, col=col)
        fig.add_vline(x=crisis, line=dict(color="black", dash="dot", width=1), row=row, col=col)
        fig.update_yaxes(rangemode="tozero", row=row, col=col)
    fig.update_annotations(font_size=13)
    # Sixth place: two numbers instead of a panel
    owed = short_debt[(short_debt["iso3"] == d["iso3"].iloc[0]) & (short_debt["year"] == crisis - 1)]
    number = "<b>unknown</b>"
    if len(owed):
        number = (f"<b>{owed['debt_to_reserves'].iloc[0]:.0f}</b> without gold<br>"
                  f"<b>{owed['debt_to_with_gold'].iloc[0]:.0f}</b> with gold")
    fig.add_annotation(x=0.79, y=0.12, xref="paper", yref="paper", xanchor="center", yanchor="middle",
                       text=f"Short-term debt<br>in {crisis - 1}, percent<br>of reserves:<br>{number}",
                       showarrow=False, font_size=13)
    fig.update_xaxes(nticks=3, tickangle=0)
    fig.update_xaxes(visible=False, row=3, col=2)
    fig.update_yaxes(visible=False, row=3, col=2)
    fig.update_layout(title=case, showlegend=False, barmode="stack", height=760, margin=dict(t=110, r=25))
    return fig
```

### Fig. 16: Mexico and Chile in the debt crisis

```python
# kind: model
case_figure("Mexico 1982")
```

```python
# kind: widget
interact(case_figure, case=Dropdown(options=["Mexico 1982", "Chile 1982"], description="case", style=WIDE));
```

```python
# kind: website
# @title Website version: choose the country
slider_figure(case_figure, "case", ["Mexico 1982", "Chile 1982"], start="Mexico 1982")
```

```python
# kind: model
# Your turn: try it here
```

## Mexico in 1994

### Fig. 17: Mexico before and after December 1994

```python
# kind: model
case_figure("Mexico 1994")
```

```python
# kind: model
# Your turn: try it here
```

## East Asia in 1997

### Fig. 18: Five economies in one crisis

```python
# kind: model
case_figure("Thailand 1997")
```

```python
# kind: widget
interact(
    case_figure,
    case=Dropdown(options=["Thailand 1997", "South Korea 1997", "Indonesia 1997", "Malaysia 1997", "Philippines 1997"],
                  description="case", style=WIDE),
);
```

```python
# kind: website
# @title Website version: choose the country
slider_figure(case_figure, "case", ["Thailand 1997", "South Korea 1997", "Indonesia 1997", "Malaysia 1997",
                                    "Philippines 1997"], start="Thailand 1997")
```

```python
# kind: model
# Your turn: try it here
```

## Argentina from 1991 to 2002

### Fig. 19: Ten years of one to one

```python
# kind: model
case_figure("Argentina 2001")
```

```python
# kind: model
# Your turn: try it here
```

## Bolivia from 2014 to 2026, an open case

### Fig. 20: Reserves and the end of the peg

```python
# kind: model
bolivia = crises[(crises["country"] == "Bolivia") & (crises["year"] >= 2011)].copy()
rate = pd.read_csv(DATA_URL + "bolivia_rate.csv", parse_dates=["date"])    # official rate, monthly average

early = bolivia[bolivia["year"].between(2014, 2019)]                       # only the data known at the end of 2019
lines = {}
for column, name in [("reserves_bn", "without gold"), ("with_gold_bn", "with gold")]:
    slope, start = np.polyfit(early["year"], early[column], 1)             # a straight line through them
    lines[name] = slope, start
    print(f"Reserves {name} fell by {-slope:.1f} billion dollars a year from 2014 to 2019")
    # The data are measured on December 31, so the value of 2019 belongs to the date 2020.0: add one year
    print(f"  the line reaches zero in {-start / slope + 1:.1f}")
peg = rate.loc[rate["date"] == "2026-05-01", "E"].iloc[0]                  # the last month of the peg
print(f"The boliviano lost {1 - rate['E'].iloc[-1] / peg:.0%} of its value by {rate['date'].iloc[-1]:%B %Y}")
```

```python
# kind: model
fig = make_subplots(rows=2, cols=1, vertical_spacing=0.14, row_heights=[0.6, 0.4], shared_xaxes=False,
                    subplot_titles=("Reserves, billions of dollars (yellow: gold)", "One boliviano, in U.S. cents"))
fig.add_bar(x=bolivia["year"], y=bolivia["reserves_bn"], marker_color=TEAL, name="without gold", row=1, col=1)
gold = bolivia["with_gold_bn"] - bolivia["reserves_bn"]
fig.add_bar(x=bolivia["year"], y=gold, marker_color=GOLD, name="gold", row=1, col=1)
for name, dash in [("without gold", "dash"), ("with gold", "dot")]:
    slope, start = lines[name]
    years = np.array([2014, -start / slope])
    fig.add_scatter(x=years, y=start + slope * years, mode="lines", name=f"line {name}",
                    line=dict(color="black", dash=dash, width=2), row=1, col=1)
fig.add_scatter(x=rate["date"], y=100 * rate["E"], mode="lines", line=dict(color=BLUE, width=3), row=2, col=1)
fig.add_annotation(x=2019.6, y=10.5, text="lines fitted<br>to 2014-2019:<br>dashed without gold,<br>dotted with gold",
                   showarrow=False, xanchor="left", align="left", row=1, col=1)
fig.update_annotations(font_size=13)
fig.update_yaxes(range=[0, 16])
fig.update_xaxes(range=[2010, 2027], nticks=5)
fig.update_xaxes(range=["2010-01-01", "2027-01-01"], row=2, col=1)
fig.update_layout(showlegend=False, barmode="stack", height=640, title_y=0.93, margin=dict(t=125, r=25),
                  title="The reserves announced the shortage<br>of dollars, but not the date of the float")
fig
```

```python
# kind: model
# Your turn: try it here
```

## What do crises teach?

### One table for ten crises

```python
# kind: model
rows = []
for case, (country, first, last, crisis) in CASES.items():
    d = crises[crises["country"] == country].set_index("year")
    before = d.loc[crisis - 1]
    debt = short_debt[(short_debt["iso3"] == before["iso3"]) & (short_debt["year"] == crisis - 1)]
    rows.append({
        "case": case,
        "current account": before["ca_gdp"],                               # percent of GDP
        "budget": before["balance_gdp"],                                   # percent of GDP
        "short debt / reserves": debt["debt_to_reserves"].max(),           # percent, without gold; empty when unknown
        "the same, with gold": debt["debt_to_with_gold"].max(),
        "worst growth": d["growth"].reindex([crisis, crisis + 1]).min(),   # the crisis year or the next one
        # Percent, from the average of the year before the crisis to that of the year after it
        "fall in E": 100 * (1 - before["per_usd"] / d["per_usd"].reindex([crisis + 1]).max()),
    })
signs = pd.DataFrame(rows).set_index("case").round(1)
signs
```

### Fig. 21: Ten crises in one figure

```python
# kind: model
case_figure("Bolivia 2026")
```

```python
# kind: widget
interact(case_figure, case=Dropdown(options=list(CASES), value="Bolivia 2026", description="case", style=WIDE));
```

```python
# kind: website
# @title Website version: choose the case
slider_figure(case_figure, "case", list(CASES), start="Bolivia 2026")
```

```python
# kind: model
# Your turn: try it here
```

### The diagnosis

## Go further

### Common errors and how to fix them

## Practice problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
table = pd.DataFrame({r: mundell_fleming(r, demand=-3) for r in ("fixed", "flexible")})
print(table.round(1) + 0.0)
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for b_k in (0.4, 0.5, 0.6):
    fixed = mundell_fleming("fixed", demand=4, mobility=b_k)["output"]
    flexible = mundell_fleming("flexible", demand=4, mobility=b_k)
    print(b_k, round(fixed, 2), round(flexible["output"], 2), round(flexible["E"], 2))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for growth in (0.10, 0.15, 0.25):
    print(growth, round(attack_date(growth)[0], 1))
target = attack_date(0.15)[0] + 2
print(round(100 * np.exp(-0.15 * (target + 2)), 1), round(np.log(2.5) / (target + 2), 3))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
part = bolivia[bolivia["year"].between(2014, 2018)]
for column in ["reserves_bn", "with_gold_bn"]:
    slope, start = np.polyfit(part["year"], part[column], 1)
    print(column, round(-start / slope + 1, 1))
print(bolivia.set_index("year")[["reserves_bn", "with_gold_bn"]].diff().round(2))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for omega in (0.9, 0.5):
    fall = required_fall(omega)
    print(omega, round(fall, 1), round(100 * fall / (100 - fall), 1), round(required_fall(omega, 0.8), 1))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for debt in (0.2, 0.6):
    print(debt, [float(outcomes(20, debt, rate).iloc[-1]["output"]) for rate in (0, 2, 4, 8)])
```

## Concluding remarks

### References
