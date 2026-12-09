# Code: 15. DSGE Models: The Frontier of Business Cycle Research

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch15-dsge-models-the-frontier-of-business-cycle-research.html

## Learning goals

## Model overview

### The building blocks of a DSGE model

### Real business cycles: the Solow model with TFP shocks

### The labor market of a DSGE model

### New Keynesian additions: sticky wages and sticky prices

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
# sliders and buttons for the interactive figures
from ipywidgets import interact, fixed, FloatSlider, IntSlider, ToggleButtons, Dropdown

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
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch15/"
```

```python
# kind: folded
# @title Helper for the website versions (run this cell; you do not need to read it)
def slider_figure(make_figure, name, values, start, label=None):
    """Join precomputed versions of a figure with one slider (the website cannot run Python).

    Arguments
        make_figure : the function that draws the figure, e.g. labor_market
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
    # Step 2: copy every curve into one figure; only the start value's are visible.
    # `go.Figure` starts a chart, and `add_trace` adds one line or set of points to it.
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
        # `.startswith("Bolivia")` is True for the names that begin with "Bolivia"
        if (trace.name or "").startswith("Bolivia"):
            trace.meta = "BOL"
            trace.visible = "legendonly"
    return fig
```

### The model as functions

```python
# kind: model
# The baseline: TFP A-bar, capital K, labor-supply scale ell-bar and consumption c
A_BAR, K_BAR, ELL_BAR, C_BAR = 1.0, 1.0, 0.9, 0.6


# `def` creates a function. Its inputs are the arguments in parentheses.
# `A=A_BAR` gives A a default value, used whenever we do not pass one.
# The text in triple quotes describes the function.
def demand_wage(L, A=A_BAR, tau=0.0):
    """The labor demand curve, written as a wage.

    Equation (5):  w = (1 - tau) (2/3) A K^(1/3) / L^(1/3)

    Arguments
        L   : employment (hours of work)
        A   : TFP, A-bar
        tau : the sales tax rate (0 unless we pass another value)
    Returns
        the real wage w at which firms want to hire L
    """
    # `return` gives back the result; `**` means "to the power of",
    # so `L ** (1 / 3)` is the cube root of L
    return (1 - tau) * (2 / 3) * A * K_BAR ** (1 / 3) / L ** (1 / 3)


def supply_wage(L, c=C_BAR, ell=ELL_BAR):
    """The labor supply curve, written as a wage.

    Equation (6) solved for w:  w = c L / ell

    Arguments
        L   : employment (hours of work)
        c   : consumption
        ell : the willingness to work, ell-bar
    Returns
        the real wage w at which households want to work L
    """
    # the wage that makes the household's best choice of hours equal to L
    return c * L / ell


def labor_demand(w, A=A_BAR, tau=0.0):
    """Labor demanded at the real wage w.

    Equation (5) solved for L:  L = ((1 - tau) (2/3) A K^(1/3) / w)^3

    Arguments
        w   : the real wage
        A   : TFP, A-bar
        tau : the sales tax rate
    Returns
        the employment L that firms demand
    """
    # the marginal product of labor equals the after-tax wage at this L
    return ((1 - tau) * (2 / 3) * A * K_BAR ** (1 / 3) / w) ** 3


def labor_supply(w, c=C_BAR, ell=ELL_BAR):
    """Labor supplied at the real wage w.

    Equation (6):  L = ell w / c

    Arguments
        w   : the real wage
        c   : consumption
        ell : the willingness to work, ell-bar
    Returns
        the employment L that households supply
    """
    # a higher wage raises hours, higher consumption lowers them
    return ell * w / c
```

```python
# kind: model
def equilibrium(A=A_BAR, tau=0.0, c=C_BAR, ell=ELL_BAR):
    """The labor market clears: employment L* and the real wage w*.

    Equation (7):  L* = ((1 - tau) (2/3) A K^(1/3) ell / c)^(3/4),  w* = c L* / ell

    Arguments
        A   : TFP, A-bar
        tau : the sales tax rate
        c   : consumption
        ell : the willingness to work, ell-bar
    Returns
        two numbers: employment L* and the real wage w*
    """
    # Step 1: employment where labor demand equals labor supply
    L = ((1 - tau) * (2 / 3) * A * K_BAR ** (1 / 3) * ell / c) ** 0.75
    # Step 2: the wage read off the supply curve. A function can return two
    # results at once, separated by a comma.
    return L, supply_wage(L, c, ell)


def output(L, A=A_BAR):
    """Output, from the production function with capital fixed.

    Equation (2):  Y = A K^(1/3) L^(2/3)

    Arguments
        L : employment
        A : TFP, A-bar
    Returns
        output Y
    """
    # capital K is fixed in the short run, so only A and L move output
    return A * K_BAR ** (1 / 3) * L ** (2 / 3)


def labor_needed(Y, A=A_BAR):
    """Sticky prices: the labor firms need to produce the output demanded.

    Equation (9):  L = (Y / (A K^(1/3)))^(3/2)

    Arguments
        Y : the output demanded
        A : TFP, A-bar
    Returns
        the employment L that produces Y
    """
    # the production function (2) solved for L
    return (Y / (A * K_BAR ** (1 / 3))) ** 1.5


def solow_residual(g_Y, g_K, g_L):
    """TFP growth measured as a Solow residual.

    Equation (3):  g_A = g_Y - (1/3) g_K - (2/3) g_L

    Arguments
        g_Y, g_K, g_L : the growth rates of output, capital and hours (percent)
    Returns
        TFP growth g_A, the part of output growth that capital and hours do not explain
    """
    # output growth minus the contributions of capital and labor
    return g_Y - g_K / 3 - 2 * g_L / 3
```

### Checking the key results

```python
# kind: model
# Step 1: the baseline equilibrium, equation (7). `L0, w0 = equilibrium()`
# unpacks the two results into two variables.
L0, w0 = equilibrium()
Y_0 = output(L0)

# Step 2: show the numbers. An f-string, f"... {value:.2f}", puts a value into
# the text; ":.2f" means "two decimals".
print(f"Employment L* = {L0:.2f},  real wage w* = {w0:.3f},  output Y = {Y_0:.2f}")
print(f"Consumption share c/Y = {C_BAR / Y_0:.2f},  labor share wL/Y = {w0 * L0 / Y_0:.3f}")
# Step 3: both curves must pass through (L*, w*)
print(f"Labor demand and labor supply at w*: {labor_demand(w0):.3f} and {labor_supply(w0):.3f}")
print(f"Wage on the demand curve at L*: {demand_wage(L0):.3f},  on the supply curve: {supply_wage(L0):.3f}")
```

```python
# kind: model
# Step 1: the wage and a given amount of saving
w, S = 2 / 3, 2 / 3 - 0.6
# Step 2: candidate hours of work L. `np.linspace(0.5, 1.5, 200001)` gives
# 200,001 evenly spaced numbers from 0.5 to 1.5; arithmetic on them works on
# all of them at once.
hours = np.linspace(0.5, 1.5, 200001)
cons = w * hours - S                            # the budget: c + S = w L
# Step 3: utility of each choice; `np.log` is the natural logarithm
U = np.log(cons) - 0.5 * hours ** 2 / ELL_BAR
# Step 4: `np.argmax(U)` is the position of the largest utility, and
# `hours[best]` the hours at that position
best = np.argmax(U)
print(f"Best hours L = {hours[best]:.4f},  consumption c = {cons[best]:.4f}")
print(f"Labor supply curve, equation (6): ell w / c = {labor_supply(w, cons[best]):.4f}")
```

```python
# kind: model
# Step 1: one variable 1% higher at a time; percentage changes against the baseline
L1, w1 = equilibrium(A=1.01)
print(f"1% higher A:   L* {100 * (L1 / L0 - 1):+.3f}%,  w* {100 * (w1 / w0 - 1):+.3f}%")
L1, w1 = equilibrium(c=0.6 * 1.01)
print(f"1% higher c:   L* {100 * (L1 / L0 - 1):+.3f}%,  w* {100 * (w1 / w0 - 1):+.3f}%")
L1, w1 = equilibrium(ell=0.9 * 1.01)
print(f"1% higher ell: L* {100 * (L1 / L0 - 1):+.3f}%,  w* {100 * (w1 / w0 - 1):+.3f}%")
# Step 2: output with 1% higher TFP, which also raises L*
L1, w1 = equilibrium(A=1.01)
print(f"1% higher A:   Y* {100 * (output(L1, 1.01) / Y_0 - 1):+.3f}%")
# Step 3: the wage elasticity of labor demand, -3 from equation (5)
print(f"1% lower wage: labor demanded {100 * (labor_demand(w0 * 0.99) / labor_demand(w0) - 1):+.3f}%")
```

```python
# kind: model
# Step 1: sticky wages. The nominal wage W-bar is fixed; `for P in (1.0, 1.05):`
# runs the indented lines once for each price level in the brackets.
W_bar = 0.75
for P in (1.0, 1.05):
    real_wage = W_bar / P
    # equation (8): `min(a, b)` is the smaller of two numbers, the short side
    # of the market
    employed = min(labor_demand(real_wage), labor_supply(real_wage))
    unemployed = labor_supply(real_wage) - labor_demand(real_wage)
    print(f"P = {P:.2f}: real wage {real_wage:.3f}, employment {employed:.3f}, unemployment {unemployed:.3f}")
print(f"Ratio of employment {labor_demand(W_bar / 1.05) / labor_demand(W_bar):.4f}  vs  1.05^3 = {1.05 ** 3:.4f}")
# Step 2: sticky prices, equation (9): firms hire the labor that the demand Y' needs
L_new = labor_needed(1.15)
print(f"Sticky prices, Y' = 1.15: employment {L_new:.3f} (1.15^1.5 = {1.15 ** 1.5:.3f}), "
      f"real wage {supply_wage(L_new):.3f}")
# Step 3: with sticky prices, higher TFP lowers the labor needed for the same output
print(f"Sticky prices, TFP +10% with Y = 1: employment {labor_needed(1.0, A=1.1):.3f}")
```

```python
# kind: model
# Step 1: the example in the text, equation (3)
print(f"Solow residual, equation (3): g_A = {solow_residual(3.0, 3.0, 1.5):.2f} percent")
# Step 2: `pd.read_csv` reads a data file into a DataFrame, a table with named
# columns; `annual.tfp_solow` is one column, and subtracting columns works row by row
annual = pd.read_csv(DATA_URL + "tfp_annual.csv")
# equation (4): raw residual = adjusted TFP growth + utilization growth
gap = annual.tfp_solow - (annual.tfp_util + annual.utilization)
# Step 3: `.abs().max()` is the largest absolute gap over all years
print(f"Largest gap between the two sides of equation (4), {annual.year.min()}-{annual.year.max()}: "
      f"{gap.abs().max():.3f} percentage points")
# Step 4: the rows where the year is 2009, the Great Recession
year_2009 = annual[annual.year == 2009]
print(year_2009[["year", "gdp_growth", "tfp_solow", "utilization", "tfp_util"]].to_string(index=False))
```

```python
# kind: model
# Step 1: the persistence rho that gives a half-life of 16 quarters
rho = 0.5 ** (1 / 16)
x = 1.0                                        # a 1 percent shock in quarter 0
# Step 2: `range(17)` counts 0, 1, ..., 16, so the `for` loop runs 17 times.
# `if quarter in (4, 16)` is true only in those quarters.
for quarter in range(17):
    if quarter in (4, 16):
        print(f"Quarter {quarter:2d}: simulated {x:.4f},  equation (1): rho^h = {rho ** quarter:.4f}")
    # the shock fades: `x = rho * x` replaces the old x by the new one
    x = rho * x
# Step 3: the half-life implied by rho
print(f"rho = {rho:.4f},  half-life ln(2) / (-ln rho) = {np.log(2) / -np.log(rho):.1f} quarters")
```

```python
# kind: model
# Step 1: a fast-fading shock
rho = 0.8
# Step 2: no adjustment costs, then slow adjustment
for lam in (1.0, 0.3):
    x, y = 1.0, 0.0
    peak_quarter, peak = 0, 0.0
    # Step 3: follow y for 20 quarters and remember its highest point
    for quarter in range(20):
        # close the fraction lam of the gap to the target x
        y = y + lam * (x - y)
        if y > peak:
            peak_quarter, peak = quarter, y
        x = rho * x                            # the target fades, equation (1)
    print(f"lam = {lam}: the response peaks in quarter {peak_quarter}, at {peak:.3f}")
```

### Drawing tools

```python
# kind: folded
# @title Drawing tool: a curve with its name on the plot
# Step 1: employment levels at which we draw the curves; because the model
# functions work on a whole array at once, one call gives a whole curve
L_GRID = np.linspace(0.02, 1.8, 179)
# fixed axes, so that you can see the curves move
L_RANGE, W_RANGE = [0, 1.8], [0, 1.2]


def add_curve(fig, L, w, label, color, dash="solid", avoid=None, start=False):
    """Draw a curve inside the axes and write its name at its last point (its first if start).

    The name is left out when that point is close to `avoid`, the end of another curve.

    Arguments
        fig   : the figure to draw on
        L, w  : the points of the curve (arrays of employment and wages)
        label : the curve's name; "L<sup>d</sup>" uses HTML to write a raised d
        color : its color, e.g. BLUE
        dash  : "solid" or "dash"
        avoid : the end point of another curve, or None
        start : True to write the name at the first, top-left point
    Returns
        the point (L, w) where the name goes
    """
    # Step 1: keep the part of the curve inside the axes. `w <= W_RANGE[1]` is
    # True or False for each point; `L[inside]` keeps the points where it is True.
    inside = w <= W_RANGE[1]
    L, w = L[inside], w[inside]
    fig.add_trace(go.Scatter(x=L, y=w, mode="lines", name="", showlegend=False,
                             hovertemplate="L = %{x:.2f}, w = %{y:.2f}<extra></extra>",
                             line=dict(color=color, width=3, dash=dash)))
    # Step 2: [-1] is the last point inside the axes, [0] the first
    end = (L[0], w[0]) if start else (L[-1], w[-1])
    # Step 3: `if` runs the indented lines only when the condition holds: here,
    # write the name only when no other curve ends close by
    if avoid is None or abs(end[0] - avoid[0]) + abs(end[1] - avoid[1]) > 0.1:
        fig.add_annotation(x=end[0], y=end[1], text=label, showarrow=False, yanchor="middle",
                           xanchor="right" if start else "left", font=dict(color=color, size=15))
    return end
```

```python
# kind: folded
# @title Drawing tool: a point with its letter and guides to the axes
def add_point(fig, L, w, label, guides=True, where="top right"):
    """Mark the point (L, w) with a dot and a letter, and with dotted lines to both axes.

    Arguments
        fig    : the figure to draw on
        L, w   : the point
        label  : its letter, e.g. "A"
        guides : True to draw the dotted lines to the axes
        where  : where the letter goes, e.g. "top right"
    """
    # Step 1: the dotted guides, from the w-axis to the point and down to the L-axis
    if guides:
        fig.add_trace(go.Scatter(x=[0, L, L], y=[w, w, 0], mode="lines", showlegend=False, hoverinfo="skip",
                                 line=dict(color="black", width=1, dash="dot")))
    # Step 2: the dot and its letter
    fig.add_trace(go.Scatter(x=[L], y=[w], mode="markers+text", text=[label], textposition=where,
                             name="", showlegend=False, textfont=dict(size=16),
                             marker=dict(color="black", size=10),
                             hovertemplate="L = %{x:.2f}, w = %{y:.2f}<extra></extra>"))
```

```python
# kind: folded
# @title Drawing tool: an arrow between two points
def add_arrow(fig, x0, y0, x1, y1):
    """Draw an arrow from (x0, y0) to (x1, y1) in axis units; nothing if the two points almost coincide.

    Arguments
        fig    : the figure to draw on
        x0, y0 : where the arrow starts
        x1, y1 : where it points
    """
    # draw it only if the two points are visibly apart
    if abs(x1 - x0) + abs(y1 - y0) > 0.02:
        fig.add_annotation(x=x1, y=y1, ax=x0, ay=y0, xref="x", yref="y", axref="x", ayref="y", text="",
                           showarrow=True, arrowhead=3, arrowwidth=2, arrowcolor="black")
```

```python
# kind: folded
# @title Drawing tool: the fixed axes of a labor-market diagram
def labor_axes(fig, title, wage="Real wage, w"):
    """Fixed axes for every labor-market diagram (no tick in the bottom-left corner) and the title readout.

    Arguments
        fig   : the figure to finish
        title : the title, e.g. the employment and wage readout
        wage  : the label of the vertical axis
    Returns
        the same figure, with its axes and title set
    """
    # Step 1: employment on the horizontal axis, the wage on the vertical one
    fig.update_xaxes(title_text="Employment, L", range=L_RANGE, tickvals=[0.5, 1.0, 1.5], zeroline=False)
    fig.update_yaxes(title_text=wage, range=W_RANGE, tickvals=[0.2, 0.4, 0.6, 0.8, 1.0], zeroline=False)
    # Step 2: the title, and no legend (the curves carry their names)
    fig.update_layout(title=title, showlegend=False)
    return fig
```

## TFP and real business cycles

### Fig. 1: U.S. total factor productivity growth

```python
# kind: model
# Load the data of Fig. 1 and look at its first five rows (`.head()`)
tfp = pd.read_csv(DATA_URL + "fig15-1.csv")
tfp.head()
```

```python
# kind: model
# Step 1: the NBER recession dates; `parse_dates` reads the two columns as dates
recessions = pd.read_csv(DATA_URL + "recessions.csv", parse_dates=["peak", "trough"])


def recession_bands(dates):
    """The recessions as bands of decimal years, from peak to trough (Fig. 1).

    Our years are plain numbers, so each date becomes a decimal year: July 1953
    becomes 1953 + 6/12 = 1953.5. A band runs from the start of the peak month to
    the end of the trough month.

    Arguments
        dates : the table of recession dates, with the columns peak and trough
    Returns
        a list of (start, end) pairs of decimal years, one per recession
    """
    bands = []
    # `zip(...)` walks through the two columns together, one recession at a time
    for peak, trough in zip(dates.peak, dates.trough):
        start = peak.year + (peak.month - 1) / 12     # the start of the peak month
        end = trough.year + trough.month / 12         # the end of the trough month
        bands.append((start, end))
    return bands


# Step 2: the last three recessions
recessions.tail(3)
```

```python
# kind: model
# The range of TFP growth, in percent: `.min()` and `.max()` are the smallest and
# the largest value of the column tfp_growth
low, high = tfp.tfp_growth.min(), tfp.tfp_growth.max()
# Bolivia's TFP and GDP growth from the Penn World Table, for comparison:
# one row per series and year
bolivia = pd.read_csv(DATA_URL + "bolivia.csv")
bolivia_tfp = bolivia[bolivia.series == "tfp_growth"]
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, U.S. TFP growth and the recessions
def shade_recessions(fig):
    """Shade every NBER recession on a chart with years on the horizontal axis.

    Used by Fig. 1 (inspired by Fig. 15.1 in Jones); the bands come from
    recession_bands.

    Arguments
        fig : the Plotly figure to shade
    Returns
        the same figure
    """
    for start, end in recession_bands(recessions):
        # `add_vrect` shades the band between two x values
        fig.add_vrect(x0=start, x1=end, fillcolor=BLUE, opacity=0.12, line_width=0)
    return fig


# Step 1: `px.line` draws a line chart from two columns of the table, and
# `labels={...}` gives the columns readable names on the axes
fig = px.line(
    tfp,
    x="year",
    y="tfp_growth",
    markers=True,
    labels={"year": "Year", "tfp_growth": "TFP growth (percent per year)"},
    title=f"U.S. TFP growth swings between {low:.1f} and +{high:.1f} percent a year",
)
# Step 2: `update_traces` restyles the line: blue, with small dots
fig.update_traces(line=dict(color=BLUE, width=2), marker=dict(size=5))
# a dashed line at zero growth; `add_hline` draws a horizontal line
fig.add_hline(y=0, line_dash="dash", line_color=GRAY)
# the recessions, as shaded bands
shade_recessions(fig)
# Step 3: Bolivia's TFP growth from PWT, a raw Solow residual (only a proxy for
# the adjusted U.S. series), on the same axis; its biggest swings go off the chart.
# hide_bolivia keeps it hidden until it is clicked in the legend
fig.add_trace(
    go.Scatter(
        x=bolivia_tfp.date,
        y=bolivia_tfp.value,
        mode="lines",
        name="Bolivia (PWT raw TFP, proxy)",
        line=dict(color=TEAL, width=1.5),
    )
)
hide_bolivia(fig)
# its legend sits inside the plot, in the empty top-right corner, so the plot
# keeps its width; a transparent background lets the grid show through
fig.update_layout(
    legend=dict(
        x=0.99,
        y=0.99,
        xanchor="right",
        yanchor="top",
        bgcolor="rgba(0,0,0,0)",
    )
)
# Step 4: fixed axes
fig.update_xaxes(range=[1948, 2027])
fig.update_yaxes(range=[-3, 5], tickvals=[-2, -1, 0, 1, 2, 3, 4])
fig.show()
```

```python
# kind: model
# Load the wider file: business output growth, the raw Solow residual, utilization
# and adjusted TFP growth, one row per year.
# `annual.year.isin([...])` is True for the years in the list, so we see four rows
annual = pd.read_csv(DATA_URL + "tfp_annual.csv")
annual[annual.year.isin([2001, 2008, 2009, 2020])]
```

```python
# kind: model
# Step 1: `melt` turns columns into rows: the two TFP columns become one column,
# tfp_growth, and a new column, measure, says which series each row comes from
long = annual.melt(
    id_vars=["year", "gdp_growth"],
    value_vars=["tfp_solow", "tfp_util"],
    var_name="measure",
    value_name="tfp_growth",
)
# Step 2: `.map({...})` replaces each code with a readable name
long["measure"] = long.measure.map(
    {
        "tfp_solow": "Raw Solow residual",
        "tfp_util": "Utilization-adjusted TFP (textbook)",
    }
)
# Step 3: `np.where(condition, a, b)` gives a where the condition holds and b
# elsewhere: here, whether GDP fell or grew that year
long["GDP"] = np.where(long.gdp_growth < 0, "GDP fell", "GDP grew")
long.head()
```

```python
# kind: model
# Step 1: `.corr()` is the correlation of two columns, between -1 and 1
r_raw = annual.gdp_growth.corr(annual.tfp_solow)
r_util = annual.gdp_growth.corr(annual.tfp_util)


def least_squares_line(measure):
    """The least-squares line of a TFP measure on GDP growth (Fig. 1, which TFP).

    TFP growth = intercept + slope * GDP growth, fitted to the years with data.

    Arguments
        measure : a column of annual, "tfp_solow" or "tfp_util"
    Returns
        slope, intercept : the slope and the intercept of the line
    """
    # the years that have both growth rates (`.dropna()` drops the others)
    points = annual[["gdp_growth", measure]].dropna()
    # `np.polyfit(x, y, 1)` fits a straight line by least squares and returns its
    # slope and intercept
    slope, intercept = np.polyfit(points.gdp_growth, points[measure], 1)
    return slope, intercept


# Step 2: the two ends of each line, at the edges of the horizontal axis
x_line = np.array([-4.5, 10])
# Step 3: Bolivia's growth rates from PWT (bolivia.csv), for comparison;
# `pivot` gives one row per year and one column per series
bolivia_growth = bolivia.pivot(index="date", columns="series", values="value")
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, raw and adjusted TFP against GDP growth
# Step 1: one point per year; `facet_col="measure"` draws one panel per measure,
# and the color says whether GDP fell
fig = px.scatter(
    long,
    x="gdp_growth",
    y="tfp_growth",
    facet_col="measure",
    color="GDP",
    hover_name="year",
    color_discrete_map={"GDP grew": BLUE, "GDP fell": GREEN},
    labels={"gdp_growth": "GDP growth (%)", "tfp_growth": "TFP growth (%)"},
    range_x=[-4.5, 10],
    range_y=[-5, 7.5],
    title=(
        f"Raw TFP moves with GDP (r = {r_raw:.2f}); "
        f"adjusted TFP does not (r = {r_util:.2f})"
    ),
)
# Step 2: the least-squares line of each panel, fitted to that panel's points
# only; `add_scatter(..., row=1, col=k)` adds it to panel k (1 = raw, 2 = adjusted)
for k, measure in enumerate(["tfp_solow", "tfp_util"], start=1):
    slope, intercept = least_squares_line(measure)
    fig.add_scatter(
        x=x_line,
        y=intercept + slope * x_line,
        mode="lines",
        line_color=GRAY,
        name="Least-squares line",
        showlegend=(k == 1),           # one legend entry for both lines
        row=1,
        col=k,
    )
# Step 3: Bolivia's years from PWT, whose TFP is a raw Solow residual too, as open
# diamonds in the left panel. hide_bolivia keeps them hidden until they are
# clicked in the legend
fig.add_scatter(
    x=bolivia_growth.gdp_growth,
    y=bolivia_growth.tfp_growth,
    mode="markers",
    hovertext=bolivia_growth.index,
    marker=dict(color=TEAL, size=9, symbol="diamond-open"),
    name="Bolivia (PWT, raw residual)",
    row=1,
    col=1,
)
hide_bolivia(fig)
# Step 4: Plotly writes the panel titles as "measure=..."; `.split("=")[-1]`
# keeps the part after the "="
for annotation in fig.layout.annotations:
    annotation.text = annotation.text.split("=")[-1]
# Step 5: the tick marks; no tick labels in the bottom-left corner
fig.update_xaxes(tickvals=[-2, 0, 2, 4, 6, 8])
fig.update_yaxes(tickvals=[-4, -2, 0, 2, 4, 6])
# `legend_title_text=""` removes the legend's title
fig.update_layout(legend_title_text="")
fig.show()
```

```python
# kind: model
# Load the PWT growth rates and look at Japan's last three years.
# `world[world.country == "Japan"]` keeps the rows of one country
world = pd.read_csv(DATA_URL + "pwt_growth.csv")
world[world.country == "Japan"].tail(3)
```

```python
# kind: model
def gdp_fall_years(country):
    """The years in which a country's GDP fell, and how often TFP fell too (Fig. 1).

    The RBC check, country by country: does TFP fall when GDP falls?

    Arguments
        country : the country's name, as in the column country of world
    Returns
        data : the country's rows of world
        fell : the rows of the years in which real GDP fell
        hit  : the number of those years in which TFP growth was negative too
    """
    # Step 1: the rows of one country, then the years in which GDP fell
    data = world[world.country == country]
    fell = data[data.gdp_growth < 0]
    # Step 2: `fell.tfp_growth < 0` is True or False for each year, and `.sum()`
    # counts the True values
    hit = (fell.tfp_growth < 0).sum()
    return data, fell, hit
```

```python
# kind: drawing
# @title Drawing code: Fig. 1 for any country, TFP growth and the years GDP fell
def growth_axis(low, high):
    """A y-axis range that holds every point, the narrowest that fits.

    The choices are +-6, +-12, +-25, +-60 or +-110 percent, so the axis only
    widens when a country needs it.

    Arguments
        low, high : the smallest and the largest value to show
    Returns
        the range [bottom, top] of the axis
    """
    # try wider and wider axes; `return` stops at the first one that fits
    for top in [6, 12, 25, 60, 110]:
        if -top <= low and high <= top:
            return [-1.05 * top, 1.05 * top]


def tfp_country_chart(country="United States"):
    """TFP growth of one country, with the years in which real GDP fell marked.

    Draws Fig. 1 for any country (inspired by Fig. 15.1 in Jones), with raw TFP
    growth from PWT 11.0.

    Arguments
        country : the country's name
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the chart (gdp_fall_years);
    # `a if condition else b`: "year" for one year, "years" otherwise
    data, fell, hit = gdp_fall_years(country)
    years = "year" if len(fell) == 1 else "years"
    # Step 2: TFP growth year by year, a blue line with dots
    fig = px.line(
        data,
        x="year",
        y="tfp_growth",
        markers=True,
        color_discrete_sequence=[BLUE],
        labels={"year": "Year", "tfp_growth": "TFP growth (percent per year)"},
        title=(
            f"{country}: TFP also fell in {hit} of the {len(fell)} {years} "
            f"in which GDP fell"
        ),
    )
    fig.update_traces(
        name="TFP growth (PWT, raw)",
        showlegend=True,
        line_width=2,
        marker_size=5,
    )
    # Step 3: the years in which GDP fell, as green diamonds;
    # `go.Scatter(..., mode="markers")` adds points without a line
    fig.add_trace(
        go.Scatter(
            x=fell.year,
            y=fell.tfp_growth,
            mode="markers",
            name="A year in which GDP fell",
            marker=dict(color=GREEN, size=11, symbol="diamond"),
        )
    )
    # Step 4: zero growth, fixed years, and a y-axis that fits this country
    fig.add_hline(y=0, line_dash="dash", line_color=GRAY)
    fig.update_xaxes(range=[1953, 2025])
    fig.update_yaxes(range=growth_axis(data.tfp_growth.min(), data.tfp_growth.max()))
    # the legend in the bottom-left corner
    fig.update_layout(legend=dict(x=0.01, y=0.01, xanchor="left", yanchor="bottom"))
    return fig
