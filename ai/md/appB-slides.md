# Lecture slides: B. Accessing Macroeconomic Data with Python

The deck: https://quarcs-lab.github.io/macro102-site/slides/appB/

## Five sources, three answers to one simple question

[1.28% or 1.11%?]
[Growth of real GDP per person in the United States, average for each year from 2000 to 2022]

[FRED (a data website of the U.S. central bank), the World Bank, and the International Monetary Fund (IMF) say 1.28%. Two research datasets say less: 1.16% in the Penn World Table, and 1.11% in the Maddison Project. All five are respected. Why do they differ, and which number belongs in a report?]

Ask the room first: how fast did income per person grow in the United States since 2000? Where would you look for the number? Collect two or three websites, and leave them on the board.

Then show the number. The growth rates come from Section B.10 of the appendix, with data of 17 October 2026: FRED 1.28, World Bank 1.28, IMF 1.28, Penn World Table 1.16, Maddison Project 1.11 percent a year.

Ask: which one would you put in a report? The class comes back to this question before the end. The point of the appendix: every number has a source, a code, a unit, and a date, and Python can fetch it, check it, and record it.

This deck shows code, because the appendix teaches code. The code blocks come from the appendix, sometimes shorter, and the outputs are what the appendix printed.

## Today: six questions, one for each act

- **A map.** Where do macroeconomic data live?
- **FRED.** How do we get data about the United States?
- **Agency libraries.** How do the World Bank and the IMF give us their data?
- **One standard.** Can one piece of code reach many agencies?
- **Files.** What do we do when a dataset has no library?
- **One number.** Why does it differ from source to source?

These are the six acts of the deck and the six branches of the mind map on the title slide, read clockwise from the upper left.

The arc goes from the map of sources (Act I), through the tools source by source (Acts II–V), to the payoff (Act VI): putting five sources side by side and learning why they disagree.

Students work in the class notebook. The appendix has its own, longer notebook with live downloads, so its numbers may be more recent than the ones on these slides.

The cards: blue means predict the output before it appears, violet is a task of the class notebook, amber is an error that students really meet, and red and green are a common mistake and the facts.

## Every tool in this deck is taught in the same four steps

1. **What it does**, in one sentence
2. **The code**, a few lines at a time
3. **The output** that the appendix printed
4. **The pitfalls**, and how to avoid them

[Guess before the output appears.]

[An error that people really meet, and its repair.]

[A wrong idea that many students have.]

[What is true.]

The cards of the deck. Blue: say what you expect before the output appears, for example how many rows, or which kind of dates. A wrong guess is useful. Amber: an error that students really meet. Red and green: a common mistake, and the facts. A violet slide is a task of the class notebook.

The code comes from the appendix, sometimes shorter. The outputs are what the appendix printed on 17 October 2026.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/appB/appB-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/appB-accessing-macroeconomic-data-with-python.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/appB/appB-class-notebook.ipynb", "sections": {"B.1": ["A map of macroeconomic data sources", "b.1-a-map-of-macroeconomic-data-sources"], "B.1.1": ["Four ways to get data into Python", "b.1.1-four-ways-to-get-data-into-python"], "B.1.2": ["Three ideas to keep in mind", "b.1.2-three-ideas-to-keep-in-mind"], "B.2": ["Setup", "b.2-setup"], "B.3": ["FRED", "b.3-fred"], "B.3.1": ["Read the CSV file of a series", "b.3.1-way-4-read-the-csv-file-of-a-series"], "B.3.2": ["pandas-datareader", "b.3.2-way-1-pandas-datareader"], "B.3.3": ["fredapi, with a free key", "b.3.3-way-1-fredapi-with-a-free-api-key"], "B.4": ["World Bank: wbgapi", "b.4-world-bank-wbgapi"], "B.4.1": ["A snapshot across all countries", "b.4.1-a-snapshot-across-all-countries"], "B.5": ["IMF: imfp", "b.5-imf-imfp"], "B.6": ["SDMX: one library for many agencies", "b.6-sdmx-one-library-for-many-agencies-sdmx1"], "B.6.1": ["The same code for another agency", "b.6.1-the-same-code-for-another-agency"], "B.7": ["Eurostat: the eurostat package", "b.7-eurostat-the-eurostat-package"], "B.8": ["DBnomics: one door to many providers", "b.8-dbnomics-one-door-to-many-providers"], "B.9": ["Reading data files straight from the web", "b.9-reading-data-files-straight-from-the-web"], "B.9.1": ["The Penn World Table", "b.9.1-the-penn-world-table"], "B.9.2": ["The Maddison Project Database", "b.9.2-the-maddison-project-database"], "B.9.3": ["Our World in Data", "b.9.3-our-world-in-data"], "B.9.4": ["This book's own data files", "b.9.4-this-books-own-data-files"], "B.10": ["One number, many sources", "b.10-putting-it-together-one-number-many-sources"], "B.11": ["Good habits and going further", "b.11-good-habits-and-going-further"], "B.11.1": ["Keep a copy and record your sources", "b.11.1-keep-a-copy-and-record-your-sources"], "B.11.2": ["When a download fails", "b.11.2-when-a-download-fails"], "B.11.3": ["Common errors and how to fix them", "b.11.3-common-errors-and-how-to-fix-them"]}};

# A map of the data

[Act I]

## Most numbers start at a national statistical office, and then others collect them

- **Producers** measure GDP, prices, and jobs. In the United States: the Bureau of Economic Analysis (BEA) and the Bureau of Labor Statistics (BLS).
- **Collectors** put these numbers in one place: FRED, the World Bank, the IMF, the OECD (38 countries), and Eurostat (the European Union).
- **Research datasets** rebuild the numbers to compare countries and centuries: the Penn World Table and the Maddison Project.

[So the same number appears in many places, and the copies can differ.]

The supply chain of a macroeconomic number. The BEA computes U.S. GDP; FRED copies it within days; the World Bank and the IMF copy it into their cross-country databases; the Penn World Table and Maddison rework it with their own prices and population figures every few years.

FRED is the website of the Federal Reserve Bank of St. Louis, one of the twelve regional banks of the central bank of the United States. Keep this picture in mind: Act VI uses it to explain why the five sources of the first slide disagree.

## Eleven sources hold most of the numbers that we need

| Source | Published by | What it covers | Way from Python |
|:--------------------------------|:------------------------------------|:------------------------------------------------|:--------------------------------|
| **FRED** | Federal Reserve Bank of St. Louis | over 800,000 series, mostly United States | file, two libraries |
| **World Development Indicators** | World Bank | 1,400 indicators, 217 economies | `wbgapi` |
| **World Economic Outlook** | IMF | 190 countries, **with forecasts** | `imfp`, `sdmx1`, DBnomics |
| **Data Explorer** | OECD | monthly data for 38 members | DBnomics, `sdmx1` |
| **Eurostat** | European Commission | the European Union | `eurostat`, `sdmx1` |
| **ECB Data Portal** | European Central Bank | money, interest and exchange rates | `sdmx1` |
| **BIS Data Portal** | Bank for International Settlements | policy rates, credit, house prices | DBnomics, `sdmx1` |
| **Penn World Table** | University of Groningen | productivity, 185 countries, since 1950 | read its Stata file |
| **Maddison Project** | University of Groningen | GDP per person since the year 1 | read its Excel file |
| **Our World in Data** | Oxford, Global Change Data Lab | thousands of charts | read its CSV address |
| **DBnomics** | Banque de France and partners | copies of many providers | `dbnomics` |

This is the map of Section B.1. Students do not need to remember it: it is a page to come back to.

The first seven are collectors of official statistics. The number of indicators and of countries is approximate. The IMF is the only one here with forecasts, which matters in Act III. The research datasets have no library of their own: pandas reads their files (Act V). DBnomics is no producer: it copies many providers.

Ask: which source has GDP per person in 1870? (Maddison.) Which one compares productivity across countries in 2019? (Penn World Table.)

## There are four ways to get data into Python

| Way | Example | Watch out |
|:------------------------------------------|:------------------------------|:-------------------------------------|
| **1. A library** for one source | `wbgapi`, `imfp`, `fredapi` | libraries change over time |
| **2. A standard** that many agencies share | `sdmx1` | each dataset has its own key |
| **3. A collection** of many sources | `dbnomics` | its copy can be months old |
| **4. A file**, read from its address | FRED, Penn World Table | the address can move |

[A **library** is code that other people wrote: install it, and use it. Way 4 needs only **pandas**, the library for tables.]

This is the idea that organizes the appendix. Every tool in the deck belongs to one of these four ways. FRED can be reached in two of them: way 4 (its CSV address) and way 1 (two libraries).

The trade-off in one sentence: a library is convenient, but it can change. A file needs nothing but pandas, but you must find its address.

## Which way would you use?

[You need GDP per person of India in 1870, the monthly price of the euro in dollars, and unemployment in five rich countries. Which of the four ways fits each one?]

| You need | A way that fits | Also possible |
|:--------------------------------------------|:------------------------------------|:-------------------|
| GDP per person of India in 1870 | way 4: the file of the Maddison Project | |
| dollars for one euro, every month since 1999 | way 2: the standard, with `sdmx1` | way 3 |
| unemployment in five rich countries | way 3: the collection, with `dbnomics` | way 2 |

[Often more than one door is open. Know which doors exist.]

Give 30 seconds before the table appears. The deck does each of these three downloads later: the Maddison Project in Act V, the exchange rate and the unemployment rates in Act IV.

## Why write code when every site has a Download button?

[A skeptic says: "I can press Download and open the file in Excel. Why learn five libraries?"]

[Reply: code is a record. It says which series, which countries, and which dates you used. It runs again in seconds when the data are revised. And the same three lines work for one country or for 197.]

The skeptic of this deck comes early, because the answer is the reason for everything else.

Three arguments for code:

1. Reproducibility: a notebook documents every step. A spreadsheet built by hand does not say where its numbers came from.
2. Updating: statistical offices revise their numbers. Rerunning a cell gets the latest vintage; redoing clicks by hand is slow and error-prone.
3. Scale: in Act III a single wbgapi call downloads two indicators for 197 countries.

Concede the point that matters: for a one-off look at one series, the website is fine. FRED's website is excellent for browsing and for finding codes.

## Idea 1: every series has a short code, and codes are precise

`UNRATE`

[Unemployment in the United States, FRED]

`NY.GDP.PCAP.KD`

[GDP per person in constant dollars, World Bank]

- A name is vague: "GDP per capita" has seven versions at the World Bank.
- A code is exact. Find it in the search box of the website, or with a search function in Python.

The first of three ideas from Section B.1. Step one of every download: find the right code. The FRED code is the end of the series' web address: fred.stlouisfed.org/series/UNRATE.

The "seven versions" is a preview of Act III, where wb.series.info(q="GDP per capita") returns 7 indicators: current dollars, local currency, constant 2015 dollars, growth, constant local currency, PPP current and PPP constant.

## Idea 2: read the units before you compute anything

- **Percent or a fraction?** 4.2 or 0.042
- **Dollars, thousands, or millions?** The same for people.
- **Current or constant prices?** Only constant prices take inflation out.
- **Each day, month, quarter, or year?** At FRED, GDP is quarterly and unemployment is monthly.
- **Seasonally adjusted?** This takes out the ups and downs that come back every year.

The second idea. The question that follows is about units, so do not say yet which units the Penn World Table and the Maddison Project use.

FRED's notes on every series page state the units, the frequency and the seasonal adjustment. At the World Bank, the units are in the indicator name ("constant 2015 US$").

## One country, two population numbers

[Notebook question 1 · 3.5 minutes]

[Zimbabwe in 2022: the Penn World Table has a real GDP of 48,054 million dollars, and a population of 16.069. The Maddison Project has 15,205 for the same population.]

