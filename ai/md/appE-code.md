# Code: E. Growth and Convergence Across Countries

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/appE-growth-and-convergence-across-countries.html

## Learning goals

## Setup

```python
# kind: model
# Libraries used in this appendix
import math                                     # math on single numbers
import numpy as np                              # numbers and arrays
import pandas as pd                             # data tables
import plotly.express as px                     # quick charts from data tables
import plotly.graph_objects as go               # charts built piece by piece
import plotly.io as pio
from plotly.subplots import make_subplots       # several panels in one chart
import statsmodels.api as sm                    # regressions with standard errors
from scipy import optimize, stats               # nonlinear least squares; t and chi-squared distributions
from ipywidgets import interact, FloatSlider, IntSlider, ToggleButtons, Dropdown

# One light blue/green look for every chart
BLUE, TEAL, GREEN, GRAY, ORANGE = "#16528c", "#008070", "#7fb23a", "#8a96a3", "#c4651a"
pio.templates.default = "plotly_white"
pio.templates["plotly_white"].layout.update(width=860, height=480)   # same size in Colab and on the website
px.defaults.color_discrete_sequence = [BLUE, TEAL, GREEN, ORANGE, "#8e5ea2", "#5aa0d8", "#0b4f47"]
WIDE = {"description_width": "initial"}         # show the full widget labels

# Colab only: let Plotly charts appear inside the interactive widgets
try:
    import google.colab
    google.colab.output.enable_custom_widget_manager()
except ImportError:
    pass                                        # not running in Colab: nothing to do

# The data file of this appendix lives in the book's GitHub repository
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/appE/"
```

```python
# kind: helper
# @title Helpers for the website versions (run this cell; you do not need to read it)
def slider_figure(make_figure, name, values, start, label=None):
    """Precompute make_figure(name=value) for every value and join the results with one slider.

    The website cannot run Python, so each interactive figure also gets this precomputed version.
    """
    figures = [make_figure(**{name: v}) for v in values]
    first = values.index(start)
    fig = go.Figure(layout=figures[first].layout)
    owner = []                                  # which precomputed figure each trace comes from
    for i, f in enumerate(figures):
        for trace in f.data:
            trace.visible = (i == first)
            fig.add_trace(trace)
            owner.append(i)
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
# kind: helper
# @title Helper for the website versions with buttons (run this cell; you do not need to read it)
def button_figure(make_figure, name, values, start):
    """Like slider_figure, but with one button per value; each button also sets the y-axis."""
    figures = [make_figure(**{name: v}) for v in values]
    first = values.index(start)
    fig = go.Figure(layout=figures[first].layout)
    owner = []
    for i, f in enumerate(figures):
        for trace in f.data:
            trace.visible = (i == first)
            fig.add_trace(trace)
            owner.append(i)
    buttons = []
    for i, f in enumerate(figures):
        layout = {"title": f.layout.title.to_plotly_json(), "yaxis": f.layout.yaxis.to_plotly_json(),
                  "annotations": [a.to_plotly_json() for a in f.layout.annotations],
                  "shapes": [s.to_plotly_json() for s in f.layout.shapes]}
        visible = [o == i for o in owner]
        buttons.append(dict(label=str(values[i]), method="update", args=[{"visible": visible}, layout]))
    fig.update_layout(updatemenus=[dict(type="buttons", direction="right", buttons=buttons, active=first,
                                        x=0, y=1.02, xanchor="left", yanchor="bottom")],
                      margin=dict(t=130))
    return fig
```

## E.1 Why convergence?

## E.2 From the Solow model to a convergence regression

### Assumptions

### Solving the model

### What the model predicts

### The model in code

