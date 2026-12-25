# Income per person in three datasets

The home page notebook ([`notebooks/why-are-some-countries-richer.ipynb`](../../notebooks/why-are-some-countries-richer.ipynb)) loads each file with one line of code:

```python
import pandas as pd
data = pd.read_csv("https://raw.githubusercontent.com/quarcs-lab/macro102-hub/main/data/income/maddison.csv")
```

Every file has the same columns, so changing the dataset means changing the file name.

| Column | Meaning |
|---|---|
| `iso3` | country code, three letters |
| `country` | country name, the same in every file |
| `region` | World Bank region (`Historical units` for countries that no longer exist) |
| `year` | year |
| `gdppc` | GDP per person, rounded to one dollar |

| File | Source | Unit of `gdppc` | Years | Rows | Countries |
|---|---|---|---|---|---|
| `maddison.csv` | [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023) (Bolt and van Zanden 2024) | 2022 international dollars (the 2011 dollars of the source × 1.2902, as in the book) | 1870 to 2022 | 15,890 | 169 |
| `pwt.csv` | [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015), `rgdpe / pop` | 2021 international dollars | 1950 to 2023 | 11,201 | 185 |
| `wdi.csv` | [World Development Indicators](https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.KD), World Bank, series `NY.GDP.PCAP.PP.KD`, version of 16 December 2026 | 2021 international dollars | 1990 to 2025 | 7,022 | 200 |

- `maddison.csv` has the values of the book's `data/ch03/maddison_world.csv`, and of the home page chart (`data/hero-income.csv`). `pwt.csv` has those of the book's `data/ch03/pwt_income.csv`.
- Names and regions come from the book's `data/appA/countries.csv`. In `maddison.csv`, `Sudan` is the former Sudan (with South Sudan).
- In `pwt.csv`, Venezuela after 2017 is not plausible: hyperinflation broke its price data.
- The levels differ across files, because prices, base years and methods differ. Compare countries within one file.
- The **Global Macro Database** is not here on purpose. Its [terms](https://www.globalmacrodata.com/license.html) ask not to re-host the data, so the notebook reads it from its own source with the official Python package, `global_macro_data`.

`scripts/refresh_income_data.py` writes the three files again from the book's repository and the World Bank API. Update the World Bank version above when you run it. The data keep the terms of their sources.
