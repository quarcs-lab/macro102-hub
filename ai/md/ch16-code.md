# Code: 16. Consumption

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch16-consumption.html

## Learning goals

## Model overview

### The two-period consumption model

### Permanent income and the life cycle

### Taxes, borrowing constraints and uncertainty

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
import plotly.graph_objects as go     # charts built piece by piece (model figures)
import plotly.io as pio               # settings shared by every chart
# sliders, buttons and multiple-choice lists for the interactive figures
from ipywidgets import interact, FloatSlider, ToggleButtons, SelectMultiple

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
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch16/"
```

```python
# kind: folded
# @title Helper for the website versions (run this cell; you do not need to read it)
def slider_figure(make_figure, name, values, start, label=None):
    """Join precomputed versions of a figure with one slider (the website cannot run Python).

    Arguments
        make_figure : the function that draws the figure, e.g. flow_utility
        name        : the argument the slider moves, e.g. "c"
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
    owner = []                                  # which figure each trace comes from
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


# Bolivia's lines: the red of its flag, a color that no other country uses
BOLIVIA_RED = "#D52B1E"


def hide_bolivia(fig):
    """Tag Bolivia's lines (meta="BOL") and hide them until clicked in the legend."""
    # a loop over the lines; `trace.name or ""` is "" for a line with no name
    for trace in fig.data:
        if (trace.name or "").startswith("Bolivia"):
            trace.meta = "BOL"
            trace.visible = "legendonly"
    return fig
```

### The model as functions

```python
# kind: model
# `def` creates a function. Its inputs are the arguments in parentheses.
# `form="log"` gives `form` a default value, used whenever we do not pass one.
# The text in triple quotes describes the function.
def utility(c, form="log"):
    """Flow utility u(c), the curve of Fig. 1.

    Log or square-root utility:  u(c) = log c,  or  u(c) = sqrt(c)

    Arguments
        c    : consumption (one number or a whole array of numbers)
        form : "log" (the default) or "square root"
    Returns
        flow utility u(c)
    """
    # `if ... :` runs the indented line only when the condition is true.
    # `return` gives back the result; np.log and np.sqrt work on a single
    # number and on a whole array alike.
    if form == "log":
        return np.log(c)
    return np.sqrt(c)


def marginal_utility(c, form="log"):
    """Marginal utility u'(c), the slope of the utility curve.

    Equation (3) uses it:  u'(c) = 1/c (log),  or  u'(c) = 1/(2 sqrt(c)) (square root)

    Arguments
        c    : consumption (one number or an array)
        form : "log" (the default) or "square root"
    Returns
        marginal utility u'(c)
    """
    # the slope falls as c rises: diminishing marginal utility
    if form == "log":
        return 1 / c
    return 1 / (2 * np.sqrt(c))


def lifetime_utility(c_today, c_future, beta=1.0, form="log"):
    """Lifetime utility of a consumption plan.

    Equation (1):  U = u(c_today) + beta u(c_future)

    Arguments
        c_today, c_future : consumption today and in the future
        beta              : patience, the weight on future utility (1 unless we pass another)
        form              : "log" (the default) or "square root"
    Returns
        lifetime utility, U
    """
    # future utility counts with the weight beta
    return utility(c_today, form) + beta * utility(c_future, form)
```

```python
# kind: model
def total_wealth(f_today, y_today, y_future, R):
    """Total wealth, financial plus human wealth.

    Equation (2):  X-bar = f_today + y_today + y_future / (1 + R)

    Arguments
        f_today            : financial wealth today
        y_today, y_future  : labor income today and in the future
        R                  : the real interest rate
    Returns
        total wealth, X-bar
    """
    # future income counts at its present value, divided by 1 + R
    return f_today + y_today + y_future / (1 + R)


def consumption_plan(f_today, y_today, y_future, R, beta=1.0):
    """Irving's best consumption plan with log utility.

    Equations (5) and (6):  c_today = X-bar / (1 + beta),  c_future = beta (1 + R) c_today

    Arguments
        f_today            : financial wealth today
        y_today, y_future  : labor income today and in the future
        R                  : the real interest rate
        beta               : patience (1 unless we pass another value)
    Returns
        c_today, c_future : consumption today and in the future
    """
    # Step 1: total wealth, equation (2)
    X = total_wealth(f_today, y_today, y_future, R)
    # Step 2: consume the share 1/(1 + beta) of it today, equation (5)
    c_today = X / (1 + beta)
    # Step 3: the Euler equation (4) gives the future; a function can `return`
    # two results at once, separated by a comma
    return c_today, beta * (1 + R) * c_today


def euler_interest_rate(g, beta=1.0):
    """The real interest rate that makes consumption grow at rate g.

    Equation (7):  R = (1 + g) / beta - 1

    Arguments
        g    : the growth rate of consumption, g_c
        beta : patience (1 unless we pass another value)
    Returns
        the real interest rate, R
    """
    # equation (4) solved for R, with c_future / c_today = 1 + g
    return (1 + g) / beta - 1
```

### Checking the key results

```python
# kind: model
# Step 1: the shared baseline; one line can give values to three names at once
f_today, y_today, y_future = 0.0, 1.0, 5.0      # the shared baseline
# Step 2: total wealth (2) and the plan (5) with R = 0. `c_today, c_future = ...`
# unpacks the two results of the function into two names.
X = total_wealth(f_today, y_today, y_future, R=0.0)
c_today, c_future = consumption_plan(f_today, y_today, y_future, R=0.0)
# Step 3: show the results. An f-string, f"... {X:.2f}", puts a value into the
# text; ":.2f" means "two decimals", and ":+.2f" also shows the sign.
print(f"Total wealth X = {X:.2f}  (financial {f_today:.2f} + human {X - f_today:.2f})")
print(f"Consumption today {c_today:.2f}, in the future {c_future:.2f}")
print(f"Saving today = y_today - c_today = {y_today - c_today:+.2f}  (negative: Irving borrows)")
print(f"Lifetime utility U = {lifetime_utility(c_today, c_future):.3f}")
```

```python
# kind: model
# Step 1: total wealth at R = 5%, and a grid of candidates for c_today.
# np.linspace(a, b, n) makes n evenly spaced numbers from a to b.
R = 0.05
X = total_wealth(f_today, y_today, y_future, R)
grid = np.linspace(0.01, X - 0.01, 100001)          # candidate values of c_today
# Step 2: a `for` loop runs its indented lines once for each element of the
# list, here once for each value of beta
for beta in [1.0, 0.9]:
    # arithmetic on an array works element by element, so U has one lifetime
    # utility per candidate; np.argmax gives the position of the largest one
    U = lifetime_utility(grid, (1 + R) * (X - grid), beta)
    best = np.argmax(U)
    c_today, c_future = consumption_plan(f_today, y_today, y_future, R, beta)
    # Step 3: compare; grid[best] is the candidate at that position
    print(f"beta = {beta}: grid search c_today = {grid[best]:.4f},  formula (5) X/(1 + beta) = {c_today:.4f}")
    # both sides of the Euler equation (3), (4), and of the budget (2)
    print(f"   Euler (3): u'(c_today) = {marginal_utility(c_today):.4f},  "
          f"beta (1 + R) u'(c_future) = {beta * (1 + R) * marginal_utility(c_future):.4f}")
    print(f"   Euler (4): c_future / c_today = {c_future / c_today:.4f},  beta (1 + R) = {beta * (1 + R):.4f}")
    print(f"   Budget (2): c_today + c_future/(1 + R) = {c_today + c_future / (1 + R):.4f},  X = {X:.4f}")
