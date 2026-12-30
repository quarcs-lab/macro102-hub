# Lecture slides: 17. Investment

The deck: https://quarcs-lab.github.io/macro102-site/slides/ch17/

## Buyers of U.S. shares pay 40.7 years of earnings, close to the record of 1999

[40.7]
[Price of U.S. shares in October 2026, divided by the average yearly earnings of the ten years before. The average since 1881 is 17.8.]

[Is this a bubble, or are the buyers right? One equation helps with the answer. A boat builder uses the same one before it buys a machine.]

Ask the room: who owns shares, directly or through a pension fund? Would you pay 40 years of earnings? What would make this price reasonable? Leave two or three answers on the board. The class comes back to the number before the end.

The number is the last observation of Fig. 3 in the chapter: Robert Shiller's cyclically adjusted price-earnings ratio, the S&P 500 price index divided by the average real earnings of the previous ten years. In October 2026 it was 40.7. The record, 44.2, was set in December 1999, at the top of the dot-com boom. The average over all months since 1881 is 17.8.

Earnings are the profits of a firm after its costs. The thread of the chapter: one tool, the arbitrage equation, prices a machine, a share, and a house.

## Today: three questions

- **Why does investment swing so much?** Its three parts, in the United States and in other countries.
- **How much capital does a firm want?** The interest rate, the price of machines, and the tax on profits.
- **What are shares and houses worth?** What buyers believe about the future, and what policy can do.

These are the three acts of the deck and the three branches of the mind map on the title slide.

Do not give the results yet. The idea behind all three acts: every investment must earn what the bank pays.

Connections: Chapter 4 had the rule MPK = R; Chapter 5 took the investment rate as given; Chapter 10 showed that recessions are largely investment slumps. This chapter explains the investment rate and adds finance.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch17/ch17-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/ch17-investment.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch17/ch17-class-notebook.ipynb", "sections": {"cost": ["Investment and the user cost of capital", "investment-and-the-user-cost-of-capital"], "firm": ["How much should a firm invest?", "fig.-1-how-much-should-a-firm-invest"], "taxcost": ["Taxes and the user cost", "taxes-and-the-user-cost"], "tax": ["An increase in the corporate income tax", "fig.-2-an-increase-in-the-corporate-income-tax"], "rates": ["Corporate taxes across countries", "key-numbers-table-17.1-corporate-taxes-across-countries"], "desired": ["From desired capital to investment", "from-desired-capital-to-investment"], "share": ["The stock market: pricing a share", "the-stock-market-pricing-a-share"], "ratio": ["The price-earnings ratio in the stock market", "fig.-3-the-price-earnings-ratio-in-the-stock-market"], "q": ["The stock market and investment", "tobins-q-the-stock-market-and-investment"], "house": ["The arbitrage equation for a house", "housing-the-arbitrage-equation-for-a-house"], "leverage": ["House prices and leverage", "key-numbers-house-prices-and-leverage"], "parts": ["Components of private investment", "fig.-4-components-of-private-investment-as-a-share-of-gdp"], "slumps": ["Which part of investment falls in a recession?", "key-numbers-which-part-of-investment-falls-in-a-recession"], "world": ["Investment in 35 countries", "beyond-the-united-states-investment-in-35-countries"], "problems": ["Practice problems", "practice-problems"], "end": ["Concluding remarks", "concluding-remarks"]}};

# Investment swings

[Act I]

## In macroeconomics, investment means new capital, not buying shares

["I put my savings into shares, so investment went up."]

[A share that you buy was owned by somebody else before. Nothing new was built. In the national accounts, investment is spending on **new** capital.]

"Invest" has many meanings: in ideas, in schooling, in a stock. In the national accounts (Chapter 2) it means the accumulation of physical capital. Buying shares is saving; it becomes investment only if a firm uses the money to buy new capital.

The two meanings are not unrelated, and that is the point of the chapter: the same arbitrage argument prices a machine and a share, and Tobin's q, in Act III, links the stock market to the purchase of machines.

## Private investment has three parts

| Part | What it is | Average share of GDP |
|:---------------------------|:----------------------------------|:------------------:|
| **Business investment** | buildings, machines, software, research | 13.1% |
| **Housing** | new houses and apartments | 4.3% |
| **Inventories** | goods that firms made and did not sell yet | 0.3% |

[Together, private investment is about 18% of GDP in the United States, on average since 1975.]

Fix the words before the first question. The graph of the class notebook says "Buildings and machines", "Houses", and "Changes of stocks". The figures of the book say "Nonresidential fixed", "Residential", and "Inventories". They are the same three parts.

For inventories, investment is the change: goods in the store room at the end of the year minus goods at the beginning. This is why the third part can be negative, and the first two cannot.

The averages are for 1975 to 2025, the data of Fig. 4. The total is 17.8 percent, and the three parts are rounded. Software and research count as capital, because firms use them for years.

## Two recessions in the United States

[Notebook question 1 · 4 minutes]

[U.S. private investment fell by about 2 points of GDP from 2000 to 2002, and by about 6 points from 2006 to 2009.]

1. **Predict.** Which part fell the most in each recession: buildings and machines, houses, or stocks of goods (inventories)?
2. **Test.** Run the cell. Read each line in 2000 and in 2002. Then do the same for 2006 and 2009.
3. **Explain.** Think of the years just before each recession. What had people bought too much of?

[**Finished early?** Compare 1979 with 1982, when interest rates were very high. Which part fell then?]

Point at the line "Changes of stocks": these are goods that firms made and did not sell yet. Many students remember the housing crisis and give the same answer twice. Do not correct them before they run the cell.

The next slides give the answer. Collect predictions first.

## Investment averages 17.8% of GDP and drops in every recession

