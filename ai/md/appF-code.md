# Code: F. Augmented Solow Growth Model

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/appF-augmented-solow-growth-model.html

## Learning goals

## A map of the appendix

## F.1 Why augment the Solow model?

## F.2 Setup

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
import statsmodels.formula.api as smf           # regressions written as formulas
from ipywidgets import interact, FloatSlider, ToggleButtons, Dropdown

# One light blue/green look for every chart
BLUE, TEAL, GREEN, GRAY, RUST = "#16528c", "#008070", "#7fb23a", "#8a96a3", "#c4651a"
pio.templates.default = "plotly_white"
pio.templates["plotly_white"].layout.update(width=860, height=480)   # same size in Colab and on the website
px.defaults.color_discrete_sequence = [BLUE, TEAL, GREEN, RUST, "#8e5ea2", "#5aa0d8", "#0b4f47"]
WIDE = {"description_width": "initial"}         # show the full widget labels

# Colab only: let Plotly charts appear inside the interactive widgets
try:
    import google.colab
    google.colab.output.enable_custom_widget_manager()
except ImportError:
    pass                                        # not running in Colab: nothing to do

# The data files of this appendix live in the book's GitHub repository
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/appF/"
```

```python
# kind: helper
# @title Helper for the website versions with a slider (run this cell; you do not need to read it)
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
    """Like slider_figure, but with one button per value, in a row above the chart; each button also sets the y-axis."""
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

### Tools for regressions

```python
# kind: model
LABELS = {"Intercept": "Constant", "ln_s": "ln(s_K)", "ln_ngd": "ln(n+g+d)", "ln_school": "ln(SCHOOL)",
          "ln_s_ngd": "ln(s_K) − ln(n+g+d)", "ln_school_ngd": "ln(SCHOOL) − ln(n+g+d)",
          "ln_y60": "ln(y_1960)", "ln_hc": "ln(h)"}

def reg_table(models, names):
    """Coefficients (standard errors) of several regressions, side by side, plus N and adjusted R²."""
    rows = []
    for model in models:
        for term in model.params.index:
            if LABELS[term] not in rows:
                rows.append(LABELS[term])
    columns = {}
    for model, name in zip(models, names):
        cells = {}
        for term in model.params.index:
            cells[LABELS[term]] = f"{model.params[term]:.3f} ({model.bse[term]:.3f})"
        cells["N"] = str(int(model.nobs))
        cells["adjusted R²"] = f"{model.rsquared_adj:.2f}"
        columns[name] = cells
    return pd.DataFrame(columns).reindex(rows + ["N", "adjusted R²"]).fillna("")
```

```python
# kind: model
def restriction_test(model, terms):
    """F-test that the coefficients on the listed terms add up to zero; returns F and its p-value."""
    test = model.f_test(" + ".join(terms) + " = 0")
    return float(np.squeeze(test.fvalue)), float(np.squeeze(test.pvalue))

def implied_shares(c_K, c_H=0.0):
    """Equations (3) and (7) turned around: the capital shares alpha and beta behind two coefficients."""
    alpha = c_K / (1 + c_K + c_H)
    beta = c_H / (1 + c_K + c_H)
    return alpha, beta

def implied_speed(b, T):
    """Equation (12): the speed of convergence λ and the half-life behind a slope b over T years."""
    speed = -math.log(1 + b) / T
    return speed, math.log(2) / speed
```

## F.3 The data of Mankiw, Romer and Weil

```python
# kind: model
mrw = pd.read_csv(DATA_URL + "mrw1992.csv")
print(len(mrw), "countries")
mrw.head()
```

```python
# kind: model
SAMPLES = {"Non-oil": "non_oil", "Intermediate": "intermediate", "OECD": "oecd"}

def sample(data, name):
    """The rows of one of MRW's samples."""
    return data[data[SAMPLES[name]] == 1]

for name in SAMPLES:
    print(f"{name}: {len(sample(mrw, name))} countries")
```

### The variables of the model

```python
# kind: model
G_PLUS_D = 0.05                                  # technology growth + depreciation, as in MRW

mrw["ln_y85"] = np.log(mrw["gdp_85"])
mrw["ln_y60"] = np.log(mrw["gdp_60"])
mrw["growth"] = mrw["ln_y85"] - mrw["ln_y60"]   # log growth of income per worker, 1960-1985
mrw["ln_s"] = np.log(mrw["inv_gdp"] / 100)
mrw["ln_ngd"] = np.log(mrw["pop_growth"] / 100 + G_PLUS_D)
mrw["ln_school"] = np.log(mrw["school"] / 100)
sample(mrw, "Non-oil")[["inv_gdp", "pop_growth", "school", "gdp_85"]].describe().round(1)
```

### Fig. 1: Investment and income across countries

