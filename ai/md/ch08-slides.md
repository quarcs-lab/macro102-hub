# Lecture slides: 8. Inflation

The deck: https://quarcs-lab.github.io/macro102-site/slides/ch08/

## In 2018, prices in Venezuela rose about 650-fold in a single year

[65,374%]
[Inflation in Venezuela in 2018]

[In the United States, prices needed 66 years to rise about 11-fold. What makes prices rise, and why do some governments let inflation explode?]

Ask the room: what would you do with your wages if prices rose that fast? (Spend them the same day; change them into dollars; buy goods that keep their value.) Why do you think that prices rose so fast in Venezuela?

Collect two or three explanations and leave them on the board. The class comes back to this number before the end, with one explanation from each act.

The number comes from the book chapter's Fig. 7 key numbers: 65,374 percent in 2018, followed by 19,906 percent in 2019. An inflation rate of 65,374 percent compares the average prices of 2018 with those of 2017: a good that cost one bolívar in 2017 cost about 655 in 2018.

The contrast is the U.S. price level of Fig. 1: 100 in 1959 and about 1,105 in 2025, so prices rose about 11-fold over 66 years.

This chapter is the last long-run chapter. Chapters 3 to 7 explained real variables: income, capital, ideas, wages, employment. Now we explain a nominal one, the price level, and its growth rate.

## Today: three questions

- **How do we measure inflation?** The growth rate of a price index, in rich countries and around the world.
- **Where does inflation come from?** The quantity theory of money, and tests with real countries.
- **What does inflation do, and why do governments allow it?** Interest rates, winners and losers, and hyperinflations.

These are the three acts of the deck and the three branches of the mind map on the title slide.

The headline result: in the long run, inflation is money growth beyond the growth of real GDP; nominal interest rates carry inflation with them; and very high inflation comes from governments that pay their bills by printing money.

Two famous one-liners frame the chapter. Milton Friedman: inflation is a monetary phenomenon. Thomas Sargent: persistent high inflation is a fiscal one. By the end of the deck students should see why both are right.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch08/ch08-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/ch08-inflation.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch08/ch08-class-notebook.ipynb", "sections": {"overview": ["Model overview", "model-overview"], "measure": ["Measuring inflation", "measuring-inflation"], "us": ["Inflation in the United States", "fig.-1-the-inflation-rate-in-the-united-states"], "old": ["Old prices in new dollars", "table-8.1-and-the-case-study-how-much-is-that"], "world": ["Countries with high inflation", "fig.-2-the-percentage-of-countries-experiencing-high-inflation"], "quantity": ["The quantity theory of money", "the-quantity-theory-of-money"], "solve": ["Solving the quantity theory", "solving-the-model"], "neutral": ["What the quantity theory predicts", "what-the-model-predicts"], "supply": ["Measures of the money supply", "table-8.2-measures-of-the-money-supply"], "velocity": ["Is velocity constant?", "key-numbers-is-velocity-constant"], "decades": ["Money and inflation in the United States", "fig.-3-money-growth-and-inflation-in-the-united-states"], "countries": ["Money and inflation around the world", "fig.-4-money-growth-and-inflation-around-the-world"], "fisher": ["The Fisher equation", "real-and-nominal-interest-rates-the-fisher-equation"], "rates": ["Interest rates in the United States", "fig.-5-real-and-nominal-interest-rates-in-the-united-states"], "gains": ["Who gains and who loses from inflation", "who-gains-and-who-loses-from-inflation"], "press": ["Seigniorage and the causes of high inflation", "seigniorage-and-the-fiscal-causes-of-high-inflation"], "hyper": ["Hyperinflations", "fig.-6-hyperinflations-in-argentina-brazil-and-russia"], "venezuela": ["Mexico, Nigeria, and Venezuela", "fig.-7-high-inflation-in-mexico-nigeria-and-venezuela"], "end": ["Concluding remarks", "concluding-remarks"]}};

# Measuring inflation

[Act I]

## Inflation is the growth rate of the price level

$$\pi_t = \frac{P_{t+1} - P_t}{P_t} \qquad\Longrightarrow\qquad P_T = P_0\,(1+\pi)^T$$

- $P_t$ is a **price index**: the cost of a basket of goods, with 100 in a base year.
- When prices fall, $\pi_t < 0$: **deflation**.
- Small rates add up. The rule of 70: at 2% a year, prices double in about 70/2 = [35 years].

[Inflation is about the *change* in prices, not about their level.]

Two indexes are common: the CPI follows the basket of a household, and the GDP deflator covers everything that a country produces.

The left equation is the definition. Multiplying by P_t and adding P_t gives P_{t+1} = (1 + π_t)P_t; chaining the years gives the right equation when the rate is constant. Fig. 1 builds the U.S. price level in exactly this way from the inflation rates.

Rule of 70: set P_T/P_0 = 2 and take logs, T ln(1 + π) = ln 2, and ln 2 is about 0.70. So the doubling time is about 70 divided by inflation in percent. The book chapter's Check 1 confirms it: a price index growing at 2 percent for 35 years ends at 200.

The same algebra gives average inflation over many years: π̄ = (P_T/P_0)^{1/T} − 1, the formula Fig. 3 uses for decades.

## Three countries and one oil price

[Notebook question 1 · 4 minutes]

[In 1974 and again in 1979, oil became much more expensive for the whole world.]

1. **Predict.** Which country had the highest inflation in 1974: Germany, Japan, or the United States? Was its rate about 7, 11, or 23 percent?
2. **Test.** Run the cell. Point at the year 1974, and then at 1980.
3. **Explain.** The price of oil was the same for all three. What else could make their inflation different?

[**Finished early?** Write **"Italy"** in the place of **"Germany"**. Does Italy look more like Japan or like the United States?]

Students answer with a country and a number. Do not explain the difference yet: collect ideas on the board. The second act gives one explanation, the growth of money.

The next slides give the answer. Collect predictions first.

## One oil price, three inflation rates: 23, 11, and 7 percent

| Inflation | 1974 | 1980 |
|:----------------|:------:|:------:|
| Japan | [23.2%] | 7.8% |
| United States | 11.0% | [13.5%] |
| Germany | 7.0% | 5.4% |

- After the first shock, inflation was highest in Japan. After the second, it was highest in the United States.
- In Germany it stayed below 8%.

[A dear barrel of oil makes prices jump. It does not say why inflation lasts in one country and ends in another.]

Compare with the predictions of the room. Japan is often a surprise, because it is known today for very low inflation.

The numbers are those of the class notebook and of Fig. 1 in the book chapter (World Bank and U.S. Bureau of Labor Statistics). The peak of Germany was 7.03 percent in 1973.

Keep the question open: what else was different? The second act says that lasting inflation needs lasting money growth, and that one jump in costs raises prices only once. Chapters 12 and 13 have the model for how a central bank reacts to such a jump.

Finished early: Italy had 19.2 percent in 1974 and 21.1 percent in 1980. It looks like Japan in the first shock, and like the United States, only worse, in the second.

## The Great Inflation of the 1970s, two calm decades, and a Covid burst

