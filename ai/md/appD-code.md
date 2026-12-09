# Code: D. Growth and Development Accounting

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/appD-growth-and-development-accounting.html

## Learning goals

## A map of the appendix

## D.1 Two questions, two methods

## D.2 Setup

```python
# kind: model
# Libraries used in this appendix
import numpy as np                              # numbers and arrays
import pandas as pd                             # data tables
import plotly.express as px                     # quick charts from data tables
import plotly.graph_objects as go               # charts built piece by piece
import plotly.io as pio
from plotly.subplots import make_subplots       # several panels in one figure
from ipywidgets import interact, FloatSlider, IntSlider, Dropdown, SelectMultiple, ToggleButtons

# One light blue/green look for every chart
BLUE, TEAL, GREEN, GRAY = "#16528c", "#008070", "#7fb23a", "#8a96a3"
RUST, PURPLE = "#c4651a", "#8e5ea2"
pio.templates.default = "plotly_white"
pio.templates["plotly_white"].layout.update(width=860, height=480)   # same size in Colab and on the website
WIDE = {"description_width": "initial"}         # show the full widget labels

# Colab only: let Plotly charts appear inside the interactive widgets
try:
    import google.colab
    google.colab.output.enable_custom_widget_manager()
except ImportError:
    pass                                        # not running in Colab: nothing to do

# The data files of this appendix live in the book's GitHub repository
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/appD/"
```

```python
# kind: helper
# @title Helper for the website versions (run this cell; you do not need to read it)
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

### Choose your countries

```python
# kind: model
COUNTRIES = ["USA", "MEX", "CHN", "IND", "KOR", "NGA"]   # your economies: change them!
ALPHA = 0.33                                             # the capital share, alpha
START, END = 1990, 2023                                  # the years of the growth accounting
```

## D.3 The Penn World Table

### Download the official file

```python
# kind: model
PWT_URL = "https://dataverse.nl/api/access/datafile/554030"   # pwt110.dta, doi:10.34894/FABVLR
try:
    official = pd.read_stata(PWT_URL)
    print("Official PWT 11.0:", official.shape[0], "rows and", official.shape[1], "columns")
    print("Years:", official["year"].min(), "to", official["year"].max())
except Exception as error:
    official = None
    print("The download did not work (", error, "). The rest of the notebook does not need it.")
```

```python
# kind: model
pwt = pd.read_csv(DATA_URL + "pwt_accounting.csv")
print(pwt.shape[0], "rows,", pwt["iso3"].nunique(), "economies,", pwt["year"].min(), "to", pwt["year"].max())
pwt.head()
```

```python
# kind: model
# Check: the prepared file and the official file agree (up to the rounding)
if official is not None:
    check = pwt.merge(official[["countrycode", "year", "rgdpna"]],
                      left_on=["iso3", "year"], right_on=["countrycode", "year"], suffixes=("", "_official"))
    gap = (check["rgdpna"] / check["rgdpna_official"] - 1).abs().max()
    print(f"Largest relative difference in rgdpna: {gap:.1e}")
```

```python
# kind: model
NAMES = dict(zip(pwt["iso3"], pwt["country"]))
print(len(NAMES), "economies:")
print(", ".join(code + " " + name for code, name in sorted(NAMES.items())))
```

### Fig. 1: Which data exist, and when?

```python
# kind: model
coverage = pwt.groupby("year")[["rgdpna", "rnna", "emp", "hc", "avh", "labsh"]].count().reset_index()
coverage = coverage.melt(id_vars="year", var_name="variable", value_name="economies")
fig = px.line(coverage, x="year", y="economies", color="variable",
              color_discrete_sequence=[BLUE, TEAL, GREEN, RUST, PURPLE, GRAY],
              labels={"year": "Year", "economies": "Economies with data", "variable": "Variable"},
              title="Hours worked (avh) are measured for far fewer economies than GDP or capital",
              range_y=[0, 190])
fig
```

```python
# kind: model
mine = pwt[pwt["iso3"].isin(COUNTRIES)].dropna(subset=["avh"])
print(mine.groupby("country")["year"].min())
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 2: A first look at your countries

