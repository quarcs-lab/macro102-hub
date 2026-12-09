# Code: 21. Parting Thoughts

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/ch21-parting-thoughts.html

## Learning goals

## Model overview

### Long run: the production model

### Long run: the Solow model

### Long run: ideas, the Romer model and the combined model

### Long run: unemployment, money and inflation

### Short run: the IS curve, the MP curve and the Phillips curve

### Short run: stabilization and the AS/AD framework

### Behind the curves: consumption and investment

### The government and the open economy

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
import plotly.graph_objects as go     # charts built piece by piece
import plotly.io as pio               # settings shared by every chart
# two tools from ipywidgets for the country picker of Lesson 2
from ipywidgets import interact, SelectMultiple

# Step 2: one light blue/green look for every chart
BLUE, TEAL, GREEN, GRAY = "#16528c", "#008070", "#7fb23a", "#8a96a3"
pio.templates.default = "plotly_white"
# the same chart size in Colab and on the website
pio.templates["plotly_white"].layout.update(width=860, height=480)
px.defaults.color_discrete_sequence = [BLUE, TEAL, GREEN, "#5aa0d8", "#0b4f47"]
WIDE = {"description_width": "initial"}         # show the full widget labels

# Step 3, Colab only: let Plotly charts appear inside the interactive widgets.
# `try` runs the indented lines; if the import fails (we are not in Colab),
# `except` skips them.
try:
    import google.colab
    google.colab.output.enable_custom_widget_manager()
except ImportError:
    pass                                        # not running in Colab: nothing to do

# Step 4: the data files of this chapter live in the book's GitHub repository
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/ch21/"
```

```python
# kind: folded
# @title Helper for the website version of Lesson 2 (run this cell; you do not need to read it)
def group_menu(fig, groups, start, title):
    """Show one group of countries at a time, chosen from a menu of buttons (the website cannot run Python).

    Arguments
        fig    : a Plotly figure with one trace per country (its legendgroup is the country)
        groups : maps each menu label to the countries it shows
        start  : the label of the group shown first
        title  : the figure's title
    Returns
        the same figure, with the first group visible and the menu above the plot
    """
    # Step 1: one button per group: the traces it shows, and an axis that fits them
    buttons = []
    for name, members in groups.items():
        visible = [t.legendgroup in members for t in fig.data]
        # every y-value of the visible traces (a zero if none), and the highest
        ys = np.concatenate([np.asarray(t.y, dtype=float) for t, v in zip(fig.data, visible) if v]
                            or [np.zeros(1)])
        top = np.nanmax(ys) if np.isfinite(ys).any() else 1.0
        # Bolivia waits in the legend of every group (a click away)
        for k, t in enumerate(fig.data):
            if t.legendgroup.startswith("Bolivia") and not visible[k]:
                visible[k] = "legendonly"
        buttons.append(dict(label=name, method="update",
                            args=[{"visible": visible}, {"yaxis.range": [0, max(1.05, 1.05 * top)]}]))
    # Step 2: start with the group `start` visible
    first = list(groups).index(start)
    for t, v in zip(fig.data, buttons[first]["args"][0]["visible"]):
        t.visible = v
    # Step 3: the title, the axis of the first group, and the menu above the plot
    fig.update_layout(title=title, yaxis_range=buttons[first]["args"][1]["yaxis.range"], margin=dict(t=115),
                      updatemenus=[dict(buttons=buttons, active=first, direction="down", x=0, y=1.02,
                                        xanchor="left", yanchor="bottom")])
    return fig
```

```python
# kind: folded
# @title Helper for Bolivia on the website (run this cell; no need to read it)
def hide_bolivia(fig):
    """Tag Bolivia's lines (meta="BOL") and hide them until clicked in the legend."""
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
# The text in triple quotes describes the function.
def production(A, K, L):
    """Output of the production model.

    Equation (1) for the whole economy:  Y = A K^(1/3) L^(2/3)

    Arguments
        A : total factor productivity, A-bar
        K : capital
        L : labor
    Returns
        output, Y
    """
    # `return` gives back the result; `**` means "to the power of"
    return A * K ** (1 / 3) * L ** (2 / 3)
