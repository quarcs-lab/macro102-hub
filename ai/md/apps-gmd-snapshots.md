<!-- https://quarcs-lab.github.io/macro102-site/apps/gmd-snapshots.html -->

The data cover 239 countries, from 1210 to 2031, from the
[Global Macro Database](https://www.globalmacrodata.com) (GMD, release 2026_09), including its
projections for the coming years. The charts start in 1800 (or at a country's first year with data,
if later); move the slider or type the years to reach the older records, back to 1210 for some
countries. Hover over a chart to read its values, compare up to five countries, draw a
benchmark as a gray reference line, change the years, hide or show the projections, and open the Python
code under any chart to rebuild it in Google Colab.

These snapshots give a **broad view of each economy over its whole recorded history**: output and growth,
prices, interest rates and money, exchange rates, spending, trade, government budgets and debt, and house
prices. Its two companions focus on the [long run](pwt-snapshots.html) (the PWT Snapshots, from the Penn
World Table) and on the [short run and policy](weo-snapshots.html) (the WEO Snapshots, from the IMF's World
Economic Outlook).

[← Back to the book](../index.html)

## The snapshot {#snapshot}

## Explore {#explore}

Each question opens the page on the countries, years and chart it is about.

1. **Germany's hyperinflation.** In 1923, German consumer prices rose by more than 100 billion percent in a single year. Compare inflation with the growth of the monetary base (panel 6): when did money start to grow fast, and how quickly did inflation fall back in 1924 and 1925? [Try it →](#c=DEU&y=1914-1930&p=infl){.snap-try}
2. **The Great Depression.** US real GDP fell four years in a row, from 1930 to 1933, and unemployment rose from about 3% in 1929 to about 25% in 1933. How long did unemployment take to come back down? [Try it →](#c=USA&y=1920-1950&p=unemp){.snap-try}
3. **Three centuries of British debt.** The United Kingdom's government debt passed 250% of GDP twice: after the Napoleonic wars and after World War II. How did it come down each time, and where is it now? [Try it →](#c=GBR&y=1700-2031&p=debt){.snap-try}
4. **Interest rates over three centuries.** Long-term interest rates in the United Kingdom, the United States and the Netherlands peaked in 1981 and fell below 1% in 2020. Were the rates of the 1970s and 1980s unusual in the longer history? [Try it →](#c=GBR,USA,NLD&y=1700-2031&s=rates:2&p=rates){.snap-try}
5. **The end of Bretton Woods.** Until 1971 the yen was fixed at about 360 per US dollar. What happened to the yen and the German currency (shown in today's euros) after the fixed exchange rates ended? [Try it →](#c=JPN,DEU&y=1950-1995&p=fx){.snap-try}
6. **Japan's bubble.** Real house prices in Japan peaked in 1990 and then fell by more than 40% over the next fifteen years. Compare with Japan's real GDP growth before and after 1990. [Try it →](#c=JPN&y=1970-2031&p=hpi){.snap-try}
7. **The housing busts of 2007.** Real house prices peaked in 2006 in Ireland and in 2007 in Spain, then fell by more than half in Ireland. What happened to their government debt after the bust? [Try it →](#c=IRL,ESP&y=1995-2031&p=hpi){.snap-try}
8. **The Covid-19 recession.** In 2020, real GDP fell by about 10% in the United Kingdom and Spain, by about 2% in the United States, and grew in China. Which economies bounced back fastest? [Try it →](#c=GBR,ESP,USA,CHN&y=2010-2031&p=growth){.snap-try}
9. **The inflation surge.** Inflation peaked at 8-9% in 2022 in the United States, the United Kingdom and Germany. What did Japan see, and what does the GMD project for the next years? [Try it →](#c=USA,GBR,DEU,JPN&y=2010-2031&p=infl){.snap-try}
10. **Argentina's long inflation.** Argentina's inflation passed 100% in most years from 1975 to 1991 (above 3,000% in 1989) and again in 2023 and 2024. Compare it with the growth of its money supply. [Try it →](#c=ARG&y=1950-2031&p=infl){.snap-try}

## Notes {#notes}

**Reading the charts.**

- **Years.** The charts start in 1800, or at the first year with any data in the 16 charts of the
  countries shown if that is later, and run to the GMD's last projected year. Some records reach further
  back, to 1210 for the oldest: move the slider or type the years to see them. Many series start
  much later than 1800, so the early years of some charts are empty; move the years or follow an
  Explore question to zoom in, and **default years** goes back to the automatic range.
- **Actual data and projections.** Solid lines are actual data; dotted lines are the GMD's projections.
  The GMD flags every projected value; the last year without the flag is the last year of actual data, and
  every later year counts as a projection. The light gray band marks the projected years of the first
  country's real GDP growth. Switch **Show the GMD projections** off to keep only the actual data.
- **Titles.** Each title gives the latest *actual* value of each series in the years shown, with its year.
  When several countries are compared, the latest values are in the legend.
- With one country, a chart with several series draws them in blue, green and orange; panel 16 draws the
  population on its own axis on the right. When several countries are compared, each chart shows one series
  (choose it above the chart), with one line per country.
- **Benchmark.** The benchmark is drawn as a gray line in every chart except the exchange rate (whose units
  differ across countries), so a country can be read against it: the United States by default, or any
  country. It disappears when it is one of the countries shown; choose **None** to remove it.
- **Growth rates.** Real GDP growth and money growth are the percent changes from the year before,
  computed from the GMD's real GDP, M0 and M2. The dashed line in panel 2 is the mean of the yearly growth
  rates in the years shown (projections included when they are shown).
- **Former states.** The GMD keeps states that no longer exist (the Soviet Union, Yugoslavia,
  Czechoslovakia, East Germany and others); their data end with them. The countries that followed them
  have their own series.
- **How the GMD is built.** The GMD combines many sources (national statistics, international
  organizations and economic historians) into one series per country and variable, splicing them where they
  overlap. Read each series' sources and splice points in its documentation (the links below). Missing years
  are gaps in the lines.

**The variables.** The data file (and **Download CSV**) has one row per country, year and variable, with
these columns:

| Column | Definition |
|---|---|
| `iso3` | three-letter country code (the GMD's `ISO3`) |
| `country` | country name (the GMD's `countryname`) |
| `year` | year |
| `variable` | the variable (see the table below) |
| `value` | its value |
| `status` | "actual" or "GMD projection" (the years after last_actual) |
| `last_actual` | the last year with an actual (not projected) value of this country and variable |

and these variables, from the GMD's series:

| Panel | Variable | Definition (GMD series) | Unit | Documentation |
|---|---|---|---|---|
| 1 | `rGDP_pc_USD` | Real GDP per capita (`rGDP_pc_USD`) | US dollars of 2015 per person | [rGDP.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/rGDP.pdf) |
| 2 | `growth` | Real GDP growth (yearly percent change of `rGDP`) | percent per year | [rGDP.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/rGDP.pdf) |
| 3 | `infl` | Inflation (`infl`) | percent per year (consumer prices) | [infl.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/infl.pdf) |
| 4 | `unemp` | Unemployment rate (`unemp`) | percent of the labor force | [unemp.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/unemp.pdf) |
| 5 | `cbrate` | Policy rate (`cbrate`) | percent per year | [cbrate.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/cbrate.pdf) |
| 5 | `strate` | Short-term rate (`strate`) | percent per year | [strate.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/strate.pdf) |
| 5 | `ltrate` | Long-term rate (`ltrate`) | percent per year | [ltrate.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/ltrate.pdf) |
| 6 | `M0_growth` | Monetary base (M0) (yearly percent change of `M0`) | percent per year | [M0.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/M0.pdf) |
| 6 | `M2_growth` | Broad money (M2) (yearly percent change of `M2`) | percent per year | [M2.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/M2.pdf) |
| 7 | `USDfx` | Local currency per US dollar (`USDfx`) | units of today's local currency per US dollar | [USDfx.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/USDfx.pdf) |
| 8 | `REER` | Real effective exchange rate (`REER`) | index (2015 = 100) | [REER.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/REER.pdf) |
| 9 | `hcons_GDP` | Household consumption (`hcons_GDP`) | % of GDP | [hcons.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/hcons.pdf) |
| 9 | `inv_GDP` | Investment (`inv_GDP`) | % of GDP | [inv.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/inv.pdf) |
| 9 | `gcons_GDP` | Government consumption (`gcons_GDP`) | % of GDP | [gcons.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/gcons.pdf) |
| 10 | `exports_GDP` | Exports (`exports_GDP`) | % of GDP | [exports.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/exports.pdf) |
| 10 | `imports_GDP` | Imports (`imports_GDP`) | % of GDP | [imports.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/imports.pdf) |
| 11 | `CA_GDP` | Current account (`CA_GDP`) | % of GDP | [CA_GDP.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/CA_GDP.pdf) |
| 12 | `govrev_GDP` | Revenue (`govrev_GDP`) | % of GDP | [overview](https://www.globalmacrodata.com/documentation.html) |
| 12 | `govtax_GDP` | Tax revenue (`govtax_GDP`) | % of GDP | [overview](https://www.globalmacrodata.com/documentation.html) |
| 12 | `govexp_GDP` | Spending (`govexp_GDP`) | % of GDP | [overview](https://www.globalmacrodata.com/documentation.html) |
| 13 | `govdef_GDP` | Budget balance (`govdef_GDP`) | % of GDP (a deficit is negative) | [overview](https://www.globalmacrodata.com/documentation.html) |
| 14 | `govdebt_GDP` | Government debt (`govdebt_GDP`) | % of GDP | [overview](https://www.globalmacrodata.com/documentation.html) |
| 15 | `rHPI` | Real house prices (`rHPI`) | index (2015 = 100), adjusted for inflation | [HPI.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/HPI.pdf) |
| 16 | `GDP_USD_bn` | GDP (`nGDP_USD` / 1000) | billions of US dollars (current prices) | [nGDP.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/nGDP.pdf) |
| 16 | `pop` | Population (`pop`) | millions of people | [pop.pdf](https://gmd-releases.s3.ap-southeast-2.amazonaws.com/data/distribute/documentations/variables/pop.pdf) |

**Rebuild a chart in Python.** Open **Show the Python code** under any chart. The code reflects what the
page shows (the countries, the benchmark, the years and the projections), reads the GMD with its own
Python package ([global_macro_data](https://github.com/KMueller-Lab/Global-Macro-Database-Python), release
2026_09, the one this page shows), and draws the chart with pandas and Plotly Express, so it runs in any
empty Colab notebook. Change the choices in Step 2 and run the cell again. The page's own data file is
[gmd_snapshots.csv](https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/snapshots/gmd_snapshots.csv), described in its [README](https://github.com/quarcs-lab/macro102-site/blob/main/data/snapshots/GMD_README.md).

**Updates.** The GMD publishes a new release about every quarter, which can revise the recent years and
the projections. These snapshots use release 2026_09 (September 30, 2026).

## Sources {#sources}

- Data: Müller, K., Xu, C., Lehbib, M., & Chen, Z. (2025). *The Global Macro Database: A New International
  Macroeconomic Dataset*. NBER Working Paper 33714.
  [doi:10.3386/w33714](https://doi.org/10.3386/w33714). Release 2026_09,
  [globalmacrodata.com](https://www.globalmacrodata.com). The GMD is free for academic use and teaching
  under its [Research Use Terms](https://www.globalmacrodata.com/license.html); for your own work, get
  the latest data from [globalmacrodata.com](https://www.globalmacrodata.com).
- Companion pages: the [PWT Snapshots](pwt-snapshots.html), from the Penn World Table 11.0, and the
  [WEO Snapshots](weo-snapshots.html), from the IMF's *World Economic Outlook*. The charts, code and text of
  this page are our own.