[Data: BEA, NIPA Tables 1.1.5 and 1.1.10, via FRED ([`GPDIA`](https://fred.stlouisfed.org/series/GPDIA), [`PNFIA`](https://fred.stlouisfed.org/series/PNFIA), [`PRFIA`](https://fred.stlouisfed.org/series/PRFIA), [`CBIA`](https://fred.stlouisfed.org/series/CBIA), [`GDPA`](https://fred.stlouisfed.org/series/GDPA), [`A006RE1Q156NBEA`](https://fred.stlouisfed.org/series/A006RE1Q156NBEA), [`A011RE1Q156NBEA`](https://fred.stlouisfed.org/series/A011RE1Q156NBEA)); NBER recessions ([`USREC`](https://fred.stlouisfed.org/series/USREC)). Chart inspired by Fig. 17.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: each line is a share of U.S. GDP in percent, from 1975 to 2025. Total private investment on top, then nonresidential fixed (business) investment, residential investment (housing) and inventory investment, which is small and crosses zero. Shaded bands are NBER recessions.

Do live:

1. Students have just seen these lines in their notebook. Point only at the total: about 20 percent of GDP at its peaks, near 13 percent in 2009.
2. Click "Nonresidential fixed" in the legend to hide it, and look at housing alone: the hill of the early 2000s and the cliff after 2006.
3. Look at inventories in each shaded band: below zero almost every time.
4. Move the slider to "quarterly": the quarterly total fell to 12.7 percent of GDP in 2009Q3. That is the textbook's "less than 13 percent"; the annual value is 13.3.

Data caveat: shares of nominal GDP, so they mix quantities and relative prices. Equipment, especially computers, got cheaper over time.

## Every recession hits a different part of investment

| Change of the share in GDP, in points | Total | Business | Housing | Inventories |
|:--------------------------------------------|:------:|:------:|:------:|:------:|
| 1979 to 1982: high interest rates | −3.2 | +0.3 | [−2.3] | −1.1 |
| 2000 to 2002: the end of the internet boom | −2.2 | [−2.2] | +0.4 | −0.4 |
| 2006 to 2009: the end of the housing boom | −6.2 | −1.3 | [−3.4] | −1.5 |
| 2019 to 2020: the pandemic | −0.5 | −0.5 | +0.5 | −0.5 |

[The boom before a recession can tell which part falls: machines in 2000, houses in 2006.]

Compare with the predictions of the room: business investment in the first recession of the question, housing in the second. The first row is for the students who finished early.

The chapter computes, for four recessions, how much each part changed from the year before the recession to its worst year, in percentage points of GDP. "Business" is nonresidential fixed investment.

Read the rows:

- Early 1980s: the Volcker disinflation pushed mortgage rates to record highs; housing fell 2.31 points while business investment even rose a little.
- 2000–02: business investment collapsed with the internet boom; housing grew.
- 2006–09: the largest fall, more than half of it housing.
- 2020: the recession lasted two months, so annual data hide most of it; housing grew as people moved and worked from home.

Ask: why did housing fall in 1979 to 1982 and business investment not? Houses live long and are bought with loans, so they react most to interest rates.

## Housing explained more than half of the fall of 2006–09

- From 2006 to 2009, investment fell by [6.22] points of GDP: housing 3.37, inventories 1.54, and business investment 1.31.
- The total went from 19.6% to 13.3%, the lowest value since 1975.
- Housing reached 6.6% of GDP in 2005. In 2011 it was 2.4%, less than half.

[A recession is largely a slump of investment, and in 2006–09 it was above all a slump of housing.]

Details of the third row of the table before. Business investment fell least in that episode.

Numbers: the chapter's Fig. 4 "What to notice" and the recession table. Average of total investment, 1975 to 2025: 17.8 percent of GDP (the textbook says about 17 percent in recent decades).

Why so volatile? Investment is a decision about the future: a small change in expected returns or in the interest rate moves the capital stock firms and households want, and investment is the flow that gets them there. Act II makes that precise.

## Housing usually turns down before a recession begins

- The share of housing in GDP fell in the year before [11 of the 12] U.S. recessions since 1948. The exception was 2020.
- Before December 2007 it fell by 1.4 points.
- Early in 2023 it had fallen from 4.8% to 4.0% of GDP, and no recession followed.

[Housing is a warning light, not a forecast.]

This is Practice Problem 4 of the book chapter, a test of Leamer (2007, NBER Working Paper 13428), who argued that residential investment gives the best early warning of U.S. recessions. Quarterly shares from NIPA Table 1.1.10; change from four quarters before the peak to the quarter of the peak.

Before July 1953 and March 2001 the share fell by only 0.1 point, too little to count; Leamer traces those recessions to the cut in defense spending after Korea and to the end of the internet boom.

Why housing first? Its user cost reacts most to interest rates (Act III). In 2022–23 rates jumped, housing fell, but the rest of private investment fell only from 14.2 to 13.9 percent of GDP, and the slump did not spread.

## A country without a housing boom

[Notebook question 2 · 3 minutes]

[Germany had no housing boom before 2008. In 2009, the whole world was in a recession.]

1. **Predict.** What did private investment in Germany do from 2008 to 2009: stay the same, fall by about 3 points of GDP, or fall by about 6 points?
2. **Test.** Run the cell. Compare 2008 with 2009 on each line.
3. **Explain.** Which part did not fall? How did the recession come to the firms?

[**Finished early?** Write **"Ireland"** in the place of Germany. How much did houses lose from 2006 to 2011?]

Hint for a quiet room: Germany sells machines and cars to the rest of the world. The text above the graph gives only the first and the last year.

The next slides give the answer. Collect predictions first.

## Housing booms were far larger in Ireland and Greece than in the U.S.

[Data: OECD, National Accounts at a Glance, investment (`DSD_NAAG@DF_NAAG_III`, `DSD_NAAG@DF_NAAG_III_GFCF`), and national accounts Table 1, GDP and changes in inventories (`DSD_NAMAIN10@DF_TABLE1_EXPENDITURE`), via the [OECD Data Explorer](https://data-explorer.oecd.org/). Chart inspired by Fig. 17.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the same three parts and total as the U.S. chart, built from OECD national accounts for 35 countries, from 1970 or 1995. Private investment is all fixed investment minus the government's, plus inventories. The menu picks the country; the title reports the lowest and highest total.

Do live:

1. Start on the United States: the OECD numbers match the BEA's within 0.4 points of GDP.
2. Choose Ireland: residential investment at 13.5 percent of GDP in 2006, twice the U.S. peak, then 2.0 percent in 2011. Then the jump of the total to 51.5 percent in 2019.
3. Choose Greece: housing at 11.0 percent in 2007; total investment down to 7.4 percent in 2017.
4. Choose Germany, the country of question 2: no housing boom in the 2000s, and still a fall in 2009.

The vertical axis keeps the U.S. scale unless a country invests more than 25 percent of GDP.

## The slump of 2009 was worldwide, with or without a housing boom

- **Germany:** investment fell from 18.3% of GDP in 2008 to [15.1%] in 2009. Houses did not fall at all.
- Inventories lost 1.8 points, and buildings and machines 1.5 points.
- **Ireland** had the boom too: houses were 13.5% of GDP in 2006, and only [2.0%] in 2011.

[A recession can come through the orders from abroad. Then firms sell from their stores and order fewer machines.]

Compare with the predictions of the room: a fall of 3.2 points of GDP, about half of the fall in the United States from 2006 to 2009. Germany: 18.3 percent of GDP in 2008 and 15.1 in 2009; houses 5.0 and 5.1; inventories +0.7 and −1.1; buildings and machines 12.6 and 11.1. In Japan, inventories fell in the same way, to −1.0 percent of GDP.

How did the recession come to Germany? One number helps: the exports of Germany fell from 41 percent of GDP in 2008 to 35 percent in 2009. Firms that sell less abroad first sell what they have in store, and they order no new machines.

Ireland, for the students who finished early: houses lost 11.5 points of GDP from 2006 to 2011.

## In 2019, investment in Ireland jumped to 51.5% of GDP, without new factories

- Large foreign companies moved the ownership of their **patents** to Ireland.
- A patent is part of investment in the national accounts, so investment and GDP jumped.
- The owner of a patent changed, and nothing new was built.

[Read investment numbers with care: accounting can move them as much as new factories do.]

Numbers: Fig. 4b of the chapter. Private investment in Ireland was 51.5 percent of GDP in 2019.

Ireland is a data lesson for the policy students. Intellectual property products are part of investment, so when a multinational moves the legal ownership of its patents to an Irish subsidiary, Irish investment and GDP jump. The caution of Chapter 2 applies: always ask what a number measures.

## Unsold goods do not pile up in recessions: inventories shrink

["In a recession shops cannot sell their goods, so inventories pile up."]

[In the data, inventories **fell** in 1975, 1980, 1982, 1991, 2001, 2008, 2009, and 2020. Firms cut production by more than their sales fell, and sold what they had in store.]

The myth has a grain of truth: in the first weeks of a downturn, unplanned inventories can build up. But over a year, firms respond by cutting production hard.

Three motives for holding inventories, in the textbook's terms:

- production smoothing: produce steadily and let inventories absorb swings in sales. If this dominated, inventory investment would rise in recessions (countercyclical). It does not.
- the pipeline: parts and materials are part of production, so they grow and shrink with output.
- stockout avoidance: shops keep goods on the shelf so as not to lose customers; fewer customers, fewer goods on hand.

Davis and Kahn (2008, Journal of Economic Perspectives) document that better inventory management cut inventory-to-sales ratios, and argue, more controversially, that this helped calm the U.S. business cycle (the Great Moderation).

# The user cost of capital

[Act II]

## A firm can put its cash in the bank or into a machine

$$\underset{\text{deposit } p_k \text{ in the bank}}{R\cdot p_k} \;=\; \underset{\text{buy the machine, sell it after a year}}{MPK + \Delta p_k}$$

- $p_k$: price of the machine. $R$: real interest rate of the bank.
- $MPK$, the **marginal product of capital**: what one more machine produces in a year. It falls with every machine that the firm adds.

[Two safe uses of the same money must pay the same. This is the **arbitrage equation**.]

Harbor Boatworks on Islandia builds fishing boats. It has some cash, and it can leave the money in the bank or buy one more saw for the workshop. The machine pays its marginal product, plus the change of its price when it is sold.

Why the two sides end up equal: if the saw paid more, the firm would buy another one. Each extra saw has less work to do, so the MPK falls, and the firm goes on until the saw pays no more than the bank. If the saw paid less, the firm would own fewer saws, and the MPK would be higher.

Assumptions: no risk, so the two options are compared only by their size; diminishing returns to capital; profit maximization. The full derivation is in the book chapter's Model overview, equations (1) and (2).

## The user cost is what a machine costs for one year

$$MPK = \underset{\text{user cost of capital, } uc}{R + \bar{d} - \frac{\Delta p_k}{p_k}}$$

- $R$: the interest that the firm gives up. $\bar{d}$: the share of the machine that wears out. The last part is the change of its price.
- At the start: $0.02 + 0.08 - 0 =$ [10%]. One dollar of machines must produce 10 cents a year.

[A firm buys machines until the last one just earns its user cost. This is its **desired capital**.]

Divide the arbitrage equation by p_k (measure capital in units that cost one dollar) and add depreciation as its own capital loss. Then solve for MPK.

The user cost is what it costs to use one more unit of capital for one year. It does not depend on how much capital the firm owns, so in a diagram it is a flat line.

A rise in the price of the machine enters with a minus sign, because the firm gets it back when it sells. Say this only if a student asks: question 4 is about it. Chapter 4 had the rule MPK = R, the case with no wear and a constant price.

The values of the start are R = 0.02 and d̄ = 0.08. The chapter adds Ā = 0.3 and L = 1, chosen so that the desired capital stock is exactly 1.

## The interest rate more than doubles

[Notebook question 3 · 3 minutes]

[Harbor Boatworks in Islandia has all the machines that it wants. Then the interest rate rises from 2 to 5 percent.]

1. **Predict.** By how much does the capital that the firm wants fall: by about 10, 33, or 60 percent?
2. **Test.** Move the slider **R** from 0.02 to 0.05. Read the desired capital.
3. **Explain.** The interest rate is two and a half times as high. Why does the user cost rise by much less?

[**Finished early?** Move **R** down to 0.01. How large is the gain in capital?]

Say who is who: Islandia is an imaginary island, and Harbor Boatworks builds its fishing boats. The falling curve is what one more unit of capital produces (MPK). The flat line is the user cost. At the start the firm wants a capital of 1.

The next slides give the answer. Collect predictions first.

## The firm stops where the falling MPK curve meets the user cost

[Model figure: the marginal product of capital of $Y = \bar{A}K^{1/3}L^{2/3}$ ($\bar{A} = 0.3$, $L = 1$) against the user cost $R + \bar{d} - \Delta p_k/p_k$ with $\bar{d} = 0.08$. Adapted from Fig. 17.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: capital K across, the return per unit of capital up. The falling curve is the MPK; the flat line is the user cost. They cross at the desired capital stock. The arrow runs from a young firm's capital, K0 = 0.5, to the desired stock. The slider sets the interest rate from 1 to 6 percent; the title reports the user cost, desired capital and the investment needed from K0.

Do live:

1. At R = 0.02: user cost 10 percent, desired capital 1.00, investment 0.54 (0.50 to grow and 0.04 to replace wear).
2. Move to 0.05, the value of question 3: user cost 13 percent, desired capital 0.67. At 0.04: 12 percent, 0.76, and investment of 0.30.
3. Move to 0.01: user cost 9 percent, desired capital 1.17. Point out how far the crossing moves along the flat tail of the curve.

In Colab, the figure of the chapter also has sliders for depreciation, the expected price change and productivity.

## Three points more of interest cut desired capital by a third

- The user cost rises only from 10% to [13%]. The other part, wear and tear of 8%, stays the same.
- Desired capital falls from 1 to [0.67].
- A rule: if the user cost rises by 1%, desired capital falls by about 1.5%. The MPK curve is flat, so the crossing moves a long way.

[Investment reacts strongly to interest rates. This is how a central bank moves the economy.]

Compare with the predictions of the room: 33 percent (from 1.00 to 0.675). A step from 2 to 4 percent cuts it by 24 percent, to 0.76. For the students who finished early: at R = 1 percent the user cost is 9 percent and desired capital 1.17, a gain of 17 percent.

The rule of 1.5 is for small changes. Here the user cost rises by 30 percent, and (1/1.3)^(3/2) = 0.675.

The chapter's elasticity check: a 1 percent higher user cost changes desired capital by −1.481 percent, close to the elasticity of −1.5 (the exact number is not −1.5 because 1 percent is not infinitesimal).

Chapters 11 and 12 use exactly this channel: the central bank moves the real interest rate, and investment, the most interest-sensitive part of spending, moves the IS curve.

## Machines will soon be more expensive

[Notebook question 4 · 3 minutes]

[Islandia announces a tariff, a tax on imports, for next year. So firms expect the price of machines to rise by 3 percent during this year.]

1. **Predict.** How many machines do firms want this year: fewer than before, the same number, or more?
2. **Test.** Move the slider **gpk**, the growth of the price of capital, from 0 to 0.03.
3. **Explain.** What does the owner of a machine gain while its price rises?

[**Finished early?** The price of a computer falls every year. Move **gpk** to -0.04. How many does the firm want?]

The sentence above the graph asks about the interest rate. It belongs to the question before, so tell students to leave R at 0.02. Many say "fewer, because machines are expensive". Ask when they are expensive: today, or next year?

The next slides give the answer. Collect predictions first.

## An expected price rise pulls investment forward

| The tariff comes next year | User cost | Desired capital | Investment |
|:------------------------------------------|:------:|:------:|:------------:|
| No tariff: the firm has what it wants | 10% | 1.00 | 0.08 |
| This year: the price of machines rises by 3% | [7%] | [1.71] | [0.79] |
| Next year: the price stops rising | 10% | 1.00 | none |

[Firms want more machines now, because each one gains value while they own it. The boom of today is the slump of tomorrow.]

Compare with the predictions of the room: more machines this year, not fewer. In the normal year, investment is 0.08, only the machines that wear out.

This is Practice Problem 5 of the book chapter. The firm of Fig. 1 holds its desired capital, K = 1, and normally invests only the 8 percent that wears out. A tariff announced for next year makes it expect the price of its machines to rise 3 percent this year. A machine bought now can be sold dearer later, so owning it costs 3 points less: the user cost falls from 10 to 7 percent, desired capital rises to (0.10/0.07)^(3/2) = 1.71, and investment jumps to 1.71 − 0.92 = 0.79, almost ten times normal.

Next year the firm owns more than it wants: the formula gives investment of −0.57, so it buys nothing and lets depreciation shrink its capital; that takes 7 years.

The real-world echo: in early 2025, Federal Reserve staff linked a surge in U.S. imports to purchases made ahead of expected tariff increases (FOMC minutes, May 2025), and U.S. equipment investment grew at an annual rate of 22.5 percent in the first quarter in the BEA's first estimate. Real firms face installation costs, so the boom is smaller and spread out, but the direction is the same.

## Cheap computers carry a high user cost

["Computers become cheaper every year, so they are cheap capital to own."]

[The owner loses the fall of the price. If a computer loses 4% of its price each year, its user cost is [14%], not 10%, and desired capital falls to 0.60. A building that gains 2% a year has a user cost of only 8%.]

This is the last line of question 4, for the students who finished early. Numbers: the chapter's user-cost check (a capital gain of 2 percent gives 8.0 percent; a loss of 4 percent gives 14.0 percent) and Fig. 1's "What to notice" (desired capital 0.60 with Δp/p = −0.04).

The myth confuses the price of buying a unit with the cost of using it. A laptop bought today is worth much less in a year, partly because it wears out and partly because better ones are cheaper. Structures often gain value because the land under them gets scarcer.

So, for a given MPK curve, firms should hold fewer units of fast-falling capital and more of appreciating capital. The book chapter's "Your turn" asks how much more capital a firm wants in buildings than in computers: the answer is (0.14/0.08)^(3/2).

## Interest, wear and price changes move the line; productivity moves the curve

| A rise in … | User cost | Desired capital | What moves |
|:------------------------------------------|:------------------:|:------:|:----------------------|
| interest rate $R$ | up | [falls] | the line, up |
| depreciation rate $\bar{d}$ | up | falls | the line, up |
| growth of the price $\Delta p_k/p_k$ | down | rises | the line, down |
| productivity $\bar{A}$ | the same | [rises] | the MPK curve, up |

[Ask of every shock: does it move the flat line or the falling curve?]

One point more of R or of d̄ is one point more of user cost. One point more of price growth is one point less.

This is the table of the book chapter's Model overview. The habit of comparative statics: name the line that moves, its direction, and read the new crossing.

A rise in labor L also shifts the MPK curve up: more workers per machine make each machine more productive.

Ask: a new technology makes every machine 10 percent more productive. Which line moves? (The curve, up; the firm wants more capital at the same user cost.)

## A corporate tax divides the user cost by $1-\tau$

$$R = (1-\tau)\,MPK - \bar{d} + \frac{\Delta p_k}{p_k} \quad\Longrightarrow\quad MPK = \frac{R + \bar{d} - \Delta p_k/p_k}{1-\tau}$$

- The government takes the share $\tau$ of what a machine produces. It pays no part of its costs.
- With $\tau = 0.35$, the user cost is not 10% but $0.10/0.65 =$ [15.4%].

[A tax on profits works like a higher price for the use of capital.]

τ (tau) is the corporate income tax rate, the tax on the profits of firms. The tax also makes everything else larger: with τ = 0.35, each point added to R adds 1.54 points to the user cost.

The textbook's version leaves depreciation and capital gains untaxed. Real tax codes let firms deduct depreciation, often faster than machines actually wear out (bonus depreciation, expensing), which lowers the effective tax on investment. That is why the user cost depends on the whole tax code, not only the headline rate.

The chapter checks the arbitrage: with the tax, the bank pays R = 0.02 and capital pays (1 − τ)MPK − d̄ = 0.02 at the desired stock.

In logs, ln uc = ln(R + d̄ − Δp/p) − ln(1 − τ): a 1 percent fall in the after-tax share 1 − τ raises the user cost by 1 percent.

## The United States cuts its tax on profits

[Notebook question 5 · 3 minutes]

[In 2018, the U.S. tax rate on the profits of firms fell from 35 to 21 percent. Islandia does the same.]

1. **Predict.** By how much does desired capital rise: by about 14, 22, or 34 percent?
2. **Test.** Move the slider **tau** from 0.35 to 0.21. Divide the new desired capital by the old one.
3. **Explain.** Which line moves? Why does capital change by more than the user cost?

[**Finished early?** Move **tau** to 0. How much capital did the first tax of 35 percent cost?]

The start of this graph is the economy with the tax of 35 percent, so its desired capital is not 1 but 0.52. The three numbers of the prediction are the fall of the tax rate in points, the rise of the share that firms keep, and the true answer.

The next slides give the answer. Collect predictions first.

## The tax lifts the user-cost line, and firms move up their MPK curve

[Model figure: the marginal product of capital ($\bar{A} = 0.3$, $L = 1$) against the user cost $(R + \bar{d})/(1-\tau)$ with $R = 0.02$, $\bar{d} = 0.08$. Adapted from Fig. 17.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the same MPK curve as before. The lower flat line is the user cost with no tax, 10 percent; the upper one is the user cost with the tax on the slider. The firm starts at K = 1 (K initial) and moves to the new crossing (K desired). The title reports both user costs and the change in desired capital.

Do live:

1. Move the slider to 0.35, the U.S. rate until 2017: user cost 15.4 percent, desired capital 0.52, a fall of 48 percent.
2. Move to 0.21, the U.S. rate since 2018: 12.7 percent and 0.70. This is the step of question 5.
3. Move to 0.50: 20 percent and 0.35, a fall of 65 percent.

In Colab, the figure of the chapter has a button "Introduce the tax!" and also lets you change R.

## A 35% tax cuts desired capital by almost half

- Compared with no tax, desired capital falls from 1.00 to [0.52], by 48%. This is more than the tax rate.
- Desired capital is proportional to $uc^{-3/2}$, so the factor is $0.65^{3/2} \approx 0.52$.
- It takes time: with no new machines at all, wear and tear needs [8 years] to bring capital down to 0.52.

[The MPK falls slowly, so a small rise in the required return removes a lot of capital.]

The last line of question 5, for the students who finished early. Numbers: Fig. 2's title, the chapter's check (factor 0.5240 = 0.65^(3/2)) and the while loop that counts the years of zero investment (8 years).

In practice, firms do not shed capital in one year; they stop replacing machines, and the capital stock drifts down. That is also why a tax cut raises investment for many years, not at once.

## The tax cut raises desired capital by 34 percent, in four steps

| Step | Reason |
|:----------------------------------------------|:------------------------------------------------------|
| $\tfrac{1}{3}\bar{A}\,(L/K)^{2/3} = uc$ | the last machine earns its user cost. On the left is the MPK of Chapter 4 |
| $K = L\,\big(\bar{A}/(3\,uc)\big)^{3/2}$ | solve for $K$: this is desired capital |
| $K_{new}/K_{old} = (uc_{old}/uc_{new})^{3/2}$ | $\bar{A}$ (productivity), $L$ (labor), and the 3 stay the same |
| $(0.154/0.127)^{3/2} = (0.79/0.65)^{3/2} = 1.34$ | the firm keeps 79 cents of a dollar, and not 65 |

[The user cost falls by 18 percent, and desired capital rises by 34 percent.]

Compare with the predictions of the room. The fall of the rate is 14 points. The share that the firm keeps rises by 22 percent. Desired capital rises by 34 percent, from 0.52 to 0.70.

Write the first line on the board and let students do the second one: multiply by 3 and divide by Ā, raise both sides to the power 3/2, and turn both sides over.

The third line is the useful one. For a comparison we need no value of productivity or labor. The user cost before the tax, 10 percent, also cancels, so only the two shares that firms keep are left.

This is the model of the headline rate alone. The true tax law of 2017 changed many other rules, and a slide in Act III shows what studies found.

## With diminishing returns, desired capital is proportional to $uc^{-3/2}$

$$\frac{Y}{K} = 3\,uc \qquad\qquad K^{\text{desired}} = L\left(\frac{\bar{A}}{3\,uc}\right)^{3/2}$$

- The MPK is one third of output per unit of capital: $MPK = \frac{1}{3}\cdot\frac{Y}{K} = uc$.
- At the start: $K^{\text{desired}} = 1$ and $Y/K = 0.3$, so capital is worth about 3.3 years of output.
- The ratio of capital to output depends only on the user cost, not on $\bar{A}$ or $L$.

Step by step (Model overview, equations 4 to 6): the MPK of the Cobb-Douglas function is (1/3)ĀK^(−2/3)L^(2/3), which can be written as (1/3)(Y/K) or as (1/3)Ā(L/K)^(2/3). Set the second form equal to uc, raise both sides to the power 3/2, and invert.

The textbook prints the production function as ĀK^(1/3)L^(1/2) in this section; with constant returns to scale the labor exponent must be 2/3, which is what its MPK formula uses. A small teaching moment: check exponents against the formula that uses them.

The chapter verifies: desired capital 1.000, MPK there 0.1000 = user cost; Y/K = 0.3000 = 3 × uc.

## The investment rate falls in proportion to the user cost

$$\frac{I_t}{Y_t} = \frac{g_K + \bar{d}}{3\,uc}$$

- $g_K + \bar{d}$: new machines for growth, and for those that wear out. $3\,uc$ is output per unit of capital, $Y/K$.
- With $g_K = 0.02$ and $\bar{d} = 0.08$, the rate is [33.3%] with no tax and [21.7%] with a tax of 35%.

[The Solow model took this rate as given. Now we know what moves it: interest rates, taxes, and expected prices.]

g_K is the growth rate of capital. Derivation (Model overview, equation 7): capital of next year is investment plus the capital that did not wear out, K_(t+1) = I + (1 − d̄)K. Write it as a change, ΔK/K = I/K − d̄; split I/K into (I/Y)(Y/K); replace Y/K by 3uc and solve.

g_K = 2 percent is an illustrative long-run growth rate of capital. The chapter checks the formula against a simulation of the accumulation equation: 0.3333 and 0.2167 both ways. The tax lowers the investment rate by the factor 1 − τ = 0.65.

The textbook's closing argument: the growth models (Chapters 5 and 6) set g_K; the Euler equation (Chapter 16) sets the long-run interest rate and so the user cost; MPK = uc sets the capital-output ratio; this equation sets the investment rate, and so the consumption share of GDP. These are the key endogenous variables of a closed economy in the long run.

## Productivity raises capital, but not the investment rate

| A 1% rise in … | $K^{\text{desired}}$ | $I/Y$ |
|:---------------------------------------------|:------:|:------:|
| user cost $uc$ | [−1.5%] | −1% |
| productivity $\bar{A}$ | +1.5% | [0] |
| labor $L$ | +1% | 0 |
| the share that firms keep, $1-\tau$ | +1.5% | +1% |

[Firms with higher productivity want more capital. But output rises as much, so the share invested stays the same.]

Take logs of the desired-capital and investment-rate equations: the coefficients are elasticities.

Depreciation has two effects on I/Y: it raises the replacement investment in the numerator and the user cost in the denominator. The net effect has the sign of R − Δp/p − g_K. In the baseline R = g_K = 0.02 with no capital gain, so the two cancel exactly: the chapter prints I/Y = 0.3333 for d̄ = 0.05, 0.08 and 0.12. The investment rate equals the exponent of capital, 1/3.

Ask: why might a poor country with low productivity still have a high investment rate? (Its user cost or its growth rate, not its productivity, sets the rate.)

## Corporate tax rates differ widely; user costs differ much less

| Country or territory, 2022 (textbook table) | Tax rate | User cost |
|--------------------------------------------------|:------:|:------:|
| Brazil | 34.0% | [12.0%] |
| Argentina | 30.0% | 11.3% |
| United States | 21.0% | 10.0% |
| Germany | 15.8% | 9.4% |
| Ireland | 12.5% | 9.0% |
| Switzerland | 8.5% | 8.6% |
| Cayman Islands | 0.0% | [7.9%] |

[A 34-point spread in tax rates raises the user cost by only about half.]

How the table is built: assume a user cost of 10 percent in the United States, where the rate is 21 percent. The user cost before tax is then 10 × (1 − 0.21) = 7.9 percent everywhere, and each country's user cost is 7.9/(1 − τ). It leaves out everything else in the tax codes, such as depreciation allowances and investment credits.

The book chapter rebuilds this table from OECD Corporate Tax Statistics for every year since 2000, with a year menu. Three 2022 rates differ from the textbook, a lesson in checking data:

- Chile: the textbook's 10 percent is the small-business rate; the general rate is 27 percent (user cost 10.8).
- South Africa: the textbook uses the 27 percent rate of 2023; in 2022 it was 28.
- Argentina: since 2021 profits are taxed in brackets of 25, 30 and 35 percent; the OECD reports the top one.

The U.S. federal rate was 35 percent until 2017 (the textbook says 34, the rate on middle incomes) and 21 percent from 2018.

# Shares, houses and policy

[Act III]

## A share is worth the present value of its dividends

$$R = \frac{\text{dividend}}{p_s} + \frac{\Delta p_s}{p_s} \quad\Longrightarrow\quad p_s = \frac{\text{dividend}}{R - g}$$

- The same choice again: the bank, or a share with the price $p_s$. A **dividend** is the part of the profits that owners receive.
- If the dividend grows at the rate $g$, so does the price.
- A dividend of \$3 with $R = 5\%$: worth [\$60] if $g = 0$, and [\$100] if $g = 2\%$.

[A share is worth all its future dividends, counted in money of today.]

The return on a share is its dividend yield plus its percentage capital gain. If a share paid more than the bank, savers would buy it, its price would rise today, and both terms would fall until the gap closed.

The formula is the present discounted value of all future dividends: D/(1+R) + D(1+g)/(1+R)^2 + … = D/(R − g), the sum of a geometric series (book Appendix C.12). The chapter checks it numerically: the sum of discounted dividends is 100.0000, the same as equation (9).

The big assumption: no risk. Real shares are risky, and much of finance is about how risk lowers prices (a risk premium raises the effective R). Keep that in mind for the bubble debate.

## The price-earnings ratio depends on the gap between $R$ and $g$

$$\frac{p_s}{\text{earnings}} = \frac{\text{dividend}/\text{earnings}}{R-g}$$

- The ratio says how many years of earnings a buyer pays. Its short name is **P/E ratio**.
- Example: firms pay half of their earnings as dividends, $R = 5\%$, and $g = 2\%$. Then the ratio is $0.5/0.03 \approx$ [16.7].
- The average in the United States since 1881 is 17.8.

Stop here and do not try another value: question 6 asks for the gap behind a ratio of 40.

Divide the price formula by earnings, the firm's accounting profits per share. The share of earnings paid out as dividends is the payout ratio.

In logs, the price has an elasticity of −1 with respect to the gap R − g. When the gap is small, a small change in it is a large percentage change. That is the key to Fig. 3, after the question.

## What must the buyers of shares believe?

[Notebook question 6 · 4 minutes]

[U.S. shares cost about 40 years of earnings. In the model, firms pay half of their earnings as dividends. With R = 5 and g = 2 percent, the ratio is about 17.]

1. **Predict.** Which gap between R and g gives a ratio of 40: about 2, 1.25, or 0.5 points?
2. **Test.** Move **g** to 0.03. Then lower **R** step by step until the ratio is close to 40.
3. **Explain.** What does a small piece of bad news do to such a price?

[**Finished early?** From there, raise **R** by 0.01. How far does the ratio fall?]

The sentence above the graph asks for a ratio of 25. Tell students that we look for 40, and that 25 comes on the way. The sliders move in steps of 0.1 points, so nobody hits 40 exactly. Close is enough.

The next slides give the answer. Collect predictions first.

## The P/E ratio swings far from its average of 17.8

[Data: Robert J. Shiller, Online Data, cyclically adjusted price-earnings ratio (CAPE) of the S&P composite index, [shillerdata.com](https://shillerdata.com/); the model line is our own. Chart inspired by Fig. 17.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Shiller's ratio is the one of the first slide: price divided by average earnings of ten years. How to read it: the ratio, monthly since 1881, as a filled area; the dashed line is its average over all months, 17.8. The teal line is the model's ratio, 0.5/(R − g), with R = 5 percent. The slider sets expected dividend growth g from 0 to 3.75 percent; the title shows the latest ratio and the model's.

Do live:

1. At g = 0.02: the model line sits at 16.7, near the average.
2. Move g up step by step: 20, 25, 33.3, then 40.0 at g = 3.75 percent. The line rises slowly at first and then very fast.
3. Point at the peaks: September 1929, December 1999, and today.

Data caveat: the ratio uses ten-year average earnings to smooth the cycle; Shiller's data are the only free long series. Other countries' ratios are sold commercially.

## At a ratio of 40, small news moves the price a lot

- A ratio of 40 needs a gap of only [1.25 points]. Dividends must grow almost as fast as the interest rate.
- One point more of interest: the ratio falls from 40 to 22, by [44%].
- The record is 44.2, in December 1999. In 1920 and in 1982 the ratio was below 7.

[The price depends on what buyers believe about the next decades.]

Compare with the predictions of the room: 0.5/40 = 0.0125, so 1.25 points. In the class notebook, g = 3 percent and R = 4.2 percent give 41.7, and R = 4.3 percent gives 38.5. With R = 5 percent, g must be 3.75 percent. The true ratio of 40.7 needs 1.23 points, and the average of 17.8 needs 2.81.

Is growth of 3.75 percent for ever plausible? Income per person in the United States has grown by about 2 percent a year over the long run (Chapter 3).

For the students who finished early: from a gap of 1.2 to one of 2.2 points, the ratio falls from 41.7 to 22.7. On the slide: from 40 to 0.5/0.0225 = 22.2.

Numbers: Fig. 3 of the chapter. The textbook dates the peak of the internet boom "in 2001"; in the data it is December 1999, and by 2001 the ratio had already fallen to between 28 and 37.

The two readings of the late 1990s, then and now: a bubble (Shiller's "irrational exuberance") or a "new economy" of faster growth that justified higher prices. In 2026 the same debate is about artificial intelligence. The model does not decide it; it tells us what you must believe to justify the price.

## If prices already reflect what is known, only news moves them

["This firm will report a record profit next week, so I buy its shares now and win."]

[If everybody expects the record, it is already in the price. Only a **surprise** moves the price. This is the idea of an efficient market.]

[Most managed funds do not beat a simple index fund for long. But prices also swing more than dividends seem to justify.]

A market is informationally efficient if prices fully reflect all available information. Good and bad surprises are equally likely, so the price follows a random walk: its next step cannot be predicted. An index fund buys all the shares of an index, such as the S&P 500, and chooses nothing.

Example: if everyone expects a firm to report record profits next week, the price already includes it; when the report matches expectations, the price does not move.

The evidence. Fama (1970, Journal of Finance) set out the efficient-markets hypothesis. Malkiel (2003, Journal of Economic Perspectives), cited by the textbook, reports that more than three-quarters of comparable actively managed funds underperformed the S&P 500 in the decade to 2002, and that past winners did not keep winning. Shiller (1981, American Economic Review) showed that stock prices move far more than the later dividends would justify, "excess volatility". Fama and Shiller shared the 2013 Nobel Prize with Hansen: the profession still argues about how to read these facts.

Why bubbles can survive: betting against one is risky, because a mispriced market can keep rising for longer than a short seller can afford to wait.

## The $q$ of Tobin compares the value of a firm with the cost of its capital

$$q = \frac{\text{value of the firm in the stock market}}{\text{cost of its capital, new}} = \frac{MPK - \bar{d}}{R}$$

| Capital, with $R = 2\%$ | $MPK$ | $q$ | What it should do |
|:---------------------------|:------:|:------:|:------------------|
| 0.5, too little | 15.9% | [3.94] | invest |
| 1, as desired | 10.0% | 1.00 | hold |
| 1.2, too much | 8.9% | 0.43 | shrink |

[If a dollar of new machines is worth more than a dollar in the market, the firm should buy more.]

The usual name is Tobin's q. This is the link from the stock market to investment: high share prices tell a firm to build. In symbols q = V/(p_k K), and q is above 1 exactly when the MPK is above the user cost.

James Tobin (Nobel Prize 1981) compared the stock market value of a firm, V, the present value of its future profits, with the replacement cost of its capital.

Derivation (Model overview, equations 11 and 12): a firm that owns only capital, with p_k = 1 and no taxes, earns MPK·K, spends d̄K to replace wear, and pays the rest as a constant dividend. With g = 0 its value is (MPK − d̄)K/R. Divide by K.

Numbers: the chapter's q check, with R = 0.02 and d̄ = 0.08. At K = 0.5, each dollar of capital adds almost four dollars of market value; the firm could issue shares, buy machines and be worth more. At K = 1.2 it is worth less than its machines; its owners would gain by selling some.

## In the data $q$ is often well above 1, and cash matters too

- Firms own brands, patents, and knowledge. The market values them, but $K$ leaves them out.
- New machines need time and money to install, so firms close a gap in $q$ slowly.
- Tax reforms move investment, as the theory says. But cash and access to loans matter too.
- A higher interest rate lowers $q$: at $R = 3\%$ it falls from 1 to 0.667.

Evidence, presented as mixed (as the textbook does). Cummins, Hassett and Hubbard (1994, Brookings Papers on Economic Activity) use tax reforms as natural experiments and find investment responds to q and the user cost once measurement error is reduced. Fazzari, Hubbard and Petersen (1988, Brookings Papers on Economic Activity) find that investment of firms likely to face financing constraints moves with their cash flow, which the frictionless model leaves out; that finding was itself disputed (Kaplan and Zingales 1997, Quarterly Journal of Economics).

The last bullet is part (d) of Practice Problem 6: the firm of Fig. 1 holds K = 1 at R = 2 percent; if R rises to 3 percent, q = 0.667 and desired capital 0.867. It stops investing until depreciation has cut its capital by about 13 percent, about two years.

## A house is priced like any capital good, adjusted for the mortgage

$$P^{\text{house}} = \frac{\text{rent}}{\text{user cost of the house}}$$

- The user cost: interest on the loan and on your own money, plus wear and tear, minus the expected gain in the price.
- Example: a rent of \$6,000 a year, $R = 4\%$, wear of 2%, an expected gain of 2%, and a tax deduction for the loan. The user cost is 3.04%, and the price is [\$197,368].

[A house is a machine that produces a roof.]

The full equation (13) of the chapter: P = rent / (τx̄R + (1 − τ)R + d̄ − ΔP/P). x̄ is the down payment, the part of the price that the buyer pays with own money: here 20 percent. τ is the tax rate at which the interest on the mortgage, the loan for the house, is deducted: here 30 percent. In numbers: 0.0024 + 0.028 + 0.02 − 0.02 = 0.0304.

The arbitrage: an investor can keep her down payment in the bank, or buy a condominium with a mortgage, rent it out for a year and sell it. The house pays the rent, minus depreciation, plus the capital gain, minus the after-tax interest on the loan. Equate, divide by the price, and solve (Model overview, equation 13).

The chapter checks it: the bank and the house both pay 1,578.95 dollars on the down payment at that price.

With no tax, τ = 0, the denominator is just R + d̄ − ΔP/P, the user cost of any capital good: housing is not special, only leveraged and tax-favored.

## Expected price growth moves house prices far more than cheap credit

| What changes | House price |
|:------------------------------------------------------------------|:---------------:|
| buyers pay only 10% with own money, and not 20% | +4.1% |
| buyers expect prices to rise by 3% a year, and not by 2% | [+49.0%] |

[If prices rise because people expect them to rise, a housing bubble can feed on itself.]

Why so different: a smaller down payment lowers the denominator by τR per unit of x̄, a small number (0.3 × 0.04 = 0.012), so a 10-point cut lowers it by only 0.0012. One more point of expected growth lowers it by a full 0.01, about eight times as much. And the denominator is small (0.0304), so a 0.01 cut is a third of it.

If rising prices make people expect further rises, the price can climb on its own. As with stocks, it is hard to tell such a bubble from a genuine change in rents, interest rates or credit.

Ask: which policy would you use to cool a housing boom, given this table: tighter down-payment rules or something that changes expectations? (A policy slide after the next question returns to this.)

## Interest rates rise, and house prices?

[Notebook question 7 · 3 minutes]

[From 2021 to 2023, real interest rates in the United States rose by 2.6 points. In our model, this lowers the price of a house by 39 percent.]

1. **Predict.** What did real house prices do: fall by about 40 percent, fall by about 10 percent, or rise?
2. **Test.** Run the cell. Compare the middle of 2021 with the middle of 2023.
3. **Explain.** Many owners had a cheap loan with a fixed rate. Would you sell such a house?

[**Finished early?** Write **"Germany",** in front of the word start. What happened there?]

The prices are real: inflation is taken out. The number 39 percent comes from the house of the slides, with a rent of 6,000 dollars a year.

The next slides give the answer. Collect predictions first.

## Interest rates rose, and so did house prices in the United States

- The model said −39%. Real U.S. house prices **rose** by [4.6%] from 2021 to 2023.
- Owners with a cheap loan did not sell: about 1.3 million fewer sales, one study finds. This raised prices by more than higher rates lowered them.
- In Germany, real house prices fell by [14%] in the same years.

[The model shows one force. The data show all of them.]

Compare with the predictions of the room. In the graph, the index is 180 in June 2021 and 189 in June 2023. The yearly averages rose by 4.6 percent in the book chapter, and by 4.7 percent in the data of the class notebook. Between these dates prices went up and down: the peak is in May 2022.

The study is Batzer, Coste, Doerner, and Seiler (2024, FHFA). From mid-2022 to the end of 2023, 1.33 million sales did not happen, and this raised prices by 5.7 percent. Higher rates alone lowered them by 3.3 percent.

Germany is for the students who finished early: the yearly average fell from 155 to 133 (Bank for International Settlements). Do not give one reason for the difference. The study is only about the United States.

The model needs an increase of 2 points in expected price growth to keep the price where it was (practice problem 2).

## What moves house prices: rates, credit or expectations?

[A government wants to stop a housing boom. Should it act on interest rates, on loans, or on the number of homes?]

### What the model predicts
- 2.6 points more of interest: −39%.
- One point less of expected growth has a large effect too.
- A larger down payment has a small one.

### What it leaves out
- Owners with cheap loans do not sell.
- Cheap credit explains only a part of the boom of the 2000s.
- Expectations are hard to see, and hard to steer.

The two numbers behind the second and third line: one point more of expected growth raises the price by 49 percent, and one point less lowers it by 25 percent. A change of the down payment by ten points moves it by about 4 percent (the table before question 7).

Model numbers: Practice Problem 2 of the book chapter (the baseline house: the denominator rises from 0.0304 to 0.0502, so the price falls from 197,368 to about 119,617 dollars) and the leverage table. The data: 10-year inflation-indexed Treasury yield (FRED DFII10), −0.91 percent in 2021 and 1.68 in 2023; real Case-Shiller index (CSUSHPISA over CPIAUCSL), 4.6 percent higher.

The evidence:

- Batzer, Coste, Doerner and Seiler (2024, Federal Housing Finance Agency Working Paper 24-03) estimate that owners holding low fixed-rate mortgages stayed put: the "lock-in" prevented about 1.33 million home sales between mid-2022 and the end of 2023, and the smaller supply raised prices by 5.7 percent, more than the 3.3 percent by which higher rates lowered them directly. The arbitrage model assumes anyone can buy or sell at no cost.
- Glaeser, Gottlieb and Gyourko (2013, in Housing and the Financial Crisis, University of Chicago Press) find that lower real interest rates explain only about a fifth of the rise in U.S. house prices from 1996 to 2006, and that looser down-payment and approval standards do not explain the bulk either.
- Case, Shiller and Thompson (2012, Brookings Papers on Economic Activity) survey buyers and find very high expected long-run price growth in boom markets: the expectations channel of the model.
- Mian and Sufi (2009, Quarterly Journal of Economics) argue, by contrast, that the expansion of mortgage credit to subprime ZIP codes drove the boom and the defaults; the debate is open.

For the policy students: loan-to-value limits are popular macroprudential tools. The model says they barely move prices directly, but they do reduce the leverage that turns a price fall into a banking crisis (Chapter 10).

## Do corporate tax cuts raise investment, and who gains?

[In 2018 the U.S. cut its tax on profits from 35% to 21%. After 2000, many other countries cut theirs too. Who gains, and at what cost?]

### What the model predicts
- Desired capital rises by 34%.
- With more machines for each worker, wages rise.

### What the evidence adds
- After 2017, firms with larger cuts invested more.
- Workers bear about half of the tax, in German data.
- Firms also move *profits* to places with low taxes.

The law passed in December 2017, and the new rate began in 2018. The average rate of the 33 countries and territories of the tax table fell from 30.7 percent in 2000 to 23.8 percent in 2025.

Model numbers: question 5 (0.52 at τ = 0.35, 0.70 at τ = 0.21) and Practice Problems 3 and 7 of the book chapter. In the model the interest rate is set on world markets, so owners of capital still earn R after tax; they simply invest less, and with less capital per worker, wages fall. Revenue τ·MPK·K = (τ/3)Y peaks at τ* = 2/3, far above any actual rate, so cuts do not pay for themselves. At 35 percent, workers lose 1.37 dollars of wages for each dollar of revenue. Practice Problem 7 asks for these results, and the last slide names it, so do not give them in class. Twenty-five of the 33 jurisdictions cut their rate after 2000; the median cut raised desired capital by a factor of 1.12 in the model.

The evidence, contested in its size:

- Chodorow-Reich, Smith, Zidar and Zwick (2024, NBER Working Paper 32180) compare U.S. firms by how much the 2017 Tax Cuts and Jobs Act lowered their tax costs. Domestic investment rose markedly more in firms with larger cuts; in their model the long-run gain in domestic capital is several percent and the revenue cost is large, with little offset from growth.
- Zwick and Mahon (2017, American Economic Review) find that bonus depreciation, a cut in the user cost, raised investment strongly, especially in small firms.
- Fuest, Peichl and Siegloch (2018, American Economic Review) use thousands of local business-tax changes in Germany and find that workers bear about half of the tax.
- Profit shifting: Ireland's 12.5 percent rate attracted reported profits. Under the OECD/G20 minimum tax of 15 percent (agreed in 2021), the model says a large multinational's desired capital in Ireland falls only 4.3 percent (Practice Problem 1): the minimum tax matters more for where profits are reported than for where factories are built.

## Should the central bank lean against a stock-market boom?

[The P/E ratio is 40.7. Should the central bank raise interest rates to cool share prices, before they fall on their own?]

### What the model predicts
- At a ratio of 40, one more point of $R$ lowers prices by 44.4%.
- At the average ratio, by 26.3%.

### What it leaves out
- Nobody sees $R - g$, so the dose is a guess.
- Bubbles are hard to recognize in time.
- Higher rates also cost output and jobs.

Model numbers: Practice Problem 6 of the book chapter. The price is proportional to 1/(R − g), so a market priced on a thin gap is very sensitive to interest rates: one point is 80 percent of a gap of 1.25 points, but only 36 percent of a gap of 2.81 points.

The debate, which is unsettled:

- Bernanke and Gertler (2001, American Economic Review Papers and Proceedings) argue that central banks should respond to asset prices only through their effect on expected inflation and output, not target them.
- Svensson (2017, Journal of Monetary Economics) estimates the costs and benefits of "leaning against the wind" with higher rates and finds that, for plausible numbers, the costs in lost output and employment exceed the benefits from a lower risk of a crisis.
- Others, at the Bank for International Settlements for example, argue that booms fed by credit are dangerous enough to justify leaning. Many central banks now prefer targeted tools (bank capital, loan limits) to the interest rate.

Ask the policy students: what would you need to know, and when, to time such a move? Recall from Chapter 10 that the stock market fell by half in 2008–09.

## "Firms do not compute user costs"

[A skeptic says: "No manager calculates a user cost. Firms invest when they have cash and feel confident, and share prices follow moods. The arbitrage equation is a fairy tale."]

[Reply: the equation says where competition pushes firms, not how managers think. When tax reforms changed the user cost, investment moved as predicted. Cash and moods matter too, and they work through what people expect.]

Take the objection seriously. In a survey of more than 500 chief financial officers, most said their investment plans would hardly respond to a cut in interest rates, and only a little more to a rise; many pointed to their own cash holdings (Sharpe and Suarez 2021, Management Science). Financing constraints are real (Fazzari, Hubbard and Petersen 1988). Keynes's "animal spirits" are a classic account of investment driven by confidence.

The reply rests on natural experiments: Cummins, Hassett and Hubbard (1994) with tax reforms; Zwick and Mahon (2017) with bonus depreciation; Chodorow-Reich, Smith, Zidar and Zwick (2024) with the 2017 tax law. In each, a change in the tax part of the user cost moved investment in the predicted direction. The user cost goes back to Hall and Jorgenson (1967, American Economic Review), who used it to study exactly these tax effects.

A firm that ignored the arithmetic would be outbid by one that did not: arbitrage is a statement about the market, not about each manager. And the moods matter precisely because they enter the equation, as expected price growth for houses or as g for stocks.

## Two minutes about one country

[Notebook question 8 · to present after class · 4 minutes]

[When did one country invest a lot, and when did it stop? Tell it with one graph and one number.]

1. **Choose.** Take one country, and write what you expect: when was its last boom, and was it a boom of machines, of houses, or of shares?
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** Keep one graph. Write the fact, the number, and one reason: interest rates, taxes, or what people expected. Then write what you do not know yet.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. All three cells work for 34 countries, among them Australia, Brazil, Canada, France, Greece, Italy, Japan, Mexico, South Africa, South Korea, and Sweden. Chile, China, India, Indonesia, Spain, and Turkey have house prices and share prices, but no private investment by type. Bolivia has only the first graph.

This question has no answer in the slides. Every student brings a different one.

## Back to 40.7: what the buyers of U.S. shares believe

- **It happened before,** in 1999. From 2000 to 2002, business investment fell by [2.2 points] of GDP.
- **A share is like a machine.** It must pay what the bank pays: the dividend, plus the gain in the price.
- **The gap is small.** $40.7 = 0.5/0.0123$. If the gap grows by one point, the ratio falls to about [22].

[The model says what buyers believe: fast growth or low interest rates. It does not say if they are right.]

Return to the first slide and to the answers on the board. Ask one student to explain the number with the three acts, in three sentences.

Act I: the peak of the ratio, 44.2 in December 1999, came just before a recession in which business investment fell most, as in question 1. This is one case, and not a proof that high share prices cause a recession. The q of Tobin gives a reason for the link: when share prices are high, firms build, and when they fall, firms stop.

Act II: the arbitrage equation. The price today is what makes a share as good as the bank.

Act III: with half of earnings paid out, 0.5/40.7 = 0.0123, or 1.23 points. One point more gives 0.5/0.0223 = 22.4, a fall of 45 percent.

What the class still cannot explain: whether the belief is right. In 1999 many people spoke of a new economy, and in 2026 the debate is about artificial intelligence.

## What to remember from this chapter

- **Investment swings.** It was 19.6% of U.S. GDP in 2006 and 13.3% in 2009. Each recession hits a different part.
- **Machines.** Firms buy until the MPK equals the user cost, $R + \bar{d} - \Delta p_k/p_k$. A tax divides it by $1-\tau$.
- **Shares.** The price is the dividend divided by $R - g$, so a small change in beliefs moves it a lot.
- **Houses.** The expected gain moves the price more than cheap credit does.

Numbers for a class that wants more: desired capital is proportional to uc^(−3/2), and the investment rate is (g_K + d̄)/(3uc).

Ask each student to answer one question in one sentence: when is a machine, a share or a house worth buying? A good answer: when it earns at least what the bank pays, after wear and tear and the expected change in its price; and because those expectations change, investment swings.

For the policy students, three habits: ask how a policy changes the user cost, not only the tax rate; ask what growth and interest rates a price implies before calling it a bubble; and remember that announced or temporary changes move investment in time.

##

Walk the three branches of the mind map in about a minute each: investment swings (cyan), the user cost of capital (lavender), stocks, houses and policy (green). Click the image to zoom in.

## One equation prices machines, shares and houses, and what people expect makes investment swing

[Next: Chapter 18, The Government and the Macroeconomy]

This chapter explained the investment rate that the Solow model took as given, and linked it to taxes, interest rates and the stock market. Chapter 18 turns to the government: how it spends, taxes and borrows, and what its budget constraint implies for debt and deficits, including the corporate taxes we met here.

## Sources: data and models

- **Fig. 1 and Fig. 2, desired capital and the corporate tax.** Model figures, adapted from Figs. 17.1 and 17.2 in Jones (2024); the baseline $\bar{A} = 0.3$, $L = 1$ and the derivations of desired capital, the investment rate, Tobin's $q$ and the house price are the book chapter's own, following Sections 17.2 to 17.4 of Jones (2024).
- **Tax table.** OECD, Corporate Tax Statistics, statutory corporate income tax rate (`DSD_TAX_CIT@DF_CIT`), via the [OECD Data Explorer](https://data-explorer.oecd.org/); textbook values from Table 17.1 in Jones (2024).
- **Fig. 3, the P/E ratio.** Robert J. Shiller, Online Data, CAPE of the S&P composite index (`ie_data.xls`), [shillerdata.com](https://shillerdata.com/). Inspired by Fig. 17.3 in Jones (2024).
- **Fig. 4, U.S. investment.** BEA, NIPA Tables 1.1.5 and 1.1.10, via FRED ([`GPDIA`](https://fred.stlouisfed.org/series/GPDIA), [`PNFIA`](https://fred.stlouisfed.org/series/PNFIA), [`PRFIA`](https://fred.stlouisfed.org/series/PRFIA), [`CBIA`](https://fred.stlouisfed.org/series/CBIA), [`GDPA`](https://fred.stlouisfed.org/series/GDPA), [`A006RE1Q156NBEA`](https://fred.stlouisfed.org/series/A006RE1Q156NBEA), [`A011RE1Q156NBEA`](https://fred.stlouisfed.org/series/A011RE1Q156NBEA)); [NBER business cycle dates](https://www.nber.org/research/data/us-business-cycle-expansions-and-contractions) ([`USREC`](https://fred.stlouisfed.org/series/USREC)). Inspired by Fig. 17.4 in Jones (2024).
- **Fig. 4b, 35 countries.** OECD, National Accounts at a Glance (`DSD_NAAG@DF_NAAG_III`, `DSD_NAAG@DF_NAAG_III_GFCF`) and national accounts Table 1 (`DSD_NAMAIN10@DF_TABLE1_EXPENDITURE`), via the [OECD Data Explorer](https://data-explorer.oecd.org/). Inspired by Fig. 17.4 in Jones (2024).
- **Class notebook.** The Python library pymacro102 0.8.0, with the data above; real house prices in Germany: Bank for International Settlements, residential property prices; real house prices in the United States: Robert Shiller and S&P CoreLogic Case-Shiller index; exports of Germany (in the notes): World Bank, World Development Indicators.
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton.
- **Book chapter, with the data, code and every figure.** [Intermediate Macroeconomics: An Interactive Python Approach, Chapter 17](https://quarcs-lab.github.io/macro102-site/notebooks/ch17-investment.html).

## Sources: research cited

- **The user cost, taxes and investment.** Hall, R. and D. Jorgenson (1967), *American Economic Review* 57(3); Cummins, J., K. Hassett and R. G. Hubbard (1994), *Brookings Papers on Economic Activity* 1994(2); Zwick, E. and J. Mahon (2017), *American Economic Review* 107(1); Chodorow-Reich, G., M. Smith, O. Zidar and E. Zwick (2024), NBER Working Paper 32180; Fuest, C., A. Peichl and S. Siegloch (2018), *American Economic Review* 108(2).
- **Finance, cash flow and inventories.** Fazzari, S., R. G. Hubbard and B. Petersen (1988), *Brookings Papers on Economic Activity* 1988(1); Kaplan, S. and L. Zingales (1997), *Quarterly Journal of Economics* 112(1); Sharpe, S. and G. Suarez (2021), [*Management Science* 67(2)](https://doi.org/10.1287/mnsc.2019.3473); Davis, S. and J. Kahn (2008), *Journal of Economic Perspectives* 22(4); Leamer, E. (2007), [NBER Working Paper 13428](https://www.nber.org/papers/w13428).
- **Stock prices and bubbles.** Fama, E. (1970), *Journal of Finance* 25(2); Shiller, R. (1981), *American Economic Review* 71(3); Malkiel, B. (2003), *Journal of Economic Perspectives* 17(1); Bernanke, B. and M. Gertler (2001), *American Economic Review* 91(2); Svensson, L. (2017), *Journal of Monetary Economics* 90.
- **Housing.** Glaeser, E., J. Gottlieb and J. Gyourko (2013), in E. Glaeser and T. Sinai (eds.), *Housing and the Financial Crisis*, University of Chicago Press; Case, K., R. Shiller and A. Thompson (2012), *Brookings Papers on Economic Activity* Fall 2012; Mian, A. and A. Sufi (2009), *Quarterly Journal of Economics* 124(4); Batzer, R., J. Coste, W. Doerner and M. Seiler (2024), [FHFA Working Paper 24-03](https://www.fhfa.gov/research/papers/wp2403).
- **Tariffs and investment, 2025.** [FOMC minutes, May 2025](https://www.federalreserve.gov/monetarypolicy/fomcminutes20250507.htm); [BEA, *Survey of Current Business*, May 2025](https://apps.bea.gov/scb/issues/2025/05-may/0525-gdp-economy.htm); [OECD/G20 statement on the two-pillar solution, October 2021](https://www.oecd.org/content/dam/oecd/en/topics/policy-issues/beps/statement-on-a-two-pillar-solution-to-address-the-tax-challenges-arising-from-the-digitalisation-of-the-economy-october-2021.pdf).

## Three questions that the book answers

1. Large companies in Ireland now pay a tax of at least 15 percent, and not 12.5. How much capital does Ireland lose? (Practice problem 1)
2. In 2023, U.S. housing fell as before a recession, but no recession came. What was missing? (Practice problem 4)
3. Does a higher tax on profits always bring more money to the government? (Practice problem 7)

[Read and run Chapter 17 online](https://quarcs-lab.github.io/macro102-site/notebooks/ch17-investment.html). Each problem has a hint and a solution.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions.