```python
# kind: model
def speed_of_convergence(alpha, n, g, d):
    """Equation (2): beta = (1 - alpha)(n + g + d)."""
    return (1 - alpha) * (n + g + d)


def solow_gap_path(alpha=1/3, n=0.01, g=0.02, d=0.05, s=0.2, start=0.75, years=150, dt=0.05):
    """Simulate equation (1) from y-hat = start * y-hat*; return the years and the log gap ln(y-hat*/y-hat)."""
    k_star = (s / (n + g + d)) ** (1 / (1 - alpha))
    k = k_star * start ** (1 / alpha)            # so that y-hat(0) = start * y-hat*
    steps = int(years / dt)
    t = np.zeros(steps + 1)
    gap = np.zeros(steps + 1)
    for i in range(steps + 1):
        t[i] = i * dt
        gap[i] = alpha * (math.log(k_star) - math.log(k))
        k = k + dt * (s * k ** alpha - (n + g + d) * k)
    return t, gap
```

```python
# kind: model
beta = speed_of_convergence(1/3, 0.01, 0.02, 0.05)
t, gap = solow_gap_path()
simulated = t[np.argmax(gap <= gap[0] / 2)]     # first year in which the gap has halved
print(f"speed of convergence beta = {beta:.4f} ({100 * beta:.1f} percent a year)")
print(f"half-life from equation (4): {math.log(2) / beta:.1f} years")
print(f"half-life in the simulation: {simulated:.1f} years")
```

### Seeing the speed of convergence

```python
# kind: model
def convergence_figure(alpha=0.33, n=0.01, g=0.02, d=0.05):
    """The log gap to the steady state: exact simulation of equation (1) and the approximation, equation (3)."""
    beta = speed_of_convergence(alpha, n, g, d)
    t, gap = solow_gap_path(alpha, n, g, d)
    t, gap = t[::20], gap[::20]                  # plot one point a year (the simulation step is 0.05)
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=t, y=gap, mode="lines", name="Exact (simulation)",
                             line=dict(color=BLUE, width=3)))
    fig.add_trace(go.Scatter(x=t, y=gap[0] * np.exp(-beta * t), mode="lines", name="Approximation",
                             line=dict(color=TEAL, width=2, dash="dash")))
    half = math.log(2) / beta
    if half < 150:
        fig.add_vline(x=half, line=dict(color=GRAY, dash="dot"))
        fig.add_annotation(x=half, y=0.27, text=f"half-life {half:.0f} years", xanchor="left",
                           xshift=4, showarrow=False)
    fig.update_layout(title=f"β = (1 − α)(n + g + d) = {100 * beta:.1f}% a year, half-life {half:.0f} years",
                      xaxis=dict(title="Years", range=[0, 150]),
                      yaxis=dict(title="Log gap to the steady state", range=[0, 0.31]),
                      legend=dict(x=0.99, xanchor="right", y=0.98))
    return fig
```

```python
# kind: widget
interact(convergence_figure,
         alpha=FloatSlider(value=0.33, min=0.1, max=0.9, step=0.01, description="capital share α", style=WIDE),
         n=FloatSlider(value=0.01, min=0.0, max=0.04, step=0.005, description="population growth n",
                       style=WIDE, readout_format=".3f"),
         g=FloatSlider(value=0.02, min=0.0, max=0.04, step=0.005, description="technology growth g",
                       style=WIDE, readout_format=".3f"),
         d=FloatSlider(value=0.05, min=0.01, max=0.1, step=0.01, description="depreciation d", style=WIDE));
```

```python
# kind: website
# @title Website version: move the capital share α
slider_figure(convergence_figure, "alpha", [0.2, 0.33, 0.4, 0.5, 0.6, 0.75, 0.9], start=0.33,
              label="capital share α")
```

```python
# kind: model
# Your turn: try it here
```

## E.3 The data: 84 countries, 1960–2019

```python
# kind: model
data = pd.read_csv(DATA_URL + "pwt100_convergence.csv")
print(data.shape, "|", data["country"].nunique(), "countries |", data["year"].min(), "to", data["year"].max())
data.head()
```