```python
# kind: model
pwt["y_worker"] = pwt["rgdpo"] / pwt["emp"]      # output per worker, 2021 US$ at PPP

def country_picker(value):
    """A menu of all economies, by name, that returns their codes."""
    options = sorted((name, code) for code, name in NAMES.items())
    return SelectMultiple(options=options, value=tuple(value), rows=8, description="economies", style=WIDE)

PALETTE = [BLUE, RUST, GREEN, PURPLE, TEAL, "#d4a017", "#5aa0d8", "#0b4f47", "#c2185b", "#6d4c41",
           "#00897b", "#7cb342", "#5e35b1", "#f4511e", "#3949ab", GRAY]

def country_colors(codes):
    """One fixed colour per economy: COUNTRIES first, in order, then the next free colours."""
    colors = {}
    order = list(COUNTRIES)
    for code in codes:
        if code not in order:
            order.append(code)
    for i, code in enumerate(order):
        colors[NAMES[code]] = PALETTE[i % len(PALETTE)]
    return colors
```

```python
# kind: model
def output_figure(codes=tuple(COUNTRIES)):
    """Fig. 2: output per worker for the chosen economies, ratio scale."""
    chosen = pwt[pwt["iso3"].isin(codes)]
    fig = px.line(chosen, x="year", y="y_worker", color="country", log_y=True,
                  color_discrete_map=country_colors(codes),
                  range_x=[1970, 2023], range_y=[500, 400000],
                  labels={"year": "Year", "y_worker": "Output per worker (2021 US$ at PPP, ratio scale)",
                          "country": ""},
                  title=f"Output per worker since 1970: {len(codes)} economies")
    fig.update_yaxes(tickvals=[1000, 3000, 10000, 30000, 100000, 300000])
    return fig

output_figure()
```

```python
# kind: widget
interact(output_figure, codes=country_picker(COUNTRIES));
```

```python
# kind: website
# @title Website version: the default countries, with a linear/ratio switch
fig = output_figure()
buttons = [dict(label="Ratio scale", method="relayout",
                args=[{"yaxis.type": "log", "yaxis.range": [np.log10(500), np.log10(400000)]}]),
           dict(label="Linear scale", method="relayout",
                args=[{"yaxis.type": "linear", "yaxis.range": [0, 200000], "yaxis.tickvals": None}])]
fig.update_layout(updatemenus=[dict(type="buttons", buttons=buttons, direction="right", x=0.01, y=0.98,
                                    xanchor="left", yanchor="top")])
fig
```

## D.4 Growth accounting: the theory

## D.5 Growth accounting for one economy, step by step

```python
# kind: model
us = pwt[pwt["iso3"] == "USA"][["year", "rgdpna", "rnna", "emp"]].copy()
us["L"] = us["emp"]
us.tail(3)
```

```python
# kind: model
us["g_Y"] = us["rgdpna"].pct_change() * 100
us["g_K"] = us["rnna"].pct_change() * 100
us["g_L"] = us["L"].pct_change() * 100
us[["year", "g_Y", "g_K", "g_L"]].tail(3).round(2)
```

```python
# kind: model
us["capital"] = ALPHA * us["g_K"]
us["labour"] = (1 - ALPHA) * us["g_L"]
us["tfp"] = us["g_Y"] - us["capital"] - us["labour"]
us = us[(us["year"] >= START) & (us["year"] <= END)]
us[["year", "g_Y", "capital", "labour", "tfp"]].tail(4).round(2)
```

```python
# kind: model
total = us["capital"] + us["labour"] + us["tfp"]
print("Largest gap between the sum and GDP growth:", (total - us["g_Y"]).abs().max())
print(f"Averages {START}-{END}: GDP {us['g_Y'].mean():.2f}%, capital {us['capital'].mean():.2f}, "
      f"labour {us['labour'].mean():.2f}, TFP {us['tfp'].mean():.2f} percentage points")
```

### A function for any economy and any labour measure