```

### Checking the key results

```python
# kind: model
# Step 1: the factor shares, from marginal products. A marginal product is the
# extra output from a tiny extra input, divided by that input. With `step = 1e-6`
# (0.000001) the ratio `(Y_more - Y) / step` is very close to the exact derivative.
A, K, L, step = 1.0, 8.0, 1.0, 1e-6
Y = production(A, K, L)
MPK = (production(A, K + step, L) - Y) / step   # extra output from a bit more capital
MPL = (production(A, K, L + step) - Y) / step   # extra output from a bit more labor
# An f-string, f"... {value:.4f}", puts a value into the text;
# ":.4f" means "four decimals".
print(f"Capital share r K / Y = {MPK * K / Y:.4f}   (theory: 1/3 = {1 / 3:.4f})")
print(f"Labor share   w L / Y = {MPL * L / Y:.4f}   (theory: 2/3 = {2 / 3:.4f})")

# Step 2: a made-up poor country: TFP half of the rich one, capital per person 1/27
ratio_tfp, ratio_k = 0.5, 1 / 27
# the income ratio from equation (2), and then directly from the production function
print(f"Equation (2): y1/y2 = {ratio_tfp:.2f} x {ratio_k ** (1 / 3):.3f} = {ratio_tfp * ratio_k ** (1 / 3):.3f}")
print(f"Direct:       y1/y2 = {production(0.5, 1 / 27, 1) / production(1, 1, 1):.3f}")
```

```python
# kind: model
# Step 1: Islandia's investment rate, depreciation rate and TFP
s, d, A = 0.25, 0.05, 1.0
k = 1.0                                            # start far below the steady state

# Step 2: apply the capital equation once a year. `range(300)` counts 0, 1, ..., 299,
# so the `for` loop runs its indented lines 300 times.
for year in range(300):
    k = k + s * A * k ** (1 / 3) - d * k   # new k = old k + investment - depreciation
y_star = (s / d) ** (1 / 2) * A ** (3 / 2)         # equation (3)
print(f"After 300 years: y = {A * k ** (1 / 3):.4f};   equation (3): y* = {y_star:.4f}")

# Step 3: the growth rate of k in two ways, with capital at 50%, 90% and 120% of k*;
# ":.0%" shows a share as a percentage, ":+.2f" adds the sign
k_star = (s * A / d) ** (3 / 2)
for share in (0.5, 0.9, 1.2):
    k = share * k_star
    direct = (s * A * k ** (1 / 3) - d * k) / k    # net investment / k
    formula = d * ((k_star / k) ** (2 / 3) - 1)    # equation (4)
    print(f"k = {share:.0%} of k*: growth of k {100 * direct:+.2f}% (direct), {100 * formula:+.2f}% (equation 4)")
```

```python
# kind: model
# Step 1: the parameters, and a stock of ideas twice its long-run stock A* = z ell N / n
gamma, z, ell, n = 0.5, 0.01, 0.1, 0.02
N = 100.0
A = 2 * z * ell * N / n

# Step 2: 400 years of research. `np.log(a / b)` is the natural logarithm, so
# `100 * np.log(y_next / y)` is the growth rate in percent, measured as in Chapter 3.
# `if year in (1, 50, 400)` is true only in those years, so we print three of them.
for year in range(1, 401):
    A_next = A + z * ell * N                       # each researcher adds z new ideas
    y, y_next = A ** gamma * (1 - ell), A_next ** gamma * (1 - ell)     # equation (5)
    if year in (1, 50, 400):
        print(f"Year {year:3d}: growth of A {100 * np.log(A_next / A):.2f}%, "
              f"growth of y {100 * np.log(y_next / y):.2f}%")
    A, N = A_next, (1 + n) * N                     # next year: more ideas, more people

# Step 3: the growth rules of equation (6). Yearly growth rates and the growth
# rules agree only approximately, so the last digit can differ.
print(f"Theory: g_A* = n = {100 * n:.2f}%,  g_y* = gamma n = {100 * gamma * n:.2f}%   (equation 6)")
```

```python
# kind: model
# Step 1: the parameters; K/Y starts near 1, below its long-run value
gamma, z, ell, n, s, d = 0.5, 0.01, 0.1, 0.02, 0.2, 0.05
N, K = 100.0, 300.0
A = z * ell * N / n                                # ideas start on their long-run path

