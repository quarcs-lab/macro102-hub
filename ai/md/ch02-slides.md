# Lecture slides: 2. Measuring the Macroeconomy

The deck: https://quarcs-lab.github.io/macro102-site/slides/ch02/

## From 1995 to 2022, U.S. GDP more than tripled, yet output did not even double

[3.4× and 1.9×]
[The GDP of the United States in current dollars, and its output at fixed prices, from 1995 to 2022]

[Both numbers are called GDP. Which one tells us how much more the economy produces, and where did the rest go?]

Ask the room first: if a country has 3.4 times as many dollars of GDP as in 1995, do its people have 3.4 times as many goods? Collect two or three answers and leave them on the board. The class comes back to these two numbers before the end.

Then give the numbers. Nominal GDP was 7.6 trillion dollars in 1995 and 26.1 trillion in 2022 (the book chapter's national-accounts file): a factor of 3.41. Real GDP, in chained 2017 dollars, grew by a factor of 1.93. Ask: where did the rest go? Let students answer "prices" and then ask how anyone separates prices from quantities when an economy produces millions of different goods. Act II has the tool, and the slide before the takeaways has the answer.

A bit of history to set the stage: in the early 1930s, policymakers had no broad measure of total economic activity, so nobody knew how deep the Depression was. The national accounts, built by Simon Kuznets and colleagues at the U.S. Commerce Department, were the answer. Every chart in this course rests on them.

For the policy students: GDP growth targets, deficit-to-GDP ratios, debt limits and inflation targets are all defined with these measuring sticks.

## Today: three questions

- **The facts.** Who buys U.S. output, who earns the income, and how fast have prices risen?
- **The framework.** How can one total be counted three ways, and how do we split its growth into prices and quantities?
- **Uses and limits.** How do we compare countries, and what does GDP leave out?

These are the three acts and the three branches of the mind map on the title slide. Act I shows five live charts from the national accounts (three of them in the class version). Act II derives the accounting identities behind them. Act III puts the tools to work: comparing countries, counting global poverty, the "beyond GDP" debate and the debate over labor's falling share.

This chapter has no model of behavior. It builds the measuring sticks that every later model is tested against.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch02/ch02-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/ch02-measuring-the-macroeconomy.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch02/ch02-class-notebook.ipynb", "sections": {"buyers": ["Who buys GDP", "fig.-1-composition-of-u.s.-gdp"], "world": ["The same accounts for other countries", "the-same-accounts-for-other-countries"], "mix": ["Expenditure shares since 1970", "fig.-2-expenditure-shares-of-u.s.-gdp"], "labor": ["The labor share", "fig.-3-labors-share-of-gdp"], "income": ["The income approach", "key-numbers-table-2.2-the-income-approach"], "level": ["The level of prices", "fig.-4-the-level-of-the-gdp-deflator"], "inflation": ["The inflation rate", "fig.-5-the-annual-inflation-rate-using-the-gdp-deflator"], "three": ["Production, expenditure and income", "production-expenditure-and-income"], "real": ["Real GDP", "real-gdp-quantity-indexes-and-chain-weighting"], "split": ["Price indexes and inflation", "price-indexes-and-inflation"], "countries": ["Exchange rates and purchasing power", "comparing-countries-exchange-rates-and-purchasing-power-parity"], "problems": ["Practice problems", "conceptual-problems"], "end": ["Concluding remarks", "concluding-remarks"]}};

# The facts

[Act I]

## GDP has four kinds of buyers

**GDP** is the market value of all final goods and services that a country produces in a year.

| | Buyers | Examples |
|:-------------------------|:------------------------------------|:-----------------------------------|
| **Consumption** $C$ | households | food, rent, haircuts |
| **Investment** $I$ | firms, and buyers of new houses | machines, buildings, software |
| **Government** $G$ | the state | teachers, roads |
| **Net exports** $NX$ | foreigners, minus our imports | boats sold abroad |

[Each final good has one buyer, so the four parts add up to GDP.]

A final good goes to its last user. An input that is used up on the way, such as the flour in the bread, is not a final good. Act II shows why.

Investment is business structures, equipment, software and R&D, new housing, and inventories (goods made and not sold yet). Government purchases are goods and services that the government buys. Pensions and other transfers are not in it, because nothing is bought with them yet. Net exports are exports minus imports.

Ask the room to write down a share for each of the four parts in their own country. The first question of the notebook asks about China.

## What households buy in China

[Notebook question 1 · 4 minutes]

[In the United States, households buy about two thirds of GDP. Firms, the government, and foreigners buy the rest.]

1. **Predict.** How much of the GDP of China do households buy: 40, 55, or 70 percent? Who is the next largest buyer?
2. **Test.** Run the cell. Look at the newest year.
3. **Explain.** Which buyer is much larger in China than in the United States? What does the country give up today, and what can it get later?

[**Finished early?** Choose **Japan** in the list *Find a country*. Is it closer to China, or to the United States?]

Collect the three guesses by show of hands before students run the cell. The graph has the definitions of the World Bank: the investment of the government counts as investment, and not as government purchases. The figures of the United States on the slides use the other definition.

The next slides give the answer. Collect predictions first.

## Consumption is about two-thirds of U.S. GDP; war and depression break the pattern

[Data: BEA national accounts (NIPA Table 1.1.5) via FRED ([`GDPA`](https://fred.stlouisfed.org/series/GDPA), [`PCECA`](https://fred.stlouisfed.org/series/PCECA), [`GPDIA`](https://fred.stlouisfed.org/series/GPDIA), [`GCEA`](https://fred.stlouisfed.org/series/GCEA), [`A019RC1A027NBEA`](https://fred.stlouisfed.org/series/A019RC1A027NBEA)); other countries: [World Bank WDI](https://data.worldbank.org/indicator/NE.CON.PRVT.ZS). Chart inspired by Fig. 2.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the four shares of GDP, stacked, for every year since 1929. Net exports sit at the bottom; when they are negative (every year since 1976), the consumption band starts below zero, so the top of the stack is still 100 percent. Hover to read a value; click a component in the legend to hide it. The buttons switch the chart style and the menu picks another country (World Bank data for the G20 and OECD members).

Do live:

1. Point at the long, flat stretch after 1950: the shares hardly move.
2. Point at World War II (government purchases take almost half of GDP) and at 1932 (investment almost vanishes).
3. Choose China, the answer to question 1: in 2024 consumption is only 40 percent of GDP and investment also 40 percent. Choose Ireland: net exports are 40 percent of GDP in 2025, because multinational firms book large exports there.

## In China, households buy 40 percent of GDP, and investment is just as large

| Percent of GDP, 2024 | China | United States |
|:----------------------------------|:---:|:---:|
| Households | [40] | 68 |
| Investment | [40] | 22 |
| Government | 17 | 14 |
| Net exports | 3 | −3 |

[China uses more of its output for machines and buildings. It has less to consume today, and more capital tomorrow.]

Compare with the guesses of the room. The numbers are the ones of the notebook: World Bank, World Development Indicators, 2024. China: 40.0, 40.5, 16.7, and 2.9 percent. United States: 67.9, 21.5, 13.6, and −3.1 percent.

The World Bank counts public investment, such as a new road, as investment. The BEA, the source of the figure before, counts it as government purchases. So investment in the United States is 18.1 percent in the BEA data and 21.5 percent here. A slide for home in Act III has the comparison.

In 2010 households in China bought only about 35 percent of GDP, so the share has started to rise.

The extra line of the task: households in Japan buy 53 percent of GDP. That is 13 points from China and 15 from the United States, so Japan is in the middle, a little closer to China.

Is more investment always better? Chapter 5 answers this question: more capital raises output, but each new machine adds less than the one before.

## The shares barely move, except in a war or a depression

- **Average, 1950 to 2025:** consumption [64%], government 20%, investment 17%, net exports −1.5%.
- **World War II:** the government bought [48%] of GDP in 1944.
- **Great Depression:** investment fell to [3%] of GDP in 1932.
- **Trade:** a deficit in every year since 1976. The deepest was 5.7% of GDP, in 2006.

[Households buy most of GDP. Investment is a small part, and it swings the most.]

Go back to the figure in words: these are the numbers of the United States. In 1932 the consumption share rose to 82 percent.

The averages are the book chapter's key numbers for Fig. 1 (63.6, 20.5, 17.4 and −1.5 percent, 1950–2025). The last trade surplus was in 1975.

Why the consumption share rises in a depression: consumption falls less than GDP, because households smooth their spending, while firms stop investing almost completely. This is a first look at why investment is the most cyclical part of GDP, a theme of the short-run chapters.

Table 2.1 of the textbook breaks down U.S. GDP in 2022: 26.1 trillion dollars in today's data, about 2 percent more than the textbook reports, because the BEA's 2023 comprehensive revision raised the level of GDP. The shares barely changed: consumption 67.8 percent of GDP in 2022.

## Who buys more of U.S. GDP now than in 1970?

[Since 1970, which shares of U.S. GDP rose, and which ones fell? By how many points?]

Let the students recall the previous chart: consumption's band got wider in recent decades. Ask: if consumption's share rose, which other shares had to fall?

## Since 1970 consumption gained 7 points; government and net exports lost almost 10

[Data: BEA national accounts (NIPA Table 1.1.5) via FRED ([`GDPA`](https://fred.stlouisfed.org/series/GDPA), [`PCECA`](https://fred.stlouisfed.org/series/PCECA), [`GPDIA`](https://fred.stlouisfed.org/series/GPDIA), [`GCEA`](https://fred.stlouisfed.org/series/GCEA), [`A019RC1A027NBEA`](https://fred.stlouisfed.org/series/A019RC1A027NBEA)). Chart inspired by Fig. 2.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: each line is the change of one share since a base year, in percentage points; the slider picks the base year, and the title reports the four changes up to 2025.

Do live:

1. Start at 1970: consumption +7.4, investment +2.2, government −6.2, net exports −3.4.
2. Move to 2000: consumption gained only 1.6 points since then, so the big shift happened before 2000.
3. Move to 2010: investment rises and government falls by 3.6 points each, because 2010 came right after the Great Recession, when investment was low (13.3 percent of GDP in 2009).

Other countries (the textbook's version of this chart, with levels): China's consumption share fell from 53 percent in 1970 to 35 percent in 2010 as investment boomed, and was back at 40 percent by 2024; Japan's rose from 45 to 53 percent.

## The changes in the four shares always add up to zero

| Share of GDP (%) | 1970 | 2025 | Change (points) |
|---|:---:|:---:|:---:|
| Consumption | 60.3 | 67.6 | [+7.4] |
| Investment | 15.8 | 18.0 | +2.2 |
| Government purchases | 23.5 | 17.4 | [−6.2] |
| Net exports | 0.4 | −3.0 | [−3.4] |

$$1 = \frac{C}{Y} + \frac{I}{Y} + \frac{G}{Y} + \frac{NX}{Y} \quad\Longrightarrow\quad \Delta\frac{C}{Y} + \Delta\frac{I}{Y} + \Delta\frac{G}{Y} + \Delta\frac{NX}{Y} = 0$$

[A rising share of one kind of spending must be paid for by falling shares of the others.]

The changes in the table add up to zero (up to rounding: +7.4 + 2.2 − 6.2 − 3.4 = 0.0). That is not a fact about the U.S. economy but a consequence of the definitions: the four shares add up to one in every year, so their changes add up to zero.

Use it as a data check: if your four changes do not add up to zero, you made a mistake or mixed two sources.

For policy discussion: the rise in the consumption share was matched mostly by a lower government share and a trade deficit. Ask whether a rising consumption share is good or bad news. (It depends: more consumption now, but less saving for future investment unless foreigners lend to finance it; the trade deficit is the other side of that borrowing, a theme of the open-economy chapters.)

## GDP is also income, and a part of it goes to workers

- Each dollar of output is paid to someone.
- The **labor share** is the part that pays for work: wages, benefits, and the work of the self-employed.
- Most of the rest pays for capital: profits, rents, and interest.

[An old rule of economics says that workers earn two thirds. Is it true everywhere, and at all times?]

Ask who believes the rule, by show of hands. Do not give the answer. The next question of the notebook compares two countries.

The mind map of the title slide shows that the share of the United States fell. So the open part of the question is South Korea.

## Workers in two countries

[Notebook question 2 · 4 minutes]

[In 1970, workers in the United States earned about 65 percent of GDP. In South Korea they earned about 42 percent.]

1. **Predict.** Since then, what happened to this gap of 23 points: did it grow, stay the same, or almost close? Draw the two lines.
2. **Test.** Run the cell. Compare the first year with the last one.
3. **Explain.** Did one line move, or both? What can change the part of GDP that goes to workers?

[**Finished early?** Write **"Germany"** in place of "South Korea". Which of the two countries does its line look like?]

The numbers for the United States are a few points lower than in the next figure, because the Penn World Table counts the self-employed in another way. The data for South Korea end in 2022, and the data for Germany begin in 1980. A common wrong answer is that the share must be the same in all countries, because a textbook rule says two thirds.

The next slides give the answer. Collect predictions first.

## The labor share of the United States has drifted down since 1970

[Data: BEA national accounts (NIPA Table 1.10) via FRED ([`A033RC1A027NBEA`](https://fred.stlouisfed.org/series/A033RC1A027NBEA), [`GDIA`](https://fred.stlouisfed.org/series/GDIA), [`W254RC1A027NBEA`](https://fred.stlouisfed.org/series/W254RC1A027NBEA), [`A041RC1A027NBEA`](https://fred.stlouisfed.org/series/A041RC1A027NBEA)); other countries: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`labsh`). Chart inspired by Fig. 2.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the U.S. labor share for every year since 1929, with the textbook's definition: compensation divided by income net of taxes on production and of proprietors' income. The dashed line is a straight trend; the slider picks the year where it starts, and the title reports its slope in percentage points per decade. The menu adds countries from the Penn World Table, which treats self-employment income somewhat differently (its U.S. share is about 0.03 lower).

Do live:

1. Start the trend in 1970: −1.3 points per decade.
2. Move the start to 1990 and then 2000: the decline looks steeper.
3. Add the G7: Germany fell too, from 0.69 in 1980 to 0.64 in 2023 (the line before 1980 is flat because the table repeats the first estimate), but Japan rose from 0.51 to 0.59. South Korea rose from 0.42 to 0.55.

## Two thirds is a rough rule, not a law of nature

- **United States:** from [65%] of GDP in 1970 to 57% in 2023.
- **South Korea:** from [42%] to 55% in 2022. The gap of 23 points shrank to 3.
- **Oil countries, 2014:** 18% in Qatar and 25% in Kuwait, where most income is oil revenue.

[Both lines moved. The labor share changes slowly, but it is not a constant of nature.]

Compare with the drawings of the room. The numbers of the slide are the ones of the notebook, from the Penn World Table: the United States went from 64.9 to 56.8 percent (57.6 in 2022), and South Korea from 42.2 to 54.6 percent. Germany, the extra line, fell from 69.1 percent in 1980 to 63.7 percent in 2023, so it looks like the United States.

The figure on the slide before has the data of the BEA, which are a few points higher: the average from 1950 to 2025 is 0.65, the peak is 0.69 in 1970, the value of 2025 is 0.586, and the trend since 1970 is −1.3 points for ten years. In these data, the averages: 0.668 in 1950–1969 and 0.609 in 2010–2025. The 0.586 for 2025 is the lowest in the series. Our values for the textbook's last years are slightly lower than the book's because of the BEA's 2023 revision.

Why care? If productivity grows but the labor share falls, wages grow more slowly than output per worker. We return to the policy debate in Act III.

Data lesson: the Penn World Table reports Venezuela at exactly 0.0844 in every year from 2019 to 2023, a value carried forward, not measured. Look at the extremes before you trust a cross-country file.

## The labor share is more than wages

[The labor share is just wages and salaries divided by GDP.]

[It also counts benefits, and the work of the self-employed. In 2022, wages were 43% of U.S. GDP, and the labor share was [60%].]

$$\text{labor share} = \frac{\text{compensation}}{\text{GDI} - \text{taxes on production} - \text{income of proprietors}}$$

[Compensation: wages and benefits. GDI: all income. Proprietors: people who work in their own firm.]

Numbers from the book chapter's Table 2.2 for 2022: wages and salaries 42.8 percent of GDP, benefits 8.9 percent, compensation 51.6 percent, and the labor share of Fig. 3 0.598.

Why the formula works: proprietors' income pays the self-employed both for their work and for their equipment. If we assume labor gets the same fraction θ of it as of all other income, then labor's share of income net of taxes is exactly θ, which is the formula on the slide. Leaving proprietors out of both the top and the bottom gives the same answer as splitting their income.

The simple ratio compensation/GDP is lower because its denominator still holds the taxes and all of proprietors' income. The book chapter's toy example: 0.643 with the formula, 0.540 with the simple ratio.

## The price level measures the prices of everything that a country produces

- The **GDP deflator** is the price level of GDP: food, haircuts, machines, and schools.
- It is an index: we choose one year and call it 100.
- **Inflation** is its growth rate, in percent a year.

[An index of 120 means that prices are 20 percent higher than in the year with 100.]

The deflator is nominal GDP divided by real GDP. Act II explains these two words. In the figure of the book, the base year is 2012. In the notebook it is the first year of the graph.

Ask for guesses before the task: how many times higher is the price level of the United States today than in 1947? Twice? Five times? Twenty times? The live figure after the task has the answer.

## Thirty-five years of prices in Japan

[Notebook question 3 · 4 minutes]

[The price level of the United States was 100 in 1990, and 217 in 2025. The price level of Japan was 100 in 1990 too.]

1. **Predict.** Where was Japan in 2025: at 60, 106, or 160? Was it ever below 100?
2. **Test.** Run the cell. Find the lowest point of Japan.
3. **Explain.** If prices fall year after year, who gains and who loses: a family with savings, or a family with a loan?

[**Finished early?** Write **"Turkey"** as a third name in the list. What happens to the other two lines, and why?]

Ask who has lived in Japan, and what they remember about prices. The surprise is how long prices fell. With Turkey in the graph, the other two lines look flat. This prepares the slide on the ratio scale.

The next slides give the answer. Collect predictions first.

## The U.S. price level is about 12 times its 1947 level

[Data: [BEA GDP implicit price deflator (`GDPDEF`)](https://fred.stlouisfed.org/series/GDPDEF), 2012 = 100, and [NBER recession dates](https://www.nber.org/research/business-cycle-dating), via FRED; other countries: [World Bank WDI (`NY.GDP.DEFL.ZS`)](https://data.worldbank.org/indicator/NY.GDP.DEFL.ZS). Chart inspired by Fig. 2.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the quarterly U.S. GDP deflator since 1947 (2012 = 100); shaded bands are NBER recessions. The buttons switch between a linear and a ratio scale; the menu adds groups of countries (yearly World Bank data, rebased to 2012 = 100).

Do live:

1. On the linear scale, the line looks about as steep in the 2000s as in the 1970s.
2. Switch to the ratio scale: now the 1970s clearly stand out, because on a ratio scale the slope is the percentage rate of change.
3. Add the G7 and point at Japan: its deflator fell from 119 in 1994 to 100 in 2013, two decades of deflation.
4. Add Turkey on the ratio scale: its price level in 2025 was more than 30,000 times its 1990 level.

## In Japan, prices fell for almost two decades

- In 2025 the index was at [106]. In the United States it was at 217.
- It was below 100 from 2002 to 2023. The lowest point was [88], in 2013.
- A fall of the price level is called **deflation**.

[Savings buy more when prices fall. But a loan stays the same in yen, while prices and wages fall: debts become heavier.]

Compare with the guesses of the room. The numbers come from the notebook (World Bank, GDP deflator, 1990 = 100): Japan 106 in 1994, 88.3 in 2013, 98.9 in 2023, 102 in 2024, and 105.6 in 2025.

The deflator of Japan fell in 18 of the 20 years from 1994 to 2013.

The extra line with Turkey: its index reached more than 3 million in 2025, so on a normal scale the other two lines are flat at the bottom. That is the reason for the next slide.

## On a ratio scale, the slope of the price level is the inflation rate

| United States | 1947–1965 | 1965–1983 | 1983–2019 | 2019–2025 |
|:---|:---:|:---:|:---:|:---:|
| Average inflation per year | 2.1% | [6.0%] | 2.2% | 3.6% |

On a **ratio scale**, equal distances are equal percentage changes. A steeper line is more inflation. The average rate over $T$ years:

$$\bar{g} = \left(\frac{P_T}{P_0}\right)^{1/T} - 1$$

[The price level says how far prices have come. Inflation says how fast.]

Go back to the figure and press the button for the ratio scale. Now the 1970s stand out.

In the class version, this is the last slide of Act I. Say what comes next: we have used numbers from the national accounts, and Act II asks how they are put together.

The average annual growth rate ḡ is the constant rate that turns the first value into the last: P_T = P_0 (1 + ḡ)^T. The four periods are the book chapter's key numbers for Fig. 4.

Why the linear scale misleads: a 5 percent rise adds 5 index points when the index is 100, but 7 points when it is 140. The same percentage change looks bigger later. On a ratio (log) scale, ln P rises by about π each year, so constant inflation is a straight line.

Rebasing an index (2017 = 100 instead of 2012 = 100) moves its level but leaves every growth rate unchanged: the constant cancels in every ratio.

## When did prices rise fastest?

[When was inflation in the United States highest since 1947? Did prices ever fall?]

Inflation is the growth rate of the price level. FRED's standard measure compares each quarter with the same quarter a year earlier: π_t = 100 × (P_t / P_{t−4} − 1). Ask students to name the decade with the highest inflation, and whether they think prices ever fell after World War II.

## Inflation came in two great waves: the 1970s and 2021–22

[Data: [BEA GDP implicit price deflator (`GDPDEF`)](https://fred.stlouisfed.org/series/GDPDEF) and [NBER recession dates](https://www.nber.org/research/business-cycle-dating), via FRED; other countries: [World Bank WDI (`NY.GDP.DEFL.KD.ZG`)](https://data.worldbank.org/indicator/NY.GDP.DEFL.KD.ZG). Chart inspired by Fig. 2.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: quarterly inflation of the GDP deflator, in percent; shaded bands are recessions. The slider switches between the change from a year ago and the one-quarter change at an annual rate; the menu adds countries (yearly data).

Do live:

1. Hover over the peaks of 1975, 1981 and 2022.
2. Move the slider to the quarterly measure: it is much noisier, because one unusual quarter moves it a lot. That is why FRED's default compares with a year ago.
3. Add Japan: its deflator fell in 18 of the 20 years from 1994 to 2013. Add China: prices fell in 2023, 2024 and 2025.

## Four peaks and two troughs, and deflation is not only history

- **Peaks:** 8.6% in 1951, [10.9%] in 1975, 10.2% in 1981, and [7.8%] in 2022.
- **Troughs:** −2.0% in 1949, when prices fell, and 0.1% in 2009.
- **Latest:** 4.0% in the second quarter of 2026.

[High inflation and falling prices are both real risks. The chapters on the short run explain them.]

The peak of 1951 is the Korean War. The peaks and troughs are the key numbers of the book chapter for Fig. 5 (dates show the first month of each quarter). They match the textbook's figure, except that the 2022 peak is a little higher after the data revisions.

Ask the policy students: why would a central bank worry about deflation as much as about high inflation? (Debts become heavier in real terms, and interest rates cannot fall much below zero.) We come back to this in the monetary-policy chapters.

Transition: Act I used five charts built from the national accounts. Act II asks how those accounts are put together.

# The accounting framework

[Act II]

## Value added counts each stage of production exactly once

| Producer | Sells | Revenue | Buys inputs | Value added |
|:------------------|:--------------------------|:---:|:---:|:---:|
| Farm | grain to the mill | \$40 | \$0 | \$40 |
| Mill | flour to the bakery | \$70 | \$40 | \$30 |
| Bakery | bread to households | \$120 | \$70 | \$50 |
| **Total** | | \$230 | | [\$120] |

**Value added** is the revenue of a producer minus the inputs that it buys.

[The sum of value added is the price of the bread. The sum of all revenues (\$230) counts the grain three times.]

In symbols, for producer j: VA_j = R_j − M_j, and the sum of VA_j over all producers is the value of final goods and services. This is equation (1) of the chapter. The producers live in Islandia, the imaginary country of the book.

This is the book chapter's Check 1, a made-up chain of three producers. Value added is revenue R minus purchased intermediate inputs M. When we add value added along the chain, every intermediate sale appears once as a seller's revenue and once as a buyer's cost, so the sum telescopes to the final sale.

This is the production approach to GDP, and it explains why GDP counts only final goods. A final good is bought by its last user; an intermediate good is used up in making another good in the same period. Ask: is a used car sold this year part of GDP? (No, it was counted when it was new; but the dealer's margin is, because it pays for a service produced this year.)

## Production = expenditure = income

### Production
Add the value added of every producer.

### Expenditure
$Y = C + I + G + NX$, and $NX$ is exports minus imports.

### Income
Add wages and benefits, profits, the wear of machines, and taxes on production.

In 2022, income and spending in the United States differed by only [0.03%] of GDP.

[Each dollar of output is bought by someone and paid to someone: three counts, one total.]

The wear of machines and buildings is called depreciation. The income side in 2022: compensation of employees 51.6 percent of GDP, net operating surplus (mostly profits) 25.3 percent, depreciation 16.5 percent, and taxes on production 6.6 percent.

Production = income: value added is paid out as wages and benefits, taxes on production, depreciation (the wear and tear of capital) and the operating surplus. The operating surplus is a residual, so the income split always adds up.

Production = expenditure: final goods are bought by households (C), firms (I), the government (G) and foreigners (X). Goods made but not sold this year count as inventory investment, as if the firm bought its own output. Imports are subtracted because C, I and G include goods made abroad.

In the data, income is measured from other sources (tax records, payroll data) than spending, so the two totals differ by a "statistical discrepancy". The book chapter finds GDI of 26,068 billion and GDP of 26,060 billion dollars in 2022.

"Gross" means depreciation is not subtracted; net domestic product is GDP minus depreciation.

## A boat from Mainland

[Notebook question 4 · 3 minutes]

[Islandia is the imaginary country of the book, and Mainland is its neighbor. The GDP of Islandia is 100. A family there buys a new boat from Mainland for 5.]

1. **Predict.** Does the GDP of Islandia rise to 105, stay at 100, or fall to 95?
2. **Test.** Move the slider **C** from 70 to 75. Then move **NX** from −5 to −10.
3. **Explain.** What does each of the two steps count? Why does this purchase need both?

[**Finished early?** The government of Islandia pays a pension of 5. Which slider moves?]

The two steps are one event. Ask students to say both changes in words before they move the second slider. The text above the graph has its own small question about NX, which students can try at the end.

The next slides give the answer. Collect predictions first.

## The identity tells us which entries move

| Event, worth 5 | $C$ | $I$ | $G$ | $NX$ | GDP |
|:-----------------------------------------------------|:---:|:---:|:---:|:---:|:---:|
| A family buys a boat built at home | $+5$ | 0 | 0 | 0 | $+5$ |
| A family buys a boat from abroad | $+5$ | 0 | 0 | $-5$ | [0] |
| A firm makes boats and keeps them in stock | 0 | $+5$ | 0 | 0 | $+5$ |
| The government hires a teacher | 0 | 0 | $+5$ | 0 | $+5$ |
| The government pays a pension | 0 | 0 | 0 | 0 | [0] |

[Spending counts in GDP only when it pays for new production at home.]

The second row is question 4. After the first step of the task, GDP was 105, because the boat was already in consumption, and nobody had taken it out as an import. The last row is the extra line: no slider moves.

Go row by row and ask the room to fill in each cell before you reveal the slide (or cover it). The tricky rows:

- the imported boat: it enters consumption with a plus sign and net exports with a minus sign, so GDP does not change;
- unsold goods: they count as inventory investment, so production still has a "buyer" in the accounts;
- the pension: a transfer moves income from taxpayers to retirees but buys nothing, so it is not part of G. When the retiree spends the pension, that spending shows up in C.

For policy students: this is why "government spending" in the budget is much larger than "government purchases" in GDP. Most of the federal budget is transfers.

## Imports do not lower GDP

[In $Y = C + I + G + X - IM$, imports have a minus sign. So imports reduce GDP.]

[Imports are already inside $C$, $I$, or $G$ with a plus sign. The minus sign takes them out again. What was made abroad was never a part of our GDP.]

A very common error in the press and in political debate: "imports subtract from GDP growth". In the accounts, imports have no direct effect on GDP at all. They could affect GDP indirectly (if imports replace goods that would otherwise have been made at home), but that is a question about behavior, which needs a model, not an identity.

Check with the table on the previous slide: the imported boat leaves GDP unchanged.

## Real GDP holds prices fixed; the price level links it to nominal GDP

$$\text{nominal GDP}_t = \sum_i p_{i,t}\,q_{i,t} \qquad\quad \text{real GDP}_t = \sum_i p_{i,b}\,q_{i,t}$$
$$\text{nominal GDP}_t = P_t \times \text{real GDP}_t$$

- **Nominal GDP:** the quantity $q$ of each good $i$ times its price $p$, both of year $t$.
- **Real GDP:** the same quantities times the prices of a base year $b$. It changes only when quantities change.

[The price level $P_t$, the GDP deflator, is the ratio of the two.]

Notation: good i has price p_{i,t} and quantity q_{i,t} in year t. Nominal GDP values each year's goods at that year's prices. Real GDP values them at the prices of a base year b, so it is measured in "year-b dollars". The price level, the GDP deflator, is defined as the ratio of the two, so the identity holds by construction. In the base year, real equals nominal and P = 1 (or 100 as an index).

With one good, P is its price and real GDP is its quantity. The difficulty is that a real economy has millions of goods whose relative prices change. Which year's prices should we use? The example with apples and computers, after the task, shows that the answer matters.

## Japan and its GDP in yen

[Notebook question 5 · 4 minutes]

[In yen, the GDP of Japan was almost the same in 1994 and in 2013. The price level fell by 16 percent.]

1. **Predict.** Did Japan produce 16 percent less in 2013 than in 1994, the same, or 18 percent more?
2. **Test.** Run both cells: first prices, then output.
3. **Explain.** Multiply the two last numbers. What do you find? What does a newspaper miss if it reports only GDP in yen?

[**Finished early?** Write **"Italy"** in place of "Japan". Did prices also hide the growth of output there?]

Hint for a quiet room: write nominal GDP = P times real GDP on the board, and put an arrow under each letter. The identity gives the answer before students see any graph.

The next slides give the answer. Collect predictions first.

## Japan produced 18 percent more, and GDP in yen did not show it

| Japan, 1994 = 100 | 1994 | 2013 |
|:--------------------------------------|:---:|:---:|
| Price level | 100 | 84 |
| Real GDP | 100 | [118] |
| Nominal GDP $=$ price level $\times$ real GDP | 100 | [99] |

[Falling prices hid the growth of output. In the United States it was the opposite: rising prices made growth look larger.]

Compare with the guesses of the room. The exact numbers of the notebook: prices 83.6, real GDP 118.3, and 0.836 × 1.183 = 0.989. So GDP in yen was about 1 percent lower. The last row is the product of the first two.

Sources: World Bank for the deflator, Penn World Table 11.0 for real GDP.

The extra line: in Italy prices rose by 57 percent and output by 13 percent, so 1.569 × 1.126 = 1.77. Prices did not hide the growth of output. They made it look much larger.

18 percent in 19 years is still slow: 0.9 percent a year. The point is not that Japan did well, but that a nominal number cannot say how it did.

## Apples and computers: two price bases give two growth rates

| | Price 2026 | Price 2027 | Quantity 2026 | Quantity 2027 |
|:---|:---:|:---:|:---:|:---:|
| Apples | \$2 | \$3 | 500 | 550 |
| Computers | \$1,000 | \$1,000 | 5 | 6 |

Nominal GDP rose from \$6,000 to \$7,650, or by 27.5%. Growth of real GDP:

| at the prices of 2026 | at the prices of 2027 | the average of the two |
|:---:|:---:|:---:|
| [18.3%] (**Laspeyres**) | [17.7%] (**Paasche**) | [18.0%] (**chain-weighted**) |

[Computers became cheaper, compared with apples, and their quantity grew faster. So the choice of prices matters.]

This is the textbook's example economy (Table 2.4), computed in the book chapter's Check 3. Apples grew 10 percent, computers 20 percent. The price of apples rose by half while computers kept their price.

Laspeyres: value both years at 2026 prices: 7,100 / 6,000 − 1 = 18.3 percent. Paasche: value both years at 2027 prices: 7,650 / 6,500 − 1 = 17.7 percent. At 2026 prices computers carry more weight (they were relatively expensive), and computers grew fastest, so the Laspeyres rate is the higher one.

Ask: which number is "right"? Neither: each answers a slightly different question. The statistical agencies take an average and link the years into a chain. The next slide, for home, has the equations.

## Both indexes average the growth rates of the goods, with different weights

$$g^L = \sum_i s_{i,t}\,g_i \qquad\quad \frac{1}{1+g^P} = \sum_i \frac{s_{i,t+1}}{1+g_i} \qquad\quad g^{\text{chain}} = \tfrac{1}{2}\left(g^L + g^P\right)$$

| From year $t$ to $t+1$ … | Laspeyres $g^L$ | Paasche $g^P$ | Price level $P$ |
|--------------------------------------------------|:------------:|:------------:|:------------:|
| every price $\times\lambda$, same quantities | 0 | 0 | $\times\lambda$ |
| every quantity $\times\mu$, same prices | $\mu-1$ | $\mu-1$ | unchanged |
| quantities grow fastest where relative prices fall | [highest] | [lowest] | |

[The two indexes differ only when relative prices change, and the gap grows with the length of the period.]

s_{i,t} is the expenditure share of good i in year t, and g_i its quantity growth rate. Laspeyres growth is a weighted average of the goods' growth rates with the first year's spending shares; Paasche is a weighted harmonic average with the last year's shares. In the apples-and-computers economy, computers' share is 0.833 in 2026 and 0.784 in 2027, which reproduces 18.3 and 17.7 percent.

If all quantities grow at the same rate, both give that rate. If all prices change by the same factor, it cancels. So they disagree only when relative prices move, which over long spans makes a fixed base year go out of date: Laspeyres overstates growth, Paasche understates it.

Chain weighting applies the average to each pair of neighboring years and links the growth rates into a chain of levels ("chained 2017 dollars"). The U.S. switched to chain weighting in the 1990s, when computer prices were falling fast. Agencies use the Fisher index, the geometric mean of the two growth factors; here it gives 18.0124 percent against 18.0128 for the simple average.

One caution for data work: chained components do not add up to chained GDP. Compute shares from nominal values, and real growth from chained values.

## Nominal growth is about inflation plus real growth

$$1 + g_{\text{nominal}} = (1+\pi)(1+g_{\text{real}}) \qquad\Longrightarrow\qquad g_{\text{nominal}} \approx \pi + g_{\text{real}}$$

- **United States, 2022:** GDP in dollars grew by [9.7%]. Prices rose by 7.1%, and output by only [2.4%].
- **Apples and computers:** the quick rule gives $27.5 - 18.0 = 9.5\%$, but prices rose by 8.0%. With large rates, use the exact formula.

[Before you use a growth rate, ask: is it nominal or real?]

Here π is inflation, and each g is a growth rate.

Derivation: write nominal GDP = P × real GDP in two neighboring years and divide. The growth factor of a product is the product of the growth factors. Expanding, g_nominal = π + g_real + π·g_real; the cross term is the product of two small numbers. With 2 percent inflation and 2 percent growth it is only 0.04 points. In the apples-and-computers economy it is about 1.5 points: 8.04 + 18.01 + 1.45 = 27.50 percent.

With natural logs the split is exact: Δln(nominal GDP) = Δln P + Δln(real GDP).

Do not solve the puzzle of the first slide yet, but a fast student can: from 1995 to 2022 the factors are 3.41 for nominal GDP, 1.93 for real GDP, and 1.76 for prices. The slide before the takeaways has them. The textbook's 7.4 trillion dollars for 1995 is now 7.6 trillion after revisions.

## Rising nominal GDP does not mean the economy grew

[Nominal GDP rose by 11% in 2021, so the economy grew by 11%.]

[Real GDP grew by 6.3%, and prices rose by 4.5%. In 2020, nominal GDP fell by only 0.8%, and real GDP by 2.1%. Always ask whether a number is nominal or real.]

The yearly numbers are the book chapter's (2021: nominal 11.09, real 6.27, prices 4.54 percent; 2020: nominal −0.76, real −2.08, prices +1.34 percent).

Where this matters for policy: budget numbers, wages, tax brackets and debt ratios are usually reported in nominal terms. A "record" budget, a "record" minimum wage or "record" GDP may simply reflect inflation. Ratios to nominal GDP (deficit/GDP, debt/GDP) put the price level in both the top and the bottom, so they are free of this problem.

# Uses and limits

[Act III]

## In dollars, China was two thirds of the U.S. economy in 2019

| 2019 | |
|:---------------------------------------------------|:--------------------------|
| GDP of China | 95.1 trillion yuan |
| Exchange rate | 6.91 yuan for one dollar |
| GDP of China in dollars | $95.1 / 6.91 =$ \$13.8 trillion |
| GDP of the United States | \$20.6 trillion |
| Ratio | [67%] |

[This counts dollars. Does it also count goods?]

To compare two countries we need one unit. The easy way is the exchange rate. Let students do the division on paper.

Do not answer the question on the slide. The next task answers it with three other countries, and then the class comes back to China.

The numbers are the ones of the book chapter (Check 7), which takes them from the textbook.

## The same basket in three countries

[Notebook question 6 · 4 minutes]

[In 2023, a basket of goods and services cost 100 dollars in the United States. Change dollars into other money, and buy it abroad.]

1. **Predict.** The basket costs 25, 69, and 101 dollars. Which number belongs to India, to Japan, and to Switzerland?
2. **Test.** Run the cell. The number 1 is the cost in the United States.
3. **Explain.** A phone can cross a border, and a haircut cannot. How does this explain the three numbers?

[**Finished early?** Add **"Bolivia"** to the list, or a country that you know. Did you expect this number?]

The title of the graph says real exchange rate. Tell the room that this is the price of the same goods, compared with the United States. Chapter 20 explains the name.

The next slides give the answer. Collect predictions first.

## Where wages are low, services are cheap

| 2023 | India | Japan | Switzerland |
|:---------------------------------------|:---:|:---:|:---:|
| The basket of 100 dollars costs | [\$25] | \$69 | [\$101] |

- Goods that cross borders compete, so their prices do not differ so much.
- A haircut needs local work. It is cheap where wages are low.
- Japan is rich, but the yen had lost value. So everything there was cheaper in dollars.

[So one dollar buys more in a poor country, and the exchange rate makes this country look poorer than it is.]

Compare with the guesses of the room. The numbers of the notebook: India 0.25, Japan 0.69, Switzerland 1.01, and Bolivia 0.35 (Penn World Table 11.0, 2023, United States = 1).

Prices of goods that cross borders are similar, but not equal: transport, taxes, and shops cost money too.

Ask students who have lived abroad for an example. Japan was as expensive as the United States in 2019 (0.99), and in 2023 it was not, because the yen lost value. Chapter 20 explains why.

## At common prices, China was almost as large as the U.S. in 2019, in four steps

| Step | Reason |
|:----------------------------------------------------|:-----------------------------------------------------|
| $\dfrac{95.1 \text{ trillion yuan}}{6.91} = 13.8$ trillion dollars | the exchange rate changes yuan into dollars |
| a basket of 100 dollars costs 68.4 dollars in China | goods are cheaper there |
| $\dfrac{13.8}{0.684} = 20.1$ trillion dollars | the same goods, at the prices of the United States |
| $\dfrac{20.1}{20.6} = 98\%$ | at the exchange rate it was 67% |

[GDP at **common prices**, or at **purchasing power parity** (PPP), counts goods and not dollars.]

In symbols, equation (8) of the chapter: real GDP of China at U.S. prices = (price level of the U.S. / price level of China) × nominal GDP of China in dollars = GDP in yuan / PPP.

A student may ask why the notebook has another number for China: the Penn World Table has a price level of 0.60 for 2019, and the textbook 0.684. Two sources use two sets of prices, and with 0.60 China is already larger than the United States. The lesson is the same, and the slide on poverty lines shows why this uncertainty matters.

The textbook's 2019 numbers, checked in the book chapter (Check 7): U.S. GDP of 20.6 trillion dollars; China's GDP of 95.1 trillion yuan; 6.91 yuan per dollar; Chinese prices at 68.4 percent of U.S. prices.

Steps: converting at the exchange rate gives 95.1 / 6.91 = 13.8 trillion dollars. But goods in China cost less, so each of those dollars buys more. Dividing by China's relative price level, 13.8 / 0.684 = 20.1 trillion dollars at U.S. prices. The PPP conversion factor, e × (price level China / price level U.S.) = 4.73 yuan per dollar, does both steps at once.

In logs: the gap at common prices (−0.02) equals the gap at the exchange rate (−0.40) minus the log of the relative price level (−0.38).

This is the cross-country version of the Laspeyres index (China's goods at U.S. prices). The World Bank's International Comparison Program and the Penn World Table use average world prices, "international dollars".

## Market exchange rates exaggerate gaps in living standards

[To compare how well people live in two countries, change their GDP into dollars at the exchange rate.]

[In poor countries prices are low, so the exchange rate makes the gap look too large. For living standards, use GDP per person at common prices. For debts and imports, use the exchange rate: they are often paid in dollars.]

The example of China on the slide before is one case: 67 percent of U.S. GDP at the exchange rate, 98 percent at common prices. The same pattern holds generally: the poorer the country, the lower its price level, and the bigger the correction.

When are market rates the right tool? For questions about buying power on world markets: paying for imports, servicing foreign-currency debt, the size of a country's economy for trade negotiations. For living standards, productivity and poverty, use PPP.

## A currency swing changes dollar GDP, not GDP at common prices

| A 1% rise in … | GDP at the exchange rate | GDP at common prices |
|---|:---:|:---:|
| the exchange rate $e$ (a weaker yuan) | [−1%] | [0] |
| every price in China, in yuan | +1% | 0 |
| the output of every good in China | +1% | +1% |

[Only real production moves GDP at common prices; currency markets and local inflation do not.]

The book chapter's check: a 1 percent weaker yuan makes China's GDP 0.99 percent smaller in dollars, while GDP at common prices does not move at all, because China's goods become cheaper in dollars by the same amount.

This is why comparisons of living standards use PPP, and why "China overtook / fell behind the U.S." headlines based on market exchange rates can flip from one year to the next without any change in production.

## Global poverty is counted in PPP dollars

[How should the World Bank decide who is "extremely poor" in countries with very different prices?]

### Why PPP
- A poverty line should buy the same basket everywhere: [\$3.00] a day, since June 2025.
- The exchange rate would count too many poor people.

### Why it is debated
- New price surveys can move the count a lot.
- The basket is the average one, and not the one of poor households.
- The line itself is a judgment.

PPP factors come from price surveys in many countries, the International Comparison Program. At the exchange rate, a dollar a day buys more in a poor country than in a rich one, so poverty would look larger than it is.

The World Bank sets an international poverty line in PPP dollars and counts how many people live below it. In June 2025 it updated the line to 3.00 dollars a day at 2021 PPPs (from 2.15 dollars at 2017 PPPs), using the latest International Comparison Program prices (World Bank, Poverty and Inequality Platform, June 2025 update).

Deaton (2010, American Economic Review) shows how a single revision of the PPPs, from the 2005 price survey, changed the estimated number of the world's poor substantially, and argues that the price indexes behind PPP are not designed for the poor. Ferreira et al. (2016, Journal of Economic Inequality) explain how the line is updated when new PPPs arrive. Present the method as the best available, and its uncertainty as real.

Discussion question: if a new price survey says prices in poor countries are higher than we thought, does the number of poor people rise or fall? (It rises: the same local income buys fewer PPP dollars.)

## One year in Ireland

[Notebook question 7 · 3 minutes]

[In 2015, the number of people with a job in Ireland grew by 2.3 percent.]

1. **Predict.** How much did real GDP grow in the same year: 2, 8, or 25 percent?
2. **Test.** Run the cell, and find the year 2015.
3. **Explain.** Did the people of Ireland become richer by the same percentage? What else can raise the GDP of a small country?

[**Finished early?** Write **"Switzerland"** in place of "Ireland". What was its best year?]

Collect the explanations and do not judge them yet: the next slide has the one of the statistical office.

The next slides give the answer. Collect predictions first.

## Ireland grew by a quarter in one year, because patents moved

- Real GDP grew by [25%] in 2015, and jobs by only 2.3%.
- Foreign companies moved patents and other rights to Ireland, worth [€300 billion]. The income from them now counts in the GDP of Ireland.
- Most of the profit goes to owners abroad. A measure that leaves these effects out, GNI\*, grew by 11.9%. GDP, also in euros, grew by 34.7%.

[GDP measures what is produced in a country. It does not measure what its people earn.]

Compare with the explanations of the room. The notebook shows 24.6 percent (Penn World Table 11.0). The first number of the statistical office of Ireland, in July 2016, was 26 percent. Later data give 24.6.

Source of the explanation: Central Statistics Office of Ireland (2016), quoted in practice problem 2 of the book. GNI is GDP minus the net income paid abroad. GNI* also takes out the depreciation of the patents that moved, and other effects of multinational firms. The two rates in euros include the change of prices, so they are higher than real growth.

For policy students: debt divided by GDP fell from 104.5 to 76.9 percent in one year, and the debt itself hardly changed. The practice problem computes the ratio with GNI*.

The part of GDP that goes to workers fell from 45 to 34 percent in the same year.

## Beyond GDP: health, leisure and inequality also matter for welfare

[Should governments add a broader measure of well-being to GDP, or even replace GDP?]

### What GDP leaves out
- Work at home, such as cooking and care.
- Health, long lives, and leisure.
- Damage to nature.
- Who gets the income.

### What a broader measure finds
- Western Europe is closer to the U.S. than its GDP says.
- Most poor countries are further behind.
- Welfare and GDP still move together.

The broader measure is the one of Jones and Klenow (2016), for more than 100 countries. Western Europe comes closer because of longer lives, more leisure, and less inequality.

The right column summarizes Jones and Klenow (2016, American Economic Review), the study the textbook's "Beyond GDP" case study reports. They start from consumption per person and add life expectancy, leisure and consumption inequality, using standard utility functions. The book chapter explains why we do not rebuild their measure: it needs household-survey data on consumption inequality that are not openly available.

The policy side: the Stiglitz–Sen–Fitoussi commission (2009), set up by the French government, recommended a dashboard of indicators (income and consumption by household, health, education, environment, inequality) rather than a single number. Several countries now publish well-being indicators next to GDP.

Ask: which omitted item would change rankings the most for your own country?

## Who gains from growth? The labor-share debate

[If the labor share keeps falling, should policy respond, and how?]

### Proposed explanations
- Cheaper machines and software replace workers.
- "Superstar" firms, with high profits and few workers, win larger markets.
- Workers have less bargaining power.

### Why it is contested
- A part of the fall comes from how the accounts treat software and R&D.
- The income of the self-employed is hard to split.
- Trends differ: down in the U.S. and Germany, up in Japan and Korea.

Fig. 3 showed the U.S. decline since 1970. Influential studies: Karabarbounis and Neiman (2014, Quarterly Journal of Economics) document a global decline and link it to the falling price of investment goods; Autor, Dorn, Katz, Patterson and Van Reenen (2020, Quarterly Journal of Economics) link it to the rise of "superstar" firms; Elsby, Hobijn and Şahin (2013, Brookings Papers) show that how self-employment income is treated changes the size of the decline; Koh, Santaeulàlia-Llopis and Zheng (2020, Econometrica) argue that most of it reflects the capitalization of intellectual property products in the national accounts. The book chapter notes that this measurement question is still debated.

Policy angles: the explanation matters for the response. Market power points to competition policy; automation to training and taxes on capital versus labor; bargaining power to labor-market institutions. A measurement artifact would need no response at all. Present the debate as open.

## Same spending, different box: check the definitions before comparing

| U.S., share of GDP (%) | 1970 | 2000 | 2024 |
|:-----------------------------------------|:---:|:---:|:---:|
| Investment, BEA | 15.8 | 19.9 | 18.1 |
| Investment, World Bank | 21.4 | 23.7 | 21.5 |
| Government purchases, BEA | 23.5 | 17.8 | 17.5 |
| Government purchases, World Bank | 18.0 | 14.0 | 13.6 |

[Two sources, one economy, a gap of 4 points: the World Bank counts public investment as investment.]

The numbers are the book chapter's comparison of the BEA and World Bank series for the U.S. The World Bank follows the UN System of National Accounts, in which government spending on roads, buildings and equipment counts as investment and government purchases cover only government consumption. The BEA puts government investment in G. Consumption and net exports agree.

Revisions: the BEA's 2023 comprehensive update raised 2022 GDP to 26.06 trillion dollars, against 25.5 trillion in the textbook. Shares changed much less than levels.

For policy analysts this is the most practical lesson of the chapter: before you compare two countries, or two reports, check that the numbers use the same definitions and the same vintage of data.

## "GDP is the wrong target for policy"

[A skeptic says: "GDP ignores leisure, health, inequality, and nature. Governments should stop chasing GDP growth, and target well-being."]

[Reply: GDP measures market production, and it does this in the same way across years and countries. Broader measures move together with it, and they need weights that people can dispute. Use GDP for what it measures, and add other indicators for the rest.]

Take the objection seriously: a policy that raises GDP by polluting more or working longer hours may lower welfare. That is a reason to look at more than one indicator.

But replacement has costs. Well-being measures need weights (how much is a year of life worth relative to consumption?), and those choices are contestable. GDP's identities make it checkable: production, spending and income must agree. And across countries, the Jones and Klenow welfare measure and GDP per person are highly correlated, so GDP is an informative, if imperfect, guide to living standards.

Ask the policy students: which single extra indicator would you put next to GDP in a budget speech, and why?

## Two minutes about one country

[Notebook question 8 · to present after class · 4 minutes]

[You work in the statistical office of a country. Describe its economy with one graph and one number.]

1. **Choose.** Take one country, and write what you expect: which part of GDP do households buy, and did prices double since the year 2000?
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** Keep one graph. Write the fact, the number, and one thing that your number does not measure.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. The third graph compares GDP per person with the United States, so do not choose the United States. The first cell has no data for a few countries, such as Nigeria, Jamaica, Myanmar, and Taiwan: there, begin with the second cell.

This question has no answer in the slides. Every student brings a different one.

## Back to the first slide: where did the rest of the 3.4 go?

- **Act I, prices:** the price level rose by [76%] from 1995 to 2022, or 2.1% a year.
- **Act II, the split:** $3.41 = 1.76 \times 1.93$. Only the second factor is output.
- **Act III, the limits:** the population grew by 25%, so output *per person* rose by [54%]. And the labor share fell from 64% to 60%.

[Three true numbers for one economy: 3.4 for dollars, 1.9 for goods, and 1.5 for goods per person.]

Return to the answers on the board from the start of the class. Ask one student to explain the two numbers now, in three sentences, one for each act.

The numbers: nominal GDP 7.64 and 26.06 trillion dollars, real GDP 11.4 and 22.1 trillion chained dollars of 2017, population 266.6 and 334.4 million (BEA, the data file of the book chapter). The yearly inflation is 1.76^(1/27) − 1 = 2.1 percent. Output per person: 1.93 / 1.25 = 1.54. The labor share is the one of the figure in Act I, 0.642 in 1995 and 0.598 in 2022.

What the class still cannot say: whether people live 54 percent better. New goods, health, and free time are not in the number, and the average does not say who got the income.

## What to remember from this chapter

- **One total, three counts:** production, spending, and income. $Y = C + I + G + NX$ splits it by buyer.
- **Shares differ:** households buy 68% of GDP in the United States, and 40% in China. The labor share is not a constant.
- **Prices and quantities:** nominal GDP $= P \times$ real GDP. Only real GDP counts goods.
- **Countries:** compare them at common prices. And remember what GDP leaves out.

Laspeyres and Paasche are two ways to hold prices fixed, and chain weighting takes the average of the two.

Ask each student to write one number from today they will remember, and one question about measurement they still have. Good questions to seed: how are prices of new goods, like a new phone model, compared with old ones? How is the output of a hospital or a school measured?

##

Walk the three branches of the mind map in about a minute each: the facts (cyan), the accounting framework (lavender), uses and limits (green). Click the image to zoom in.

## Measure before you model: one total counted three ways, split into prices and quantities, compared at common prices

[Next: Chapter 3, An Overview of Long-Run Economic Growth]

Chapter 3 uses real GDP per person at common prices, exactly the measure built today, to study why some countries are so much richer than others.

## Sources

- **Figs. 1 and 2, the expenditure shares.** BEA national accounts (NIPA Table 1.1.5) via FRED: [`GDPA`](https://fred.stlouisfed.org/series/GDPA), [`PCECA`](https://fred.stlouisfed.org/series/PCECA), [`GPDIA`](https://fred.stlouisfed.org/series/GPDIA), [`GCEA`](https://fred.stlouisfed.org/series/GCEA), [`A019RC1A027NBEA`](https://fred.stlouisfed.org/series/A019RC1A027NBEA); [World Bank WDI](https://data.worldbank.org/indicator/NE.CON.PRVT.ZS) shares of GDP. Inspired by Figs. 2.1 and 2.2 in Jones (2024).
- **Fig. 3, labor's share.** BEA national accounts (NIPA Table 1.10) via FRED: [`A033RC1A027NBEA`](https://fred.stlouisfed.org/series/A033RC1A027NBEA), [`GDIA`](https://fred.stlouisfed.org/series/GDIA), [`W254RC1A027NBEA`](https://fred.stlouisfed.org/series/W254RC1A027NBEA), [`A041RC1A027NBEA`](https://fred.stlouisfed.org/series/A041RC1A027NBEA); [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and Timmer 2015, [doi:10.34894/FABVLR](https://doi.org/10.34894/FABVLR)). Inspired by Fig. 2.3 in Jones (2024).
- **Figs. 4 and 5, the GDP deflator and inflation.** [BEA `GDPDEF`](https://fred.stlouisfed.org/series/GDPDEF) and [NBER business cycle dates](https://www.nber.org/research/business-cycle-dating), via FRED; World Bank WDI ([`NY.GDP.DEFL.ZS`](https://data.worldbank.org/indicator/NY.GDP.DEFL.ZS), [`NY.GDP.DEFL.KD.ZG`](https://data.worldbank.org/indicator/NY.GDP.DEFL.KD.ZG)). Inspired by Figs. 2.4 and 2.5 in Jones (2024).
- **Worked examples.** Apples and computers: Table 2.4 in Jones (2024); China and the U.S., 2019: Section 2.4 in Jones (2024); both recomputed in the book chapter.
- **Global poverty and PPP.** World Bank (2025), Poverty and Inequality Platform, June 2025 update; Deaton, A. (2010), *American Economic Review* 100(1); Ferreira, F. et al. (2016), *Journal of Economic Inequality* 14(2).
- **Ireland, 2015.** Central Statistics Office of Ireland (2016), [explanation of the national accounts](https://www.cso.ie/en/media/csoie/methods/nationalincomeandexpenditureannualresults/NIE_2016_FAQS.pdf); Penn World Table 11.0 for real GDP.
- **China, Japan, and the price of a basket.** World Bank WDI (shares of GDP, GDP deflator) and Penn World Table 11.0 (real GDP, price levels), as in the class notebook.
- **Beyond GDP.** Jones, C. I. and P. J. Klenow (2016), *American Economic Review* 106(9); Stiglitz, J., A. Sen and J.-P. Fitoussi (2009), *Report by the Commission on the Measurement of Economic Performance and Social Progress*.
- **The labor share.** Karabarbounis, L. and B. Neiman (2014), *Quarterly Journal of Economics* 129(1); Autor, D., D. Dorn, L. Katz, C. Patterson and J. Van Reenen (2020), *Quarterly Journal of Economics* 135(2); Elsby, M., B. Hobijn and A. Şahin (2013), *Brookings Papers on Economic Activity*, Fall; Koh, D., R. Santaeulàlia-Llopis and Y. Zheng (2020), *Econometrica* 88(6).
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton.
- **Book chapter, with the data, code and every figure.** [Intermediate Macroeconomics: An Interactive Python Approach, Chapter 2](https://quarcs-lab.github.io/macro102-site/notebooks/ch02-measuring-the-macroeconomy.html).

## Three questions that the book answers

1. In 2009, a phone from China cost 500 dollars in the United States. How much of it was value added in China? (Practice problem 1)
2. In some years U.S. GDP rose in dollars, but output fell. What do these years have in common? (Practice problem 5)
3. The IMF mixes two kinds of GDP to measure the size of a country. Which mix would China prefer? (Practice problem 8)

[Read and run Chapter 2 online](https://quarcs-lab.github.io/macro102-site/notebooks/ch02-measuring-the-macroeconomy.html). Each problem has a hint and a solution.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions.
