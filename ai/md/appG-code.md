# Code: G. Growth and Institutions

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/appG-growth-and-institutions.html

## Learning goals

### A map of the appendix

## Why institutions?

## Setup

```python
# kind: model
# Install the two regression libraries of this appendix (Colab does not have them)
%pip install -q --disable-pip-version-check pyfixest linearmodels
```

```python
# kind: model
# Libraries used in this appendix
import numpy as np                        # numbers and arrays
import pandas as pd                       # data tables
import plotly.express as px               # quick charts from data tables
import plotly.graph_objects as go         # charts built piece by piece
import plotly.io as pio
import pyfixest as pf                     # regressions as formulas, including IV
from linearmodels.iv import IV2SLS        # IV regressions with tests of the instrument
from ipywidgets import interact, FloatSlider, Dropdown, ToggleButtons

# One light blue/green look for every chart
BLUE, TEAL, GREEN, GRAY, RUST = "#16528c", "#008070", "#7fb23a", "#8a96a3", "#c4651a"
pio.templates.default = "plotly_white"
# the same size in Colab and on the website
pio.templates["plotly_white"].layout.update(width=860, height=480)
px.defaults.color_discrete_sequence = [BLUE, TEAL, GREEN, RUST, "#8e5ea2", "#5aa0d8"]
WIDE = {"description_width": "initial"}   # show the full widget labels

# Colab only: let Plotly charts appear inside the interactive widgets
try:
    import google.colab
    google.colab.output.enable_custom_widget_manager()
except ImportError:
    pass                                  # not running in Colab: nothing to do

# The data file of this appendix lives in the book's GitHub repository
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/appG/"
```

```python
# kind: helper
# @title Helper for the website versions (run this cell; you do not need to read it)
def button_figure(make_figure, name, values, start):
    """Precompute make_figure(name=value) for each value; one button per value.

    The website cannot run Python, so each interactive figure also gets this
    precomputed version.
    """
    figures = [make_figure(**{name: v}) for v in values]
    first = values.index(start)
    fig = go.Figure(layout=figures[first].layout)
    owner = []  # which precomputed figure each trace comes from
    for i, f in enumerate(figures):
        for trace in f.data:
            trace.visible = i == first
            fig.add_trace(trace)
            owner.append(i)
    buttons = []
    for i, f in enumerate(figures):
        layout = {
            "title": f.layout.title.to_plotly_json(),
            "yaxis": f.layout.yaxis.to_plotly_json(),
            "annotations": [a.to_plotly_json() for a in f.layout.annotations],
            "shapes": [s.to_plotly_json() for s in f.layout.shapes],
        }
        visible = [o == i for o in owner]
        buttons.append(
            dict(
                label=str(values[i]),
                method="update",
                args=[{"visible": visible}, layout],
            )
        )
    fig.update_layout(
        updatemenus=[
            dict(
                type="buttons",
                direction="right",
                buttons=buttons,
                active=first,
                x=0,
                y=1.02,
                xanchor="left",
                yanchor="bottom",
            )
        ],
        margin=dict(t=130),
    )
    return fig
```

### Tools for regressions

```python
# kind: model
def ols_fit(formula, data):
    """OLS with robust (HC1) standard errors; rows with a missing value are dropped."""
    return pf.feols(formula, data=data, vcov="HC1")


def coef_table(models, names, term="avexpr"):
    """One row per regression: the coefficient on term, its standard error and N."""
    rows = []
    for model, name in zip(models, names):
        rows.append(
            {
                "regression": name,
                "coefficient": model.coef()[term],
                "std. error": model.se()[term],
                "countries": len(model.resid()),
            }
        )
    return pd.DataFrame(rows).set_index("regression").round(3)
```

```python
# kind: model
def iv_fit(data, controls=()):
    """2SLS of logpgp95 on avexpr, instrumented by logem4 (linearmodels)."""
    controls = list(controls)
    d = data.dropna(subset=["logpgp95", "avexpr", "logem4"] + controls)
    exog = d[controls].assign(const=1.0)  # the controls and a constant
    return IV2SLS(d["logpgp95"], exog, d[["avexpr"]], d[["logem4"]]).fit(
        cov_type="robust"
    )


def add_line(fig, x, y, name="OLS line"):
    """Add a dashed black line through the points (x, y) to a figure."""
    fig.add_trace(
        go.Scatter(x=x, y=y, mode="lines", name=name, line=dict(color="black", dash="dash"))
    )


def first_stage_F(result):
    """The robust F statistic of the first stage: how strongly Z moves institutions."""
    return float(result.first_stage.diagnostics.loc["avexpr", "f.stat"])
```