```

```python
# kind: model
# For a patient and a slightly less patient Irving: R from equation (7), its
# log approximation, and the growth of consumption that this R implies
g = 0.02                                             # growth of consumption per year
for beta in [1.0, 0.99]:
    R_needed = euler_interest_rate(g, beta)
    approx = g - np.log(beta)                        # the log approximation of step 3
    growth = beta * (1 + R_needed) - 1               # plug R back into equation (4)
    print(f"beta = {beta}: R = {100 * R_needed:.2f}%  (approximation {100 * approx:.2f}%),  "
          f"implied consumption growth = {100 * growth:.2f}%")
```

```python
# kind: model
# Step 1: the plan at R = 5%, then with 1 + R and with beta 1 percent higher
R = 0.05
base_today, base_future = consumption_plan(f_today, y_today, y_future, R)
new_R = 1.01 * (1 + R) - 1                           # 1 + R is 1 percent higher
R_today, R_future = consumption_plan(f_today, y_today, y_future, new_R)
beta_today, beta_future = consumption_plan(f_today, y_today, y_future, R, beta=1.01)
# Step 2: sigma, the share of future income in total wealth
sigma = (y_future / (1 + R)) / total_wealth(f_today, y_today, y_future, R)
# Step 3: the changes in percent, next to the predictions
print(f"Share of future income in total wealth: sigma = {sigma:.3f}")
print(f"1% higher 1 + R: c_today {100 * (R_today / base_today - 1):+.3f}%  (predicted {-sigma:+.3f}%)")
print(f"                 c_future {100 * (R_future / base_future - 1):+.3f}%  (predicted {1 - sigma:+.3f}%)")
print(f"1% higher beta:  c_today {100 * (beta_today / base_today - 1):+.3f}%  (predicted -0.500%)")
```

```python
# kind: model
# Step 1: grid search with square-root utility at R = 5%, against the formula
R = 0.05
X = total_wealth(f_today, y_today, y_future, R)
grid = np.linspace(0.01, X - 0.01, 100001)
U = lifetime_utility(grid, (1 + R) * (X - grid), 1.0, "square root")
print(f"Square root, baseline: grid search c_today = {grid[np.argmax(U)]:.4f},  "
      f"formula X/(1 + beta^2 (1 + R)) = {X / (1 + 1.0 ** 2 * (1 + R)):.4f}")
# Step 2: all wealth financial; raise R and watch c_today under both utilities.
# `[0]` keeps only the first of the two results, c_today.
print("All wealth financial (f_today = 6, no labor income), beta = 1:")
for rate in [0.0, 0.05, 0.10]:
    log_today = consumption_plan(6.0, 0.0, 0.0, rate)[0]
    root_today = 6.0 / (1 + (1 + rate))            # the square-root formula, beta = 1
    print(f"   R = {rate:.2f}: c_today = {log_today:.3f} with log utility,  {root_today:.3f} with square root")
```

```python
# kind: model
# Step 1: income over the life. np.zeros(T) makes an array of T zeros, and
# `income[:W] = 1.0` sets its first W elements to 1.
# 60 periods of life, of which the first 40 are working years
T, W = 60, 40
income = np.zeros(T)
# labor income 1 while working, 0 in retirement
income[:W] = 1.0
# Step 2: consumption from equation (8); `.sum()` adds up all elements
c = income.sum() / T                                 # equation (8) with f_today = 0
# Step 3: follow wealth period by period. `range(T)` counts 0, 1, ..., T - 1,
# `income[t]` is element number t, and `max(a, b)` is the larger of two numbers.
wealth, peak = 0.0, 0.0
for t in range(T):
    wealth = wealth + income[t] - c      # R = 0: saving adds to wealth one for one
    peak = max(peak, wealth)
print(f"Consumption every period c = {c:.3f},  saving while working = {1 - c:.3f}")
print(f"Peak wealth = {peak:.2f}  (formula W (T - W)/T = {W * (T - W) / T:.2f}),  wealth at the end = {wealth:.6f}")
# Step 4: a one-time extra 0.01 in period 10, and the MPC out of it
income[10] = income[10] + 0.01
print(f"MPC out of a one-time windfall = {(income.sum() / T - c) / 0.01:.4f}  (1/T = {1 / T:.4f})")
```

```python
# kind: model
# Step 1: Ricardian equivalence: total wealth before and after the tax cut
R, cut = 0.05, 0.01
X_before = total_wealth(f_today, y_today, y_future, R)
# after-tax incomes: 0.01 more today, 0.01 (1 + R) less in the future
X_after = total_wealth(f_today, y_today + cut, y_future - (1 + R) * cut, R)
print(f"Tax cut today, tax rise later: total wealth {X_before:.6f} before, {X_after:.6f} after")
# Step 2: the borrowing constraint, equation (9). The loop hands over one pair
# of incomes at a time and unpacks it into the two names y_now and y_later.
for y_now, y_later in [(1.0, 5.0), (4.0, 2.0)]:
    plan = consumption_plan(0.0, y_now, y_later, R)[0]
    cash = 0.0 + y_now                               # f_today + y_today
    # a comparison such as `>` gives True or False: does the constraint bind?
    binds = y_later / (1 + R) > cash
    # `min(a, b)` is the smaller of two numbers: c_today from equation (9)
    print(f"y_today = {y_now}, y_future = {y_later}: plan {plan:.3f}, cash today {cash:.3f}, "
          f"binds: {binds}, c_today = {min(plan, cash):.3f}")