# Step 2: 500 years of the combined model, one year at a time
for year in range(1, 501):
    # output this year, and next year's capital, ideas and population
    Y = A ** gamma * K ** (1 / 3) * ((1 - ell) * N) ** (2 / 3)
    K_next, A_next, N_next = K + s * Y - d * K, A + z * ell * N, (1 + n) * N
    Y_next = A_next ** gamma * K_next ** (1 / 3) * ((1 - ell) * N_next) ** (2 / 3)
    # the growth rate of income per person, Y / N, in percent
    g_y = 100 * np.log((Y_next / N_next) / (Y / N))
    if year in (1, 20, 100, 500):
        print(f"Year {year:3d}: growth of y {g_y:.3f}%,  K/Y = {K / Y:.3f}")
    K, A, N = K_next, A_next, N_next

# Step 3: compare with equation (7) and the ratio inside equation (8);
# g_Y is the growth of total output in the last year
g_Y = Y_next / Y - 1
print(f"Theory: g_y* = 1.5 gamma n = {100 * 1.5 * gamma * n:.3f}%   (equation 7),  "
      f"K/Y = s / (g_Y + d) = {s / (g_Y + d):.3f}")
```

```python
# kind: model
# Step 1: the labor market, starting with high unemployment
s_job, f_job, L = 0.02, 0.3, 100.0                 # job-losing and job-finding rates
U = 20.0                                           # start with 20 percent unemployment
for year in range(100):
    E = L - U
    U = U + s_job * E - f_job * U                  # the flows into and out of the pool
print(f"Simulated unemployment rate {100 * U / L:.3f}%;  equation (10): {100 * s_job / (s_job + f_job):.3f}%")

# Step 2: money grows 7%, real GDP 3%, and velocity stays constant
g_M, g_Y, V = 0.07, 0.03, 2.0
M0, Y0 = 100.0, 200.0
P_now = M0 * V / Y0                                # quantity equation, this year
P_next = M0 * (1 + g_M) * V / (Y0 * (1 + g_Y))     # and next year
print(f"Inflation: {100 * np.log(P_next / P_now):.2f}% (log growth of P);  "
      f"equation (11): {100 * (np.log(1 + g_M) - np.log(1 + g_Y)):.2f}% (log growth of M minus Y)")
```

```python
# kind: model
# Step 1: the spending shares; they add up to exactly 1, so a = 0
a_c, a_i, a_g, a_ex, a_im = 0.60, 0.17, 0.20, 0.12, 0.09
b, r_bar, Y_bar = 2.0, 0.02, 100.0

# Step 2: for three real interest rates, add up the spending parts and compare
for R in (0.01, 0.03, 0.05):
    C, G, EX, IM = a_c * Y_bar, a_g * Y_bar, a_ex * Y_bar, a_im * Y_bar
    I = (a_i - b * (R - r_bar)) * Y_bar            # investment falls when R rises
    Y = C + I + G + EX - IM                        # GDP = C + I + G + EX - IM
    a = a_c + a_i + a_g + a_ex - a_im - 1          # a-bar of equation (13)
    print(f"R = {100 * R:.0f}%: direct Y~ = {100 * (Y - Y_bar) / Y_bar:+.1f}%,  "
          f"equation (13): {100 * (a - b * (R - r_bar)):+.1f}%")
```

```python
# kind: model
# Step 1: the parameters, with inflation and output in percent
nu, b, m, target = 0.5, 1.0, 0.5, 2.0
pi_last, lost = 6.0, 0.0                           # 6% inflation under the old target

# Step 2: a loop inside a loop. For every year, the inner `for` repeats the guess
# 100 times, and each round brings it closer to the point where AS and AD cross.
for year in range(1, 41):
    guess = pi_last
    for round_ in range(100):
        Y_tilde = -b * m * (guess - target)        # AD curve, equation (15), with a = 0
        guess = pi_last + nu * Y_tilde             # AS curve, with o = 0
    formula = target + (pi_last - target) / (1 + nu * b * m)    # equation (16)
    if year <= 3:
        print(f"Year {year}: inflation {guess:.4f}% (AS = AD),  {formula:.4f}% (equation 16),  Y~ = {Y_tilde:.2f}%")
    # add up the output lost, and move on to next year
    lost = lost - Y_tilde
    pi_last = guess