## Model overview

### Institutions in the growth model

### Why a simple regression can mislead

### An instrument

### The model in code

```python
# kind: model
PHI, PSI = 0.5, 0.5  # effects of institutions on ln A and on ln s


def total_effect(phi, psi):
    """Equation (2): the long-run effect of institutions on log income per worker."""
    return 1.5 * phi + 0.5 * psi


BETA = total_effect(PHI, PSI)
print(f"beta = {BETA:.2f}: one more point multiplies income by {np.exp(BETA):.2f}")
print(f"two islands 2 points apart: one is {np.exp(2 * BETA):.1f} times as rich")
```

```python
# kind: model
def simulate_islands(n, beta=1.0, confound=0.5, noise=1.0, strength=0.6, seed=0):
    """An archipelago of n islands that follows equations (1) and (5): a data table."""
    rng = np.random.default_rng(seed)
    fever = rng.normal(size=n)  # the instrument Z
    other = rng.normal(size=n)  # an omitted factor, part of u
    R = 5 - strength * fever + confound * other + rng.normal(scale=0.8, size=n)
    ln_y = 2 + beta * R + 0.5 * other + rng.normal(scale=0.5, size=n)  # equation (1)
    R_obs = R + rng.normal(scale=noise, size=n)  # the measured index
    return pd.DataFrame({"fever": fever, "R": R, "R_obs": R_obs, "ln_y": ln_y})


def ols_slope(y, x):
    """The OLS slope Cov(y, x) / Var(x), as in equation (3)."""
    return np.cov(x, y)[0, 1] / np.var(x, ddof=1)


def iv_slope(y, x, z):
    """Equation (7): the IV slope Cov(y, z) / Cov(x, z)."""
    return np.cov(z, y)[0, 1] / np.cov(z, x)[0, 1]


def ols_limit(beta=1.0, confound=0.5, noise=1.0, strength=0.6):
    """Where OLS ends up in a huge archipelago: equations (3) and (4).

    The numbers are those of simulate_islands.
    """
    var_R = strength**2 + confound**2 + 0.8**2  # variance of the true institutions
    return (beta * var_R + 0.5 * confound) / (var_R + noise**2)
```

```python
# kind: model
big = simulate_islands(200_000)
pi_hat = ols_slope(big["R_obs"], big["fever"])  # first stage, equation (5)
rho_hat = ols_slope(big["ln_y"], big["fever"])  # reduced form
print(
    f"OLS slope {ols_slope(big['ln_y'], big['R_obs']):.3f}   "
    f"formula {ols_limit():.3f}   true beta {BETA}"
)
print(f"IV slope  {iv_slope(big['ln_y'], big['R_obs'], big['fever']):.3f}")
print(f"ratio rho/pi = {rho_hat:.3f} / {pi_hat:.3f} = {rho_hat / pi_hat:.3f}   (eq. 7)")

# Two-stage least squares by hand: regress ln_y on the fitted values of the first stage
R_hat = big["R_obs"].mean() + pi_hat * (big["fever"] - big["fever"].mean())
print(f"second stage slope {ols_slope(big['ln_y'], R_hat):.3f}   (the same number)")
```

## Simulation: when OLS fails and IV works

### Fig. 1: OLS and IV estimates in 1,000 simulated archipelagos

```python
# kind: model
def sampling_estimates(confound=0.5, noise=1.0, strength=0.6, reps=1000, n=64):
    """OLS and IV estimates from reps archipelagos of n islands (true effect: BETA)."""
    ols_est, iv_est = [], []
    for r in range(reps):
        d = simulate_islands(n, BETA, confound, noise, strength, seed=r)
        ols_est.append(ols_slope(d["ln_y"], d["R_obs"]))
        iv_est.append(iv_slope(d["ln_y"], d["R_obs"], d["fever"]))
    return np.array(ols_est), np.array(iv_est)
```

