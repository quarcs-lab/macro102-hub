# Code: J. Balance of Payments and Exchange Rates

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/appJ-balance-of-payments-and-exchange-rates.html

## Learning goals

### A map of the appendix

## Why can a country run out of foreign money?

## Setup and a first look at reserves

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
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/appJ/"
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

### Fig. 1: Reserves before four countries gave up their exchange rate

```python
# kind: model
# Reserves at the end of each year, in billions of dollars
reserves = pd.read_csv(DATA_URL + "reserves.csv")
MEASURES = {"without gold": "reserves_bn", "with gold": "with_gold_bn"}

# The year-end that we call year 0 for each country
CRISES = {"Mexico": 1994, "Thailand": 1997, "Argentina": 2001, "Bolivia": 2025}


def before_the_end(country, last_year, measure, window=12):
    """Reserves in the years up to last_year, as a percent of their highest value."""
    d = reserves[reserves["country"] == country]
    d = d[(d["year"] >= last_year - window) & (d["year"] <= last_year)].copy()
    d["years_before"] = d["year"] - last_year                 # -12, ..., 0
    d["measure"], d["billions"] = measure, d[MEASURES[measure]]
    d["percent"] = 100 * d["billions"] / d["billions"].max()
    return d


paths = pd.concat([before_the_end(c, y, m) for m in MEASURES for c, y in CRISES.items()])
end = paths[paths["years_before"] == 0]
end.pivot(index="country", columns="measure", values=["billions", "percent"]).round(1)
```

```python
# kind: model
fig = px.line(
    paths, x="years_before", y="percent", color="country", facet_row="measure", markers=True,
    hover_name="country", hover_data={"year": True, "billions": ":.1f", "measure": False},
    labels={"years_before": "Years before the end of the regime", "country": "",
            "percent": "Percent of highest value"},
    title="Mexico lost most of its reserves in a year,<br>Bolivia over a decade",
)
for note in fig.layout.annotations:                  # "measure=with gold" becomes "Reserves with gold"
    note.text = note.text.replace("measure=", "Reserves ")
fig.update_yaxes(range=[0, 105])
fig.update_layout(height=640, legend=dict(orientation="h", y=-0.14))
fig
```

```python
# kind: model
# Your turn: try it here
```

## The accounts and their signs

### The three accounts

### The accounts always balance

### Fig. 2: The ledger of Islandia, one transaction at a time

```python
# kind: model
# The eight transactions of Islandia, in millions of dollars. The columns are the
# current account, the capital account, foreign assets, foreign liabilities, reserves
ledger = pd.DataFrame(
    [
        ["boats sold abroad", 100, 0, 100, 0, 0],
        ["food imported on credit", -60, 0, 0, 60, 0],
        ["a tourist pays by card", 20, 0, 20, 0, 0],
        ["interest paid on foreign debt", -15, 0, -15, 0, 0],
        ["a worker abroad sends money", 10, 0, 10, 0, 0],
        ["a Mainland firm buys a factory", 0, 0, 50, 50, 0],
        ["Mainland forgives part of a loan", 0, 5, 0, -5, 0],
        ["the central bank buys euros", 0, 0, -40, 0, 40],
    ],
    columns=["transaction", "CA", "KA", "assets", "liabilities", "reserves"],
)


def balances(entries):
    """The three accounts, equation (1): CA, KA and FA, with reserves inside FA."""
    CA = entries["CA"].sum()
    KA = entries["KA"].sum()
    dFX = entries["reserves"].sum()                          # change in reserves
    FA = entries["assets"].sum() - entries["liabilities"].sum() + dFX
    return CA, KA, FA, dFX


CA, KA, FA, dFX = balances(ledger)
print(f"CA {CA:+d}, KA {KA:+d}, FA {FA:+d}, of which reserves {dFX:+d}")
print("CA + KA = FA:", CA + KA == FA)
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, the two sides of the balance of payments
def ledger_figure(t=1):
    """Fig. 2: the accounts after the first t transactions."""
    CA, KA, FA, dFX = balances(ledger.head(t))
    fig = go.Figure()
    # Left bar: the current and the capital account. Right bar: the financial account
    left, right = "CA + KA", "FA"
    fig.add_bar(x=[left], y=[CA], name="CA", marker_color=BLUE)
    fig.add_bar(x=[left], y=[KA], name="KA", marker_color=GREEN)
    fig.add_bar(x=[right], y=[FA - dFX], name="FA without reserves", marker_color=TEAL)
    fig.add_bar(x=[right], y=[dFX], name="reserves", marker_color=RUST)
    fig.update_layout(
        barmode="relative",
        title=f"{t}: {ledger['transaction'][t - 1]}.<br>The two sides: {CA + KA:+d} = {FA:+d}",
        yaxis=dict(title="Millions of dollars", range=[-20, 180]),
        legend=dict(x=0.01, y=0.99, yanchor="top", traceorder="normal"),
    )
    return fig


ledger_figure(8)
```