# Step 3: the sacrifice ratio, compared with 1/nu
print(f"Output lost per point of disinflation: {lost / (6.0 - target):.3f};  1/nu = {1 / nu:.3f}")
```

```python
# kind: model
# Step 1: the household's plans. `np.linspace(a, b, n)` makes n evenly spaced
# numbers from a to b; arithmetic on an array works on every element at once.
beta, R, y_today, y_future = 0.95, 0.04, 10.0, 5.0
X = y_today + y_future / (1 + R)                    # lifetime wealth
c_today = np.linspace(0.01, X - 0.01, 100001)       # every plan the budget allows
c_future = (X - c_today) * (1 + R)
utility = np.log(c_today) + beta * np.log(c_future)
# `np.argmax` gives the position of the largest element: the best plan
best = np.argmax(utility)
print(f"Best plan found: c_today = {c_today[best]:.3f};  formula X/(1+beta) = {X / (1 + beta):.3f}")
print(f"c_future / c_today = {c_future[best] / c_today[best]:.4f};  equation (17): beta(1+R) = {beta * (1 + R):.4f}")

# Step 2: the firm's capital stock, where the marginal product equals the user cost
R, d, gain, A, L = 0.02, 0.08, 0.0, 1.0, 1.0
uc = R + d - gain                                   # user cost, equation (18)
K = L * (A / (3 * uc)) ** (3 / 2)                   # solves (1/3) A (L/K)^(2/3) = uc
MPK = (production(A, K + 1e-6, L) - production(A, K, L)) / 1e-6
print(f"MPK at that K = {MPK:.4f} = user cost {uc:.4f};  K/Y = {K / production(A, K, L):.3f} = 1/(3 uc) = {1 / (3 * uc):.3f}")
```

```python
# kind: model
# Step 1: the debt-GDP ratio, with the interest rate, nominal GDP growth and the
# deficit as a share of GDP
i, g_Y, deficit = 0.03, 0.05, 0.02
b = 0.4                                             # debt starts at 40% of GDP
for year in range(400):
    # old debt grows with interest, GDP grows with g_Y, and the deficit adds new debt
    b = (1 + i) / (1 + g_Y) * b + deficit / (1 + g_Y)
print(f"Debt-GDP ratio after 400 years: {b:.3f};  b* = deficit / (g_Y - i) = {deficit / (g_Y - i):.3f}")

# Step 2: the budget constraint (19); T2 is the tax that repays all debt in period 2
B1, G1, T1, G2 = 10.0, 20.0, 18.0, 20.0
T2 = (1 + i) * ((1 + i) * B1 + G1 - T1) + G2
print(f"Equation (19): left {G1 + G2 / (1 + i) + (1 + i) * B1:.3f},  right {T1 + T2 / (1 + i):.3f}")

# Step 3: net exports equal saving minus investment, equation (20)
Y, C, I, G, T = 100.0, 65.0, 20.0, 18.0, 16.0
NX = Y - C - I - G
S = (Y - T - C) + (T - G)                           # private plus government saving
print(f"Equation (20): NX = {NX:.1f},  S - I = {S - I:.1f}")

# Step 4: purchasing power parity. E = P^w / P, with both prices starting at 1;
# then one year of inflation at home and abroad
pi_home, pi_world = 0.05, 0.02
E_now = 1.0
E_next = (1 + pi_world) / (1 + pi_home)
print(f"Change in E: {100 * np.log(E_next / E_now):.2f}% (log);  pi^w - pi = {100 * (pi_world - pi_home):.2f}%")
```

## Lesson 1: Capital, skills, hours and ideas set living standards

```python
# kind: model
# Lesson 1's data: actual income, the capital-only prediction and TFP, U.S. = 1
# Step 1: two files from Chapter 4
predicted = pd.read_csv(DATA_URL + "fig4-5.csv")   # actual and capital-only prediction
tfp = pd.read_csv(DATA_URL + "fig4-7.csv")         # implied TFP, A-bar
# Step 2: `a.merge(b, on=[...])` joins two tables row by row, matching the columns
# listed in `on`; both tables have one row per country, so the result does too
countries = predicted.merge(tfp, on=["iso3", "country", "gdp_pc_rel_2023"])
# Step 3: drop Venezuela. Its 2023 GDP per person in the PWT is not plausible
# (Chapter 4): hyperinflation broke the price data
countries = countries[countries.iso3 != "VEN"]
countries.head()
```

```python
# kind: model
# The ten poorest countries on average, and China, relative to the United States
# Step 1: `nsmallest(10, column)` keeps the ten rows with the smallest values;
# the capital-only prediction is k^(1/3) and TFP is A-bar
poorest = countries.nsmallest(10, "gdp_pc_rel_2023")
print(f"The ten poorest of {len(countries)} countries, on average (U.S. = 1):")
print(f"  actual GDP per person         {poorest.gdp_pc_rel_2023.mean():.3f}")
print(f"  predicted from capital alone  {poorest.pred_gdp_pc_2023.mean():.3f}")
print(f"  TFP                           {poorest.tfp_2023.mean():.3f}")
# Step 2: China's row: actual income = capital-only prediction * TFP
china = countries[countries.country == "China"]
china[["country", "gdp_pc_rel_2023", "pred_gdp_pc_2023", "tfp_2023"]]
```

```python
# kind: model
# Your turn: try it here