```python
# kind: model
def investment_figure(name="Non-oil"):
    """Fig. 1: income per worker in 1985 against the investment rate, one MRW sample."""
    d = sample(mrw, name).dropna(subset=["gdp_85"])
    fit = smf.ols("ln_y85 ~ ln_s", data=d).fit()
    fig = px.scatter(d, x="inv_gdp", y="gdp_85", color="region", hover_name="country", log_x=True, log_y=True,
                     range_x=[3, 45], range_y=[250, 40000],
                     labels={"inv_gdp": "Investment share of GDP, 1960–1985 (%)",
                             "gdp_85": "GDP per working-age person, 1985", "region": "Region"},
                     title=f"{name} sample: {len(d)} countries, elasticity of income to investment "
                           f"{fit.params['ln_s']:.2f}")
    s = np.linspace(3, 45, 50)
    fig.add_trace(go.Scatter(x=s, y=np.exp(fit.params["Intercept"]) * (s / 100) ** fit.params["ln_s"],
                             mode="lines", name="Fitted line", line=dict(color="black", dash="dash")))
    fig.update_xaxes(tickvals=[3, 5, 10, 20, 40])
    fig.update_yaxes(tickvals=[300, 1000, 3000, 10000, 30000])
    fig.update_layout(legend=dict(orientation="h", y=-0.18), legend_title_text="", height=520)
    return fig

investment_figure()
```

```python
# kind: widget
interact(investment_figure, name=Dropdown(options=list(SAMPLES), value="Non-oil", description="sample",
                                          style=WIDE));
```

```python
# kind: website
# @title Website version: one button per sample
button_figure(investment_figure, "name", ["Non-oil", "Intermediate", "OECD"], start="Non-oil")
```

```python
# kind: model
# Your turn: try it here

```

## F.4 The textbook Solow model: from the steady state to a regression

```python
# kind: model
def steady_state(s_K=0.20, s_H=0.10, n=0.01, alpha=1/3, beta=1/3, g=0.02, d=0.03):
    """Equations (2) and (6): k*, h* and y* per effective worker (beta = 0 is the textbook model)."""
    dilution = n + g + d
    k = (s_K ** (1 - beta) * s_H ** beta / dilution) ** (1 / (1 - alpha - beta))
    h = (s_K ** alpha * s_H ** (1 - alpha) / dilution) ** (1 / (1 - alpha - beta))
    return k, h, k ** alpha * h ** beta
```

```python
# kind: model
def simulate(s_K, s_H, k0, h0, n=0.01, alpha=1/3, beta=1/3, years=150, g=0.02, d=0.03):
    """Equations (1) and (5), year by year: paths of k, h and y per effective worker."""
    k = np.zeros(years + 1)
    h = np.zeros(years + 1)
    k[0], h[0] = k0, h0
    for t in range(years):
        y = k[t] ** alpha * h[t] ** beta
        k[t + 1] = k[t] + s_K * y - (n + g + d) * k[t]
        h[t + 1] = h[t] + s_H * y - (n + g + d) * h[t]
    return k, h, k ** alpha * h ** beta
```

```python
# kind: model
k_star, h_star, y_star = steady_state(beta=0)
k, h, y = simulate(0.20, 0.10, k0=0.5, h0=1.0, beta=0, years=400)
print(f"textbook steady state, equation (2): y* = {y_star:.4f}; simulation after 400 years: {y[-1]:.4f}")
y_up = steady_state(s_K=0.20 * 1.01, beta=0)[2]
print(f"elasticity of y* to s_K: {math.log(y_up / y_star) / math.log(1.01):.3f} (alpha/(1-alpha) = 0.5)")
```

## F.5 Testing the textbook model

### Unrestricted regressions

```python
# kind: model
def fit_all(formula, data=mrw):
    """One OLS regression per MRW sample, in the order Non-oil, Intermediate, OECD."""
    models = []
    for name in SAMPLES:
        models.append(smf.ols(formula, data=sample(data, name)).fit())
    return models

solow = fit_all("ln_y85 ~ ln_s + ln_ngd")
reg_table(solow, list(SAMPLES))
```

### Testing the restriction

```python
# kind: model
for name, model in zip(SAMPLES, solow):
    F, p = restriction_test(model, ["ln_s", "ln_ngd"])
    print(f"{name}: F = {F:.2f}, p-value = {p:.2f}")
```

### Restricted regressions and the implied capital share

```python
# kind: model
mrw["ln_s_ngd"] = mrw["ln_s"] - mrw["ln_ngd"]
solow_r = fit_all("ln_y85 ~ ln_s_ngd")
for name, model in zip(SAMPLES, solow_r):
    alpha, beta = implied_shares(model.params["ln_s_ngd"])
    print(f"{name}: c = {model.params['ln_s_ngd']:.2f}, implied alpha = {alpha:.2f}")
reg_table(solow_r, list(SAMPLES))
```

```python
# kind: model
# Your turn: try it here

```