```python
# kind: widget
interact(ledger_figure, t=IntSlider(value=1, min=1, max=8, description="transactions", style=WIDE));
```

```python
# kind: website
# @title Website version: a slider for the number of transactions
slider_figure(ledger_figure, "t", [1, 2, 3, 4, 5, 6, 7, 8], start=8, label="transactions recorded")
```

```python
# kind: model
# Your turn: try it here
```

### A real table: Mexico in 1982

### Fig. 3: The balance of payments of Mexico in 1982

```python
# kind: model
mexico = pd.read_csv(DATA_URL + "mexico_1982.csv")

CA_mex = mexico.loc[mexico["account"] == "Current account", "value_bn"].sum()
FA_mex = mexico.loc[mexico["account"] == "Financial account", "value_bn"].sum()
print(f"Current account   {CA_mex:6.1f}")
print(f"Financial account {FA_mex:6.1f}")
print(f"Errors needed in equation (1), FA - CA: {FA_mex - CA_mex:.1f}")
mexico[["account", "item", "value_bn"]]
```

```python
# kind: model
fig = px.bar(
    mexico, x="value_bn", y="item", color="account", orientation="h",
    hover_name="item", labels={"value_bn": "Billions of dollars", "item": "", "account": ""},
    title="Mexico 1982: a trade surplus, but large<br>interest payments and hidden outflows",
)
fig.update_layout(yaxis=dict(autorange="reversed"), legend=dict(orientation="h", y=-0.18))
fig
```

```python
# kind: model
# Your turn: try it here
```

## What drives a current account deficit?

### Saving, investment, and the world interest rate

### The real exchange rate closes the gap

### Fig. 4: Saving, investment, and the real exchange rate

```python
# kind: model
# The economy of the examples: percent of GDP, interest rates in percent
R_WORLD = 2.0                              # foreign real interest rate
Z_BAR, C_BAR = -1.0, 0.25                  # the trade line of equation (3)


def saving(R, deficit=0.0):
    """National saving at the real rate R, after a rise of the budget deficit."""
    return 20 + R - deficit


def investment(R):
    """Investment at the real rate R."""
    return 26 - 1.5 * R


def external_balance(deficit=0.0, premium=0.0, terms=0.0):
    """Equations (2) and (3): the current account and the real exchange rate.

    deficit: rise of the budget deficit; premium: risk premium, in points;
    terms: permanent gain (+) or loss (-) in the terms of trade, percent of GDP.
    """
    R = R_WORLD + premium
    CA = saving(R, deficit) - investment(R)
    RER = 100 + (Z_BAR + terms - CA) / C_BAR
    return CA, RER


print("base case          ", external_balance())
print("budget deficit +3  ", external_balance(deficit=3))
print("risk premium +2    ", external_balance(premium=2))
print("terms of trade -2  ", external_balance(terms=-2))
```