```python
# kind: model
LABOUR = {"persons": "Persons engaged", "hours": "Total hours", "quality": "Quality-adjusted hours"}
LABOUR_MENU = [("Persons engaged", "persons"), ("Total hours", "hours"), ("Quality-adjusted hours", "quality")]

def growth_accounting(alpha=ALPHA, labour="persons"):
    """Equations (2) and (3) for every economy: contributions to GDP growth, in percentage points."""
    d = pwt.sort_values(["iso3", "year"]).copy()
    d["L"] = d["emp"]
    if labour in ("hours", "quality"):
        d["L"] = d["L"] * d["avh"]
    if labour == "quality":
        d["L"] = d["L"] * d["hc"]
    growth = d.groupby("iso3")[["rgdpna", "rnna", "L"]].pct_change(fill_method=None) * 100
    d["gdp"] = growth["rgdpna"]
    d["capital"] = alpha * growth["rnna"]
    d["labour"] = (1 - alpha) * growth["L"]
    d["tfp"] = d["gdp"] - d["capital"] - d["labour"]
    d = d[(d["year"] >= START) & (d["year"] <= END)]
    return d[["iso3", "country", "year", "gdp", "capital", "labour", "tfp"]].dropna()

ga = growth_accounting()
print(ga["iso3"].nunique(), "economies,", len(ga), "economy-years")
ga[ga["iso3"].isin(COUNTRIES)].groupby("country")[["gdp", "capital", "labour", "tfp"]].mean().round(2)
```

### Fig. 3: The growth accounting of one economy

```python
# kind: model
PARTS = [("capital", "Capital, αg_K", BLUE), ("labour", "Labour, (1−α)g_L", GREEN), ("tfp", "TFP, g_A", RUST)]

def add_decomposition(fig, d, row=None, col=None, legend=True):
    """Add the three contribution bars and the GDP growth line of one economy to a figure."""
    for column, label, color in PARTS:
        fig.add_trace(go.Bar(x=d["year"], y=d[column], name=label, marker_color=color,
                             legendgroup=column, showlegend=legend), row=row, col=col)
    fig.add_trace(go.Scatter(x=d["year"], y=d["gdp"], mode="lines+markers", name="GDP growth, g_Y",
                             line=dict(color="black", width=2), marker=dict(size=4),
                             legendgroup="gdp", showlegend=legend), row=row, col=col)
    return fig

def decomposition_figure(code="USA", alpha=ALPHA, labour="persons"):
    """Fig. 3: contributions to GDP growth in one economy, equation (2)."""
    d = growth_accounting(alpha, labour)
    d = d[d["iso3"] == code]
    fig = add_decomposition(go.Figure(), d)
    fig.update_layout(barmode="relative", title=f"{NAMES[code]}: where GDP growth came from, {START}-{END}",
                      xaxis_title="Year", yaxis_title="Percentage points", legend=dict(orientation="h", y=-0.15))
    return fig

decomposition_figure()
```

## D.6 Growth accounting for your countries

### Fig. 4: Contributions to GDP growth, economy by economy

```python
# kind: model
def no_data_note(codes, d):
    """A small second title line naming the chosen economies that have no data in d."""
    missing = []
    for code in codes:
        if code not in set(d["iso3"]):
            missing.append(code)
    if len(missing) == 0:
        return ""
    return "<br><sup>No data: " + ", ".join(missing) + "</sup>"
```

```python
# kind: model
def growth_panels(codes=tuple(COUNTRIES), alpha=ALPHA, labour="persons"):
    """Fig. 4: one growth accounting panel per chosen economy, equation (2)."""
    d = growth_accounting(alpha, labour)
    codes = list(codes)[:9]                         # at most nine panels
    if len(codes) == 0:
        codes = ["USA"]                             # nothing chosen: show the United States
    rows = (len(codes) + 2) // 3
    titles = []
    for code in codes:
        titles.append(NAMES[code][:28])
    fig = make_subplots(rows=rows, cols=3, shared_yaxes=True, vertical_spacing=0.12, subplot_titles=titles)
    for i, code in enumerate(codes):
        add_decomposition(fig, d[d["iso3"] == code], row=i // 3 + 1, col=i % 3 + 1, legend=(i == 0))
    note = no_data_note(codes, d)
    fig.update_layout(barmode="relative", height=300 + 260 * rows, legend=dict(orientation="h", y=-0.08),
                      title=f"Contributions to GDP growth, α = {alpha:.2f}, labour = {LABOUR[labour]}{note}")
    shown = d[d["iso3"].isin(codes)][["gdp", "capital", "labour", "tfp"]]
    if shown.abs().max().max() < 20:                # one fixed scale, unless a year is far outside it
        fig.update_yaxes(range=[-20, 20])
    return fig

growth_panels()
```