## F.6 The augmented Solow model: adding human capital

```python
# kind: model
k_star, h_star, y_star = steady_state()
k, h, y = simulate(0.20, 0.10, k0=0.5, h0=0.5, years=600)
print(f"augmented steady state, equation (6): k* = {k_star:.3f}, h* = {h_star:.3f}, y* = {y_star:.3f}")
print(f"simulation after 600 years:           k  = {k[-1]:.3f}, h  = {h[-1]:.3f}, y  = {y[-1]:.3f}")
print(f"h*/k* = {h_star / k_star:.3f} (s_H/s_K = {0.10 / 0.20:.3f})")
y_up = steady_state(s_K=0.20 * 1.01)[2]
print(f"elasticity of y* to s_K: {math.log(y_up / y_star) / math.log(1.01):.3f} (alpha/(1-alpha-beta) = 1)")
```

## F.7 Simulation: the steady state with human capital

### Fig. 2: How much does investment matter?

```python
# kind: model
def steady_state_figure(alpha=0.33, beta=0.33):
    """Fig. 2: steady-state income against s_K, relative to s_K = 0.20; equations (2) and (6)."""
    s_K = np.linspace(0.05, 0.40, 50)
    fig = go.Figure()
    for b, label, color in [(0, "Textbook (β = 0)", BLUE), (beta, f"Augmented (β = {beta:.2f})", TEAL)]:
        base = steady_state(s_K=0.20, alpha=alpha, beta=b)[2]
        y = steady_state(s_K=s_K, alpha=alpha, beta=b)[2] / base
        fig.add_trace(go.Scatter(x=s_K, y=y, mode="lines", name=label, line=dict(color=color, width=3)))
    elastic_text = alpha / (1 - alpha)
    elastic_aug = alpha / (1 - alpha - beta)
    fig.add_trace(go.Scatter(x=[0.20], y=[1], mode="markers", name="Baseline, s_K = 0.20",
                             marker=dict(color="black", size=10)))
    fig.update_layout(title=f"Elasticity of income to s_K: textbook {elastic_text:.2f}, "
                            f"augmented {elastic_aug:.2f}",
                      xaxis=dict(title="Investment rate in physical capital, s_K", type="log",
                                 range=[np.log10(0.045), np.log10(0.44)], tickvals=[0.05, 0.1, 0.2, 0.3, 0.4]),
                      yaxis=dict(title="Steady-state income relative to s_K = 0.20", type="log",
                                 range=[np.log10(0.01), np.log10(10)], tickvals=[0.01, 0.03, 0.1, 0.3, 1, 3, 10]),
                      legend=dict(x=0.02, y=0.98))
    return fig

steady_state_figure()
```

```python
# kind: widget
interact(steady_state_figure,
         alpha=FloatSlider(value=0.33, min=0.20, max=0.45, step=0.01, description="physical capital share α",
                           style=WIDE),
         beta=FloatSlider(value=0.33, min=0.0, max=0.40, step=0.01, description="human capital share β",
                          style=WIDE));
```

```python
# kind: website
# @title Website version: move the human capital share β
slider_figure(steady_state_figure, "beta", [0.0, 0.1, 0.2, 0.33, 0.4], start=0.33, label="human capital share β")
```

```python
# kind: model
# Your turn: try it here

```

## F.8 Testing the augmented model

### Unrestricted regressions

```python
# kind: model
augmented = fit_all("ln_y85 ~ ln_s + ln_school + ln_ngd")
names = []
for model_name in ["Textbook", "Augmented"]:
    for name in SAMPLES:
        names.append(model_name + ": " + name)
reg_table(solow + augmented, names)
```

### Testing the restriction and the implied shares

```python
# kind: model
mrw["ln_school_ngd"] = mrw["ln_school"] - mrw["ln_ngd"]
augmented_r = fit_all("ln_y85 ~ ln_s_ngd + ln_school_ngd")
for name, model, restricted in zip(SAMPLES, augmented, augmented_r):
    F, p = restriction_test(model, ["ln_s", "ln_school", "ln_ngd"])
    alpha, beta = implied_shares(restricted.params["ln_s_ngd"], restricted.params["ln_school_ngd"])
    print(f"{name}: test p-value = {p:.2f}; implied alpha = {alpha:.2f}, beta = {beta:.2f}")
reg_table(augmented_r, list(SAMPLES))
```

### Fig. 3: How much do the two models explain?