```python
# kind: drawing
# @title Drawing code: Fig. 4, saving and investment on the left, trade on the right
def external_figure(deficit=0.0, premium=0.0, terms=0.0):
    """Fig. 4: the saving-investment diagram and the real exchange rate diagram."""
    CA, RER = external_balance(deficit, premium, terms)
    R, grid = R_WORLD + premium, np.linspace(0, 6, 50)
    fig = make_subplots(cols=2, rows=1, horizontal_spacing=0.16,
                        subplot_titles=("Saving and<br>investment", "Trade"))
    line = dict(mode="lines", showlegend=False)
    # Left panel: saving, investment and the interest rate that Islandia pays
    if deficit > 0:
        fig.add_scatter(x=saving(grid), y=grid, line=dict(color=GRAY, dash="dash"), **line)
    fig.add_scatter(x=saving(grid, deficit), y=grid, line=dict(color=TEAL, width=3), **line)
    fig.add_scatter(x=investment(grid), y=grid, line=dict(color=BLUE, width=3), **line)
    fig.add_hline(y=R, line=dict(color=GRAY, dash="dot"), row=1, col=1)
    S, I = saving(R, deficit), investment(R)
    fig.add_scatter(x=[S, I], y=[R, R], mode="lines+markers", showlegend=False,
                    line=dict(color=RUST, width=5), marker=dict(size=10))
    # Right panel: the trade line and the vertical line of saving minus investment
    rer = np.linspace(60, 140, 50)
    if terms != 0:
        fig.add_scatter(x=Z_BAR - C_BAR * (rer - 100), y=rer, line=dict(color=GRAY, dash="dash"),
                        row=1, col=2, **line)
    fig.add_scatter(x=Z_BAR + terms - C_BAR * (rer - 100), y=rer,
                    line=dict(color=BLUE, width=3), row=1, col=2, **line)
    fig.add_vline(x=CA, line=dict(color=TEAL, width=3), row=1, col=2)
    fig.add_scatter(x=[CA], y=[RER], mode="markers", marker=dict(color=RUST, size=12),
                    showlegend=False, row=1, col=2)
    notes = [(saving(5.2, deficit), 5.2, "saving", TEAL, "x", "y"), (investment(0.5), 0.5, "investment", BLUE, "x", "y"),
             (Z_BAR + terms - C_BAR * 32, 136, "trade", BLUE, "x2", "y2"),
             (CA, 63, "saving minus<br>investment", TEAL, "x2", "y2")]
    for x, y, text, color, xref, yref in notes:
        fig.add_annotation(x=x, y=y, text=text, font=dict(color=color), showarrow=False,
                           xref=xref, yref=yref, xanchor="left", xshift=6)
    fig.update_xaxes(title="% of GDP", range=[14, 30], row=1, col=1)
    fig.update_yaxes(title="Real interest rate, percent", range=[0, 6], row=1, col=1)
    fig.update_xaxes(title="% of GDP", range=[-10, 10], tickvals=[-8, 0, 8], row=1, col=2)
    fig.update_yaxes(title="RER, index", range=[58, 142], row=1, col=2)
    fig.update_layout(title=f"Current account {CA:+.1f} percent of GDP,<br>real exchange rate {RER:.0f}", margin=dict(t=145), title_y=0.9)
    return fig


external_figure(deficit=3.0)
```

```python
# kind: widget
interact(
    external_figure,
    deficit=FloatSlider(value=3.0, min=0, max=4, step=0.5, description="budget deficit", style=WIDE),
    premium=FloatSlider(value=0.0, min=0, max=2, step=0.5, description="risk premium", style=WIDE),
    terms=FloatSlider(value=0.0, min=-3, max=3, step=0.5, description="terms of trade", style=WIDE),
);
```

```python
# kind: website
# @title Website version: a slider for the budget deficit
slider_figure(external_figure, "deficit", [0.0, 1.0, 2.0, 3.0, 4.0], start=3.0,
              label="rise of the budget deficit, percent of GDP")
```

```python
# kind: model
# Your turn: try it here
```

## When is a deficit dangerous?

### Flows, stocks, and the surplus that debt requires

```python
# kind: model
def required_surplus(debt, r, g):
    """Equation (4): the trade surplus (percent of GDP) that keeps the debt ratio constant."""
    return (r - g) / (1 + g) * debt


# Rows: foreign debt in percent of GDP. Columns: the interest rate on it. Growth is 2 percent
table = pd.DataFrame(
    {f"r = {r:.0%}": [required_surplus(d, r, 0.02) for d in (20, 40, 60, 80)] for r in (0.04, 0.07, 0.12)},
    index=[f"debt {d}% of GDP" for d in (20, 40, 60, 80)],
)
table.round(1)
```