```python
# kind: model
def simulation_figure(confound=0.5, noise=1.0, strength=0.6):
    """Fig. 1: histograms of the OLS and IV estimates from 1,000 archipelagos."""
    ols_est, iv_est = sampling_estimates(confound, noise, strength)
    off = np.mean((iv_est < -1) | (iv_est > 3)) * 100  # IV estimates outside the chart
    bins = dict(start=-1, end=3, size=0.05)  # bars 0.05 wide
    fig = go.Figure()
    fig.add_trace(
        go.Histogram(x=ols_est, xbins=bins, name="OLS", marker_color=RUST, opacity=0.6)
    )
    fig.add_trace(
        go.Histogram(
            x=iv_est, xbins=bins, name="IV (2SLS)", marker_color=BLUE, opacity=0.6
        )
    )
    fig.add_vline(
        x=BETA,
        line=dict(color="black", dash="dash"),
        annotation_text="true effect",
        annotation_position="top right",
    )
    title = f"OLS centers on {np.median(ols_est):.2f}, IV on {np.median(iv_est):.2f}"
    if off >= 1:
        title += f" ({off:.0f}% of the IV estimates are off the chart)"
    fig.update_layout(
        title=title,
        barmode="overlay",
        legend=dict(orientation="h", y=-0.2),
        xaxis=dict(
            title="Estimated effect of institutions on log income",
            range=[-1, 3],
            tickvals=[-0.5, 0, 0.5, 1, 1.5, 2, 2.5, 3],
        ),
        yaxis=dict(title="Number of archipelagos", range=[0, 450]),
    )
    return fig


simulation_figure()
```

```python
# kind: widget
interact(
    simulation_figure,
    confound=FloatSlider(
        min=-1, max=1, step=0.25, value=0.5, description="omitted factor", style=WIDE
    ),
    noise=FloatSlider(
        min=0,
        max=1.5,
        step=0.25,
        value=1.0,
        description="measurement error",
        style=WIDE,
    ),
    strength=FloatSlider(
        min=0.1,
        max=1,
        step=0.05,
        value=0.6,
        description="instrument strength",
        style=WIDE,
    ),
);
```

```python
# kind: website
# @title Website version: one button per scenario
SCENARIOS = {
    "Omitted factor only": dict(confound=0.5, noise=0.0, strength=0.6),
    "Measurement error only": dict(confound=0.0, noise=1.0, strength=0.6),
    "Both (baseline)": dict(confound=0.5, noise=1.0, strength=0.6),
    "Weak instrument": dict(confound=0.5, noise=1.0, strength=0.15),
}


def scenario_figure(scenario="Both (baseline)"):
    """Fig. 1 for one of the four scenarios."""
    return simulation_figure(**SCENARIOS[scenario])


button_figure(scenario_figure, "scenario", list(SCENARIOS), start="Both (baseline)")
```

```python
# kind: model
# Your turn: try it here
```

## The data of Acemoglu, Johnson and Robinson

```python
# kind: model
ajr = pd.read_csv(DATA_URL + "ajr2001.csv")
ajr["region"] = ajr["continent"].replace({"Other": "Australia, Malta, NZ"})
base = ajr[ajr["base"] == 1]  # the 64 former colonies
print(len(ajr), "countries;", len(base), "former colonies in the base sample")
ajr.head()
```

```python
# kind: model
VARS = ["logpgp95", "avexpr", "logem4"]
print("All countries")
print(ajr[VARS].describe().T[["count", "mean", "std", "min", "max"]].round(2))
print("\nBase sample: 64 former colonies")
print(
    base[VARS + ["extmort4"]]
    .describe()
    .T[["count", "mean", "std", "min", "max"]]
    .round(2)
)
```

### Fig. 2: Institutions and income across countries

```python
# kind: model
SAMPLES = ["All countries", "Base sample"]


def income_figure(sample="All countries"):
    """Fig. 2: GDP per person in 1995 against institutions, with the OLS line."""
    d = ajr.dropna(subset=["logpgp95", "avexpr"])
    if sample == "Base sample":
        d = d[d["base"] == 1]
    fit = ols_fit("logpgp95 ~ avexpr", d)
    a, b = fit.coef()["Intercept"], fit.coef()["avexpr"]
    d = d.assign(
        gdp=np.exp(d["logpgp95"]),
        group=np.where(d["base"] == 1, "Former colony (base sample)", "Other country"),
    )
    fig = px.scatter(
        d,
        x="avexpr",
        y="gdp",
        color="group",
        hover_name="country",
        log_y=True,
        color_discrete_map={"Former colony (base sample)": BLUE, "Other country": GRAY},
        range_x=[1, 10.5],
        range_y=[300, 50000],
        labels={
            "avexpr": "Protection against expropriation, 1985–1995 (0 to 10)",
            "gdp": "GDP per person, 1995 (PPP dollars)",
            "group": "",
        },
        title=f"{len(d)} countries: one more point goes with {b:.2f} more log income",
    )
    x = np.linspace(1.5, 10, 50)
    add_line(fig, x, np.exp(a + b * x))
    fig.update_yaxes(tickvals=[500, 1000, 2000, 5000, 10000, 20000, 50000])
    fig.update_layout(legend=dict(orientation="h", y=-0.2), height=520)
    return fig


income_figure()
```

