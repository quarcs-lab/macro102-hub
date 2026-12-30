<!-- B. Accessing Macroeconomic Data with Python — from "Intermediate Macroeconomics: An Interactive Data Science Approach" by Carlos Mendez, https://quarcs-lab.github.io/macro102-site/ (CC BY-NC 4.0). Web page: https://quarcs-lab.github.io/macro102-site/notebooks/appB-accessing-macroeconomic-data-with-python.html -->

# B. Accessing Macroeconomic Data with Python

## Learning goals

Macroeconomics runs on data: GDP, unemployment, inflation, interest rates, exchange rates. All of these are
free to download, and Python can download them for you. Every example here downloads live data,
so your numbers may be more recent than the ones printed on the website. By the end of this appendix you will be able to:

- name the main sources of macroeconomic data and say what each one is good for;
- tell apart the **four ways** of getting data into Python: a specialized library, a general library for many
  agencies, a collection of many sources in one place, and reading a file straight from its web address;
- download series from **FRED**, the **World Bank**, the **IMF**, the **ECB**, **Eurostat** and the
  **OECD** with a few lines of code;
- read the **Penn World Table**, the **Maddison Project Database** and **Our World in Data** directly from
  their files on the internet;
- compare the same number from several sources and explain why they differ;
- keep good habits: find the right series code, check units and dates, save a copy and record your sources.

## B.1 A map of macroeconomic data sources

The table lists the sources used most often in macroeconomics, and in this book. Each row says who publishes
the data, what they cover and the easiest way to reach them from Python. You do not need to remember it: come
back to it when you look for a series.