```

## Lesson 2: Transition dynamics explain differences in growth rates

```python
# kind: model
# Lesson 2's data: GDP per person in the Maddison panel, in 2022 dollars
maddison = pd.read_csv(DATA_URL + "maddison_panel.csv")
# `pivot(index="year", columns="country", values="gdppc")` reshapes the long table
# (one row per country and year) into a wide one: one row per year and one column
# per country
gdppc = maddison.pivot(index="year", columns="country", values="gdppc")
gdppc.loc[[1870, 1950, 2000, 2022], ["United States", "United Kingdom", "Japan"]]
```

```python
# kind: model
def growth_rate(y, start, end):
    """Average annual growth rate, in percent, as in Chapter 3.

    g = 100 ln(y_end / y_start) / (end - start)

    Arguments
        y     : a series with the years as labels (GDP per person, an index, ...)
        start : the first year
        end   : the last year
    Returns
        the average annual growth rate, in percent
    """
    return 100 * np.log(y.loc[end] / y.loc[start]) / (end - start)


# The long run: the United States and the United Kingdom since 1870
for country in ["United States", "United Kingdom"]:
    print(f"{country}: {growth_rate(gdppc[country], 1870, 2022):.1f}"
          " percent a year, 1870–2022")
# Japan's catch-up: Japan and the United States from 1950 to 2000
for country in ["Japan", "United States"]:
    print(f"{country}: {growth_rate(gdppc[country], 1950, 2000):.1f}"
          " percent a year, 1950–2000")
```

```python
# kind: model
# Japan's income as a share of U.S. income, every year since 1950.
# `reset_index(name="ratio")` turns the years into a column, next to the ratio
ratio = (gdppc["Japan"] / gdppc["United States"]).loc[1950:].reset_index(name="ratio")
# the first year, the peak (`idxmax` gives the row of the largest value) and 2022
print(f"1950: {ratio.ratio.iloc[0]:.2f}   peak: {ratio.ratio.max():.2f} in "
      f"{ratio.year[ratio.ratio.idxmax()]}   2022: {ratio.ratio.iloc[-1]:.2f}")
```

### Fig. 1: Income relative to the United States since 1950

```python
# kind: drawing
# @title Drawing code: Fig. 1, the palette of country colors
# too pale on white
LIGHT = {"#F7E1A0", "#E2E2E2", "#FBE426", "#16FF32", "#1CFFCE", "#2ED9FF"}
# 44 colors from two of Plotly's palettes
PALETTE = []
for c in px.colors.qualitative.Dark24 + px.colors.qualitative.Alphabet:
    if c not in LIGHT and c != "#2E91E5":
        PALETTE.append(c)
PALETTE.append("#2E91E5")              # too close to the book's U.S. blue: used last
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, a color for every economy
def group_colors(names, groups, fixed=None):
    """Give each country a color that no other country in its groups uses.

    As far as the palette allows: when every color is taken, the country gets the one
    that its groups use least.

    Arguments
        names  : the countries to color, one at a time
        groups : the lists of countries shown together (the website's menu views)
        fixed  : {country: color} for the book's countries, or None
    Returns
        a dictionary {country: color}
    """
    # start from a copy of the fixed colors (or an empty dictionary)
    colors = dict(fixed or {})
    for name in names:
        if name in colors:
            continue                    # `continue` skips to the next country
        # Step 1: the list `used` collects the colors of the countries shown with it
        used = []
        for group in groups:
            for other in group:
                if name in group and other in colors:
                    used.append(colors[other])
        # Step 2: the palette colors not in `used`; best of all, one no country has yet
        free, unused = [], []
        for c in PALETTE:
            if c not in used:
                free.append(c)
                if c not in colors.values():
                    unused.append(c)
        # Step 3: no free color: the one `used` counts least often (`.count`),
        # searching from the end of the palette (`reversed`)
        least = PALETTE[-1]
        for c in reversed(PALETTE):
            if used.count(c) < used.count(least):
                least = c
        # the first of: an unused color, a free one, the least used one
        colors[name] = (unused + free + [least])[0]
    return colors
