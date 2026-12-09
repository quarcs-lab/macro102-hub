# Code: B. Accessing Macroeconomic Data with Python

Every code cell of the notebook, in order. The notebook: https://quarcs-lab.github.io/macro102-site/notebooks/appB-accessing-macroeconomic-data-with-python.html

## Learning goals

## B.1 A map of macroeconomic data sources

### Four ways to get data into Python

### Three ideas to keep in mind

## B.2 Setup

```python
# kind: model
# Install the data libraries this appendix uses (about 30 seconds, once per session)
%pip install -q wbgapi fredapi pandas-datareader sdmx1 dbnomics eurostat
%pip install -q --no-deps imfp
```

```python
# kind: model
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

### B.3.1 Way 4: read the CSV file of a series

```python
# kind: model
# The address of a FRED series: a fixed beginning plus the series code
url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=UNRATE"
unrate = pd.read_csv(url, parse_dates=["observation_date"])
unrate.tail()
```

```python
# kind: model
def read_fred(code):
    """Download one FRED series as a table with the columns date and <code>."""
    url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=" + code
    table = pd.read_csv(url, parse_dates=["observation_date"])
    return table.rename(columns={"observation_date": "date"})


cpi = read_fred("CPIAUCSL")     # the consumer price index for all urban consumers
cpi.tail()
```

```python
# kind: model
cpi["inflation"] = (cpi["CPIAUCSL"] / cpi["CPIAUCSL"].shift(12) - 1) * 100

# Put unemployment and inflation side by side in one table, matched by date
fred = read_fred("UNRATE").merge(cpi[["date", "inflation"]], on="date")
fred = fred.rename(columns={"UNRATE": "Unemployment rate", "inflation": "Inflation rate (CPI, 12 months)"})
fred = fred[fred["date"] >= "1960-01-01"]
fred.tail()
```

```python
# kind: model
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

### B.3.2 Way 1: `pandas-datareader`

```python
# kind: model
import pandas_datareader.data as web

# Real GDP and real personal consumption, quarterly, billions of chained 2017 dollars
macro = web.DataReader(["GDPC1", "PCECC96"], "fred", start="2000-01-01")
macro["consumption share"] = macro["PCECC96"] / macro["GDPC1"]
macro.tail()
```

### B.3.3 Way 1: `fredapi`, with a free API key

```python
# kind: model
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

```python
# kind: model
# Your turn: try it here
```

## B.4 World Bank: `wbgapi`

```python
# kind: model
import wbgapi as wb

wb.series.info(q="GDP per capita")
```

```python
# kind: model
wb.economy.info(q="Korea")
```

```python
# kind: model
countries = ["USA", "CHN", "IND", "KOR", "BRA"]
gdppc = wb.data.DataFrame("NY.GDP.PCAP.KD", countries, time=range(1960, 2030),
                          numericTimeKeys=True, labels=True)
gdppc.iloc[:, :6]          # all rows, the first 6 columns
```

```python
# kind: model
gdppc_long = gdppc.melt(id_vars="Country", var_name="year", value_name="gdp_pc").dropna()
print("Years:", gdppc_long["year"].min(), "to", gdppc_long["year"].max())

fig = px.line(gdppc_long, x="year", y="gdp_pc", color="Country", log_y=True,
              title="GDP per person in five economies, World Bank WDI",
              labels={"year": "", "gdp_pc": "GDP per person, constant 2015 dollars (ratio scale)",
                      "Country": ""})
fig.update_yaxes(tickvals=LOG_TICKS, tickformat=",")
fig.show()
```

### A snapshot across all countries

```python
# kind: model
YEAR = 2023
snapshot = wb.data.DataFrame(["NY.GDP.PCAP.PP.KD", "SP.DYN.LE00.IN"], "all", time=YEAR,
                             skipAggs=True, columns="series", labels=True)