```python
# kind: widget
interact(growth_panels, codes=country_picker(COUNTRIES),
         alpha=FloatSlider(value=ALPHA, min=0.2, max=0.5, step=0.01, description="capital share α", style=WIDE),
         labour=Dropdown(options=LABOUR_MENU, value="persons", description="labour measure", style=WIDE));
```

```python
# kind: website
# @title Website version: one economy at a time, chosen from a menu
complete = ga.groupby("iso3")["year"].count()
menu_codes = sorted(complete[complete == END - START + 1].index, key=NAMES.get)
fig = go.Figure()
for code in menu_codes:
    add_decomposition(fig, ga[ga["iso3"] == code].round(2), legend=(code == menu_codes[0]))
buttons = []
for i, code in enumerate(menu_codes):
    visible = [j // 4 == i for j in range(4 * len(menu_codes))]
    buttons.append(dict(label=NAMES[code][:30], method="update",
                        args=[{"visible": visible}, {"title": f"{NAMES[code]}: contributions to GDP growth"}]))
for j, trace in enumerate(fig.data):
    trace.visible = (j // 4 == menu_codes.index("USA"))
    trace.showlegend = trace.visible
fig.update_layout(barmode="relative", title="United States: contributions to GDP growth", height=560,
                  xaxis=dict(title="Year", range=[1989.5, 2023.5]), yaxis_title="Percentage points",
                  legend=dict(orientation="h", y=-0.15), margin=dict(t=120),
                  updatemenus=[dict(buttons=buttons, active=menu_codes.index("USA"), x=1, y=1.06,
                                    xanchor="right", yanchor="bottom")])
fig
```

```python
# kind: model
two = ga[ga["iso3"].isin(["VNM", "IDN"])]
print(two.groupby("country")[["gdp", "capital", "labour", "tfp"]].mean().round(2))
```

```python
# kind: model
# Your turn: try it here

```

## D.7 Averages over periods and decades

### Fig. 5: Average contributions over a period

```python
# kind: model
def period_averages(codes=tuple(COUNTRIES), start=START, end=END, alpha=ALPHA, labour="persons"):
    """Average contributions to GDP growth over start-end, one row per economy."""
    d = growth_accounting(alpha, labour)
    d = d[d["iso3"].isin(codes) & (d["year"] >= start) & (d["year"] <= end)]
    return d.groupby("country")[["gdp", "capital", "labour", "tfp"]].mean().sort_values("gdp")

def average_figure(codes=tuple(COUNTRIES), start=START, end=END, alpha=ALPHA, labour="persons"):
    """Fig. 5: stacked average contributions, with average GDP growth as a diamond."""
    avg = period_averages(codes, start, end, alpha, labour).reset_index()
    avg["gdp"] = avg["gdp"].round(4)
    fig = go.Figure()
    for column, label, color in PARTS:
        fig.add_trace(go.Bar(x=avg["country"], y=avg[column], name=label, marker_color=color))
    fig.add_trace(go.Scatter(x=avg["country"], y=avg["gdp"], mode="markers", name="GDP growth, g_Y",
                             marker=dict(color="black", symbol="diamond", size=12)))
    fig.update_layout(barmode="relative", title=f"Average contributions to GDP growth, {start}-{end}",
                      yaxis_title="Percentage points a year")
    parts = avg[["capital", "labour", "tfp"]]
    if parts.clip(lower=0).sum(axis=1).max() < 12 and parts.clip(upper=0).sum(axis=1).min() > -4:
        fig.update_yaxes(range=[-4, 12])            # one fixed scale, so periods are easy to compare
    return fig

average_figure()
```

