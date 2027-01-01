# Code: 4. A Model of Production

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html

## Learning goals

## Model overview

### The production model

### Development accounting: capital and TFP across countries

## Model in code

### Setup

```python
# kind: model
%pip install -q "git+https://github.com/quarcs-lab/pymacro102@da913d0ebaf4a6d0906b6f71d6a6af66a7dc2011"

import numpy as np              # numbers, and the logarithm np.log
import pandas as pd             # data tables
import pymacro102 as pm         # the models, the data and the figures of this book
```

### Type the model

```python
# kind: model
boatworks = pm.learn.production("""
A = 1                      # productivity
K = 8                      # machines
L = 64                     # workers

Y* = A K^(1/3) L^(2/3)     # equation (1): output
r* = 1/3 × Y* / K          # equation (2): the rental price of a machine
w* = 2/3 × Y* / L          # equation (3): the wage
""")
boatworks.check()
```

```python
# kind: model
boatworks.steps()
```

### The model in one line

```python
# kind: model
pm.production(K=8, L=64).table()
```

### Checking the key results

```python
# kind: model
for K, L in [(8, 64), (16, 128), (16, 64)]:
    print(f"{K} machines and {L} workers: Y = {pm.production(K=K, L=L)['Y*']:.2f} tons")
ratio = pm.production(K=16, L=64)["Y*"] / pm.production(K=8, L=64)["Y*"]
print(f"Twice the machines alone: {ratio:.3f} times the output, and 2^(1/3) = {2 ** (1 / 3):.3f}")
```

```python
# kind: model
K, L, small = 8, 64, 0.0001
firm = pm.production(K=K, L=L)
mpk = (pm.production(K=K + small, L=L)["Y*"] - firm["Y*"]) / small       # a little more capital
mpl = (pm.production(K=K, L=L + small)["Y*"] - firm["Y*"]) / small       # a little more labor
print(f"MPK: equation (2) gives {firm['r*']:.4f}, and the small step {mpk:.4f}")
print(f"MPL: equation (3) gives {firm['w*']:.4f}, and the small step {mpl:.4f}")
```

```python
# kind: model
for K, L, A in [(1, 1, 1), (2, 1, 1), (8, 64, 1.5)]:
    economy = pm.production(A=A, K=K, L=L)
    Y, r, w = economy["Y*"], economy["r*"], economy["w*"]
    r_formula, w_formula = 1 / 3 * A * (L / K) ** (2 / 3), 2 / 3 * A * (K / L) ** (1 / 3)      # equation (4)
    print(f"K = {K}, L = {L}, A = {A}:  r* = {r:.3f} (formula {r_formula:.3f}),  w* = {w:.3f} (formula {w_formula:.3f})")
    print(f"  capital share {r * K / Y:.3f},  labor share {w * L / Y:.3f},  profit {abs(Y - r * K - w * L):.3f}")
```

```python
# kind: model
economy = pm.production(K=8, L=64)
print(f"y*:  Y*/L = {economy['Y*'] / 64:.4f},  and equation (7) gives {(8 / 64) ** (1 / 3):.4f}")
print(f"w*:  MPL = {economy['w*']:.4f},  and (2/3) y* = {2 / 3 * economy['y*']:.4f}")
```

```python
# kind: model
before = pm.production()
for name, after in [("A", pm.production(A=1.01)), ("K", pm.production(K=1.01)), ("L", pm.production(L=1.01))]:
    changes = [f"{i} {100 * (after[i] / before[i] - 1):+.3f}%" for i in ("Y*", "y*", "w*", "r*")]
    print(f"1% higher {name}:  " + ",  ".join(changes))
```

```python
# kind: model
k, y = 1 / 8, 1 / 8                            # Islandia, relative to Mainland
A = y / k ** (1 / 3)                           # equation (8)
print(f"Income with the TFP of Mainland: {k ** (1 / 3):.3f};  implied TFP: {A:.3f}")
```

```python
# kind: model
mainland = pm.production(name="Mainland")
islandia = pm.production(A=1 / 4, K=1 / 8)
mainland.compare(islandia).table()
```