snapshot = snapshot.rename(columns={"NY.GDP.PCAP.PP.KD": "gdp_pc_ppp", "SP.DYN.LE00.IN": "life_expectancy"})
snapshot = snapshot.dropna()
print(len(snapshot), "countries have both numbers in", YEAR)
snapshot.head()
```

```python
# kind: model
economies = wb.economy.DataFrame(skipAggs=True)
income_names = {"HIC": "High income", "UMC": "Upper middle income",
                "LMC": "Lower middle income", "LIC": "Low income"}
economies["income group"] = economies["incomeLevel"].map(income_names)
snapshot = snapshot.merge(economies[["income group"]], left_index=True, right_index=True)
snapshot["income group"].value_counts()
```

```python
# kind: model
fig = px.scatter(snapshot, x="gdp_pc_ppp", y="life_expectancy", color="income group", log_x=True,
                 hover_name="Country",
                 category_orders={"income group": list(income_names.values())},
                 title=f"Richer countries live longer ({YEAR}), World Bank WDI",
                 labels={"gdp_pc_ppp": "GDP per person, PPP, constant 2021 international dollars (ratio scale)",
                         "life_expectancy": "Life expectancy at birth, years", "income group": ""})
fig.update_xaxes(tickvals=LOG_TICKS, tickformat=",")
fig.show()
```

```python
# kind: model
# Your turn: try it here
```

## B.5 IMF: `imfp`

```python
# kind: model
import imfp

# Step 1: the IMF's datasets; .str.contains keeps the rows whose name contains a word
datasets = imfp.imf_get_dataflows()
print(len(datasets), "datasets")
datasets[datasets["name"].str.contains("World Economic Outlook")][["id", "name"]]
```

```python
# kind: model
# Step 2: the dimensions of the WEO
print(imfp.imf_get_datastructure("WEO"))

# Step 3: the indicator codes; we keep those about GDP at constant prices
indicators = imfp.imf_get_codelists("INDICATOR", "WEO")
indicators[indicators["name"].str.contains("constant prices", case=False)][["code", "name"]]
```

```python
# kind: model
# Step 4: the data
weo = imfp.imf_get("WEO", {"COUNTRY": ["USA", "CHN", "IND", "DEU", "BRA"], "INDICATOR": "NGDP_RPCH"})
weo["year"] = weo["TIME_PERIOD"].astype(int)            # the years arrive as text: make them numbers
names = {"USA": "United States", "CHN": "China", "IND": "India", "DEU": "Germany", "BRA": "Brazil"}
weo["country"] = weo["COUNTRY"].map(names)
weo = weo[weo["year"] >= 2000]
print("Years:", weo["year"].min(), "to", weo["year"].max())
weo[["country", "year", "OBS_VALUE", "COUNTRY_UPDATE_DATE"]].tail()
```

```python
# kind: model
FIRST_FORECAST = pd.Timestamp.today().year       # the current year
fig = px.line(weo, x="year", y="OBS_VALUE", color="country", markers=True,
              title="Real GDP growth with IMF forecasts, World Economic Outlook",
              labels={"year": "", "OBS_VALUE": "Real GDP growth, percent per year", "country": ""})
fig.add_vrect(x0=FIRST_FORECAST - 0.5, x1=weo["year"].max() + 0.5, fillcolor=GRAY, opacity=0.15,
              line_width=0, annotation_text="IMF forecasts", annotation_position="top left")
fig.add_hline(y=0, line_color=GRAY, line_width=1)
fig.show()
```

```python
# kind: model
# Your turn: try it here
```

## B.6 SDMX: one library for many agencies (`sdmx1`)

```python
# kind: model
import sdmx

print(sdmx.list_sources())
```

```python
# kind: model
ecb = sdmx.Client("ECB")
key = {"FREQ": "M", "CURRENCY": "USD", "CURRENCY_DENOM": "EUR", "EXR_TYPE": "SP00", "EXR_SUFFIX": "A"}
message = ecb.data("EXR", key=key, params={"startPeriod": "1999"})
usd = sdmx.to_pandas(message).reset_index()
usd["date"] = pd.to_datetime(usd["TIME_PERIOD"])
usd[["date", "value"]].tail()
```

```python
# kind: model
print(f"Lowest: {usd['value'].min():.2f} dollars per euro, in {usd.loc[usd['value'].idxmin(), 'date']:%B %Y}")
print(f"Highest: {usd['value'].max():.2f} dollars per euro, in {usd.loc[usd['value'].idxmax(), 'date']:%B %Y}")