```python
# kind: widget
interact(average_figure, codes=country_picker(COUNTRIES),
         start=IntSlider(value=START, min=1971, max=2022, description="from", style=WIDE),
         end=IntSlider(value=END, min=1972, max=2023, description="to", style=WIDE),
         alpha=FloatSlider(value=ALPHA, min=0.2, max=0.5, step=0.01, description="capital share α", style=WIDE),
         labour=Dropdown(options=LABOUR_MENU, value="persons", description="labour measure", style=WIDE));
```

```python
# kind: website
# @title Website version: the default countries, with a slider over periods
PERIODS = {"1990-1999": (1990, 1999), "2000-2009": (2000, 2009), "2010-2019": (2010, 2019),
           "2020-2023": (2020, 2023), "1990-2023": (1990, 2023)}

def period_figure(period="1990-2023"):
    """Fig. 5 for one of the periods above."""
    return average_figure(start=PERIODS[period][0], end=PERIODS[period][1])

fig = slider_figure(period_figure, "period", ["1990-1999", "2000-2009", "2010-2019", "2020-2023", "1990-2023"],
                    start="1990-2023", label="period")
fig.update_layout(height=600)
fig
```

### The growth accounting by decade

```python
# kind: model
decades = ga[ga["iso3"].isin(COUNTRIES)].copy()
decades["decade"] = decades["year"] // 10 * 10
table = decades.groupby(["country", "decade"])[["gdp", "capital", "labour", "tfp"]].mean().round(2)
table
```

```python
# kind: model
china = table.loc["China"]
print(china)
print("Largest TFP contribution:", china["tfp"].idxmax(), china["tfp"].max())
```

```python
# kind: model
# Your turn: try it here

```

## D.8 Development accounting: the theory

## D.9 Development accounting for your countries

```python
# kind: model
def dev_levels(year=2023, per="worker", alpha=ALPHA):
    """Equations (5) and (6): output per worker, the capital term, human capital and TFP, in one year."""
    d = pwt[(pwt["year"] == year) & (pwt["iso3"] != "VEN")].copy()
    d["workers"] = d["emp"]
    if per == "hour":
        d["workers"] = d["emp"] * d["avh"]          # output per hour instead of per worker
    d["y"] = d["rgdpo"] / d["workers"]
    d["ky"] = (d["cn"] / d["cgdpo"]) ** (alpha / (1 - alpha))
    d["h"] = d["hc"]
    d["tfp"] = d["y"] / (d["ky"] * d["h"])
    return d.dropna(subset=["y", "ky", "h", "tfp"])
```

```python
# kind: model
def relative_to_us(d):
    """Equations (7) and (8): each term relative to the United States, and the shares of the gap."""
    d = d.copy()
    us = d[d["iso3"] == "USA"].iloc[0]
    for col in ["y", "ky", "h", "tfp"]:
        d[col + "_rel"] = d[col] / us[col]
    T, K, H = 1 / d["tfp_rel"], 1 / d["ky_rel"], 1 / d["h_rel"]
    d["share_tfp"] = T / (T + K * H)
    d["share_k"] = K / (K + H) * (1 - d["share_tfp"])
    d["share_h"] = H / (K + H) * (1 - d["share_tfp"])
    d.loc[d["iso3"] == "USA", ["share_tfp", "share_k", "share_h"]] = np.nan   # no gap with itself
    return d

def dev_accounting(year=2023, per="worker", alpha=ALPHA):
    """Development accounting in one year: levels, ratios to the United States and shares."""
    return relative_to_us(dev_levels(year, per, alpha))

da = dev_accounting()
print(len(da), "economies in 2023")
mine = da[da["iso3"].isin(COUNTRIES)].set_index("country")
mine[["y_rel", "ky_rel", "h_rel", "tfp_rel", "share_tfp", "share_k", "share_h"]].round(3)
```

```python
# kind: model
product = da["tfp_rel"] * da["ky_rel"] * da["h_rel"]
print("Largest error in equation (7):", (product - da["y_rel"]).abs().max())
print("Largest error in the shares:", (da["share_tfp"] + da["share_k"] + da["share_h"] - 1).abs().max())
```

### Fig. 6: The three terms, relative to the United States