```python
# kind: model
print(f"MPK of Islandia / MPK of Mainland, with equal TFP: {pm.production(K=1 / 8)['r*'] / mainland['r*']:.2f}")
print(f"MPK of Islandia / MPK of Mainland, with its TFP:   {islandia['r*'] / mainland['r*']:.2f}")
print(f"Share of the log gap due to capital: {np.log(2) / np.log(8):.3f}")
```

## The production function and its equilibrium

### Fig. 1: The diminishing marginal product of capital

```python
# kind: model
output = pm.production(L=64).table("Y*", K=range(1, 11)).data["Y*"]       # output[1] is the output of one machine
print(f"From 1 to 2 machines: {output[2] - output[1]:.2f} tons more")
print(f"From 7 to 8 machines: {output[8] - output[7]:.2f} tons more")
```

```python
# kind: model
pm.production(K=7, L=64).plot("output")
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 2: Supply and demand for capital and labor

```python
# kind: model
pm.production().plot("capital market")
```

```python
# kind: model
pm.production().plot("labor market")
```

```python
# kind: model
# Your turn: try it here

```

```python
# kind: model
islandia = pm.production()                                            # K = L = A = 1
Y = islandia["Y*"]
capital_income = islandia["r*"] * islandia["K"]
labor_income = islandia["w*"] * islandia["L"]
print(f"Output Y*:                   {Y:.3f}")
print(f"Capital income r*K*:         {capital_income:.3f}   ({capital_income / Y:.0%} of output)")
print(f"Labor income w*L*:           {labor_income:.3f}   ({labor_income / Y:.0%} of output)")
print(f"Economic profit Y - rK - wL: {abs(Y - capital_income - labor_income):.3f}")
```

## Capital income and the stock market

### Fig. 3: The S&P 500 stock price index

```python
# kind: model
pm.facts.share_prices(form="log").plot()
```

```python
# kind: model
pm.facts.share_prices(["Japan", "United States"], form="log").plot()
```

```python
# kind: model
# Your turn: try it here

```

## Comparing the model with the data

### Fig. 4: Predicted per capita GDP in the production model

```python
# kind: model
eight = ["United States", "Switzerland", "Japan", "Italy", "United Kingdom", "China", "Brazil", "Burundi"]
data = pm.data("production")
chosen = data[data.year == 2023].set_index("country").loc[eight]     # one row for each country
pd.DataFrame({
    "capital per person k": chosen.capital,
    "predicted y* = k^(1/3)": chosen.capital ** (1 / 3),             # equation (7), with A = 1
    "actual y": chosen.income,
}).round(3)
```

```python
# kind: model
pm.facts.predicted_and_actual_income(eight, country="China").plot()
```

```python
# kind: model
eleven = ["United States", "Switzerland", "Japan", "Italy", "Spain", "United Kingdom",
          "Brazil", "China", "South Africa", "India", "Burundi"]
in_2019 = data[data.year == 2019].set_index("country").loc[eleven]
table_4_3 = pd.DataFrame({
    "capital per person k": in_2019.capital,
    "predicted y* = k^(1/3)": in_2019.capital ** (1 / 3),     # equation (7), with A = 1
    "observed y": in_2019.income,
    "textbook: k": [1.000, 1.488, 0.914, 0.792, 0.716, 0.714, 0.195, 0.275, 0.165, 0.082, 0.005],
    "textbook: observed y": [1.000, 1.203, 0.634, 0.651, 0.645, 0.707, 0.233, 0.226, 0.200, 0.107, 0.013],
})
table_4_3.round(3)
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 5: The model's prediction for per capita GDP

```python
# kind: model
now = data[data.year == 2023].set_index("country")
now.sort_values("income").head()
```

```python
# kind: model
now = now.drop("Venezuela")
len(now)                            # the number of countries that are left
```

```python
# kind: model
pm.production().plot("predicted income", country="Burundi")
```

```python
# kind: model
# Your turn: try it here

```

## Total factor productivity