1. **Predict.** You divide GDP by 15,205. Does Python print about 2,990, about 3, or an error message?
2. **Test.** Run the cell. Then write **15205** in the place of 16.069, and run it again.
3. **Explain.** What does your result tell you about the unit of each population?

[**Finished early?** Write both populations in the same unit. By how many people do they differ?]

Say nothing about the units of the two populations: students have to find them. A hint for a quiet room: can a country with a GDP of 48,054 million dollars have 16 people? The cell shows the value of its last line. After the test, ask: how do you get dollars for each person from the second line?

The next slides give the answer. Collect predictions first.

## The result is 3.16: no error message, and the wrong unit

| Population from | Its unit | 48,054 million dollars divided by it |
|:----------------------------|:----------------|:-------------------------------------|
| Penn World Table: 16.069 | millions | 2,990 = dollars for each person |
| Maddison Project: 15,205 | thousands | 3.16 = **thousand** dollars for each person |

[The code runs without an error, so the result is right.]

[Python divides numbers. It does not know their units. A wrong unit gives a wrong answer that can look right.]

Compare with the predictions of the room. Many expect an error message.

The repair: millions of dollars divided by millions of people is dollars for each person. Millions of dollars divided by thousands of people is thousand dollars for each person. So multiply 3.16 by 1,000, or write the population as 15.205.

The extra line of the question: 16.069 minus 15.205 is 0.864 million, or 864,000 people. With the same unit, the two sources still differ: 2,990 against 3,160 dollars. This is the topic of Act VI.

Both outputs are in Act V of the appendix: 16.069056 in the Penn World Table, and 15204.66 in the file of the Maddison Project.

## Idea 3: numbers are revised, so each download is a vintage

| Growth of income per person in China, 2000 to 2019 | Percent a year |
|:------------------------------------------------------|:----------------------:|
| Penn World Table, edition 10.0 | [5.2] |
| Penn World Table, edition 11.0 | [7.2] |

- The same source, country, and years. Only the edition is new.
- Each edition or download is a **vintage**: the numbers as they were on one day.
- So write down **when** you downloaded your data.

[Data: Penn World Table 10.0 and 11.0, real GDP at international prices for each person (`rgdpe / pop`)]

The third idea, and the one that most students have never heard of. Statistical offices revise their numbers when better information arrives: the growth of 2024 that you download today may differ from the one published in 2025.

China: income per person goes from 4,691 to 12,332 dollars of 2017 in edition 10.0 (the data of Appendix E), and from 4,714 to 17,770 dollars of 2021 in edition 11.0 (the data of Chapter 3). The unit of the dollars changes too, but this alone moves both years by the same factor. Of the 84 countries in both tables, China has the largest rise of its growth rate. For India, the two editions say 6.1 and 6.3 percent.

Vintages come back three times: in the list of datasets of the IMF in Act III, in the old copy at DBnomics in Act IV, and in the five sources of Act VI.

## Setup: install the libraries once in each Colab session, and record the date

- Lines that start with `%` are commands for the **notebook**, not Python.
- `-q` hides most messages. `--no-deps` keeps the versions of pandas and requests that Colab has.

This is the setup of the appendix, a little shorter. The class notebook does not need it: its first cell installs only the library of the book.

Colab has pandas, NumPy, and Plotly already. pip installs the seven data libraries from PyPI, the online catalog of Python libraries. It takes about 30 seconds.

imfp asks for exact versions of pandas and requests. A normal installation would replace the pandas of Colab, so --no-deps tells pip to leave the other libraries alone.

The note "you may need to restart the kernel" is harmless here. The variable TODAY gives each result its date, and Act VI uses it for the names of saved files. BOOK_DATA is the address of the data files of this book: Acts V and VI use it.

# FRED, three routes

[Act II]

## FRED is the first stop for U.S. data, and the code is in the address

fred.stlouisfed.org/series/[UNRATE]

- **FRED** has over 800,000 series. Many of them are international.
- Type what you want in its search box. The code is at the end of the address.
- Three routes lead into Python: a file (**CSV**, a plain text table with commas), a library, and a library with a key.

Open the FRED page of UNRATE live if there is internet in the room. Show the code in the address bar and in the page title, the units and the frequency under the chart, and the Download button.

FRED means Federal Reserve Economic Data. The three routes: way 4, the CSV file of a series (no library, no key); way 1, `pandas-datareader` (several series in one call); way 1 again, `fredapi` (the official interface, with a free key). The chapters of the book use the first route.

## Route 1: every FRED series is a CSV file

[Which dates stand in the last rows: days, months, or years?]

[Change the code at the end of the address, and you get any other series.]

CSV is a plain text table: values with commas between them. The function read_csv reads a file on your computer or at a web address. The part parse_dates tells pandas that this column holds dates.

Two columns: the date, and the series with its code as the name. Monthly data have the first day of the month as their date. The value 4.2 is percent of the labor force, seasonally adjusted: this unit is on the page of FRED, and not in the file.

The numbers on the left are the index of pandas: row 0 is January 1948, so row 944 is September 2026. Data downloaded on 17 October 2026.

## A small function turns three lines into a tool for every series

- A **function** is a small machine: give it a code, and it returns the table.
- The CPI is a **level** of prices, with 100 for the average of 1982 to 1984. It is not inflation.

The function is route 1 with a name. It puts the code at the end of the address, reads the file, and gives the date column the short name date. We use it many times in this deck.

The next slide computes inflation from this level.

## Inflation is the 12-month growth rate of the price level

$$\text{inflation}_t = \left(\frac{\text{CPI}_t}{\text{CPI}_{t-12}} - 1\right) \times 100$$

- `.shift(12)` moves the column down by 12 rows, so each month sees the same month one year before.
- The first 12 rows of the result are empty. Python writes `NaN` there.

The CPI is a price level: 336.298 in September 2026, with 100 for the average of 1982 to 1984. Inflation is its growth. Ask before the second point appears: what stands in the first 12 rows? They have no month one year before, so the result is NaN, "not a number".

The function read_fred is route 1 with a name: it puts the code into the address of the last core slide, reads the file, and gives the date column the short name date.

Why 12 months: with monthly data, comparing with the same month a year earlier removes seasonal patterns and gives the rate that the news reports.

## `merge` puts two series side by side, matched by date

[September 2026: unemployment was 4.2 percent, and prices were 3.7 percent higher than one year before.]

The part on="date" keeps the months that are in both tables, and puts the columns side by side. rename gives names that people can read in the legend of the chart. The last line keeps the months since 1960.

## Plotly wants a long table: `melt` stacks the columns

**Wide**: one column for each series

| date | Unemployment | Inflation |
|------------|:-----:|:-----:|
| 2026-08-01 | 4.1 | 3.35 |
| 2026-09-01 | 4.2 | 3.72 |

**Long**: one row for each date *and* series

| date | series | percent |
|------------|------------|:-----:|
| 2026-08-01 | Unemployment | 4.1 |
| 2026-09-01 | Unemployment | 4.2 |
| 2026-08-01 | Inflation | 3.35 |
| 2026-09-01 | Inflation | 3.72 |

[Plotly draws one line for each name in the column `series`.]

id_vars stays as it is. Every other column becomes pairs of a name and a value. The names after var_name and value_name are ours.

Wide and long tables are the most useful idea about the form of a table in this appendix. The data of the World Bank arrive in the wide form, with one column for each year.

## A few more lines print the latest month and draw the chart

[`dropna()` leaves out rows with an empty cell, and `iloc[-1]` takes the last row.]

An f-string is a text with values inside curly brackets. The part :%B %Y writes the date as "September 2026", and :.1f writes a number with one decimal.

The appendix prints inflation too (3.7 percent), and it moves the legend above the chart. The chart comes after question 2.

## The highest month, or the year?

[Notebook question 2 · 3.5 minutes]

[In April 2020, unemployment in the United States was 14.8 percent. A table with one number for each year has the average of the twelve months.]

1. **Predict.** Which number does this table have for 2020: about 14, about 11, or about 8 percent?
2. **Test.** Run the cell. Then write **mean** in the place of max, and run it again.
3. **Explain.** Both numbers are correct. When do you need the highest month, and when the average?

[**Finished early?** Write **"Germany"** as the country. How large is the difference between max and mean there?]

The table months has one row for each month of 2020 and 2021. The part .loc["2020"] keeps the twelve months of 2020, and max() takes the largest one. Students change one word.

The next slides give the answer. Collect predictions first.

## One year, two correct numbers: 14.8 percent in April, 8.1 percent on average

| Unemployment in 2020, percent | The highest month | The average of the year |
|:------------------------------|:-------------------:|:--------------------:|
| United States | [14.8] | [8.1] |
| Germany | 3.9 | 3.65 |

- The highest month shows how deep a shock is.
- The average fits other yearly numbers, such as GDP.
- Before you compare two tables, look at their dates: days, months, quarters, or years?

[A number without its frequency is only half a number.]

Compare with the predictions of the room. In the United States, unemployment was 3.5 percent in February 2020, 14.8 in April, and 6.7 in December. The average of the twelve months is 8.1.

A yearly table is not wrong, and neither is a monthly one. A headline of April 2020 and a yearly report about 2020 can both be correct.

The extra line of the question: in Germany, the two numbers are 3.9 and 3.65, because unemployment moved little. A slide for home in Act IV comes back to the reason.

## Two series, one line of code each, sixty-six years of history