```python
# kind: model
TERMS = [("y_rel", "Output per worker, y", "black"), ("ky_rel", "Capital term, (K/Y)^(α/(1−α))", BLUE),
         ("h_rel", "Human capital, h", TEAL), ("tfp_rel", "TFP term, A^(1/(1−α))", RUST)]

def terms_figure(codes=tuple(COUNTRIES), year=2023, per="worker"):
    """Fig. 6: the terms of equation (7) for the chosen economies, United States = 1."""
    d = dev_accounting(year, per)
    d = d[d["iso3"].isin(codes)].sort_values("y_rel")
    fig = go.Figure()
    for column, label, color in TERMS:
        fig.add_trace(go.Bar(x=d["country"].str[:22], y=d[column].round(3), name=label, marker_color=color))
    fig.add_hline(y=1, line_dash="dash", line_color=GRAY)
    note = no_data_note(codes, d)
    fig.update_layout(barmode="group", title=f"Development accounting per {per}, {year} (United States = 1){note}",
                      yaxis_title="Ratio to the United States", legend=dict(orientation="h", y=-0.15))
    if d[["y_rel", "ky_rel", "h_rel", "tfp_rel"]].max().max() < 2.4:
        fig.update_yaxes(range=[0, 2.4])            # one fixed scale, unless an economy is far above it
    return fig

terms_figure()
```

```python
# kind: widget
interact(terms_figure, codes=country_picker(COUNTRIES),
         year=IntSlider(value=2023, min=1970, max=2023, description="year", style=WIDE),
         per=ToggleButtons(options=[("Per worker", "worker"), ("Per hour", "hour")], value="worker",
                           description="output", style=WIDE));
```

```python
# kind: website
# @title Website version: the default countries, with a slider over years
fig = slider_figure(terms_figure, "year", [1990, 2000, 2010, 2023], start=2023, label="year")
fig.update_layout(height=620)
fig.layout.sliders[0].pad.t = 140                  # leave room for the legend under the plot
fig
```

### Fig. 7: How much of the gap is due to TFP?

```python
# kind: model
def share_scatter(codes=tuple(COUNTRIES), year=2023):
    """Fig. 7: the TFP share of the income gap against output per worker, all economies."""
    d = dev_accounting(year).dropna(subset=["share_tfp"])
    d["group"] = np.where(d["iso3"].isin(codes), "Your economies", "Other economies")
    d["label"] = np.where(d["iso3"].isin(codes), d["iso3"], "")
    fig = px.scatter(d, x="y_rel", y="share_tfp", color="group", text="label", hover_name="country",
                     log_x=True, range_x=[0.008, 12], range_y=[0, 1.05],
                     color_discrete_map={"Your economies": RUST, "Other economies": BLUE},
                     labels={"y_rel": "Output per worker (United States = 1, ratio scale)",
                             "share_tfp": "Share of the gap due to TFP", "group": ""},
                     title=f"In {year}, the poorer the economy, the larger the share of its gap due to TFP")
    fig.update_traces(textposition="top center")
    fig.update_xaxes(tickvals=[0.01, 0.03, 0.1, 0.3, 1, 3, 10])
    return fig

share_scatter()
```

```python
# kind: widget
interact(share_scatter, codes=country_picker(COUNTRIES),
         year=IntSlider(value=2023, min=1970, max=2023, description="year", style=WIDE));
```