```python
# kind: model
print(data["gdppc"].describe().round(0))
print("skewness of gdppc:     ", round(data["gdppc"].skew(), 2))
print("skewness of log gdppc: ", round(np.log(data["gdppc"]).skew(), 2))
```

```python
# kind: model
wide = data.pivot(index="country", columns="year", values="gdppc")
print(wide.shape)
wide[[1960, 2000, 2019]].round(0).sort_values(1960).iloc[[0, 1, 2, -3, -2, -1]]
```

## E.4 β-convergence: do poor countries grow faster?

```python
# kind: model
def cross_section(start, end):
    """One row per country: log GDP per person in the start year and average annual growth to the end year."""
    T = end - start
    table = pd.DataFrame({"country": wide.index,
                          "log_y0": np.log(wide[start]).values,
                          "growth": (np.log(wide[end] / wide[start]) / T).values})
    return table


table = cross_section(1960, 2019)
fit = sm.OLS(table["growth"], sm.add_constant(table["log_y0"])).fit(cov_type="HC1", use_t=True)
print(fit.summary().tables[1])
print(f"R-squared = {fit.rsquared:.4f}, N = {int(fit.nobs)}")
```

```python
# kind: model
def to_speed(lam, T):
    """Equation (7): the speed beta implied by the slope lam over T years."""
    if 1 + lam * T <= 0:
        return np.nan
    return -math.log(1 + lam * T) / T


def half_life(beta):
    """Equation (4): years to close half of the gap (only for convergence, beta > 0)."""
    return math.log(2) / beta if beta > 0 else np.nan
```

```python
# kind: model
def beta_ols(start, end):
    """OLS of growth on log initial income (robust errors), converted to the speed and the half-life."""
    table = cross_section(start, end)
    fit = sm.OLS(table["growth"], sm.add_constant(table["log_y0"])).fit(cov_type="HC1", use_t=True)
    T = end - start
    lam = fit.params["log_y0"]
    lam_lo, lam_hi = fit.conf_int().loc["log_y0"]
    beta = to_speed(lam, T)
    return {"start": start, "end": end, "a": fit.params["const"], "lam": lam, "se": fit.bse["log_y0"],
            "p": fit.pvalues["log_y0"], "lam_lo": lam_lo, "lam_hi": lam_hi, "r2": fit.rsquared,
            "beta": beta, "beta_lo": to_speed(lam_hi, T), "beta_hi": to_speed(lam_lo, T),
            "half_life": half_life(beta)}
```

```python
# kind: model
def verdict(res):
    """Read the sign and the significance (5 percent) of the slope."""
    if res["p"] >= 0.05:
        return "no significant relation"
    return "convergence" if res["lam"] < 0 else "divergence"
```

```python
# kind: model
def beta_figure(start=1960, end=2019):
    """Growth from start to end against log GDP per person in the start year, with the OLS line."""
    if end - start < 5:
        return go.Figure().update_layout(title="Choose an end year at least 5 years after the start year")
    table = cross_section(start, end)
    res = beta_ols(start, end)
    big = table["growth"].abs().max() > 0.1      # widen the axis only when a point would leave it
    fig = px.scatter(table, x="log_y0", y="growth", hover_name="country",
                     labels={"log_y0": f"Log GDP per person in {start}",
                             "growth": f"Average annual growth, {start}–{end}"},
                     range_x=[6, 11.6], range_y=[-0.2, 0.2] if big else [-0.04, 0.11])
    fig.update_traces(marker=dict(color=BLUE, size=8, opacity=0.75))
    x = np.array([6.0, 11.6])
    fig.add_trace(go.Scatter(x=x, y=res["a"] + res["lam"] * x, mode="lines", name="OLS line",
                             line=dict(color=ORANGE, width=3)))
    fig.update_layout(showlegend=False,
                      title=f"{start}–{end}: slope λ = {res['lam']:+.5f} (p = {res['p']:.2f}), "
                            f"{verdict(res)}")
    return fig
```