fig = px.line(usd, x="date", y="value",
              title="How many U.S. dollars one euro buys, monthly average, ECB",
              labels={"date": "", "value": "U.S. dollars per euro"})
fig.update_traces(line_color=BLUE)
fig.show()
```

### The same code for another agency

```python
# kind: model
estat = sdmx.Client("ESTAT")
message = estat.data("une_rt_a", key="A.Y15-74.PC_ACT.T.ES+DE")
unemployment = sdmx.to_pandas(message).reset_index()
unemployment[["geo", "TIME_PERIOD", "value"]].tail()
```

```python
# kind: model
# Your turn: try it here
```

## B.7 Eurostat: the `eurostat` package

```python
# kind: model
import eurostat

print(eurostat.get_pars("une_rt_a"))      # the dimensions of the table
```

```python
# kind: model
filters = {"age": "Y15-74", "sex": "T", "unit": "PC_ACT"}
eu_unemp = eurostat.get_data_df("une_rt_a", filter_pars=filters)
eu_unemp = eu_unemp.rename(columns={"geo\\TIME_PERIOD": "geo"})     # a shorter name for the country column
LAST = eu_unemp.columns[-1]          # the last column is the latest year
eu_unemp.iloc[:5, :8]
```

```python
# kind: model
geo_names = dict(eurostat.get_dic("une_rt_a", "geo"))
eu_unemp["country"] = eu_unemp["geo"].map(geo_names)
eu_unemp.loc[eu_unemp["geo"] == "EU27_2020", "country"] = "European Union"   # a shorter label

latest = eu_unemp[["geo", "country", LAST]].dropna().sort_values(LAST)
latest = latest[~latest["geo"].str.startswith("EA")]          # drop the euro-area aggregates
print("Year:", LAST, "-", len(latest) - 1, "countries and the European Union")
latest.tail()
```

```python
# kind: model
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

```python
# kind: model
# Your turn: try it here
```

## B.8 DBnomics: one door to many providers

```python
# kind: model
from dbnomics import fetch_series

us_growth = fetch_series("IMF/WEO:latest/USA.NGDP_RPCH.pcent_change")
print(us_growth.columns.tolist())
us_growth[["series_name", "period", "value"]].tail()
```

```python
# kind: model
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

```python
# kind: model
# Your turn: try it here
```

## B.9 Reading data files straight from the web

### B.9.1 The Penn World Table

```python
# kind: model
import requests

files_api = "https://dataverse.nl/api/datasets/:persistentId/versions/:latest/files"
reply = requests.get(files_api, params={"persistentId": "doi:10.34894/FABVLR"})   # PWT 11.0
pwt_files = pd.json_normalize(reply.json()["data"])
pwt_files[["dataFile.id", "dataFile.filename", "dataFile.filesize"]]
```

```python
# kind: model
PWT_ID = pwt_files.loc[pwt_files["dataFile.filename"] == "pwt110.dta", "dataFile.id"].iloc[0]
PWT_URL = f"https://dataverse.nl/api/access/datafile/{PWT_ID}"
print("Downloading", PWT_URL, "... (about 4 MB)")
pwt = pd.read_stata(PWT_URL)
print(pwt.shape[0], "rows,", pwt.shape[1], "columns,", pwt["countrycode"].nunique(), "countries,",
      int(pwt["year"].min()), "to", int(pwt["year"].max()))
pwt[["countrycode", "country", "year", "rgdpo", "emp", "pop"]].tail()
```

```python
# kind: model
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

### B.9.2 The Maddison Project Database