### Short-term debt and reserves

### Fig. 5: Short-term debt against reserves before two waves of crises

```python
# kind: model
debt = pd.read_csv(DATA_URL + "short_term_debt.csv")
debt["case"] = debt["country"] + " " + debt["year"].astype(str)
RATIOS = {"debt_to_reserves": "without gold", "debt_to_with_gold": "with gold"}
ratios = debt.set_index("case")[list(RATIOS)].rename(columns=RATIOS).sort_values("without gold", ascending=False)
# Equation (5) with a current account of zero: 1 - 100 / ratio, never below zero
renew = (100 * (1 - 100 / ratios)).clip(lower=0)
print("Not covered:", (ratios > 100).sum().to_dict())
pd.concat({"debt, percent of reserves": ratios, "must renew if CA = 0, percent": renew}, axis=1).round(0)
```

```python
# kind: model
bars = ratios.reset_index().melt(id_vars="case", var_name="measure", value_name="ratio")
fig = px.bar(
    bars, x="ratio", y="case", color="measure", barmode="group", orientation="h",
    hover_name="case", hover_data={"ratio": ":.0f", "case": False},
    color_discrete_map={"without gold": TEAL, "with gold": GOLD},
    labels={"ratio": "Short-term foreign debt, percent of reserves", "case": "", "measure": "Reserves"},
    title="Debt above reserves: seven of nine<br>countries without gold, six with gold",
)
fig.update_layout(yaxis=dict(autorange="reversed"), height=560, legend=dict(orientation="h", y=-0.17))
fig.add_vline(x=100, line=dict(color="black", dash="dash"))
fig
```

```python
# kind: model
# Your turn: try it here
```

## Two ways to quote an exchange rate

### The book quotes the price of home money

```python
# kind: model
def other_quote(fall):
    """Equation (6): the rise of the price of foreign money when E falls by a share."""
    return fall / (1 - fall)


old, new = 6.96, 9.73                                   # bolivianos per dollar
E_old, E_new = 1 / old, 1 / new                         # dollars per boliviano
fall = 1 - E_new / E_old
print(f"E falls from {E_old:.4f} to {E_new:.4f} dollars per boliviano: {fall:.1%}")
print(f"The price of the dollar rises by {new / old - 1:.1%}; equation (6) gives {other_quote(fall):.1%}")
```

### The market for the home currency

### Fig. 6: The market for the dollar of Islandia

```python
# kind: model
E_PEG = 0.92                    # euros per dollar: the starting rate, and the peg


def dollar_market(fall_in_demand=0.0):
    """The market for dollars, in millions of dollars a day.

    Demand: 50 - fall - 100 (E - 0.92). Supply: 50 + 100 (E - 0.92).
    Returns the rate that clears the market and the dollars the bank must buy at the peg.
    """
    E_float = E_PEG - fall_in_demand / 200               # demand = supply
    bank_buys = fall_in_demand                           # supply - demand at E = 0.92
    return E_float, bank_buys


E_float, bank_buys = dollar_market(20)
euros_a_day = bank_buys * E_PEG
print(f"Floating rate: {E_float:.2f} euros per dollar, a fall of {1 - E_float / E_PEG:.0%}")
print(f"Fixed rate: the bank buys {bank_buys:.0f} million dollars a day")
print(f"The bank pays {euros_a_day:.1f} million euros a day")
print(f"Reserves of 1,840 million euros last {1840 / euros_a_day:.0f} days")
```