```python
# kind: widget
interact(beta_figure,
         start=IntSlider(value=1960, min=1960, max=2014, step=1, description="start year", style=WIDE),
         end=IntSlider(value=2019, min=1965, max=2019, step=1, description="end year", style=WIDE));
```

```python
# kind: website
# @title Website version: move the start year (the end year is 2019)
slider_figure(beta_figure, "start", [1960, 1970, 1980, 1990, 2000, 2010], start=1960, label="start year")
```

```python
# kind: model
# Your turn: try it here
```

## E.5 A structural break at 2000

```python
# kind: model
for start, end in [(1960, 2000), (2000, 2019)]:
    res = beta_ols(start, end)
    print(f"{start}-{end}: slope = {res['lam']:+.5f} (SE {res['se']:.5f}, p = {res['p']:.3f}), "
          f"speed beta = {res['beta']:+.5f}  ->  {verdict(res)}")
```

```python
# kind: model
def era_traces(start, end):
    """Scatter points and the OLS line for one era."""
    table = cross_section(start, end)
    res = beta_ols(start, end)
    points = go.Scatter(x=table["log_y0"], y=table["growth"], mode="markers", text=table["country"],
                        hovertemplate="%{text}<br>log income %{x:.2f}<br>growth %{y:.3f}<extra></extra>",
                        marker=dict(color=BLUE, size=7, opacity=0.7))
    x = np.array([6.0, 11.6])
    line = go.Scatter(x=x, y=res["a"] + res["lam"] * x, mode="lines", line=dict(color=ORANGE, width=3),
                      hoverinfo="skip")
    return points, line, res
```

```python
# kind: model
def break_figure(breakpoint=2000):
    """beta-convergence before and after a breakpoint year, in two panels."""
    titles = (f"1960–{breakpoint}", f"{breakpoint}–2019")
    fig = make_subplots(rows=1, cols=2, subplot_titles=titles, shared_yaxes=True, horizontal_spacing=0.06)
    words = []
    for col, (start, end) in enumerate([(1960, breakpoint), (breakpoint, 2019)], start=1):
        points, line, res = era_traces(start, end)
        fig.add_trace(points, row=1, col=col)
        fig.add_trace(line, row=1, col=col)
        words.append(f"λ = {res['lam']:+.4f} ({verdict(res)})")
    fig.update_xaxes(title="Log GDP per person at the start", range=[6, 11.6])
    fig.update_yaxes(range=[-0.06, 0.13])
    fig.update_yaxes(title="Average annual growth", col=1)
    fig.update_layout(showlegend=False, title=f"Before: {words[0]}<br>After: {words[1]}",
                      margin=dict(t=110))
    return fig
```

```python
# kind: widget
interact(break_figure,
         breakpoint=IntSlider(value=2000, min=1970, max=2010, step=1, description="breakpoint year", style=WIDE));
```

```python
# kind: website
# @title Website version: move the breakpoint
fig = slider_figure(break_figure, "breakpoint", [1970, 1975, 1980, 1985, 1990, 1995, 2000, 2005, 2010],
                    start=2000, label="breakpoint year")
fig.layout.sliders[0].pad.t = 90                 # keep the slider label clear of the x-axis titles
fig
```

```python
# kind: model
# Your turn: try it here
```

## E.6 From the slope to the speed: the OLS route

```python
# kind: model
periods = [(1960, 2019), (1960, 2000), (1980, 2019), (1990, 2019), (1995, 2019), (2000, 2019)]
rows = []
for start, end in periods:
    res = beta_ols(start, end)
    rows.append({"period": f"{start}–{end}", "slope": res["lam"], "p-value": res["p"],
                 "speed": res["beta"], "speed (% a year)": 100 * res["beta"],
                 "half-life (years)": res["half_life"], "verdict": verdict(res)})
speeds = pd.DataFrame(rows)
speeds.round({"slope": 5, "p-value": 3, "speed": 5, "speed (% a year)": 2, "half-life (years)": 0})
```