### Fig. 6: The U.S. and Chinese production functions

```python
# kind: model
pm.production().plot("capital and income", country="China")
```

```python
# kind: model
# Your turn: try it here

```

### Fig. 7: Measuring TFP so the model fits exactly

```python
# kind: model
pm.production().plot("productivity", country="Bolivia")
```

```python
# kind: model
table_4_4 = pd.DataFrame({
    "observed y": in_2019.income,
    "k^(1/3)": in_2019.capital ** (1 / 3),
    "implied TFP": in_2019.productivity,
    "textbook: implied TFP": [1.000, 1.054, 0.654, 0.703, 0.721, 0.792, 0.402, 0.347, 0.365, 0.247, 0.074],
})
table_4_4.round(3)
```

```python
# kind: model
ranked = now.sort_values("income")
poorest, richest = ranked.head(5), ranked.tail(5)
income_ratio = richest.income.mean() / poorest.income.mean()
capital_factor = (richest.capital.mean() / poorest.capital.mean()) ** (1 / 3)      # equation (9)
print("Five richest:", ", ".join(richest.index))
print("Five poorest:", ", ".join(poorest.index))
print(f"Income ratio, rich / poor:   {income_ratio:.0f}")
print(f"Factor explained by capital: {capital_factor:.1f}")
print(f"Factor explained by TFP:     {income_ratio / capital_factor:.1f}")
```

```python
# kind: model
burundi = now.loc["Burundi"]
capital_only, tfp_only = burundi.capital ** (1 / 3), burundi.productivity
print(f"Actual income relative to the U.S.: 1/{1 / burundi.income:.0f}")
print(f"With capital differences only:      1/{1 / capital_only:.1f}")
print(f"With TFP differences only:          1/{1 / tfp_only:.1f}")
print(f"Share of the (log) gap due to capital: {np.log(capital_only) / np.log(burundi.income):.0%}")
```

```python
# kind: model
# Your turn: try it here

```

## Reform and growth: China and Russia

### Fig. 8: Per capita GDP in China and Russia

```python
# kind: model
pm.facts.income_per_person(["China", "Russia"], start=1990, measure="Penn World Table").plot()
```

```python
# kind: model
income = pm.facts.income_per_person(["China", "Russia"], start=1990, measure="Penn World Table").data
china, russia = income["China"], income["Russia"]                  # one value for each year
recovered = russia[(russia.index > 1990) & (russia > russia[1990])].index[0]
print(f"Russia, 1990: {russia[1990]:,.0f} dollars; lowest point {russia.min():,.0f} in {russia.idxmin()}")
print(f"Fall of Russia from 1990 to 1999: {1 - russia[1999] / russia[1990]:.0%}")
print(f"First year above the 1990 level: {recovered}")
print(f"China, 1990 and 2019: {china[1990]:,.0f} and {china[2019]:,.0f} dollars")
print(f"Average growth of China, 1990 to 2019: {(china[2019] / china[1990]) ** (1 / 29) - 1:.1%} a year")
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
Y_us, L_us = 29380.991e9, 161.348e6        # 2024 GDP in dollars and employment in people
print(f"(a) labor income {2 / 3 * Y_us / 1e9:,.0f} billion, capital income {Y_us / 3 / 1e9:,.0f} billion")
print(f"(b) output per worker {Y_us / L_us:,.0f} dollars; model wage w* = {2 / 3 * Y_us / L_us:,.0f} dollars")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for K_old, K_new in [(7, 1), (6, 2), (5, 3), (4, 4)]:
    old, new = pm.production(K=K_old), pm.production(K=K_new)               # one worker in each firm
    print(f"{K_old} and {K_new} machines: output {old['Y*'] + new['Y*']:.3f};  MPK {old['r*']:.3f} and {new['r*']:.3f}")
Y_total = pm.production(K=7)["Y*"] + pm.production(K=1)["Y*"]
print(f"Measured TFP with 7 and 1 machines: {Y_total / pm.production(K=8, L=2)['Y*']:.3f}")
```

### Data-based problems