```python
# kind: widget
interact(
    income_figure,
    sample=Dropdown(
        options=SAMPLES, value="All countries", description="sample", style=WIDE
    ),
);
```

```python
# kind: website
# @title Website version: one button per sample
button_figure(income_figure, "sample", SAMPLES, start="All countries")
```

```python
# kind: model
# Your turn: try it here
```

## The naive OLS benchmark

```python
# kind: model
ols_models = [
    ols_fit("logpgp95 ~ avexpr", ajr),
    ols_fit("logpgp95 ~ avexpr", base),
    ols_fit("logpgp95 ~ avexpr + lat_abst", ajr),
    ols_fit("logpgp95 ~ avexpr + lat_abst + africa + asia + other", ajr),
]
coef_table(
    ols_models,
    ["All countries", "Base sample", "+ latitude", "+ latitude and continents"],
)
```

## The instrument: settler mortality

### Fig. 3: The first stage: settler mortality and institutions

```python
# kind: model
NEO_EUROPES = ["USA", "CAN", "AUS", "NZL"]
SUBSAMPLES = [
    "All 64",
    "Without the neo-Europes",
    "Without Africa",
    "Without the Americas",
    "Without Asia",
]
COLORS = {"Africa": BLUE, "Americas": TEAL, "Asia": GREEN, "Australia, Malta, NZ": RUST}
MORTALITY_TICKS = [5, 10, 20, 50, 100, 200, 500, 1000, 3000]
# countries labeled on the charts (the others show their name when you hover over them)
LABELED = ["AUS", "NZL", "USA", "SGP", "HKG", "MLT", "CHL", "IND", "PAK", "ETH", "TZA",
           "GAB", "GMB", "NGA", "MLI", "SLE", "NER", "ZAR", "HTI", "BGD", "ZAF"]


def subsample(name):
    """The rows of the base sample that one menu choice keeps."""
    if name == "Without the neo-Europes":
        return base[~base["code"].isin(NEO_EUROPES)]
    if name.startswith("Without"):
        continent = name.replace("Without the ", "").replace("Without ", "")
        return base[base["continent"] != continent]
    return base


def sample_name(name, d):
    """The menu choice with its number of countries, for the chart titles."""
    return "64 former colonies" if name == "All 64" else f"{name} ({len(d)})"
```

```python
# kind: model
def add_highlight(fig, d, y, highlight):
    """Mark the country named highlight with an arrow (nothing if it is not in d)."""
    if highlight not in list(d["country"]):
        return
    row = d[d["country"] == highlight].iloc[0]
    fig.add_annotation(
        x=np.log10(row["extmort4"]),
        y=row[y],
        text=highlight,
        showarrow=True,
        arrowhead=2,
        ax=40,
        ay=-40,
        font=dict(color=RUST, size=13),
    )
```

```python
# kind: model
def mortality_scatter(d, y, y_label, title, highlight):
    """A scatter of y against settler mortality (ratio scale), with the OLS line.

    Colored by region; the countries in LABELED show their codes.
    """
    fit = ols_fit(f"{y} ~ logem4", d)
    d = d.assign(label=np.where(d["code"].isin(LABELED), d["iso3"], ""))
    fig = px.scatter(
        d,
        x="extmort4",
        y=y,
        color="region",
        text="label",
        hover_name="country",
        log_x=True,
        hover_data={"label": False},
        color_discrete_map=COLORS,
        range_x=[4, 4000],
        labels={
            "extmort4": "Settler mortality (deaths per 1,000 a year, ratio scale)",
            y: y_label,
            "region": "",
        },
        title=title,
    )
    fig.update_traces(textposition="top center", textfont_size=9, marker_size=8)
    m = np.linspace(np.log(6), np.log(3500), 50)
    add_line(fig, np.exp(m), fit.coef()["Intercept"] + fit.coef()["logem4"] * m)
    add_highlight(fig, d, y, highlight)
    fig.update_xaxes(tickvals=MORTALITY_TICKS)
    fig.update_layout(legend=dict(orientation="h", y=-0.2), height=540)
    return fig
```