| Source | Published by | What it covers | Easiest route from Python |
|---|---|---|---|
| [**FRED**](https://fred.stlouisfed.org/) | Federal Reserve Bank of St. Louis | over 800,000 time series, mostly for the United States: GDP, unemployment, prices, interest rates, money; daily to annual | read its CSV address with pandas; `pandas-datareader`; `fredapi` (free key) |
| [**World Development Indicators**](https://databank.worldbank.org/source/world-development-indicators) | World Bank | about 1,400 indicators for 217 economies, mostly annual since 1960: income, population, health, education, trade | `wbgapi` |
| [**World Economic Outlook**](https://www.imf.org/en/Publications/WEO) and [**IMF Data**](https://data.imf.org/) | International Monetary Fund | GDP, inflation, unemployment, debt and the current account for about 190 countries, **including forecasts**; balance of payments, exchange rates, reserves | `imfp`; `sdmx1`; DBnomics |
| [**OECD Data Explorer**](https://data-explorer.oecd.org/) | Organisation for Economic Co-operation and Development | comparable monthly and quarterly statistics for its 38 member countries: unemployment, prices, national accounts | DBnomics; `sdmx1` |
| [**Eurostat**](https://ec.europa.eu/eurostat/data/database) | European Commission | official statistics of the European Union and its member countries | `eurostat`; `sdmx1` |
| [**ECB Data Portal**](https://data.ecb.europa.eu/) | European Central Bank | euro-area money, interest rates and exchange rates | `sdmx1` |
| [**BIS Data Portal**](https://data.bis.org/) | Bank for International Settlements | central bank policy rates, credit, house prices, exchange rates | DBnomics; `sdmx1` |
| [**Penn World Table**](https://www.rug.nl/ggdc/productivity/pwt/) | University of Groningen | real GDP, capital, employment and productivity for 185 countries, 1950–2023, comparable across countries | read its Stata or Excel file with pandas |
| [**Maddison Project Database**](https://www.rug.nl/ggdc/historicaldevelopment/maddison/) | University of Groningen | GDP per person and population over the very long run, back to the year 1 for some countries | read its Excel file with pandas |
| [**Our World in Data**](https://ourworldindata.org/) | University of Oxford and Global Change Data Lab | thousands of charts built from the sources above and many others, each with a CSV download | read its CSV address with pandas |
| [**DBnomics**](https://db.nomics.world/) | Banque de France and partners | one website and one Python library for the data of many providers: IMF, OECD, Eurostat, ECB, BIS and national statistical offices | `dbnomics` |

Most numbers start life at a **national statistical office**, such as the U.S. Bureau of Economic Analysis
(BEA) or Bureau of Labor Statistics (BLS). FRED, the World Bank, the IMF and the others collect these numbers,
check them and put them in one place. That is why the same series often appears in several sources.

### Four ways to get data into Python

| Way | Example in this appendix | Good | Watch out |
|---|---|---|---|
| **1. A specialized library** for one source | `wbgapi` (World Bank), `imfp` (IMF), `fredapi` (FRED), `eurostat` | easy, with search functions and tidy tables | one library per source; libraries change over time |
| **2. A general library** that speaks SDMX, a data standard shared by many agencies | `sdmx1` for the ECB, IMF, OECD and Eurostat | the same code for many agencies | you must learn each dataset's "key" (its dimensions) |
| **3. A collection** of many sources in one place | `dbnomics` | one library and one search website for many providers | its copy can lag a few months behind the original |
| **4. Read a file** straight from its web address | FRED CSV, Penn World Table, Maddison, Our World in Data | works for any file on the internet, with pandas alone | you must find the address, and it can change |

### Three ideas to keep in mind

- **Series codes.** Every series has a short code. `UNRATE` is the U.S. unemployment rate in FRED, and
  `NY.GDP.PCAP.KD` is GDP per person in constant dollars at the World Bank. Codes are precise; names are not.
  The first step is always to find the right code, using the source's website or a search function.
- **Units.** Read the units before you compute anything: percent or fraction, dollars or thousands of dollars,
  current or constant prices, monthly or annual, seasonally adjusted or not.
- **Vintages.** Statistical offices **revise** their numbers as better information arrives. The GDP growth
  rate you download today for 2024 may differ from the one published in 2025. Each release is a *vintage*.
  Always write down when you downloaded your data.

## B.2 Setup

Colab already has pandas, NumPy and Plotly. The data libraries of this appendix are not installed yet, so the
first code cell installs them with `%pip install`. This takes about half a minute, and you need to do it once
per Colab session.

> **Python note.** Lines that start with `%` are not Python: they are commands for the notebook itself.
> `%pip install name` installs a library from the Python Package Index ([PyPI](https://pypi.org/)), the
> online catalog of Python libraries. `-q` ("quiet") hides most of the messages. The library `imfp` asks for
> exact versions of pandas and requests that Colab may not have; `--no-deps` ("no dependencies") tells pip to
> keep Colab's own versions, which work fine. If you see a note saying *you may need to restart the kernel*,
> you can ignore it.

```python
# Install the data libraries this appendix uses (about 30 seconds, once per session)
%pip install -q wbgapi fredapi pandas-datareader sdmx1 dbnomics eurostat
%pip install -q --no-deps imfp
```

The setup cell loads the libraries we use everywhere and sets the look of the charts. Each data library is
imported in its own section, right where we first need it, so you can see which line belongs to which source.

```python
# Libraries used in every section
import numpy as np                      # numbers and arrays
import pandas as pd                     # data tables
import plotly.express as px             # quick charts from data tables
import plotly.io as pio

# One light blue/green look for every chart
BLUE, TEAL, GREEN, GRAY = "#16528c", "#008070", "#7fb23a", "#8a96a3"
pio.templates.default = "plotly_white"
pio.templates["plotly_white"].layout.update(width=860, height=480)   # same size in Colab and on the website
px.defaults.color_discrete_sequence = [BLUE, TEAL, GREEN, "#c4651a", "#8e5ea2", "#5aa0d8", "#0b4f47"]

# Readable tick labels for ratio (log) scales
LOG_TICKS = [100, 300, 1000, 3000, 10000, 30000, 100000]

# The prepared data files of the chapters live in the book's GitHub repository
BOOK_DATA = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/"

# The date of this run: data change over time, so we print it next to our results
TODAY = pd.Timestamp.today().strftime("%Y-%m-%d")
print("Data downloaded on", TODAY)
```

## B.3 FRED

[FRED](https://fred.stlouisfed.org/) (Federal Reserve Economic Data) is the first place to look for U.S.
macroeconomic data, and it has many international series too. Every series has a page on the FRED website.
For example, the U.S. unemployment rate lives at
[fred.stlouisfed.org/series/UNRATE](https://fred.stlouisfed.org/series/UNRATE): the code `UNRATE` is the last
part of the address. To find a code, type what you want in the search box of the FRED website.

FRED gives you three routes into Python. We try all three.

### B.3.1 Way 4: read the CSV file of a series

Every FRED series can be downloaded as a CSV file (a plain text table with values separated by commas) from
an address that ends with its code. `pd.read_csv` reads a CSV file, and it accepts a web address as easily as
a file on your computer. This route needs no extra library and no registration.

> **Python note.** `parse_dates=["observation_date"]` tells pandas that this column holds dates, so that
> charts put them on a time axis. `.tail()` shows the last five rows of a table, `.head()` the first five.

```python
# The address of a FRED series: a fixed beginning plus the series code
url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=UNRATE"
unrate = pd.read_csv(url, parse_dates=["observation_date"])
unrate.tail()
```

We will download several series, so we wrap these lines in a small **function**. Give it a code, and it
returns the table, with the date column renamed to the shorter `date`.

```python
def read_fred(code):
    """Download one FRED series as a table with the columns date and <code>."""
    url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=" + code
    table = pd.read_csv(url, parse_dates=["observation_date"])
    return table.rename(columns={"observation_date": "date"})

cpi = read_fred("CPIAUCSL")     # the consumer price index for all urban consumers
cpi.tail()
```

The consumer price index (CPI) is a price *level*. Inflation is its growth rate. With monthly data, the
inflation rate over the past 12 months is

$$\text{inflation}_t = \left(\frac{\text{CPI}_t}{\text{CPI}_{t-12}} - 1\right) \times 100 .$$

In pandas, `.shift(12)` moves a column down by 12 rows, so each row can see the value from 12 months earlier.

```python
cpi["inflation"] = (cpi["CPIAUCSL"] / cpi["CPIAUCSL"].shift(12) - 1) * 100

# Put unemployment and inflation side by side in one table, matched by date
fred = read_fred("UNRATE").merge(cpi[["date", "inflation"]], on="date")
fred = fred.rename(columns={"UNRATE": "Unemployment rate", "inflation": "Inflation rate (CPI, 12 months)"})
fred = fred[fred["date"] >= "1960-01-01"]
fred.tail()
```

Plotly Express draws one line per category when the table is in **long format**: one row per date *and*
series. `.melt` turns our wide table (one column per series) into a long one.

```python
fred_long = fred.melt(id_vars="date", var_name="series", value_name="percent")
latest = fred.dropna().iloc[-1]          # the last month with both numbers
print(f"Latest month: {latest['date']:%B %Y}")
print(f"Unemployment rate: {latest['Unemployment rate']:.1f} percent")
print(f"Inflation rate: {latest['Inflation rate (CPI, 12 months)']:.1f} percent")

fig = px.line(fred_long, x="date", y="percent", color="series",
              title="U.S. unemployment and inflation, monthly, from FRED",
              labels={"date": "", "percent": "Percent", "series": ""})
fig.update_layout(legend=dict(orientation="h", y=1.02, yanchor="bottom", x=0))
fig.show()
```

**Sources.** Data: U.S. Bureau of Labor Statistics through [FRED](https://fred.stlouisfed.org/), series
[`UNRATE`](https://fred.stlouisfed.org/series/UNRATE) (unemployment rate, seasonally adjusted) and
[`CPIAUCSL`](https://fred.stlouisfed.org/series/CPIAUCSL) (consumer price index, seasonally adjusted);
inflation is our own 12-month percent change. Unemployment and inflation are studied in
Chapters 7, 8 and 12 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.** Both series come from one line of code each. Inflation peaked in the 1970s and early
1980s, fell for decades, and jumped again in 2021–2022. Unemployment spikes in every recession; the spike of
April 2020 (the COVID-19 pandemic) is the highest in the chart.

### B.3.2 Way 1: `pandas-datareader`

The library [`pandas-datareader`](https://pandas-datareader.readthedocs.io/) reads FRED (and a few other
sources) into a pandas table. Its advantage: you can ask for several series in one call, and it lines them up
by date for you.

> **Python note.** `import pandas_datareader.data as web` loads the part of the library we need and gives it
> the short nickname `web`. Notice that you *install* `pandas-datareader` (with a hyphen) but *import*
> `pandas_datareader` (with an underscore): Python names cannot contain hyphens.

```python
import pandas_datareader.data as web

# Real GDP and real personal consumption, quarterly, billions of chained 2017 dollars
macro = web.DataReader(["GDPC1", "PCECC96"], "fred", start="2000-01-01")
macro["consumption share"] = macro["PCECC96"] / macro["GDPC1"]
macro.tail()
```

### B.3.3 Way 1: `fredapi`, with a free API key

The library [`fredapi`](https://github.com/mortada/fredapi) uses FRED's official **API** (application
programming interface: a web address designed for programs rather than people). It can also *search* FRED
from Python. To use it you need a free **API key**, a personal password for programs:

1. Create a free account at [fred.stlouisfed.org](https://fred.stlouisfed.org/) and request a key on the
   [API keys page](https://fredaccount.stlouisfed.org/apikeys). It is a string of 32 letters and digits.
2. In Colab, click the **key icon** (*Secrets*) in the left sidebar, choose *Add new secret*, name it
   `FRED_API_KEY`, paste your key as its value, and switch on *Notebook access*.
3. Run the cell below.

Never type a key directly into a notebook that you share: anybody who sees the notebook could use it. Colab
Secrets keep it out of the notebook. Without a key, the cell below just prints a message and moves on.

> **Python note.** `try:` runs a block of code, and `except:` says what to do if it fails, instead of stopping
> with an error. Here it fails outside Colab, or when no secret called `FRED_API_KEY` exists.

```python
FRED_API_KEY = None
try:
    from google.colab import userdata
    FRED_API_KEY = userdata.get("FRED_API_KEY")
except Exception:
    print("No FRED API key found, so this example is skipped. Follow steps 1-3 above to add one.")

if FRED_API_KEY:
    from fredapi import Fred
    fred_api = Fred(api_key=FRED_API_KEY)
    found = fred_api.search("real gross domestic product per capita")
    print(found[["title", "frequency_short", "units_short", "popularity"]].head(10))
    gdp = fred_api.get_series("GDPC1", observation_start="2020-01-01")
    print(gdp.tail())
```

**Your turn.** Use `read_fred` to download the 10-year Treasury bond yield, code `DGS10`, and the federal funds
rate, code `FEDFUNDS`. Print the last rows of each. Which one is monthly, and which one is daily?

**Hint.**

`bond = read_fred("DGS10")` and then `bond.tail()`. Look at the dates in the first column: consecutive days
or the first day of each month? You can also open
[fred.stlouisfed.org/series/DGS10](https://fred.stlouisfed.org/series/DGS10) to check.

## B.4 World Bank: `wbgapi`

The World Bank's [World Development Indicators](https://databank.worldbank.org/source/world-development-indicators)
(WDI) are the standard source for comparing countries over time. The library
[`wbgapi`](https://pypi.org/project/wbgapi/), written by the World Bank, reads them. We import it with the
nickname `wb`.

The first job is to find the code of an indicator. `wb.series.info(q=...)` searches the indicator names.

```python
import wbgapi as wb

wb.series.info(q="GDP per capita")
```

The list shows the same idea measured in different ways: current or constant dollars, at market exchange rates
or at purchasing power parity (PPP). `NY.GDP.PCAP.KD`, in constant 2015 U.S. dollars, removes inflation, so it
is the one to use for growth over time. Countries have three-letter codes, which `wb.economy.info` finds.

```python
wb.economy.info(q="Korea")
```

`wb.data.DataFrame(indicator, countries, time=...)` downloads the data. `numericTimeKeys=True` labels the
years as numbers (`2020`) instead of text (`"YR2020"`), and `labels=True` adds the country names.

```python
countries = ["USA", "CHN", "IND", "KOR", "BRA"]
gdppc = wb.data.DataFrame("NY.GDP.PCAP.KD", countries, time=range(1960, 2030),
                          numericTimeKeys=True, labels=True)
gdppc.iloc[:, :6]          # all rows, the first 6 columns
```

The table is **wide**: one row per country and one column per year. As in B.3, we melt it into a long table
for Plotly. A ratio (log) scale shows growth rates as slopes, so that equal slopes mean equal growth rates
(Appendix A, Section A.5.5).

```python
gdppc_long = gdppc.melt(id_vars="Country", var_name="year", value_name="gdp_pc").dropna()
print("Years:", gdppc_long["year"].min(), "to", gdppc_long["year"].max())

fig = px.line(gdppc_long, x="year", y="gdp_pc", color="Country", log_y=True,
              title="GDP per person in five economies, World Bank WDI",
              labels={"year": "", "gdp_pc": "GDP per person, constant 2015 dollars (ratio scale)",
                      "Country": ""})
fig.update_yaxes(tickvals=LOG_TICKS, tickformat=",")
fig.show()
```

**Sources.** Data: World Bank, [World Development Indicators](https://databank.worldbank.org/source/world-development-indicators),
series [`NY.GDP.PCAP.KD`](https://data.worldbank.org/indicator/NY.GDP.PCAP.KD) (GDP per capita, constant 2015
U.S. dollars), downloaded with `wbgapi`. Growth across countries is the subject of Chapter 3
of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.** China's and Korea's lines are the steepest: their incomes grew fastest. Brazil's line
is much flatter after 1980: its income per person grew slowly.

### A snapshot across all countries

`wbgapi` can download several indicators for every country at once. Below we take GDP per person at PPP
(the right measure for comparing living standards across countries) and life expectancy in one year.
`columns="series"` puts each indicator in its own column, and `skipAggs=True` leaves out groups of countries
such as "World" or "Euro area".

```python
YEAR = 2023
snapshot = wb.data.DataFrame(["NY.GDP.PCAP.PP.KD", "SP.DYN.LE00.IN"], "all", time=YEAR,
                             skipAggs=True, columns="series", labels=True)
snapshot = snapshot.rename(columns={"NY.GDP.PCAP.PP.KD": "gdp_pc_ppp", "SP.DYN.LE00.IN": "life_expectancy"})
snapshot = snapshot.dropna()
print(len(snapshot), "countries have both numbers in", YEAR)
snapshot.head()
```

`wb.economy.DataFrame` lists every economy with its region and **income group**. We merge the income group
into our table, and a dictionary turns the World Bank's codes into names.

```python
economies = wb.economy.DataFrame(skipAggs=True)
income_names = {"HIC": "High income", "UMC": "Upper middle income",
                "LMC": "Lower middle income", "LIC": "Low income"}
economies["income group"] = economies["incomeLevel"].map(income_names)
snapshot = snapshot.merge(economies[["income group"]], left_index=True, right_index=True)
snapshot["income group"].value_counts()
```

```python
fig = px.scatter(snapshot, x="gdp_pc_ppp", y="life_expectancy", color="income group", log_x=True,
                 hover_name="Country",
                 category_orders={"income group": list(income_names.values())},
                 title=f"Richer countries live longer ({YEAR}), World Bank WDI",
                 labels={"gdp_pc_ppp": "GDP per person, PPP, constant 2021 international dollars (ratio scale)",
                         "life_expectancy": "Life expectancy at birth, years", "income group": ""})
fig.update_xaxes(tickvals=LOG_TICKS, tickformat=",")
fig.show()
```

**Sources.** Data: World Bank, [World Development Indicators](https://databank.worldbank.org/source/world-development-indicators),
series [`NY.GDP.PCAP.PP.KD`](https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.KD) (GDP per capita, PPP,
constant 2021 international dollars) and [`SP.DYN.LE00.IN`](https://data.worldbank.org/indicator/SP.DYN.LE00.IN)
(life expectancy at birth); income groups from the
[World Bank country classification](https://datahelpdesk.worldbank.org/knowledgebase/articles/906519).
Chart: related to the discussion of income levels in Chapter 3 of Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.** Life expectancy rises steeply with income among poor countries and flattens among rich
ones. Hover over a dot to see the country's name.

**Your turn.** Search for the indicator code of the **unemployment rate** with `wb.series.info(q="unemployment")`,
then download it for Spain, Germany and South Africa (codes `ESP`, `DEU`, `ZAF`) from 2000 on and show the table.

**Hint.**

The modeled ILO estimate is `SL.UEM.TOTL.ZS`. Then:
`wb.data.DataFrame("SL.UEM.TOTL.ZS", ["ESP", "DEU", "ZAF"], time=range(2000, 2030), numericTimeKeys=True, labels=True)`.

## B.5 IMF: `imfp`

The International Monetary Fund publishes the [World Economic Outlook](https://www.imf.org/en/Publications/WEO)
(WEO) twice a year, in April and October. Its database has GDP growth, inflation, unemployment and government
debt for about 190 countries, and, unlike most sources, **forecasts** for the next five years. The library
[`imfp`](https://pypi.org/project/imfp/) reads it, and every other dataset on the [IMF's data portal](https://data.imf.org/),
in four steps:

1. `imf_get_dataflows()`: which datasets exist?
2. `imf_get_datastructure(dataset)`: which dimensions does a dataset have (country, indicator, frequency)?
3. `imf_get_codelists(dimension, dataset)`: which codes can each dimension take?
4. `imf_get(dataset, {dimension: codes})`: download the data.

```python
import imfp

# Step 1: the IMF's datasets; .str.contains keeps the rows whose name contains a word
datasets = imfp.imf_get_dataflows()
print(len(datasets), "datasets")
datasets[datasets["name"].str.contains("World Economic Outlook")][["id", "name"]]
```

The dataset called just `WEO` is the latest edition; the others are older editions (vintages), kept so that
you can see what the IMF predicted at the time.

```python
# Step 2: the dimensions of the WEO
print(imfp.imf_get_datastructure("WEO"))

# Step 3: the indicator codes; we keep those about GDP at constant prices
indicators = imfp.imf_get_codelists("INDICATOR", "WEO")
indicators[indicators["name"].str.contains("constant prices", case=False)][["code", "name"]]
```

`NGDP_RPCH` is the growth rate of real GDP ("constant prices, percent change"). Step 4 downloads it for five
countries. The columns `TIME_PERIOD` and `OBS_VALUE` hold the year and the value.

```python
# Step 4: the data
weo = imfp.imf_get("WEO", {"COUNTRY": ["USA", "CHN", "IND", "DEU", "BRA"], "INDICATOR": "NGDP_RPCH"})
weo["year"] = weo["TIME_PERIOD"].astype(int)            # the years arrive as text: make them numbers
names = {"USA": "United States", "CHN": "China", "IND": "India", "DEU": "Germany", "BRA": "Brazil"}
weo["country"] = weo["COUNTRY"].map(names)
weo = weo[weo["year"] >= 2000]
print("Years:", weo["year"].min(), "to", weo["year"].max())
weo[["country", "year", "OBS_VALUE", "COUNTRY_UPDATE_DATE"]].tail()
```

The latest years are **projections**. In the most recent WEO, the numbers from the current year on are
forecasts for most countries (for a few, the last year or two of "data" are estimates too). We shade them.

```python
FIRST_FORECAST = pd.Timestamp.today().year       # the current year
fig = px.line(weo, x="year", y="OBS_VALUE", color="country", markers=True,
              title="Real GDP growth with IMF forecasts, World Economic Outlook",
              labels={"year": "", "OBS_VALUE": "Real GDP growth, percent per year", "country": ""})
fig.add_vrect(x0=FIRST_FORECAST - 0.5, x1=weo["year"].max() + 0.5, fillcolor=GRAY, opacity=0.15,
              line_width=0, annotation_text="IMF forecasts", annotation_position="top left")
fig.add_hline(y=0, line_color=GRAY, line_width=1)
fig.show()
```

**Sources.** Data: International Monetary Fund, [World Economic Outlook database](https://www.imf.org/en/Publications/WEO/weo-database),
indicator `NGDP_RPCH` (gross domestic product, constant prices, percent change), downloaded from the
[IMF data portal](https://data.imf.org/) with `imfp`. Growth over the business cycle is the
subject of Chapter 9 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.** Actual growth jumps around: the 2009 financial crisis and the 2020 pandemic stand out.
The forecasts are smooth lines, because the IMF assumes that each economy returns gradually to its normal
growth rate.

**Your turn.** Download the WEO **unemployment rate** (indicator code `LUR`) for the same five countries and
draw it with `px.line`. Which country has the highest unemployment rate in the latest forecast year?

**Hint.**

Copy the Step 4 cell and replace `"NGDP_RPCH"` by `"LUR"`. Some countries have no unemployment data in the
WEO; their lines will be missing. To see the last year, use `table[table["year"] == table["year"].max()]`.

## B.6 SDMX: one library for many agencies (`sdmx1`)

Many central banks and statistical agencies share one standard for publishing data, called **SDMX**
(Statistical Data and Metadata eXchange). The library [`sdmx1`](https://sdmx1.readthedocs.io/) (imported as
`sdmx`) speaks this standard, so the same few lines of code work for the ECB, the IMF, the OECD, Eurostat and
others. Here is the list of agencies it knows:

```python
import sdmx

print(sdmx.list_sources())
```

In SDMX, every series is identified by a **key**: one code for each dimension of the dataset. The ECB's
exchange-rate dataset `EXR` has the dimensions frequency (`M` = monthly), currency (`USD`), the currency it is
measured against (`EUR`), the type of rate (`SP00` = spot rate) and how it is summarized (`A` = average over the
period). You can browse the series and their keys on the [ECB Data Portal](https://data.ecb.europa.eu/data/datasets/EXR).

> **Python note.** `sdmx.to_pandas` returns a pandas **Series** (a single column with an index), and
> `.reset_index()` turns it into a table with one column per dimension and a `value` column.

```python
ecb = sdmx.Client("ECB")
key = {"FREQ": "M", "CURRENCY": "USD", "CURRENCY_DENOM": "EUR", "EXR_TYPE": "SP00", "EXR_SUFFIX": "A"}
message = ecb.data("EXR", key=key, params={"startPeriod": "1999"})
usd = sdmx.to_pandas(message).reset_index()
usd["date"] = pd.to_datetime(usd["TIME_PERIOD"])
usd[["date", "value"]].tail()
```

```python
print(f"Lowest: {usd['value'].min():.2f} dollars per euro, in {usd.loc[usd['value'].idxmin(), 'date']:%B %Y}")
print(f"Highest: {usd['value'].max():.2f} dollars per euro, in {usd.loc[usd['value'].idxmax(), 'date']:%B %Y}")

fig = px.line(usd, x="date", y="value",
              title="How many U.S. dollars one euro buys, monthly average, ECB",
              labels={"date": "", "value": "U.S. dollars per euro"})
fig.update_traces(line_color=BLUE)
fig.show()
```

**Sources.** Data: European Central Bank, [ECB Data Portal](https://data.ecb.europa.eu/data/datasets/EXR),
series `EXR.M.USD.EUR.SP00.A` (euro reference exchange rate, U.S. dollar, monthly average), downloaded with
`sdmx1`. Exchange rates are the subject of Chapter 20 of Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.** Exchange rates move a lot: the euro has been worth well below one dollar and well above
1.5 dollars. A higher line means a stronger euro.

### The same code for another agency

To prove the point, here is Eurostat's annual unemployment rate (the table `une_rt_a` that Section B.7 uses),
this time through `sdmx1`. Only the agency (`ESTAT`), the dataset and the key change. Here the key is written as
one text, with the codes of the dimensions in their fixed order, separated by dots: frequency, age, unit, sex and
country. A `+` asks for several codes at once: Spain (`ES`) and Germany (`DE`).

```python
estat = sdmx.Client("ESTAT")
message = estat.data("une_rt_a", key="A.Y15-74.PC_ACT.T.ES+DE")
unemployment = sdmx.to_pandas(message).reset_index()
unemployment[["geo", "TIME_PERIOD", "value"]].tail()
```

**Your turn.** Change the ECB key to download the monthly exchange rate of the **Japanese yen** (`JPY`) or the
**British pound** (`GBP`) against the euro since 1999, and draw it.

**Hint.**

Copy the ECB cell and change `"CURRENCY": "USD"` to `"CURRENCY": "JPY"`. Then copy the chart cell, replacing
`usd` by the name of your new table.

## B.7 Eurostat: the `eurostat` package

[Eurostat](https://ec.europa.eu/eurostat/data/database) is the statistical office of the European Union.
Every table in its database has a code, shown next to its name on the website. For example, `une_rt_a` is the
annual unemployment rate. The library [`eurostat`](https://pypi.org/project/eurostat/) downloads a table by
its code. Big tables have many dimensions, so first we ask which ones exist.

```python
import eurostat

print(eurostat.get_pars("une_rt_a"))      # the dimensions of the table
```

`filter_pars` keeps only the rows we want: all ages from 15 to 74, both sexes (`T` = total), and the rate as a
percentage of the labor force (`PC_ACT`). The table arrives in wide format, with one column per year.

```python
filters = {"age": "Y15-74", "sex": "T", "unit": "PC_ACT"}
eu_unemp = eurostat.get_data_df("une_rt_a", filter_pars=filters)
eu_unemp = eu_unemp.rename(columns={"geo\\TIME_PERIOD": "geo"})     # a shorter name for the country column
LAST = eu_unemp.columns[-1]          # the last column is the latest year
eu_unemp.iloc[:5, :8]
```

The empty cells (`NaN`, "not a number", the way pandas marks missing values) in the first years are normal:
the series of many countries start later. The countries have two-letter codes (`EL` is Greece, `EU27_2020` the
European Union). `get_dic` gives their
names, as a list of (code, name) pairs, which `dict` turns into a dictionary.

```python
geo_names = dict(eurostat.get_dic("une_rt_a", "geo"))
eu_unemp["country"] = eu_unemp["geo"].map(geo_names)
eu_unemp.loc[eu_unemp["geo"] == "EU27_2020", "country"] = "European Union"   # a shorter label

latest = eu_unemp[["geo", "country", LAST]].dropna().sort_values(LAST)
latest = latest[~latest["geo"].str.startswith("EA")]          # drop the euro-area aggregates
print("Year:", LAST, "-", len(latest) - 1, "countries and the European Union")
latest.tail()
```

```python
latest["group"] = "Country"
latest.loc[latest["geo"] == "EU27_2020", "group"] = "European Union"

fig = px.bar(latest, x=LAST, y="country", color="group", orientation="h", height=750,
             color_discrete_map={"Country": TEAL, "European Union": BLUE},
             title=f"Unemployment rates in Europe, {LAST}, Eurostat",
             labels={LAST: "Unemployment rate, percent of the labor force (ages 15-74)", "country": "",
                     "group": ""})
fig.update_yaxes(categoryorder="total ascending")      # sort all bars by length, the EU bar included
fig.show()
```

**Sources.** Data: Eurostat, [table `une_rt_a`](https://ec.europa.eu/eurostat/databrowser/view/une_rt_a/default/table)
(unemployment by sex and age, annual data), ages 15–74, downloaded with the `eurostat` package.
Unemployment is the subject of Chapter 7 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.** Unemployment rates differ a lot across Europe, even inside one common market and, for
many countries, one common currency. Spain and Finland have the highest rates in the European Union;
some countries of the Western Balkans, outside the Union, are higher still.

**Your turn.** Draw the unemployment rate of **youth** (ages 15 to 24) instead. Which countries are at the top?

**Hint.**

Change the age filter to `"Y15-24"` in the `filters` dictionary and run the cells of this section again. Do not
forget to change the axis label of the chart.

## B.8 DBnomics: one door to many providers

[DBnomics](https://db.nomics.world/) collects the data of many providers (the IMF, OECD, Eurostat, ECB, BIS,
national statistical offices and more) in one place, with one search website and one Python library. Each
series has an address of the form *provider / dataset / series*. You find it by searching the DBnomics website:
the address is shown on every series page.

The function `fetch_series` takes one or several such addresses:

```python
from dbnomics import fetch_series

us_growth = fetch_series("IMF/WEO:latest/USA.NGDP_RPCH.pcent_change")
print(us_growth.columns.tolist())
us_growth[["series_name", "period", "value"]].tail()
```

You can also give the provider, the dataset and the codes of each dimension. Below we take the OECD's monthly
unemployment rates for five countries, from its *Key Economic Indicators* dataset.

```python
oecd = fetch_series("OECD", "DSD_KEI@DF_KEI",
                    dimensions={"REF_AREA": ["USA", "JPN", "DEU", "FRA", "GBR"], "FREQ": ["M"],
                                "MEASURE": ["UNEMP"]})
oecd = oecd[oecd["period"] >= "2000-01-01"]
print("Latest month:", f"{oecd['period'].max():%B %Y}")

fig = px.line(oecd, x="period", y="value", color="Reference area",
              title="Unemployment rates in five rich economies, monthly, OECD via DBnomics",
              labels={"period": "", "value": "Unemployment rate, percent", "Reference area": ""})
fig.show()
```

**Sources.** Data: OECD, [Key Economic Indicators](https://data-explorer.oecd.org/) (dataset `DSD_KEI@DF_KEI`,
measure `UNEMP`, monthly unemployment rate), through [DBnomics](https://db.nomics.world/OECD/DSD_KEI@DF_KEI).
Unemployment across countries is discussed in Chapter 7 of Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.** The U.S. rate jumps far higher in 2020 than the others: European countries and Japan
protected jobs with short-time work schemes, while U.S. firms laid workers off and rehired them later.

> **Watch out.** DBnomics keeps a *copy* of each provider's data, and some copies lag behind the original by
> months. Always look at the latest date, as the cell above does, before you rely on it.

**Your turn.** Look up the U.S. series of central bank policy rates from the BIS on DBnomics, with the address
`"BIS/WS_CBPOL/M.US"`. What is the latest month in the DBnomics copy?

**Hint.**

`rates = fetch_series("BIS/WS_CBPOL/M.US")`, then `rates[["period", "value"]].tail()`. Compare the last date
with today's date. Try `"M.XM"` (the euro area) and `"M.JP"` (Japan) too.

## B.9 Reading data files straight from the web

Some of the most important datasets in macroeconomics have no Python library. They are published as files,
in CSV, Excel or Stata format. pandas reads all of them from a web address:

| File type | pandas function | Example |
|---|---|---|
| CSV (`.csv`) | `pd.read_csv(address)` | FRED, Our World in Data, this book's files |
| Excel (`.xlsx`) | `pd.read_excel(address, sheet_name=...)` | Maddison Project Database |
| Stata (`.dta`) | `pd.read_stata(address)` | Penn World Table |

The only hard part is finding the address of the file. The examples below show how.

### B.9.1 The Penn World Table

The [Penn World Table](https://www.rug.nl/ggdc/productivity/pwt/) (PWT) measures real GDP, employment, hours,
capital and productivity in a way that can be compared across countries. Chapters 3 to 6 use it a lot. Its
files are stored at [DataverseNL](https://dataverse.nl/dataset.xhtml?persistentId=doi:10.34894/FABVLR), a data
archive. Each dataset there has a permanent identifier (a DOI), and Dataverse has an API that lists the files of
a dataset with their numbers.

> **Python note.** The library `requests` downloads anything from the web. `.json()` reads the reply, which
> comes in JSON format (nested lists and dictionaries), and `pd.json_normalize` flattens it into a table.

```python
import requests

files_api = "https://dataverse.nl/api/datasets/:persistentId/versions/:latest/files"
reply = requests.get(files_api, params={"persistentId": "doi:10.34894/FABVLR"})   # PWT 11.0
pwt_files = pd.json_normalize(reply.json()["data"])
pwt_files[["dataFile.id", "dataFile.filename", "dataFile.filesize"]]
```

The main file is `pwt110.dta`, a Stata file. Its download address is
`https://dataverse.nl/api/access/datafile/` followed by the file's id. (The Excel version, `pwt110.xlsx`, works
too: read it with `pd.read_excel(address, sheet_name="Data")`. The Stata file is smaller and faster.)

```python
PWT_ID = pwt_files.loc[pwt_files["dataFile.filename"] == "pwt110.dta", "dataFile.id"].iloc[0]
PWT_URL = f"https://dataverse.nl/api/access/datafile/{PWT_ID}"
print("Downloading", PWT_URL, "... (about 4 MB)")
pwt = pd.read_stata(PWT_URL)
print(pwt.shape[0], "rows,", pwt.shape[1], "columns,", pwt["countrycode"].nunique(), "countries,",
      int(pwt["year"].min()), "to", int(pwt["year"].max()))
pwt[["countrycode", "country", "year", "rgdpo", "emp", "pop"]].tail()
```

The variable `rgdpo` is real GDP on the output side, in millions of 2021 dollars at PPP, and `emp` is the number
of people employed, in millions. Their ratio is **GDP per worker**, a measure of labor productivity. We compare
it with the United States, year by year.

```python
pwt["gdp_per_worker"] = pwt["rgdpo"] / pwt["emp"]
us = pwt[pwt["countrycode"] == "USA"][["year", "gdp_per_worker"]]
us = us.rename(columns={"gdp_per_worker": "us_gdp_per_worker"})
pwt = pwt.merge(us, on="year")
pwt["relative_to_us"] = 100 * pwt["gdp_per_worker"] / pwt["us_gdp_per_worker"]

catch_up = pwt[pwt["countrycode"].isin(["KOR", "DEU", "MEX", "BRA", "CHN", "IND"]) & (pwt["year"] >= 1960)]
fig = px.line(catch_up, x="year", y="relative_to_us", color="country",
              title="GDP per worker relative to the United States, Penn World Table 11.0",
              labels={"year": "", "relative_to_us": "GDP per worker, United States = 100", "country": ""})
fig.show()
```

**Sources.** Data: Feenstra, Inklaar and Timmer (2015), [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/),
file `pwt110.dta` from [DataverseNL](https://dataverse.nl/dataset.xhtml?persistentId=doi:10.34894/FABVLR);
GDP per worker is `rgdpo / emp`. Chart: related to the productivity comparisons of Chapters 3 and 4
of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.** Korea's line climbs steadily: a worker there produced less than a tenth of what a U.S.
worker produced in 1960, and well over half by the 2020s. China's climb starts later, around 2000. Mexico moved
the other way: relative to the United States, its workers produce much less today than in 1980.

### B.9.2 The Maddison Project Database

The [Maddison Project Database](https://www.rug.nl/ggdc/historicaldevelopment/maddison/) estimates GDP per
person and population over two thousand years. It is one Excel file with several sheets (`Notes`, `Sources`,
`GDPpc`, `Population`, `Full data`, ...). The sheet `Full data` is already in long format. It is stored at
DataverseNL too, so we use the same kind of address.

```python
MADDISON_URL = "https://dataverse.nl/api/access/datafile/421302"     # mpd2023_web.xlsx
print("Downloading", MADDISON_URL, "... (about 5 MB, may take 20 seconds)")
maddison = pd.read_excel(MADDISON_URL, sheet_name="Full data")
print(maddison.shape[0], "rows,", maddison["countrycode"].nunique(), "countries,",
      maddison["year"].min(), "to", maddison["year"].max())
maddison.tail()
```

```python
long_run = maddison[maddison["countrycode"].isin(["GBR", "USA", "JPN", "CHN", "IND"])]
long_run = long_run[long_run["year"] >= 1820].dropna(subset=["gdppc"])

fig = px.line(long_run, x="year", y="gdppc", color="country", log_y=True,
              title="Two centuries of GDP per person, Maddison Project Database 2023",
              labels={"year": "", "gdppc": "GDP per person, 2011 dollars (ratio scale)", "country": ""})
fig.update_yaxes(tickvals=LOG_TICKS, tickformat=",")
fig.show()
```

**Sources.** Data: Bolt and van Zanden (2024), [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023),
file `mpd2023_web.xlsx` from [DataverseNL](https://dataverse.nl/dataset.xhtml?persistentId=doi:10.34894/INZBF2).
Chart: inspired by the long-run growth facts of Chapter 3 of Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.** Around 1820 the five economies were much closer than today. The United Kingdom and the
United States pulled away first; Japan caught up in the 20th century; China and India took off only in the
last few decades.

### B.9.3 Our World in Data

[Our World in Data](https://ourworldindata.org/) (OWID) turns data from many sources into charts. Below
every chart there is a *Download* button, and the CSV file of a chart always has the chart's address followed
by `.csv`. For example, the chart at
[ourworldindata.org/grapher/share-of-population-in-extreme-poverty](https://ourworldindata.org/grapher/share-of-population-in-extreme-poverty)
has its data at the same address plus `.csv`.

OWID asks programs to say who they are, with a **User-Agent** header (a short label sent with the request).
In pandas, `storage_options` passes it along; without it, OWID sometimes refuses the download.

```python
OWID_URL = "https://ourworldindata.org/grapher/share-of-population-in-extreme-poverty.csv"
poverty = pd.read_csv(OWID_URL, storage_options={"User-Agent": "Our World In Data data fetch/1.0"})
SHARE = poverty.columns[3]           # the column with the poverty rate (its name is long)
print("Column:", SHARE)
poverty.tail()
```

```python
regions = ["World", "Sub-Saharan Africa (WB)", "South Asia (WB)", "East Asia and Pacific (WB)",
           "Latin America and Caribbean (WB)"]
poor = poverty[poverty["Entity"].isin(regions) & (poverty["Year"] >= 1990)]

fig = px.line(poor, x="Year", y=SHARE, color="Entity",
              category_orders={"Entity": regions},
              title="Share of people in extreme poverty, by region, Our World in Data",
              labels={"Year": "", SHARE: "Percent of the population", "Entity": ""})
fig.show()
```

**Sources.** Data: World Bank, [Poverty and Inequality Platform](https://pip.worldbank.org/), as processed by
[Our World in Data](https://ourworldindata.org/grapher/share-of-population-in-extreme-poverty) (share of the
population living below the international poverty line of 3 dollars a day, in 2021 prices). The most recent
years are World Bank projections from older household surveys. Chart: related to the discussion of
growth and poverty in Chapter 3 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.** Extreme poverty in East Asia fell from a majority of the population in 1990 to almost
nothing, mostly because of growth in China. Sub-Saharan Africa now holds most of the world's extreme poor.

### B.9.4 This book's own data files

Every chapter notebook reads its data the same way: `pd.read_csv` with the address of a CSV file in the
book's [GitHub repository](https://github.com/quarcs-lab/macro102-site/tree/main/data). On GitHub, the
*Raw* button of a file gives its plain address, which starts with `https://raw.githubusercontent.com/`.
Each chapter folder has a `README.md` that says where every file comes from.

```python
# The U.S. unemployment rate prepared for Chapter 7 (folder data/ch07)
book_unrate = pd.read_csv(BOOK_DATA + "ch07/fig7-2.csv", parse_dates=["date"])
print("From", f"{book_unrate['date'].min():%B %Y}", "to", f"{book_unrate['date'].max():%B %Y}")
book_unrate.tail()
```

**Your turn.** Use the Penn World Table already in memory (`pwt`) to draw the **human capital index** `hc`
(based on years of schooling and the returns to education) for Korea, India and the United States since 1950.

**Hint.**

Select the countries with `pwt[pwt["countrycode"].isin(["KOR", "IND", "USA"])]`, then use
`px.line(table, x="year", y="hc", color="country")`.

## B.10 Putting it together: one number, many sources

How fast has income per person grown in the United States since 2000? Five of our sources can answer, and we
already know how to reach each of them. We collect U.S. real GDP per person from each one into a single table
with one column per source.

- **FRED:** series `A939RX0Q048SBEA` (real GDP per capita, quarterly), averaged over each year.
- **World Bank:** `NY.GDP.PCAP.KD` (constant 2015 dollars).
- **IMF WEO:** `NGDPRPC` (GDP per capita, constant prices, national currency).
- **Penn World Table:** `rgdpna / pop` (real GDP from the national accounts, per person).
- **Maddison Project:** `gdppc`.

```python
# FRED: quarterly data, so we average the four quarters of each year
fred_pc = read_fred("A939RX0Q048SBEA")
fred_pc["year"] = fred_pc["date"].dt.year
fred_pc = fred_pc[fred_pc["year"] < pd.Timestamp.today().year]     # complete years only
fred_pc = fred_pc.groupby("year")["A939RX0Q048SBEA"].mean().rename("FRED")

# World Bank
wb_pc = wb.data.DataFrame("NY.GDP.PCAP.KD", "USA", time=range(1990, 2030), numericTimeKeys=True)
wb_pc = wb_pc.T["USA"].rename("World Bank")    # .T swaps rows and columns: years become rows

# IMF World Economic Outlook
imf_pc = imfp.imf_get("WEO", {"COUNTRY": "USA", "INDICATOR": "NGDPRPC"})
imf_pc["year"] = imf_pc["TIME_PERIOD"].astype(int)
imf_pc = imf_pc.set_index("year")["OBS_VALUE"].rename("IMF WEO")
print(fred_pc.tail(3), wb_pc.tail(3), imf_pc.tail(3), sep="\n\n")
```

```python
# Penn World Table and Maddison: already in memory from B.9
us_pwt = pwt[pwt["countrycode"] == "USA"].copy()
us_pwt["gdp_pc"] = us_pwt["rgdpna"] / us_pwt["pop"]
pwt_pc = us_pwt.set_index("year")["gdp_pc"].rename("Penn World Table")
pwt_pc.index = pwt_pc.index.astype(int)

mad_pc = maddison[maddison["countrycode"] == "USA"].set_index("year")["gdppc"].rename("Maddison")

# One table: pd.concat puts the five columns side by side, matching the years
sources = pd.concat([fred_pc, wb_pc, imf_pc, pwt_pc, mad_pc], axis=1).sort_index()
sources.loc[2000:]
```

The five columns are in different units: chained 2017 dollars, constant 2015 dollars, PPP dollars and so on.
To compare them, we turn each into an **index** equal to 100 in 2000. Then we compute the average annual
growth rate between 2000 and the last year that all five sources cover:

$$g = \left(\frac{y_{\text{end}}}{y_{2000}}\right)^{1/(\text{end} - 2000)} - 1 .$$

```python
END = int(sources.dropna().index.max())       # the last year with all five sources
index = 100 * sources.loc[2000:END] / sources.loc[2000]
growth = 100 * ((sources.loc[END] / sources.loc[2000]) ** (1 / (END - 2000)) - 1)
print(f"Average annual growth of U.S. real GDP per person, 2000-{END}, percent:")
print(growth.round(2).to_string())
```

```python
index_long = index.reset_index(names="year").melt(id_vars="year", var_name="source", value_name="index")
fig = px.line(index_long, x="year", y="index", color="source",
              title=f"U.S. real GDP per person in five sources, 2000 = 100 (2000-{END})",
              labels={"year": "", "index": "Index, 2000 = 100", "source": ""})
fig.show()
```

**Sources.** Data: U.S. Bureau of Economic Analysis through [FRED](https://fred.stlouisfed.org/series/A939RX0Q048SBEA)
(`A939RX0Q048SBEA`); World Bank, [World Development Indicators](https://data.worldbank.org/indicator/NY.GDP.PCAP.KD)
(`NY.GDP.PCAP.KD`); IMF, [World Economic Outlook](https://www.imf.org/en/Publications/WEO/weo-database)
(`NGDPRPC`); [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`rgdpna`, `pop`);
[Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023)
(`gdppc`). Chart: related to the measurement of growth in Chapters 2 and 3 of Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.** The five sources tell the same story, but not with exactly the same numbers. In our run,
FRED, the World Bank and the IMF, which all copy the latest official U.S. numbers, agree almost exactly. The
Penn World Table and the Maddison Project show slower growth. Why do sources differ?

- **Vintages.** Each source copied the official U.S. numbers at a different time, and the BEA revises GDP
  every year. FRED is updated within days; the Penn World Table and the Maddison Project only every few years.
- **Population.** GDP per person divides by population, and the sources use different population estimates
  (from the Census Bureau, the United Nations or their own).
- **Prices and methods.** The sources measure real GDP in different base years and, for the Penn World Table and
  the Maddison Project, convert it with their own international prices.

The lesson: always say where a number comes from, and compare sources when a result matters.

**Your turn.** Repeat the comparison for **2010 to the last common year**. Are the differences between the
sources larger or smaller than for 2000 onwards?

**Hint.**

In the cell that computes `index` and `growth`, replace each `2000` by `2010`. Remember the exponent:
`1 / (END - 2010)`.

## B.11 Good habits and going further

### Keep a copy and record your sources

- **Save what you download.** Sources change, revise and sometimes move their files. `table.to_csv("name.csv")`
  saves a table in the Colab session (see the *Files* icon in the left sidebar). A Colab session is temporary,
  so download the file to your computer from there, or save it in your Google Drive.
- **Write down the source, the series code and the date** next to every result, as the **Sources** notes in
  this book do. `TODAY`, defined in the setup cell, holds the date of your download.
- **Check the units and the latest date** before you compute anything (`.tail()` is your friend).
- **Keep keys secret.** Store API keys in Colab Secrets, never in the notebook.
- **Be polite to the servers.** Download what you need once and reuse the table, instead of downloading the
  same data again in every cell.

```python
# Save a table with the download date in its name
file_name = f"us_unemployment_inflation_{TODAY}.csv"
fred.to_csv(file_name, index=False)
print("Saved", file_name)
```

### When a download fails

Servers are sometimes down, busy or changed. A download that fails stops the notebook with an error, often an
`HTTPError` or a `ConnectionError`. Wait a minute and run the cell again. If it keeps failing, `try` and
`except` let you fall back on a copy, such as the prepared file of this book:

```python
try:
    unemployment_rate = read_fred("UNRATE")
    print("Downloaded from FRED")
except Exception as problem:
    print("FRED did not answer:", problem)
    unemployment_rate = pd.read_csv(BOOK_DATA + "ch07/fig7-2.csv", parse_dates=["date"])
    print("Using the copy stored in the book's repository instead")
```

### Common errors and how to fix them

| Error message | What it usually means | What to do |
|---|---|---|
| `ModuleNotFoundError: No module named 'wbgapi'` | the library is not installed in this session | run the `%pip install` cell of Section B.2 again |
| `HTTPError: HTTP Error 404: Not Found` | the web address or the series code is wrong | check the code on the source's website; copy it exactly |
| `HTTPError: HTTP Error 403: Forbidden` | the server refused the program | add a User-Agent, as for Our World in Data (B.9.3) |
| `HTTPError: HTTP Error 429` or `503` | too many requests, or the server is busy | wait a minute and try again; download less often |
| `KeyError: 'value'` | a column name that does not exist | print `table.columns` and use the exact name |
| an empty table | no data for this combination of codes | check each code of the key; try fewer filters |
| `ValueError` in `pd.read_excel` | wrong sheet name | open the file in a spreadsheet and check the sheet names |

### Where to learn more

- **FRED:** the [FRED website](https://fred.stlouisfed.org/) and [`fredapi`](https://github.com/mortada/fredapi);
  [`pandas-datareader`](https://pandas-datareader.readthedocs.io/en/latest/remote_data.html) also reads other sources.
- **World Bank:** the [`wbgapi` documentation](https://pypi.org/project/wbgapi/) and the
  [World Bank data catalog](https://datacatalog.worldbank.org/).
- **IMF:** the [`imfp` documentation](https://promptlytechnologies.com/imfp/) and the [IMF data portal](https://data.imf.org/).
- **SDMX:** the [`sdmx1` documentation](https://sdmx1.readthedocs.io/), with examples for each agency.
- **Eurostat:** the [`eurostat` package](https://pypi.org/project/eurostat/) and the
  [Eurostat data browser](https://ec.europa.eu/eurostat/databrowser/).
- **DBnomics:** the [DBnomics website](https://db.nomics.world/) and its
  [Python client](https://git.nomics.world/dbnomics/dbnomics-python-client).
- **Penn World Table** and **Maddison Project:** the [Groningen Growth and Development Centre](https://www.rug.nl/ggdc/).
- **Our World in Data:** [how to download data](https://docs.owid.io/projects/etl/api/) from its charts.
- **Data for economists in Python:** the QuantEcon lecture
  [Python Programming for Economics and Finance](https://python-programming.quantecon.org/).

## Concluding remarks

- Macroeconomic data are free. The main sources are FRED, the World Bank, the IMF, the OECD, Eurostat, the
  ECB and the BIS for official statistics, and the Penn World Table, the Maddison Project and Our World in Data
  for comparisons across countries and over the long run.
- Python reaches them in four ways: specialized libraries (`wbgapi`, `imfp`, `fredapi`, `eurostat`), a
  general SDMX library (`sdmx1`), a collection of many sources (`dbnomics`), and reading CSV, Excel or Stata
  files straight from their web addresses with pandas.
- Every series has a code. Find it first, then check the units and the latest date of what you downloaded.
- The same number differs a little across sources because of vintages, population estimates and methods.
  Always record where and when you got your data.
- Every chapter of this book reads prepared copies of these data from its GitHub repository. You can now go
  back to the original sources, update them, and extend any chapter to other countries and years.