```python
# kind: model
fig = px.bar(speeds, x="period", y="speed (% a year)", color="verdict", text_auto=".2f",
             color_discrete_map={"convergence": BLUE, "divergence": ORANGE,
                                 "no significant relation": GRAY},
             labels={"period": "Period", "speed (% a year)": "Speed of convergence β (% a year)"},
             category_orders={"period": list(speeds["period"])},         # keep the periods in table order
             title="The speed of convergence is far below the 2 percent benchmark", range_y=[-1, 2.5])
fig.add_hline(y=2, line=dict(color=TEAL, dash="dash"))
fig.add_annotation(x=5, y=2, text="2% benchmark (half-life 35 years)", yshift=12, showarrow=False,
                   xanchor="right")
fig.update_layout(legend_title_text="")
fig
```

```python
# kind: model
# Your turn: try it here
```

## E.7 Estimating the speed directly: nonlinear least squares

```python
# kind: model
def beta_nls(start, end):
    """Estimate the speed beta directly by NLS (the slope formula of equation (6)), with robust errors."""
    table = cross_section(start, end)
    x, growth = table["log_y0"].values, table["growth"].values
    T = end - start

    def bsm(x, a, beta):
        """Average growth predicted by equation (6)."""
        return a - (1 - np.exp(-beta * T)) / T * x

    (a, beta), _ = optimize.curve_fit(bsm, x, growth, p0=[0.0, 0.0])
    resid = growth - bsm(x, a, beta)
    J = np.column_stack([np.ones_like(x), -x * np.exp(-beta * T)])   # d(bsm)/da and d(bsm)/d(beta)
    bread = np.linalg.inv(J.T @ J)
    meat = (J * resid[:, None] ** 2).T @ J
    N = len(x)
    se = math.sqrt((bread @ meat @ bread)[1, 1] * N / (N - 2))
    t_crit = stats.t.ppf(0.975, N - 2)
    p = 2 * stats.t.sf(abs(beta / se), N - 2)
    return {"beta": beta, "se": se, "p": p, "beta_lo": beta - t_crit * se, "beta_hi": beta + t_crit * se}


res = beta_nls(2000, 2019)
print(f"NLS, 2000-2019: beta = {res['beta']:.5f} (SE {res['se']:.5f}, p = {res['p']:.3f}), "
      f"95% CI [{res['beta_lo']:.5f}, {res['beta_hi']:.5f}], half-life {half_life(res['beta']):.0f} years")
```

```python
# kind: model
rows = []
for start, end in periods:
    ols_res, nls_res = beta_ols(start, end), beta_nls(start, end)
    rows.append({"period": f"{start}–{end}", "speed, OLS route": ols_res["beta"],
                 "speed, NLS": nls_res["beta"], "difference": nls_res["beta"] - ols_res["beta"],
                 "NLS p-value": nls_res["p"], "NLS low": nls_res["beta_lo"], "NLS high": nls_res["beta_hi"]})
compare = pd.DataFrame(rows)
compare
```

```python
# kind: model
fig = px.scatter(compare, x="period", y=100 * compare["speed, NLS"],
                 error_y=100 * (compare["NLS high"] - compare["speed, NLS"]),
                 labels={"period": "Period", "y": "Speed of convergence β (% a year)"},
                 title="NLS estimates of the speed of convergence with 95% confidence intervals",
                 range_y=[-1, 2.5])
fig.update_traces(marker=dict(color=BLUE, size=12), error_y=dict(color=BLUE, thickness=2))
fig.add_hline(y=0, line=dict(color=GRAY))
fig.add_hline(y=2, line=dict(color=TEAL, dash="dash"))
fig.add_annotation(x=5, y=2, text="2% benchmark", yshift=12, showarrow=False, xanchor="right")
fig
```

```python
# kind: model
# Your turn: try it here
```