```python
# kind: model
def first_stage_figure(sample="All 64", highlight="(none)"):
    """Fig. 3: protection against expropriation against settler mortality."""
    d = subsample(sample)
    res = iv_fit(d)
    slope = res.first_stage.individual["avexpr"].params["logem4"]
    title = (
        f"{sample_name(sample, d)}: slope {slope:.2f}, F = {first_stage_F(res):.1f}, "
        f"IV estimate {res.params['avexpr']:.2f}"
    )
    fig = mortality_scatter(
        d, "avexpr", "Protection against expropriation, 1985–1995", title, highlight
    )
    fig.update_yaxes(range=[3, 10.5])
    return fig


first_stage_figure()
```

```python
# kind: widget
interact(
    first_stage_figure,
    sample=Dropdown(
        options=SUBSAMPLES, value="All 64", description="countries", style=WIDE
    ),
    highlight=Dropdown(
        options=["(none)"] + sorted(base["country"]),
        value="(none)",
        description="highlight",
        style=WIDE,
    ),
);
```

```python
# kind: website
# @title Website version: one button per group of countries
button_figure(first_stage_figure, "sample", SUBSAMPLES, start="All 64")
```

```python
# kind: model
# Your turn: try it here
```

### Fig. 4: The reduced form: settler mortality and income

```python
# kind: model
def reduced_form_figure(sample="All 64", highlight="(none)"):
    """Fig. 4: log GDP per person in 1995 against settler mortality, one subsample."""
    d = subsample(sample)
    rho = ols_fit("logpgp95 ~ logem4", d).coef()["logem4"]
    pi = ols_fit("avexpr ~ logem4", d).coef()["logem4"]
    title = (
        f"{sample_name(sample, d)}: slope {rho:.2f}; "
        f"divided by the first stage {pi:.2f} gives {rho / pi:.2f}"
    )
    fig = mortality_scatter(d, "logpgp95", "Log GDP per person, 1995", title, highlight)
    fig.update_yaxes(range=[6, 10.6])
    return fig


reduced_form_figure()
```

```python
# kind: widget
interact(
    reduced_form_figure,
    sample=Dropdown(
        options=SUBSAMPLES, value="All 64", description="countries", style=WIDE
    ),
    highlight=Dropdown(
        options=["(none)"] + sorted(base["country"]),
        value="(none)",
        description="highlight",
        style=WIDE,
    ),
);
```

```python
# kind: website
# @title Website version: one button per group of countries
button_figure(reduced_form_figure, "sample", SUBSAMPLES, start="All 64")
```

```python
# kind: model
# Your turn: try it here
```

## The 2SLS estimate

### Two stages by hand

```python
# kind: model
stage1 = ols_fit("avexpr ~ logem4", base)
by_hand = base.assign(
    avexpr_hat=stage1.predict()
)  # the part of institutions the instrument predicts
stage2 = ols_fit("logpgp95 ~ avexpr_hat", by_hand)
print(
    f"first stage:  avexpr = {stage1.coef()['Intercept']:.3f} "
    f"+ ({stage1.coef()['logem4']:.3f}) x logem4"
)
print(
    f"second stage: logpgp95 = {stage2.coef()['Intercept']:.3f} "
    f"+ {stage2.coef()['avexpr_hat']:.3f} x avexpr_hat"
    f"   (standard error {stage2.se()['avexpr_hat']:.3f})"
)
```

### With pyfixest and linearmodels

```python
# kind: model
iv_pf = pf.feols("logpgp95 ~ 1 | avexpr ~ logem4", data=base, vcov="HC1")
iv_pf.tidy().round(3)
```

```python
# kind: model
iv_lm = iv_fit(base)
ci = iv_lm.conf_int().loc["avexpr"]
print(
    f"pyfixest:     beta = {iv_pf.coef()['avexpr']:.4f}   "
    f"(standard error {iv_pf.se()['avexpr']:.4f})"
)
print(
    f"linearmodels: beta = {iv_lm.params['avexpr']:.4f}   "
    f"(standard error {iv_lm.std_errors['avexpr']:.4f})"
)
print(f"95% confidence interval (linearmodels): {ci['lower']:.2f} to {ci['upper']:.2f}")
print(f"OLS on the same 64 countries: {ols_models[1].coef()['avexpr']:.3f}")
```

### Is the instrument strong enough?

```python
# kind: model
print(f"first-stage F (robust, linearmodels):          {first_stage_F(iv_lm):.2f}")
r2 = iv_lm.first_stage.diagnostics.loc["avexpr", "rsquared"]
print(f"first-stage R-squared:                          {r2:.2f}")
iv_pf.IV_Diag()  # pyfixest computes its IV tests and stores them in the model
print(f"effective F (Olea and Pflueger 2013, pyfixest): {iv_pf._eff_F:.2f}")
```