```

```python
# kind: model
# Step 1: candidates for c_today; below 4 keeps consumption positive in the bad case
grid = np.linspace(0.01, 3.99, 100001)
saving = y_today - grid                              # f_today = 0 and R = 0
# Step 2: lifetime utility with a sure income, and expected lifetime utility
# with income 3 or 7, each with probability 1/2
sure = np.log(grid) + np.log(5.0 + saving)
risky = np.log(grid) + 0.5 * np.log(3.0 + saving) + 0.5 * np.log(7.0 + saving)
# Step 3: the best candidate in each case, and the difference
c_sure, c_risky = grid[np.argmax(sure)], grid[np.argmax(risky)]
print(f"Sure future income 5:     c_today = {c_sure:.4f}")
print(f"Future income 3 or 7:     c_today = {c_risky:.4f}   (formula (9 - sqrt 17)/2 = {(9 - np.sqrt(17)) / 2:.4f})")
print(f"Precautionary saving = {c_sure - c_risky:.4f}")
# Step 4: the expected Euler equation, 1/c_today = average of 1/c_future
low, high = 3.0 + y_today - c_risky, 7.0 + y_today - c_risky
print(f"Expected Euler: 1/c_today = {1 / c_risky:.4f},  average of 1/c_future = {0.5 / low + 0.5 / high:.4f}")
```

## Utility and the desire to smooth consumption

### Fig. 1: Flow utility

```python
# kind: model
def utility_at(c, form="log"):
    """Utility, marginal utility and the gain from one more unit at c (Fig. 1).

    u(c), its slope u'(c) (1/c with log utility, as in equation 3), and u(c + 1) - u(c)

    Arguments
        c    : consumption, c
        form : "log" (the default) or "square root"
    Returns
        u    : flow utility, u(c)
        mu   : marginal utility, u'(c): the slope of the tangent at c
        gain : the utility added by one more unit, u(c + 1) - u(c)
    """
    # utility and its slope at c (functions of Model in code)
    u, mu = utility(c, form), marginal_utility(c, form)
    # utility added by one more unit: a little less than mu, since the curve flattens
    gain = utility(c + 1, form) - u
    return u, mu, gain
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, the names of the curve and of the slope
def label_utility(fig, form, mu):
    """The two labels of Fig. 1: the name of the curve and the slope of the tangent.

    Arguments
        fig  : the figure to write on
        form : "log" or "square root", the utility function
        mu   : marginal utility at the chosen c, u'(c)
    """
    # `add_annotation` writes a text label at a point: the curve's name at its
    # right end, as the textbook does
    name = {"log": "u(c) = log c", "square root": "u(c) = √c"}[form]
    fig.add_annotation(
        x=10,
        y=utility(10, form),
        text=name,
        showarrow=False,
        xanchor="right",
        yshift=16,
    )
    # the slope of the tangent, in a corner that stays empty for every c
    fig.add_annotation(
        x=10,
        y=-2,
        text=f"slope of the tangent: u′(c) = {mu:.2f}",
        showarrow=False,
        xanchor="right",
        font=dict(size=13, color=GREEN),
    )
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, flow utility and the tangent at c
def flow_utility(c=2.0, form="log"):
    """Flow utility u(c), with the tangent at c, whose slope is the marginal utility.

    Draws Fig. 1 (adapted from Fig. 16.1 in Jones).

    Arguments
        c    : consumption, c, where the tangent touches the curve
        form : "log" (the default) or "square root"
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (utility_at)
    u, mu, gain = utility_at(c, form)
    # the curve from 0.01 to 10 (log c has no value at 0)
    grid = np.linspace(0.01, 10, 1000)
    # a short stretch around c for the tangent, inside the chart
    near = np.linspace(max(c - 2, 0.01), min(c + 2, 10.5), 50)

    # Step 2: `go.Figure()` starts an empty chart, and each `add_trace` adds one
    # curve or set of points. First the utility curve u(c)
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=grid,
            y=utility(grid, form),
            name="u(c)",
            line=dict(color=BLUE, width=4),
        )
    )
    # the dashed tangent at c: u(c) + u'(c) (x - c), whose slope is u'(c)
    fig.add_trace(
        go.Scatter(
            x=near,
            y=u + mu * (near - c),
            name="tangent",
            mode="lines",
            line=dict(color=GREEN, width=2, dash="dash"),
        )
    )
    # the black dot at the chosen c
    fig.add_trace(
        go.Scatter(
            x=[c],
            y=[u],
            name="chosen c",
            mode="markers",
            marker=dict(color="black", size=11),
        )
    )
    label_utility(fig, form, mu)

    # Step 3: the title reports u(c), u'(c) and the gain from one more unit. Fixed
    # axis ranges, so that you can see what changes when you move a slider
    fig.update_layout(
        title=(
            f"c = {c:.1f}:  u(c) = {u:.2f},  marginal utility u′(c) = {mu:.2f},  "
            f"one more unit adds {gain:.2f}"
        ),
        showlegend=False,
        xaxis=dict(title="Consumption, c", range=[0, 10.5]),
        yaxis=dict(title="Utility", range=[-2.5, 3.5]),
    )
    return fig
```

```python
# kind: widget
# Fig. 1 with a slider and buttons. `interact` turns each argument of flow_utility
# into a widget and calls the function again every time you move one;
# `ToggleButtons` is a row of buttons for a choice between a few options. The `;`
# at the end only hides an extra line of text.
interact(
    flow_utility,
    c=FloatSlider(value=2.0, min=0.5, max=9.5, step=0.5,
                  description="consumption c", style=WIDE),
    form=ToggleButtons(options=["log", "square root"], value="log",
                       description="utility"),
);
```

```python
# kind: website
# @title Website version: Fig. 1 with a precomputed slider for consumption
# one picture of Fig. 1 per value of c; the slider shows one at a time
slider_figure(
    flow_utility,
    "c",
    [0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 9.5],     # the values of c
    start=2.0,
    label="consumption c",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 2: The desire to smooth consumption

```python
# kind: drawing
# @title Drawing code: Fig. 2, a dotted guide down to the consumption axis
def add_guide(fig, x, top, label):
    """A dotted line from the consumption axis up to the point (x, top).

    Fig. 2 draws one under c1, c-bar and c2, with a label at the axis.

    Arguments
        fig   : the figure to draw on
        x     : the consumption level, on the horizontal axis
        top   : the height of the point: its utility
        label : the text at the axis ("" for none)
    Returns
        the same figure, with the guide added
    """
    # `add_shape` draws a line: from the bottom of the chart (-2.5) up to the point
    fig.add_shape(
        type="line",
        x0=x,
        x1=x,
        y0=-2.5,
        y1=top,
        line=dict(color=GRAY, width=1, dash="dot"),
    )
    # the label at the axis, unless it is empty
    if label:
        fig.add_annotation(
            x=x,
            y=-2.5,
            text=label,
            showarrow=False,
            yanchor="bottom",
            xshift=10,
            font=dict(size=15),
        )
    return fig
```

```python
# kind: model
def smoothing_gain(c1, c2, form="log"):
    """The smooth path against the uneven one, in utility (Fig. 2).

    With beta = 1 and R = 0:  c-bar = (c1 + c2) / 2, and the average utility of the
    uneven path is [u(c1) + u(c2)] / 2. The gain from smoothing is u(c-bar) minus it.

    Arguments
        c1, c2 : consumption today and in the future on the uneven path
        form   : "log" (the default) or "square root"
    Returns
        c_bar          : the same consumption in both periods, c-bar
        u1, u2, u_bar  : the utility of c1, of c2 and of c-bar
        average        : the average utility of the uneven path
    """
    # the same consumption in both periods, with the same total
    c_bar = (c1 + c2) / 2
    # the utility of each consumption level
    u1, u2, u_bar = utility(c1, form), utility(c2, form), utility(c_bar, form)
    # the average utility of the uneven path
    average = (u1 + u2) / 2
    return c_bar, u1, u2, u_bar, average
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, the points, their labels and the guides
def smoothing_points(fig, c1, c2, c_bar, u1, u2, u_bar, average):
    """The points of Fig. 2: u(c1), u(c-bar), u(c2) and the average utility.

    Black dots on the curve, an open circle for the average utility of the uneven
    path, and dotted guides down to the consumption axis (add_guide).

    Arguments
        fig            : the figure to draw on
        c1, c2, c_bar  : consumption today, in the future, and smooth
        u1, u2, u_bar  : their utilities
        average        : the average utility of the uneven path
    """
    # Step 1: the three points on the curve; only u(c-bar) gets a label
    fig.add_trace(
        go.Scatter(
            x=[c1, c_bar, c2],
            y=[u1, u_bar, u2],
            mode="markers+text",
            text=["", "u(c̄)", ""],
            textposition="top left",
            marker=dict(color="black", size=11),
        )
    )
    # Step 2: the open circle: average utility, the midpoint of the dashed line
    side = "bottom right"
    if c_bar > 8.5:
        side = "bottom left"    # near the right edge: keep the label inside the chart
    fig.add_trace(
        go.Scatter(
            x=[c_bar],
            y=[average],
            mode="markers+text",
            text=["average utility"],
            textposition=side,
            marker=dict(color="white", size=11, line=dict(color="black", width=1.5)),
        )
    )
    # Step 3: a dotted guide under each point. `a if condition else b` gives a when
    # the condition is true and b otherwise: c1 and c2 are labeled only when the
    # labels do not overlap
    for x, top, label in [(c1, u1, "c₁"), (c_bar, u_bar, "c̄"), (c2, u2, "c₂")]:
        add_guide(fig, x, top, label if label == "c̄" or abs(c2 - c1) >= 1.2 else "")
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, the gain from smoothing consumption
def smoothing_diagram(c1=1.0, c2=5.0, form="log"):
    """Utility from smoothing, u(c-bar), against the average of u(c1) and u(c2).

    Draws Fig. 2 (adapted from Fig. 16.2 in Jones).

    Arguments
        c1   : consumption today on the uneven path, c1
        c2   : consumption in the future on the uneven path, c2
        form : "log" (the default) or "square root"
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (smoothing_gain)
    c_bar, u1, u2, u_bar, average = smoothing_gain(c1, c2, form)
    grid = np.linspace(0.01, 10, 1000)

    # Step 2: the utility curve, and the dashed line between the two uneven points
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=grid,
            y=utility(grid, form),
            line=dict(color=BLUE, width=4),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=[c1, c2],
            y=[u1, u2],
            mode="lines",
            line=dict(color=GREEN, width=3, dash="dash"),
        )
    )
    # the points, their labels and the guides (smoothing_points)
    smoothing_points(fig, c1, c2, c_bar, u1, u2, u_bar, average)

    # Step 3: the curve's name at its right end
    fig.add_annotation(
        x=10,
        y=utility(10, form),
        text="u(c)",
        showarrow=False,
        xanchor="right",
        yshift=16,
    )
    # Step 4: the title compares u(c-bar) with the average utility
    fig.update_layout(
        title=(
            f"c̄ = {c_bar:.1f}:  u(c̄) = {u_bar:.2f}  "
            f"vs  average utility = {average:.2f}"
            f"   (gain from smoothing {u_bar - average:.2f})"
        ),
        showlegend=False,
        xaxis=dict(title="Consumption, c", range=[0, 10.5]),
        yaxis=dict(title="Utility", range=[-2.5, 3.5]),
    )
    return fig