```python
# kind: model
def fit_figure(name="Non-oil"):
    """Fig. 3: actual against predicted log income, textbook and augmented models, one MRW sample."""
    d = sample(mrw, name).dropna(subset=["ln_y85", "ln_ngd", "ln_school"])
    models = [smf.ols("ln_y85 ~ ln_s + ln_ngd", data=d).fit(),
              smf.ols("ln_y85 ~ ln_s + ln_school + ln_ngd", data=d).fit()]
    titles = []
    for label, model in zip(["Textbook", "Augmented"], models):
        titles.append(f"{label} model: adjusted R² = {model.rsquared_adj:.2f}")
    fig = make_subplots(rows=1, cols=2, subplot_titles=titles, horizontal_spacing=0.1)
    for col, model in [(1, models[0]), (2, models[1])]:
        fig.add_trace(go.Scatter(x=model.fittedvalues, y=d["ln_y85"], mode="markers", text=d["country"],
                                 hovertemplate="%{text}<br>predicted %{x:.2f}<br>actual %{y:.2f}",
                                 marker=dict(color=TEAL if col == 2 else BLUE, size=8), showlegend=False),
                      row=1, col=col)
        fig.add_trace(go.Scatter(x=[5.5, 10.5], y=[5.5, 10.5], mode="lines", line=dict(color=GRAY, dash="dot"),
                                 hoverinfo="skip", showlegend=False), row=1, col=col)
    fig.update_xaxes(title="Predicted log income, 1985", range=[5.5, 10.5])
    fig.update_yaxes(title="Actual log income, 1985", range=[5.5, 10.5])
    fig.update_layout(title=f"{name} sample: {len(d)} countries; dots on the dotted line are predicted exactly")
    return fig

fit_figure()
```

```python
# kind: widget
interact(fit_figure, name=Dropdown(options=list(SAMPLES), value="Non-oil", description="sample", style=WIDE));
```

```python
# kind: website
# @title Website version: one button per sample
fig = button_figure(fit_figure, "name", ["Non-oil", "Intermediate", "OECD"], start="Non-oil")
fig.layout.updatemenus[0].y = 1.12                 # above the panel titles
fig.update_layout(margin=dict(t=160))
```

```python
# kind: model
# Your turn: try it here

```

## F.9 Simulation: the transition after a rise in investment

### Fig. 4: Moving to a new steady state

```python
# kind: model
def transition_path(rise, capital, beta, years=150):
    """Equation (5): log points of income per worker above the old path, rise in s_K or s_H in year 10."""
    k0, h0, y0 = steady_state(beta=beta)
    s_K, s_H = 0.20, 0.10
    if capital == "physical":
        s_K = s_K + rise
    else:
        s_H = s_H + rise
    k, h, y = simulate(s_K, s_H, k0, h0, beta=beta, years=years - 10)
    gap = np.concatenate([np.zeros(10), 100 * np.log(y / y0)])
    return np.arange(years + 1), gap, 100 * math.log(steady_state(s_K, s_H, beta=beta)[2] / y0)
```

```python
# kind: model
def transition_figure(rise=0.05, capital="physical", beta=0.33):
    """Fig. 4: the transition after a rise in one investment rate, textbook and augmented models."""
    fig = go.Figure()
    gains = []
    for b, label, color in [(0, "Textbook (β = 0)", BLUE), (beta, f"Augmented (β = {beta:.2f})", TEAL)]:
        t, gap, gain = transition_path(rise, capital, b)
        gains.append(gain)
        fig.add_trace(go.Scatter(x=t, y=gap, mode="lines", name=label, line=dict(color=color, width=3)))
        fig.add_trace(go.Scatter(x=[0, 150], y=[gain, gain], mode="lines", line=dict(color=color, dash="dot"),
                                 hoverinfo="skip", showlegend=False))
    rate = "s_K" if capital == "physical" else "s_H"
    fig.update_layout(title=f"{rate} up by {rise:.2f}: long-run gain {gains[0]:.0f} (textbook) "
                            f"and {gains[1]:.0f} (augmented) log points",
                      xaxis=dict(title="Years", range=[0, 150]),
                      yaxis=dict(title="Income per worker above the old path (log points)", range=[-5, 110]),
                      legend=dict(x=0.01, y=0.98))
    return fig

transition_figure()
```

```python
# kind: widget
interact(transition_figure,
         rise=FloatSlider(value=0.05, min=0.02, max=0.10, step=0.01, description="rise in the investment rate",
                          style=WIDE),
         capital=ToggleButtons(options=["physical", "human"], value="physical", description="capital"),
         beta=FloatSlider(value=0.33, min=0.0, max=0.40, step=0.01, description="human capital share β",
                          style=WIDE));
```

```python
# kind: website
# @title Website version: move the rise in the investment rate in physical capital
slider_figure(transition_figure, "rise", [0.02, 0.04, 0.05, 0.06, 0.08, 0.1], start=0.05,
              label="rise in s_K")
```

```python
# kind: model
# Your turn: try it here

```

## F.10 Convergence: the theory and its speed

