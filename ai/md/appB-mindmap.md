# B. Accessing Macroeconomic Data with Python

> **Question:** Where do macroeconomic numbers live, and how do you get them into Python?

## Act I: A map of the data

- **Who publishes**
  - Statistical offices → FRED, World Bank, IMF, OECD, Eurostat, ECB, BIS
- **Four ways in**
  - A library · SDMX · a collection · a file address
- **Three ideas**
  - Series codes, units, vintages

## Act II: FRED, three routes

- **A CSV address** (`UNRATE`)
  - September 2026: unemployment 4.2%, inflation 3.7%
- **pandas-datareader**
  - Several series in one call
- **fredapi**
  - A free API key, kept in Colab Secrets

## Act III: Agency libraries

- **World Bank: `wbgapi`**
  - Search, then download `NY.GDP.PCAP.KD`
  - 197 countries in one call
- **IMF: `imfp`**
  - Four steps: datasets → dimensions → codes → data
  - WEO forecasts to 2031

## Act IV: One standard, one door

- **SDMX: `sdmx1`**
  - One key per series: `M.USD.EUR.SP00.A`
- **Eurostat: `eurostat`**
  - Table `une_rt_a`, filtered by age, sex, unit
- **DBnomics**
  - provider / dataset / series; copies can lag

## Act V: Files on the web

- **pandas reads files**
  - `read_csv` · `read_excel` · `read_stata`
- **Penn World Table** (Stata file)
- **Maddison Project** (Excel file)
- **Our World in Data** (CSV + User-Agent)

## Act VI: One number, many sources

- **U.S. GDP per person, 2000–2022**
  - 1.28% a year (FRED, World Bank, IMF) · 1.16% (PWT) · 1.11% (Maddison)
- **Why they differ**
  - Vintages, population, prices
- **Good habits**
  - Save a copy, record source and date, keep keys secret

## Thesis

Every macroeconomic number has a source, a code, units and a date. Python fetches it in a few lines;
recording all four makes the result trustworthy and reproducible.


The drawn mind map: https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/images/mindmaps/appB-accessing-macroeconomic-data-with-python-v1.png