```python
# kind: drawing
# @title Drawing code: Fig. 6, demand and supply of dollars
def dollar_figure(fall_in_demand=20.0):
    """Fig. 6: the market for the dollar, with a floating and with a fixed rate."""
    E_float, bank_buys = dollar_market(fall_in_demand)
    E = np.linspace(0.70, 1.10, 50)
    fig = go.Figure(layout=dict(showlegend=False))
    fig.add_scatter(x=50 - 100 * (E - E_PEG), y=E, mode="lines", name="demand, before",
                    line=dict(color=GRAY, dash="dash"))
    fig.add_scatter(x=50 - fall_in_demand - 100 * (E - E_PEG), y=E, mode="lines",
                    name="demand, after", line=dict(color=BLUE, width=3))
    fig.add_scatter(x=50 + 100 * (E - E_PEG), y=E, mode="lines", name="supply",
                    line=dict(color=TEAL, width=3))
    fig.add_scatter(x=[50 - fall_in_demand, 50], y=[E_PEG, E_PEG], mode="lines+markers",
                    name="dollars that the central bank buys", line=dict(color=RUST, width=6))
    fig.add_scatter(x=[50 - fall_in_demand / 2], y=[E_float], mode="markers",
                    name="market with a floating rate", marker=dict(color="black", size=12))
    fig.update_layout(
        title=(f"Floating: E = {E_float:.2f}.<br>"
               f"Fixed: {bank_buys * E_PEG:.0f} million euros leave a day"),
        xaxis=dict(title="Millions of dollars a day", range=[0, 80]),
        yaxis=dict(title="E, euros per dollar", range=[0.70, 1.10]),
    )
    # Labels next to the curves, so that the figure needs no legend
    notes = [(68, 0.74, "before", GRAY), (46 - fall_in_demand, 0.96, "after", BLUE),
             (61, 1.03, "supply", TEAL), (50, E_PEG, "bought by the bank", RUST),
             (50 - fall_in_demand / 2, E_float, "floating rate", "black")]
    for x, y, text, color in notes:
        fig.add_annotation(x=x, y=y, text=text, font=dict(color=color), showarrow=False,
                           xanchor="right" if text == "after" else "left",
                           xshift=-8 if text == "after" else 10)
    return fig


dollar_figure(20.0)
```

```python
# kind: widget
interact(dollar_figure, fall_in_demand=FloatSlider(value=20, min=0, max=30, step=5,
         description="fall in demand", style=WIDE));
```

```python
# kind: website
# @title Website version: a slider for the fall in demand
slider_figure(dollar_figure, "fall_in_demand", [0.0, 5.0, 10.0, 15.0, 20.0, 25.0, 30.0], start=20.0,
              label="fall in demand, millions a day")
```

```python
# kind: model
# Your turn: try it here
```

## Reserves, money, and the exchange rate

### The balance sheet of a central bank

### Fig. 7: Domestic credit pushes reserves out

```python
# kind: model
MONEY, CREDIT_0 = 100.0, 40.0              # money and initial domestic credit


def balance_sheet(growth=0.15, years=8):
    """Equation (7) on a peg: credit grows, money stays, reserves are the rest."""
    t = np.arange(years + 1)
    credit = np.minimum(CREDIT_0 * np.exp(growth * t), MONEY)
    return pd.DataFrame({"year": t, "credit": credit, "reserves": MONEY - credit})


def years_of_reserves(growth):
    """The date at which credit equals money."""
    return np.log(MONEY / CREDIT_0) / growth


for growth in (0.05, 0.10, 0.15, 0.25):
    print(f"credit growth {growth:.0%}: reserves last {years_of_reserves(growth):.1f} years")
```

```python
# kind: drawing
# @title Drawing code: Fig. 7, the assets of the central bank over time
def balance_figure(growth=0.15):
    """Fig. 7: domestic credit and reserves of the Bank of Islandia, year by year."""
    d = balance_sheet(growth)
    fig = go.Figure()
    fig.add_bar(x=d["year"], y=d["reserves"], name="reserves", marker_color=TEAL)
    fig.add_bar(x=d["year"], y=d["credit"], name="domestic credit", marker_color="#c3ccd4")
    title = "Credit does not grow: reserves stay at 60"
    if growth > 0:
        title = f"Credit growth of {growth:.0%} a year:<br>reserves last {years_of_reserves(growth):.1f} years"
    fig.update_layout(barmode="stack", title=title,
                      xaxis=dict(title="Year", dtick=1),
                      yaxis=dict(title="Assets of the central bank (money = 100)", range=[0, 110]),
                      legend=dict(orientation="h", y=1.02, yanchor="bottom", traceorder="normal"), margin=dict(t=140), title_y=0.9)
    return fig


balance_figure(0.15)
```

