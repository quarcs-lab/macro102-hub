<!-- D. Growth and Development Accounting — from "Intermediate Macroeconomics: An Interactive Python Approach" by Carlos Mendez, https://quarcs-lab.github.io/macro102-site/ (CC BY-NC 4.0). Web page: https://quarcs-lab.github.io/macro102-site/notebooks/appD-growth-and-development-accounting.html -->

# D. Growth and Development Accounting

## Learning goals

Two simple questions sit behind much of growth economics. Why did an economy grow as fast as it did? And why
is one economy so much richer than another? **Growth accounting** answers the first question, and
**development accounting** answers the second. Both split output into a part explained by measured inputs
(physical capital, workers, hours, schooling) and a part that is left over, total factor productivity (TFP).
This appendix applies both methods to the **Penn World Table**, for any economies you choose. By the end of
it you will be able to:

- explain what the Penn World Table is, find the variables that the two methods need, and load them in
  Python, both from the official file and from the library of this book;
- **derive** the growth accounting equation from a Cobb–Douglas production function, and compute the
  contributions of capital, labour and TFP to GDP growth for every year since 1990;
- **derive** the development accounting equation in its capital–output form, and split each economy's income
  gap with the United States into TFP, physical capital and human capital;
- measure how much of the differences in income across countries the inputs can explain, with the
  "success" measure of development accounting;
- test how the answers change with the capital share, the measure of labour, country labour shares and
  natural-resource rents;
- do all of this for any list of countries with **pymacro102**, the Python library of this book, and check its
  results by hand with a few lines of pandas.