```python
# kind: model
def start_below(fraction, alpha=1/3, beta=1/3, n=0.01):
    """Capital stocks that put income at a fraction of its steady state, with the steady-state ratio h/k."""
    k_star, h_star, y_star = steady_state(n=n, alpha=alpha, beta=beta)
    scale = fraction ** (1 / (alpha + beta))         # scaling both capitals by this scales y by fraction
    return k_star * scale, h_star * scale

for beta in [0, 1/3]:
    speed = (0.01 + 0.02 + 0.03) * (1 - 1/3 - beta)
    print(f"beta = {beta:.2f}: λ = {speed:.3f}; half-life by equation (9): {math.log(2) / speed:.1f} years")
    for fraction in [0.8, 0.25]:
        k0, h0 = start_below(fraction, beta=beta)
        k, h, y = simulate(0.20, 0.10, k0, h0, beta=beta, years=300)
        gap = np.log(steady_state(beta=beta)[2] / y)
        print(f"   starting at {fraction:.0%} of the steady state: {np.argmax(gap <= gap[0] / 2)} years")
```

### Fig. 5: The speed of convergence with and without human capital

```python
# kind: model
def speed_figure(alpha=0.33, beta=0.33, n=0.01):
    """Fig. 5: the log gap to the steady state after starting at 80 percent of it; equations (9) and (10)."""
    fig = go.Figure()
    title = []
    for b, label, color in [(0, "Textbook (β = 0)", BLUE), (beta, f"Augmented (β = {beta:.2f})", TEAL)]:
        k0, h0 = start_below(0.8, alpha=alpha, beta=b, n=n)
        k, h, y = simulate(0.20, 0.10, k0, h0, n=n, alpha=alpha, beta=b, years=150)
        gap = np.log(steady_state(n=n, alpha=alpha, beta=b)[2] / y)
        speed = (n + 0.05) * (1 - alpha - b)
        fig.add_trace(go.Scatter(x=np.arange(151), y=gap, mode="lines", name=label, line=dict(color=color, width=3)))
        fig.add_trace(go.Scatter(x=[math.log(2) / speed] * 2, y=[0, 0.24], mode="lines", hoverinfo="skip",
                                 line=dict(color=color, dash="dot"), showlegend=False))
        title.append(f"{100 * speed:.1f}% ({math.log(2) / speed:.0f} years)")
    fig.update_layout(title="λ and half-life: textbook " + title[0] + ", augmented " + title[1],
                      xaxis=dict(title="Years", range=[0, 150]),
                      yaxis=dict(title="Log gap to the steady state", range=[0, 0.24]),
                      legend=dict(x=0.99, xanchor="right", y=0.98))
    return fig

speed_figure()
```

```python
# kind: widget
interact(speed_figure,
         alpha=FloatSlider(value=0.33, min=0.20, max=0.45, step=0.01, description="physical capital share α",
                           style=WIDE),
         beta=FloatSlider(value=0.33, min=0.0, max=0.40, step=0.01, description="human capital share β",
                          style=WIDE),
         n=FloatSlider(value=0.01, min=0.0, max=0.03, step=0.005, description="population growth n",
                       style=WIDE, readout_format=".3f"));
```

```python
# kind: website
# @title Website version: move the human capital share β
slider_figure(speed_figure, "beta", [0.0, 0.1, 0.2, 0.33, 0.4], start=0.33, label="human capital share β")
```

```python
# kind: model
# Your turn: try it here

```

## F.11 Convergence in MRW's data

### Three growth regressions

```python
# kind: model
unconditional = fit_all("growth ~ ln_y60")
conditional = fit_all("growth ~ ln_y60 + ln_s + ln_ngd")
conditional_h = fit_all("growth ~ ln_y60 + ln_s + ln_ngd + ln_school")
names = []
for label in ["No controls", "With controls"]:
    for name in SAMPLES:
        names.append(label + ": " + name)
reg_table(unconditional + conditional_h, names)
```

### From slopes to speeds

```python
# kind: model
rows = []
for label, models in [("No controls", unconditional), ("Saving, population", conditional),
                      ("Saving, population, schooling", conditional_h)]:
    for name, model in zip(SAMPLES, models):
        b = model.params["ln_y60"]
        speed, half_life = implied_speed(b, 25)
        rows.append({"Controls": label, "Sample": name, "slope b": round(b, 3),
                     "speed λ (% a year)": round(100 * speed, 2), "half-life (years)": round(half_life)})
speeds = pd.DataFrame(rows)
speeds
```

### The restricted regression

```python
# kind: model
restricted = fit_all("growth ~ ln_y60 + ln_s_ngd + ln_school_ngd")
for name, model, free in zip(SAMPLES, restricted, conditional_h):
    F, p = restriction_test(free, ["ln_s", "ln_school", "ln_ngd"])
    b = model.params["ln_y60"]
    alpha, beta = implied_shares(model.params["ln_s_ngd"] / -b, model.params["ln_school_ngd"] / -b)
    speed, half_life = implied_speed(b, 25)
    print(f"{name}: test p-value {p:.2f}; λ = {100 * speed:.2f}% a year; alpha = {alpha:.2f}, beta = {beta:.2f}")
reg_table(restricted, list(SAMPLES))
```