```

```python
# kind: widget
# Fig. 1 for any country, with a menu. `interact` turns each argument of the
# function into a widget, here a `Dropdown` menu of the country names
# (`sorted(world.country.unique())`: each name once, in alphabetical order), and
# draws the figure again every time you pick one. The `;` at the end only hides
# an extra line of text.
interact(
    tfp_country_chart,
    country=Dropdown(options=sorted(world.country.unique()), value="United States",
                     description="country", style=WIDE),
);
```

```python
# kind: helper
# @title Helper for the website country menu (run this cell; you do not need to read it)
def dropdown_figure(make_figure, name, values, start):
    """Precompute make_figure(name=value) for every value, joined by a dropdown menu.

    Like slider_figure, but each choice also sets its own axis ranges. Used by the
    website version of Fig. 1 for any country.

    Arguments
        make_figure : the figure function, e.g. tfp_country_chart
        name        : the argument that the menu sets, e.g. "country"
        values      : the choices of the menu
        start       : the choice shown first
    Returns
        a Plotly figure with a dropdown menu
    """
    # Step 1: draw the figure once for every value
    figures = [make_figure(**{name: v}) for v in values]
    first = values.index(start)
    # Step 2: copy every trace into one figure; only the start value's are visible.
    # `owner` remembers which value each trace belongs to
    fig = go.Figure(layout=figures[first].layout)
    owner = []
    for i, f in enumerate(figures):
        for trace in f.data:
            trace.visible = (i == first)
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
    # Step 4: the menu, just above the top-right corner of the chart
    fig.update_layout(
        updatemenus=[
            dict(
                buttons=buttons,
                active=first,
                direction="down",
                x=1,
                y=1.02,
                xanchor="right",
                yanchor="bottom",
            )
        ],
        margin=dict(t=110),
    )
    return fig