```python
# kind: model
MADDISON_URL = "https://dataverse.nl/api/access/datafile/421302"     # mpd2023_web.xlsx
print("Downloading", MADDISON_URL, "... (about 5 MB, may take 20 seconds)")
maddison = pd.read_excel(MADDISON_URL, sheet_name="Full data")
print(maddison.shape[0], "rows,", maddison["countrycode"].nunique(), "countries,",
      maddison["year"].min(), "to", maddison["year"].max())
maddison.tail()
```

```python
# kind: model
long_run = maddison[maddison["countrycode"].isin(["GBR", "USA", "JPN", "CHN", "IND"])]
long_run = long_run[long_run["year"] >= 1820].dropna(subset=["gdppc"])

fig = px.line(long_run, x="year", y="gdppc", color="country", log_y=True,
              title="Two centuries of GDP per person, Maddison Project Database 2023",
              labels={"year": "", "gdppc": "GDP per person, 2011 dollars (ratio scale)", "country": ""})
fig.update_yaxes(tickvals=LOG_TICKS, tickformat=",")
fig.show()
```

### B.9.3 Our World in Data

```python
# kind: model
OWID_URL = "https://ourworldindata.org/grapher/share-of-population-in-extreme-poverty.csv"
poverty = pd.read_csv(OWID_URL, storage_options={"User-Agent": "Our World In Data data fetch/1.0"})
SHARE = poverty.columns[3]           # the column with the poverty rate (its name is long)
print("Column:", SHARE)
poverty.tail()
```

```python
# kind: model
regions = ["World", "Sub-Saharan Africa (WB)", "South Asia (WB)", "East Asia and Pacific (WB)",
           "Latin America and Caribbean (WB)"]
poor = poverty[poverty["Entity"].isin(regions) & (poverty["Year"] >= 1990)]

fig = px.line(poor, x="Year", y=SHARE, color="Entity",
              category_orders={"Entity": regions},
              title="Share of people in extreme poverty, by region, Our World in Data",
              labels={"Year": "", SHARE: "Percent of the population", "Entity": ""})
fig.show()
```

### B.9.4 This book's own data files

```python
# kind: model
# The U.S. unemployment rate prepared for Chapter 7 (folder data/ch07)
book_unrate = pd.read_csv(BOOK_DATA + "ch07/fig7-2.csv", parse_dates=["date"])
print("From", f"{book_unrate['date'].min():%B %Y}", "to", f"{book_unrate['date'].max():%B %Y}")
book_unrate.tail()
```

```python
# kind: model
# Your turn: try it here
```

## B.10 Putting it together: one number, many sources

```python
# kind: model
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
# kind: model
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

```python
# kind: model
END = int(sources.dropna().index.max())       # the last year with all five sources
index = 100 * sources.loc[2000:END] / sources.loc[2000]
growth = 100 * ((sources.loc[END] / sources.loc[2000]) ** (1 / (END - 2000)) - 1)
print(f"Average annual growth of U.S. real GDP per person, 2000-{END}, percent:")
print(growth.round(2).to_string())
```

```python
# kind: model
index_long = index.reset_index(names="year").melt(id_vars="year", var_name="source", value_name="index")
fig = px.line(index_long, x="year", y="index", color="source",
              title=f"U.S. real GDP per person in five sources, 2000 = 100 (2000-{END})",
              labels={"year": "", "index": "Index, 2000 = 100", "source": ""})
fig.show()
```

```python
# kind: model
# Your turn: try it here
```

## B.11 Good habits and going further

### Keep a copy and record your sources

```python
# kind: model
# Save a table with the download date in its name
file_name = f"us_unemployment_inflation_{TODAY}.csv"
fred.to_csv(file_name, index=False)
print("Saved", file_name)
```

### When a download fails

```python
# kind: model
try:
    unemployment_rate = read_fred("UNRATE")
    print("Downloaded from FRED")
except Exception as problem:
    print("FRED did not answer:", problem)
    unemployment_rate = pd.read_csv(BOOK_DATA + "ch07/fig7-2.csv", parse_dates=["date"])
    print("Using the copy stored in the book's repository instead")
```

### Common errors and how to fix them

### Where to learn more

## Concluding remarks