```

```python
# kind: widget
# Fig. 2 with sliders for the two consumption levels, and buttons for the utility
interact(
    smoothing_diagram,
    c1=FloatSlider(value=1.0, min=0.5, max=9.5, step=0.5,
                   description="consumption today c₁", style=WIDE),
    c2=FloatSlider(value=5.0, min=0.5, max=9.5, step=0.5,
                   description="consumption in the future c₂", style=WIDE),
    form=ToggleButtons(options=["log", "square root"], value="log",
                       description="utility"),
);
```

```python
# kind: website
# @title Website version: Fig. 2 with a precomputed slider for future consumption
# one picture of Fig. 2 per value of c2
slider_figure(
    smoothing_diagram,
    "c2",
    [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0],     # the values of c2
    start=5.0,
    label="consumption in the future c₂",
)
```

```python
# kind: model
def constrained_today(f_today, y_today, y_future, R):
    """Consumption today when Irving cannot borrow.

    Equation (9): the plan of equation (6), but no more than f_today + y_today

    Arguments
        f_today            : financial wealth today
        y_today, y_future  : labor income today and in the future
        R                  : the real interest rate
    Returns
        c_today under the borrowing constraint
    """
    # the plan he would choose if he could borrow; `later` is c_future
    wanted, later = consumption_plan(f_today, y_today, y_future, R)
    # `min` picks the smaller number: he cannot spend more than he has today
    return min(wanted, f_today + y_today)
```

```python
# kind: model
# The MPC of each shock, with and without borrowing: the change in c_today
# divided by the extra 0.01
# Step 1: `shocks` is a dictionary: each entry pairs a name with three changes,
# to f_today, y_today and y_future
R, extra = 0.05, 0.01
shocks = {
    "income today +0.01": (0, extra, 0),
    "income in the future +0.01": (0, 0, extra),
    "financial wealth +0.01": (extra, 0, 0),
    # 0.01 more today, repaid with interest by a tax rise in the future
    "tax cut today, paid by a tax rise later": (0, extra, -extra * (1 + R)),
}
# Step 2: `.items()` hands the entries to the `for` loop one at a time
rows = []
for shock, (d_f, d_today, d_future) in shocks.items():
    # c_today before and after when Irving can borrow;
    # `consumption_plan(...)[0]` keeps only the first of its two results, c_today
    free_before = consumption_plan(f_today, y_today, y_future, R)[0]
    free_after = consumption_plan(f_today + d_f, y_today + d_today,
                                  y_future + d_future, R)[0]
    # the same when he cannot borrow (constrained_today)
    tied_before = constrained_today(f_today, y_today, y_future, R)
    tied_after = constrained_today(f_today + d_f, y_today + d_today,
                                   y_future + d_future, R)
    # Step 3: the two MPCs; + 0.0 turns a rounded -0.0 into 0.0
    free = round((free_after - free_before) / extra, 3) + 0.0
    tied = round((tied_after - tied_before) / extra, 3) + 0.0
    # `rows.append(...)` adds one row to the list
    rows.append([shock, free, tied])
# Step 4: `pd.DataFrame(rows, columns=[...])` turns the list of rows into a table
# with named columns
mpc = pd.DataFrame(
    rows,
    columns=["Irving receives ...", "MPC, can borrow", "MPC, cannot borrow"],
)
mpc
```

```python
# kind: model
# The MPC with T periods left (R = 0, beta = 1): one dollar spread over T periods
for T in [2, 3, 50, 80]:
    print(f"{T:>2} periods left: MPC = 1/{T} = {1 / T:.3f}")
```

```python
# kind: model
# Your turn: try it here

```

## Consumption in the data: debt, saving and wealth

### Fig. 3: Household debt as a percentage of GDP

```python
# kind: model
# Load the data of Fig. 3. `pd.read_csv` reads a data file into a DataFrame, a
# table with named columns, and `parse_dates=["date"]` turns the text in the
# `date` column into real dates
debt = pd.read_csv(DATA_URL + "fig16-3.csv", parse_dates=["date"])
# the same numbers, with dates as row labels
ratio = debt.set_index("date").debt_gdp_pct
# `.head()` shows the first five rows
debt.head()
```

```python
# kind: model
# The quarter of the highest debt ratio: `ratio.idxmax()` gives the date of the
# largest value, not the value itself
peak = ratio.idxmax()
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, household debt as a percentage of GDP
# Step 1: `px.area` draws a line and fills the area below it, like the textbook
fig = px.area(
    debt,
    x="date",
    y="debt_gdp_pct",
    labels={"date": "Year", "debt_gdp_pct": "Percent of GDP"},
    title="Household debt doubled from 1970 to 2008, then households deleveraged",
)
# the blue line, with a light gray fill
fig.update_traces(line=dict(color=BLUE, width=3), fillcolor="rgba(138, 150, 163, 0.3)")
# Step 2: an arrow to the peak; `peak.quarter` is its quarter, 1 to 4
fig.add_annotation(
    x=peak,
    y=ratio[peak],
    text=f"peak {ratio[peak]:.1f}% in {peak.year}Q{peak.quarter}",
    ax=-90,
    ay=-10,
    font=dict(size=13),
)
# Step 3: fixed axes, from mid-1969 to 2027
fig.update_xaxes(range=["1969-07-01", "2027-01-01"])
fig.update_yaxes(range=[40, 105], tickvals=[50, 60, 70, 80, 90, 100])
# Step 4: Bolivia, hidden until clicked in the legend: domestic credit to the
# private sector (households and firms together), a proxy, one value a year.
# It shares the U.S. axis, so the levels compare; the years below 40 percent
# fall under the chart's floor.
bolivia = pd.read_csv(DATA_URL + "bolivia.csv")
credit = bolivia[bolivia.series == "private_credit_gdp"]
fig.add_trace(
    go.Scatter(
        x=pd.to_datetime(credit.date.astype(str)),
        y=credit.value,
        name="Bolivia (private credit, % of GDP, proxy)",
        line=dict(color=BOLIVIA_RED, width=2),
    )
)
# the legend sits inside the plot, below the peak's label, so the plot keeps its
# width; a transparent background lets the grid show through
fig.update_layout(
    legend=dict(
        x=0.01,
        y=0.86,
        xanchor="left",
        yanchor="top",
        bgcolor="rgba(0,0,0,0)",
    ),
)
hide_bolivia(fig)
fig.show()
```

```python
# kind: model
# The textbook's debt facts, next to our data.
# Step 1: `ratio['1970':'1984']` keeps the quarters from 1970 to 1984
print(f"Highest value 1970-1984: {ratio['1970':'1984'].max():.1f}%"
      "   (textbook: typically less than 50)")
print(f"Average of 2000: {ratio['2000'].mean():.1f}%"
      "                (textbook: about 67)")
print(f"Peak: {ratio.max():.1f}% in {peak.year}Q{peak.quarter}"
      "             (textbook: nearly 100 by 2009)")