```python
# kind: model
# Your answer here
```

```python
# kind: model
panel = pm.data("production")
cross = panel[(panel.year == 2023) & (panel.country != "Venezuela")]      # implausible GDP, as in Fig. 5
for column in ["capital", "income"]:
    ratio = cross[column].quantile(0.9) / cross[column].quantile(0.1)
    print(f"{column}: 90th / 10th percentile = {ratio:.1f}")
k_ratio = cross.capital.quantile(0.9) / cross.capital.quantile(0.1)
print(f"Predicted income ratio with equal TFP: {k_ratio ** (1 / 3):.2f}")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
panel = pm.data("production")
print("country         income  capital     TFP   capital share")
for name in ["China", "South Korea", "Indonesia", "Mexico"]:
    one = panel[panel.country == name].set_index("year")
    income = np.log(one.income[2023] / one.income[1980])                # change in log relative income
    capital = np.log(one.capital[2023] / one.capital[1980]) / 3         # one-third of the capital change
    tfp = np.log(one.productivity[2023] / one.productivity[1980])       # change in log relative TFP
    print(f"{name:14s} {income:7.2f} {capital:8.2f} {tfp:7.2f} {capital / income:15.2f}")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
panel, groups = pm.data("production"), pm.data("groups")
cross = panel[(panel.year == 2023) & ~panel.country.isin(["Venezuela", "United States"])]
cross = cross.merge(groups[["country", "income level"]], on="country")
cross["mpk_equal_tfp"] = cross.capital ** (-2 / 3)            # MPK relative to the U.S. with U.S. TFP
cross["mpk_measured"] = cross.income / cross.capital          # with each country's own TFP
order = ["low", "lower middle", "upper middle", "high"]
by_group = cross.groupby("income level")
print(by_group[["mpk_equal_tfp", "mpk_measured"]].median().loc[order].round(2))
print(by_group.size().loc[order])
```

### Modeling problems

```python
# kind: model
pm.production(K=7, L=64).change(K=8).plot("output")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for L_firm in [48, 56, 64, 72]:
    gain = pm.production(K=8, L=L_firm)["Y*"] - pm.production(K=7, L=L_firm)["Y*"]        # extra output from the 8th machine
    print(f"{L_firm} workers: the 8th machine adds {gain:.2f} tons")
```

```python
# kind: model
pm.production().change(K=1.3).plot("labor market")
```

```python
# kind: model
pm.production().change(K=1.3).plot("capital market")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
for K_plan, A_plan in [(1.0, 1.0), (1.3, 1.0), (1.0, 1.1), (1.331, 1.0)]:
    plan = pm.production(A=A_plan, K=K_plan)
    print(f"K = {K_plan}, A = {A_plan}:  w* = {plan['w*']:.3f},  r* = {plan['r*']:.3f},  r*K = {plan['r*'] * K_plan:.3f}")
```

```python
# kind: model
india = pm.production(country="India")          # its capital per person and TFP in 2023, relative to the United States
capital_factor, tfp_factor = 2, 1              # change these two numbers
india.change(K=capital_factor * india["K"], A=tfp_factor * india["A"]).plot("per person")
```

```python
# kind: model
# Your answer here
```

```python
# kind: model
india = pm.production(country="India")
now, target = india["y*"], 2 * india["y*"]                       # equation (7) with today's values, and the goal
print(f"(a) capital factor with today's TFP:     {(target / now) ** 3:.2f}")
print(f"(b) TFP factor with today's capital:     {target / now:.2f}")
print(f"(c) capital factor after a 40% TFP gain: {(target / (1.4 * now)) ** 3:.2f}")
print(f"(d) capital and income factor: {1.4 ** 1.5:.3f}; India reaches {1.4 ** 1.5 * now:.1%} of U.S. income")
for capital_factor in (2.5, 3):
    reform = pm.production(A=1.4 * india["A"], K=capital_factor * india["K"])
    print(f"TFP x 1.4 and capital x {capital_factor}: income rises {reform['y*'] / now:.2f} times")
```