### Fig. 6: Unconditional and conditional convergence

```python
# kind: model
def partial_out(d, column, controls):
    """The part of a column that the controls do not explain, plus its mean (Frisch-Waugh)."""
    if len(controls) == 0:
        return d[column]
    fit = smf.ols(column + " ~ " + " + ".join(controls), data=d).fit()
    return fit.resid + d[column].mean()

PANELS = [("A: no controls", []), ("B: saving, population", ["ln_s", "ln_ngd"]),
          ("C: and schooling", ["ln_s", "ln_ngd", "ln_school"])]
d = sample(mrw, "Intermediate").dropna(subset=["growth", "ln_ngd", "ln_school"])
x = partial_out(d, "ln_y60", PANELS[2][1])
y = partial_out(d, "growth", PANELS[2][1])
print(f"slope of panel C: {np.polyfit(x, y, 1)[0]:.4f}; "
      f"coefficient in the regression: {conditional_h[1].params['ln_y60']:.4f}")
```

```python
# kind: model
def convergence_figure(name="Intermediate"):
    """Fig. 6: growth against initial income, without and with controls, one MRW sample."""
    d = sample(mrw, name).dropna(subset=["growth", "ln_ngd", "ln_school"])
    panels, titles = [], []
    for label, controls in PANELS:
        x = partial_out(d, "ln_y60", controls)
        y = partial_out(d, "growth", controls)
        slope, intercept = np.polyfit(x, y, 1)
        panels.append((x, y, slope, intercept))
        titles.append(f"{label}<br>slope {round(slope, 2) + 0.0:.2f}")     # + 0.0 avoids printing -0.00
    fig = make_subplots(rows=1, cols=3, shared_yaxes=True, horizontal_spacing=0.04, subplot_titles=titles)
    for col, (x, y, slope, intercept) in enumerate(panels, start=1):
        fig.add_trace(go.Scatter(x=x, y=y, mode="markers", text=d["country"], hovertemplate="%{text}",
                                 marker=dict(color=[BLUE, TEAL, GREEN][col - 1], size=7), showlegend=False),
                      row=1, col=col)
        fig.add_trace(go.Scatter(x=[5.5, 10.5], y=[intercept + slope * 5.5, intercept + slope * 10.5], mode="lines",
                                 line=dict(color="black", dash="dash"), hoverinfo="skip", showlegend=False),
                      row=1, col=col)
    fig.update_xaxes(range=[5.5, 10.5], title="Log income, 1960")
    fig.update_yaxes(range=[-0.9, 1.9])
    fig.update_yaxes(title="Log growth, 1960–1985", col=1)
    fig.update_layout(title=f"{name} sample: poor countries catch up only once the controls are in",
                      margin=dict(t=120))
    return fig

convergence_figure()
```

```python
# kind: widget
interact(convergence_figure, name=Dropdown(options=list(SAMPLES), value="Intermediate", description="sample",
                                           style=WIDE));
```

```python
# kind: website
# @title Website version: one button per sample
fig = button_figure(convergence_figure, "name", ["Non-oil", "Intermediate", "OECD"], start="Intermediate")
fig.layout.updatemenus[0].y = 1.2                  # above the two-line panel titles
fig.update_layout(margin=dict(t=180))
```

```python
# kind: model
# Your turn: try it here

```

## F.12 Simulation: catch-up between two countries

### Fig. 7: Conditional and unconditional convergence in the model

```python
# kind: model
def catch_up_figure(rates=1.0, start=0.1):
    """Fig. 7: income per worker of a rich and a poor country; equations (5) and (6)."""
    t = np.arange(101)
    k_rich, h_rich, y_rich = steady_state()
    scale = start ** (1 / (2 / 3))                    # alpha + beta = 2/3
    k, h, y = simulate(0.20 * rates, 0.10 * rates, k_rich * scale, h_rich * scale, years=100)
    poor = y / y_rich * np.exp(0.02 * t)              # technology grows at g = 0.02 in both countries
    rich = np.exp(0.02 * t)
    path = steady_state(0.20 * rates, 0.10 * rates)[2] / y_rich * np.exp(0.02 * t)
    g_poor = 100 * math.log(poor[25] / poor[0]) / 25
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=t, y=rich, mode="lines", name="Rich country", line=dict(color=BLUE, width=3)))
    fig.add_trace(go.Scatter(x=t, y=poor, mode="lines", name="Poor country", line=dict(color=RUST, width=3)))
    fig.add_trace(go.Scatter(x=t, y=path, mode="lines", name="Poor country's own balanced growth path",
                             line=dict(color=RUST, dash="dot")))
    fig.update_layout(title=f"Growth in the first 25 years: poor {g_poor:.1f}%, rich 2.0% a year",
                      xaxis=dict(title="Years", range=[0, 100]),
                      yaxis=dict(title="Income per worker (rich country in year 0 = 1)", type="log",
                                 range=[np.log10(0.02), np.log10(10)], tickvals=[0.03, 0.1, 0.3, 1, 3, 10]),
                      legend=dict(x=0.99, xanchor="right", y=0.02, yanchor="bottom"))
    return fig

catch_up_figure()
```