print(f"2008 average / 1970 average: {ratio['2008'].mean() / ratio['1970'].mean():.2f}"
      "  (textbook: doubled)")
# Step 2: the averages of three later years
for year in ["2009", "2014", "2019"]:
    print(f"Average of {year}: {ratio[year].mean():.1f}%")
```

```python
# kind: model
# Load household debt and GDP in dollars, today's data and the March 2023 vintage
levels = pd.read_csv(DATA_URL + "debt_levels.csv", parse_dates=["date"])
levels.head(3)
```

```python
# kind: model
# Debt / GDP in percent, straight from the two columns; `:,.0f` writes the number
# with commas and no decimals
naive = 100 * levels.debt_millions / levels.gdp_billions
print(f"Debt / GDP in 1970Q1: {naive[0]:,.0f} percent?")
```

```python
# kind: model
# The debt ratio in both vintages, with the units fixed
# Step 1: today's data: debt in millions, divided by 1,000 to get billions
levels["Data as of 2026"] = 100 * (levels.debt_millions / 1000) / levels.gdp_billions
# the March 2023 vintage, when both series were in billions
levels["Data as published in March 2023"] = (
    100 * levels.debt_billions_2023 / levels.gdp_billions_2023
)
# Step 2: the revision, today minus 2023, in percentage points
gap = levels["Data as of 2026"] - levels["Data as published in March 2023"]
# Step 3: our ratio against fig16-3.csv, then the largest revision and its date
print(f"Largest gap from fig16-3.csv: "
      f"{(levels['Data as of 2026'] - debt.debt_gdp_pct).abs().max():.4f}")
print(f"Revision, today minus 2023: largest {gap.min():.1f} points, "
      f"in {levels.date[gap.idxmin()]:%Y-%m}")
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, the debt ratio in two data vintages
# Step 1: one line per vintage: `y` lists two columns, so px.line draws two lines
fig = px.line(
    levels,
    x="date",
    y=["Data as of 2026", "Data as published in March 2023"],
    color_discrete_sequence=[BLUE, GREEN],
    labels={"date": "Year", "value": "Percent of GDP", "variable": "Vintage"},
    title="Revisions to GDP lowered the debt ratio after 2000 by up to 3.2 points",
)
# Step 2: the same fixed axes as Fig. 3
fig.update_xaxes(range=["1969-07-01", "2027-01-01"])
fig.update_yaxes(range=[40, 105], tickvals=[50, 60, 70, 80, 90, 100])
fig.show()
```

```python
# kind: model
# Load the BIS data: one row per country and quarter
debt_world = pd.read_csv(DATA_URL + "household_debt.csv", parse_dates=["date"])
debt_world.head(3)
```

```python
# kind: drawing
# @title Drawing code: Figs. 3, 4 and 5, one fixed color per country
# `px.colors.qualitative.Dark24` is a list of 24 colors, and `+` joins two lists
PALETTE = px.colors.qualitative.Dark24 + px.colors.qualitative.Light24   # 48 colors


def country_colors(names, fixed):
    """One fixed color per country, so that a country keeps its color.

    The multi-country charts of Figs. 3, 4 and 5 use it: a country keeps its color
    when we add or remove other countries.

    Arguments
        names : the names of all countries in the data
        fixed : countries with a color of their own, as {"United States": BLUE}
    Returns
        a dictionary: country name -> color
    """
    # Step 1: `enumerate` numbers the names as the loop runs (0, 1, 2, ...), and
    # `i % len(PALETTE)` is the remainder of the division, which starts again at 0
    # when the colors run out
    colors = {}
    for i, name in enumerate(sorted(names)):
        colors[name] = PALETTE[i % len(PALETTE)]
    # Step 2: `colors.update(fixed)` overwrites some entries: the textbook's
    # countries keep the colors of the book
    colors.update(fixed)
    return colors
```

```python
# kind: drawing
# @title Drawing code: Figs. 3, 4 and 5, the latest values for the chart titles
def latest_text(data, column, time):
    """The latest value of each chosen country, for a chart title.

    Highest first; with 3 or more countries, only the maximum and the minimum.

    Arguments
        data   : the rows of the chosen countries
        column : the column to report, e.g. "debt_gdp"
        time   : the column with the dates or the years
    Returns
        a line of text such as "latest: United States 67.2"
    """
    if len(data) == 0:
        return "choose at least one country"
    # Step 1: sorted by time, `.groupby("country").tail(1)` keeps the last row of
    # each country; then from the highest value down
    last = data.sort_values(time).groupby("country").tail(1)
    last = last.sort_values(column, ascending=False)
    # Step 2: with 3 or more countries, `.iloc[[0, -1]]` keeps the first and the
    # last row: the maximum and the minimum
    words = ["", ""]
    if len(last) > 2:
        last, words = last.iloc[[0, -1]], ["max ", "min "]
    # Step 3: `.iterrows()` hands over the rows one at a time, and `enumerate`
    # numbers them; `for i, (_, row) in ...` unpacks the number and the row
    parts = []
    for i, (_, row) in enumerate(last.iterrows()):
        parts.append(f"{words[i]}{row.country} {row[column]:.1f}")
    return "latest: " + ", ".join(parts)
```

```python
# kind: drawing
# @title Drawing code: Fig. 3, household debt in the chosen countries
# Bolivia: domestic credit to the private sector, a proxy (households and firms
# together; the BIS has no Bolivian household debt), one value per year
BOLIVIA_DEBT = "Bolivia (credit to the private sector, proxy)"
credit = bolivia[bolivia.series == "private_credit_gdp"]
bolivia_debt = pd.DataFrame(
    {
        "country": BOLIVIA_DEBT,
        "date": pd.to_datetime(credit.date.astype(str)),
        "debt_gdp": credit.value,
        "region": "Americas",
    }
)
# the countries you can choose: the 43 of the BIS, then Bolivia
debt_choices = pd.concat([debt_world, bolivia_debt], ignore_index=True)
# each country keeps its color; the United States is blue, as in Fig. 3, and
# Bolivia red
DEBT_COLORS = country_colors(
    debt_world.country.unique(),
    {"United States": BLUE, BOLIVIA_DEBT: BOLIVIA_RED},
)