```

```python
# kind: website
# @title Website version: Fig. 1 for any country, with a country menu
# one picture of Fig. 1 per country; the menu shows one at a time
dropdown_figure(
    tfp_country_chart,
    "country",
    sorted(world.country.unique()),
    start="United States",
)
```

```python
# kind: model
# Step 1: the years of negative TFP growth in the textbook's span.
# `tfp[tfp.year <= 2022]` keeps the rows for which the condition is True (a
# filter), and `len(...)` counts the rows
book_years = tfp[tfp.year <= 2022]
negative = book_years[book_years.tfp_growth < 0]
print(f"Years with negative TFP growth, 1950-2022: {len(negative)}")
print(list(negative.year))
# Step 2: the years in which business output fell, and how often each TFP measure
# fell too; `.sum()` of a True/False column counts the True values
fell = annual[annual.gdp_growth < 0]
print(f"Years in which business output fell: {len(fell)}")
print(f"  raw Solow residual also fell in {(fell.tfp_solow < 0).sum()} of them")
print(
    f"  utilization-adjusted TFP fell in {(fell.tfp_util < 0).sum()} of them: "
    f"{list(fell.year[fell.tfp_util < 0])}"
)
```

```python
# kind: model
# Your turn: try it here

```

## The labor market in the DSGE model

### Fig. 2: The labor market in the DSGE model

```python
# kind: drawing
# @title Drawing code: Fig. 2, the labor market
def labor_market(A=A_BAR, c=C_BAR, ell=ELL_BAR):
    """Labor demand and labor supply cross at employment L0 and the real wage w0.

    Draws Fig. 2 (adapted from Fig. 15.2 in Jones).

    Arguments
        A   : TFP, A-bar
        c   : consumption, c
        ell : the labor-supply scale, ell-bar
    Returns
        a Plotly figure
    """
    # Step 1: the equilibrium, equation (7), with no sales tax
    L0, w0 = equilibrium(A, 0.0, c, ell)
    # Step 2: the two curves; the supply curve's name is left out when it would sit
    # on the demand curve's
    fig = go.Figure()
    d_end = add_curve(fig, L_GRID, demand_wage(L_GRID, A), "L<sup>d</sup>", BLUE)
    add_curve(fig, L_GRID, supply_wage(L_GRID, c, ell), "L<sup>s</sup>", TEAL,
              avoid=d_end)
    # Step 3: the equilibrium point, with guides to both axes
    add_point(fig, L0, w0, "")
    # Step 4: the title reports L0, w0 and output
    title = (
        f"Equilibrium: employment L₀ = {L0:.2f}, real wage w₀ = {w0:.2f}, "
        f"output Y = {output(L0, A):.2f}"
    )
    return labor_axes(fig, title)