### Is IV needed? The Wu–Hausman test

```python
# kind: model
wh = iv_lm.wu_hausman()
print(f"Wu-Hausman test: statistic {wh.stat:.2f}, p-value {wh.pval:.6f}")
```

```python
# kind: model
# Your turn: try it here
```

## OLS against IV: what the gap means

### Fig. 5: OLS and IV estimates with and without controls

```python
# kind: model
CONTROLS = {
    "None": [],
    "Latitude": ["lat_abst"],
    "Continents": ["africa", "asia", "other"],
    "Latitude and continents": ["lat_abst", "africa", "asia", "other"],
}


def estimates_table():
    """OLS and IV estimates with 95% intervals, for each set of controls."""
    rows = []
    for name, controls in CONTROLS.items():
        ols_m = ols_fit(" + ".join(["logpgp95 ~ avexpr"] + controls), base)
        iv_m = iv_fit(base, controls)
        rows.append(
            {
                "controls": name,
                "OLS": ols_m.coef()["avexpr"],
                "OLS low": ols_m.confint().loc["avexpr", "2.5%"],
                "OLS high": ols_m.confint().loc["avexpr", "97.5%"],
                "IV": iv_m.params["avexpr"],
                "IV low": iv_m.conf_int().loc["avexpr", "lower"],
                "IV high": iv_m.conf_int().loc["avexpr", "upper"],
                "first-stage F": first_stage_F(iv_m),
            }
        )
    return pd.DataFrame(rows).set_index("controls")


estimates = estimates_table()
estimates.round(2)
```

```python
# kind: model
def estimates_trace(e, method, color, controls):
    """The estimates of one method (OLS or IV) with their 95% intervals."""
    opacity = []  # the chosen row in full color, the others faded
    for c in e["controls"]:
        opacity.append(1.0 if c == controls else 0.25)
    return go.Scatter(
        x=e[method],
        y=e["controls"],
        mode="markers",
        name=method,
        marker=dict(color=color, size=12, opacity=opacity),
        error_x=dict(
            type="data",
            symmetric=False,
            color=color,
            array=e[method + " high"] - e[method],
            arrayminus=e[method] - e[method + " low"],
        ),
    )
```

```python
# kind: model
def estimates_figure(controls="None"):
    """Fig. 5: OLS and IV estimates with 95% intervals; the chosen row highlighted."""
    e = estimates.reset_index()
    fig = go.Figure()
    for method, color in [("OLS", RUST), ("IV", BLUE)]:
        fig.add_trace(estimates_trace(e, method, color, controls))
    row = estimates.loc[controls]
    fig.update_layout(
        title=f"Controls: {controls.lower()}. OLS {row['OLS']:.2f}, IV {row['IV']:.2f} "
        f"(first-stage F = {row['first-stage F']:.1f})",
        xaxis=dict(
            title="Effect of one more point of institutions on log income (95% CI)",
            range=[-0.2, 2.6],
            zeroline=True,
        ),
        yaxis=dict(title="", autorange="reversed"),
        legend=dict(orientation="h", y=-0.2),
    )
    return fig


estimates_figure()
```

```python
# kind: widget
interact(
    estimates_figure,
    controls=ToggleButtons(
        options=list(CONTROLS), value="None", description="controls", style=WIDE
    ),
);
```

```python
# kind: website
# @title Website version: one button per set of controls
button_figure(estimates_figure, "controls", list(CONTROLS), start="None")
```

```python
# kind: model
# Your turn: try it here
```

### What the coefficient means

```python
# kind: model
nga = base.loc[base["code"] == "NGA", "avexpr"].iloc[0]
chl = base.loc[base["code"] == "CHL", "avexpr"].iloc[0]
beta_iv = iv_lm.params["avexpr"]
gap = beta_iv * (chl - nga)
print(
    f"institutions: Nigeria {nga:.2f}, Chile {chl:.2f}, a gap of {chl - nga:.2f} points"
)
print(f"IV:  log income gap {gap:.2f}, a factor of {np.exp(gap):.1f}")
ols_gap = ols_models[1].coef()["avexpr"] * (chl - nga)
print(f"OLS: log income gap {ols_gap:.2f}, a factor of {np.exp(ols_gap):.1f}")
```

## Discussion and limits

## Go further

### Common errors and how to fix them

## Concluding remarks

### References