def debt_by_country(countries=("United States",)):
    """Household debt in percent of GDP, for any countries (BIS data).

    Draws Fig. 3 for any countries (inspired by Fig. 16.3 in Jones).

    Arguments
        countries : a tuple of country names, e.g. ("United States", "Canada")
    Returns
        a Plotly figure
    """
    # Step 1: `.isin(countries)` keeps the rows of the chosen countries
    chosen = debt_choices[debt_choices.country.isin(countries)]
    # two fixed scales: up to 105 percent, or 140 for the most indebted countries
    top = 105
    if chosen.debt_gdp.max() > 100:
        top = 140
    # Step 2: one line per country; the title reports the latest values
    fig = px.line(
        chosen,
        x="date",
        y="debt_gdp",
        color="country",
        hover_name="country",
        color_discrete_map=DEBT_COLORS,
        range_x=["1969-07-01", "2027-01-01"],
        range_y=[0, top],
        labels={"date": "Year", "debt_gdp": "Percent of GDP", "country": "Country"},
        title="Household debt, % of GDP, " + latest_text(chosen, "debt_gdp", "date"),
    )
    # Step 3: `list(range(20, top, 20))` is the list 20, 40, 60, ... below top
    # (no 0 next to the first year)
    fig.update_yaxes(tickvals=list(range(20, top, 20)))
    fig.update_layout(legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 3 with a list of countries. `SelectMultiple` is a list in which you can pick
# several entries: hold Ctrl (Cmd on a Mac) and click. The function then receives
# a tuple of names, such as ("United States", "Canada").
interact(
    debt_by_country,
    countries=SelectMultiple(options=sorted(debt_choices.country.unique()),
                             value=("United States",), rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: helper
# @title Helper for the multi-country website figures (run it; no need to read it)
# the G7 countries, for the G7 button
G7 = ["Canada", "France", "Germany", "Italy", "Japan", "United Kingdom",
      "United States"]


def legend_menu(fig, data, shown):
    """Website version of a multi-country chart: a legend and buttons for groups.

    The countries in `shown` are drawn, every other country is one click away in the
    legend, and buttons show a group (the textbook's countries, the G7, a region,
    all). Traces that are not countries, such as averages, always stay visible.
    The website versions of Figs. 3, 4 and 5 use it.

    Arguments
        fig   : a chart with one line per country
        data  : its data, with the columns country and region
        shown : the countries drawn at first
    Returns
        the same figure, with the buttons
    """
    # Step 1: the groups of countries, one per button
    countries = set(data.country)
    groups = {"Textbook": list(shown), "G7": G7}
    for region in sorted(data.region.unique()):
        groups[region] = list(data[data.region == region].country.unique())
    groups["All"] = list(countries)
    # Step 2: at first only the countries in `shown`; "legendonly" hides a line
    # until you click its name in the legend
    for trace in fig.data:
        if trace.name in countries and trace.name not in shown:
            trace.visible = "legendonly"
    # Step 3: one button per group, which shows that group's countries
    buttons = []
    for label, members in groups.items():
        visible = []
        for trace in fig.data:
            visible.append(
                True if trace.name not in countries or trace.name in members
                else "legendonly"
            )
        buttons.append(dict(label=label, method="restyle", args=[{"visible": visible}]))
    # Step 4: the row of buttons above the chart, with room for it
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
# @title Website version: Fig. 3 for all 43 countries (buttons and legend)
# Step 1: the chart with every country
fig = debt_by_country(tuple(debt_choices.country.unique()))
fig.update_layout(
    title="Household debt in 43 countries, percent of GDP (BIS)",
    height=560,
)
# Step 2: the United States shown, the others one click away (legend_menu);
# Bolivia's proxy is tagged and stays in the legend (hide_bolivia)
hide_bolivia(legend_menu(fig, debt_choices, ["United States"]))
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 4: The personal saving rate

```python
# kind: model
# Load the saving rate: quarterly (the data of Fig. 4) and monthly
saving = pd.read_csv(DATA_URL + "fig16-4.csv", parse_dates=["date"])
monthly = pd.read_csv(DATA_URL + "saving_rate_monthly.csv", parse_dates=["date"])
# the two series, with dates as row labels
rate_q = saving.set_index("date").saving_rate
rate_m = monthly.set_index("date").saving_rate
# `.tail(3)` shows the last three rows
monthly.tail(3)
```

```python
# kind: model
# From months to quarters: the average of the three months of each quarter.
# Step 1: `.resample("QS")` groups the monthly series into quarters ("QS" labels
# each quarter by its first day); `.mean()` averages each group and `.count()`
# counts its months
by_quarter = rate_m.resample("QS")
quarterly = by_quarter.mean()
months = by_quarter.count()
print(months.tail(2))
# Step 2: `quarterly[months == 3]` keeps only the quarters with all three months
complete = quarterly[months == 3]
print(f"Largest gap from fig16-4.csv: {(complete - rate_q).abs().max():.4f}")
```

```python
# kind: model
def when(date, frequency):
    """A date as '2020Q2' for quarterly data, or as 'Apr 2020' for monthly data.

    Used in the titles of Fig. 4 and in its Key numbers.

    Arguments
        date      : a date
        frequency : "quarterly" or "monthly"
    Returns
        the date as text
    """
    if frequency == "quarterly":
        return f"{date.year}Q{date.quarter}"
    # `:%b %Y` writes the short name of the month, then the year
    return f"{date:%b %Y}"


def saving_extremes(frequency="quarterly"):
    """The saving rate at one frequency, and the dates of its extremes (Fig. 4).

    The data of Fig. 4: quarterly averages (fig16-4.csv) or the monthly values.

    Arguments
        frequency : "quarterly" or "monthly"
    Returns
        data      : the table to plot
        rate      : the saving rate, with dates as row labels
        high, low : the dates of the highest and of the lowest value
    """
    # Step 1: the quarterly or the monthly series
    if frequency == "quarterly":
        data, rate = saving, rate_q
    else:
        data, rate = monthly, rate_m
    # Step 2: `.idxmax()` and `.idxmin()` give the dates of the extremes
    high, low = rate.idxmax(), rate.idxmin()
    return data, rate, high, low
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, the personal saving rate
def saving_chart(frequency="quarterly"):
    """The personal saving rate, as quarterly averages or as monthly values.

    Draws Fig. 4 (inspired by Fig. 16.4 in Jones).

    Arguments
        frequency : "quarterly" (the default) or "monthly"
    Returns
        a Plotly figure
    """
    # Step 1: the data and its extremes (saving_extremes)
    data, rate, high, low = saving_extremes(frequency)
    # Step 2: the area chart; the title reports the highest and the lowest value
    fig = px.area(
        data,
        x="date",
        y="saving_rate",
        labels={"date": "Year", "saving_rate": "Percent of disposable income"},
        title=(
            f"{frequency.capitalize()} data: "
            f"highest {rate[high]:.1f}% ({when(high, frequency)}), "
            f"lowest {rate[low]:.1f}% ({when(low, frequency)})"
        ),
    )
    # the blue line, with a light gray fill
    fig.update_traces(
        line=dict(color=BLUE, width=2.5),
        fillcolor="rgba(138, 150, 163, 0.3)",
    )
    # Step 3: fixed axes (no 0 next to the first year)
    fig.update_xaxes(range=["1969-07-01", "2027-01-01"])
    fig.update_yaxes(range=[0, 35], tickvals=[5, 10, 15, 20, 25, 30, 35])
    # Step 4: Bolivia, hidden until clicked in the legend: gross national saving
    # (households, firms and the government), a proxy, one value per year
    gns = bolivia[bolivia.series == "gross_national_saving"]
    fig.add_trace(
        go.Scatter(
            x=pd.to_datetime(gns.date.astype(str)),
            y=gns.value,
            name="Bolivia (gross national saving, % of GNI, proxy)",
            line=dict(color=BOLIVIA_RED, width=2),
        )
    )
    # the legend inside the plot, right of the buttons: the plot keeps its width;
    # a transparent background lets the grid show through
    fig.update_layout(
        legend=dict(
            x=0.3,
            y=0.98,
            xanchor="left",
            yanchor="top",
            bgcolor="rgba(0,0,0,0)",
        )
    )
    return hide_bolivia(fig)
```

```python
# kind: widget
# Fig. 4 with two buttons, for quarterly or for monthly data
interact(
    saving_chart,
    frequency=ToggleButtons(options=["quarterly", "monthly"], value="quarterly",
                            description="data"),
);
```

```python
# kind: website
# @title Website version: Fig. 4 with buttons for quarterly and monthly data
# Step 1: both charts in one figure: the monthly line is added, hidden at first
fig = saving_chart("quarterly")
by_month = saving_chart("monthly")
fig.add_trace(by_month.data[0])
fig.data[2].visible = False             # the monthly line comes after Bolivia's
# Step 2: two buttons; each shows one line and its title
buttons = [
    dict(
        label="quarterly",
        method="update",
        args=[
            {"visible": [True, "legendonly", False]},
            {"title.text": fig.layout.title.text},
        ],
    ),
    dict(
        label="monthly",
        method="update",
        args=[
            {"visible": [False, "legendonly", True]},
            {"title.text": by_month.layout.title.text},
        ],
    ),
]
# Step 3: the row of buttons, at the top left of the chart
fig.update_layout(
    updatemenus=[
        dict(
            type="buttons",
            direction="right",
            x=0.01,
            y=0.98,
            xanchor="left",
            yanchor="top",
            buttons=buttons,
        )
    ]
)
fig
```

```python
# kind: model
# The textbook's saving facts, next to our data.
# Step 1: averages over periods; `rate_q['1970':'1979']` keeps the 1970s
print(f"1970-1979 average: {rate_q['1970':'1979'].mean():.1f}%   "
      f"1980-1984: {rate_q['1980':'1984'].mean():.1f}%"
      "   (textbook: more than 10)")
print(f"2005-2007 average: {rate_q['2005':'2007'].mean():.1f}%"
      "                   (textbook: around 3)")
print(f"2007 average of the months: {rate_m['2007'].mean():.1f}%"
      "            (textbook exercise: 2.5)")
# Step 2: the latest quarter and the latest month; `.iloc[-1]` is the last value
print(f"Latest quarter ({when(rate_q.index[-1], 'quarterly')}): "
      f"{rate_q.iloc[-1]:.1f}%;   "
      f"latest month ({when(rate_m.index[-1], 'monthly')}): {rate_m.iloc[-1]:.1f}%")
```

```python
# kind: model
# Load the OECD saving rates: one row per country and year
saving_world = pd.read_csv(DATA_URL + "saving_rates.csv")
saving_world.head(3)
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, household saving in the chosen countries
# Bolivia: gross national saving, a proxy (households, firms and the government;
# Bolivia publishes no household saving rate), one value per year
BOLIVIA_SAVING = "Bolivia (gross national saving, proxy)"
gns = bolivia[bolivia.series == "gross_national_saving"]
bolivia_saving = pd.DataFrame(
    {
        "country": BOLIVIA_SAVING,
        "year": gns.date,
        "saving_rate": gns.value,
        "region": "Americas",
    }
)
# the countries you can choose: the 35 of the OECD, then Bolivia
saving_choices = pd.concat([saving_world, bolivia_saving], ignore_index=True)
# each country keeps its color; the United States is blue, and Bolivia red
SAVING_COLORS = country_colors(
    saving_world.country.unique(),
    {"United States": BLUE, BOLIVIA_SAVING: BOLIVIA_RED},
)


def saving_by_country(countries=("United States",)):
    """Net household saving, percent of net disposable income, for any countries.

    Draws Fig. 4 for any countries (inspired by Fig. 16.4 in Jones; OECD, annual).

    Arguments
        countries : a tuple of country names, e.g. ("United States", "Japan")
    Returns
        a Plotly figure
    """
    # Step 1: the rows of the chosen countries
    chosen = saving_choices[saving_choices.country.isin(countries)]
    # two fixed scales: -5 to 20 percent, or -30 to 45 for the extreme countries
    low, high = -5, 20
    if chosen.saving_rate.min() < -5 or chosen.saving_rate.max() > 20:
        low, high = -30, 45
    # Step 2: one line per country; the title reports the latest values
    fig = px.line(
        chosen,
        x="year",
        y="saving_rate",
        color="country",
        hover_name="country",
        color_discrete_map=SAVING_COLORS,
        range_x=[1969, 2026],
        range_y=[low, high],
        labels={
            "year": "Year",
            "saving_rate": "Percent of disposable income",
            "country": "Country",
        },
        title="Saving, % of income, " + latest_text(chosen, "saving_rate", "year"),
    )
    # Step 3: the zero line: below it, households spend more than their income
    fig.add_hline(y=0, line=dict(color="black", width=1))
    fig.update_layout(legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 4 for the countries you pick (hold Ctrl, or Cmd on a Mac, to pick several)
interact(
    saving_by_country,
    countries=SelectMultiple(options=sorted(saving_choices.country.unique()),
                             value=("United States",), rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: household saving rates in 35 countries (buttons and legend)
# Step 1: the chart with every country
fig = saving_by_country(tuple(saving_choices.country.unique()))
fig.update_layout(
    title=(
        "Household saving rates in 35 countries, "
        "percent of disposable income (OECD)"
    ),
    height=560,
)
# Step 2: the United States shown, the others one click away (legend_menu);
# Bolivia's proxy is tagged and stays in the legend (hide_bolivia)
hide_bolivia(legend_menu(fig, saving_choices, ["United States"]))
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 5: Household wealth as a ratio to income

```python
# kind: model
# Load the data of Fig. 5: net worth in years of disposable income
wealth = pd.read_csv(DATA_URL + "fig16-5.csv", parse_dates=["date"])
# the same numbers, with dates as row labels
net_worth = wealth.set_index("date").networth_dpi_ratio
wealth.head()
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, household wealth as a ratio to income
# Step 1: the turning points. In the dictionary EVENTS, each key is a label and
# each value holds a date and the length of the arrow (negative: label above)
EVENTS = {
    "dot-com peak": ("1999-10-01", -40),
    "housing peak": ("2006-10-01", -40),
    "financial crisis": ("2009-04-01", 40),
}
# Step 2: the area chart; the title reports the first and the latest ratio
fig = px.area(
    wealth,
    x="date",
    y="networth_dpi_ratio",
    labels={"date": "Year", "networth_dpi_ratio": "Net worth / disposable income"},
    title=(
        f"Household wealth rose from {net_worth.iloc[0]:.1f} "
        f"to {net_worth.iloc[-1]:.1f} times disposable income"
    ),
)
fig.update_traces(line=dict(color=BLUE, width=3), fillcolor="rgba(138, 150, 163, 0.3)")
# Step 3: one labeled arrow per turning point; `pd.Timestamp(...)` turns text
# into a date
for label, (date, offset) in EVENTS.items():
    day = pd.Timestamp(date)
    fig.add_annotation(
        x=day,
        y=net_worth[day],
        text=f"{label}: {net_worth[day]:.2f}",
        ax=0,
        ay=offset,
        font=dict(size=12),
    )
# Step 4: fixed axes
fig.update_xaxes(range=["1969-07-01", "2027-01-01"])
fig.update_yaxes(range=[3, 9], tickvals=[4, 5, 6, 7, 8, 9])
fig.show()
```

```python
# kind: model
# Saving and wealth side by side, one row per quarter
# Step 1: `merge` joins two tables on a common column, here `date`, like matching
# rows by ID in a spreadsheet
both = saving.merge(wealth, on="date")
# Step 2: labels for the chart. `.dt.year` takes the year out of a date, `//`
# divides and drops the remainder (1987 // 10 * 10 is 1980), and `.astype(str)`
# turns numbers into text
both["decade"] = (both.date.dt.year // 10 * 10).astype(str) + "s"
both["quarter"] = both.date.dt.year.astype(str) + "Q" + both.date.dt.quarter.astype(str)
# Step 3: the correlation of the two series
corr = both.saving_rate.corr(both.networth_dpi_ratio)
print(f"{len(both)} quarters; correlation between saving and wealth: {corr:.2f}")
both.head(3)
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, the saving rate against wealth
# one point per quarter, colored by decade, and one straight line for all decades
fig = px.scatter(
    both,
    x="networth_dpi_ratio",
    y="saving_rate",
    color="decade",
    hover_name="quarter",
    trendline="ols",
    trendline_scope="overall",
    color_discrete_sequence=["#9ecae1", "#5aa0d8", BLUE, GREEN, TEAL, "#0b4f47"],
    range_x=[4, 9],
    range_y=[-1, 27],
    labels={
        "networth_dpi_ratio": "Net worth / disposable income",
        "saving_rate": "Personal saving rate (percent)",
        "decade": "Decade",
    },
    title=f"Households saved less when they were wealthier (correlation {corr:.2f})",
)
fig.show()
```

```python
# kind: model
# Load the OECD household wealth data: one row per country and year
wealth_world = pd.read_csv(DATA_URL + "household_wealth.csv")
wealth_world.head(3)
```

```python
# kind: drawing
# @title Drawing code: Fig. 5, household wealth in the chosen countries
# each country keeps its color; the United States is blue
WEALTH_COLORS = country_colors(wealth_world.country.unique(), {"United States": BLUE})


def wealth_by_country(countries=("United States",)):
    """Household net worth in years of disposable income, for any countries.

    Draws Fig. 5 for any countries (inspired by Fig. 16.5 in Jones; OECD, annual).

    Arguments
        countries : a tuple of country names, e.g. ("United States", "Spain")
    Returns
        a Plotly figure
    """
    # Step 1: the rows of the chosen countries
    chosen = wealth_world[wealth_world.country.isin(countries)]
    # two fixed scales: 3 to 9 years of income, or 0 to 13 for the extreme countries
    low, high = 3, 9
    if chosen.net_worth_ratio.min() < 3 or chosen.net_worth_ratio.max() > 9:
        low, high = 0, 13
    # Step 2: one line per country; the title reports the latest values
    fig = px.line(
        chosen,
        x="year",
        y="net_worth_ratio",
        color="country",
        hover_name="country",
        color_discrete_map=WEALTH_COLORS,
        range_x=[1994, 2026],
        range_y=[low, high],
        labels={
            "year": "Year",
            "net_worth_ratio": "Net worth / disposable income",
            "country": "Country",
        },
        title="Net worth / income, " + latest_text(chosen, "net_worth_ratio", "year"),
    )
    fig.update_layout(legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 5 for the countries you pick (hold Ctrl, or Cmd on a Mac, to pick several)
interact(
    wealth_by_country,
    countries=SelectMultiple(options=sorted(wealth_world.country.unique()),
                             value=("United States",), rows=8,
                             description="countries", style=WIDE),
);
```

```python
# kind: website
# @title Website version: household wealth in 26 countries (buttons and legend)
# Step 1: the chart with every country
fig = wealth_by_country(tuple(wealth_world.country.unique()))
fig.update_layout(
    title="Household net worth in 26 countries, in years of disposable income (OECD)",
    height=560,
)
# Step 2: the United States shown, the others one click away (legend_menu)
legend_menu(fig, wealth_world, ["United States"])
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
for country, growth, rate in [("China", 0.089, 0.020), ("United States", 0.014, 0.029)]:
    patience = (1 + growth) / (1 + rate)                 # equation (4) solved for beta
    print(f"{country}: beta = {patience:.3f}")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
T, W = 60, 40
for year, d in [(1994, 0.202), (2024, 0.507)]:
    s = 1 - (W / T) * (1 + d)                       # part (b)
    print(f"{year}: d = {d}, model saving rate = {100 * s:.1f}%")
print(f"No saving when d = (T - W)/W = {(T - W) / W:.2f}")
```

### Data-based problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
us_debt = pd.read_csv(DATA_URL + "fig16-3.csv", parse_dates=["date"])
us_saving = pd.read_csv(DATA_URL + "fig16-4.csv", parse_dates=["date"])
us_both = us_debt.merge(us_saving, on="date")
us_before = us_both[us_both.date.dt.year <= 2007]
us_after = us_both[us_both.date.dt.year >= 2008]
for name, part in [("1970-2007", us_before), ("2008-2026", us_after)]:
    link = part.debt_gdp_pct.corr(part.saving_rate)
    print(f"{name}: {len(part)} quarters, correlation {link:.2f}")
print(us_before.iloc[[0, -1]])
print(us_after.iloc[[0, -1]])
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
debt_q = pd.read_csv(DATA_URL + "household_debt.csv", parse_dates=["date"])
debt_q["year"] = debt_q.date.dt.year
debt_y = debt_q.groupby(["country", "year"]).debt_gdp.mean().reset_index()     # yearly averages
debt_wide = debt_y.pivot_table(index="country", columns="year", values="debt_gdp")
save_y = pd.read_csv(DATA_URL + "saving_rates.csv")
save_wide = save_y.pivot_table(index="country", columns="year", values="saving_rate")
crisis = pd.DataFrame({"debt rise 2000-07": debt_wide[2007] - debt_wide[2000],
                       "saving change 2007-09": save_wide[2009] - save_wide[2007]}).dropna()
rose = (crisis["saving change 2007-09"] > 0).sum()
crisis_corr = crisis["debt rise 2000-07"].corr(crisis["saving change 2007-09"])
print(f"{len(crisis)} countries; saving rose in {rose}; correlation {crisis_corr:.2f}")
crisis.sort_values("debt rise 2000-07").round(1)
```

### Modeling problems

```python
# kind: widget
def loan_or_rebate(limit=0.0, rebate=0.0):
    """Fig. 2 for the baseline Irving (R = 0) who may borrow up to `limit` and gets a rebate repaid by a later tax."""
    y_now, y_later = 1.0 + rebate, 5.0 - rebate             # the later tax repays the rebate (R = 0)
    wanted = consumption_plan(0.0, y_now, y_later, 0.0)[0]  # equation (6): half of total wealth
    c1 = min(wanted, y_now + limit)                         # equation (9), with a loan of at most `limit`
    c2 = y_now + y_later - c1                               # the rest is spent in the future
    fig = smoothing_diagram(c1, c2, "log")
    fig.update_layout(title=f"c₁ = {c1:.2f} today, c₂ = {c2:.2f} later:  lifetime utility "
                            f"{lifetime_utility(c1, c2):.3f}  (free borrowing {2 * np.log(3):.3f})")
    return fig


interact(loan_or_rebate,
         limit=FloatSlider(value=0.0, min=0.0, max=3.0, step=0.25, description="loan limit L", style=WIDE),
         rebate=FloatSlider(value=0.0, min=0.0, max=3.0, step=0.25, description="rebate Δ", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for size in [0.0, 1.0, 2.0, 3.0]:
    c1 = constrained_today(0.0, 1.0 + size, 5.0 - size, 0.0)    # rebate `size`, repaid by a later tax
    c2 = 6.0 - c1                                               # total resources are 6 with R = 0
    print(f"rebate {size}: c_today = {c1:.2f}, c_future = {c2:.2f}, lifetime utility {lifetime_utility(c1, c2):.3f}")
print(f"Smooth path with the utility of (1, 5): {np.sqrt(5):.3f} per period")
```

```python
# kind: widget
def insurance(spread=2.0):
    """Fig. 2 for risky future income 5 - spread or 5 + spread (R = 0, beta = 1); c_today from a grid search."""
    grid = np.linspace(0.01, 5.99 - spread, 20001)              # c_today that keeps consumption positive
    low, high = 6.0 - spread - grid, 6.0 + spread - grid        # future income + saving (1 - c_today)
    U = np.log(grid) + 0.5 * np.log(low) + 0.5 * np.log(high)   # expected lifetime utility
    best = np.argmax(U)
    extra = round(3.0 - grid[best], 2) + 0.0                     # precautionary saving; + 0.0 avoids -0.0
    fig = smoothing_diagram(low[best], high[best], "log")
    fig.update_layout(title=f"spread {spread:.2f}: c_today = {grid[best]:.2f}, precautionary saving {extra:.2f}; "
                            f"future c {low[best]:.2f} or {high[best]:.2f}")
    return fig


interact(insurance,
         spread=FloatSlider(value=2.0, min=0.0, max=4.0, step=0.25, description="income spread s", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for s in [0.0, 1.0, 2.0, 3.0, 4.0]:
    c = (18 - np.sqrt(36 + 8 * s ** 2)) / 4                  # the formula of part (b)
    low, high = 6 - s - c, 6 + s - c                          # future consumption, bad and good case
    print(f"s = {s}: c_today = {c:.3f}, precautionary saving {3 - c:.3f} (approx. {s ** 2 / 6:.3f}); "
          f"1/c = {1 / c:.4f}, average of 1/c_future = {0.5 / low + 0.5 / high:.4f}")
```