[Data: U.S. Bureau of Labor Statistics through [FRED](https://fred.stlouisfed.org/), [`UNRATE`](https://fred.stlouisfed.org/series/UNRATE) and [`CPIAUCSL`](https://fred.stlouisfed.org/series/CPIAUCSL), seasonally adjusted; inflation is our 12-month percent change. Topics of Chapters 7, 8 and 12 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: monthly data since January 1960, both in percent. Hover to read a month; drag to zoom into a period; double-click to zoom out. Click a legend entry to hide a series.

Do live: zoom into 1973–1983 (the Great Inflation and the Volcker disinflation), then into 2019–2023 (the pandemic spike in unemployment and the inflation surge that followed).

## Inflation was highest in 1980, and unemployment jumps in recessions

| United States, percent | Inflation | Unemployment |
|:------------------------------------|:-----------:|:-----------:|
| March 1980: the highest inflation | [14.6] | 6.3 |
| April 2020: the highest unemployment | 0.3 | [14.8] |
| June 2022: prices rise again after the pandemic | 9.0 | 3.6 |
| September 2026: the latest month | 3.7 | 4.2 |

- Inflation fell for decades after 1980, and it jumped again in 2021 and 2022.
- Unemployment jumps in every recession, and then it falls slowly.

[Two series, one line of code each: no library and no key.]

The highest and the latest numbers since 1960, read from the graph. Inflation is the change of the price level over 12 months. The economics is in the chapters: unemployment in Chapter 7, inflation in Chapter 8, and both together in Chapter 12.

## Route 2: `pandas-datareader` asks for several series in one call

[You **install** `pandas-datareader` with a hyphen, and you **import** `pandas_datareader` with an underscore. A Python name cannot have a hyphen.]

The library reads FRED and a few other sources, and it puts the series side by side by date. GDPC1 is real GDP, and PCECC96 is real consumption. Both are quarterly, in billions of dollars of 2017, so the ratio has no unit. A quarter has its first day as the date.

Consumption is about 69 percent of GDP in each of these quarters: the well-known fact that it is about two thirds (Chapter 2).

The hyphen is a classic error of beginners. Python reads import pandas-datareader as "pandas minus datareader" and stops with a SyntaxError. The same happens with sdmx1, which you import as sdmx.

## Get a free key, and store it outside the notebook

[An **API** is a web address made for programs. An **API key** is a personal password for a program.]

**Get a key**

1. Create a free account at FRED.
2. Ask for a key on the page for API keys. It has 32 letters and digits.

**Store it in Colab**

3. Press the key icon in the left bar (*Secrets*), and add a secret with the name `FRED_API_KEY`.
4. Paste the key, and switch on *Notebook access*.

[Never put a key on a slide or in a picture of your screen. Whoever sees it can use it.]

API means application programming interface. The page for keys is fredaccount.stlouisfed.org/apikeys. Do not show a real key on the screen.

A secret is stored with the account of the user, and not inside the notebook. So you can share the notebook, and the key stays with you.

## Route 3: `fredapi` can also search FRED, and it needs a free key

[Our run had no key, so the cell printed the message and went on. `try` runs a block, and `except` says what to do when it fails.]

Read the code from top to bottom. It tries to read the secret. Outside Colab, or without a secret of this name, this fails, and the except block prints a message. Only with a key does it connect to FRED and search. So the notebook runs for everybody.

The appendix was run without a key, so we have no output of the search to show.

## A key belongs to a person, and a notebook belongs to everyone who gets it

Some websites ask for a **key**: a personal password for a program. The key of FRED is free.

[I paste my key into the notebook while I test. I will delete it later.]

[Notebooks are copied, shared, and saved with their history. Whoever sees the key can use it under your name. From the first run, keep it in **Colab Secrets**, the key icon in the left bar.]

FRED gives a key to people who use its official interface, for example with the library fredapi.

The habit matters more than the FRED key itself: later in their careers students will hold keys to paid services and private databases.

A secret is stored with the account of the user, and not inside the notebook. If a key gets out, delete it on the website and ask for a new one.

## Three routes to FRED give the same data: choose by what you need

| Route | Needs | Use it when |
|:------------------------------------|:------------------------|:------------------------------------|
| **CSV address** (way 4) | only pandas | you want one series at a time |
| **`pandas-datareader`** (way 1) | one library | you want several series in one table |
| **`fredapi`** (way 1) | a library and a free key | you search for codes from Python |

[The chapters of this book use the first route: no library, no key.]

A slide to photograph. All three routes read the same database, so they return the same numbers.

FRED also has an official interface without a library, a web address with your key. The library fredapi does this for you.

# Agency libraries

[Act III]

## The library of the World Bank searches before it downloads

- **World Development Indicators:** about 1,400 indicators for 217 economies, most of them yearly since 1960.
- The library is `wbgapi`, written by the World Bank.
- Four steps: **search** the indicator, **find** the codes of the countries, **download**, and change the **form** of the table.

This is way 1: a specialized library. Its advantage over reading files: search functions and tidy tables.

This is the standard source for comparing countries over time. The next slides take the four steps one after another.

## Seven codes for GDP per capita: which one?

[LCU: the money of each country. PPP: the same prices in every country.]

[Five countries since 1960: which code?]

[`NY.GDP.PCAP.KD`: no inflation, and the same unit for all countries.]

The letter q stands for the words of the search. LCU means local currency unit. PPP means purchasing power parity: the same prices in every country.

Give the room 20 seconds. The common wrong answer is .CD, the first in the list. Current dollars mix real growth with inflation and with changes of the exchange rate.

The growth series .KD.ZG is also possible for growth from one year to the next. For a chart of levels over time we want .KD on a ratio scale, where the slope is the growth rate. Constant LCU gives the same growth, but then each country has another unit. To compare living standards across countries in one year, take PPP: `NY.GDP.PCAP.PP.KD`.

## How many countries match one word?

[Notebook question 3 · 3 minutes]

[You want data about Guinea, in West Africa. A program searches the names of all countries, as the library of the World Bank does.]

1. **Predict.** How many countries have the word Guinea in their name: 1, 2, or 4?
2. **Test.** Run the cell: it searches for Korea. Then write **Guinea** in the place of Korea.
3. **Explain.** Your program takes the first country of the list. What goes wrong, and what is safer than a name?

[**Finished early?** Search for **Niger**, and then for **Dominica**. Who comes along?]

The third line asks each name: do you contain this word? The last line keeps the rows with the answer yes. Let students write the names of the countries that they expect before they run the cell.

The next slides give the answer. Collect predictions first.

## Four countries have Guinea in their name, and each one has its own code

| Search | What comes back |
|:--------------|:------------------------------------------------------------------------|
| Guinea | `GNQ` Equatorial Guinea, `GIN` Guinea, `GNB` Guinea-Bissau, `PNG` Papua New Guinea |
| Korea | `KOR` South Korea, `PRK` North Korea |
| Niger | `NER` Niger, `NGA` Nigeria |

- The first country of the list was Equatorial Guinea, and not Guinea.
- At the World Bank, `wb.economy.info(q="Guinea")` does this search.

[Search with a name, and download with a code.]

Compare with the predictions of the room. Papua New Guinea is not even in Africa.

The list of the class notebook is in alphabetical order, so a program that takes the first match gets Equatorial Guinea. Nothing in the result says that it is the wrong country.

The extra line of the question: Niger also finds Nigeria, and Dominica also finds the Dominican Republic.

## A search for Korea finds two countries

- `KOR` is South Korea, with high income (`HIC`). `PRK` is North Korea, with low income (`LIC`).
- `EAS` is the region: East Asia and the Pacific.
- Each source writes names in its own way: here South Korea is "Korea, Rep.".

[Check the whole name, and not only one word of it.]

The function searches the names of all economies. It returns the code, the name, the region, and the income group.

The slide cuts the long name of North Korea. The word Congo has the same problem: it finds Congo, Dem. Rep. and Congo, Rep.

## One call downloads one indicator for five countries

[A wide table: one row for each country, one column for each year. In 1960, South Korea was poorer than Brazil.]

The call has the code of the indicator, the codes of the countries, and the years. The range goes to 2029: years without data do not come back, so it is safe to ask for more. The part numericTimeKeys=True gives the years as numbers, and labels=True adds the names of the countries.

The output is cut after 1962. The values are constant dollars of 2015: about 1,038 in South Korea and 2,604 in Brazil in 1960.

## `melt` again, and then a chart on a ratio scale

- `melt` turns each column of a year into rows, as for FRED.
- `log_y=True` draws a **ratio scale**: the same distance up is the same ratio, so the same slope is the same growth rate.

The ratio scale is explained in Appendix A, Section A.5.5, and in Chapter 3. The appendix also sets the names of the axes and the numbers on them (100, 300, 1,000, and so on).

## Which of the five economies grew fastest since 1960?

[Brazil, China, India, South Korea, or the United States? And how can you see it on a ratio scale?]

Ask for one country and one reason. The reason that we want: on a ratio scale, the steepest line grew fastest, whatever its level.

## On a ratio scale the steepest line grew fastest

[Data: World Bank, [World Development Indicators](https://databank.worldbank.org/source/world-development-indicators), [`NY.GDP.PCAP.KD`](https://data.worldbank.org/indicator/NY.GDP.PCAP.KD) (constant 2015 U.S. dollars), downloaded with `wbgapi`. Growth across countries: Chapter 3 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: GDP per person in constant 2015 dollars, ratio scale, 1960–2025. Hover to read a country-year. Click a country in the legend to hide it; double-click to isolate it.

Do live: isolate Korea and Brazil to show the crossing; then China and India.

## China and South Korea grew fastest, and Brazil slowed down after 1980

| Growth of GDP per person, percent a year | 1960 to 1980 | 1980 to 2025 | 1960 to 2025 |
|:-----------------------------------------|:-----------:|:-----------:|:-----------:|
| China | 3.0 | 8.0 | [6.4] |
| South Korea | 7.2 | 5.0 | [5.7] |
| India | 1.2 | 4.2 | 3.3 |
| Brazil | 4.7 | [0.9] | 2.1 |
| United States | 2.5 | 1.8 | 2.0 |

- South Korea was poorer than Brazil in 1960. It passed Brazil in 1986.
- The distance between two lines is a ratio, and not a number of dollars.

The numbers are average growth rates, computed from the data of the graph (constant dollars of 2015). Why some countries grow fast is the topic of Chapters 3 to 6.

## A snapshot: two indicators for every country in one year

- `"all"` asks for every economy. `skipAggs=True` leaves out groups such as "World".
- `columns="series"` gives one column for each indicator.

Two indicators in one call: GDP per person at PPP, in constant international dollars of 2021, and life expectancy at birth in years. PPP is the right measure to compare living standards.

Without skipAggs, the table would also have regions and income groups, and each of them would be a point of the graph. The rows come in reverse order of the codes, which does not matter for a graph with points.

The code on the slide is a little shorter than the one of the appendix, which renames the columns one by one.

## `merge` adds the income group of each country

[A dictionary turns codes into names. The two tables meet at the code of the country: 73 + 58 + 46 + 20 = 197.]

wb.economy.DataFrame lists every economy with its region and its income group. The function map looks up each code in the dictionary.

The parts left_index and right_index tell merge to match the two tables by their index, the code with three letters.

## Do people in richer countries live longer?

[As income rises, does life expectancy rise steadily, faster and faster, or more and more slowly?]

[Draw the cloud of 197 countries before you see it. To the right: GDP per person, on a ratio scale. Up: life expectancy in years.]

Let students draw the shape in the air or on paper. The good debate is between a straight line and a line that becomes flat.

## Life expectancy rises steeply among poor countries, then flattens

[Data: World Bank, [WDI](https://databank.worldbank.org/source/world-development-indicators), [`NY.GDP.PCAP.PP.KD`](https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.KD) (PPP, constant 2021 international dollars) and [`SP.DYN.LE00.IN`](https://data.worldbank.org/indicator/SP.DYN.LE00.IN), 2023; income groups from the [World Bank classification](https://datahelpdesk.worldbank.org/knowledgebase/articles/906519). Related to Chapter 3 of Jones (2024).]

How to read it: one dot per country in 2023; x is GDP per person at PPP on a ratio scale, y is life expectancy in years; colours are the World Bank income groups. Hover over a dot to see the country's name.

Do live: hover the lowest dots in the high-income group and the highest in the low-income group; click income groups in the legend to hide and show them.

## The cloud bends: large gains at low incomes, small gains at high incomes

- Among poor countries, life expectancy **rises steeply** with income.
- Among rich countries, the cloud is **almost flat**.
- The scale matters: each step to the right multiplies income by the same number.

[The graph shows that two things go together. It does not show a cause: health systems and education also differ between rich and poor countries.]

A warning for students of public policy: the graph does not say how many years of life a country wins when its income rises. Health systems, education, and institutions change along the same axis.

## The World Economic Outlook of the IMF comes with forecasts

- The IMF publishes it **twice a year**, in April and October.
- It has growth, inflation, unemployment, and debt for about 190 countries, **with forecasts for the next five years**.

Which datasets? → Which dimensions? → Which codes? → The data

[The four steps of the library `imfp`. A **dimension** is a choice that you make: the country, the indicator, and how often.]

The four steps are the logic of most international databases, so they are worth learning once: a database holds datasets; each dataset has dimensions (country, indicator, frequency); each dimension has a list of allowed codes; a download picks codes for each dimension.

The four functions of imfp are imf_get_dataflows, imf_get_datastructure, imf_get_codelists, and imf_get. The same logic returns in Act IV.

## Step 1: which datasets exist?

[`WEO` is the latest edition. The other two are old editions, kept as **vintages**.]

The site of the IMF has 224 datasets. The filter keeps the ones with World Economic Outlook in their name.

This is Idea 3 again. With the old editions, a researcher can compare what the IMF expected in April 2026 with what happened.

## Steps 2 and 3: which dimensions, and which codes?

[Five codes, and Python cuts the names. Print a name in full before you trust it: `indicators.loc[16, "name"]`.]

Step 2: the dataset has three dimensions, in this order: country, indicator, and frequency.

Step 3: the filter keeps the codes about GDP at constant prices. The part case=False ignores capital letters. The names are long, and pandas cuts them after 50 letters.

## Which code is the growth rate of real GDP?

[Five codes are about GDP at constant prices. Which one is the **percent change**?]

| Code | How to read it | What it is |
|:----------------|:------------------------------------|:-----------------------------------|
| `NGDP_R` | GDP, **r**eal | the level of real GDP |
| `NGDP_RPCH` | GDP, **r**eal, **p**ercent **ch**ange | [the growth rate] |
| `NGDPRPC` | GDP, **r**eal, **p**er **c**apita | real GDP per person, used in Act VI |

The codes of the IMF are easy to read when you know the pattern: NGDP is GDP, R is real, PCH is percent change, and PC is per capita.

## Step 4: choose the codes, and download

[We made this download in October 2026. What is the last year in the table?]

[The numbers for 2027 to 2031 are forecasts, and nothing in the table says so.]

The function takes the dataset and a dictionary: for each dimension, the codes that we want. The columns TIME_PERIOD and OBS_VALUE hold the year and the value. The years arrive as text, and astype(int) turns them into numbers.

Ask for the prediction. Many students say 2025 or 2026. The table goes to 2031. Data and forecasts stand in one column, and nothing in it says where the facts end. The appendix also prints the date of the update: 30 September 2026, for the October edition.

The output is a little shorter than the one of the appendix, which writes the names of the countries.

## Shade the years of the forecasts, so that nobody takes them for data

- `add_vrect` draws a gray band over the forecasts. `add_hline` draws the line at zero.
- The band moves by itself: in a new run in 2027, it begins in 2027.

The band begins half a year before the first forecast, so that its point stands inside the band. The code is a little shorter than the one of the appendix, which also writes the names of the countries and of the axes, and shows the years since 2000.

## A forecast from the year 2009

[Notebook question 4 · 3.5 minutes]

[In February 2009, an office of the U.S. Congress made a forecast. With a new spending program, unemployment would be 5.4 percent at the end of 2013.]

1. **Predict.** When did it really fall to 5.4 percent: at the end of 2013, within one year after it, or later?
2. **Test.** Run the cell. On the line What happened, find the first month with 5.4 percent.
3. **Explain.** The forecast is smooth, and the facts are not. Why?

[**Finished early?** Write **without the program** in the place of with a small effect of the program. Which forecast was closer?]

The office is the Congressional Budget Office. Its forecasts are for the fourth quarter of each year. This library has no forecasts of the IMF, so the class uses a forecast whose end we know. The text above the graph tells the largest miss: ask students to read the graph first. It also says that a miss of the forecast is no proof about the effect of the program.

The next slides give the answer. Collect predictions first.

## Unemployment fell to 5.4 percent in March 2015, more than a year later

| Unemployment, end of the year, percent | 2009 | 2011 | 2013 | 2015 |
|:------------------------------------------|:------:|:------:|:------:|:------:|
| Forecast of February 2009 | 8.5 | 7.2 | [5.4] | 4.8 |
| What happened | 9.9 | 8.6 | [6.9] | 5.0 |

[The last numbers of a table are the newest facts.]

[In many tables, the last numbers are forecasts. A forecast is what a model assumes, and not an observation. Mark it, and say its date.]

Compare with the predictions of the room. At the end of 2013, unemployment was 6.9 percent, 1.5 points above the forecast. It reached 5.4 percent in March 2015.

Why is the forecast smooth? Nobody knows the date of the next shock, so a forecast shows a gradual return to normal.

The end of the year is the average of October, November, and December. The forecast is the one with a small effect of the program. The one without the program said 5.5 percent for the end of 2013. In both cases unemployment was higher. This is no proof that the program helped or failed: nobody can see the same economy without it.

## Actual growth jumps around; the forecasts are smooth

[Data: International Monetary Fund, [World Economic Outlook database](https://www.imf.org/en/Publications/WEO/weo-database), `NGDP_RPCH` (real GDP, percent change), from the [IMF data portal](https://data.imf.org/) with `imfp`. Growth over the business cycle: Chapter 9 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: real GDP growth in percent per year, 2000–2031, five countries; the grey band marks the IMF forecasts; the thin line is zero. Hover a marker to read a value; click a country in the legend to hide it.

Do live: isolate the United States and Germany to see 2009 and 2020; then look at China's forecast path.

## A forecast assumes a slow return to normal growth

| Growth of real GDP, percent a year | 2009 | 2020 | 2027, forecast | 2031, forecast |
|:----------------------------|:---------:|:---------:|:------------:|:------------:|
| United States | [−2.6] | −2.1 | 2.3 | 1.8 |
| Germany | [−5.5] | −4.0 | 1.1 | 0.6 |
| China | 9.4 | 2.3 | 4.0 | 3.3 |
| India | 7.9 | [−5.8] | 7.0 | 6.8 |

- The facts jump: the crisis of 2009 and the pandemic of 2020 stand out.
- The forecasts are smooth, because nobody knows the date of the next crisis.

[Say which edition a forecast comes from: here, October 2026.]

The numbers are the ones of the graph. The IMF assumes that each economy goes back to its normal growth step by step. The old editions of Step 1 show how the forecasts change from one edition to the next.

# One standard, one door

[Act IV]

## SDMX: one standard, so one library speaks to many agencies

- **SDMX** is a standard for data, shared by central banks and statistical agencies.
- The library `sdmx1` speaks it. You import it as `sdmx`.
- This is way 2 of the four: learn one library, and reach many agencies.

SDMX means Statistical Data and Metadata eXchange. The full list has 36 codes, and the slide shows 13 of them. ECB is the European Central Bank, ESTAT is Eurostat, and WB is the World Bank. National offices are there too: INSEE for France, ISTAT for Italy, ABS for Australia, INEGI for Mexico. BBK is the Bundesbank, the central bank of Germany.

## In SDMX every series is a key: one code for each dimension

[M] . [USD] . [EUR] . [SP00] . [A]

| Dimension | Code | Meaning |
|:------------------------|:-----------:|:-------------------------------|
| `FREQ` | `M` | every month |
| `CURRENCY` | `USD` | the U.S. dollar |
| `CURRENCY_DENOM` | `EUR` | for one euro |
| `EXR_TYPE` | `SP00` | the spot rate, the price of today |
| `EXR_SUFFIX` | `A` | the average of the month |

[Which code do you change to get the yen?]

[Only one: `USD` becomes `JPY`.]

The ECB's exchange-rate dataset EXR has five dimensions. A key picks one code for each, in a fixed order. The full series name is EXR.M.USD.EUR.SP00.A.

This is the core skill of SDMX: when you understand one key, the neighbor series are one code away. The British pound is GBP. The website of the European Central Bank shows the series and their keys (dataset EXR).

SP00 ends with two zeros, and not with the letter O. With SPOO, the result is empty or an error.

## The ECB client downloads a key in four lines

[In September 2026, one euro cost 1.15 dollars.]

Line by line: a client for the ECB; the key as a dictionary of dimension: code; the data request with a start period; sdmx.to_pandas returns a pandas Series (one column with an index), and .reset_index() turns it into a table with one column per dimension plus a value column; TIME_PERIOD arrives as text, so pd.to_datetime makes it a date.

## Lowest and highest: a few lines of code find them

[How low and how high was the euro, in dollars, since 1999?]

[`idxmin` does not give the value. It gives the row where the value stands.]

Many students expect a small range. The euro was well below one dollar in 2001, and far above it in 2008.

The code is written in a shorter way than in the appendix, and it prints the same two lines.

## Turn the exchange rate around

[Notebook question 5 · 3.5 minutes]

[In July 2008, one euro cost 1.58 dollars, the most since 1999. Another website shows the same data the other way: euros for one dollar.]

1. **Predict.** There, is July 2008 the highest point, the lowest point, or a point in the middle?
2. **Test.** Run the cell. Then delete **1 /** in the third line, and run it again.
3. **Explain.** A line goes up. What must you know before you say that the euro becomes stronger?

[**Finished early?** Write **"Japan"** in the place of Euro area, with 1 / and without it. When was the yen strongest?]

The library stores euros for one dollar, so 1 / euros is dollars for one euro. The function idxmax gives the month of the highest value. For Japan, students change the first line. The word euros is then only a name for yen.

The next slides give the answer. Collect predictions first.

## The highest point becomes the lowest one, because the quote is turned around

| The same data | July 2008 | September 2026 | A line that goes up means |
|:-----------------------------|:----------------:|:----------------:|:--------------------------|
| dollars for one euro | [1.58], highest | 1.15 | a **stronger** euro |
| euros for one dollar | [0.63], lowest | 0.87 | a **weaker** euro |

- One number is 1 divided by the other. Both are correct.
- Websites and newspapers do not all use the same direction.

[Read the unit of an exchange rate as a sentence: "dollars for one euro".]

Compare with the predictions of the room. Many say that July 2008 is the highest point in both. But 1 divided by the largest number is the smallest number.

The euro was strongest in July 2008 and weakest in October 2000 in these data: 1.17 euros for one dollar, or 0.85 dollars for one euro. The series of the European Central Bank has 0.85 too, but in June 2001. In both sources, the two months are almost equal. It is a small example of Act VI: two good sources, two dates.

The extra line of the question: the yen was strongest in October 2011, at about 77 yen for one dollar, and weakest in July 2026, at about 162. Chapter 20 is about exchange rates.

## A euro has bought from 0.85 to 1.58 dollars since 1999

[Data: European Central Bank, [ECB Data Portal](https://data.ecb.europa.eu/data/datasets/EXR), series `EXR.M.USD.EUR.SP00.A` (euro reference exchange rate, U.S. dollar, monthly average), downloaded with `sdmx1`. Exchange rates: Chapter 20 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: U.S. dollars per euro, monthly average, since January 1999. A higher line means a stronger euro (a weaker dollar). Hover to read a month.

Do live: point at 2001 (below 0.9), 2008 (the peak), and 2022 (back near parity).

September 2026 is at 1.15. Many students have only seen a euro above one dollar, except for a short time in 2022.

## The same code reaches another agency: Eurostat through `sdmx1`

[A] . [Y15-74] . [PC_ACT] . [T] . [ES+DE]

[every year . ages 15 to 74 . percent of the labor force . men and women . Spain and Germany]

[Only three things change: the agency, the table, and the key.]

Here the key is one text: the codes in their fixed order, with dots between them, and + for several codes. This is shorter than the dictionary of the last example, but you must know the order of the dimensions: frequency, age, unit, sex, and country.

The table is long, and Spain comes after Germany, so the last rows show Spain. Unemployment there was 14.9 percent in 2021 and 13.0 in 2022.

The codes of countries differ between sources: Spain is ES here, and ESP at the World Bank and the IMF.

## The library `eurostat`: ask for the dimensions first

[Every table of Eurostat has a code. The table `une_rt_a` has the yearly unemployment rate.]

[How many dimensions? Think of the key that you have just seen for this table.]

[The same five dimensions as in the key of `sdmx1`: it is the same table.]

This is way 1 for Eurostat: a library for one source. get_pars lists the dimensions, so we know what we can filter. Large tables have many dimensions, and it would be slow to download everything.

## `filter_pars` keeps only the rows that you want

- No filter for the country, so every country comes back, in a wide table.
- Two letters for each country: `AT` is Austria, `EL` is Greece. `EU27_2020` is the European Union.

The filters: ages from 15 to 74, both sexes (T for total), and percent of the labor force (PC_ACT).

The long name geo\\TIME_PERIOD says "countries down, time across". In Python, two backslashes in a text stand for one.

What does NaN mean? The next slide answers.

## An empty cell is not a zero

Unemployment in Austria in 2003, at Eurostat: `NaN`

[An empty cell means zero, so I fill it with 0.]

[`NaN` means "not a number": this table has no value for this year. A zero would say that everybody in Austria who looked for a job had one. Leave the cell empty, and say from which year your data start.]

Students often worry about a column with NaN. It is normal: many series start later. In this table, the first five countries (Austria, Bosnia and Herzegovina, Belgium, Bulgaria, and Switzerland) have no value for 2003 to 2005.

A zero also changes every average that you compute afterwards. pandas leaves NaN out of an average, but it counts a zero.

The table is the one of Eurostat for unemployment in Europe, one number for each country and year. The slides for home show its code.

## Names from a dictionary, and then the latest year

- `get_dic` returns pairs of a code and a name. `dict` makes a dictionary of them.
- `sort_values` puts the countries in order. The sign `~` means "not".

A code that begins with EA is a group of countries of the euro area, and not a country.

The appendix then prints the last five rows: Greece 8.9, Finland 9.7, Spain 10.5, North Macedonia 11.5, and Bosnia and Herzegovina 12.2 percent. The graph shows them, so ask for a guess first.

## Where in Europe is unemployment highest?

[Is the number of the European Union closer to the top or to the bottom of the list?]

[Name the two members of the European Union that you expect at the top.]

Collect guesses. Finland surprises many.

## In the EU, Spain and Finland have the highest unemployment

[Data: Eurostat, [table `une_rt_a`](https://ec.europa.eu/eurostat/databrowser/view/une_rt_a/default/table), ages 15–74, downloaded with the `eurostat` package. Unemployment: Chapter 7 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: one bar per country, unemployment in percent of the labor force (ages 15–74), 2025; the European Union bar is in a different colour. Bars are sorted by length. Hover a bar to read the value.

Do live: find the EU bar and the countries around it; hover the top and the bottom.

## Unemployment differs a lot, even inside one market

| Unemployment in 2025, percent | First | Next |
|:--------------------------------|:------------------------|:----------------------|
| Highest in the European Union | Spain [10.5] | Finland [9.7] |
| Lowest in the European Union | Czechia 2.8 | Malta and Poland 3.1 |
| The European Union | 6.0 | |
| Outside the Union | Bosnia and Herzegovina [12.2] | North Macedonia 11.5 |

[One common market, and for many countries one currency, and still very different labor markets.]

The numbers are the ones of the graph, for ages 15 to 74. Greece is third in the European Union, with 8.9 percent. Why the rates differ so much is a question of Chapter 7.

## DBnomics: one door to many providers

- DBnomics **copies** the data of the IMF, the OECD, Eurostat, the ECB, and many national offices.
- One website for the search, and one library for Python. This is way 3, a collection.
- Every series has an address with three parts: **provider / dataset / series**.

The address reads: provider IMF, dataset WEO:latest, series USA.NGDP_RPCH.pcent_change, the same indicator code we downloaded with imfp in Act III.

Find addresses by searching db.nomics.world; the address is shown on every series page.

## DBnomics keeps a copy, and a copy can be old

| Growth in the United States, forecast for | 2027 | Last year of the table |
|:-----------------------------------------------|:---------:|:-----------------:|
| from the IMF, with `imfp` | [2.29%] | 2031 |
| from DBnomics, dataset "WEO latest" | [1.98%] | 2030 |

- DBnomics **copies** the data of many agencies. This copy is most likely an older edition, an old **vintage**.
- On the same day, U.S. unemployment ended in September 2026 at FRED, and in May 2026 in the copy.

[Look at the latest date of a copy. For the newest number, go to the source.]

Both downloads are from the same day, 17 October 2026. imfp read the October edition of the World Economic Outlook, with forecasts to 2031. The copy at DBnomics has forecasts to 2030, so it is most likely an earlier edition. For 2027 it has 1.983 percent, and the IMF has 2.293.

DBnomics is excellent to explore, and for providers that are hard to reach in another way. But it is only as fresh as its last copy. Check it with code: us_growth["period"].max() gives the last year.

The second example is unemployment in the United States, in the OECD data at DBnomics. The appendix prints "Latest month: May 2026" for the OECD data at DBnomics. We do not know if the delay comes from DBnomics or from the OECD.

## Unemployment data of the OECD, through DBnomics

- The second form of `fetch_series`: the provider, the dataset, and a dictionary with codes.
- FRED already had September 2026 on the same day.

[This line prints the latest month of the whole table. One country can end earlier: here the United Kingdom ends in January 2026.]

The dataset is called Key Economic Indicators. The codes: five countries, every month, unemployment.

In the table, the United States goes to May 2026. Germany, France, and Japan end in April, and the United Kingdom in January. We do not know if the delay comes from DBnomics or from the OECD.

## One pandemic, five countries: did unemployment jump by the same amount?

[In 2020, unemployment went up in the United States, Japan, Germany, France, and the United Kingdom. By the same amount?]

Ask for a guess of the highest month in the United States and in Germany. Then show the graph.

## In 2020 U.S. unemployment jumped far higher than in Europe or Japan

[Data: OECD, [Key Economic Indicators](https://data-explorer.oecd.org/) (`DSD_KEI@DF_KEI`, measure `UNEMP`, monthly), through [DBnomics](https://db.nomics.world/OECD/DSD_KEI@DF_KEI). Unemployment across countries: Chapter 7 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: monthly unemployment rates in percent since January 2000 for five countries. Hover to read a month; drag to zoom into 2019–2021.

Do live: zoom into 2020 and compare the U.S. spike with Germany and Japan.

## Europe and Japan protected jobs, and U.S. firms hired again later

| Unemployment in 2020, percent | Before the pandemic | The highest month |
|:----------------------------|:-------------------:|:------------------------:|
| United States | 3.5 | [14.8], in April |
| France | 7.8 | 9.1, in August |
| United Kingdom | 3.9 | 5.3, in November |
| Germany | 3.2 | 3.9, in August |
| Japan | 2.4 | 3.1, in December |

- European countries and Japan used **short-time work**: firms cut hours, the government pays a part of the wages, and people keep their jobs.
- Firms in the United States laid workers off, and hired many of them again.

Before the pandemic means the lower of January and February 2020. The numbers are the ones of the graph. Chapter 10 comes back to jobs and hours in the pandemic.

## Three doors lead to the same table of Eurostat

Table `une_rt_a`: unemployment in Europe, one number for each year

[freq . age . unit . sex . geo = every year . 15 to 74 . percent . total . country]

| Door | Way | How you name the data |
|----------------------|--------------|-----------------------------------------------------------|
| `sdmx1` | 2: standard | `estat.data("une_rt_a", key="A.Y15-74.PC_ACT.T.ES+DE")` |
| `eurostat` | 1: library | `get_data_df("une_rt_a", filter_pars={"age": "Y15-74", ...})` |
| `dbnomics` | 3: collection | `fetch_series("Eurostat", "une_rt_a", dimensions={"geo": ["ES", "DE"], ...})` |

[Learn the dimensions once, and every door opens.]

This slide puts the three tools of the act side by side. The first two rows are code of the appendix, without the first word of the library. The third row has the form that we used for the OECD. The appendix does not run it. It was tested on 18 October 2026, and it returns the same two series.

What stays the same at every door: the code of the table, and its five dimensions.

# Files on the web

[Act V]

## Some key datasets have no library: pandas reads their files

| File | Function of pandas | Example |
|:-----------------------|:------------------------------------|:-------------------------------------|
| CSV (`.csv`) | `pd.read_csv(address)` | FRED, Our World in Data, this book |
| Excel (`.xlsx`) | `pd.read_excel(address, ...)` | Maddison Project |
| Stata (`.dta`) | `pd.read_stata(address)` | Penn World Table |

[This is way 4. The only hard part is to find the address of the file.]

All three functions accept a web address as well as a file path. Stata is a statistics program popular with economists; its .dta files keep variable types and are compact.

The next slides show three ways to find an address: ask the archive of the data (Penn World Table), a fixed address in the archive (Maddison Project), and the address of a chart with .csv at the end (Our World in Data).

## The Penn World Table compares productivity across countries

- It has real GDP, workers, hours, capital, and productivity for [185] countries, from 1950 to 2023.
- The units are the same for all countries, so we can compare them. Chapters 3 to 6 use it a lot.
- It is stored in a data archive, DataverseNL.
- Each dataset there has a **DOI**, a permanent name. The files can move, and the DOI still works.

The DOI of the Penn World Table 11.0 is 10.34894/FABVLR. The paper is Feenstra, Inklaar, and Timmer (2015).

## Ask the archive for the list of its files

- `requests` downloads anything from the web. Here it asks for the files of one DOI.
- The answer is in the form **JSON**: lists inside lists. `.json()` reads it.
- `pd.json_normalize` makes a flat table of it.

The address asks for the files of the latest version of the dataset with this DOI. The list of files stands under the name "data". The columns get names with dots, such as dataFile.id.

## Twelve files, and the main one is `pwt110.dta`

[The code looks up the number of the file by its name. So it still works when the archive changes the numbers.]

The slide shows five of the twelve files. The Excel file works too, but the Stata file is smaller (3.7 MB against 5.8 MB) and faster. The list also has the user guide: read it before you use a variable.

## One line reads the Penn World Table: 185 countries and 74 years

[185 countries, 1950 to 2023. How many rows?]

[13,690 rows: 185 × 74. A long table has one row for each country **and** year.]

The number at the end of the address is the number of the file in the archive. The appendix looks it up by the name of the file, so its code also works when the archive changes the numbers.

The numbers of the rows begin with 0, so the last one is 13,689. The table has 51 columns.

rgdpo is real GDP in millions of dollars of 2021 at PPP. emp is the number of people who work, in millions, and pop is the population, in millions. These are the 48,054 and the 16.069 of question 1.

## GDP per worker, relative to the United States

$$\text{GDP per worker} = \frac{\text{GDP}}{\text{workers}} \qquad\quad \text{relative} = 100 \times \frac{\text{GDP per worker of the country}}{\text{GDP per worker of the United States}}$$

- GDP and workers are both in millions, so the ratio is in dollars for each worker.
- We divide by the United States **of the same year**: 100 means as productive as the United States in that year.

GDP per worker is a measure of the productivity of labor (Chapter 4). The next slide, for home, has the code of the appendix. The class notebook makes a wide table, with one column for each country, and divides two columns.

GDP per worker is not income per person: people who do not work are not in it.

## In code: give every row the United States of the same year

- Take the rows of the United States, give the column a new name, and `merge` them back by year.
- `isin` keeps six countries. The sign `&` means "and".

After the merge, every row has two numbers: its own GDP per worker, and the one of the United States in the same year. So one division is enough.

The class notebook does the same with a wide table, with one column for each country. The appendix also writes a title and the names of the axes.

## South Korea went up. And Japan?

[Notebook question 6 · 4 minutes]

[GDP per worker in South Korea was 22 percent of the one in the United States in 1980, and 69 percent in 2023. Japan was at 59 percent in 1980.]

1. **Predict.** Where was Japan in 2023: at about 85, about 70, or about 55 percent?
2. **Test.** Run the cell. Then write **Japan** in the place of South Korea.
3. **Explain.** Your number compares two countries. What can change it, even when nothing changes in Japan?

[**Finished early?** Add 1990 and 1996 to the list of years. When was Japan closest to the United States?]

These are the steps of the last slides: GDP divided by workers, then divided by the United States of the same year. The function pivot makes a wide table, with one column for each country. GDP and workers are both in millions, so the ratio is in dollars for each worker.

The next slides give the answer. Collect predictions first.

## Japan went from 59 to 81, and back to 54 percent

| GDP per worker, United States = 100 | 1980 | 1996 | 2023 |
|:------------------------------------------|:-------:|:-------:|:-------:|
| Japan | 59 | [81] | [54] |
| South Korea | 22 | 62 | 69 |

- In Japan, GDP per worker rose from 45,700 dollars in 1980 to 80,500 in 1996.
- In 2023 it was 81,000 dollars, almost the same as in 1996.
- In the United States, it went from 77,700 to 99,300, and then to 149,400 dollars.

[A relative number can fall while the country grows. Always read what stands below the line.]

Compare with the predictions of the room. Few expect that Japan is lower in 2023 than in 1980.

The numbers are the ones of the class notebook, from the Penn World Table 11.0, in dollars of 2021 at PPP. Between 1996 and 2023, GDP per worker in Japan was not constant: it rose to 91,700 dollars in 2007, and then it fell. In South Korea it went from 16,800 in 1980 to 102,400 in 2023.

The extra line of the question: Japan has 73 percent in 1990 and 81 percent in 1996, its highest point.

GDP per worker is not GDP per hour. If people work fewer hours, GDP per worker falls while GDP per hour may not. Chapters 4 to 6 ask why countries differ.

## Korea climbed from under a tenth to over half of U.S. productivity

[Data: Feenstra, Inklaar and Timmer (2015), [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/), `pwt110.dta` from [DataverseNL](https://dataverse.nl/dataset.xhtml?persistentId=doi:10.34894/FABVLR); GDP per worker is `rgdpo / emp`. Related to Chapters 3 and 4 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: GDP per worker as a percent of the U.S. level in the same year (United States = 100), 1960–2023. Hover to read a country-year; click countries in the legend.

Do live: isolate Korea and Mexico; then China and India.

What to notice: South Korea goes from 9 percent in 1960 to 69 percent in 2023. China is at 7 percent in 2000 and at 28 percent in 2023, so its climb starts late. Mexico moved the other way: 71 percent in 1980, and 29 percent in 2023. Germany is below its highest value too, 83 percent in 2008. Why one country catches up and another does not is the topic of Chapters 4 to 6.

## South Korea and China caught up, and Mexico fell behind

| GDP per worker, United States = 100 | 1960 | 1980 | 2000 | 2023 |
|:--------------------------|:-------:|:-------:|:-------:|:-------:|
| South Korea | 9 | 22 | 57 | [69] |
| China | 2 | 3 | 7 | [28] |
| India | 6 | 5 | 5 | 13 |
| Germany | 45 | 64 | 76 | 74 |
| Brazil | 16 | 22 | 24 | 27 |
| Mexico | 60 | [71] | 40 | [29] |

[One call finds the file, and one line reads it: no library for this source.]

The numbers are the ones of the graph. The climb of China starts late, around 2000. Mexico moved the other way after 1981. Why one country catches up and another does not is the topic of Chapters 4 to 6.

## The Maddison Project is one large Excel file

- 131,144 rows: 169 countries, from the year 1 to 2022. Few countries have the early years.
- `gdppc` is GDP per person in dollars of 2011. `pop` is in **thousands**.

[Without `sheet_name`, pandas reads the first sheet, and here this is a page of notes.]

An Excel file has several sheets: Notes, Sources, GDPpc, Population, Full data, and more. The sheet Full data is already a long table.

It stands in the same archive as the Penn World Table, so the same kind of address works. The file has about 5 MB.

The last row has the 15,205 thousand people of question 1. The Penn World Table has 16.069 million for the same country and year. For a graph, dropna(subset=["gdppc"]) leaves out the rows without a value.

## Two centuries of GDP per person: choose five countries, and draw

- `dropna(subset=["gdppc"])` leaves out the rows without GDP per person. The early years have many gaps.
- `log_y=True` is the ratio scale again: a straight line is constant growth.

[Around 1820, was the United Kingdom twice as rich as India, or ten times?]

Five countries since 1820. Without dropna, Plotly would break the lines at every empty year. The appendix also writes the names of the axes.

Collect guesses for the last question before you show the graph.

## Around 1820 the five economies were much closer than today

[Data: Bolt and van Zanden (2024), [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023), `mpd2023_web.xlsx` from [DataverseNL](https://dataverse.nl/dataset.xhtml?persistentId=doi:10.34894/INZBF2). Inspired by the long-run growth facts of Chapter 3 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: GDP per person in 2011 dollars on a ratio scale, 1820–2022, five countries. Hover to read a year. On a ratio scale, a straight line is constant growth.

Do live: hover the 1820 values; then follow Japan's climb after 1950 and China's after 1980.

## The United Kingdom and the United States pulled away first

| GDP per person, dollars of 2011 | Around 1820 | 2022 | Times higher |
|:-------------------------|:----------:|:----------:|:----------:|
| United Kingdom | 3,306 | 38,407 | 12 |
| United States | 2,674 | 58,487 | 22 |
| Japan | 1,317 | 38,269 | 29 |
| India | 937 | 7,766 | 8 |
| China | 882 | 19,238 | 22 |

- Around 1820, the highest number was about 4 times the lowest. In 2022, it is about 8 times.
- Japan caught up in the 20th century. China and India took off in the last few decades.

The United Kingdom was 3.5 times as rich as India around 1820. The number of India is for 1821. In 2022, the United States has the highest number of the five, and India has the lowest: 7.5 times. Chapter 3 begins with these facts.

## Our World in Data: write `.csv` after the address of a chart

- The website asks programs to say who they are, with a **User-Agent**: a short label.
- The last years are empty. For Zimbabwe, the last value is 49.2% in 2019.
- The table also has regions, such as "South Asia (WB)".

Our World in Data makes charts from the data of many sources. Without the User-Agent, it sometimes refuses the download with the error 403 Forbidden.

Data on poverty come from surveys of households, and surveys are rare, so the series have gaps. The line of poverty is 3 dollars a day, in prices of 2021. The backslash in the output says that the table goes on below.

## Take a column by its name, and not by its place

[`poverty` is a table of the website Our World in Data, read from its CSV file.]

[The number that I need is in the fourth column. So I always take the fourth column.]

[The owner of a file can add a column. Then the fourth column holds something else, and your code runs without an error. Use the name, or print it.]

The table is the one of Our World in Data on extreme poverty. Python counts from 0, so columns[3] is the fourth column. The appendix takes it by its place, because its name is long: "Share of population in poverty ($3 a day)". Then it prints the name as a check.

It is the same lesson as in question 1 and question 3: a wrong unit, a wrong country, or a wrong column gives a result, and not an error.

## Regions are rows of the same table

- The column `Entity` holds countries **and** regions. The regions of the World Bank end with "(WB)".
- Type each name exactly as in the table. A wrong name gives no error, only a missing line.

The table of Our World in Data mixes countries and regions in one column. If you take an average of the whole column, you count people twice.

The appendix also fixes the order of the names in the legend.

## Where did extreme poverty fall most since 1990?

[And where do most of the poorest people of the world live today?]

Collect guesses for both questions. Extreme poverty means less than 3 dollars a day, in prices of 2021.

## In East Asia, extreme poverty fell from a majority to almost nothing

[Data: World Bank, [Poverty and Inequality Platform](https://pip.worldbank.org/), as processed by [Our World in Data](https://ourworldindata.org/grapher/share-of-population-in-extreme-poverty) (below \$3 a day, 2021 prices); recent years are World Bank projections from older surveys. Related to Chapter 3 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the percent of the population living below 3 dollars a day (2021 prices), 1990 onward, for the world and four World Bank regions. Hover to read a year.

Do live: hover East Asia in 1990 and today; then Sub-Saharan Africa.

## Growth in China cut poverty, and most of the poorest now live in Africa

| People below 3 dollars a day, percent | 1990 | 2019 | 2025, projection |
|:-----------------------------------|:-------:|:-------:|:-------:|
| East Asia and the Pacific | [67] | 3 | [2] |
| South Asia | 50 | 9 | 2 |
| Sub-Saharan Africa | [62] | 44 | [44] |
| Latin America and the Caribbean | 21 | 6 | 4 |
| World | 43 | 11 | 10 |

- The fall in East Asia comes mostly from growth in China.
- The newest numbers are **projections** of the World Bank from older surveys.

The numbers are the ones of the graph, below 3 dollars a day in prices of 2021. Sub-Saharan Africa now has most of the extreme poor of the world. Chapter 3 is about growth and poverty.

## Every chapter of this book reads its data in the same way

- `BOOK_DATA` is the address of the data folder of the book on GitHub. The setup cell defines it.
- On GitHub, the button *Raw* of a file gives its plain address.

This is the U.S. unemployment rate of Chapter 7. The values are the ones of FRED in Act II: the file is a prepared copy of the same series, from 1950 on. Each folder has a file README.md that says where the data come from.

# One number, many sources

[Act VI]

## Five sources, five units: we cannot compare the dollars

| Real GDP per person, United States | Unit | 2000 | 2022 |
|:-----------------------------|:---------------------------------|---------:|---------:|
| FRED | dollars of 2017 | 49,915 | 66,037 |
| World Bank | dollars of 2015 | 48,616 | 64,322 |
| IMF | constant prices | 49,934 | 66,057 |
| Penn World Table | dollars of 2021 | 55,171 | 71,080 |
| Maddison Project | dollars of 2011 | 45,886 | 58,487 |

[The levels differ by thousands of dollars. But a **growth rate** has no dollars in it, so we can compare growth.]

This is the question of the first slide. We know how to reach each of the five.

The series are: FRED A939RX0Q048SBEA (quarterly, so we take the average of each year), World Bank NY.GDP.PCAP.KD, IMF NGDPRPC, Penn World Table rgdpna divided by pop, and Maddison Project gdppc.

For the Penn World Table we use rgdpna, real GDP from the national accounts, and not rgdpo, because it is the series for growth over time.

The last year with all five sources is 2022: the Maddison Project ends there, the Penn World Table ends in 2023, and FRED and the World Bank end in 2025. The IMF goes on with forecasts to 2031.

## Each source has its own code for the same idea

| Source | Series | What it is |
|:--------------------|:---------------------|:------------------------------------------------|
| FRED | `A939RX0Q048SBEA` | real GDP per person, every quarter |
| World Bank | `NY.GDP.PCAP.KD` | GDP per person, constant dollars of 2015 |
| IMF | `NGDPRPC` | GDP per person, constant prices |
| Penn World Table | `rgdpna / pop` | real GDP from the national accounts, for each person |
| Maddison Project | `gdppc` | GDP per person, dollars of 2011 |

[We know how to reach every one of them. The next slides put them in one table.]

For the Penn World Table we take rgdpna, and not the rgdpo of Act V. rgdpna is the series for growth over time in one country, and rgdpo is the one to compare countries.

## FRED has quarters: take the average of the four quarters of each year

[Why do we drop the current year before we take the average?]

[In October 2026, only the first quarters of 2026 exist. Their average is no number for a whole year.]

The part .dt.year takes the year out of each date. groupby("year").mean() puts the quarters of each year together and takes their average. rename("FRED") names the result after its source, and this becomes the name of the column later.

## The World Bank needs a turn, and the IMF needs years as numbers

- The table of the World Bank is wide, with one column for each year. `.T` swaps rows and columns.
- The goal: one column for each source, with the year as its **index**, the name of each row.

These are the calls of Act III, for one country and for real GDP per person. When every source has the same kind of index, pandas can match the years.

## The column of the IMF goes to 2031: forecasts are inside

- FRED and the World Bank end in 2025. The last years of the IMF are **forecasts**.
- In 2025, FRED has 70,020 and the World Bank 67,946: dollars of 2017 and dollars of 2015.

The last three years of each source. The forecasts leave the comparison by themselves: the last year with all five sources is 2022.

## `concat` puts the five columns side by side

- The Penn World Table and the Maddison Project are already in memory: no second download.
- `pd.concat` matches the years. Where a source has no value, it writes `NaN`.

The part axis=1 means side by side, and not one below the other. We use the two tables of Act V again. This is faster, and it is polite to the servers.

The years of the Penn World Table arrive as numbers with a decimal point, so astype(int) makes whole numbers of them.

## One table, five columns, and `NaN` where a source ends

[The last year with all five numbers is 2022. The levels differ from 45,886 to 55,171 dollars in 2000.]

The slide shows some of the years. The Maddison Project ends in 2022, the Penn World Table in 2023, the official sources in 2025, and the forecasts of the IMF in 2031.

The levels differ because the units differ. They say nothing about growth.

## The average growth rate of 22 years, in five steps

| Step | Reason |
|:----------------------------------------------------|:------------------------------------------------|
| $y_{2022} = y_{2000}\,(1+g)^{22}$ | the same rate $g$ in each of 22 years |
| $(1+g)^{22} = y_{2022} / y_{2000}$ | divide by $y_{2000}$: the dollars cancel |
| $1+g = (y_{2022} / y_{2000})^{1/22}$ | take the 22nd root |
| $g = (y_{2022} / y_{2000})^{1/22} - 1$ | subtract 1 |
| $g = (66{,}037 / 49{,}915)^{1/22} - 1 = 0.0128$ | FRED: 1.28 percent a year |

[In Python: `(66037 / 49915) ** (1 / 22) - 1`]

y is real GDP per person. This is the average growth rate of Chapter 3: the constant rate that takes the first value to the last one.

Write the first line on the board, and let students do the second one. In the second line, both numbers have the same unit, so the unit disappears. This is why we can compare the growth of five sources with five units.

66,037 divided by 49,915 is 1.323: 32 percent more income after 22 years. The two stars ** mean to the power of. The next slide, for home, does it for all five sources at once.

## In code: an index and the growth rate for all five sources at once

$$\text{index}_t = 100 \times \frac{y_t}{y_{2000}}$$

- An **index** divides each source by its own value of 2000. Every line starts at 100, without a unit.
- One line of code computes the growth of the five columns.

y is real GDP per person. sources.dropna() keeps the years with all five numbers, and index.max() is the last of them, 2022. When Python divides the table by one row, it divides each column by its own number.

The next slide shows the output. The graph of the five sources shows the index.

## Three sources say 1.28% a year, and the two research datasets say less

- FRED, the World Bank, and the IMF copy the latest official numbers of the United States.
- The other two are rebuilt every few years.
- The gap is 0.17 percentage points a year. After 22 years, income is up by 32 percent in FRED, and by 27 percent in the Maddison Project.

These are the numbers of the first slide, and now we know the code that made them. The first three agree to two decimals, and not exactly.

The gap is in percentage points, not percent: 1.28 − 1.11 = 0.17 points. Over 22 years, a small gap adds up: with 2000 = 100, FRED has 132.3 in 2022, the Penn World Table 128.8, and the Maddison Project 127.5.

## The five sources tell the same story with different numbers

[Data: BEA through [FRED](https://fred.stlouisfed.org/series/A939RX0Q048SBEA) (`A939RX0Q048SBEA`); World Bank [WDI](https://data.worldbank.org/indicator/NY.GDP.PCAP.KD) (`NY.GDP.PCAP.KD`); IMF [WEO](https://www.imf.org/en/Publications/WEO/weo-database) (`NGDPRPC`); [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`rgdpna`, `pop`); [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023) (`gdppc`). Related to Chapters 2 and 3 of Jones (2024).]

Ask students where the lines part: at once, slowly, or after one event? Do not name the years in which the gap grows most, because question 7 asks about this. In the year 2009 all five fall, so the story is the same in every source.

How to read it: each source's U.S. real GDP per person as an index, 2000 = 100, 2000–2022. Hover to compare the five values in one year.

Do live: point at 2009, the Great Recession, which is in every source. FRED, the World Bank, and the IMF lie on top of each other.

## Three reasons why sources differ: vintages, population, and prices

- **Vintages.** Each source copied the official numbers on another day, and the BEA revises GDP every year. The two research datasets change only every few years.
- **Population.** GDP per person divides by the population, and the sources use different estimates.
- **Prices.** A new base year changes the level, but not the growth. The Maddison Project also has its own international prices: they can change growth a little.

[Two of them we saw: China in two editions, and Zimbabwe with two populations.]

The three reasons of B.10, which are the three ideas of Act I in action: vintages (Idea 3), units and prices (Idea 2), and the exact series behind a name (Idea 1).

FRED has a new number of the BEA within days. The estimates of the population come from the Census Bureau, the United Nations, or the source itself. For Zimbabwe in 2022, the Maddison Project has 15.2 million people, and the Penn World Table has 16.1 million.

Go back to the five steps if a student asks about the base year: the dollars cancel, so a base year alone cannot explain the gap. The series of the Penn World Table here uses the prices of the United States, so for it the first two reasons matter most.

## Another first year

[Notebook question 7 · 4 minutes]

[From 2000 to 2022, growth is 1.28 percent a year in FRED, and 1.11 percent in the Maddison Project: a gap of 0.17 points.]

1. **Predict.** You start in 2010, and not in 2000. Is the gap smaller, the same, or larger?
2. **Test.** Run the cell. Then change the line first = 2000 to **first = 2010**.
3. **Explain.** The date of the copy, the population, or the prices: which reason fits what you see?

[**Finished early?** Now take first = 2000 and **last = 2010**. What is the gap in these ten years?]

The numbers are real GDP per person in the United States, from the table of the appendix. The line growth is the formula of the slide with the five steps. The two ** mean to the power of. The exponent changes by itself when students change the year.

The next slides give the answer. Collect predictions first.

## The gap is larger after 2010: 0.22 points a year, and not 0.17

| Growth, percent a year | FRED | Maddison Project | Gap |
|:---------------------------|:-----------:|:----------------:|:---------:|
| 2000 to 2022 | 1.28 | 1.11 | 0.17 |
| 2010 to 2022 | 1.66 | 1.44 | [0.22] |
| 2000 to 2010 | 0.82 | 0.71 | [0.11] |

- The sources agree more about older years, and less about new ones.
- This fits the first reason: an old copy does not have the newest revisions.
- But the table alone is no proof. Population and prices could play a part too.

Compare with the predictions of the room. Many say smaller, because the period is shorter. But the gap is measured for each year, so a shorter period does not make it smaller.

The Penn World Table shows the same: 0.75 percent a year from 2000 to 2010, and 1.50 percent from 2010 to 2022. FRED has 0.82 and 1.66, so this gap grows from 0.07 to 0.16 points.

To test the first reason, you would compare an old copy of the FRED series with the new one. The class cannot do this today.

## Different sources do not mean one of them is wrong

[The sources disagree, so one of them must be wrong.]

[All five can be right about what they measure. They have different dates, populations, and prices. The mistake is to give a number without its source.]

Students of public policy will meet numbers that disagree in reports and in the press.

The practical rule: pick the source that fits the question (official national accounts for recent U.S. growth; the Penn World Table for cross-country comparisons in PPP; Maddison for the very long run), say which one you used, and check whether the conclusion survives another source.

## Five habits make a number trustworthy

1. **Save** what you download, with the date in the name: `fred.to_csv("us_2026-10-17.csv")`.
2. **Write down** the source, the code, and the date next to every result.
3. **Check** the unit and the latest date before you compute.
4. **Keep keys secret**, in Colab Secrets.
5. **Be polite** to the servers: download once, and use the table again.

These are the habits of Section B.11. The saved copy is your own vintage. Every Sources note in the book (and every source line on these slides) follows the second habit: producer, series code, and the date of the download.

Citing data: name the producer (BLS, World Bank, IMF), the dataset and its edition (Penn World Table 11.0, Maddison Project Database 2023, WEO October 2026), the series code, and the download date. For research datasets, cite the paper too (Feenstra, Inklaar and Timmer 2015; Bolt and van Zanden 2024).

## Save what you download, with the date in the name

[A session of Colab is temporary. Download the file from the icon *Files* in the left bar, or save it in your Google Drive.]

Sources change and revise their numbers, and sometimes they move their files. A saved copy with the date in its name is your own vintage. TODAY comes from the setup cell. With index=False, the file has no row numbers.

## Read the documentation before you trust a series

| Source | Where to read |
|:------------------------|:------------------------------------------------------------------------|
| **FRED** | the notes below each chart: unit, frequency, seasonal adjustment, first producer |
| **World Bank** | the page of each indicator: definition, source, limits |
| **Penn World Table** | the user guide, in the list of files |
| **Maddison Project** | the sheets `Notes` and `Sources` of the Excel file |
| **Eurostat, ECB, OECD** | the page of each dataset: the meaning of every code |

[A few minutes of reading can save an afternoon of wrong results.]

Ask: where can you find out if the real GDP of FRED (GDPC1) is the production of one quarter, or of a whole year at the speed of this quarter? In the notes on its page: it is an annual rate.

## Cite a dataset as carefully as a paper

- **Who** made it: the agency or the authors.
- **What**: the dataset and its edition, such as Penn World Table 11.0.
- **Which series**: the code, such as `UNRATE`.
- **Where** and **when**: the link or the DOI, and the date of the download.

U.S. Bureau of Labor Statistics, Unemployment Rate [`UNRATE`], retrieved from FRED, Federal Reserve Bank of St. Louis, fred.stlouisfed.org/series/UNRATE, 17 October 2026.

The example follows the citation format that FRED itself suggests on every series page: producer, title, code, "retrieved from FRED", the address and the date.

For research datasets, cite the paper as well: Feenstra, Inklaar and Timmer (2015) for the Penn World Table; Bolt and van Zanden (2024) for the Maddison Project. The source lines on every chart of this deck follow the same pattern.

## When a download fails, use a copy

- `try` runs the first block. If it stops with an error, `except` runs the second one.
- Wait a minute first, and run the cell again. Servers are sometimes busy.

In our run FRED answered, so only the first block ran. To see the second one, break the code on purpose: write read_fred("UNRATEX").

## What went wrong here?

[Read the message. What is wrong, and how do you repair it?]

[404 means that this address does not exist. The code is `UNRATE`, without the S. Copy a code from the website, and do not type it.]

Let one student read the message aloud. The last line of an error in Python usually names the problem. The next slide has the other common errors.

## Common errors: read the last line of the message first

| Error message | What it usually means | What to do |
|:------------------------------------------|:---------------------------------------|:----------------------------------------|
| `ModuleNotFoundError` | the library is not installed in this session | run the cell with `%pip install` again |
| `HTTP Error 404: Not Found` | the address or the code is wrong | copy the code from the website |
| `HTTP Error 403: Forbidden` | the server refused the program | add a User-Agent |
| `HTTP Error 429` or `503` | too many requests, or a busy server | wait a minute, and download less often |
| `KeyError: 'value'` | no column has this name | print `table.columns` |
| an empty table | no data for these codes | check each code, or use fewer filters |
| `ValueError` in `pd.read_excel` | the sheet has another name | open the file, and check its sheets |
| an error about a key | no key, or the notebook cannot see it | switch on *Notebook access* in Secrets |

A new session of Colab forgets every library, so ModuleNotFoundError is the most common first error. An empty table is the silent one: no message, and no data.

## Cheat sheet: one call per source

| Source | Library (way) | The call that downloads |
|--------------------|--------------------------|--------------------------------------------------------------------|
| FRED | pandas (4) | `pd.read_csv("https://fred.stlouisfed.org/graph/fredgraph.csv?id=UNRATE")` |
| FRED | `pandas-datareader` (1) | `web.DataReader(["GDPC1", "PCECC96"], "fred", start="2000-01-01")` |
| FRED | `fredapi` (1, key) | `Fred(api_key=KEY).get_series("GDPC1")` |
| World Bank | `wbgapi` (1) | `wb.data.DataFrame("NY.GDP.PCAP.KD", ["USA", "CHN"], time=range(1960, 2030))` |
| IMF | `imfp` (1) | `imfp.imf_get("WEO", {"COUNTRY": ["USA"], "INDICATOR": "NGDP_RPCH"})` |
| ECB | `sdmx1` (2) | `sdmx.Client("ECB").data("EXR", key=)` |
| Eurostat | `eurostat` (1) | `eurostat.get_data_df("une_rt_a", filter_pars=)` |
| OECD, IMF, BIS… | `dbnomics` (3) | `fetch_series("IMF/WEO:latest/USA.NGDP_RPCH.pcent_change")` |
| Penn World Table | pandas (4) | `pd.read_stata("https://dataverse.nl/api/access/datafile/554030")` |
| Maddison | pandas (4) | `pd.read_excel(".../datafile/421302", sheet_name="Full data")` |
| Our World in Data | pandas (4) | `pd.read_csv(chart_address + ".csv", storage_options={"User-Agent": ...})` |

A slide to photograph or print. Every call is from the appendix. The line of fredapi is shorter here: the key comes from Colab Secrets, and nobody types it.

The search functions are the other half of each library: wb.series.info and wb.economy.info, imfp.imf_get_codelists, sdmx.list_sources, eurostat.get_pars and get_dic, fredapi's search.

## Eight exercises for home, one for each tool

| Section | Your turn |
|:----------------------|:----------------------------------------------------------------------------------------------------|
| B.3 FRED | Download the 10-year bond rate (`DGS10`) and the federal funds rate (`FEDFUNDS`). Which one is daily? |
| B.4 World Bank | Find the code of the unemployment rate. Compare Spain, Germany, and South Africa since 2000. |
| B.5 IMF | Draw unemployment (`LUR`) for five countries. Who is highest in the last year of the forecasts? |
| B.6 SDMX | Change the key of the ECB, and draw the yen or the pound against the euro. |
| B.7 Eurostat | Draw the unemployment of young people, from 15 to 24. Who is at the top? |
| B.8 DBnomics | How old is the copy of the policy rate of the United States, `"BIS/WS_CBPOL/M.US"`? |
| B.9 Files | Draw the index of human capital (`hc`) for South Korea, India, and the United States. |
| B.10 Five sources | Repeat the comparison for the period from 2010 to the last common year. |

[They use live downloads, so open the notebook of Appendix B in Colab.]

These are the "Your turn" boxes of the appendix. Each one has a hint there. Question 7 of the class has already answered the last one with a small table: at home, students do it with the live data.

Hints. B.3: look at the dates, working days or the first day of each month. B.4: the search gives many indicators, and the estimate of the International Labour Organization is SL.UEM.TOTL.ZS. B.5: some countries have no unemployment data there. B.6: change CURRENCY, and the unit of the axis too. B.7: change the filter for the age to Y15-24. B.8: compare the last date with the date of today. B.9: the table is already in memory.

## Two minutes about one country

[Notebook question 8 · to present after class · 4 minutes]

[How fast did income per person grow in one country since 2000? Ask two sources, and tell the class which number you would put in a report.]

1. **Choose.** Take one country, and write what you expect: do the two sources agree, and by how much can they differ?
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** Keep one graph and two numbers. Write the source, the unit, and the years next to each number, and say which one you choose and why.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. It works for 161 countries. The class has already seen the United States. In this library, its numbers come from FRED and not from the Maddison Project, so ask for another country. The two sources agree for Bolivia and Japan, and they are far apart for China and Ireland.

This question has no answer in the slides. Every student brings a different one.

## Back to the United States: 1.28 or 1.11 percent?

| We ask | FRED | Maddison Project |
|:-----------------------------|:----------------------------|:----------------------------------|
| Which growth, 2000 to 2022? | [1.28%] a year | [1.11%] a year |
| Which unit? | dollars of 2017 | dollars of 2011 |
| Which vintage? | October 2026 | the edition of 2023 |
| Good for what? | recent years, one country | many countries, two thousand years |

[For this question, report 1.28 percent, with its source, code, and date.]

[We still do not know how much of the gap comes from each reason: vintage, population, or prices.]

Return to the first slide, and to the websites on the board. Ask one student to explain the gap in three sentences: one about units, one about vintages, and one about the population.

A model sentence for a report: real GDP per person in the United States grew by 1.28 percent a year from 2000 to 2022 (U.S. Bureau of Economic Analysis, through FRED, series A939RX0Q048SBEA, average of the quarters, downloaded on 17 October 2026).

The rule: take the source that fits the question. Official numbers for recent growth in one country, the Penn World Table to compare countries, and the Maddison Project for the very long run. Then check if your conclusion holds with another source.

## What to remember from this appendix

- **Four ways in:** a library, a standard, a collection, or a file at an address.
- **A code is exact.** A name can match four countries.
- **Python knows no units.** Check the unit, the frequency, and the latest date.
- **Sources differ** because of vintages, population, and prices: 1.28% or 1.11% a year.
- **Record** where and when you got every number.

Let students say one point each before it appears. Ask for the question of the class that belongs to it: units are question 1, frequency is question 2, and codes are question 3.

Every chapter of the book reads prepared copies of these data from its GitHub repository. With this appendix, students can go back to the original sources, update them, and extend any chapter to other countries and years.

##

Walk along the six branches, half a minute each: the map and the three ideas; the three routes of FRED; the agency libraries; one standard and one door; files on the web; one number from many sources.

## Every number has a source, a code, a unit, and a date: record all four, and Python can fetch it again in seconds

[Next: Appendix C. Math Review for Macroeconomics]

The thesis of the appendix. The code is the easy part; the habits make the result trustworthy and reproducible.

## Sources: data shown

- **U.S. unemployment and inflation.** U.S. Bureau of Labor Statistics through [FRED](https://fred.stlouisfed.org/): [`UNRATE`](https://fred.stlouisfed.org/series/UNRATE), [`CPIAUCSL`](https://fred.stlouisfed.org/series/CPIAUCSL); real GDP and consumption [`GDPC1`](https://fred.stlouisfed.org/series/GDPC1), [`PCECC96`](https://fred.stlouisfed.org/series/PCECC96) (BEA).
- **GDP per person and life expectancy.** World Bank, [World Development Indicators](https://databank.worldbank.org/source/world-development-indicators): [`NY.GDP.PCAP.KD`](https://data.worldbank.org/indicator/NY.GDP.PCAP.KD), [`NY.GDP.PCAP.PP.KD`](https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.KD), [`SP.DYN.LE00.IN`](https://data.worldbank.org/indicator/SP.DYN.LE00.IN); [income classification](https://datahelpdesk.worldbank.org/knowledgebase/articles/906519); via `wbgapi`.
- **Real GDP growth and forecasts.** IMF, [World Economic Outlook database](https://www.imf.org/en/Publications/WEO/weo-database), `NGDP_RPCH`, `NGDPRPC` (October 2026 edition), from the [IMF data portal](https://data.imf.org/) via `imfp`; the same series via [DBnomics](https://db.nomics.world/).
- **Dollars per euro.** European Central Bank, [ECB Data Portal](https://data.ecb.europa.eu/data/datasets/EXR), `EXR.M.USD.EUR.SP00.A`, via `sdmx1`.
- **Unemployment in Europe.** Eurostat, [table `une_rt_a`](https://ec.europa.eu/eurostat/databrowser/view/une_rt_a/default/table), via `eurostat` and `sdmx1`.
- **Unemployment in five rich economies.** OECD, Key Economic Indicators `DSD_KEI@DF_KEI`, measure `UNEMP`, through [DBnomics](https://db.nomics.world/OECD/DSD_KEI@DF_KEI).
- **Productivity.** Feenstra, R. C., R. Inklaar and M. P. Timmer (2015), "The Next Generation of the Penn World Table", *American Economic Review* 105(10); [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/), [doi:10.34894/FABVLR](https://doi.org/10.34894/FABVLR).
- **Long-run GDP per person.** Bolt, J. and J. L. van Zanden (2024), [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023), [doi:10.34894/INZBF2](https://doi.org/10.34894/INZBF2).
- **Forecasts of 2009.** U.S. Congressional Budget Office, letter of February 11, 2009; `UNRATE` through FRED. **Income in China:** Penn World Table 10.0 ([doi:10.15141/S5Q94M](https://doi.org/10.15141/S5Q94M)) and 11.0.
- **Extreme poverty.** World Bank, [Poverty and Inequality Platform](https://pip.worldbank.org/), as processed by [Our World in Data](https://ourworldindata.org/grapher/share-of-population-in-extreme-poverty).
- **Five sources compared.** [`A939RX0Q048SBEA`](https://fred.stlouisfed.org/series/A939RX0Q048SBEA) (BEA via FRED), `NY.GDP.PCAP.KD`, `NGDPRPC`, PWT 11.0 `rgdpna`/`pop`, Maddison 2023 `gdppc`. All data downloaded on 17 October 2026.

## Sources: tools and texts

- **Libraries.** [`pandas`](https://pandas.pydata.org/), [`plotly`](https://plotly.com/python/), [`pandas-datareader`](https://pandas-datareader.readthedocs.io/), [`fredapi`](https://github.com/mortada/fredapi), [`wbgapi`](https://pypi.org/project/wbgapi/), [`imfp`](https://promptlytechnologies.com/imfp/), [`sdmx1`](https://sdmx1.readthedocs.io/), [`eurostat`](https://pypi.org/project/eurostat/), [`dbnomics`](https://git.nomics.world/dbnomics/dbnomics-python-client), [`requests`](https://requests.readthedocs.io/).
- **Data archives and standards.** [DataverseNL](https://dataverse.nl/) (Penn World Table and Maddison files); [SDMX](https://sdmx.org/) (Statistical Data and Metadata eXchange).
- **Data websites.** [FRED](https://fred.stlouisfed.org/); World Bank [data catalog](https://datacatalog.worldbank.org/); [IMF data portal](https://data.imf.org/); Eurostat [data browser](https://ec.europa.eu/eurostat/databrowser/); [DBnomics](https://db.nomics.world/); [Groningen Growth and Development Centre](https://www.rug.nl/ggdc/); Our World in Data, [how to download data](https://docs.owid.io/projects/etl/api/).
- **Further reading.** QuantEcon, [Python Programming for Economics and Finance](https://python-programming.quantecon.org/).
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton. The data topics are those of Chapters 2–4, 7–9, 12 and 20.
- **Book appendix, with the code and every figure.** [Intermediate Macroeconomics: An Interactive Python Approach, Appendix B](https://quarcs-lab.github.io/macro102-site/notebooks/appB-accessing-macroeconomic-data-with-python.html).

## Three questions that the book answers

1. How different is unemployment in Spain, Germany, and South Africa? (Section B.4, Your turn)
2. In which countries of Europe is unemployment of young people highest? (Section B.7, Your turn)
3. Did South Korea or India build more human capital since 1950? (Section B.9, Your turn)

[Read and run Appendix B online](https://quarcs-lab.github.io/macro102-site/notebooks/appB-accessing-macroeconomic-data-with-python.html). Each exercise has a hint.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions. All three need a live download, so they are also a test of the tools of this class.