```

```python
# kind: model
# Each economy's GDP per person relative to the United States, every year since 1950
# Step 1: one row per year and one column per economy, as for `gdppc` above
maddison_world = pd.read_csv(DATA_URL + "maddison_world.csv")
world_gdppc = maddison_world.pivot(index="year", columns="country", values="gdppc")
# Step 2: `table.div(series, axis=0)` divides every column of a table by the same
# series, row by row (here year by year): each economy / U.S.
relative = world_gdppc.div(world_gdppc["United States"], axis=0).loc[1950:]
relative = relative.drop(columns="United States").round(4)
print(f"{relative.shape[1]} economies; "
      f"Japan in 2022: {relative.loc[2022, 'Japan']:.2f}")
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, the menu groups and the colors
# Step 0: the charts call Bolivia "Bolivia" (its Maddison name is longer)
BOLIVIA_NAME = {"Bolivia (Plurinational State of)": "Bolivia"}
maddison_world["country"] = maddison_world.country.replace(BOLIVIA_NAME)
relative = relative.rename(columns=BOLIVIA_NAME)
# Step 1: the groups of the website menu. `MENU_GROUPS` is a dictionary of lists:
# each key is a group's name in the menu, and its value lists the economies
MENU_GROUPS = {
    "Textbook: Japan": ["Japan"],
    "Catching up": [
        "Japan",
        "Republic of Korea",
        "Taiwan, Province of China",
        "China",
        "Singapore",
        "Ireland",
    ],
    "Falling behind": [
        "Argentina",
        "Venezuela (Bolivarian Republic of)",
        "South Africa",
        "Jamaica",
        "Haiti",
    ],
}
# Step 2: then one group per region, with the economies of that region
for region in sorted(maddison_world.region.unique()):
    MENU_GROUPS[region] = list(
        maddison_world[maddison_world.region == region].country.unique()
    )
# Step 3: a color for every economy. `MENU_GROUPS.values()` gives the lists, and
# Japan keeps the textbook's color
COLORS = group_colors(relative.columns, MENU_GROUPS.values(), {"Japan": TEAL})
# Step 4: Bolivia's line comes last, so its legend entry follows the other economies
others = [name for name in relative.columns if name != "Bolivia"]
relative = relative[others + ["Bolivia"]]
```

```python
# kind: model
def catch_up_title(countries):
    """The readout of the Lesson 2 chart, used as its title.

    One economy: its path in detail (first year, peak, last year). Several: the
    first and last values of the first two, and how many more there are.

    Arguments
        countries : the names of the chosen economies (columns of `relative`)
    Returns
        the title text
    """
    # Step 1: one economy: its first value, its peak and its last value.
    # `.dropna()` drops the years with no data; `idxmax` gives the year of the peak
    if len(countries) == 1:
        path = relative[countries[0]].dropna()
        return (
            f"{countries[0]}: {path.iloc[0]:.2f} of U.S. income in {path.index[0]}, "
            f"peak {path.max():.2f} in {path.idxmax()}, "
            f"{path.iloc[-1]:.2f} in {path.index[-1]}"
        )
    # Step 2: several: the first and last values of the first two economies
    names = []
    for name in countries[:2]:
        path = relative[name].dropna()
        names.append(f"{name} {path.iloc[0]:.2f} → {path.iloc[-1]:.2f}")
    # Step 3: count the rest. `a if test else b` gives a when the test is true and
    # b otherwise
    more = f" + {len(countries) - 2} more" if len(countries) > 2 else ""
    return "U.S. = 1, first year → 2022: " + ", ".join(names) + more