```python
# kind: widget
interact(catch_up_figure,
         rates=FloatSlider(value=1.0, min=0.2, max=1.0, step=0.1, description="poor's investment rates / rich's",
                           style=WIDE),
         start=FloatSlider(value=0.1, min=0.05, max=0.5, step=0.05, description="poor's starting income / rich's",
                           style=WIDE));
```

```python
# kind: website
# @title Website version: move the poor country's investment rates
slider_figure(catch_up_figure, "rates", [0.2, 0.3, 0.4, 0.5, 0.7, 1.0], start=1.0,
              label="poor's investment rates / rich's")
```

```python
# kind: model
# Your turn: try it here

```

## F.13 Do MRW's results hold today?

### The data

```python
# kind: model
pwt = pd.read_csv(DATA_URL + "pwt_mrw.csv")
pwt["full"] = ((pwt["oil"] == 0) & (pwt["small"] == 0)).astype(int)
pwt["ln_y"] = np.log(pwt["gdppc_end"])
pwt["ln_y0"] = np.log(pwt["gdppc_start"])
pwt["growth"] = pwt["ln_y"] - pwt["ln_y0"]
pwt["ln_s"] = np.log(pwt["s_k"] / 100)
pwt["ln_ngd"] = np.log(pwt["n"] / 100 + G_PLUS_D)
pwt["ln_school"] = np.log(pwt["school"] / 100)
pwt["ln_hc"] = np.log(pwt["hc_end"])
pwt["ln_s_ngd"] = pwt["ln_s"] - pwt["ln_ngd"]
pwt["ln_school_ngd"] = pwt["ln_school"] - pwt["ln_ngd"]
pwt.groupby("window")[["full", "mrw_non_oil", "mrw_intermediate", "mrw_oecd"]].sum()
```

### Look at your data first

```python
# kind: model
pwt.sort_values("growth")[["country", "window", "gdppc_start", "gdppc_end", "growth"]].head(3)
```

```python
# kind: model
pwt = pwt[~((pwt["iso3"] == "VEN") & (pwt["window"] == "1990-2023"))]
pwt.sort_values("s_k", ascending=False)[["country", "window", "s_k", "small", "oil"]].head(4)
```

```python
# kind: model
pwt[pwt["school"].notna()].groupby("window")[["full", "mrw_non_oil", "mrw_intermediate", "mrw_oecd"]].sum()
```

### Fig. 8: MRW's data and today's data, for the same countries

```python
# kind: model
both = mrw.merge(pwt[pwt["window"] == "1960-1985"], on="iso3", suffixes=("", "_pwt")).dropna(subset=["gdp_85"])
investment = pd.DataFrame({"country": both["country"], "MRW (1992)": both["inv_gdp"],
                           "PWT 11.0": both["s_k"], "variable": "Investment share of GDP (%)"})
income = pd.DataFrame({"country": both["country"], "MRW (1992)": both["gdp_85"],
                       "PWT 11.0": both["gdppc_end"], "variable": "Income in 1985 (dollars)"})
compare = pd.concat([investment, income])
r_inv = np.corrcoef(np.log(investment["MRW (1992)"]), np.log(investment["PWT 11.0"]))[0, 1]
r_inc = np.corrcoef(np.log(income["MRW (1992)"]), np.log(income["PWT 11.0"]))[0, 1]
fig = px.scatter(compare, x="MRW (1992)", y="PWT 11.0", facet_col="variable", hover_name="country",
                 log_x=True, log_y=True, color_discrete_sequence=[BLUE], facet_col_spacing=0.1,
                 title=f"{len(both)} countries; correlation of the logs: investment {r_inv:.2f}, "
                       f"income {r_inc:.2f}")
fig.update_xaxes(matches=None)
fig.update_yaxes(matches=None, showticklabels=True)
fig.update_xaxes(tickvals=[3, 5, 10, 20, 40], col=1)
fig.update_yaxes(tickvals=[3, 5, 10, 20, 40], col=1)
fig.update_xaxes(tickvals=[300, 1000, 3000, 10000, 30000], col=2)
fig.update_yaxes(tickvals=[300, 1000, 3000, 10000, 30000], col=2)
for panel_title in fig.layout.annotations:
    panel_title.text = panel_title.text.split("=")[-1]     # "variable=Income ..." -> "Income ..."
fig
```

### The regressions again