The appendix builds on the production model of
[Chapter 4](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html), which does
a first development accounting exercise with physical capital only, and on the growth accounting of
[Chapter 6](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html), which uses U.S.
data. The growth rules it uses are reviewed in
[Appendix C.5](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html#c.5-growth-rates-and-the-growth-rules).

## A map of the appendix

| Section | What you do | Builds on |
|---|---|---|
| D.1 | Two questions, two methods | Chapters 4 and 6 |
| D.2 | Set up, and choose your countries | Appendix A |
| D.3 | Meet the Penn World Table and load it | Chapter 3 |
| D.4 | Derive the growth accounting equation | Chapter 6, Appendix C.5 |
| D.5 | Growth accounting for one economy, step by step | — |
| D.6 | Growth accounting for your countries | — |
| D.7 | Averages over periods and decades | — |
| D.8 | Derive the development accounting equation | Chapter 4 |
| D.9 | Development accounting for your countries | — |
| D.10 | How much do inputs explain? | — |
| D.11 | Robustness: hours, labour shares, natural resources | — |
| D.12 | Go further | — |

The growth accounting of Sections D.4 to D.7 follows the method of the
[Growth Atlas](https://growthatlas.org/#/method), a study companion built on Penn World Table 11.0. The
development accounting of Sections D.8 to D.11 follows the code of Julieta Caunedo's
[STEG lecture on income accounting](https://github.com/julicaunedo/STEG_Lecture2), which we translate from
Stata to Python.

## D.1 Two questions, two methods

Both methods start from the same production function, the one of Chapters 4 to 6:

$$
Y = A K^{\alpha} L^{1-\alpha}, \qquad 0 < \alpha < 1. \tag{1}
$$

Output $Y$ is made with physical capital $K$ and labour $L$, and $A$ is total factor productivity: how
efficiently the economy turns its inputs into output. The exponent $\alpha$ is the capital share. We can
measure $Y$, $K$ and $L$ in national data, but not $A$. Both methods therefore find $A$ the same way: as the
part of output that the measured inputs do not explain, the **residual**.

| | Growth accounting | Development accounting |
|---|---|---|
| Question | Why did *this* economy grow? | Why is *this* economy poorer than the United States? |
| Compares | one economy with itself, year after year | many economies with each other, in one year |
| Works with | growth rates of total GDP, capital and labour | levels of output per worker, capital and schooling |
| Main result | contributions of capital, labour and TFP to GDP growth, in percentage points | the share of the income gap due to TFP, physical capital and human capital |
| Sections | D.4 to D.7 | D.8 to D.11 |

Both methods are **accounting**, not explanation. They tell us *where* growth and income differences appear
in equation (1), not *why* an economy invested more, schooled its workers longer, or used its inputs more
efficiently. The models of Chapters 5 and 6 answer those questions.

## D.2 Setup

Both methods are ready to use in [pymacro102](https://quarcs-lab.github.io/pymacro102/), the Python library of this book. You do not have to
write their functions. This appendix calls them, and it also does the main calculations by hand, so you can see what
happens inside. The first time that a function appears, its name is a link to its own page in the documentation.

Run this cell once, before anything else. It installs the library and loads it with the short name `pm`.

```python
%pip install -q "git+https://github.com/quarcs-lab/pymacro102@da913d0ebaf4a6d0906b6f71d6a6af66a7dc2011"

import numpy as np              # logarithms
import pandas as pd             # data tables
import pymacro102 as pm         # the models, the data and the figures of this book
```

### Choose your countries

Most charts of this appendix are drawn for a list of economies that **you** choose. Write their English names, such as
`"South Korea"`, in the list below. To use other economies, change the list and choose *Runtime → Run all* again.
Section D.3 prints the names of all 185 economies.

```python
countries = ["United States", "Mexico", "China", "India", "South Korea", "Nigeria"]   # your economies: change them!
```

The functions use the capital share $\alpha = 0.33$ and, for growth, the years 1990 to 2023. To change them, write another
`alpha`, `start` or `end` in the parentheses.

## D.3 The Penn World Table

The **Penn World Table** (PWT) is a database of national accounts for 185 economies since 1950, built at the
Groningen Growth and Development Centre of the University of Groningen (Feenstra, Inklaar and Timmer 2015).
It is the standard source for growth and development accounting, for two reasons:

- it makes output **comparable across countries**: GDP is converted with purchasing power parities (PPPs),
  so a dollar buys the same basket of goods everywhere, as Chapter 3 explains;
- it provides the **inputs** of the production function: capital stocks built from past investment, the
  number of workers, their hours, and an index of their schooling.

We use version 11.0, released in 2025, which covers 1950 to 2023 with prices of 2021. These are the variables
we need:

| Variable | Name in the library | What it measures | Unit | Used in |
|---|---|---|---|---|
| `rgdpna` | `gdp` | real GDP at constant national prices | million 2021 US$ | growth accounting |
| `rnna` | `capital` | capital stock at constant national prices | million 2021 US$ | growth accounting |
| `emp` | `workers` | persons engaged (workers) | millions | both |
| `avh` | `hours` | average hours worked per worker in a year | hours | both |
| `hc` | `human_capital` | human capital index, from years of schooling and the return to schooling | index | both |
| `rgdpo` | `output` | real GDP at chained PPPs, output side | million 2021 US$ | development accounting |
| `cgdpo` | `output_now` | GDP at current PPPs, output side | million 2021 US$ | development accounting |
| `cn` | `capital_now` | capital stock at current PPPs | million 2021 US$ | development accounting |
| `labsh` | `labor_share` | share of labour income in GDP | share (percent in the library) | Section D.11 |

Why two kinds of GDP? PWT recommends the **national-price** series (`rgdpna`, `rnna`) to compare growth rates
over time within one economy, and the **PPP** series (`rgdpo`, `cgdpo`, `cn`) to compare levels across
economies in one year. Growth accounting needs the first kind, development accounting the second.

### Download the official file

The official data are a Stata file, `pwt110.dta` (about 4 MB), on the DataverseNL repository. pandas reads
it straight from the web with `pd.read_stata`. The cell below downloads it and prints its size.

```python
PWT_URL = "https://dataverse.nl/api/access/datafile/554030"   # pwt110.dta, doi:10.34894/FABVLR
try:
    official = pd.read_stata(PWT_URL)
    print("Official PWT 11.0:", official.shape[0], "rows and", official.shape[1], "columns")
    print("Years:", official["year"].min(), "to", official["year"].max())
except Exception as error:
    official = None
    print("The download did not work (", error, "). The rest of the notebook does not need it.")
```

> **Python note.** `try:` runs a block of code, and `except` catches an error instead of stopping the
> notebook. We use it here because the download depends on an outside server.

The full file has 51 columns. The library holds the variables of the table above, from 1970 to 2023, in a small table
named `"accounting"`, and `labor_share` in its large table `"countries"`. The function
[`pm.data`](https://quarcs-lab.github.io/pymacro102/reference/data.html) opens these tables. Every number is unchanged, except for
rounding to five significant digits. We load the table and check that it agrees with the official file.

```python
pwt = pm.data("accounting")
print(len(pwt), "rows,", pwt.country.nunique(), "economies,", pwt.year.min(), "to", pwt.year.max())
pwt.head()
```

```python
# Check: the table of the library and the official file agree (up to the rounding)
if official is not None:
    both = pwt.merge(official, left_on=["code", "year"], right_on=["countrycode", "year"])
    print(f"Largest relative difference in real GDP: {(both.gdp / both.rgdpna - 1).abs().max():.1e}")
```

The names of all economies are in the column `country`. We print them so you can choose your countries.

```python
print(", ".join(pwt.country.unique()))
```

### Fig. 1: Which data exist, and when?

**Goal.** Before any analysis, look at the coverage of the data. Not every economy has every variable in every
year, and the gaps decide which economies we can compare.

The function [`pm.facts.data_coverage`](https://quarcs-lab.github.io/pymacro102/facts/data_coverage.html) counts the economies with a
number, for each variable and each year, and the command [`plot`](https://quarcs-lab.github.io/pymacro102/reference/command-plot.html) draws
the result.

```python
pm.facts.data_coverage().plot()
```

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015).
Prepared file: [`data/appD/pwt_accounting.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appD/pwt_accounting.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appD/README.md)).
Chart: inspired by the discussion of the Penn World Table in Chapter 3 of Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- GDP, capital and the number of workers exist for about 180 economies since 2000.
- Human capital (`hc`) is missing for about 40 economies, mostly small islands and oil states.
- Hours worked (`avh`) cover only about 50 economies before 1990, mostly rich ones, and 130 since 2010. This
  is why the
  Growth Atlas, and Sections D.5 to D.9, measure labour by **persons engaged** by default, with hours as an
  option.

**Your turn.** From which year does each of your countries have data on hours worked (`avh`)?

**Show the answer.**

```python
hours = pwt.dropna(subset=["hours"]).groupby("country").year.min()
print(hours.reindex(countries))
```

`dropna` removes the years with no hours, and `groupby(...).year.min()` finds the first year left for each
country. All six default countries have hours in 2023, but Nigeria's start only in 2005. With labour measured
in hours, its growth accounting therefore starts in 2006.

### Fig. 2: A first look at your countries

**Goal.** Compare output per worker in your countries over time. Output per worker is the quantity that
development accounting explains in Section D.9.

It is PPP output (`rgdpo`) divided by persons engaged (`emp`). Both are in millions, so the ratio
is in dollars per worker. A ratio scale shows equal growth rates as equal slopes (Appendix C).

The function [`pm.facts.output_per_worker`](https://quarcs-lab.github.io/pymacro102/facts/output_per_worker.html) draws it for your list,
and `form="log"` chooses the ratio scale.

```python
pm.facts.output_per_worker(countries, form="log").plot()
```

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015), output-side real GDP at chained PPPs (`rgdpo`) divided by persons engaged (`emp`).
Prepared file: [`data/appD/pwt_accounting.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appD/pwt_accounting.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appD/README.md)).
Chart: inspired by the income comparisons in Chapter 3 of Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.** Since 1970, China's output per worker rose about 27-fold and Korea's about 12-fold, while
the U.S. level about doubled. Mexico's output per worker was lower in 2023 than in 1980, and Nigeria's is less
than a tenth of the U.S. level. Large
and lasting gaps like these are what development accounting tries to explain.

## D.4 Growth accounting: the theory

#### Assumptions

1. Output is produced with the Cobb–Douglas production function (1), $Y_t = A_t K_t^{\alpha} L_t^{1-\alpha}$,
   in every year $t$.
2. The capital share $\alpha$ is the same in every economy and every year. Following the Growth Atlas and
   Hall and Jones (1999), we use $\alpha = 0.33$, about one third.
3. Output $Y_t$ is real GDP (`rgdpna`), capital $K_t$ is the real capital stock (`rnna`), and labour $L_t$
   is one of three measures: persons engaged (`emp`), total hours (`emp` × `avh`), or quality-adjusted
   hours (`emp` × `avh` × `hc`).

#### Deriving the equation

Take natural logs of equation (1). The log of a product is the sum of the logs, and the log of a power is the
exponent times the log:

$$
\ln Y_t = \ln A_t + \alpha \ln K_t + (1-\alpha) \ln L_t .
$$

The same equation holds a year earlier, at $t-1$. Subtract the two:

$$
\ln Y_t - \ln Y_{t-1} = (\ln A_t - \ln A_{t-1}) + \alpha (\ln K_t - \ln K_{t-1}) + (1-\alpha)(\ln L_t - \ln L_{t-1}).
$$

The change in the log of a variable is, approximately, its growth rate: $\ln X_t - \ln X_{t-1} \approx
\Delta X / X$. Writing $g_X$ for the growth rate of $X$ gives the **growth accounting equation**:

$$
g_Y = \underbrace{\alpha\, g_K}_{\text{capital}} + \underbrace{(1-\alpha)\, g_L}_{\text{labour}} + \underbrace{g_A}_{\text{TFP}} . \tag{2}
$$

GDP growth is the sum of three **contributions**: the growth of capital weighted by its share $\alpha$, the
growth of labour weighted by its share $1-\alpha$, and the growth of TFP.

#### The residual

We observe $g_Y$, $g_K$ and $g_L$, but not $g_A$. So we turn equation (2) around:

$$
g_A = g_Y - \alpha\, g_K - (1-\alpha)\, g_L . \tag{3}
$$

TFP growth is whatever GDP growth the inputs cannot explain: the **Solow residual**. Because it is computed
this way, the three contributions always add up to GDP growth exactly, even though equation (2) holds only
approximately for growth rates. Like the Growth Atlas, we use simple yearly growth rates,
$g_X = 100 \times (X_t / X_{t-1} - 1)$, in percent, so each contribution is in **percentage points**.

**Intuition.** With $\alpha = 0.33$, a 3 percent rise in the capital stock adds about 1 percentage point to GDP
growth, and a 3 percent rise in labour adds about 2 points. Whatever growth is left is credited to TFP.

**What the residual contains.** Over long periods, TFP growth reflects new ideas (Chapter 6), better
organization, and the movement of workers to more productive jobs. In a single year it also absorbs anything
the inputs miss: changes in hours or skills when labour is counted in persons, how intensively machines are
used in booms and recessions, commodity price swings, wars, and measurement error. Treat a large residual in a
single year with care.

#### Type the equation

Python can read equation (3) almost as we write it on paper. The function
[`pm.learn.growth_accounting`](https://quarcs-lab.github.io/pymacro102/reference/learn-growth_accounting.html) takes it as text, with the
numbers of an imaginary economy: output grows by 5 percent, and capital and labour by 3 percent. A space means "times".
The command [`check`](https://quarcs-lab.github.io/pymacro102/reference/command-check.html) compares your equation with the one of the book,
and [`steps`](https://quarcs-lab.github.io/pymacro102/reference/command-steps.html) puts the numbers into it.

```python
residual = pm.learn.growth_accounting("""
alpha = 0.33                               # the capital share
g_Y = 5, g_K = 3, g_L = 3                  # growth of output, capital and labour (percent)
g_A = g_Y - alpha g_K - (1 - alpha) g_L    # equation (3): growth of TFP
""")
residual.check()
```

```python
residual.steps()
```

Capital adds about 1 percentage point and labour about 2 points, as in the intuition above. So 2 points are left for TFP.

## D.5 Growth accounting for one economy, step by step

**Goal.** Compute equation (3) by hand for the United States, one column at a time, and check that the
contributions add up.

**Step 1: the labour input.** We start with persons engaged, the Growth Atlas default.

```python
us = pwt[pwt.country == "United States"].set_index("year")[["gdp", "capital", "workers"]]
us.tail(3)
```

**Step 2: growth rates.** `pct_change()` computes $X_t / X_{t-1} - 1$ for every row of a column.

```python
growth = 100 * pd.DataFrame(us).pct_change()
growth.tail(3).round(2)
```

**Step 3: the contributions, equations (2) and (3).**

```python
alpha = 0.33
parts = pd.DataFrame({"gdp": growth.gdp, "capital": alpha * growth.capital, "labour": (1 - alpha) * growth.workers})
parts["tfp"] = parts.gdp - parts.capital - parts.labour
parts = parts.loc[1990:2023]
parts.tail(4).round(2)
```

**Step 4: check.** The three contributions must add up to GDP growth in every year. Below are the averages of 1990 to
2023: GDP growth in percent a year, and its three parts in percentage points.

```python
print("Largest gap between the sum and GDP growth:", (parts.capital + parts.labour + parts.tfp - parts.gdp).abs().max())
parts.mean().round(2)
```

These numbers match the Growth Atlas, which publishes the same decomposition. For example, the Atlas reports
U.S. GDP growth of 2.89 percent in 2023, with contributions of 0.55 (capital), 0.79 (labour) and 1.54 (TFP)
percentage points.

### A function for any economy and any labour measure

The function [`pm.facts.sources_of_growth`](https://quarcs-lab.github.io/pymacro102/facts/sources_of_growth.html) does steps 1 to 4 for every
economy of a list. The command [`table`](https://quarcs-lab.github.io/pymacro102/reference/command-table.html) shows the averages from 1990
to 2023, and the numbers of the United States are the ones that we just computed. The library writes *labor* for labour and
*productivity* for TFP.

```python
growth_parts = pm.facts.sources_of_growth(countries)
growth_parts.table()
```

The argument `measure` chooses the labour input: `"workers"` is the default, `"hours"` counts total hours, and
`"hours and schooling"` counts quality-adjusted hours.

### Fig. 3: The growth accounting of one economy

**Goal.** Draw the decomposition year by year: stacked bars for the three contributions, and a line for GDP
growth. The bars of each year add up to the line.

With only one economy, the same function draws every year.

```python
pm.facts.sources_of_growth("United States").plot()
```

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015), `rgdpna`, `rnna` and `emp`.
Prepared file: [`data/appD/pwt_accounting.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appD/pwt_accounting.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appD/README.md)).
Method: the [Growth Atlas](https://growthatlas.org/#/method).
Chart: inspired by the growth accounting of Chapter 6 in Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- In 2020 the pandemic cut U.S. employment, so the labour contribution fell to about −3.7 percentage points,
  while TFP *rose*. Workers who kept their jobs were, on average, more productive, and output per worker held
  up: a classic composition effect that the residual absorbs.
- TFP contributions swing much more from year to year than capital contributions, because the capital stock
  changes slowly while output moves with the business cycle.

## D.6 Growth accounting for your countries

### Fig. 4: Contributions to GDP growth, economy by economy

**Goal.** Compare the growth accounting of several economies, one after the other, and test how it changes with the
capital share $\alpha$ and the measure of labour.

The graph named `"years"` shows one economy at a time. Choose it in the list under the graph.

```python
growth_parts.plot("years")
```

To test the two choices, write them in the function. Some economies lack hours or human capital in some years. The
function leaves them out, and the sentence below the table names them. In the default list, it is Nigeria.

```python
pm.facts.sources_of_growth(countries, alpha=0.4, measure="hours").table()
```

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015), `rgdpna`, `rnna`, `emp`, `avh` and `hc`.
Prepared file: [`data/appD/pwt_accounting.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appD/pwt_accounting.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appD/README.md)).
Method: the [Growth Atlas](https://growthatlas.org/#/method).
Chart: inspired by the growth accounting of Chapter 6 in Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- **China** grew fastest, and both capital and TFP contributed a lot. Its capital contribution stayed above
  2 percentage points in almost every year.
- **India** and **Nigeria** had large labour contributions: their working-age populations grew fast.
- **Mexico**'s growth came almost entirely from adding capital and workers; its average TFP contribution was
  slightly negative.
- Raising $\alpha$ moves growth from labour to capital in economies whose capital grew faster than labour
  (China, Korea), and lowers their TFP. Switching from persons to hours lowers the labour contribution where
  hours per worker fell (Korea), and moves that growth into TFP.

**Your turn.** Add Vietnam and Indonesia to the list. Which of the two had the larger average
TFP contribution from 1990 to 2023?

**Show the answer.**

```python
pm.facts.sources_of_growth(["Vietnam", "Indonesia"]).table()
```

Vietnam grew faster than Indonesia, with larger contributions from capital *and* from TFP.

## D.7 Averages over periods and decades

Yearly numbers are noisy. Over longer periods, business-cycle swings cancel out and the residual reflects
long-run productivity growth more closely.

### Fig. 5: Average contributions over a period

**Goal.** Compare average contributions across your economies over a period you choose.

Without a name, `plot` draws the averages. For another period, write its years, such as
`pm.facts.sources_of_growth(countries, start=2000, end=2009).plot()`.

```python
growth_parts.plot()
```

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015).
Prepared file: [`data/appD/pwt_accounting.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appD/pwt_accounting.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appD/README.md)).
Method: the [Growth Atlas](https://growthatlas.org/#/method).
Chart: inspired by the growth accounting of Chapter 6 in Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.** Over 1990–2023, TFP accounts for more than half of China's growth, close to half of the
growth of the United States, and nothing in Mexico. Draw the decades one by one: Korea's TFP
contribution shrinks as the economy matures, and the period 2020–2023 is dominated by the pandemic.

### The growth accounting by decade

A table by decade shows the same story in numbers. With `by="decade"`, the function takes the average of each ten years.
It leaves out a decade with fewer than five years of data, so the 2020s are not in the table.

```python
pm.facts.sources_of_growth("South Korea", by="decade").table()
```

**Your turn.** In which decade was China's TFP contribution largest, and how large was it?

**Show the answer.**

```python
china = pm.facts.sources_of_growth("China", by="decade").data
print(china.round(2))
print("Largest TFP contribution:", china.productivity.idxmax(), round(china.productivity.max(), 2))
```

`.data` gives the numbers of the table, and `idxmax()` returns the decade where the column of TFP is largest.

## D.8 Development accounting: the theory

Growth accounting compares an economy with its own past. Development accounting compares economies with each
other in one year. Chapter 4 did a first version: with output per person $y = \bar{A} k^{1/3}$, it found that
differences in capital per person explain little of the income gap between rich and poor economies, and
TFP explains most of it. We now add human capital, and write the equation in a form that avoids crediting
capital for what TFP achieved.

#### Assumptions

1. Output is produced with physical capital $K$ and **human capital** $H = hL$: $L$ workers, each with $h$
   units of skills from schooling (PWT's `hc` index),
   $$Y = A K^{\alpha} (hL)^{1-\alpha} . \tag{4}$$
2. The capital share is $\alpha = 0.33$ in every economy, as in Hall and Jones (1999) and Caunedo's code.
3. Output and capital are measured at PPPs, so they are comparable across economies: output per worker
   $y = Y/L$ is `rgdpo / emp`, and the capital–output ratio $K/Y$ is `cn / cgdpo`.

#### Deriving the equation

Divide equation (4) by $L$. With $k = K/L$, output per worker is

$$
y = A k^{\alpha} h^{1-\alpha} .
$$

This is the form of Chapter 4, with schooling added. But $k$ is not independent of $A$: an economy with a
higher TFP produces more, saves more and builds a larger capital stock (Chapter 5). Part of its high $k$ is
therefore *caused* by TFP. To avoid crediting capital for it, write capital per worker as the capital–output
ratio times output per worker, $k = (K/Y)\, y$:

$$
y = A \left(\frac{K}{Y}\right)^{\alpha} y^{\alpha} h^{1-\alpha} .
$$

Divide both sides by $y^{\alpha}$, so the left side becomes $y^{1-\alpha}$:

$$
y^{1-\alpha} = A \left(\frac{K}{Y}\right)^{\alpha} h^{1-\alpha} .
$$

Raise both sides to the power $1/(1-\alpha)$:

$$
y = \underbrace{A^{\frac{1}{1-\alpha}}}_{\text{TFP term}} \;\times\; \underbrace{\left(\frac{K}{Y}\right)^{\frac{\alpha}{1-\alpha}}}_{\text{capital term}} \;\times\; \underbrace{h}_{\text{human capital}} . \tag{5}
$$

Output per worker is the product of three terms. In the Solow model the capital–output ratio is $s/(n+\bar{d})$
in steady state, which does not depend on $A$, so the capital term measures the part of capital that is
*not* driven by TFP. Hall and Jones (1999) and Caselli (2005) discuss this choice.

#### The residual and the comparison with the United States

As in growth accounting, the TFP term is the residual: what is left of $y$ after the measured inputs,

$$
A^{\frac{1}{1-\alpha}} = \frac{y}{(K/Y)^{\alpha/(1-\alpha)}\; h} . \tag{6}
$$

Divide equation (5) for economy $i$ by the same equation for the United States. Each term becomes a ratio, and
a value of 0.5 means "half the U.S. level":

$$
\frac{y_i}{y_{US}} = \frac{A_i^{1/(1-\alpha)}}{A_{US}^{1/(1-\alpha)}} \times \frac{(K/Y)_i^{\alpha/(1-\alpha)}}{(K/Y)_{US}^{\alpha/(1-\alpha)}} \times \frac{h_i}{h_{US}} . \tag{7}
$$

#### Splitting the gap

Turn each ratio upside down to get the **gap factors**: $T_i$ for TFP, $K_i$ for the capital term and $H_i$
for human capital, each equal to the U.S. level divided by economy $i$'s level. The income gap is their
product, $y_{US}/y_i = T_i \times K_i \times H_i$. Caunedo's code compares the TFP gap with the gap that the
two inputs create together, $K_i \times H_i$, and splits the rest between the two inputs in proportion to
their gap factors:

$$
s^{TFP}_i = \frac{T_i}{T_i + K_i H_i}, \qquad
s^{K}_i = \frac{K_i}{K_i + H_i}\,(1 - s^{TFP}_i), \qquad
s^{H}_i = \frac{H_i}{K_i + H_i}\,(1 - s^{TFP}_i) . \tag{8}
$$

The three shares add up to one. If TFP and the inputs open gaps of the same size ($T_i = K_i H_i$), the TFP
share is one half; if the TFP gap is three times the input gap, it is three quarters.

**Intuition.** Development accounting asks: if this economy had U.S. levels of capital (relative to output)
and of schooling, how much richer would it be? The TFP term answers what is left: how much it would still lag
behind.

#### Type the equations

The function [`pm.learn.development_accounting`](https://quarcs-lab.github.io/pymacro102/reference/learn-development_accounting.html) reads
equations (6) and (8) for an imaginary economy. All numbers are ratios to the United States, and `KY` is the capital–output
ratio. `TFP` is the whole TFP term, $A^{1/(1-\alpha)}$.

```python
gap = pm.learn.development_accounting("""
alpha = 0.33                                         # the capital share
y = 0.25, KY = 0.8, h = 0.7                          # output per worker, capital-output ratio, human capital
TFP = y / (KY^(alpha / (1 - alpha)) h)               # equation (6): the TFP term
share_TFP = (1 / TFP) / (1 / TFP + 1 / (y / TFP))    # equation (8): the share of the gap due to TFP
""")
gap.check()
```

```python
gap.steps()
```

This economy produces one quarter of U.S. output per worker. Its TFP term is 40 percent of the U.S. level, and TFP explains
61 percent of the gap.

## D.9 Development accounting for your countries

**Goal.** Compute equations (5) to (8) for every economy in one year, with labour measured per worker (the
default) or per hour.

The function [`pm.facts.sources_of_income_gaps`](https://quarcs-lab.github.io/pymacro102/facts/sources_of_income_gaps.html) keeps one year,
computes the three terms of equation (5), divides by the U.S. values, and adds
the shares of equation (8). It drops Venezuela, whose PWT output after 2017 is not plausible (hyperinflation
broke its price data), as in the chapters. An economy with more output per worker than the United States has no gap, so the
function gives it no shares. In the table, `capital` is the capital term, `schooling` is human capital, and
`productivity` is the TFP term.

```python
gaps = pm.facts.sources_of_income_gaps(countries)
gaps.table()
```

**Check.** Equation (7) says the three ratios multiply to the output ratio, and equation (8) says the three
shares add up to one.

```python
g = gaps.data
print("Largest error in equation (7):", (g.capital * g.schooling * g.productivity - g.output).abs().max())
print("Largest error in the shares:", (g.filter(like="share of").sum(axis=1, min_count=3) - 1).abs().max())
```

### Fig. 6: The three terms, relative to the United States

**Goal.** See which term is furthest from the U.S. level in each of your economies.

```python
gaps.plot()
```

For another year, write for example `year=1990` in the function. For output per hour, write `measure="hours"`.

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015), `rgdpo`, `cgdpo`, `cn`, `emp`, `avh` and `hc`.
Prepared file: [`data/appD/pwt_accounting.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appD/pwt_accounting.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appD/README.md)).
Method: Caunedo, [STEG Lecture 2](https://github.com/julicaunedo/STEG_Lecture2).
Chart: inspired by the development accounting of Chapter 4 in Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- The **capital term** is close to 1, or above it, in every one of the default economies: poorer economies
  do not have lower capital–output ratios. Capital per worker is low in Nigeria because output per worker is
  low, not the other way round.
- **Human capital** in India and Nigeria is about 55 to 60 percent of the U.S. level: schooling explains
  part of the gap.
- The **TFP term** is the furthest from 1. Nigeria's is about 9 percent of the U.S. level, India's about
  19 percent. Most of the income gap is a TFP gap.

### Fig. 7: How much of the gap is due to TFP?

**Goal.** Look at all economies at once: plot the TFP share of each economy's gap, equation (8), against
its output per worker.

The graph named `"shares"` has one point for each economy. Your economies have another color, and the list under the graph
marks any economy.

```python
gaps.plot("shares")
```

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015).
Prepared file: [`data/appD/pwt_accounting.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appD/pwt_accounting.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appD/README.md)).
Method and chart: inspired by Caunedo, [STEG Lecture 2](https://github.com/julicaunedo/STEG_Lecture2), and by the
development accounting of Chapter 4 in Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- In the 31 poorest economies, with less than a tenth of U.S. output per worker, TFP accounts for 70 to 90
  percent of the gap in most cases (the median is about 80 percent).
- Six economies are richer than the United States (Ireland, Norway, Switzerland, Singapore, Qatar, Brunei). They have
  no gap to explain, so they are not in the graph.
- Draw the graph again for 1990, with `pm.facts.sources_of_income_gaps(countries, year=1990).plot("shares")`: most
  points lie lower. TFP explains a larger share of income gaps in 2023 than in 1990, as Fig. 8 shows more clearly.

**Your turn.** Compute the TFP share of the gap for Korea per worker and per hour in 2023. Why do they differ?

**Show the answer.**

```python
for measure in ["workers", "hours"]:
    korea = pm.facts.sources_of_income_gaps("South Korea", measure=measure).data.loc["South Korea"]
    print(measure, round(korea["output"], 3), round(korea["share of productivity"], 3))
```

Koreans work more hours a year than Americans, so Korea is further behind in output per hour than in output
per worker. Its TFP gap, and the TFP share, are larger per hour.

## D.10 How much do inputs explain?

Equation (8) gives a share for each economy. Two summary measures describe all economies together.

### Fig. 8: The median shares over time

**Goal.** Follow the typical (median) shares of TFP, physical capital and human capital from 1970 to 2023,
and the TFP shares of your economies.

The median is taken over all economies with less output per worker than the United States. The table shows every tenth
year, and the graph named `"over time"` shows all years. The dotted lines are the TFP shares of your economies.

```python
gaps.table("medians", every=10)
```

```python
gaps.plot("over time")
```

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015).
Prepared file: [`data/appD/pwt_accounting.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appD/pwt_accounting.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appD/README.md)).
Method and chart: inspired by Caunedo, [STEG Lecture 2](https://github.com/julicaunedo/STEG_Lecture2), and by the
development accounting of Chapter 4 in Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.**

- The median TFP share rose from about 0.44 in 1970 to about 0.71 in 2023. The shares of physical and
  human capital fell. Part of this comes from the sample: the median is taken over 102 economies in 1970, and over 130
  to 139 from 1990 on. But the rise continues after 1990, when the sample hardly changes.
- Schooling has spread to poor economies faster than income has: their human capital gaps narrowed, so a
  larger part of the remaining gap is a TFP gap.

### The success of factor-only models

Caselli (2005) asks a different question: if all economies had the *same* TFP, how much of the dispersion of
income across economies would remain? Write $y^{KH}_i = (K/Y)_i^{\alpha/(1-\alpha)} h_i$ for the part of
output per worker explained by the inputs in equation (5). The **success** of this factor-only model is the
ratio of the variances of the logs:

$$
\text{success} = \frac{\operatorname{var}\left[\ln y^{KH}\right]}{\operatorname{var}\left[\ln y\right]} . \tag{9}
$$

A success of 1 means inputs explain all of the differences in income; a success of 0 means they explain none.
Caunedo's code also reports the success of each input on its own.

The list `"all"` gives the three terms for every economy. They are ratios to the United States. In logs, dividing by the
U.S. value only subtracts the same number from every economy, so the variances do not change.

```python
world = pm.facts.sources_of_income_gaps("all").data
logs = np.log(world[["output", "capital", "schooling", "productivity"]])
print(len(world), "economies")
print(f"success of the inputs: {(logs.capital + logs.schooling).var() / logs.output.var():.3f}")
print("each term on its own:")
(logs.var() / logs.output.var()).round(3)
```

**What to notice.** Inputs explain only about 16 percent of the variance of log output per worker across 143
economies in 2023. The other 84 percent needs differences in TFP. The variance of the TFP term alone is about 61
percent. The rest is a covariance: economies with a higher TFP also tend to have more inputs.

This is lower than the success of about 0.3 to 0.4 that Caselli (2005) reports with the form of Chapter 4,
$y^{KH} = k^{\alpha} h^{1-\alpha}$. That form credits physical capital for the capital that TFP itself
induces, as we discussed in Section D.8. We can compute it with our data too:

```python
one_year = pwt[(pwt.year == 2023) & pwt.country.isin(world.index)]
k = one_year.capital_now / one_year.workers                       # capital per worker, current PPPs
y_kh = k ** 0.33 * one_year.human_capital ** 0.67
y = one_year.output / one_year.workers
print(f"Success with capital per worker (Chapter 4 form): {np.log(y_kh).var() / np.log(y).var():.3f}")
```

The same data give a success of about 0.30 in the capital-per-worker form, twice the 0.16 of the capital–output
form. How much "inputs" explain depends on whether capital that TFP induces is counted as capital or as TFP.

**Your turn.** Compute the success of the inputs in 1990 and in 2010. Has it changed?

**Show the answer.**

```python
for year in [1990, 2010, 2023]:
    logs = np.log(pm.facts.sources_of_income_gaps("all", year=year).data)
    print(year, round((logs.capital + logs.schooling).var() / logs.output.var(), 3))
```

The success of the inputs fell from about 0.21 in 1990 to about 0.14 in 2010, and was about 0.16 in 2023.
Inputs explain less of the spread of incomes than they did in 1990, which agrees with the rising TFP share of
Fig. 8. The two measures still answer different questions: Fig. 8 looks at the typical economy's gap with the
United States, the success measure at the spread of all economies.

## D.11 Robustness: hours, labour shares and natural resources

Every accounting exercise rests on choices. Caunedo's code tests three of them, and so do we.

1. **Per hour instead of per worker.** Caunedo measures output per hour, $Y/(L \times \text{hours})$. Hours
   exist for fewer economies, which is why our default is per worker.
2. **Country labour shares instead of a common $\alpha$.** PWT's `labsh` is the share of labour income in
   GDP in each economy and year. Using it, the capital term becomes $(K/Y)^{(1-\text{labsh})/\text{labsh}}$.
3. **GDP net of natural-resource rents.** Part of GDP in oil and mining economies is a rent on a natural
   resource, not the product of reproducible capital, labour and TFP. Caunedo removes these rents, using the
   World Bank's total natural resource rents as a percent of GDP:
   $Y^{net} = Y \times (1 - \text{rents}/100)$, applied to both `rgdpo` and `cgdpo`. Like her, we then drop
   Ireland and Macao, whose GDP includes large foreign profits.

The data on rents come from the World Bank. They end in 2021, and the library carries each economy's last
value forward to 2023. The largest rents in 2021, in percent of GDP, were in Iraq (43), the D.R. of the Congo (39) and
the Congo (38).

The argument `measure` of `pm.facts.sources_of_income_gaps` chooses one of the three variants: `"hours"`, `"labor shares"`
or `"without natural resources"`. The default is `"workers"`.

**A first look at the labour shares.** Before using them, sort them and look at the extremes:

```python
table = pm.data("countries")
shares_2023 = table[table.year == 2023][["country", "labor_share"]].dropna().sort_values("labor_share")
print("Median labour share, in percent:", round(shares_2023.labor_share.median(), 1))
shares_2023.head()
```

The median labour share is about 0.52, so the median capital share is about 0.48, well above our 0.33. And in
oil economies such as Qatar the labour share is below 0.2, because the oil rent is counted as capital income.
With labsh = 0.18, the exponent of the capital term is $(1-0.18)/0.18 \approx 4.6$ instead of 0.49, so small
differences in $K/Y$ become huge differences in the capital term.

### The four variants side by side

```python
rows = {}
for measure in ["workers", "hours", "labor shares", "without natural resources"]:
    variant = pm.facts.sources_of_income_gaps("all", measure=measure).data
    logs = np.log(variant[["output", "capital", "schooling"]])
    rows[measure] = {"economies": len(variant), "success of inputs": (logs.capital + logs.schooling).var() / logs.output.var(),
                     "median TFP share": variant["share of productivity"].median()}
pd.DataFrame.from_dict(rows, orient="index").round(3)
```

**What to notice.**

- **Per hour** and **net of rents** give almost the same answers as the baseline: inputs explain about 15
  percent of the variance, and the median TFP share is about 0.7.
- **Country labour shares** give a success far above 1, which is impossible for a share of the variance. The
  huge exponents of the oil economies blow up the variance of the capital term. This is why development
  accounting usually keeps one common $\alpha$, as Hall and Jones (1999), Caselli (2005) and Caunedo do.
  Gollin (2002) shows that once the income of the self-employed is counted as labour income, labour shares
  are much more similar across economies.

### Fig. 9: The median TFP share under each variant

**Goal.** Check whether the rise of the TFP share over time (Fig. 8) survives the other variants.

```python
gaps.plot("measures")
```

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015); World Bank, World Development Indicators,
[Total natural resources rents (% of GDP) (`NY.GDP.TOTL.RT.ZS`)](https://data.worldbank.org/indicator/NY.GDP.TOTL.RT.ZS).
Prepared files: [`data/appD/pwt_accounting.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appD/pwt_accounting.csv)
and [`data/appD/nat_res_rents.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appD/nat_res_rents.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appD/README.md)).
Method and chart: inspired by Caunedo, [STEG Lecture 2](https://github.com/julicaunedo/STEG_Lecture2), and by the
development accounting of Chapter 4 in Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.** All four lines rise over time. The three variants with a common $\alpha$ stay close
together; the labour-share line lies above them, for the reason above.

**Your turn.** How does removing natural-resource rents change Nigeria's numbers in 2023? Compare its output
per worker relative to the United States and its TFP share with and without the adjustment.

**Show the answer.**

```python
for measure in ["workers", "without natural resources"]:
    nigeria = pm.facts.sources_of_income_gaps("Nigeria", measure=measure).data.loc["Nigeria"]
    print(measure, round(nigeria["output"], 3), round(nigeria["share of productivity"], 3))
```

Nigeria's oil rents are a sizeable share of its GDP. Removing them lowers its output per worker relative to
the United States, and with it the TFP term, so its TFP share rises slightly.

## D.12 Go further

- **Capital services instead of stocks.** PWT also provides `ck` and `rkna`, capital *services*, which weight
  each type of asset (computers, buildings, machines) by its rental price. Caunedo's code includes this
  variant, commented out.
- **PWT's own TFP.** PWT publishes `ctfp` (TFP levels relative to the United States) and `rtfpna` (TFP growth),
  computed with country labour shares and capital services. Comparing them with our residuals shows how much
  the method matters.
- **Better human capital.** The `hc` index counts years of schooling, not what students learn or the skills
  they bring to work. Hendricks and Schoellman (2023) measure skills with the wage gains of migrants and find a
  larger role for human capital.
- **Regions.** The Growth Atlas also aggregates economies into regions, weighting each economy's growth by its
  GDP. Our functions also take the name of a region, such as `pm.facts.sources_of_growth("South Asia")`, and show each
  of its economies.

### Common errors and how to fix them

| Error or symptom | What it usually means | What to do |
|---|---|---|
| `There is no country 'XYZ' in the data` | a name that is not in PWT | print the names of Section D.3 and copy the exact one |
| a country is missing in Fig. 4 | the economy lacks hours or human capital for the chosen labour measure | write `measure="workers"` again |
| a growth rate of hundreds of percent | a break in a series (a war, a new country, a currency reform) | look at the levels with `pwt[pwt.country == "..."]` |
| a success of the inputs above 1 | labour shares near 0, which make the capital term very large | read Section D.11 before interpreting it |
| Venezuela looks a hundred times poorer than its neighbours | PWT prices broke during hyperinflation | the library drops Venezuela from development accounting |

## Concluding remarks

- The **Penn World Table** provides comparable output and inputs for 185 economies. Use national-price series
  (`rgdpna`, `rnna`) for growth over time and PPP series (`rgdpo`, `cgdpo`, `cn`) for levels across economies.
- **Growth accounting**, equation (2), splits GDP growth into the contributions of capital, labour and TFP,
  with TFP as the residual of equation (3). Since 1990, TFP explains more than half of China's growth, close
  to half of U.S. growth, and nothing of Mexico's.
- **Development accounting**, equation (5), writes output per worker as a TFP term, a capital–output term and
  human capital. Relative to the United States, the capital term is close to 1 almost everywhere, and the TFP
  term carries most of the gap: the median TFP share of the gap in equation (8) is about 0.7 in 2023.
- The **success** of inputs, equation (9), is only about 0.15 in the capital–output form and about 0.3 in the
  capital-per-worker form. Most of the differences in income across economies are differences in TFP, a result
  that holds per hour and net of natural-resource rents.
- Accounting says *where* the differences are, not *why*. The models of Chapters 5 and 6 explain how
  investment, population growth and ideas shape capital and TFP.

### References

- Caselli, F. (2005). Accounting for Cross-Country Income Differences. In P. Aghion and S. Durlauf (eds.),
  *Handbook of Economic Growth*, vol. 1A, 679–741. Elsevier.
- Caunedo, J. (2021). [STEG Lecture 2: Income accounting](https://github.com/julicaunedo/STEG_Lecture2), Stata
  code for the Structural Transformation and Economic Growth (STEG) lectures.
- Feenstra, R. C., Inklaar, R., and Timmer, M. P. (2015). The Next Generation of the Penn World Table. *American
  Economic Review* 105(10), 3150–3182. Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/),
  [doi:10.34894/FABVLR](https://doi.org/10.34894/FABVLR).
- Gollin, D. (2002). Getting Income Shares Right. *Journal of Political Economy* 110(2), 458–474.
- Growth Atlas (2026). [PWT growth accounting, 1990–2023: method](https://growthatlas.org/#/method).
- Hall, R. E., and Jones, C. I. (1999). Why Do Some Countries Produce So Much More Output Per Worker Than Others?
  *Quarterly Journal of Economics* 114(1), 83–116.
- Hendricks, L., and Schoellman, T. (2023). Skilled Labor Productivity and Cross-Country Income Differences.
  *American Economic Journal: Macroeconomics* 15(1), 240–268.
- Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton.
- World Bank. World Development Indicators,
  [Total natural resources rents (% of GDP)](https://data.worldbank.org/indicator/NY.GDP.TOTL.RT.ZS).