```

```python
# kind: drawing
# @title Drawing code: Fig. 1, income relative to the United States
def catch_up_chart(countries=("Japan",)):
    """GDP per person relative to the United States since 1950, for any economies.

    Draws Fig. 1 (inspired by the discussion in Chapter 21 of Jones), from the
    Maddison data.

    Arguments
        countries : the names of the economies to draw (columns of `relative`)
    Returns
        a Plotly figure
    """
    # nothing chosen: an empty chart that says so
    if len(countries) == 0:
        return go.Figure(layout=dict(title="Choose at least one economy"))
    # Step 1: a long table, one row per economy and year. `melt` stacks the
    # columns of the chosen economies into one column, `ratio`
    long = relative[list(countries)].reset_index().melt(
        id_vars="year", var_name="country", value_name="ratio"
    )
    # Step 2: one line per economy, each in its own color
    fig = px.line(
        long,
        x="year",
        y="ratio",
        color="country",
        hover_name="country",
        color_discrete_map=COLORS,
        labels={"year": "Year", "ratio": "GDP per person, U.S. = 1"},
        title=catch_up_title(countries),    # the readout of the chosen economies
    )
    fig.update_traces(line_width=3)
    # Step 3: the dashed line: the textbook's steady-state guess for Japan
    if "Japan" in countries:
        fig.add_hline(
            y=0.75,
            line_dash="dash",
            line_color=GRAY,
            annotation_position="top left",
            annotation_text="0.75, the textbook's steady-state guess for Japan",
        )
    # Step 4: keep the textbook's scale when everything fits
    if long.ratio.max() <= 1.05:
        fig.update_yaxes(range=[0, 1.05], tickvals=[0.2, 0.4, 0.6, 0.8, 1])
    fig.update_layout(legend_title_text="")
    return fig
```

```python
# kind: widget
# Fig. 1 with a picker. `SelectMultiple` is a list from which you choose several
# items: hold Ctrl (Cmd on a Mac) and click
interact(
    catch_up_chart,
    countries=SelectMultiple(options=list(relative.columns), value=["Japan"], rows=8,
                             description="economies", style=WIDE),
);
```

```python
# kind: website
# @title Website version: every economy relative to the U.S., one group at a time
# Step 1: the chart with every economy; no "1950" next to the "0" in the corner
fig = catch_up_chart(tuple(relative.columns))
fig.update_xaxes(tickvals=[1960, 1970, 1980, 1990, 2000, 2010, 2020])
# Step 2: a menu that shows one group at a time, Japan first (helper in Setup)
group_menu(
    fig,
    MENU_GROUPS,
    "Textbook: Japan",
    "GDP per person relative to the U.S. since 1950: choose a group",
)
# Step 3: Bolivia waits in the legend of every group (hide_bolivia)
hide_bolivia(fig)
```

```python
# kind: model
# Your turn: try it here

```

## Lesson 3: In the long run, money drives inflation and real forces drive output

```python
# kind: model
# Lesson 3's data: money growth and inflation, 1990-2025, one row per economy
world = pd.read_csv(DATA_URL + "fig8-4.csv")
columns = ["country", "money_growth_1990_2025", "inflation_1990_2025"]
# six economies, from low to very high inflation; `isin` keeps the rows whose
# country code is in the list
world[world.iso3.isin(["JPN", "CHE", "USA", "TUR", "ARG", "BRA"])][columns]
```

```python
# kind: model
# The quantity theory across economies: how close are money growth and inflation?
g_M, pi = world.money_growth_1990_2025, world.inflation_1990_2025
# the correlation of the logs (`np.log10`), the numbers behind a ratio scale
print(f"Correlation of the logs of money growth and inflation: "
      f"{np.log10(g_M).corr(np.log10(pi)):.2f}")
# the median economy: half of the economies are above it, half below
print(f"Median economy: money growth {g_M.median():.1f} percent, "
      f"inflation {pi.median():.1f} percent")
```

```python
# kind: model
# Your turn: try it here

```

## Lesson 4: In the short run, there is a trade-off between inflation and output

### Fig. 2: The U.S. Phillips curve

```python
# kind: model
# The Phillips curve in U.S. data: the change in inflation against short-run output
# Step 1: the U.S. output gap and CPI inflation, in percent (the Chapter 13 file)
us = pd.read_csv(DATA_URL + "fig13-17.csv")
# Step 2: the change in inflation, Delta pi_t = pi_t - pi_(t-1). `.diff()` subtracts
# the previous row from each row; the first year has no previous year and becomes
# empty (`NaN`)
us["change"] = us.inflation.diff()
us = us.dropna()                     # drop 1960, which has no previous year
# Step 3: `np.polyfit(x, y, 1)` fits a straight line y = a + b x by least squares
# and returns the slope b first: here b is nu-bar of equation (14)
slope, intercept = np.polyfit(us.output_gap, us.change, 1)
print(f"Estimated slope ν = {slope:.2f}, intercept {intercept:.2f}, "
      f"from {len(us)} years ({us.year.min()}–{us.year.max()})")