```python
# kind: model
HUMAN = {"ln_school": "School enrollment, eq. (7)", "ln_hc": "PWT hc index, eq. (8)"}
PWT_SAMPLES = {"MRW non-oil": "mrw_non_oil", "MRW intermediate": "mrw_intermediate", "MRW OECD": "mrw_oecd",
               "Full sample": "full"}
LABELS["ln_y0"] = "ln(initial income)"

def pwt_estimates(window, name, human):
    """Implied alpha, beta and λ in PWT 11.0, for one window, sample and measure of human capital."""
    d = pwt[(pwt["window"] == window) & (pwt[PWT_SAMPLES[name]] == 1)].dropna(subset=[human])
    row = {"window": window, "sample": name, "human capital": HUMAN[human], "N": len(d)}
    if len(d) < 15:
        return row
    terms = "ln_s_ngd + ln_school_ngd" if human == "ln_school" else "ln_s_ngd + ln_hc"
    textbook = smf.ols("ln_y ~ ln_s_ngd", data=d).fit()
    levels = smf.ols("ln_y ~ " + terms, data=d).fit()
    growth = smf.ols("growth ~ ln_y0 + " + terms, data=d).fit()
    c_K, c_H = levels.params[terms.split(" + ")[0]], levels.params[terms.split(" + ")[1]]
    if human == "ln_school":
        alpha, beta = implied_shares(c_K, c_H)
    else:
        alpha = c_K / (1 + c_K)                       # equation (8): c_K = alpha/(1-alpha), c_H = beta/(1-alpha)
        beta = c_H * (1 - alpha)
    row.update({"alpha, textbook": implied_shares(textbook.params["ln_s_ngd"])[0],
                "alpha": alpha, "beta": beta, "R², textbook": textbook.rsquared_adj,
                "R², augmented": levels.rsquared_adj,
                "speed (%)": 100 * implied_speed(growth.params["ln_y0"], int(window[-4:]) - int(window[:4]))[0]})
    return row
```

```python
# kind: model
rows = []
for window in ["1960-1985", "1990-2023"]:
    for name in PWT_SAMPLES:
        for human in HUMAN:
            rows.append(pwt_estimates(window, name, human))
estimates = pd.DataFrame(rows)
estimates.round(2)
```

### Fig. 9: MRW's estimates, then and now

```python
# kind: model
PARAMETERS = {"alpha": ("Implied α", [0, 1.2]), "beta": ("Implied β", [0, 2.2]),
              "speed (%)": ("Implied speed of convergence λ, % a year", [0, 4]),
              "R², augmented": ("Adjusted R², augmented model", [-0.1, 1])}
# Our replication of MRW's non-oil estimates (Sections F.8 and F.11) as the benchmark
mrw_alpha, mrw_beta = implied_shares(augmented_r[0].params["ln_s_ngd"], augmented_r[0].params["ln_school_ngd"])
MRW_BENCHMARK = {"alpha": round(mrw_alpha, 2), "beta": round(mrw_beta, 2),
                 "speed (%)": round(100 * implied_speed(restricted[0].params["ln_y60"], 25)[0], 2),
                 "R², augmented": round(augmented_r[0].rsquared_adj, 2)}

def estimates_figure(parameter="alpha"):
    """Fig. 9: one implied parameter by sample, window and measure of human capital."""
    label, y_range = PARAMETERS[parameter]
    fig = px.bar(estimates, x="sample", y=parameter, color="human capital", barmode="group", facet_col="window",
                 color_discrete_sequence=[TEAL, RUST], range_y=y_range,
                 labels={parameter: label, "sample": "", "human capital": "Human capital"},
                 title=f"{label}: MRW's non-oil estimate is {MRW_BENCHMARK[parameter]}")
    fig.add_hline(y=MRW_BENCHMARK[parameter], line=dict(color="black", dash="dot"))
    short = []
    for name in PWT_SAMPLES:
        short.append(name.replace(" ", "<br>"))      # two-line labels fit under the bars
    fig.update_xaxes(tickangle=0, tickvals=list(PWT_SAMPLES), ticktext=short)
    for panel_title in fig.layout.annotations:
        panel_title.text = panel_title.text.split("=")[-1]
    fig.update_layout(legend=dict(orientation="h", y=-0.2))
    return fig

estimates_figure()
```

```python
# kind: widget
interact(estimates_figure, parameter=Dropdown(options=list(PARAMETERS), value="alpha", description="parameter",
                                              style=WIDE));
```

```python
# kind: website
# @title Website version: one button per parameter
fig = button_figure(estimates_figure, "parameter", ["alpha", "beta", "speed (%)", "R², augmented"], start="alpha")
fig.layout.updatemenus[0].y = 1.1                  # above the panel titles
fig.update_layout(margin=dict(t=160))
```

```python
# kind: model
# Your turn: try it here

```

## F.14 Go further

### Common errors and how to fix them

## Concluding remarks

### References