```python
# kind: website
# @title Website version: all years, with a play button
frames = []
for year in range(1990, 2024):
    d = dev_accounting(year).dropna(subset=["share_tfp"])
    frames.append(d[["iso3", "country", "year", "y_rel", "share_tfp"]])
panel = pd.concat(frames)
panel["group"] = np.where(panel["iso3"].isin(COUNTRIES), "Your economies", "Other economies")
panel["label"] = np.where(panel["iso3"].isin(COUNTRIES), panel["iso3"], "")
panel = panel.sort_values(["year", "group", "iso3"]).round(4)
fig = px.scatter(panel, x="y_rel", y="share_tfp", color="group", text="label", hover_name="country",
                 animation_frame="year", animation_group="iso3", log_x=True,
                 range_x=[0.008, 12], range_y=[0, 1.05],
                 color_discrete_map={"Your economies": RUST, "Other economies": BLUE},
                 labels={"y_rel": "Output per worker (United States = 1, ratio scale)",
                         "share_tfp": "Share of the gap due to TFP", "group": ""},
                 title="The share of the income gap due to TFP, 1990-2023 (press play)")
fig.update_traces(textposition="top center")
fig.update_xaxes(tickvals=[0.01, 0.03, 0.1, 0.3, 1, 3, 10])
fig.layout.sliders[0].active = len(fig.frames) - 1          # start on 2023
fig.update_traces(x=fig.frames[-1].data[0].x, y=fig.frames[-1].data[0].y, text=fig.frames[-1].data[0].text,
                  hovertext=fig.frames[-1].data[0].hovertext, selector=dict(name="Other economies"))
fig.update_traces(x=fig.frames[-1].data[1].x, y=fig.frames[-1].data[1].y, text=fig.frames[-1].data[1].text,
                  hovertext=fig.frames[-1].data[1].hovertext, selector=dict(name="Your economies"))
fig
```

```python
# kind: model
for per in ["worker", "hour"]:
    d = dev_accounting(2023, per)
    korea = d[d["iso3"] == "KOR"].iloc[0]
    print(per, round(korea["y_rel"], 3), round(korea["share_tfp"], 3))
```

```python
# kind: model
# Your turn: try it here

```

## D.10 How much do inputs explain?

### Fig. 8: The median shares over time

```python
# kind: model
rows = []
for year in range(1970, 2024):
    d = dev_accounting(year)
    rows.append({"year": year, "economies": d["share_tfp"].count(), "TFP": d["share_tfp"].median(),
                 "Physical capital": d["share_k"].median(), "Human capital": d["share_h"].median()})
medians = pd.DataFrame(rows)
medians.iloc[::10].round(3)
```

```python
# kind: model
def medians_figure(codes=tuple(COUNTRIES)):
    """Fig. 8: median shares of the income gap, and the TFP share of the chosen economies."""
    fig = go.Figure()
    for column, color in [("TFP", RUST), ("Physical capital", BLUE), ("Human capital", TEAL)]:
        fig.add_trace(go.Scatter(x=medians["year"], y=medians[column], mode="lines",
                                 name=f"Median share: {column}", line=dict(color=color, width=3)))
    for code in codes:
        if code == "USA":
            continue                                   # the United States has no gap with itself
        path = []
        for year in medians["year"]:
            row = DA_PANEL[(DA_PANEL["iso3"] == code) & (DA_PANEL["year"] == year)]
            path.append(row["share_tfp"].iloc[0] if len(row) else None)
        fig.add_trace(go.Scatter(x=medians["year"], y=path, mode="lines",
                                 line=dict(dash="dot", width=1.5, color=country_colors(codes)[NAMES[code]]),
                                 name=f"TFP share: {NAMES[code][:24]}"))
    fig.update_layout(title="TFP explains a growing share of income gaps", xaxis_title="Year",
                      yaxis=dict(title="Share of the gap with the United States", range=[0, 1]))
    return fig
```

```python
# kind: model
frames = []
for year in range(1970, 2024):
    frames.append(dev_accounting(year)[["iso3", "year", "share_tfp"]])
DA_PANEL = pd.concat(frames)
medians_figure()
```

```python
# kind: widget
interact(medians_figure, codes=country_picker(COUNTRIES));
```

```python
# kind: website
# @title Website version: the medians, with buttons for the default countries
fig = medians_figure()
n = len(fig.data)
buttons = [dict(label="Medians only", method="update", args=[{"visible": [i < 3 for i in range(n)]}]),
           dict(label="Medians and the default countries", method="update", args=[{"visible": [True] * n}])]
fig.update_layout(updatemenus=[dict(type="buttons", buttons=buttons, direction="right", x=0, y=1.02,
                                    xanchor="left", yanchor="bottom")], margin=dict(t=120))
fig
```

### The success of factor-only models