```

```python
# kind: drawing
# @title Drawing code: Fig. 2, the U.S. Phillips curve
# Step 1: one point per year; `trendline="ols"` adds the least-squares line
fig = px.scatter(
    us,
    x="output_gap",
    y="change",
    hover_name="year",
    trendline="ols",
    labels={
        "output_gap": "Short-run output, Ỹ (percent)",
        "change": "Change in inflation, Δπ (points)",
    },
    title=(
        "Inflation tends to rise in booms and fall in slumps "
        f"(slope ν = {slope:.2f})"
    ),
)
# Step 2: teal points, and a blue line (the trace drawn with lines)
fig.update_traces(marker=dict(color=TEAL, size=8))
fig.update_traces(line=dict(color=BLUE, width=3), selector=dict(mode="lines"))
# Step 3: Bolivia's points, a click away in the legend and out of the U.S. line.
# They start in 1988, after the 1984-86 hyperinflation, whose swings of
# thousands of points would hide every other point
bolivia = pd.read_csv(DATA_URL + "bolivia.csv").pivot(
    index="date",
    columns="series",
    values="value",
)
bolivia["change"] = bolivia.inflation.diff()
bolivia = bolivia.loc[1988:]
fig.add_scatter(
    x=bolivia.output_gap,
    y=bolivia.change,
    mode="markers",
    name="Bolivia (gap estimated by the book)",
    meta="BOL",
    visible="legendonly",
    text=bolivia.index,
    hovertemplate="Bolivia %{text}: Ỹ %{x:.1f}, Δπ %{y:.1f}<extra></extra>",
    marker=dict(color="#c0392b", size=8),
)
# the legend (Bolivia's points only) sits inside the plot, in the empty top-left
# corner, so the plot keeps its width
fig.update_layout(
    legend=dict(x=0.01, y=0.99, xanchor="left", yanchor="top", bgcolor="rgba(0,0,0,0)")
)
fig.show()
```

```python
# kind: model
# Your turn: try it here

```

## Lesson 5: A credible central bank stabilizes output as well as inflation

```python
# kind: model
# The sacrifice ratio of the Volcker disinflation, from the same U.S. file.
# The year is the row label, so that `annual.loc[1980:1985]` picks years
annual = pd.read_csv(DATA_URL + "fig13-17.csv").set_index("year")


def sacrifice_ratio(start, end):
    """The sacrifice ratio of a disinflation between two years (Chapter 13).

    Output lost (the sum of the negative values of Y-tilde) per point of lower
    inflation.

    Arguments
        start : the first year
        end   : the last year
    Returns
        lost, fall, ratio : the output lost (percent of a year's potential GDP),
        the fall in inflation (points) and lost / fall
    """
    # Step 1: `.clip(upper=0)` replaces every positive number by 0, so that only
    # the years below potential count as losses
    lost = -annual.loc[start:end, "output_gap"].clip(upper=0).sum()
    # Step 2: the fall in inflation from the first to the last year
    fall = annual.loc[start, "inflation"] - annual.loc[end, "inflation"]
    # a function can `return` several values at once, separated by commas
    return lost, fall, lost / fall


# The Volcker disinflation, 1980-1985, and average inflation before and after
lost, fall, ratio_v = sacrifice_ratio(1980, 1985)
print(f"1980–1985: inflation fell by {fall:.1f} points; "
      f"output lost {lost:.1f} percent of a year's potential GDP")
print(f"Sacrifice ratio: {ratio_v:.1f} percent of output per point of inflation")
print(f"Average inflation 1970–1989: "
      f"{annual.loc[1970:1989, 'inflation'].mean():.1f}%;  "
      f"1993–2019: {annual.loc[1993:2019, 'inflation'].mean():.1f}%")
```

```python
# kind: model
# Your turn: try it here

```

## Open questions at the frontier

```python
# kind: model
# The U.S. productivity slowdown: growth before and after 2003 (BLS indexes)
bls = pd.read_csv(DATA_URL + "growth_accounting.csv").set_index("year")  # 2017 = 100
# average annual growth of output per hour and of TFP, with `growth_rate` (Lesson 2)
for start, end in [(1995, 2003), (2003, 2025)]:
    print(f"{start}–{end}: output per hour "
          f"{growth_rate(bls.output_per_hour, start, end):.1f}% a year, "
          f"TFP {growth_rate(bls.tfp, start, end):.1f}% a year")
```

```python
# kind: model
# Your turn: try it here

```

## Concluding remarks