## E.8 Rolling windows: when did convergence start?

```python
# kind: model
def rolling_table(end=2019, shortest=9):
    """Slope, OLS-route speed and NLS speed for every start year from 1960 to end - shortest."""
    rows = []
    for start in range(1960, end - shortest + 1):
        ols_res, nls_res = beta_ols(start, end), beta_nls(start, end)
        rows.append({"start": start, "lam": ols_res["lam"], "lam_lo": ols_res["lam_lo"],
                     "lam_hi": ols_res["lam_hi"], "beta": ols_res["beta"], "beta_lo": ols_res["beta_lo"],
                     "beta_hi": ols_res["beta_hi"], "nls": nls_res["beta"], "nls_lo": nls_res["beta_lo"],
                     "nls_hi": nls_res["beta_hi"], "p": ols_res["p"], "half_life": ols_res["half_life"]})
    return pd.DataFrame(rows)


rolling = rolling_table()
rolling[rolling["start"] % 5 == 0][["start", "lam", "p", "beta", "beta_lo", "beta_hi", "half_life"]].round(5)
```

```python
# kind: model
MEASURES = {"slope λ (OLS)": ("lam", "Slope λ"),
            "speed β (OLS route)": ("beta", "Speed of convergence β"),
            "speed β (NLS)": ("nls", "Speed of convergence β")}


def rolling_figure(measure="speed β (OLS route)", end=2019):
    """One estimate per start year (end year fixed), with its 95% confidence band."""
    table = rolling_table(end)
    col, axis_title = MEASURES[measure]
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=list(table["start"]) + list(table["start"])[::-1],
                             y=list(table[col + "_hi"]) + list(table[col + "_lo"])[::-1],
                             fill="toself", fillcolor="rgba(22, 82, 140, 0.15)", line=dict(width=0),
                             hoverinfo="skip", name="95% confidence interval"))
    fig.add_trace(go.Scatter(x=table["start"], y=table[col], mode="lines+markers", name=measure,
                             line=dict(color=BLUE, width=3), marker=dict(size=5),
                             hovertemplate="start %{x}<br>%{y:.5f}<extra></extra>"))
    fig.add_hline(y=0, line=dict(color=GRAY))
    big = table[[col + "_lo", col + "_hi"]].abs().max().max() > 0.012
    fig.update_layout(title=f"Rolling {measure}, start year moves forward, end year {end}",
                      xaxis=dict(title="Start year", range=[1959, 2011]),
                      yaxis=dict(title=axis_title, range=[-0.03, 0.03] if big else [-0.012, 0.012]),
                      showlegend=False)
    return fig
```

```python
# kind: widget
interact(rolling_figure,
         measure=ToggleButtons(options=list(MEASURES), value="speed β (OLS route)", description="estimate",
                               style=WIDE),
         end=Dropdown(options=[2000, 2005, 2008, 2010, 2015, 2019], value=2019, description="end year",
                      style=WIDE));
```

```python
# kind: website
# @title Website version: switch between the three estimates (end year 2019)
button_figure(rolling_figure, "measure", list(MEASURES), start="speed β (OLS route)")
```

```python
# kind: model
# Your turn: try it here
```

## E.9 σ-convergence: are incomes becoming more equal?

```python
# kind: model
def variance_ci(values):
    """Equations (8) and (9): sample variance of log income and its 95% chi-squared interval."""
    logs = np.log(values)
    N = len(logs)
    v = logs.var()                               # pandas divides by N - 1
    low = (N - 1) * v / stats.chi2.ppf(0.975, N - 1)
    high = (N - 1) * v / stats.chi2.ppf(0.025, N - 1)
    return v, low, high


rows = []
for year in wide.columns:
    v, low, high = variance_ci(wide[year])
    rows.append({"year": year, "variance": v, "low": low, "high": high, "sd": math.sqrt(v)})
sigma = pd.DataFrame(rows)
sigma[sigma["year"].isin([1960, 2019])].round(3)
```