[Data: U.S. Bureau of Labor Statistics, CPI for All Urban Consumers (`CPIAUCSL`), via FRED, annual averages; World Bank, WDI (`FP.CPI.TOTL.ZG`) and Global Inflation Database for the other G20 economies. Inspired by Fig. 8.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the annual inflation rate of the U.S. consumer price index, in percent, since 1960. The button at the top switches to the price level, on a ratio scale, starting at 100 in 1959.

Do live:

1. Hover over 1980: the peak, 13.5 percent. Then 2009: slightly negative, deflation. Then 2022: 8.0 percent.
2. Click "price level": prices are about 11 times their 1959 level. On a ratio scale a steeper line means faster inflation: the steepest stretch is the 1970s.
3. Back on "inflation rate", click Germany and Japan in the legend. Germany peaked at only 7.0 percent in 1973, Japan at 23.2 percent in 1974. In the price-level view Japan's line is almost flat from the mid-1990s to 2021: prices fell in 15 of those 27 years.

Data caveat: the series is the annual average of the monthly CPI, so the peaks are lower than the monthly twelve-month rates reported in the news at the time.

## Inflation rose for fifteen years, fell fast, and stayed near 2% for two decades

| United States | Inflation |
|----------------------------|:---:|
| average 1960–1964 | 1.26% |
| peak, 1980 | [13.50%] |
| average 2000–2019 | 2.17% |
| 2009 | −0.32% |
| 2022 | [7.99%] |
| 2025 | 2.63% |

- The **Great Inflation** built up from the late 1960s to 1980. It ended in a few years.
- From 1992 to 2020, inflation stayed below 4%.
- In 2022 it was back, after the pandemic.

[Inflation can stay low for decades and still come back.]

All numbers come from the book chapter's key numbers for Fig. 1.

The end of the Great Inflation is the story of Paul Volcker's Federal Reserve after 1979, which the short-run chapters model. Here we only need the fact that inflation is not fixed by nature: it rose and fell with policy.

The Covid burst of 2021–2022 is the reminder. After almost three decades below 4 percent, many people assumed high inflation was a thing of the past.

Ask: who in the room remembers the prices of 2022? What did your family buy less of?

## Inflation is not the same as high prices

[Prices are high today, so inflation must be high.]

[In 2025, prices in the United States were higher than ever, about 4 times those of 1980. But inflation was 2.63%, against [13.50%] in 1980. Inflation measures how fast prices *change*.]

The myth mixes up a level and a growth rate, the distinction of Chapter 3. In the CPI of Table 8.1, rescaled to 2025 = 100, the price level of 1980 is 25.59: a quarter of today's. So prices are far higher now, but they are rising much more slowly.

When people say "prices are still high" after an inflation burst, they are right about the level. When inflation falls back to 2 percent, prices keep rising, only more slowly. They do not fall back, unless there is deflation, and the 2009 episode shows that deflation is rare and small.

For the policy students: a government that promises to "bring prices down" after a burst is promising deflation, which central banks avoid. What it can promise is lower inflation.

## A pension that nobody raises

[Notebook question 2 · 4 minutes]

[Two people retired in 2000, one in the United States and one in Japan. Their pensions never changed.]

1. **Predict.** In 2025, does the pension in the United States buy 90, 75, or 55 percent of what it bought in 2000? And in Japan: less, the same, or more?
2. **Test.** Run the cell. Read the price level of 2013 and of 2025, and divide 100 by it.
3. **Explain.** What must happen to prices so that a fixed pension buys more?

[**Finished early?** Write **"Mexico"** in the place of **"Japan"**. What is left there?]

Help with the division: with a price level of 200, the pension buys 100/200, which is a half. The price level here covers everything that a country produces (the GDP deflator), so it differs a little from consumer prices.

The next slides give the answer. Collect predictions first.

## A fixed pension lost 44 percent in the United States, and gained for years in Japan

| Price level, 2000 = 100 | 2013 | 2025 | Pension left in 2025 |
|:-------------------------|:-----:|:-----:|:-----:|
| United States | 130 | 177 | [56%] |
| Japan | 86 | 103 | 97% |

- In 2013, a pension in Japan bought [16%] *more* than in 2000. Prices had fallen: deflation.
- In the United States, inflation was only about 2% a year, for 25 years.

[What is left is the ratio of the two price levels, $P_{2000}/P_t$. The base year does not count.]

Compare with the predictions of the room. The numbers are 100/177.3 = 0.564 and 100/103.3 = 0.968. In 2013 the price level of Japan was 86.5, and 100/86.5 = 1.156.

The price level here is the GDP deflator of the World Bank, as in the class notebook. With consumer prices, the pension in the United States loses a little more: the CPI rose from 53.5 to 100 between 2000 and 2025 (Table 8.1 in the book chapter), so 53 percent is left.

The average rate for the United States: 1.773^(1/25) − 1 = 2.3 percent a year.

Finished early: the price level of Mexico rose from 100 to 351, so 28 percent is left.

Ask: which pensions in your country rise with prices? The question comes back with the slide for home on indexing.

## A price index moves a price from one year into the dollars of another

| Year | CPI, 2022 = 100 | CPI, 2025 = 100 |
|----------|:---:|:---:|
| 1900 | 2.78 | 2.53 |
| 1950 | 8.23 | 7.48 |
| 1970 | 13.27 | 12.06 |
| 1980 | 28.15 | 25.59 |
| 2000 | 58.84 | 53.49 |
| 2022 | 100.00 | 90.91 |
| 2025 | 110.00 | 100.00 |

$$X_b = X_a \times \frac{P_b}{P_a}$$

- Gasoline cost 27¢ in 1950. That is [\$3.28] in dollars of 2022, and \$3.61 in dollars of 2025.
- A pension of \$10,000, fixed in 1970, bought in 1983 what \$3,900 had bought in 1970. It lost 61% of its value.

The table is the textbook's Table 8.1, from the MeasuringWorth CPI, with a column added for the latest base year. Every cell of the textbook's version is reproduced in the book chapter.

The formula: multiply by the ratio of the two price levels. For gasoline: 0.27 × 100/8.23 = 3.28. The "1950 dollars" cancel, like units in a conversion. Only the ratio matters, so the base year makes no difference: the 2025 column gives the same answer in 2025 dollars.

So gasoline was only a little cheaper in 1950 than in 2022, although the sticker price was thirteen times lower.

The pension example is the textbook's retiree. The book chapter finds a loss of 61 percent by 1983; the textbook rounds it to 60 percent and 4,000 dollars. It returns in Act III: anyone with an income fixed in dollars loses when inflation is higher than expected.

Ask: what were 100 dollars of 1900 worth in 2025 dollars? (100 × 100/2.53, about 3,950 dollars.)

## High inflation around the world

[Count the countries with inflation above 25% a year. When were there most of them: around 1974, 1980, or 1994? And is high inflation more or less common today?]

The threshold of 25 percent is the textbook's definition of high inflation for this figure. Ask the students to sketch the share of countries over time before the reveal: when was it highest?

Ask also: with a threshold of 10 percent instead, would the chart look very different?

## High inflation peaked in the early 1990s and has been rare since 2000

[Data: World Bank, World Development Indicators, Inflation, consumer prices (`FP.CPI.TOTL.ZG`); World Bank regions and OECD membership. Inspired by Fig. 8.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: for each year, the percentage of economies whose inflation was above the threshold on the slider. The default is 25 percent.

Do live:

1. At 25 percent: small in the 1960s, a jump in 1974, high through the 1980s, a peak of 31.1 percent in 1994, then a collapse.
2. Move the slider to 10 percent: in 1974 most countries had double-digit inflation. Move it to 100 percent: inflation that high never hit more than about one country in nine, with a peak in the early 1990s.
3. Click the regions in the legend. Latin America & Caribbean reached 41 percent in 1974 and 39 percent in 1991; Europe & Central Asia peaked at 40.5 percent in 1993, after the Soviet Union broke up; Sub-Saharan Africa jumped to 55.6 percent in 1994, when the CFA franc was devalued by half.

Data caveat: the number of economies with data more than doubles over the period, so the early shares rest on fewer countries. Hover over a line to see how many.

## High inflation came in waves, and the last wave ended in the 1990s

| Inflation above 25% | Share of countries |
|--------------------------------------------------|:------------------------:|
| 1960s, highest | 5.6% |
| peak, 1994 | [31.1%] |
| 2002–2025, highest (2023) | 7.9% |
| 2025 | 3.0% |

- Each wave had its region: Latin America in the 1970s and 1980s, the former Soviet Union after 1991, West and Central Africa in 1994.
- After the pandemic, the share rose a little and fell again.

[What changed after the 1990s? Act III looks at how governments pay their bills.]

The numbers come from the book chapter's key numbers for Fig. 2. Countries with data rose from 63 in 1960 to 192 at most, so the early shares rest on fewer countries. The textbook's description holds: below 6 percent in the 1960s, almost one country in three in 1994, below 5 percent in every year from 2002 to 2021.

The decline since the mid-1990s is one of the big changes in the world economy. Several explanations compete: more independent central banks, governments with better access to borrowing, the end of the transition from planned economies, and inflation targets. The policy slide on central bank independence comes back to it.

Ask: a country with 25 percent inflation, is that a hyperinflation? (No. The usual definition is above about 500 percent a year: Figs. 6 and 7.)

# Money and prices

[Act II]

## Money comes in several measures, from currency to savings deposits

| Billions of dollars | January 2023 | August 2026 |
|------------------------------------------|:---:|:---:|
| currency | 2,299 | 2,476 |
| monetary base: currency + bank reserves | 5,329 | 5,412 |
| M1: + checking accounts | 19,597 | 19,991 |
| M2: + savings and money market accounts | 21,274 | 23,343 |

- Broader measures add accounts that are harder to turn into cash.
- M1 jumped from 4,856 to 16,313 between April and May 2020, because the Fed **redefined** it.
- A growth rate across such a **series break** means nothing. So the tests use M2.

The table is the textbook's Table 8.2 from the Federal Reserve's H.6 release; January 2023 reproduces it within rounding. The book chapter adds the latest month.

Currency is the narrowest measure: paper money and coins. The monetary base adds the reserves banks keep at the central bank. M1 adds checking accounts, and M2 adds savings and money market accounts.

The data-hygiene lesson: M1 more than triples in one month in 2020. Nobody printed 11 trillion dollars. In May 2020 the Federal Reserve moved savings deposits into M1. Always check a jump against the definitions before you interpret it.

Today's money is not backed by gold: it is fiat money, valued because others accept it. Digital payment apps move existing money between accounts; they do not create new money.

## The quantity equation: money times velocity equals nominal GDP

$$M_t\,V_t = P_t\,Y_t$$

- $M_t$ is **money**: cash and bank deposits. $P_tY_t$ is nominal GDP, all the spending of a year.
- $V_t$ is the **velocity of money**: how many times a year each dollar is spent.
- Money of 100 and a nominal GDP of 200: each dollar is spent twice, so $V = 2$.

[So far this is only a definition of $V$. It becomes a theory with three assumptions.]

The example is the chapter's illustrative economy: money 100, velocity 2, real GDP 200, so the price level is 1.

The equation holds by construction if we measure V as PY/M. The content of the quantity theory lies in the extra equations of the next slide, above all the assumption that V and Y do not respond to M.

Ask: when you pay by card instead of cash, does velocity change? (It can: the same money supports more spending. That is why velocity drifts slowly with payment habits and technology.)

## Four equations pin down money, velocity, prices and output

| Equation | Name | What it takes as given |
|----------------------|------------------------------|------------------------------------------|
| $M_tV_t = P_tY_t$ | quantity equation | nothing |
| $Y_t = \bar{Y}_t$ | classical dichotomy | real GDP, from the growth models |
| $V_t = \bar{V}$ | constant velocity | habits and technology of payment |
| $M_t = \bar{M}_t$ | money supply | the choice of the central bank |

[The **classical dichotomy**: in the long run, only real forces set real GDP. Money and prices do not matter for it.]

As everywhere in the book, a bar marks a variable taken as given from outside the model. Three of the four equations simply set a variable equal to something given; the fourth links them.

The classical dichotomy is an assumption we have been making all along. The Solow and Romer models determine output from capital, labor, ideas and productivity. There is no price level in them.

Constant velocity is the weakest assumption. Question 4 of the class notebook tests it. The money supply as a choice of the central bank is a simplification: Chapter 12 models how central banks decide.

## The price level is the spending power of money over the goods to buy

$$\bar{M}_t\,\bar{V} = P_t\,\bar{Y}_t \quad\Longrightarrow\quad P^*_t = \frac{\bar{M}_t\,\bar{V}}{\bar{Y}_t}$$

- Above the line: the spending power of all the money.
- Below the line: the goods that there are to buy.
- With $\bar{M} = 100$, $\bar{V} = 2$, and $\bar{Y} = 200$: $P^* = 1$.

[The price level is the ratio of the two: money that is spent, over goods.]

Put the three given values into the quantity equation, and divide by Ȳ. The star marks the solution of the model, and a bar marks a value from outside the model.

Do not say yet what happens to inflation when money doubles. This is the next question of the notebook.

## Twice as much money, once

[Notebook question 3 · 3 minutes]

[In Islandia, money grows by 5 percent a year, and prices by 2 percent. One night the central bank doubles all the money. After that, it grows as before.]

1. **Predict.** In the years after that night, is inflation 2, 4, or 7 percent?
2. **Test.** Move the slider **M0** from 100 to 200. Look at the start of the line and at its slope.
3. **Explain.** What is the difference between more money once and more every year?

[**Finished early?** Move **M0** back to 100, and **g_M** from 5 to 8. What changes now?]

The graph has a ratio scale, so a constant rate of inflation is a straight line, and more inflation is a steeper line. Say this before students start.

The next slides give the answer. Collect predictions first.

## Changes in levels move prices once; changes in growth rates move inflation

| A change in ... | Price level $P^*$ | Inflation $\pi^*$ |
|------------------------------------------|:------------------------:|:------------------------:|
| money $\bar{M}$, twice as much, once | [twice as high] | 2%, as before |
| real GDP $\bar{Y}$, up 1% once | −1% | 2%, as before |
| money growth $\bar{g}_M$, up 1 point | rises faster every year | [+1 point] |
| real GDP growth $\bar{g}_Y$, up 1 point | rises more slowly | −1 point |

[Real GDP grows by a few percent a year, but money growth can be anything. So lasting high inflation needs money growth.]

Compare with the predictions of the room. In the graph the line starts at 2 and not at 1, and it has the same slope: after 30 years the price level is 3.56 and not 1.78. With g_M = 8 the line starts at 1 and is steeper: inflation is 5 percent (4.85 exactly).

Taking logs of P* = MV/Y gives ln P* = ln M + ln V − ln Y: every elasticity is one in size. The book chapter's Check 2 confirms it: 1 percent more money or velocity raises P* by 1.000 percent; 1 percent more real GDP lowers it by 0.990 percent (1/1.01, an elasticity describes small changes).

Velocity works as money does: up 1 percent once, the price level rises by 1 percent once.

The bottom rows are the key prediction. Growth models keep real GDP growth in a narrow band, a few percent a year. Money growth is a policy choice and has ranged from 2 percent to thousands of percent. Figs. 3 and 4 test exactly this.

Ask: an oil shock raises prices for a year. Is that inflation in this model? (It is a one-time jump in the price level if it lowers Ȳ once; only lasting money growth keeps inflation high.)

## Inflation is money growth minus the growth of real GDP, in five steps

| Step | Reason |
|:----------------------------------------------|:------------------------------------------------------|
| $\bar{M}_t\,V_t = P_t\,\bar{Y}_t$ | the quantity equation, true in every year |
| $\bar{g}_M + g_V = \pi + \bar{g}_Y$ | a product grows at the sum of the two growth rates |
| $\bar{g}_M = \pi + \bar{g}_Y$ | velocity is constant, so $g_V = 0$ |
| $\pi^* = \bar{g}_M - \bar{g}_Y$ | solve for inflation |
| $\pi^* = 5 - 3 = 2\%$ | exactly, $1.05/1.03 - 1 = 1.94\%$ |

[Money that grows as fast as real GDP only keeps up with the new goods. The rest makes prices rise.]

Write the first line on the board and let students do the second one. The rule for growth rates comes from Chapter 3 and Appendix C: take logs in two years and subtract. Each change in a log is approximately a growth rate.

The exact version for one year is π = (1 + g_M)/(1 + g_Y) − 1 = 1.05/1.03 − 1 = 1.94 percent. The book chapter's Check 3 simulates the economy year by year and gets 1.942 percent in every year. For low rates the shortcut is close. For hyperinflations it is not: with money growth of 100 percent, inflation is 94 percent exactly, and 97 by the shortcut. The message is the same.

A famous sentence for this equation: too much money chases too few goods.

## Money is neutral in the long run

$$\frac{\lambda\,p_{\text{bread}}}{\lambda\,p_{\text{book}}} = \frac{p_{\text{bread}}}{p_{\text{book}}} \qquad\qquad \frac{\lambda W}{\lambda P} = \frac{W}{P}$$

- Multiply money by $\lambda$. Then every price and every wage is multiplied by $\lambda$ too.
- **Relative prices** and the **real wage** stay the same: still 10 loaves of bread for an hour of work.
- So nobody works, buys, or produces differently.

[In the short run, prices and wages adjust slowly, and money can move real GDP: Chapters 9 to 13.]

The numbers are from the book chapter's Check 2: doubling money doubles P*, and a real wage of 10 loaves an hour stays at 10 loaves.

Relative prices and the real wage are the signals people act on. If money changes all nominal values in proportion, the signals are unchanged. A currency reform that replaces every old note with λ new ones is the same experiment, and countries that have done it saw no change in real output from the reform itself.

Why only the long run? If some prices are slow to adjust, a burst of money first changes relative prices, and firms produce more for a while. The short-run model is built around this idea.

## Printing money does not make a country richer

[If the government printed more money, everyone could buy more.]

[Twice the money means twice the prices. The real wage stays at [10 loaves] an hour, and real GDP does not change. Only more goods make a country richer.]

The myth treats money as wealth. For one person it is: a person who finds a hundred-dollar bill is richer. For a whole country, more money with the same goods only raises the prices of the goods.

The argument is the neutrality slide: with V and Y given, P rises in proportion to M. Venezuela and the hyperinflations of Act III are the extreme cases.

The subtle point for the policy students: printing money does transfer resources, from the people who hold money to the government that spends it. That is the inflation tax of Act III. It does not create resources.

## Does each peso move faster or slower?

[Notebook question 4 · 4 minutes]

[From 1990 to 2022, money in the Philippines (cash and most bank deposits) grew by 13.6 percent a year, real GDP by 4.3 percent, and prices by 5.5 percent.]

1. **Predict.** With constant velocity, how much inflation does the theory expect? So did velocity rise, fall, or stay the same?
2. **Test.** Run the cell. Move **g_V** until the black line meets the dashed line.
3. **Explain.** What do people do with their money when velocity changes in this direction?

[**Finished early?** Write **"Kenya"** in the place of **"Philippines"**. Which value of **g_V** does Kenya need?]

The black line is the model, and the dashed line is the average of actual inflation. Velocity is the number of times that one peso is spent in a year.

The next slides give the answer. Collect predictions first.

## In the Philippines, velocity fell by about 4 percent a year

$$\underbrace{13.6}_{\bar{g}_M} + \underbrace{g_V}_{?} - \underbrace{4.3}_{\bar{g}_Y} = \underbrace{5.5}_{\pi} \quad\Longrightarrow\quad g_V = -3.8$$

- With constant velocity, the theory expects [9.3%] inflation a year. It was 5.5%.
- People held more and more money for the same spending. Each peso was spent less often.

[Money that waits in a bank account does not push up prices.]

Compare with the predictions of the room. The numbers are averages of yearly rates from 1990 to 2022 (World Bank and IMF, through the class notebook). The slider reaches the dashed line at g_V = −3.8.

Why can velocity fall for 30 years? A possible reason is that more people open bank accounts and save there, as in India in practice problem 8 of the book chapter. Bank deposits count as money here, but a part of them is not spent in the year.

Do not call this a failure of the theory. The assumption of a constant velocity is wrong for this country, and the equation with g_V still holds. In fact it must hold: here we use it to measure velocity.

Finished early: Kenya had money growth of 15.0 percent, real growth of 3.7 and inflation of 10.8 percent. It needs only about −0.5.

## Velocity was steady for 30 years, then rose and fell

[Data: U.S. Bureau of Economic Analysis, GDP (`GDPA`); Federal Reserve, M2 (`M2SL`), via FRED, calendar-year averages. Our chart; the textbook discusses velocity in Chapter 8 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612), without a figure.]

How to read it: nominal GDP divided by M2, one point per year.

Do live: hover over 1960 and 1990 (about 1.8 both), 1997 (2.18, the peak), 2021 (1.16, the trough) and 2025 (1.41).

Why did it move? In the 1990s, money flowed out of savings deposits into mutual funds that are not part of M2, so M2 grew slowly relative to spending. After 2008 and again in 2020, interest rates on deposits were near zero and households piled up savings in bank accounts, so M2 grew much faster than spending.

## When velocity falls, money can grow faster without more inflation

| United States | Velocity of M2 |
|----------|:---:|
| 1960 | 1.78 |
| 1990 | 1.85 |
| 1997 | [2.18] |
| 2007 | 1.98 |
| 2021 | [1.16] |
| 2025 | 1.41 |

$$\pi = \bar{g}_M + g_V - \bar{g}_Y$$

- **M2** is cash and most bank deposits. Its velocity was almost constant from 1960 to 1990.
- From 1997 to 2021 it almost halved, and money grew much faster than prices. Then it rose again.

[Velocity usually moves by a few percent a year. That matters when inflation is low.]

All values come from the book chapter's velocity cell.

M2 is cash, checking accounts and savings accounts. The full table: 1.78 in 1970, 1.86 in 1980.

Velocity helps with two things in the next figures. First, inflation in U.S. decades is about 4 points below money growth, and not 3 points, which is about the growth of real GDP. Second, the 2010s had fast money growth and low inflation: velocity was falling fast.

The book chapter's Check 3 also simulates a velocity that falls 1 percent a year: with 5 percent money growth and 3 percent real growth, inflation drops from 2 to 1 percent.

This is the main objection to the quantity theory, and the Devil's-advocate slide at the end takes it on.

## Testing the theory with U.S. history

[Each point will be one decade of the United States since 1870: money growth across, inflation up. If velocity were constant and real GDP never grew, all points would lie on the line $\pi = g_M$. Where do you expect them, and why?]

Collect predictions. The strong form says: on the 45-degree line. The quantity theory with growth says: below it, by about the growth rate of real GDP minus the growth of velocity.

Ask for a number: if real GDP grows about 3 percent a year and velocity is roughly flat, how far below the line? (About 3 points.) Then reveal.

## U.S. decades line up with money growth, about 4 points below the 45° line

[Data: Jordà–Schularick–Taylor Macrohistory Database (broad money, CPI), 18 economies, 1870–2020; Federal Reserve, M2 (`M2NS`), via FRED; MeasuringWorth CPI. Inspired by Fig. 8.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: each point is one U.S. period. Across, the average annual growth of broad money (M2 after 1959); up, average annual CPI inflation. The upper line is the 45-degree line; the lower one is shifted down by the average gap in the data.

Do live:

1. At 10-year periods: the 1910s and the 1970s have the fastest inflation and fast money growth; the 1920s and 1930s had slow money growth and deflation. The title reports the U.S. correlation, 0.76, and the average gap, 4.0 points.
2. Move the slider to 5 years: the cloud is wider, because wars and the Great Depression move prices a lot over a few years. Move it to 20 years: only 8 points, all with money growth between 5 and 9 percent.
3. Back at 10 years, click Japan, Italy and France: their 1940s sit far up and to the right (Japan: money growth 45 percent, inflation 65 percent a year), on the same band. Germany's 1920s are listed in a note: money grew 1,139 percent a year, prices 1,210 percent.

Data caveat: the last U.S. point covers only 2020–2025. The other countries stop in 2020, and some have gaps.

## Fast-money decades were high-inflation decades

| U.S. decade | Money growth | Inflation |
|-----------------------|:---:|:---:|
| 1980s | 7.66% | 4.72% |
| 1990s | 4.05% | 2.80% |
| 2000s | 6.08% | 2.39% |
| 2010s | 7.43% | 1.73% |
| 2020–2025 | 4.41% | 4.46% |

- The gap $g_M - \pi$ is about **4 points** on average: the growth of real GDP minus the growth of velocity.
- In all 18 rich economies the correlation is [0.86], and the gap is 4.0 points too.
- The fit is best over long periods. The theory is about the long run.

The table shows the five most recent rows of the decade table; the earlier decades are in the live chart. The correlation and the average gap for all 18 countries are in the book chapter's notes to Fig. 3.

Why is the gap about 4 points and not 3? The quantity theory says π = g_M + g_V − g_Y. Real GDP growth is part of it, and falling velocity adds to it, as in the slides before.

Look at the 2010s (from 2010 to 2020, so with the first burst of money of the pandemic): money grew 7.4 percent and inflation was only 1.7 percent. The gap of almost 6 points is much larger than average. The 2020s reversed it: velocity rose from 1.16 in 2021 to 1.41 in 2025.

## Testing the theory across the world

[Now each point will be one of 165 economies, with averages for 1990 to 2025, on ratio scales. Real GDP grows by about 3% a year. How many economies lie above the line $\pi = g_M - g_Y$: none, a quarter, or half?]

Collect predictions. Remind students what "above the line" means: inflation higher than money growth minus 3 percent. If the quantity theory with constant velocity were exact and every country grew 3 percent a year, every point would sit on the line.

Ask them also to name a country they expect at the top right.

## Across 165 economies, faster money growth means higher inflation

[Data: World Bank, World Development Indicators, broad money growth (`FM.LBL.BMNY.ZG`) and CPI inflation (`FP.CPI.TOTL.ZG`), with gaps from the Global Inflation Database. Inspired by Fig. 8.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: one point per economy, average annual broad-money growth across, average inflation up, both on ratio scales. The line is the quantity theory, π = g_M − g_Y, for the growth rate on the slider. The buttons switch between the textbook's period, 1990–2021, and 1990–2025.

Do live:

1. At g_Y = 3 percent: 42 of 165 economies lie above the line. Brazil, Angola and the Democratic Republic of the Congo sit at the top right, with both rates in the hundreds of percent.
2. Move the slider to 0: the line becomes the 45-degree line, and most economies lie below it, because real GDP grows.
3. Note the bend: on a ratio scale, subtracting g_Y bends the line down a lot at low money growth and hardly at all at high money growth.
4. Hover over Georgia and Venezuela, far above the band: their money averages cover fewer years than their inflation averages (Georgia's money starts after its hyperinflation; Venezuela's stops before it). Not a fair test.

## The economies line up along a rising band

| 1990–2021 | Money growth | Inflation |
|--------------------|:---:|:---:|
| Switzerland | 4.8% | 1.0% |
| Denmark | 4.2% | 1.8% |
| Turkey | 46.8% | 35.3% |
| Argentina | 63.6% | 92.6% |

- The correlation of the logs is [0.85].
- The gap $g_M - \pi$ is almost 6 points in the median economy. This is more than real growth, so velocity fell in many economies.

[Across time and across countries, the quantity theory gets the big picture right.]

The four rows are the textbook's examples; they hold in the 1990–2021 averages. The correlation, the middle half and the median gap are from the book chapter's key numbers. The World Bank now writes "Turkiye" for Turkey. The middle half of economies has money growth of 9.4 to 20.8 percent and inflation of 3.2 to 17.8 percent, and the median gap is 5.6 or 5.8 points, depending on the period.

The fit is about the big differences: between 1 percent and 1,000 percent. Within the dense cloud at the lower left, money growth explains much less. Other things matter there: velocity, real growth, and the period chosen.

Exercise from the book chapter: which value of g_Y puts about half of the economies above the line? It should be close to the median gap.

# Interest rates and deficits

[Act III]

## A loan before the prices rise

[Notebook question 5 · 3 minutes]

[The people of Islandia lend 100 dollars to Harbor Boatworks for one year, at 4 percent. Both sides expect prices to rise by 2 percent. Then prices rise by 8 percent.]

1. **Predict.** Who gains, the lenders or the boatyard? Measured in goods, do the lenders earn 4 percent, lose 4 percent, or lose 6 percent?
2. **Test.** Move the slider **pi** from 2 to 8.
3. **Explain.** Nobody broke the contract. Where did the gain of one side come from?

[**Finished early?** Prices do not rise at all: move **pi** to 0. Who gains now?]

Hint for a quiet room: the lenders get 104 dollars back. What did 100 dollars buy a year ago, and what do 104 dollars buy now?

The next slides give the answer. Collect predictions first.

## The Fisher equation: the nominal rate pays the real return plus inflation

$$1 + R = \frac{1+i}{1+\pi} \quad\Longrightarrow\quad R \approx i - \pi$$

- $i$ is the **nominal** rate, paid in dollars. $R$ is the **real** rate, paid in goods.
- The lenders got $i = 4\%$, and prices rose by 8%. So $R \approx$ [−4%] (exactly −3.7%).
- Lenders know this. They ask for a real return *plus* the inflation that they expect: $i \approx R + \pi^e$.

[Nobody publishes the real rate of a loan. We compute it.]

Compare with the predictions of the room. The 104 dollars of next year buy 104/1.08 = 96.3 dollars of goods at the old prices: a loss of 3.7 percent.

The derivation follows one dollar. Today it buys 1/P_t goods. Saved, it returns 1 + i dollars next year, which buy (1 + i)/P_{t+1} goods. The ratio is the return in goods, 1 + R = (1 + i)/(1 + π). Multiplying out, 1 + i = 1 + R + π + Rπ, and dropping the tiny product Rπ gives the Fisher equation.

In the long run R is the marginal product of capital, and money does not change it. So i* = R + g_M − g_Y, and one more point of money growth adds one point to the nominal rate: with R = 2 percent and 3 percent real growth, money growth of 5 percent gives i* = 4 percent, and 6 percent gives 5 percent (Check 4 of the book chapter).

When inflation is high the shortcut fails: the exact formula is R = (1 + i)/(1 + π) − 1. The slide about Turkey has a case.

## A surprise moves wealth from lenders to borrowers

$$R = R^e - (\pi - \pi^e) = 2 - (8 - 2) = -4$$

- Both sides expected a real rate of $R^e = 2\%$.
- The boatyard gains [6 points], and the lenders lose them: the points of the surprise.
- With 8% inflation in the contract, the rate would have been 10%, and nobody would have lost.
- **Winners:** families with a fixed mortgage, and governments with debts. **Losers:** savers, banks, fixed pensions.

[Inflation that everybody expects does little harm to lenders. A surprise does.]

Lender and borrower set i = R^e + π^e, with the real rate and the inflation that they expect (the letter e). Once the rate is fixed, the real rate that comes out is i − π. Every point of unexpected inflation takes a point of real return from the lender and gives it to the borrower. The numbers are from the book chapter's Check 5.

Those who said that the lenders lose 6 percent mixed up two comparisons: with a year ago they lose 4 percent, and with their plan they lose 6 points.

Unexpected disinflation does the opposite. Finished early: with no inflation the lenders earn 4 percent, 2 points more than planned, and the boatyard pays them.

## Two loans to the government

[Notebook question 6 · 4 minutes]

[In 1980, the United States paid 11.4 percent for a loan of three months. In 1983, it paid only 8.6 percent.]

1. **Predict.** Which lenders earned more in goods, those of 1980 or those of 1983? Was the real rate in 1980 above 5 percent, between 0 and 5, or below zero?
2. **Test.** Run the cell. Point at 1980, and then at 1983.
3. **Explain.** Why did people lend at the rate of 1980? Think of the inflation that they expected.

[**Finished early?** Write **"Japan"** in the place of **"United States"**. What was the real rate there in 1974?]

The rate is the one of Treasury bills, a loan of three months to the government. Remind the room of the first question: what was inflation in the United States in 1980?

The next slides give the answer. Collect predictions first.

## The real rate was negative in the 1970s and in most years since 2008

[Data: Federal Reserve, 3-month Treasury bill rate (`TB3MS`), and BLS CPI (`CPIAUCSL`), via FRED; OECD 3-month rates (`IRS`, `IR3TIB`) and World Bank inflation for the other economies. Inspired by Fig. 8.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the nominal rate is the return on 3-month U.S. Treasury bills, averaged over each year; the real rate is the nominal rate minus CPI inflation. Inflation is hidden at first: click it in the legend. The menu at the top left switches countries.

Do live:

1. The nominal rate peaks at just over 14 percent in 1981, a year after inflation peaked. Ask why a year later (the short-run chapters answer it).
2. The real rate is negative from 1974 to 1980 and sharply negative in 2021–2022: −5.97 percent in 2022.
3. Show inflation in 2009: it was negative, so the real rate was above the nominal rate.
4. Choose Germany: in 1974 its real rate was +2.9 percent, against −3.2 percent in the United States. Choose Turkey: in 2022 a short rate of 14 percent with 72 percent inflation.

Data caveat: for other countries the rate is an interbank rate from the OECD, which in the United States has been 0.6 points above the Treasury-bill rate on average.

## The real rate swings around zero, and it was negative in 23 of 66 years

| United States | 1974 | 1980 | 1983 | 2022 |
|:-------------------|:----:|:----:|:----:|:----:|
| Nominal rate | 7.8% | 11.4% | 8.6% | 2.0% |
| Inflation | 11.0% | 13.5% | 3.2% | 8.0% |
| Real rate | −3.2% | [−2.1%] | [+5.4%] | −6.0% |

- From 1974 to 1980, lenders to the government lost every year. Perhaps they expected less inflation than they got.
- After 1980, inflation fell fast, and lenders gained.

[The highest rates came with the highest inflation, as the Fisher equation says.]

Compare with the predictions of the room. The loan of 1983 paid a lower rate and earned 7.5 points more in goods. In Japan, the real rate of 1974 was −8.7 percent by the shortcut (−7.1 percent exactly).

"Perhaps they expected less inflation" is our reading of the numbers. Nobody asked these lenders. A student may say that savers had nothing better, or that the central bank held the rate down. Both are good answers.

The numbers of Fig. 5: the highest nominal rate was 14.0 percent in 1981, and the real rate was 1.43 percent in 2025. In 2009 prices fell, so the real rate (0.47) was above the nominal rate (0.15). Negative real rates: 1974–1980, 2003–2005, 2008, 2010–2018 and 2020–2022.

One textbook statement does not hold in our data: the textbook says the real rate averages "about 1.5 percent" over the period, but the plotted series averages 0.59 percent over 1960–2022, and 1.31 percent before 2008. Since 2023 the real rate has been positive again.

Can a real rate stay negative? In the long run the real rate equals the marginal product of capital, which cannot be negative. A negative real rate for years means something else is going on: the central bank holding the nominal rate down, or inflation surprising lenders. Both are short-run stories.

## A high interest rate is not a high return

[A savings account paying 14% a year is a great deal.]

[In Turkey in 2022, the rate was 14% and inflation was 72%. The real return was [−34%]: savers lost a third of what their money could buy. A tax on the interest makes it worse.]

The Turkey numbers are from Fig. 5 and the book chapter's Check 4. The shortcut R = i − π gives −58 percent; at rates this high it is poor. The exact formula, (1 + i)/(1 + π) − 1 = 1.14/1.72 − 1, gives −33.7 percent.

The U.S. nominal peak of 14 percent in 1981 is the same lesson in milder form: inflation was also high, so the real return was modest.

The tax point is on the next slide: a tax on nominal interest also taxes the part that only makes up for inflation.

For the policy students: an interest rate is only informative next to the inflation rate. The same holds for wage growth, pension growth or a budget that grows "by 5 percent".

## A tax on interest also taxes inflation

$$(1-\tau)\,i - \pi \;=\; (1-\tau)R - \tau\pi$$

| Tax rate $\tau = 25\%$, real rate $R = 2\%$ | $\pi = 2\%$ | $\pi = 8\%$ |
|:----------------------------------------|:---:|:---:|
| Nominal rate | 4% | 10% |
| Real return after the tax | +1.0% | [−0.5%] |
| Share of the real return that the tax takes | 50% | [125%] |

[Here everybody expected the inflation, and savers still lose. The tax also takes a part of what only makes up for inflation.]

The tax applies to all of i, including the part that only compensates for inflation. The after-tax real return is (1 − τ)R − τπ. As a share of the real return, the tax paid is τ(1 + π/R): 50 percent at 2 percent inflation, 125 percent at 8 percent. Even fully expected inflation then lowers the return to saving.

Work out the second column on the board: the nominal rate is 10, the tax takes 2.5, and 7.5 minus 8 is −0.5.

This slide and the slide on the surprise turn two of the textbook's costs of inflation into numbers. Martin Feldstein argued that the interaction of inflation with taxes discouraged investment in the 1970s.

## Inflation does not hit everyone equally

[Inflation is a general rise in prices, so it hurts everyone in the same way.]

[A surprise moves wealth from lenders, savers, and fixed pensions to borrowers. And very high inflation hurts most those who hold cash, and not the owners of land, houses, or shares.]

The myth looks only at prices. Inflation is also a change in the real value of every contract written in dollars. Whoever owes dollars gains when they lose value; whoever is owed dollars loses.

Who holds cash? Disproportionately poorer households, who have no bank account or few other assets. So the inflation tax is often regressive.

Who gains? Borrowers with fixed-rate debt: homeowners with fixed mortgages, and governments with debt in their own currency.

For the policy students: the distribution of the costs depends on how contracts are written. The policy slides for home ask whether contracts and taxes should be indexed, and whether controls on prices can help.

## The costs of inflation come from surprises and from rules written in dollars

### When inflation is a surprise
- Wealth moves from lenders to borrowers.
- Fixed incomes lose value.
- Banks with old loans at fixed rates can fail.

### Even when it is expected
- Taxes on interest discourage saving.
- Some prices adjust late, so **relative prices** are wrong.
- People lose time: they hold less cash, and shops change their prices.

[Inflation that is steady, known, and part of every contract and every tax would do little harm.]

This is the textbook's list in two columns. The left column needs a surprise; the right column does not.

The bank example: a bank that pays market rates on deposits but holds old fixed-rate loans sees its costs rise with inflation while its income does not. This is the U.S. savings-and-loan problem of the late 1970s and 1980s.

Relative prices matter because they tell people what to produce. If some prices adjust every week and others once a year, inflation makes the slow ones look cheap for a while, and resources go to the wrong uses.

The last line has two old names: shoe-leather costs (more trips to the bank) and menu costs (new price lists). They are small at low inflation and large at high inflation: in a hyperinflation people spend hours a day getting rid of cash.

The takeaway leads to a policy question, on the next slide for home: why not index everything?

## Should contracts and taxes be indexed to inflation?

[Indexing ties a payment to the price level: pensions, wages, bonds, and tax brackets rise with inflation. Should governments index more of them?]

### For indexing
- Surprises no longer move wealth.
- A tax on real interest does not punish saving.
- Indexed bonds show the inflation that markets expect.

### Against, or with care
- Indexed wages pass a supply shock on to all prices.
- With wide indexing, inflation is harder to stop.
- Tax rules in real terms are complex.

Left column. Feldstein (1976, American Economic Review) shows how taxing nominal interest raises the effective tax on capital income when inflation rises, and argues for indexing the tax base. Shiller (1997, Brookings Papers on Economic Activity) documents how little indexation people choose for themselves and calls it a puzzle. Campbell and Shiller (1996, NBER Macroeconomics Annual) score the case for inflation-indexed government bonds: they protect savers and let economists read expected inflation from the gap between nominal and indexed yields. The U.S. Treasury now issues such bonds (TIPS), and Social Security benefits rise automatically with the CPI.

Right column. Gray (1976, Journal of Monetary Economics) shows that wage indexation shields the economy from monetary shocks but amplifies real shocks such as an oil-price rise. Economies with near-universal indexing, such as Brazil and Israel before their stabilizations, found that indexing kept yesterday's inflation in today's prices and made it hard to stop.

Ask the policy students: which payments in your country are indexed? Pensions? The minimum wage? Tax brackets? Who loses from the ones that are not?

## Can price controls stop inflation?

[In August 1971, President Nixon froze wages and prices in the United States. Can a government stop inflation by forbidding prices to rise?]

### What happened
- Inflation slowed while the freeze lasted.
- Controls came back in 1973, with shortages and lines for gasoline.
- Prices jumped when the controls ended in 1974.

### The lesson of the model
- Controls treat a symptom. With $\pi^* = \bar{g}_M - \bar{g}_Y$, the cause is money growth.
- When controls end, inflation returns.
- Frozen prices do not show what is scarce.

The story is the textbook's case study. Blinder and Newton (1981, Journal of Monetary Economics) estimate that the 1971–1974 controls held the price level down while they were in force and that the effect was largely undone after decontrol. Rockoff (1984, Drastic Measures, Cambridge University Press) reviews the history of U.S. wage and price controls, including the two world wars, and finds the same pattern of temporary success when the underlying money growth is not addressed.

The stabilization plans of the 1980s in Argentina (the Austral plan) and Brazil (the Cruzado plan) froze prices without fixing the budget, and inflation soon came back. Israel's plan of the same decade also used temporary controls, but together with a large cut in the deficit, and it lasted. The difference is the subject of the next slide, the budget of the government.

For the policy students: today's version of the question is price caps on energy or rents. The same trade-off applies: a cap can protect households from a spike, but it blunts the price signal that brings new supply.

## The government budget constraint: spending is paid by taxes, borrowing or new money

$$\underset{\text{spending}}{G} \;=\; \underset{\text{taxes}}{T} \;+\; \underset{\text{new debt}}{\Delta B} \;+\; \underset{\text{new money}}{\Delta M}$$

- Spending is 25% of GDP, taxes 20%, and new debt 2%. So new money must pay [3% of GDP].
- This revenue is called **seigniorage**, or the **inflation tax**. Everyone who holds money pays it.
- If lenders say no, new money must pay all of the 5%.

[A government that cannot tax or borrow has one source left: the printing press.]

The numbers come from the book chapter's budget-constraint cell. Solving for the new money: ΔM = G − T − ΔB.

Why is new money a tax? When the government doubles the money supply and spends the new half, the price level doubles. The currency people already held now buys half as much. They paid for the government's spending through the fall in the value of their cash. A 200-dollar holding buys what 100 dollars bought before.

Who escapes it? People who hold their wealth in land, houses or shares: those prices rise with the others.

This is Sargent's point: if the root cause of high inflation is money growth, the root cause of fast money growth is usually a government budget that cannot be balanced any other way.

## A deficit paid with new money

[Notebook question 7 · 4 minutes]

[Nobody lends to the government of Islandia. It pays a deficit of 3 percent of GDP with new money, and inflation is 52 percent. Then the deficit doubles.]

1. **Predict.** What is inflation now: about 75, 100, or 250 percent a year?
2. **Test.** Move the slider **sigma** from 3 to 6.
3. **Explain.** The graph has a line with the name *ceiling*. What does it mean for a government that needs even more?

[**Finished early?** People spend this money faster: move **V** from 12 to 16. What happens to inflation?]

The slider sigma (the letter σ) is the deficit that new money pays, as a share of GDP. Real GDP grows by 3 percent a year. Money here means cash, the money that the government itself makes.

The next slides give the answer. Collect predictions first.

## Twice the deficit costs almost five times the inflation

| Deficit paid with new money, % of GDP | 3% | 5% | 6% | 8% | 8.33% |
|:----------------------------------------|:---:|:---:|:---:|:---:|:---:|
| Money growth a year | 56% | 150% | 257% | 2,400% | not possible |
| Inflation a year | 52% | 143% | [247%] | 2,327% | not possible |

- A dollar of cash is spent 12 times a year. So all the cash is 1/12 of GDP: [8.3%].
- New money cannot buy more than this.

[Near the ceiling, a little more deficit makes prices explode.]

Compare with the predictions of the room. The natural guess is 100, twice the inflation for twice the deficit.

The formula is on the slide for home that follows. New money as a share of GDP is g/((1 + g)V). Solve it for money growth: g = σV/(1 − σV). With σ = 6 percent and V = 12, σV is 0.72, and g = 0.72/0.28 = 257 percent. Inflation is 3.57/1.03 − 1 = 247 percent, with real growth of 3 percent.

Finished early: with V = 16 and a deficit of 6 percent, inflation is 2,327 percent. The ceiling falls to 1/16 = 6.25 percent of GDP. When people run away from money, the tax brings less, and the government prints faster. This is why hyperinflations explode.

Velocity is 12 for cash alone in the United States. The 2 of the second act was for all the money of Islandia, bank deposits included. In other countries it is different, so the ceiling is too.

## The printing press raises little, and it has a ceiling

$$\frac{\Delta M}{PY} = \frac{\bar{g}_M}{(1+\bar{g}_M)\,\bar{V}} \approx \frac{\pi^* + \bar{g}_Y}{\bar{V}}$$

| Money growth | Seigniorage, % of GDP |
|----------------|:---:|
| 5% | 0.40 |
| 100% | 4.17 |
| 1,000% | 7.58 |
| 10,000% | 8.25 |
| ceiling $1/\bar{V}$ | [8.33] |

- With 2% inflation and 3% growth, new money pays for about 0.4% of GDP.
- In the United States, new cash was 0.40% of GDP in 1975, and 0.96% at most, in 2020.
- So the Great Inflation did not come from an empty budget.

The formula divides new money by nominal GDP and uses the quantity equation, M = PY/V. Here money means currency, the money the government itself issues; for the United States its velocity is about 12.

The table is the book chapter's Check 7. Even 10,000 percent money growth raises less than the ceiling of 1/V = 8.33 percent of GDP, because g/(1 + g) is always below 1. In practice the ceiling is lower: in a hyperinflation people flee from money, velocity rises, and the base of the tax shrinks.

The slide before turns the formula around: g_M = σV/(1 − σV). With σ = 5 percent and V = 12 this gives 0.6/0.4 = 150 percent money growth.

The U.S. numbers are new currency each year as a share of GDP, from the book chapter (1975: 0.40, 1980: 0.38, 2000: 0.34, 2020: 0.96, 2025: 0.15). Even the Great Inflation raised very little, which is why the textbook says the fiscal story does not explain the U.S. 1970s.

## In 1984, the state of Bolivia spent 26 percent of GDP and collected 3 percent

| Bolivia | Revenue | Spending | Inflation |
|:----------|:---:|:---:|:---:|
| 1984 | [3%] of GDP | 26% of GDP | 1,281% |
| 1985 | 11% | 19% | [11,750%] |
| 1987 | 15% | 22% | 15% |

- The gap of 1984 was 23% of GDP. In our model, new money can pay only 8%.
- In 1987 the revenue was 15% of GDP, and inflation was down to 15%.

[Behind very high inflation there is often an empty budget. When the budget heals, the inflation can end.]

[Data: IMF, World Economic Outlook, October 2026 (all levels of government); World Bank, World Development Indicators (yearly average inflation). Rough estimates.]

Read only the row of 1984 first, and ask what happens next. Then show the row of 1985.

The numbers are from the World Economic Outlook of the IMF and from the World Bank, through the library of the class notebook: pm.facts.government_revenue_and_spending("Bolivia", start=1981) and pm.facts.inflation("Bolivia", start=1981). They cover all levels of government. Old numbers like these are rough, because GDP in money terms is hard to measure when prices rise every day. The years between: 1986 had revenue of 17 percent, spending of 20 percent, and inflation of 276 percent. The data begin in 1981 with a revenue of 33 percent, and in 1982 it is 8 percent. Such a jump can come from a change in what is counted, so the slide begins later.

The ceiling of 8.3 percent uses V = 12, the number of the United States, so compare only the size. These data do not say how the rest of the gap of 1984 was paid. In 1987 the state still had a deficit of 7 percent of GDP, with an inflation of only 15 percent. So a deficit does not have to become money: the state can also borrow.

A student may ask why inflation was highest in 1985, when the gap was already smaller, 9 percent of GDP. The last part of question 7 has one answer of the model: when people spend money faster, the same deficit needs more inflation.

Ask: why can the revenue fall when inflation is fast? (Taxes are paid weeks or months after the sale. In that time the money loses most of its value.) So causation goes both ways: an empty budget makes inflation, and inflation empties the budget.

This is one country and three years, and not a proof. The notes of the next core slide have a study of four other cases (Sargent 1982).

## Hyperinflations

[A hyperinflation is inflation above about 500% a year. How high can it go? And does it fade slowly over decades, or end within a few years?]

Ask students to guess the highest annual rate they think a country has had since 1960, and how long a hyperinflation typically lasts.

Remind them of the arithmetic of the last question: a deficit close to the ceiling needs ever faster money growth.

## Hyperinflations reach thousands of percent, and they end within a few years

[Data: World Bank, WDI CPI inflation, via FRED (`FPCPITOTLZGARG`, `FPCPITOTLZGBRA`, `FPCPITOTLZGRUS`); World Bank Global Inflation Database (Ha, Kose and Ohnsorge 2023). Inspired by Fig. 8.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: annual CPI inflation in percent for Argentina, Brazil and Russia. The dashed line marks 500 percent, the usual threshold of a hyperinflation. The buttons switch between a linear and a ratio scale.

Do live:

1. Linear scale: Argentina peaks at 3,080 percent in 1989, Brazil at 2,948 percent in 1990 and again in 1993–1994. Russia's series starts at 874 percent in 1993.
2. Each ended within a few years: Argentina was below 25 percent by 1992 and below 5 percent by 1994; Brazil below 5 percent by 1998.
3. Switch to the ratio scale: Argentina's inflation climbed again in the 2010s and 2020s, to 220 percent in 2024.
4. Click Ukraine in the legend: 4,735 percent in 1993, below 25 percent by 1997. Bolivia: 11,750 percent in 1985.

Data caveat: the ratio scale cannot show zero or negative rates, so Argentina's deflation of 2001 leaves a gap. Zimbabwe's official numbers for 2001–2008 are unusable (they show prices falling 73 percent in 2007), and the book chapter drops them.

## Hyperinflations end fast, but high inflation tends to come back

| Country | Peak | Year |
|----------------|:---:|:---:|
| Nicaragua | 13,110% | 1987 |
| Bolivia | 11,750% | 1985 |
| Peru | 7,482% | 1990 |
| Argentina | [3,080%] | 1989 |
| Brazil | 2,948% | 1990 |
| Russia | 874% | 1993 |

- A **hyperinflation** is inflation above about 500% a year. [31 economies] have had one since 1960.
- It ends when money growth falls. This needs a new budget.
- And everyone who sets prices must believe it.

[Argentina was back at 220% in 2024, 35 years after its peak.]

Peaks are from the chart's data; Ukraine had 4,735 percent in 1993. Russia's series starts in 1993. Most of the 31 economies are in Latin America and the former Soviet bloc. The count of 31 economies is from the book chapter's cleaned panel.

The quantity theory says a hyperinflation ends when money growth falls. The budget constraint says money growth can fall only if spending falls, taxes rise or lending resumes. Sargent (1982, "The Ends of Four Big Inflations") studied Austria, Hungary, Poland and Germany after World War I: each ended abruptly once a credible fiscal reform and an independent central bank were in place.

The second difficulty is coordination. If everyone expects high inflation, firms raise prices and workers demand raises in anticipation, and inflation continues. Everyone has to be convinced at once that it will stop.

Both difficulties explain why high inflation recurs: Argentina had high inflation for decades.

## Inflation in Venezuela after 2016

[In 2016, inflation in Venezuela was 255%: very high, but not yet a hyperinflation. What came next?]

The textbook's chart ended in 2016, when its author wrote that reports suggested a hyperinflation was under way. Ask students to guess the peak.

Ask also: Mexico and Nigeria had high inflation too. Did they ever reach 500 percent?

## Inflation in Venezuela exploded after 2016

[Data: World Bank, WDI CPI inflation, via FRED (`FPCPITOTLZGMEX`, `FPCPITOTLZGNGA`, `FPCPITOTLZGVEN`); Venezuela after 2016 from the World Bank Global Inflation Database. Inspired by Fig. 8.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: annual inflation of Mexico, Nigeria and Venezuela, starting on a ratio scale because Venezuela's peak would flatten the others on a linear one. The dashed line is 500 percent.

Do live:

1. Venezuela crosses 500 percent in 2018 and stays above it until 2021: 65,374 percent in 2018, 19,906 in 2019, 2,355 in 2020, 1,589 in 2021. By 2024 it was down to 49 percent.
2. Mexico peaked at 132 percent in 1987, Nigeria at 73 percent in 1995: high inflation, never a hyperinflation, and both came down within a few years.
3. Click Turkey: above 25 percent in most years from the late 1970s to 2003, a peak of 105 percent in 1994, and never a hyperinflation.

Data caveat: Nigeria's few years of falling prices (1963, 1967 and 1968) cannot be drawn on a ratio scale and leave gaps.

## Venezuela had a hyperinflation from 2018 to 2021

| Venezuela | Inflation |
|----------|:---:|
| 2016 | 255% |
| 2017 | 438% |
| 2018 | [65,374%] |
| 2019 | 19,906% |
| 2020 | 2,355% |
| 2021 | 1,589% |
| 2022 | 201% |
| 2024 | 49% |

- Four years above 500%. In 2024, inflation was still 49%.
- Mexico (132% in 1987) and Nigeria (73% in 1995) had high inflation, but no hyperinflation.
- Public revenue fell from 28% of GDP in 2010 to 16% in 2017, and spending was 42%. New money can fill such a gap.

All numbers come from the book chapter's key numbers for Fig. 7.

Earlier chapters warned about the GDP numbers of Venezuela. These inflation numbers are not an error of the data.

The textbook was right that a hyperinflation was under way. The fiscal story fits. The budget numbers are estimates of the IMF (World Economic Outlook, through the library of the class notebook), for all levels of government. The usual explanation has two more parts, less income from oil and no new loans from abroad. This deck has no data on them.

The comparison with Mexico and Nigeria: high inflation is common, hyperinflation rare. What separates them is whether the government keeps some access to taxes and borrowing.

## High inflation without a hyperinflation

[How many economies have had inflation of more than 100% in some year but never crossed 500%?]

Ask for a guess, then reveal the bar chart. Ask students to name any country they expect on it.

## 22 economies had peaks between 100% and 500%

[Data: World Bank, WDI CPI inflation (`FP.CPI.TOTL.ZG`) and Global Inflation Database, 1960–2025 (Zimbabwe 2001–2008 dropped). Our chart, from the data behind Fig. 8.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: one bar per economy, the highest annual inflation rate it reached since 1960, for the economies whose peak lies between 100 and 500 percent.

Do live: hover over Lebanon (487 percent, the highest), Viet Nam (454), Iraq (449), Israel (373), Mexico (132) and Turkey (105, the second lowest).

Ask: what do these countries have in common? Wars (Iraq, South Sudan), transitions from planned economies (Viet Nam, Laos, Mongolia, Romania, Albania), debt crises (Mexico, Uruguay, Ghana), and financial collapse (Lebanon). Most also had large budget deficits at the time.

## High inflation can last for decades without exploding

| Economy | Highest inflation |
|----------------|:---:|
| Lebanon | 487% |
| Viet Nam | 454% |
| Iraq | 449% |
| Israel | 373% |
| Mexico | 132% |
| Turkey | 105% |

- Turkey stayed above 25% in most years from the late 1970s to 2003, with a peak of 105% in 1994.
- After its peak, Israel cut the budget and changed its monetary policy together. Inflation stayed low.
- High inflation is common. A hyperinflation needs a budget with no other way out.

Peaks are from the chart's data; Turkey's history from the book chapter's notes to Fig. 7.

The difference between high inflation and hyperinflation is a matter of degree, not of kind. The quantity theory works the same way at 100 and at 10,000 percent. What makes the extreme cases explode is the seigniorage ceiling: as people hold less money, the government needs ever faster money growth for the same revenue.

Israel is the counterexample to the "controls never work" lesson: its stabilization plan used temporary price controls together with a large fiscal adjustment and a fixed exchange rate, and inflation stayed down.

## Should central banks be independent of the government?

[Every government is tempted to print money to pay its bills. Should the central bank be free from the orders of the treasury?]

### The case for independence
- Nobody can order the bank to print.
- So people believe in low inflation.
- In rich countries, more independence went with lower inflation.

### Its limits
- Politicians choose the head of the bank.
- If deficits last, the pressure on the bank grows.
- Who controls officials whom nobody elected?

Left column. Kydland and Prescott (1977, Journal of Political Economy) and Barro and Gordon (1983, Journal of Monetary Economics) show why a policymaker with discretion ends up with too much inflation: the time-inconsistency problem. Rogoff (1985, Quarterly Journal of Economics) proposes delegating policy to a "conservative" central banker. Alesina and Summers (1993, Journal of Money, Credit and Banking) find that rich countries with more independent central banks had lower and more stable inflation, with no cost in growth. Cukierman, Webb and Neyapti (1992, World Bank Economic Review) build an index of legal independence and find that in developing countries the turnover of central bank governors matters more than the law on paper.

Right column. Sargent and Wallace (1981, Federal Reserve Bank of Minneapolis Quarterly Review) show that if the fiscal authority does not adjust, a tight central bank only postpones inflation: "some unpleasant monetarist arithmetic". Posen (1995, NBER Macroeconomics Annual) argues that the link between independence and low inflation partly reflects the political support for low inflation that produces both.

In the euro area the separation is sharper still: national governments tax and spend, and a multinational central bank sets monetary policy.

Ask the policy students: what should a central bank do if the government it depends on cannot pay its debts?

## "Velocity is not constant, so the quantity theory is useless"

[A skeptic says: "In the United States, velocity fell from 2.18 in 1997 to 1.16 in 2021. From 2010 to 2020 money grew by 7.4% a year, and inflation was 1.7%. This theory cannot guide a central bank."]

[Reply: this is right when inflation is low. But velocity usually moves by a few percent a year, and money growth differs by hundreds. Across 165 economies the correlation is [0.85]. Velocity explains the gap, not the slope.]

Take the objection seriously: it is right about low-inflation economies in the short and medium run. Central banks stopped targeting money growth in the 1980s and 1990s for exactly this reason, and today they set interest rates instead (Chapter 12).

The reply in three parts. First, scale: the quantity theory is a theory of large and lasting differences, and those are dominated by money growth. Lucas (1980, American Economic Review) shows that once short-run noise is filtered out, U.S. inflation moves one for one with money growth. McCandless and Weber (1995, Federal Reserve Bank of Minneapolis Quarterly Review) find a correlation close to one between long-run money growth and inflation across a large sample of countries. Second, the gap: velocity changes shift the points off the line by roughly the same amount, as the 4-point U.S. gap shows; they do not remove the slope. Third, the limits: Teles, Uhlig and Valle e Azevedo (2016, Economic Journal) find that the one-for-one relation is strong in high-inflation periods and weaker when inflation is low and stable, which is what the theory with drifting velocity predicts.

Ask: in which countries would you trust the quantity theory most for a forecast? (Those with high and variable money growth.)

## Two minutes about inflation in one country

[Notebook question 8 · to present after class · 4 minutes]

[Tell the story of inflation in one country, with one graph and one number.]

1. **Choose.** Take one country, and write what you expect: when was its inflation highest, and did money grow fast in the same years?
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** Keep one graph. Write the fact, the number, and what you do not know yet.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. If one year hides all the others, change the year in the first cell, for example to 1992. The countries of the euro have no numbers of their own for money, so the second cell does not work for them.

This question has no answer in the slides. Every student brings a different one.

## Back to Venezuela: each part of this class explains a piece

- **The number:** prices in 2018 were 655 times those of 2017. They doubled about every [39 days].
- **The money:** if real GDP falls by a fifth, prices rise only by a quarter. The rest needs more money, or faster spending.
- **The budget:** in 2017, the state collected 16% of GDP and spent [42%]. The gap was three times the ceiling of our model.

[The theory explains why prices can explode, and not when it ends.]

[Data: World Bank, Global Inflation Database (yearly averages); IMF, World Economic Outlook, October 2026 (estimates).]

Return to the number of the first slide and to the explanations on the board. Ask one student to explain it now with the three acts, in three sentences.

Act I: 65,374 percent is a factor of 654.7. The number of doublings is ln(654.7)/ln(2) = 9.36, and 365/9.36 = 39 days.

Act II: P = MV/Y. If Y falls by 20 percent, P rises by 1/0.8 = 1.25, so by a quarter. The fall of a fifth is an example, and it is close to the estimate for 2018 in the library (19.6 percent, pm.facts.real_output("Venezuela")), but the GDP numbers of Venezuela are weak, as earlier chapters said. The data that we use have no money growth for these years.

Act III: revenue 16.4 percent and spending 42.1 percent of GDP in 2017, a gap of 25.7 points (IMF, World Economic Outlook, through the library: pm.facts.government_revenue_and_spending("Venezuela")). In 2010 the revenue was still 27.6 percent. The ceiling of 8.3 percent uses V = 12, the number of the United States. For Venezuela we do not know V, so compare the size and not the decimals.

Inflation was still 49 percent in 2024. Ask: what would have to change in the budget so that it stays low?

## What to remember from this chapter

- **Inflation** is the growth rate of the price level. What a fixed sum still buys is the ratio of two price levels.
- **The quantity theory:** $\pi^* = \bar{g}_M - \bar{g}_Y$ in the long run. When velocity changes, it adds $g_V$.
- **The Fisher equation:** $R \approx i - \pi$. A surprise helps those who owe, and hurts those who lend.
- **The budget:** $G = T + \Delta B + \Delta M$. Very high inflation comes from governments that cannot tax or borrow.

Ask each student to write one sentence answering the opening question: what makes prices rise, and why do some countries let inflation explode? A good answer: in the long run prices rise when money grows faster than output, and governments let money grow fast when they cannot pay their bills any other way.

For the policy students, three habits: compare every interest rate and growth rate with inflation; ask who holds the contracts written in dollars; and ask how a government pays for its spending.

##

Walk the three branches of the mind map in about a minute each: measuring inflation (cyan), money and prices (lavender), interest rates and deficits (green). Click the image to zoom in.

## In the long run, inflation is money growth beyond real growth, and very high inflation is a budget problem

[Next: Chapter 9, An Introduction to the Short Run]

This chapter completes the long run. Chapters 3 to 7 explained real variables; this one added the price level and showed that, in the long run, money changes only nominal values.

Chapter 9 starts the short run, where prices adjust slowly, money is no longer neutral, and the negative real rates and the Great Inflation of this chapter get their explanation.

## Sources: data and models

- **Figs. 1 and 2, inflation in the United States and the world.** U.S. Bureau of Labor Statistics, [`CPIAUCSL`](https://fred.stlouisfed.org/series/CPIAUCSL), via FRED; [World Bank, World Development Indicators](https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG) (`FP.CPI.TOTL.ZG`); [World Bank Global Inflation Database](https://www.worldbank.org/en/research/brief/inflation-database) (Ha, J., M. A. Kose and F. Ohnsorge (2023), *Journal of International Money and Finance* 137); World Bank country groups; OECD members. Table 8.1: [MeasuringWorth](https://www.measuringworth.com/datasets/uscpi/), Officer and Williamson. Inspired by Figs. 8.1 and 8.2 and Table 8.1 in Jones (2024).
- **Figs. 3 and 4, money and inflation; velocity; Table 8.2.** [Jordà–Schularick–Taylor Macrohistory Database](https://www.macrohistory.net/database/), release 6 (Jordà, Ò., M. Schularick and A. M. Taylor (2017), *NBER Macroeconomics Annual* 31); Federal Reserve, [`M2NS`](https://fred.stlouisfed.org/series/M2NS), [`M2SL`](https://fred.stlouisfed.org/series/M2SL) and the H.6 release; BEA, [`GDPA`](https://fred.stlouisfed.org/series/GDPA); World Bank, broad money growth (`FM.LBL.BMNY.ZG`). Inspired by Figs. 8.3 and 8.4 and Table 8.2 in Jones (2024).
- **Fig. 5, interest rates.** Federal Reserve, [`TB3MS`](https://fred.stlouisfed.org/series/TB3MS), via FRED; [OECD Data Explorer](https://data-explorer.oecd.org/), short-term interest rates (`IRS`, `IR3TIB`). Inspired by Fig. 8.5 in Jones (2024).
- **Figs. 6 and 7, high inflation and hyperinflation.** World Bank WDI via FRED ([`FPCPITOTLZGARG`](https://fred.stlouisfed.org/series/FPCPITOTLZGARG), [`FPCPITOTLZGBRA`](https://fred.stlouisfed.org/series/FPCPITOTLZGBRA), [`FPCPITOTLZGRUS`](https://fred.stlouisfed.org/series/FPCPITOTLZGRUS), [`FPCPITOTLZGMEX`](https://fred.stlouisfed.org/series/FPCPITOTLZGMEX), [`FPCPITOTLZGNGA`](https://fred.stlouisfed.org/series/FPCPITOTLZGNGA), [`FPCPITOTLZGVEN`](https://fred.stlouisfed.org/series/FPCPITOTLZGVEN)) and the Global Inflation Database. Inspired by Figs. 8.6 and 8.7 in Jones (2024).
- **Tables from the class notebook.** The oil shocks, pensions, the Philippines, and the budgets of Bolivia and Venezuela: World Bank, World Development Indicators; International Monetary Fund, World Economic Outlook, October 2026; both through the library `pymacro102` 0.8.0.
- **Models.** The quantity theory, the Fisher equation, the costs of inflation and the government budget constraint follow Sections 8.2 to 8.5 of Jones (2024); the who-gains block and the seigniorage formulas are the book chapter's own.
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton.
- **Book chapter, with the data, code and every figure.** [Intermediate Macroeconomics: An Interactive Python Approach, Chapter 8](https://quarcs-lab.github.io/macro102-site/notebooks/ch08-inflation.html).

## Sources: research cited

- **The quantity theory and velocity.** Friedman, M. (1968), *Dollars and Deficits*, Prentice Hall; Lucas, R. E. (1980), *American Economic Review* 70(5); McCandless, G. and W. Weber (1995), *Federal Reserve Bank of Minneapolis Quarterly Review* 19(3); Teles, P., H. Uhlig and J. Valle e Azevedo (2016), *Economic Journal* 126(591).
- **Costs of inflation and indexing.** Feldstein, M. (1976), *American Economic Review* 66(5); Gray, J. A. (1976), *Journal of Monetary Economics* 2(2); Campbell, J. and R. Shiller (1996), *NBER Macroeconomics Annual* 11; Shiller, R. (1997), *Brookings Papers on Economic Activity* 1997(1).
- **Price controls.** Blinder, A. and W. Newton (1981), *Journal of Monetary Economics* 8(1); Rockoff, H. (1984), *Drastic Measures: A History of Wage and Price Controls in the United States*, Cambridge University Press.
- **Fiscal causes, hyperinflation and central banks.** Sargent, T. (1982), "The Ends of Four Big Inflations", in R. Hall (ed.), *Inflation: Causes and Effects*, University of Chicago Press; Sargent, T. and N. Wallace (1981), *Federal Reserve Bank of Minneapolis Quarterly Review* 5(3); Kydland, F. and E. Prescott (1977), *Journal of Political Economy* 85(3); Barro, R. and D. Gordon (1983), *Journal of Monetary Economics* 12(1); Rogoff, K. (1985), *Quarterly Journal of Economics* 100(4); Cukierman, A., S. Webb and B. Neyapti (1992), *World Bank Economic Review* 6(3); Alesina, A. and L. Summers (1993), *Journal of Money, Credit and Banking* 25(2); Posen, A. (1995), *NBER Macroeconomics Annual* 10.

## Three questions that the book answers

1. A family borrowed 300,000 dollars at 3 percent in 2021. How much of this debt did the inflation of the next three years take away? (Practice problem 2)
2. Should central banks aim for inflation of 4 percent, and not of 2 percent? (Practice problem 3)
3. People run away from money when prices rise fast. How much can the printing press then raise at most? (Practice problem 10)

[Read and run Chapter 8 online](https://quarcs-lab.github.io/macro102-site/notebooks/ch08-inflation.html). Each problem has a hint and a solution.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions.