```python
# kind: model
def success(d):
    """Equation (9): the share of the variance of log output per worker explained by the inputs."""
    var_y = np.log(d["y"]).var()
    return {"economies": len(d),
            "inputs": np.log(d["ky"] * d["h"]).var() / var_y,
            "physical capital": np.log(d["ky"]).var() / var_y,
            "human capital": np.log(d["h"]).var() / var_y}

result = success(dev_levels(2023))
for key, value in result.items():
    print(f"{key:>17}: {value:.3f}")
```

```python
# kind: model
d = dev_levels(2023)
k = d["cn"] / d["workers"]                          # capital per worker, current PPPs
y_kh = k ** ALPHA * d["h"] ** (1 - ALPHA)
print(f"Success with capital per worker (Chapter 4 form): {np.log(y_kh).var() / np.log(d['y']).var():.3f}")
```

```python
# kind: model
for year in [1990, 2010, 2023]:
    print(year, round(success(dev_levels(year))["inputs"], 3))
```

```python
# kind: model
# Your turn: try it here

```

## D.11 Robustness: hours, labour shares and natural resources

```python
# kind: model
rents = pd.read_csv(DATA_URL + "nat_res_rents.csv")
top = rents[rents["year"] == 2021].nlargest(5, "rents_pct")
top["country"] = top["iso3"].map(NAMES)
print(rents.shape[0], "rows. The largest rents in 2021, in percent of GDP:")
top[["country", "rents_pct"]]
```

```python
# kind: model
def dev_variant(year=2023, variant="per worker"):
    """Development accounting levels, equations (5) and (6), under one of four variants."""
    if variant == "per hour":
        return dev_levels(year, per="hour")
    d = dev_levels(year)
    if variant == "labour shares":
        d["ky"] = (d["cn"] / d["cgdpo"]) ** ((1 - d["labsh"]) / d["labsh"])
    if variant == "net of rents":
        d = d.merge(rents[rents["year"] == year][["iso3", "rents_pct"]], on="iso3")
        d = d[~d["iso3"].isin(["IRL", "MAC"])]
        d["y"] = d["y"] * (1 - d["rents_pct"] / 100)
        d["ky"] = (d["cn"] / (d["cgdpo"] * (1 - d["rents_pct"] / 100))) ** (ALPHA / (1 - ALPHA))
    d["tfp"] = d["y"] / (d["ky"] * d["h"])
    return d.dropna(subset=["y", "ky", "h", "tfp"])

VARIANTS = ["per worker", "per hour", "labour shares", "net of rents"]
```

```python
# kind: model
shares_2023 = pwt[pwt["year"] == 2023][["country", "labsh"]].dropna().sort_values("labsh")
print(shares_2023.head(5).to_string(index=False))
print("Median labour share:", round(shares_2023["labsh"].median(), 3))
```

### The four variants side by side

```python
# kind: model
rows = []
for variant in VARIANTS:
    d = relative_to_us(dev_variant(2023, variant))
    s = success(d)
    rows.append({"variant": variant, "economies": s["economies"], "success of inputs": s["inputs"],
                 "median TFP share": d["share_tfp"].median()})
robust = pd.DataFrame(rows).set_index("variant")
robust.round(3)
```

### Fig. 9: The median TFP share under each variant

```python
# kind: model
rows = []
for year in range(1990, 2024):
    for variant in VARIANTS:
        d = relative_to_us(dev_variant(year, variant))
        rows.append({"year": year, "variant": variant, "median_tfp_share": d["share_tfp"].median()})
over_time = pd.DataFrame(rows)
fig = px.line(over_time, x="year", y="median_tfp_share", color="variant",
              color_discrete_sequence=[RUST, BLUE, GRAY, GREEN], range_y=[0, 1],
              labels={"year": "Year", "median_tfp_share": "Median share of the gap due to TFP", "variant": ""},
              title="The rise of the TFP share holds per worker, per hour and net of resource rents")
fig
```

```python
# kind: model
for variant in ["per worker", "net of rents"]:
    d = relative_to_us(dev_variant(2023, variant))
    nigeria = d[d["iso3"] == "NGA"].iloc[0]
    print(variant, round(nigeria["y_rel"], 3), round(nigeria["share_tfp"], 3))
```

```python
# kind: model
# Your turn: try it here

```

## D.12 Go further

### Common errors and how to fix them

## Concluding remarks

### References