```

```python
# kind: widget
# Fig. 2 with sliders. A `FloatSlider` is a slider for a decimal number: its start
# value, range and step, then its label
interact(
    labor_market,
    A=FloatSlider(value=1.0, min=0.6, max=1.3, step=0.05,
                  description="TFP Ā", style=WIDE),
    c=FloatSlider(value=0.6, min=0.5, max=0.8, step=0.05,
                  description="consumption c", style=WIDE),
    ell=FloatSlider(value=0.9, min=0.5, max=1.2, step=0.1,
                    description="labor-supply scale ℓ̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 2 with a precomputed slider for consumption
# one picture of Fig. 2 per value of c
slider_figure(
    labor_market,
    "c",
    [0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8],     # the values of c
    start=0.6,
    label="consumption c",
)
```

```python
# kind: model
# Your turn: try it here

```

## Real shocks: productivity, taxes and government purchases

### Fig. 3: A negative TFP shock in the DSGE model

```python
# kind: drawing
# @title Drawing code: Figs. 3, 4, 5 and 9, a shock in the labor market
def labor_shock(A_new=A_BAR, tau=0.0, c_new=C_BAR):
    """A shock to TFP, a sales tax or consumption moves the economy from A to B.

    Draws Figs. 3, 4, 5 and 9 (adapted from Fig. 15.3 to Fig. 15.5 and Fig. 15.14
    in Jones). A curve that moves leaves its old position behind as a dashed line.

    Arguments
        A_new : TFP after the shock, A-bar'
        tau   : the sales tax, tau
        c_new : consumption after the shock, c'
    Returns
        a Plotly figure
    """
    # Step 1: the equilibrium before (A) and after (B) the shock, equation (7)
    L0, w0 = equilibrium()
    L1, w1 = equilibrium(A_new, tau, c_new)
    # Step 2: which curves move? Slider values are not always exact (0.6 can arrive
    # as 0.6000000000000001), so we ask whether a value differs from the baseline by
    # more than 0.001 rather than testing `!=`; `abs(x)` is the absolute value
    demand_moves = abs(A_new - A_BAR) > 0.001 or tau > 0.001
    supply_moves = abs(c_new - C_BAR) > 0.001
    # a prime marks a curve that moved; `a if condition else b` picks a when the
    # condition holds and b otherwise
    d_label = "L<sup>d</sup>′" if demand_moves else "L<sup>d</sup>"
    s_label = "L<sup>s</sup>′" if supply_moves else "L<sup>s</sup>"
    # Step 3: the curves after the shock
    fig = go.Figure()
    d_end = add_curve(fig, L_GRID, demand_wage(L_GRID, A_new, tau), d_label, BLUE)
    s_end = add_curve(fig, L_GRID, supply_wage(L_GRID, c_new), s_label, TEAL,
                      avoid=d_end)
    # Step 4: a curve that moved: its old position (dashed gray) and an arrow
    if demand_moves:
        add_curve(fig, L_GRID, demand_wage(L_GRID), "L<sup>d</sup>", GRAY, "dash",
                  avoid=d_end)
        add_arrow(fig, 1.45, demand_wage(1.45), 1.45, demand_wage(1.45, A_new, tau))
    if supply_moves:
        add_curve(fig, L_GRID, supply_wage(L_GRID), "L<sup>s</sup>", GRAY, "dash",
                  avoid=s_end)
        # low enough that the arrow ends inside the axes
        w_arrow = min(0.95, 1.75 * c_new / ELL_BAR)
        add_arrow(fig, labor_supply(w_arrow), w_arrow, labor_supply(w_arrow, c_new),
                  w_arrow)
    # Step 5: the points A and B, and arrows along both axes
    add_point(fig, L0, w0, "A")
    if demand_moves or supply_moves:
        add_point(fig, L1, w1, "B")
        add_arrow(fig, 0.05, w0, 0.05, w1)          # the real wage moves ...
        add_arrow(fig, L0, 0.05, L1, 0.05)          # ... and so does employment
    # Step 6: the title reports both changes
    title = f"Employment {L0:.2f} → {L1:.2f},   real wage {w0:.2f} → {w1:.2f}"
    return labor_axes(fig, title)
```

```python
# kind: widget
# Fig. 3 with sliders: TFP after the shock, the sales tax and consumption
interact(
    labor_shock,
    A_new=FloatSlider(value=0.8, min=0.6, max=1.4, step=0.05,
                      description="TFP after the shock Ā′", style=WIDE),
    tau=FloatSlider(value=0.0, min=0.0, max=0.5, step=0.05,
                    description="sales tax τ", style=WIDE),
    c_new=FloatSlider(value=0.6, min=0.4, max=0.8, step=0.05,
                      description="consumption c′", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 3 with a precomputed slider for TFP
# one picture of Fig. 3 per value of A-bar'
slider_figure(
    labor_shock,
    "A_new",
    [0.7, 0.8, 0.9, 1.0, 1.1, 1.2],     # the values of A-bar'
    start=0.8,
    label="TFP after the shock Ā′",
)
```

```python
# kind: model
# Your turn: try it here

```

```python
# kind: model
# Step 1: the quarterly persistence rho that halves the shock in 16 quarters
rho = 0.5 ** (1 / 16)
print(
    f"Quarterly persistence rho = {rho:.3f}: "
    f"the shock keeps {100 * rho:.1f}% of its size each quarter"
)
# Step 2: what is left after 1, 4 and 8 years (4, 16 and 32 quarters)
print(
    f"Left after 1 year: {100 * rho ** 4:.0f}%,  "
    f"after 4 years: {100 * rho ** 16:.0f}%,  "
    f"after 8 years: {100 * rho ** 32:.0f}%"
)
```

### Fig. 4: The imposition of a sales tax in the DSGE model

```python
# kind: widget
# Fig. 4: the function of Fig. 3, with a 20 percent sales tax and TFP at baseline
interact(
    labor_shock,
    A_new=FloatSlider(value=1.0, min=0.6, max=1.4, step=0.05,
                      description="TFP Ā′", style=WIDE),
    tau=FloatSlider(value=0.2, min=0.0, max=0.5, step=0.05,
                    description="sales tax τ", style=WIDE),
    c_new=FloatSlider(value=0.6, min=0.4, max=0.8, step=0.05,
                      description="consumption c′", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 4 with a precomputed slider for the sales tax
# one picture of Fig. 4 per value of tau
slider_figure(
    labor_shock,
    "tau",
    [0.0, 0.1, 0.2, 0.3, 0.4],     # the values of tau
    start=0.2,
    label="sales tax τ",
)
```

```python
# kind: model
# The equilibrium with a 20 percent sales tax, and with TFP down to 0.8:
# only the product (1 - tau) * A-bar matters, so the two are the same
L_tax, w_tax = equilibrium(tau=0.2)
L_tfp, w_tfp = equilibrium(A=0.8)
print(f"Sales tax 20%:   employment {L_tax:.4f},  real wage {w_tax:.4f}")
print(f"TFP falls to 0.8: employment {L_tfp:.4f},  real wage {w_tfp:.4f}")
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 5: A rise in government purchases

```python
# kind: widget
# Fig. 5: the function of Fig. 3, with consumption down from 0.6 to 0.5
interact(
    labor_shock,
    A_new=FloatSlider(value=1.0, min=0.6, max=1.4, step=0.05,
                      description="TFP Ā′", style=WIDE),
    tau=FloatSlider(value=0.0, min=0.0, max=0.5, step=0.05,
                    description="sales tax τ", style=WIDE),
    c_new=FloatSlider(value=0.5, min=0.4, max=0.8, step=0.05,
                      description="consumption c′", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 5 with a precomputed slider for consumption
# one picture of Fig. 5 per value of c'
slider_figure(
    labor_shock,
    "c_new",
    [0.4, 0.45, 0.5, 0.55, 0.6],     # the values of c'
    start=0.5,
    label="consumption c′",
)
```

```python
# kind: model
# Your turn: try it here

```

## Monetary policy with sticky wages and sticky prices

### Fig. 6: Sticky wages in the DSGE model

```python
# kind: model
# The price level before the monetary expansion
P0 = 1.0


def sticky_wage_periods(P_new, W_bar):
    """Real wage, employment and unemployment in periods 0, 1 and 2 (Figs. 6, 7).

    The real wage w = W/P is W-bar/P0, then W-bar/P', then the market-clearing w*
    once the nominal wage has adjusted. Equation (8): employment is the short side
    of the market, L = min(L^d(w), L^s(w)); unemployment is L^s(w) - L^d(w) when
    that is positive.

    Arguments
        P_new : the price level after the monetary expansion, P'
        W_bar : the sticky nominal wage, W-bar
    Returns
        L_star, w_star : employment and the real wage where the market clears
        real_wages     : the real wage W/P in periods 0, 1 and 2 (a list)
        employment     : employment in each period (a list)
        unemployment   : unemployment in each period (a list)
    """
    # Step 1: the market-clearing point, and W/P in periods 0, 1 and 2
    L_star, w_star = equilibrium()
    real_wages = [W_bar / P0, W_bar / P_new, w_star]
    # Step 2: in each period the short side of the market decides employment;
    # `max(a, 0.0)` keeps unemployment from going below zero
    employment, unemployment = [], []
    for w in real_wages:
        employment.append(min(labor_demand(w), labor_supply(w)))
        unemployment.append(max(labor_supply(w) - labor_demand(w), 0.0))
    return L_star, w_star, real_wages, employment, unemployment
```

```python
# kind: drawing
# @title Drawing code: Figs. 6 and 7, a wage line and the unemployment bracket
def add_wage_line(fig, w, label, color, dash="solid", above=False):
    """A horizontal line at the real wage w, labeled just right of the axes.

    Used by Fig. 6 and Fig. 7: the sticky real wage W-bar/P.

    Arguments
        fig   : the Plotly figure
        w     : the real wage, W/P
        label : the line's name
        color : its color
        dash  : "solid" or "dash"
        above : True to write the name above the line, False below it
    """
    # the line, from the vertical axis to the right edge of the chart
    fig.add_trace(
        go.Scatter(
            x=[0.02, L_RANGE[1]],
            y=[w, w],
            mode="lines",
            showlegend=False,
            hoverinfo="skip",
            line=dict(color=color, width=3, dash=dash),
        )
    )
    # its name, just right of the axes
    fig.add_annotation(
        x=L_RANGE[1],
        y=w,
        text=label,
        showarrow=False,
        xanchor="left",
        yanchor="bottom" if above else "top",
        font=dict(color=color, size=15),
    )


def add_gap(fig, L_from, L_to, w, text):
    """A bracket from L_from to L_to above the real wage w, with a text over it.

    Used by Fig. 6 and Fig. 7 for the unemployment gap, drawn clear of the point
    letters.

    Arguments
        fig          : the Plotly figure
        L_from, L_to : the two ends of the bracket, on the employment axis
        w            : the real wage
        text         : the text over the bracket
    """
    # the bracket: 0.1 above the wage line, with short ends down to 0.07
    fig.add_trace(
        go.Scatter(
            x=[L_from, L_from, L_to, L_to],
            y=[w + 0.07, w + 0.1, w + 0.1, w + 0.07],
            mode="lines",
            showlegend=False,
            hoverinfo="skip",
            line=dict(color="black", width=1.5),
        )
    )
    # the text, centered over the bracket
    fig.add_annotation(
        x=(L_from + L_to) / 2,
        y=w + 0.1,
        text=text,
        showarrow=False,
        yanchor="bottom",
        font=dict(size=13),
    )
```

```python
# kind: drawing
# @title Drawing code: Figs. 6 and 7, sticky wages period by period
def letter_side(w, w_old, w_star):
    """Where to write a point's letter, clear of the old wage line w_old above it.

    Used by Fig. 6 and Fig. 7. A function may have several `return` lines: it stops
    at the first one it reaches.

    Arguments
        w      : the real wage at the point
        w_old  : the real wage of period 0
        w_star : the market-clearing real wage
    Returns
        a Plotly text position, such as "top right"
    """
    if w > w_old - 0.01:
        return "top right"             # no old line just above the point
    if w > w_star + 0.01:
        return "bottom left"           # the point lies on labor demand
    return "bottom right"              # the point lies on labor supply
```

```python
# kind: drawing
# @title Drawing code: Figs. 6 and 7, the labor market with a sticky wage
def sticky_wages(t=0, P_new=1.05, W_bar=0.75):
    """The labor market with a sticky nominal wage, in period t.

    Draws Fig. 6 and Fig. 7 (adapted from Figs. 15.6 and 15.7 in Jones): in period 0
    the nominal wage is stuck at W-bar; in period 1 prices rise to P'; in period 2
    W has adjusted.

    Arguments
        t     : the period, 0, 1 or 2
        P_new : the price level after the monetary expansion, P'
        W_bar : the sticky nominal wage, W-bar
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (sticky_wage_periods); `real_wages[t]` is
    # element number t of the list, counting from 0
    numbers = sticky_wage_periods(P_new, W_bar)
    L_star, w_star, real_wages, employment, unemployment = numbers
    labels = ["W̄/P<sub>0</sub>", "W̄/P′", "W′/P′"]
    w = real_wages[t]
    employed = employment[t]
    gap = unemployment[t]
    # Step 2: the two curves (the demand curve named at its top end, clear of the
    # wage line), and an unlabeled dot where the market would clear
    fig = go.Figure()
    add_curve(fig, L_GRID, demand_wage(L_GRID), "L<sup>d</sup>", BLUE, start=True)
    add_curve(fig, L_GRID, supply_wage(L_GRID), "L<sup>s</sup>", TEAL)
    add_point(fig, L_star, w_star, "", guides=False)
    # Step 3: after period 0, the old wage line and point A stay, with arrows
    if t > 0:
        w_A = real_wages[0]
        L_A = employment[0]
        # the two wage lines carry their names on their outer sides
        add_wage_line(fig, w_A, labels[0], GRAY, "dash", above=w_A >= w)
        add_point(fig, L_A, w_A, "A")
        add_arrow(fig, 0.05, w_A, 0.05, w)
        add_arrow(fig, L_A, 0.05, employed, 0.05)
    # Step 4: this period's wage line and point; `"ABC"[t]` is letter number t
    add_wage_line(fig, w, labels[t], GREEN, above=t > 0 and real_wages[0] < w)
    add_point(fig, employed, w, "ABC"[t], where=letter_side(w, real_wages[0], w_star))
    # Step 5: the unemployment bracket, when the gap is visible
    if gap > 0.02:
        add_gap(fig, labor_demand(w), labor_supply(w), w, "Unemployment")
    # Step 6: the title reports the period's numbers
    title = (
        f"Period {t}: real wage W/P = {w:.2f}, employment {employed:.2f}, "
        f"unemployment {gap:.2f}"
    )
    return labor_axes(fig, title, "Real wage, W/P")
```

```python
# kind: widget
# Fig. 6 with sliders. An `IntSlider` is a slider for whole numbers, here the period
interact(
    sticky_wages,
    t=IntSlider(value=0, min=0, max=2, description="period t", style=WIDE),
    P_new=FloatSlider(value=1.05, min=1.0, max=1.25, step=0.05,
                      description="new price level P′", style=WIDE),
    W_bar=FloatSlider(value=0.75, min=0.6, max=0.9, step=0.05,
                      description="sticky nominal wage W̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 6 with a precomputed slider for the sticky wage
# one picture of Fig. 6 per value of W-bar
slider_figure(
    sticky_wages,
    "W_bar",
    [0.7, 0.75, 0.8, 0.85, 0.9],     # the values of W-bar
    start=0.75,
    label="sticky nominal wage W̄",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 7: A monetary expansion with sticky wages

```python
# kind: widget
# Fig. 7: the function of Fig. 6, now in period 1
interact(
    sticky_wages,
    t=IntSlider(value=1, min=0, max=2, description="period t", style=WIDE),
    P_new=FloatSlider(value=1.05, min=1.0, max=1.25, step=0.05,
                      description="new price level P′", style=WIDE),
    W_bar=FloatSlider(value=0.75, min=0.6, max=0.9, step=0.05,
                      description="sticky nominal wage W̄", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 7 with a precomputed slider for the period
# one picture of Fig. 7 per period: 0, 1 and 2
slider_figure(sticky_wages, "t", [0, 1, 2], start=1, label="period t")
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 8: A monetary expansion with sticky prices

```python
# kind: model
# Output demanded before the shock: the flexible-price output of the baseline
Y0 = 1.0


def sticky_price_point(Y_new, c_new):
    """Employment and the real wage before and after a demand shock (Figs. 8, 10).

    Equation (9): with sticky prices, firms hire the labor needed for the output
    demanded, L = (Y / (A-bar K^(1/3)))^(3/2). The real wage is read off the labor
    supply curve, equation (6), at that L.

    Arguments
        Y_new : the output demanded after the shock, Y'
        c_new : consumption after the shock, c'
    Returns
        L0, L1 : employment before (A) and after (B) the shock
        w0, w1 : the real wage W/P before and after the shock
    """
    # Step 1: the labor needed for the output demanded, before and after
    L0, L1 = labor_needed(Y0), labor_needed(Y_new)
    # Step 2: the real wage at which people supply exactly that labor
    w0, w1 = supply_wage(L0), supply_wage(L1, c_new)
    return L0, L1, w0, w1
```

```python
# kind: drawing
# @title Drawing code: Figs. 8 and 10, a vertical labor demand curve
def add_vertical(fig, L, label, color, dash="solid"):
    """A vertical labor demand curve at L, labeled just above the top of the axes.

    Used by Fig. 8 and Fig. 10: with sticky prices, labor demand does not depend on
    the wage.

    Arguments
        fig   : the Plotly figure
        L     : employment, where the line stands
        label : the line's name ("" for none)
        color : its color
        dash  : "solid" or "dash"
    """
    # the line, from the bottom to the top of the axes
    fig.add_trace(
        go.Scatter(
            x=[L, L],
            y=[0.02, W_RANGE[1]],
            mode="lines",
            showlegend=False,
            hoverinfo="skip",
            line=dict(color=color, width=3, dash=dash),
        )
    )
    # its name, just above the axes
    fig.add_annotation(
        x=L,
        y=W_RANGE[1],
        text=label,
        showarrow=False,
        yanchor="bottom",
        font=dict(color=color, size=15),
    )
```

```python
# kind: drawing
# @title Drawing code: Figs. 8 and 10, the labor market with sticky prices
def sticky_prices(Y_new=1.15, c_new=C_BAR):
    """The labor market with sticky prices: labor demand is a vertical line.

    Draws Fig. 8 and Fig. 10 (adapted from Figs. 15.8 and 15.15 in Jones): the line
    stands at the labor needed for the output demanded.

    Arguments
        Y_new : the output demanded after the shock, Y'
        c_new : consumption after the shock, c'
    Returns
        a Plotly figure
    """
    # Step 1: the numbers of the figure (sticky_price_point)
    L0, L1, w0, w1 = sticky_price_point(Y_new, c_new)
    # Step 2: which curves move (by more than 0.001)? A prime marks a curve that moved
    demand_moves, supply_moves = abs(Y_new - Y0) > 0.001, abs(c_new - C_BAR) > 0.001
    d_label = "L<sup>d</sup>′" if demand_moves else "L<sup>d</sup>"
    s_label = "L<sup>s</sup>′" if supply_moves else "L<sup>s</sup>"
    # Step 3: labor demand now, and its old position dashed gray (without a name
    # when the two lines are too close for two names)
    fig = go.Figure()
    add_vertical(fig, L1, d_label, BLUE)
    if demand_moves:
        add_vertical(fig, L0, "L<sup>d</sup>" if abs(L1 - L0) > 0.1 else "", GRAY,
                     "dash")
    # Step 4: labor supply now, and its old position when it moved
    end = add_curve(fig, L_GRID, supply_wage(L_GRID, c_new), s_label, TEAL)
    if supply_moves:
        add_curve(fig, L_GRID, supply_wage(L_GRID), "L<sup>s</sup>", GRAY, "dash",
                  avoid=end)
    # Step 5: the points A and B, and arrows along both axes
    add_point(fig, L0, w0, "A")
    if demand_moves or supply_moves:
        add_point(fig, L1, w1, "B", where="bottom right")   # no curve passes there
        add_arrow(fig, L0, 0.05, L1, 0.05)
        add_arrow(fig, 0.05, w0, 0.05, w1)
    # Step 6: the title reports output, employment and the real wage
    title = (
        f"Output {Y0:.2f} → {Y_new:.2f}: employment {L0:.2f} → {L1:.2f}, "
        f"real wage {w0:.2f} → {w1:.2f}"
    )
    return labor_axes(fig, title, "Real wage, W/P")
```

```python
# kind: widget
# Fig. 8 with sliders: the output demanded and consumption
interact(
    sticky_prices,
    Y_new=FloatSlider(value=1.15, min=0.8, max=1.3, step=0.05,
                      description="output demanded Y′", style=WIDE),
    c_new=FloatSlider(value=0.6, min=0.4, max=0.7, step=0.05,
                      description="consumption c′", style=WIDE),
);
```

```python
# kind: website
# @title Website version: Fig. 8 with a precomputed slider for the output demanded
# one picture of Fig. 8 per value of Y'
slider_figure(
    sticky_prices,
    "Y_new",
    [0.9, 1.0, 1.05, 1.1, 1.15, 1.2, 1.3],     # the values of Y'
    start=1.15,
    label="output demanded Y′",
)
```

```python
# kind: model
# Your turn: try it here

```

## Good news about the future

### Fig. 9: Good news in the DSGE model: flexible prices

```python
# kind: drawing
# @title Drawing code: Figs. 9 and 10, good news about the future
def good_news(c_new=0.7, prices="flexible"):
    """Good news raises consumption today from 0.6 to c_new.

    Draws Fig. 9 and Fig. 10 (adapted from Figs. 15.14 and 15.15 in Jones), with
    flexible prices (labor_shock) or sticky prices (sticky_prices).

    Arguments
        c_new  : consumption after the news, c'
        prices : "flexible" or "sticky"
    Returns
        a Plotly figure
    """
    # flexible prices: only labor supply moves, as in Fig. 5
    if prices == "flexible":
        return labor_shock(c_new=c_new)
    # sticky prices: demand rises with consumption, Y' = Y0 + (c' - c)
    return sticky_prices(Y_new=Y0 + (c_new - C_BAR), c_new=c_new)
```

```python
# kind: widget
# Fig. 9 with a slider and buttons. `ToggleButtons` shows a row of buttons, one per
# option; good_news receives the text of the selected button
interact(
    good_news,
    c_new=FloatSlider(value=0.7, min=0.5, max=0.8, step=0.05,
                      description="consumption after the news c′", style=WIDE),
    prices=ToggleButtons(options=["flexible", "sticky"], value="flexible",
                         description="prices"),
);
```

```python
# kind: website
# @title Website version: Fig. 9 with a precomputed slider for consumption
# one picture of Fig. 9 per value of c'
slider_figure(
    good_news,
    "c_new",
    [0.5, 0.6, 0.7, 0.8],     # the values of c'
    start=0.7,
    label="consumption after the news c′",
)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 10: Good news in the DSGE model: sticky prices

```python
# kind: widget
# Fig. 10: the function of Fig. 9, with the sticky-prices button selected
interact(
    good_news,
    c_new=FloatSlider(value=0.7, min=0.5, max=0.8, step=0.05,
                      description="consumption after the news c′", style=WIDE),
    prices=ToggleButtons(options=["flexible", "sticky"], value="sticky",
                         description="prices"),
);
```

```python
# kind: website
# @title Website version: Fig. 10 with a slider between flexible and sticky prices
# a slider with two steps: flexible prices, then sticky prices
slider_figure(
    good_news,
    "prices",
    ["flexible", "sticky"],
    start="sticky",
    label="prices",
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
shocks = {"productivity": 0.95, "government spending": 0.97, "investment technology": 0.71,
          "risk premium": 0.18, "monetary policy": 0.12}
for name, rho_shock in shocks.items():
    half_life = np.log(2) / -np.log(rho_shock)
    print(f"{name:22s} half-life {half_life:5.2f} quarters, left after a year {rho_shock ** 4:.4f}")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
inputs = pd.read_csv(DATA_URL + "tfp_inputs.csv")
ratio = inputs.hours_growth.std() / inputs.tfp_util.std()
print(f"standard deviations: hours {inputs.hours_growth.std():.2f}, adjusted TFP {inputs.tfp_util.std():.2f}")
print(f"elasticity needed {ratio:.2f}, so eta = {3 * ratio / (3 - ratio):.1f}")
for eta in (0.5, 1.0, 3.0):
    print(f"eta = {eta}: employment elasticity {3 * eta / (3 + eta):.3f}")
```

### Data-based problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
inputs = pd.read_csv(DATA_URL + "tfp_inputs.csv")
print(f"hours and raw TFP:      {inputs.hours_growth.corr(inputs.tfp_solow):+.2f}")
print(f"hours and adjusted TFP: {inputs.hours_growth.corr(inputs.tfp_util):+.2f}")
print(f"hours and utilization:  {inputs.hours_growth.corr(inputs.utilization):+.2f}")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
inputs = pd.read_csv(DATA_URL + "tfp_inputs.csv")
inputs["simple"] = solow_residual(inputs.gdp_growth, inputs.capital_growth, inputs.hours_growth)
alpha = inputs.capital_share
inputs["full"] = (inputs.gdp_growth - alpha * inputs.capital_growth
                  - (1 - alpha) * (inputs.hours_growth + inputs.labor_quality))
print(inputs[inputs.year.isin([2009, 2020])][["year", "simple", "full", "tfp_solow"]].round(2).to_string(index=False))
gap = inputs.simple - inputs.tfp_solow
print(f"equation (3): correlation {inputs.simple.corr(inputs.tfp_solow):.3f}, average gap {gap.mean():.2f}")
print(f"with alpha and labor quality: largest gap {(inputs.full - inputs.tfp_solow).abs().max():.2f}")
print(inputs.nlargest(3, "labor_quality")[["year", "hours_growth", "labor_quality"]].to_string(index=False))
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
pwt = pd.read_csv(DATA_URL + "pwt_growth.csv")
rows = []
for country in sorted(pwt.country.unique()):
    data = pwt[pwt.country == country]
    rows.append({"country": country, "region": data.region.iloc[0], "years": len(data),
                 "r": data.gdp_growth.corr(data.tfp_growth)})
table = pd.DataFrame(rows).sort_values("r")
us_r = table[table.country == "United States"].r.iloc[0]
print(f"median correlation {table.r.median():.2f}; United States {us_r:.2f}, "
      f"rank {(table.r < us_r).sum() + 1} of {len(table)} from the lowest")
print(table.head(5).round(2).to_string(index=False))
print(table.groupby("region").r.median().round(2).sort_values())
```

### Modeling problems

```python
# kind: widget
interact(labor_market,
         A=FloatSlider(value=1.0, min=0.9, max=1.1, step=0.005, readout_format=".3f", description="TFP Ā",
                       style=WIDE),
         c=fixed(C_BAR), ell=fixed(ELL_BAR));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
L_2020, w_2020 = equilibrium(A=1.0181)       # the measured rise of 1.81 percent
Y_2020 = output(L_2020, 1.0181)
print(f"TFP 1.0181: employment {L_2020:.4f}, real wage {w_2020:.4f}, output {Y_2020:.4f}")
print(f"Output: model {100 * (Y_2020 - 1):+.2f}%, data -2.90%, a miss of {100 * (Y_2020 - 1) + 2.90:.2f} points")
```

```python
# kind: widget
def spending_multiplier(G_rise=0.1, share=1.0):
    """Figs. 2 and 5 again: purchases rise by G_rise and consumption falls by share x G_rise."""
    c_new = C_BAR - share * G_rise
    L_base, w_base = equilibrium()
    L_new, w_new = equilibrium(c=c_new)
    multiplier = (output(L_new) - output(L_base)) / G_rise
    fig = labor_market(c=c_new)
    fig.update_layout(title=f"Employment {L_new:.2f}, output {output(L_new):.2f}, "
                            f"multiplier ΔY/ΔG = {round(multiplier, 2) + 0.0:.2f}")
    return fig


interact(spending_multiplier,
         G_rise=FloatSlider(value=0.1, min=0.02, max=0.2, step=0.02, description="rise in purchases ΔG", style=WIDE),
         share=FloatSlider(value=1.0, min=0.0, max=1.0, step=0.1, description="share cut from consumption",
                           style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
L_base, w_base = equilibrium()
for share in (1.0, 0.8, 0.9, 0.3):
    L_new, w_new = equilibrium(c=C_BAR - share * 0.1)
    multiplier = (output(L_new) - output(L_base)) / 0.1
    print(f"share {share}: employment {L_new:.3f}, output {output(L_new):.3f}, "
          f"multiplier {round(multiplier, 2) + 0.0:.2f}")
c_exact = C_BAR / 1.08 ** 2                  # the consumption that gives output 1.08
print(f"A multiplier of 0.8 needs c' = {c_exact:.3f}, a share of {(C_BAR - c_exact) / 0.1:.2f}")
```

```python
# kind: widget
def expansion(friction="sticky wages", size=3.0):
    """Figs. 7 and 8 again: prices (sticky wages) or the output demanded (sticky prices) rise by size percent."""
    if friction == "sticky wages":
        return sticky_wages(t=1, P_new=1 + size / 100, W_bar=0.75)
    fig = sticky_prices(Y_new=1 + size / 100, c_new=C_BAR)
    for trace in fig.data:
        if trace.text == ("A",):
            trace.textposition = "top left"      # keeps the letter A clear of a nearby point B
    return fig


interact(expansion,
         friction=ToggleButtons(options=["sticky wages", "sticky prices"], value="sticky wages",
                                description="friction"),
         size=FloatSlider(value=3.0, min=2.0, max=10.0, step=0.5, readout_format=".1f",
                          description="size of the expansion (percent)", style=WIDE));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
P_new = 1.1 ** (1 / 3)
L_A, L_B = labor_demand(0.75), labor_demand(0.75 / P_new)
print(f"Sticky wages: P' = {P_new:.4f}, employment {L_A:.3f} -> {L_B:.3f}, real wage 0.750 -> {0.75 / P_new:.3f}")
Y_new = 1.1 ** (2 / 3)
L_sticky = labor_needed(Y_new)
print(f"Sticky prices: Y' = {Y_new:.4f}, employment 1.000 -> {L_sticky:.3f}, "
      f"real wage {supply_wage(1.0):.3f} -> {supply_wage(L_sticky):.3f}")
```

```python
# kind: widget
interact(labor_shock,
         A_new=FloatSlider(value=1.0, min=0.8, max=1.0, step=0.1, description="TFP after the shock Ā′", style=WIDE),
         tau=FloatSlider(value=0.0, min=0.0, max=0.2, step=0.1, description="tax-like wedge τ", style=WIDE),
         c_new=fixed(C_BAR));
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for A_new, tau in [(0.9, 0.0), (1.0, 0.1)]:
    L_new, w_new = equilibrium(A=A_new, tau=tau)
    g_L = 100 * np.log(L_new)                     # percent, as 100 times the change in the log
    g_Y = 100 * np.log(output(L_new, A_new))
    residual = round(solow_residual(g_Y, 0.0, g_L), 2) + 0.0
    print(f"A = {A_new}, tau = {tau}: employment {g_L:.2f}%, output {g_Y:.2f}%, Solow residual {residual:.2f}%")
```