```python
# kind: model
def sigma_bar_figure(year_a=1960, year_b=2019):
    """The variance of log GDP per person in two years, with 95% confidence intervals."""
    if year_a >= year_b:
        return go.Figure().update_layout(title="Choose a second year after the first year")
    two = sigma[sigma["year"].isin([year_a, year_b])].copy()
    two["label"] = two["year"].astype(str)
    two["plus"] = two["high"] - two["variance"]
    two["minus"] = two["variance"] - two["low"]
    change = 100 * (two["variance"].iloc[-1] / two["variance"].iloc[0] - 1)
    fig = px.bar(two, x="label", y="variance", error_y="plus", error_y_minus="minus", text_auto=".3f",
                 labels={"label": "Year", "variance": "Variance of log GDP per person"},
                 range_y=[0, 2.8], title=f"Variance of log GDP per person, {year_a} to {year_b}: {change:+.0f}%")
    fig.update_traces(marker_color=[GRAY, BLUE], textposition="inside", insidetextanchor="start", width=0.5)
    fig.update_xaxes(type="category")            # the years are labels, not numbers
    return fig
```

```python
# kind: widget
interact(sigma_bar_figure,
         year_a=IntSlider(value=1960, min=1960, max=2018, step=1, description="first year", style=WIDE),
         year_b=IntSlider(value=2019, min=1961, max=2019, step=1, description="second year", style=WIDE));
```

```python
# kind: website
# @title Website version: compare 1960 with a later year
slider_figure(sigma_bar_figure, "year_b", [1970, 1980, 1990, 2000, 2006, 2010, 2019], start=2019,
              label="second year")
```

```python
# kind: model
# Your turn: try it here
```

## E.10 Why β-convergence is not enough

```python
# kind: model
start, end = 2000, 2019
T = end - start
table = cross_section(start, end)
res = beta_ols(start, end)
resid = table["growth"] - (res["a"] + res["lam"] * table["log_y0"])
pull = (1 + res["lam"] * T) ** 2 * table["log_y0"].var()
push = T ** 2 * resid.var()
print(f"variance in {start}:                 {table['log_y0'].var():.4f}")
print(f"catch-up term (1 + lam T)^2 * var_0: {pull:.4f}")
print(f"shock term T^2 * var(residuals):     {push:.4f}")
print(f"sum = predicted variance in {end}:   {pull + push:.4f}")
print(f"actual variance in {end}:            {np.log(wide[end]).var():.4f}")
```

```python
# kind: model
rows = []
for start in range(1960, 2020, 10):
    end = min(start + 10, 2019)
    res = beta_ols(start, end)
    rows.append({"decade": f"{start}–{end}", "slope": res["lam"], "p-value": res["p"],
                 "verdict": verdict(res), "variance at start": sigma.loc[sigma["year"] == start, "variance"].iloc[0]})
decades = pd.DataFrame(rows)
decades.round({"slope": 5, "p-value": 3, "variance at start": 3})
```

```python
# kind: model
fig = make_subplots(rows=1, cols=2, subplot_titles=("Slope λ in each decade", "Variance at the start"))
colors = []
for lam in decades["slope"]:
    colors.append(ORANGE if lam > 0 else BLUE)            # orange = divergence, blue = convergence
fig.add_trace(go.Bar(x=decades["decade"], y=decades["slope"], marker_color=colors,
                     hovertemplate="%{x}<br>slope %{y:.5f}<extra></extra>"), row=1, col=1)
fig.add_trace(go.Bar(x=decades["decade"], y=decades["variance at start"], marker_color=TEAL,
                     hovertemplate="%{x}<br>variance %{y:.3f}<extra></extra>"), row=1, col=2)
fig.update_yaxes(range=[-0.006, 0.0105], row=1, col=1)
fig.update_yaxes(range=[0, 2.2], row=1, col=2)
fig.update_layout(showlegend=False, title="Divergence until 2000 and convergence after; the variance stopped rising")
fig
```