```python
# kind: widget
interact(balance_figure, growth=FloatSlider(value=0.15, min=0, max=0.3, step=0.05,
         description="credit growth", style=WIDE));
```

```python
# kind: website
# @title Website version: a slider for the growth of domestic credit
slider_figure(balance_figure, "growth", [0.0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3], start=0.15,
              label="growth of domestic credit a year")
```

```python
# kind: model
# Your turn: try it here
```

## From a free float to a common currency

### The main regimes

### Fig. 8: Four currencies under four regimes

```python
# kind: model
regimes = pd.read_csv(DATA_URL + "regimes_fx.csv")
base = regimes[regimes["year"] == 1990].set_index("country")["E"]
regimes["index"] = 100 * regimes["E"] / regimes["country"].map(base)     # 1990 = 100

fig = px.line(
    regimes, x="year", y="index", color="country", log_y=True, hover_name="country",
    hover_data={"per_usd": ":.4g", "index": ":.1f"},
    labels={"year": "", "index": "Value of the currency in dollars, 1990 = 100", "country": "",
            "per_usd": "units per dollar"},
    title="A float moves every year, a peg hardly<br>at all, and a crawl slides",
)
fig.update_layout(legend=dict(orientation="h", y=-0.15),
                  yaxis=dict(tickvals=[3, 5, 10, 20, 50, 100, 200]))
fig
```

```python
# kind: model
# Your turn: try it here
```

### What governments say and what they do

### Who gains from a common currency?

## Fixed or flexible?

### The arguments and their conditions

### The anchor argument

```python
# kind: model
def average_loss(shock_size, regime, k=4.0, partner=1.0, weight=0.25, nu=0.5, years=200_000):
    """Average yearly loss, inflation^2 + weight * (output - k)^2, over many simulated years.

    shock_size: typical size (standard deviation) of shocks to output at home, percent
    regime: "float" (the bank reacts to shocks) or "peg" (inflation comes from abroad)
    k: the temptation; partner: typical size of the inflation shocks of the foreign country
    """
    if regime not in ("float", "peg"):
        raise ValueError('regime must be "float" or "peg"')
    rng = np.random.default_rng(0)                            # the same draws every time
    shock = rng.normal(0, shock_size, years)
    if regime == "float":
        expected = weight * k / nu                            # step 2: people expect this
        reaction = weight / nu / (1 + weight / nu**2)
        inflation = expected - reaction * shock               # the bank leans against shocks
    else:
        expected = 0.0
        inflation = rng.normal(0, partner, years)             # shocks of the foreign country
    output = (inflation - expected) / nu + shock
    return (inflation**2 + weight * (output - k) ** 2).mean()


rows = []
for size in (1, 2, 3, 4, 5, 6):
    rows.append([size, average_loss(size, "float"), average_loss(size, "peg")])
losses = pd.DataFrame(rows, columns=["size of home shocks", "loss, float", "loss, peg"])
gap = losses["loss, float"] - losses["loss, peg"]             # positive: the peg is better
losses["better"] = np.select([gap > 0.05, gap < -0.05], ["peg", "float"], default="equal")
losses.round(1)
```

## Go further

### Common errors and how to fix them

## Practice problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
week = pd.DataFrame(
    [["hotel", 40, 0, 40, 0, 0], ["interest", -10, 0, -10, 0, 0],
     ["shares", 0, 0, 0, 0, 0], ["euros sold at home", 0, 0, 15, 0, -15]],
    columns=ledger.columns)
print(*balances(week))
```

```python
# kind: model
# Your answer here
```

```python
# kind: widget
def gas_boom(gain=3.0, saved=0.0):
    """Fig. 4 after a gain in the terms of trade of which people save a part."""
    return external_figure(deficit=-saved, terms=gain)


interact(
    gas_boom,
    gain=FloatSlider(value=3.0, min=0, max=3, step=0.5, description="gain, % of GDP", style=WIDE),
    saved=FloatSlider(value=0.0, min=0, max=3, step=0.5, description="part that is saved", style=WIDE),
);
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
print(external_balance(terms=3))
print(external_balance(deficit=-2, terms=3))
print(external_balance(deficit=3))
```

```python
# kind: model
# Your answer here
```

## Concluding remarks

### References