```python
# kind: model
# Your turn: try it here
```

## E.11 σ over time

```python
# kind: model
peak = sigma.loc[sigma["variance"].idxmax()]
fig = px.line(sigma, x="year", y="variance", markers=True,
              labels={"year": "Year", "variance": "Variance of log GDP per person"},
              title=f"σ-divergence until {int(peak['year'])}, a slight narrowing since", range_y=[0, 2.9])
fig.add_trace(go.Scatter(x=list(sigma["year"]) + list(sigma["year"])[::-1],
                         y=list(sigma["high"]) + list(sigma["low"])[::-1], fill="toself",
                         fillcolor="rgba(22, 82, 140, 0.15)", line=dict(width=0), hoverinfo="skip",
                         showlegend=False))
fig.update_traces(line=dict(color=BLUE, width=3), marker=dict(size=5), selector=dict(mode="lines+markers"))
fig.add_annotation(x=peak["year"], y=peak["variance"], text=f"peak {peak['variance']:.3f} in {int(peak['year'])}",
                   ay=-40, ax=-60, arrowcolor=GRAY)
fig
```

```python
# kind: model
# Your turn: try it here
```

## E.12 Convergence heatmaps: every start and end year

```python
# kind: model
rows = []
for start in range(1960, 2019):
    for end in range(start + 1, 2020):
        table = cross_section(start, end)
        lam = np.polyfit(table["log_y0"], table["growth"], 1)[0]   # OLS slope (no standard errors needed)
        try:
            nls = beta_nls(start, end)["beta"]
        except RuntimeError:
            nls = np.nan
        rows.append({"start": start, "end": end, "lam": lam, "beta_ols": to_speed(lam, end - start),
                     "beta_nls": nls})
heat = pd.DataFrame(rows)
print(len(heat), "periods;", heat["beta_nls"].isna().sum(), "failed NLS searches")
print("largest gap between the two routes:", (heat["beta_nls"] - heat["beta_ols"]).abs().max())
print(f"share of periods with convergence (beta > 0): {(heat['beta_ols'] > 0).mean():.0%}")
```

```python
# kind: model
HEAT = {"speed β (OLS route)": ("beta_ols", "β, % a year"), "speed β (NLS)": ("beta_nls", "β, % a year"),
        "slope λ (OLS)": ("lam", "λ × 100")}


def heatmap_figure(measure="speed β (OLS route)"):
    """One cell per start and end year, colored by the estimate (blue = convergence)."""
    col, unit = HEAT[measure]
    grid = heat.pivot(index="start", columns="end", values=col) * 100
    scale = "RdBu_r" if col == "lam" else "RdBu"   # blue is convergence in both cases
    fig = go.Figure(go.Heatmap(z=grid.values, x=grid.columns, y=grid.index, colorscale=scale, zmid=0,
                               zmin=-1, zmax=1, colorbar=dict(title=unit),
                               hovertemplate="start %{y}, end %{x}<br>%{z:.2f}<extra></extra>"))
    fig.update_layout(title=f"Convergence heatmap: {measure}, every period from 1960 to 2019",
                      xaxis=dict(title="End year", range=[1960.5, 2019.5]),
                      yaxis=dict(title="Start year", range=[1959.5, 2018.5]), height=600)
    return fig
```

```python
# kind: widget
interact(heatmap_figure,
         measure=ToggleButtons(options=list(HEAT), value="speed β (OLS route)", description="estimate",
                               style=WIDE));
```

```python
# kind: website
# @title Website version: switch between the three estimates
button_figure(heatmap_figure, "measure", list(HEAT), start="speed β (OLS route)")
```

```python
# kind: model
# Your turn: try it here
```

## E.13 Discussion and summary

### Common errors and how to fix them

### Where to learn more

## Concluding remarks
