# Lecture slides: 18. The Government and the Macroeconomy

The deck: https://quarcs-lab.github.io/macro102-site/slides/ch18/

## U.S. federal debt is back where it stood at the end of World War II

[99.5%]
[Debt of the U.S. government, in percent of GDP, in September 2025]

[In 1946, after the war, it was 106.1%. By 1974 it was down to 23.2%. Did the government pay its debt back? And could the same thing happen again?]

Ask the room: is 99.5 percent of GDP a lot? Compared with what: a mortgage of a family, Japan, the United Kingdom after the war? Then ask how the debt became so small by 1974.

Collect two or three explanations and leave them on the board. The class comes back to this number before the end, with one explanation from each act. Do not say yet whether the government paid: this is the first question of the class notebook.

The number is the last point of the book chapter's Fig. 2: debt held by the public (bonds owned outside the federal government) was 99.5 percent of GDP in FY2025, close to the record of 106.1 percent in FY1946.

The debt here is what the federal government owes to the public. 99.5 percent of GDP is about one year of everything that the U.S. economy produces.

The puzzle that runs through the deck: from 1946 to 1974 the debt ratio fell by more than 80 points, while the budget was close to balance in most years. Act II solves it with one line of algebra: when nominal GDP grows faster than the interest rate on the debt, the ratio falls on its own.

The epigraph of the textbook chapter jokes that federal deficits have overtaken the number of stars in the galaxy. The chapter's job is to say when such numbers are a problem and when they are not.

## Today: three questions

- **How big are government budgets and debts?** The United States since the 1930s, and other rich countries.
- **When can a government carry its debt?** Deficits, interest, and the growth of GDP.
- **Why is the future the problem?** Pensions, health, and the choices that they force.

These are the three acts of the deck and the three branches of the mind map on the title slide: the facts, the framework, and its uses.

This chapter has no behavioral model to solve for an equilibrium. It rests on accounting relations that hold every year, in every country, whatever voters and politicians decide. That makes them powerful: every policy proposal has to satisfy them.

The headline result: a government's budget must balance in present value. When GDP grows faster than the interest rate, the debt ratio falls without repayment; rising health spending is the problem that growth will not solve.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch18/ch18-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/ch18-the-government-and-the-macroeconomy.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch18/ch18-class-notebook.ipynb", "sections": {"budget": ["Revenue and spending of the U.S. government", "fig.-1-u.s.-federal-government-revenue-and-spending"], "table": ["The federal budget in one table", "table-18.1-the-federal-budget-in-2023-and-2025"], "debt": ["Debt and deficits in the United States", "fig.-2-federal-debt-and-deficits-in-the-united-states"], "growth": ["Primary deficits and growth", "key-numbers-primary-deficits-and-growth"], "centuries": ["Two centuries of government debt", "beyond-the-united-states-two-centuries-of-government-debt"], "size": ["Government spending around the world", "fig.-3-government-spending-around-the-world-2019"], "net": ["Debt around the world", "fig.-4-debt-gdp-ratios-around-the-world"], "flow": ["The flow budget constraint", "the-flow-budget-constraint"], "present": ["The intertemporal budget constraint", "the-intertemporal-budget-constraint"], "ratio": ["The debt-GDP ratio and sustainability", "the-debt-gdp-ratio-and-sustainability"], "saving": ["Saving, investment, and crowding out", "saving-investment-and-crowding-out"], "invest": ["Investment and the budget deficit", "fig.-5-u.s.-private-investment-and-the-budget-deficit"], "future": ["Spending and revenue until 2056", "fig.-6-u.s.-federal-spending-and-revenues-19502075"], "path": ["What the projection means for the debt", "what-the-projection-means-for-the-debt"], "parts": ["Pensions, health, and all other spending", "fig.-7-components-of-federal-spending-19502075"], "rising": ["The arithmetic of rising health spending", "the-arithmetic-of-rising-health-spending"], "health": ["Health spending in rich countries", "key-numbers-why-health-spending-rises"], "end": ["Concluding remarks", "concluding-remarks"]}};

# Spending, taxes and debt

[Act I]

## The federal budget

[How large is the U.S. federal government, and has it always been this size?]

Ask the room first: what share of GDP does the federal government spend today? Ten percent, twenty, forty? And in the 1930s, before World War II? Collect two or three guesses before showing the chart.

## The war made the federal government big, and spending has outrun revenue since 1970

[Data: Office of Management and Budget, [Historical Tables](https://www.whitehouse.gov/omb/budget/historical-tables/) of the FY2027 Budget, Table 1.2 (receipts and outlays, % of GDP). Chart inspired by Fig. 18.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: federal outlays (spending) and receipts (revenue) as a percentage of GDP, by fiscal year. The U.S. fiscal year 2025 ran from October 2024 to September 2025. The slider picks a period; its averages appear as dotted lines and in the title. The dashed lines at 18 and 20 percent are the textbook's reference levels.

Do live:

1. "FY1934–1939": a small federal government; revenue averaged 5.9 percent of GDP.
2. Point at the war: spending peaked at 42.7 percent of GDP in FY1944.
3. "FY1950–1969": spending 17.6 and revenue 17.0 percent, roughly balanced.
4. "FY1998–2001": the only surpluses since 1969 (revenue 19.4, spending 18.0).
5. "FY1975–2024": spending 21.1 percent, revenue only 17.3 percent.

Point at the two spikes of spending: FY2009 (the Great Recession) and FY2020 (the pandemic).

## A gap of about four points of GDP has opened between spending and revenue

| U.S. federal budget, % of GDP | Spending | Revenue |
|:--------------------------------|:------:|:------:|
| Average 1950–1969 | 17.6 | 17.0 |
| Average 1975–2024 | [21.1] | [17.3] |
| 2025 | 23.1 | 17.3 |

- Revenue is mostly taxes. What is missing is the **deficit**, and the government borrows it.
- Revenue reached 20% of GDP in only two years: 1944 and 2000.

[Revenue has stayed below about 20% of GDP. Spending has not.]

All years are fiscal years: 2025 ran from October 2024 to September 2025. Every deficit adds to the debt, and the next question of the class notebook looks at that.

Numbers: the book chapter's Fig. 1 key numbers. The textbook says spending peaked "just under 44 percent" and revenue was "nearly 21 percent" in 1944; today's OMB tables give 42.7 and 20.5 percent, because 1940s GDP has since been revised up. A good reminder that historical shares change when the denominator is remeasured.

Beyond the federal budget (fig. 1b in the book chapter): the U.S. general government, federal plus state and local, spent 39.6 percent of GDP in 2024 and collected 31.5 percent. That is the measure we use to compare countries in Fig. 3. In the same chart, Norway runs surpluses in 30 of 31 years thanks to oil revenue, and Ireland's spending jumps to 65.0 percent of GDP in 2010, when it rescued its banks.

## Health, Social Security and interest take most of each federal dollar

| Federal budget, 2025                            | % of GDP | Dollars per person |
|:------------------------------------------------|:------------:|:-------------------:|
| **Total spending**                              | **23.1** | **20,500** |
| Health, also Medicare for older people          | 6.5   | 5,800   |
| Social Security: public pensions                | 5.2   | 4,600   |
| Net interest                                    | [3.2] | 2,800 |
| National defense                                | 3.0   | 2,700   |
| Everything else                                 | 5.2   | 4,600   |
| **Total revenue** (income taxes 8.8, payroll 5.8) | **17.3** | **15,300** |
| **Budget balance**                              | **−5.9** | **−5,200** |

[Interest on the debt now costs more than national defense.]

This is our version of Table 18.1, built in the book chapter from OMB's tables. Income security (2.3 percent) and other spending (2.9 percent) are together in the row "Everything else"; corporate taxes (1.5) and other revenues (1.3) complete the revenue side.

The textbook's table shows OMB's March 2023 estimate for FY2023, written before that year was over. The actual numbers came in lower: spending 22.4 instead of 24.2 percent, revenue 16.2 instead of 18.2 percent. Same lesson as in Chapter 2: check the vintage.

The deficit of 5.9 percent of GDP is the same share as in the textbook's table, but net interest has grown from 2.5 to 3.2 percent of GDP. With September 2025 as the end of the year, this is fiscal year 2025. Read three rows only: health, pensions, and interest. Together they take 14.9 of the 23.1 points.

Dollars per person turn abstract shares into something students can picture: about 20,500 dollars of federal spending per resident, 15,300 dollars of taxes.

Ask: which lines would you cut to close a gap of 5,200 dollars per person? Students quickly find that the big lines are health, Social Security and interest, and that interest cannot be cut by a vote.

## The debt after the war

[Notebook question 1 · 4 minutes]

[In 1946, the United States had a debt of 106 percent of GDP. In 1974 it was 23 percent. These are 29 budgets, from 1946 to 1974.]

1. **Predict.** How many of the 29 budgets had a surplus: about 8, about 16, or about 24?
2. **Test.** Run the cell. Count the years in which the budget balance is above zero.
3. **Explain.** What else can make a debt smaller in percent of GDP?

[**Finished early?** Write 1975 and 2007 in the place of the two years. When did the debt fall this time?]

Point at a year to read its number. The budget balance is revenue minus spending, so above zero is a surplus. One surplus, in 1960, is so small that students may miss it. Seven or eight is a good count. The sentence above the graph says that GDP grows too. Ask for the next step: did the government owe fewer dollars in 1974?

The next slides give the answer. Collect predictions first.

## The war debt melted away; recessions and the pandemic rebuilt it

[Data: Office of Management and Budget, [Historical Tables](https://www.whitehouse.gov/omb/budget/historical-tables/) of the FY2027 Budget, Tables 1.2 (surplus or deficit) and 7.1 (federal debt held by the public), % of GDP. Chart inspired by Fig. 18.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: two series with two vertical axes. The budget balance (surplus +, deficit −) is on the left axis; the debt held by the public is on the right axis. The two zeros are aligned, so the dashed line marks zero on both. OMB's debt table starts in FY1940.

Students have just seen the same data in the class notebook, for fewer years. Point at three episodes:

1. The war: deficits of up to 29.6 percent of GDP (FY1943), and the debt at 106.1 percent in FY1946.
2. The long fall: to 23.2 percent by FY1974, with the budget close to balance in most years.
3. The rise since the late 1970s: 47.9 percent by FY1993, down to 31.5 percent after the surpluses of FY1998–2001, then up with the deficits of FY2009 (9.8 percent) and FY2020 (14.5 percent), to 99.5 percent in FY2025.

Hover over a year to read both series.

## The ratio fell by 83 points after 1946 while the budget was roughly balanced

| United States | 1946 | 1974 |
|:--------------------------------|:------:|:------:|
| Debt, in percent of GDP | 106.1 | [23.2] |
| Debt, in billions of dollars | 242 | [344] |
| GDP, in billions of dollars | 228 | 1,483 |

- Only [8] of the 29 budgets had a surplus. The other 21 had a deficit, most of them small.
- In dollars, the debt was larger in 1974 than in 1946.

[The debt did not shrink. The economy became much larger.]

Compare with the predictions of the room. The surpluses came in 1947, 1948, 1949, 1951, 1956, 1957, 1960 and 1969, and most of them were small.

106.1 − 23.2 = 82.9 points. This is the puzzle of the first slide. Act II explains the mechanism: nominal GDP grew faster than the interest rate on the debt.

The dollars: the ratio times the GDP of the fiscal year (the file federal_budget.csv of the book chapter): 106.1 percent of 228.0 billion, and 23.2 percent of 1,482.8 billion. The debt in dollars did fall at first, to 219 billion in 1950, thanks to the surpluses of 1947 to 1949. Then it rose. GDP in dollars includes inflation.

Finished early: from 1975 to 2007 the ratio fell in only a few years, above all from 1993 to 2001 (47.9 to 31.5 percent). The budget had a surplus only from 1998 to 2001.

The textbook's figure has one more debt point, for 1939, from an older edition of OMB's table; our line starts in FY1940.

Debt held by the public excludes bonds held by government trust funds such as Social Security's. It is the measure that matters for financial markets.

## Two centuries of debt

[Is a debt of about 100% of GDP unusual in history, or in other countries?]

Ask: which rich country had the highest debt ratio that you can think of? When? Collect guesses: Japan today, the U.K. after the wars, Greece.

## Britain carried debts above 250% of GDP twice and grew out of both

[Data: International Monetary Fund, [*Public Finances in Modern History*](https://www.imf.org/external/datamapper/datasets/FPP), general government gross debt (`d`), % of GDP; Mauro, Romeu, Binder and Zaman (2015), *Journal of Monetary Economics*. Chart inspired by Fig. 18.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: gross government debt in percent of GDP, for 48 countries, some back to 1800. Gross debt counts all government bonds and loans, also those held by other parts of the government, and all levels of government where the data allow. So the U.S. line lies above Fig. 2's debt held by the public: by 15.1 points in 1946 and 24.9 points in 2024.

Click a country in the legend to add or remove it; the buttons show groups (the textbook's countries, the G7, regions, all).

Do live:

1. Add the United Kingdom: 260 percent of GDP after the Napoleonic wars (1821), 270 percent after World War II (1946), and down to 43 percent by 2007.
2. Add Japan: 258 percent in 2020, 237 percent in 2024, the highest of any rich country.
3. Add Germany: no values for 1914–1924 and 1939–1949, the wars and the hyperinflation. Plotly joins the points on either side with a straight line, so the gap looks smooth. Look at your data.

## Wars build debts; growth and time bring them down

- The debt of the United Kingdom went from [270%] of GDP in 1946 to 43% in 2007, mostly through growth.
- The gross debt of Japan reached [258%] in 2020 without a crisis. In 2024, Italy (135%) and Greece (155%) were also above the United States (122%).
- The series start in different years and have holes. A comparison needs the same measure.

[There is no single debt ratio at which trouble starts.]

Numbers: the book chapter's "two centuries of government debt" section. All 2024 values are IMF gross debt.

The data come from Mauro, Romeu, Binder and Zaman (2015), "A modern history of fiscal prudence and profligacy", Journal of Monetary Economics. The IMF asks users to cite it.

The textbook's point: what lenders accept depends on growth prospects, the ability to collect taxes and the credibility of the government and the central bank. Britain in 1821 and 1946 had a long record of repaying; that credibility let it carry very high debts. Countries without that record have defaulted at much lower ratios (the textbook cites Latin America in the 1980s, Russia in 1998, Greece in 2011 and Argentina in 2020).

## A debt above 100 percent of GDP is not a crisis by itself

[A government that owes more than one year of GDP must soon have a crisis.]

[The United Kingdom owed [270%] of GDP in 1946, and Japan [258%] in 2020. Both could carry it. Other governments stopped paying with much less debt. What counts is whether lenders trust the budget, the growth, and the taxes of the future.]

The numbers are gross debt from the figure before (IMF, Public Finances in Modern History). Gross debt counts all bonds and loans, also those that another part of the government holds. So it is higher than the debt held by the public of the first slide: 122 against about 97 percent for the United States in 2024.

What lenders accept depends on the record of a country, on its growth, and on its power to collect taxes. The textbook has examples of defaults: Latin America in the 1980s, Russia in 1998, Greece in 2011 and Argentina in 2020.

Do not say that debt does not matter. The next act shows when it does.

## Six governments

[Notebook question 2 · 4 minutes]

[Compare what six governments spend, in percent of GDP: France, Japan, South Korea, Sweden, the United Kingdom, and the United States. All levels of government count, also states and cities.]

1. **Predict.** Put the six in order for 2024. Is the United States second, fourth, or sixth?
2. **Test.** Run the cell. Then write 2007 in the place of 2024, and run it again.
3. **Explain.** In which country did the government grow most in these 17 years? What could be the reason?

[**Finished early?** Write 2020 as the year. Why are all six numbers so high?]

Let students write the whole order before they run the cell. Ask one student why the size in dollars would be a bad measure here.

The next slides give the answer. Collect predictions first.

## The U.S. government is among the smallest of the rich countries

[Data: OECD, *Government at a Glance*, general government expenditure, % of GDP (`DSD_GOV@DF_GOV_PF_YU`, measure `GE`), via the [OECD Data Explorer](https://data-explorer.oecd.org/). Chart inspired by Fig. 18.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: general government spending (central, state and local together) as a percent of GDP, for six countries, in 2019 (the last year before the pandemic, as in the textbook) and 2024 (the latest year with data for all six). Each bar shows its value. Hover for the exact number.

Point at the order in 2019: South Korea 31.9, Japan 37.8, the U.S. 38.2, the U.K. 40.5, Sweden 49.8, France 55.3 percent.

Then at 2024: spending was higher in all six countries, by 0.6 points in Sweden up to 5.7 points in the U.K. (46.2 percent).

## The United States is fourth of six, and South Korea grew most

| % of GDP | 2007 | 2024 | Change |
|----------------|:---:|:---:|:---:|
| France | 53.6 | 57.3 | +3.7 |
| Sweden | 49.4 | 50.5 | +1.0 |
| United Kingdom | 40.9 | 46.2 | +5.3 |
| United States | 37.4 | [39.6] | +2.2 |
| Japan | 34.3 | 38.7 | +4.5 |
| South Korea | 26.9 | 35.1 | [+8.1] |

- The United States: in 2019, the 11th lowest of 38 rich countries.
- South Korea is richer and older now, and pays more for health.

[A budget that is large in dollars can be small for its economy.]

Compare with the predictions of the room. The changes are computed from the exact numbers, so they can differ by 0.1 from the rounded ones.

Why South Korea? The slide gives one possible reason, and the data here do not prove it. Public and private health spending there was 2.6 percent of GDP in 1970, and 8.4 percent in 2023: see the figure on health in Act III.

Finished early: in 2020 the pandemic raised spending, and GDP fell. The United States spent 47.3 percent, and the United Kingdom 51.8.

In 2019, the four large countries of the euro area averaged 47.8 percent, and in 2024 50.6 percent. Data are revised: the number of South Korea for 2019 is now 2.0 points lower than in the textbook, and Japan is now below the United States.

Numbers for 2019: the book chapter's Fig. 3 key numbers and its data-revision check. The 2023 edition of the OECD data, which the textbook used, reproduces all six printed bars within 0.1 point; today's data differ by up to 2.0 points (Korea) and 1.1 points (Japan).

The animation of all 38 OECD countries from 2007 to 2024 (fig. 3b in the book chapter) shows the two recessions: in 2009 and 2020 spending jumped almost everywhere, while GDP fell.

The difference between the U.S. and Europe is mostly health and pensions paid through the government. In the U.S. much health spending is private (Fig. 8 counts both), so a smaller government does not mean a smaller health bill.

## Debt around the world

[Which rich countries owe the most, after we subtract what their governments own?]

Ask: is a government with large debts but also a large oil fund or pension fund really in debt? This introduces net debt: liabilities minus financial assets.

## Net debt rose almost everywhere after 2007, and fell back after 2021

[Data: OECD government financial balance sheets, general government net financial worth (`BF90`, `DSD_NASEC20@DF_T720GOV_A`), divided by GDP (`DSD_NAMAIN10@DF_TABLE1_EXPENDITURE`), via the [OECD Data Explorer](https://data-explorer.oecd.org/). Chart inspired by Fig. 18.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: net debt, the debt of all levels of government minus the financial assets they own, in percent of GDP, from 1995, for 39 countries. It starts with the textbook's five countries in the textbook's colors (Italy, Japan, the U.S., the U.K., Germany). Click names in the legend, or a button for a group. The vertical axis widens when a country leaves the default scale.

Do live:

1. The five: Japan from 18 percent in 1995 (the Economic Outlook series) to a peak of 124 percent in 2020; Italy peaks at 152 percent and the U.S. at 122 percent; Germany falls after 2011, to 22 percent in 2025.
2. Add Norway: −414 percent of GDP in 2024. Its oil fund is worth more than four years of GDP.
3. Add Canada: from 96.5 percent in 1996 to 15.8 percent in 2025.

## In 2024 the U.S. had the third-highest net debt of 36 countries

- The United States had [109.5%] of GDP, after Italy (122.8%) and Greece (121.9%).
- In the United Kingdom the ratio fell from 101% to 68% between 2021 and 2022. Interest rates jumped, so old bonds lost value, and inflation raised nominal GDP.
- The net debt of Japan was 93.7% of GDP in 2023, far below its gross debt.

[A debt ratio moves with interest rates, inflation, and asset prices, not only with deficits.]

Numbers: the book chapter's Fig. 4 key numbers and data check. Assets and bonds are valued at market prices here. The textbook gives two numbers for Japan in two places: "more than 126 percent in 2021" and "more than 140 percent in 2023". Neither series reaches 140 percent; the gross debt, before subtracting the government's assets, is much higher, which may explain the second number. When two numbers in a text disagree, check them in the data.

The fall of 2022 is not an austerity story. Higher interest rates lowered the market value of long-term bonds issued at low rates, and high inflation raised nominal GDP, the denominator. Both effects lowered measured ratios, most likely more than any change in deficits. Act II's inflation slide explains why surprise inflation erodes debt.

Japan's column in the main figure starts in 2005 for the balance sheets; 1995–2005 come from a similar OECD Economic Outlook series (dotted in the book's Fig. 4). The two differ by 3.4 points in 2005.

# The budget arithmetic

[Act II]

## Every year, what the government uses must equal what it raises

$$\underset{\text{uses}}{G_t + Tr_t + iB_t} \;=\; \underset{\text{sources}}{T_t + \Delta B_{t+1} + \Delta M_{t+1}}$$

- $G$: purchases. $Tr$: transfers, such as pensions. $iB$: interest (rate $i$, debt $B$).
- $T$: taxes. $\Delta B$: new debt. $\Delta M$: new money (zero here).

$$B_{t+1} = (1+i)\,B_t + \underset{\text{primary deficit; now } G \text{ includes } Tr}{G_t - T_t}$$

[Debt works like a credit card: the old balance, plus interest, plus what you spend beyond your income.]

The flow budget constraint, equations (1) and (2) of the book chapter's Model overview. $B_t$ is the debt at the start of year t; $\Delta B_{t+1} = B_{t+1} - B_t$ is new borrowing; $\Delta M_{t+1}$ is new money. The U.S. Treasury does not pay its bills by printing money (the fiscal side of inflation was Chapter 8), so we drop it. From the second equation on, transfers are part of $G_t$.

Derivation in two steps: borrowing covers the total deficit, $\Delta B_{t+1} = G_t + iB_t - T_t$; then add $B_t$ to both sides and group $B_t + iB_t = (1+i)B_t$.

Dividing by $B_t$: the debt grows at the rate $i + (G_t - T_t)/B_t$. A balanced primary budget means the debt grows at the rate i; a balanced total budget means it stays put; to hold the dollar debt constant, the primary surplus must equal the interest bill.

U.S. numbers (book chapter, Fig. 2 key numbers): in FY1999 the total surplus was 1.3 percent of GDP but the primary surplus 3.8 percent, because 2.5 percent went to interest. In FY2025 the total deficit of 5.9 percent was 3.3 percent interest and only 2.6 percent primary deficit.

## The primary deficit leaves out the interest

| Deficit | Formula | Counts the interest? |
|:--------------------------|:--------------------:|:----------------:|
| **Primary** deficit | $G_t - T_t$ | no |
| **Total** deficit, in the news | $G_t + iB_t - T_t$ | yes |

- The primary deficit shows what the policy of this year adds to the debt.
- The interest is the price of the debt of the past.
- A **surplus** is a deficit below zero.

Both measures return in this act and in the next one, so give the room a moment. Newspapers and the budget table of Act I use the total deficit.

Ask: which of the two can a new government change in its first year? (The primary one. The interest on old bonds is already fixed.)

## "Balanced" depends on whether interest is counted

[If the government balances its budget, its debt stops growing.]

[Only if the **total** budget balances. With a balanced **primary** budget the debt still grows at the interest rate, because the interest is borrowed. In 2025 the primary deficit of the United States was 2.6% of GDP. The total deficit, with interest, was [5.9%].]

A common confusion in news coverage and in student answers. Fiscal plans often target the primary balance because it measures what current policy adds; the interest bill is the cost of past borrowing.

The two numbers of the slide leave 3.3 percent for interest. The table of Act I has 3.2: the primary deficit comes from another table of the same office, and the total is rounded.

The distinction becomes more important as the debt grows: at a debt of 100 percent of GDP, every point of interest is a point of GDP in the total deficit. In FY2025 net interest (3.2 percent of GDP in Table 18.1) exceeded national defense (3.0 percent).

## Over time, the budget must balance in present value

$$\underset{\text{spending}}{G_1 + \frac{G_2}{1+i}} \;+\; \underset{\text{initial debt}}{(1+i)B_1} \;=\; \underset{\text{taxes}}{T_1 + \frac{T_2}{1+i}}$$

- Period 1 is now, and period 2 is all the years to come.
- **Present value:** an amount of later, divided by $1+i$, is what it is worth today.
- With $i = 5\%$, a tax cut of 100 today means [105] more in taxes tomorrow.

[A tax cut without a spending cut is a tax that comes later.]

The intertemporal budget constraint, equation (3). Derivation: write equation (2) for periods 1 and 2; nobody lends after period 2, so $B_3 = 0$; solve the period-2 constraint for $B_2 = (T_2 - G_2)/(1+i)$ and substitute into the period-1 constraint. With more periods each extra term is discounted once more. The full derivation is in the book chapter's Model overview.

Equivalent form, equation (4): the present value of the budget balances equals $(1+i)B_1$. A deficit in one period must be matched by a surplus of equal present value in another, and a government that starts in debt needs surpluses large enough to pay it.

The book chapter's Check 2: initial debt 25 trillion, spending 7 trillion in each period, taxes 5 trillion in period 1. Then $B_2$ = 28.25 trillion and period-2 taxes must be 36.66 trillion: both sides of equation (3) equal 39.917. Check 3: cutting period-1 taxes by 1 trillion raises period-2 taxes by 1.05 trillion.

"Period 2" can stand for the whole future. The constraint does not say when, only that the present values must add up.

## Later taxes react to four changes of today

| A rise of one dollar in ...        | changes $T_2$ by | why                                   |
|-----------------------------------|:----------------:|---------------------------------------|
| $T_1$ (a tax cut is a fall)       | $-(1+i)$         | borrowed today, repaid with interest  |
| $G_1$                             | $+(1+i)$         | the same: financed by borrowing       |
| $G_2$                             | $+1$             | paid in the same period               |
| the initial debt $B_1$            | $+(1+i)^2$       | interest accumulates for two periods  |

[A debt that waits one more period costs interest once more.]

A slide for home: the predictions of the equation on the slide before, one change at a time. All other terms stay as they are. The book chapter's Check 3 has the first row: cutting the taxes of period 1 by 1 trillion raises the taxes of period 2 by 1.05 trillion.

## The timing of taxes can change; their present value cannot

- **Ricardian equivalence:** families see the later taxes, save the whole tax cut, and do not consume more (Chapter 16). In the data, they save at most about half of it.
- **Generational accounting:** if "later" is decades away, the people who pay are not the people who had the benefit.

[Debt moves a burden to later years and to other people. Is that fair? It depends on who gains from the spending.]

Once spending and the initial debt are set, the equation of the slide before fixes the present value of all taxes. Only their timing can change.

Ricardian equivalence goes back to Barro (1974, Journal of Political Economy). It needs households that look far ahead, can borrow and lend freely, and care about the heirs who will pay the later taxes. Most evidence finds that private saving offsets only part of a deficit; the textbook says at most about half. We test it with Fig. 5.

Generational accounting is due to Auerbach, Gokhale and Kotlikoff (1994, Journal of Economic Perspectives). It computes the lifetime net taxes that current policy implies for each birth cohort, and the extra taxes future cohorts would need to satisfy the intertemporal constraint.

The textbook's example of a fair transfer: World War II. The generation that fought it bore the casualties and the rationing; borrowing let later generations, who also benefited from the victory, share the cost.

Ask: is borrowing to fight climate change more like the war, or more like borrowing for current consumption?

## Everything is paid, except the interest

[Notebook question 3 · 4 minutes]

[Islandia has a debt of 100 percent of its GDP. Taxes pay for all public spending, but not for the interest. The interest rate is 4 percent, and GDP grows by 4 percent a year.]

1. **Predict.** The interest rate rises to 6 percent for good. After 60 years, is the debt 100, 220, or more than 300 percent of GDP?
2. **Test.** Move the slider **i** from 0.04 to 0.06.
3. **Explain.** Taxes pay for all spending. So what moves the debt from one year to the next?

[**Finished early?** Move **g** to 0.08. What happens now?]

Islandia is the imaginary country of the book. Both numbers, the interest rate and the growth of GDP, include inflation. Let students run the cell first: with 4 and 4 percent the line is flat.

The next slides give the answer. Collect predictions first.

## Interest on interest: the debt ratio triples in 60 years

$$b_t = \frac{1+i}{1+g}\,b_{t-1} \qquad\Longrightarrow\qquad b_{60} = 100\left(\frac{1.06}{1.04}\right)^{60} = 314$$

| Debt $b$, in % of GDP | Year 10 | Year 30 | Year 60 |
|:--------------------------------|:------:|:------:|:------:|
| $i = 4\%$, growth $g = 4\%$ | 100 | 100 | 100 |
| $i = 6\%$, growth $g = 4\%$ | 121 | 177 | [314] |

[The interest is borrowed, so the debt grows by 6 percent a year, and GDP only by 4. And there is interest on the interest, so 220 is too low.]

Compare with the predictions of the room. The letter b is the debt in percent of GDP: the debt grows with the factor 1 + i, and GDP with the factor 1 + g. The exact number is 313.6.

Those who said 220 added 2 points each year. In year 1 the ratio does rise by about 2 points (1.9), but 2 percent of a larger ratio is more than 2 points.

Finished early: with g = 0.08 the ratio falls to 33 percent after 60 years. The debt still grows by 6 percent a year in money, but GDP grows faster.

## A balanced primary budget still lets the debt grow at the interest rate

| Debt \$5 tn, GDP \$20 tn, $i = 5\%$, $g = 4\%$ | year 1 | year 2 | year 3 |
|-----------------------------------------------------------|:------:|:------:|:------:|
| (a) primary balance, $T = G$: debt (\$ tn)                | 5.250  | 5.512  | 5.788  |
| (a) debt-GDP ratio (%)                                    | 25.24  | 25.48  | 25.73  |
| (b) total balance, $T = G + iB$: debt (\$ tn)              | 5.000  | 5.000  | 5.000  |
| (b) debt-GDP ratio (%)                                    | 24.04  | 23.11  | 22.22  |

- In (a) the government borrows to pay the interest. The debt grows by [5%] a year, and the ratio by about 1% a year ($i - g$).
- In (b) a primary surplus of \$0.25 tn pays the interest. The debt is constant, and the ratio shrinks by about [4%] a year ($g$).

A slide for home, with other numbers than the question. The book chapter's Check 1, based on Exercise 5 of the textbook: a government that owes 5 trillion dollars at 5 percent interest, with GDP of 20 trillion growing at 4 percent a year.

Case (a), primary budget balanced: the total deficit equals the interest bill, 0.250, then 0.263, then 0.276 trillion. The ratio grows by 0.96 percent a year, exactly 1.05/1.04 − 1.

Case (b), total budget balanced: taxes pay spending and interest, a primary surplus of 0.25 trillion. The ratio falls by 3.85 percent a year, about the growth rate of GDP.

Ask: which of the two would a politician call "a balanced budget"? Both. So always ask which budget is meant, as on the slide about the common mistake.

## What matters is the debt relative to GDP

$$b_t = \frac{1+i}{1+g}\,b_{t-1} + d_t \qquad\Longrightarrow\qquad b_t - b_{t-1} \;\approx\; (i-g)\,b_{t-1} + d_t$$

- $b$ is the debt in percent of GDP, and $d$ is the primary deficit in percent of GDP.
- $g$ is the growth of **nominal** GDP, with inflation. $i$ is a nominal rate too.
- **New debt:** each primary deficit adds to the ratio.
- **Old debt:** a race between interest and growth.

[Taxes come from GDP. So GDP is the right measure for a debt.]

Ask the room which of the two wins the race when i = 6 and g = 4, as in the question before. Do not show the opposite case yet: it is the next question.

Equations (5) and (6). Derivation: divide equation (2) by $Y_t$; write $B_t/Y_t = b_{t-1}/(1+g)$; subtract $b_{t-1}$ and use $(1+i)/(1+g) - 1 = (i-g)/(1+g)$. The approximation drops the division by 1 + g, close to 1 when g is a few percent.

The same result from the growth rules: with a balanced primary budget the debt grows at i and GDP at g, so the ratio grows at about i − g. With a balanced total budget the debt is constant, so the ratio shrinks at about g. The slide for home has an example: +0.96 percent and −3.85 percent a year.

Both i and g are nominal: both include inflation. The textbook's analogy: lenders lend more to someone whose income is high and rising.

Notation reminder: the statistical tables report the ratio as end-of-year debt over that year's GDP, which is why $b_t = B_{t+1}/Y_t$ in the book chapter.

## Ten years without a payment

[Notebook question 4 · 4 minutes]

[In 1950, the U.S. debt was 78.6 percent of GDP. Interest was 2.3 percent, and GDP grew by 6.3 percent a year. Suppose that taxes paid for everything except the interest.]

1. **Predict.** After ten years, is the debt about 79, 54, or 39 percent of GDP?
2. **Test.** Read year 10. Then move the slider **g** from 0.063 to 0.02.
3. **Explain.** Did the debt in dollars fall? If not, what changed?

[**Finished early?** Put **g** back, and move **d** to 2. Does the debt still fall?]

The growth of 6.3 percent is nominal: it includes inflation. Both rates are averages of the 1950s from the book chapter (practice problem 7).

The next slides give the answer. Collect predictions first.

## From 79 to 54 percent of GDP in ten years, with nothing paid back

| Ten years, primary budget balanced | Growth a year | Year 10 |
|:--------------------------------|:------:|:------:|
| Debt in dollars | 2.3% | 1.26 times |
| GDP in dollars | 6.3% | 1.84 times |
| Debt in percent of GDP | | $78.6 \times \tfrac{1.26}{1.84} \approx$ [54] |

- The government owed *more* dollars than before. GDP grew faster.
- With a growth of 2%, the ratio does not fall. It rises to 81%.

[When $g > i$, an economy outgrows its debt.]

Compare with the predictions of the room. The exact numbers are 1.255, 1.842, and 53.6 percent. Those who said 39 took 4 points away each year. But growth takes away 4 percent of what is left.

The model leaves out the primary budget. In fact the ratio was 44.3 percent in 1960, because there were also primary surpluses in these years, about 1 percent of GDP a year. In dollars, the true debt rose from 219 billion in 1950 to 237 billion in 1960. The next slide separates the two parts for the years from 1950 to 1974.

The rates 2.31 and 6.29 percent are the averages of the 1950s in the solution of practice problem 7.

Finished early: with a primary deficit of 2 percent every year, the ratio still falls, to 70 percent after ten years. It settles near 53 percent.

## Growth, not repayment, paid for most of the war debt

| Change in the U.S. debt ratio, points of GDP | Total | From primary deficits | From interest minus growth |
|-----------------------------------------------|:-----:|:---------------------:|:--------------------------:|
| 1950–1974 | −55.4 | −14.1 | [−41.3] |
| 1981–1993 | +22.7 | +14.6 | +8.1 |
| 2001–2008 | +7.7 | +6.0 | +1.7 |
| 2007–2025 | +64.3 | [+80.5] | −16.2 |

- After the war, three quarters of the fall came from growth above the interest rate.
- Since 2007, primary deficits raised the ratio, and growth held it back a little.

All years are fiscal years. The book chapter's `debt_change_parts`: the change in the ratio minus the sum of primary deficits is the term $(i-g)\,b/(1+g)$ of equation (6), summed over the years. Primary balances come from revenue and spending excluding interest, available from FY1950.

FY1950–1974: the ratio fell by 55.4 points; primary surpluses paid for 14.1 of them, and 41.3 came from growth (plus inflation) outpacing the interest rate. FY2007–2025: primary deficits added 80.5 points, but low interest rates and the inflation of 2021–23 offset 16.2 of them.

Hall and Sargent (2011, American Economic Journal: Macroeconomics) do a finer decomposition of the post-war decline into growth, inflation and the returns paid to bondholders, and reach the same conclusion: the U.S. grew and inflated its way out of most of the war debt.

The textbook calls growth one of the "magic elixirs" of budget problems.

## The U.S. did not repay its war debt

[After World War II, the U.S. paid down its debt with years of budget surpluses.]

[From 1950 to 1974, new bonds replaced the old ones. The ratio fell by 55.4 points, and primary surpluses explain only [14.1] of them. The rest came from a GDP that grew faster than the debt.]

The myth is attractive because it fits the household analogy: a family that borrowed in bad times pays it back in good times. The government did run modest primary surpluses after the war, but the decisive force was the denominator.

Ask: why did nominal GDP grow faster than the interest rate in those years? Strong real growth (the golden age of the 1950s and 1960s), inflation at times above what bondholders expected, and interest rates on government debt kept low by regulation and, until 1951, by the Federal Reserve.

The next slide looks at inflation: only the unexpected part helps.

## Only surprise inflation erodes the debt

[Inflation shrinks the debt ratio, so a government with a large debt can just let prices rise.]

[Lenders ask for a higher interest rate when they expect inflation, so $i$ and $g$ rise together. Then nothing changes: with 0% or with 4% of expected inflation, the ratio after ten years is the [same]. Only inflation that surprises the lenders helps the government.]

The Fisher equation (Chapter 8): $1 + i = (1+r)(1+\pi)$ and $1 + g = (1+g_{real})(1+\pi)$. The inflation factor cancels: $(1+i)/(1+g) = (1+r)/(1+g_{real})$, and this ratio drives the debt.

The book chapter's Check 6 has a real interest rate of 1 percent and real growth of 2 percent. With π = 0, i = 1.00 and g = 2.00 percent; with π = 4 percent, i = 5.04 and g = 6.08 percent. The debt ratio after 10 years is 99.735 percent in both cases.

The surprise inflation of 2021–23 is part of the −16.2 points in the table of the four periods, and part of the fall in measured net debt in 2022 (Fig. 4). But a government cannot surprise lenders forever: once they expect inflation, they demand a higher i. This is why very high debts raise fears of inflation, and why central bank independence matters (Chapter 8).

## The surplus that keeps the debt ratio constant, in five steps

| Step | Reason |
|:----------------------------------------------|:------------------------------------------------------|
| $b_t = \tfrac{1+i}{1+g}\,b_{t-1} + d$ | the equation of the debt ratio |
| $b = \tfrac{1+i}{1+g}\,b + d$ | constant: this year is like last year |
| $-d = \left(\tfrac{1+i}{1+g} - 1\right) b$ | a surplus is a deficit below zero |
| $-d = \tfrac{i-g}{1+g}\,b$ | write $1$ as $\tfrac{1+g}{1+g}$ |
| $-d = \tfrac{0.05-0.04}{1.04} \times 99.5 = 0.96$ | $i = 5\%$, $g = 4\%$, in percent of GDP |

[The higher the debt, and the larger the gap $i - g$, the larger the surplus that a government needs just to stand still.]

Write the first line on the board and let students do the second and the third one. This is equation (7) of the book chapter.

The last line has the debt ratio of the first slide. A surplus of 0.96 percent of GDP every year does not lower the debt ratio: it only keeps it at 99.5 percent. The book chapter's Check 5 runs it for 31 years, and the ratio stays at 99.50.

Ask: what changes if i is 3 percent? (The sign: −0.96. The government can have a small primary deficit every year.) This leads to the next slide.

## Whether a debt is sustainable depends on $i$ versus $g$

| Growth 4% | What happens to the debt ratio | To hold 99.5% of GDP |
|:-----------------|:------------------------------------------------------|:------------------------------|
| $i < g$: 3% | it settles, even with a deficit in every year | a primary **deficit** of 0.96% |
| $i = g$: 4% | it adds up all the primary deficits | a primary balance of zero |
| $i > g$: 5% | it grows without limit, unless there is a surplus | a primary **surplus** of [0.96%] |

[A debt is **sustainable** when the ratio does not grow without limit. That depends on two things: the race between $i$ and $g$, and the primary balance.]

Read the table from the middle row. With i = g old debt neither grows nor shrinks compared with GDP, so only new primary deficits count. The first row has a small bonus from growth, and the last row a small bill. Both are the number of the slide before, 0.957 percent of GDP, with the opposite sign.

Lenders react. If they start to doubt the government, they ask for a higher i, and a country can slide from the first row to the last one. The slide for home on the tipping point shows how.

## The ratio settles only when growth is faster than interest

$$b_t = b^* + \left(\frac{1+i}{1+g}\right)^{t}(b_0 - b^*), \qquad b^* = \frac{1+g}{g-i}\,d$$

- $i = 3\%$, $g = 4\%$, and a deficit of 2% every year: the ratio goes to $b^* = 208\%$, very slowly.
- $i = 5\%$, $g = 4\%$, and a surplus of 1%: $b^* = 104\%$ is a **tipping point**. Below it the ratio falls, and above it the ratio grows without limit.

[With $i > g$, a small bad surprise can push a debt over the edge.]

Equation (7) is the primary surplus that holds the ratio constant; equation (8) is the closed-form path for a constant primary deficit d, with $a = (1+i)/(1+g)$. Each year the gap to $b^*$ is multiplied by a.

The book chapter's Check 5:

- i = 5, g = 4: the stabilizing surplus is 0.957 percent of GDP; with it the ratio stays at 99.50 percent for 31 years.
- i = 3, d = 2: $b^*$ = 208 percent, reached only slowly: after 31 years the ratio is 127.58 percent (simulated and closed form agree). The gap shrinks by about 1 percent a year.
- i = 5 with a primary surplus of 1 percent: the tipping point is 104.0 percent. Starting at 99.5 percent the ratio drifts down to 97.9 after 31 years; starting at 108.5 it climbs to 110.1.

Confidence and default: if lenders start to doubt repayment, they ask for a higher i, which raises a and the required surplus, and can tip a stable ratio into an explosive one. The fear can fulfill itself.

## At a debt near 100% of GDP, a point of interest weighs as much as a point of deficit

| A rise of one point in ...            | changes $b_t - b_{t-1}$ by about | at $b_{t-1} = 99.5\%$ |
|---------------------------------------|:--------------------------------:|:---------------------:|
| the primary deficit $d_t$             | $+1$ point                       | $+1$ point            |
| the interest rate $i$                 | $+b_{t-1}/100$ points            | [+1 point]      |
| nominal GDP growth $g$                | $-b_{t-1}/100$ points            | [−1 point]      |

[The higher the debt, the more the ratio reacts to interest rates and growth, and the less it is under the control of current policy.]

Comparative statics of equation (6), holding last year's ratio fixed. The book chapter's Check 6: one point more interest at a ratio of 99.5 percent raises the yearly change by 0.957 points, that is $b/(1+g)/100$, about $b/100$.

The policy meaning: a government with a debt of 100 percent of GDP is exposed to the bond market. If interest rates rise by two points, the deficit would have to fall by about two points of GDP just to keep the ratio on its old path. When the U.S. debt was 30 percent of GDP, the same rise in rates mattered a third as much.

## Private, government, and foreign saving pay for investment

$$\underset{\text{private saving}}{(Y-T-C)} + \underset{\text{government saving}}{(T-G)} + \underset{\text{foreign saving}}{(IM-EX)} = I$$

| Islandia, % of GDP | Private | Government | Foreign | Investment |
|:------------------|:-----:|:-----:|:-----:|:-----:|
| | 16 | −3 | 5 | [18] |

- $C$: consumption. $IM - EX$: imports minus exports, the money that foreigners lend.
- A deficit is **negative saving**: the government uses the saving of others.

[In the end, every machine and every building is paid for by the saving of somebody.]

Equation (9), from the national income identity of Chapter 2: subtract C, G and EX − IM from both sides of Y = C + I + G + EX − IM, then add and subtract T. Here G is government purchases only.

The book chapter's Check 7, in percent of GDP: C 67, I 18, G 20, EX 11, IM 16, T 17. Private saving 16 + government saving −3 + foreign saving 5 = 18 = I.

The next question of the class notebook uses the same numbers.

## The Treasury spends more, and the neighbor does not lend more

[Notebook question 5 · 4 minutes]

[In percent of GDP, the Treasury of Islandia spends 4 more on the coast guard. Households save as much as before, and Mainland lends 5, not more.]

1. **Predict.** Investment is 18. After the change, is it 18, 16, or 14?
2. **Test.** Move the slider **G** from 20 to 24. Then move **I** until 5 come from abroad again.
3. **Explain.** Who pays for the coast guard in the end?

[**Finished early?** Households now save 2 more: move **C** from 67 to 65. How much investment can Islandia keep?]

The text above the graph asks for another change, a lower T. Tell students to follow the steps here. It also says how much comes from abroad, so students can read the number while they move the slider.

The next slides give the answer. Collect predictions first.

## The coast guard is paid with 4 points of investment

$$\text{change of } I = -(1-\theta-\phi) \times \text{larger deficit}, \qquad \text{here } 4$$

| Who saves? | Households $\theta$ | Foreigners $\phi$ | Investment |
|:--------------------------|:------------------:|:------------------:|:----------------:|
| nobody (question 5) | 0 | 0 | 18 − 4 = [14] |
| households, half | 0.5 | 0 | 18 − 2 = 16 |
| households, all | 1 | 0 | 18 |
| both, half each | 0.5 | 0.5 | 18 |

[**Crowding out:** a deficit takes the place of investment, if nobody saves more.]

Compare with the predictions of the room. Government saving goes from −3 to −7, private saving stays at 16, and foreigners lend 5. So 16 − 7 + 5 = 14 is left for investment.

Equation (10) of the book chapter writes Δ for the larger deficit. Of this, θ is the share that private saving makes up, and φ the share that foreign saving makes up. The third row is Ricardian equivalence, from the slide on the timing of taxes.

Finished early: when households save 2 more, consumption is 65, and investment can be 16.

The evidence: private saving rises by no more than about half of a deficit. So without foreigners, at least half of a deficit comes out of investment. The next figure shows what happened in the United States.

## Crowding out

[From 1960 to 1979, the federal deficit was 2.2% of GDP on average. From 1980 to 2025 it was 4.1%. Was private investment lower, the same, or higher after 1980?]

A short prediction by show of hands. The identity of the slides before says a deficit must come out of investment unless private or foreign saving rises. Which happened?

## Deficits nearly doubled after 1980, yet the investment rate did not fall

[Data: U.S. Bureau of Economic Analysis via FRED: gross private domestic investment ([`GPDI`](https://fred.stlouisfed.org/series/GPDI)), net federal government saving ([`FGDEF`](https://fred.stlouisfed.org/series/FGDEF)), [`GDP`](https://fred.stlouisfed.org/series/GDP). Chart inspired by Fig. 18.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: gross private domestic investment and federal government saving (the federal budget balance from the national accounts), both in percent of GDP, by calendar year. The slider picks 1960–1979 or 1980–2025; the averages appear as dotted lines and in the title. A third series, private plus foreign saving, is hidden: click its name in the legend. By equation (9) it is the gap between the two lines.

Do live:

1. Move between the two periods: investment 17.3 then 17.7 percent; government saving −2.2 then −4.1 percent.
2. Point at the 1990s: government saving rose from −5.1 percent (1992) to +1.6 percent (2000), investment from 15.3 percent (1991) to 19.9 percent.
3. Show the hidden series: it rose when deficits grew, to 31.4 percent of GDP in 2020.

## Investment stayed the same, because other saving filled the gap

- Investment was [17.3%] of GDP before 1980 and [17.7%] after, although deficits were almost twice as large.
- Private and foreign saving together rose by 2.4 points of GDP, and covered the larger deficits.
- From one year to the next, a larger deficit and lower investment often come together. The correlation of the changes is [0.55].

[Over decades, other saving filled the gap.]

Numbers: the book chapter's Fig. 5 key numbers. The correlation of the levels is only 0.29. Private + foreign saving averaged 19.44 percent of GDP in 1960–1979 and 21.86 percent in 1980–2025.

Foreign saving, the current account deficit, is the topic of Chapter 19. The U.S. has borrowed from the rest of the world since the 1980s; that is one reason crowding out has been smaller than the identity alone would suggest.

The textbook's summary: the U.S. debt ratio is not especially large by international standards, and foreign saving has kept investment close to its post-war average. The worry is the future (Act III).

## A correlation between deficits and investment does not prove crowding out

[Deficits and investment fall together, so deficits must be crowding out investment.]

[In a recession, investment and taxes fall, and spending rises. So both lines fall for the same reason. The correlation of the yearly changes is positive in all 36 OECD countries with data. The median is [0.41].]

Numbers: the cross-country version of Fig. 5 (fig. 5b in the book chapter), from 0.01 in Colombia to 0.75 in Japan, with the general government budget balance (net lending) and private investment from the OECD. The U.S. correlation with this measure is 0.62, close to the 0.55 of the federal measure.

A third variable, the business cycle, drives both series. To measure crowding out we would need changes in deficits that are not caused by the cycle, for example tax laws passed for long-run reasons. This is the identification problem every policy student meets again in empirical work.

Ireland, in the same chart: the budget balance fell to −32.2 percent of GDP in 2010, when the government rescued its banks; investment jumped to 51.5 percent of GDP in 2019 for an accounting reason (multinationals moving intellectual property, Chapter 17).

# The fiscal problem ahead

[Act III]

## Entitlements

[Which programs made federal spending grow since 1950, and what do official projections expect?]

Ask: name the three biggest federal programs. Students usually name defense first. The chart shows Social Security, Medicare and Medicaid.

## Entitlements (pensions and health programs) are now more than half of spending without interest

[Data: Office of Management and Budget, [Historical Tables](https://www.whitehouse.gov/omb/budget/historical-tables/) (FY2027 Budget), Tables 1.2, 3.1 and 8.5; Congressional Budget Office, [*The Long-Term Budget Outlook: 2026 to 2056*](https://www.cbo.gov/data/budget-economic-data). Chart inspired by Fig. 18.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Entitlements are programs that pay everybody who meets the rules: pensions and health insurance above all.

How to read it: three series in percent of GDP: revenue, federal spending excluding interest, and the three big entitlement programs (Social Security, Medicare and Medicaid, with CHIP and the health insurance tax credits as CBO counts them). Solid lines are actual data (OMB, to FY2025); dashed lines are CBO's projections of February 2026, to 2056. The markers are the textbook's CBO projections of 2002, read every ten years from its figure; click "CBO 2002 (textbook)" in the legend to hide them.

Point at:

1. Entitlements: 0.3 percent of GDP in 1950, 7.1 percent in 2000, 11.2 percent in 2025, 14.1 percent projected for 2056.
2. Revenue: between 14 and 20 percent of GDP for 75 years; CBO projects 17.5 to 18.8 percent.
3. The 2002 markers: much steeper than the new projection, but actual spending since 2002 was far above the old projection in 2009–12 and 2020–21.

## Under current policy, spending without interest stays about 2 points above revenue

| % of GDP | 2025 | 2056, projection |
|:----------------------------------------|:------:|:------:|
| Revenue | 17.3 | [18.8] |
| Spending without interest | 19.9 | [21.0] |
| of which: pensions and health programs | 11.2 | 14.1 |

[A primary deficit of about 2% of GDP, in every year of the next three decades. No war and no recession is needed for it.]

Numbers: the book chapter's Fig. 6 key numbers. CBO projections assume current law: today's tax rules and benefit formulas continue. They are not forecasts of what Congress will do.

The textbook's CBO 2002 projections had entitlements at 21.1 percent of GDP and total spending near 40 percent by 2075. The new projections end in 2056 and are lower, mainly because health cost growth slowed after 2010 compared with the 2002 assumptions.

The primary deficit averages 2.09 percent of GDP over 2026 to 2056, 64.7 points in total. The number for 2025 is 2.6. The 2002 projection was steeper: 24.5 percent of spending without interest in 2056. But the direction is the same.

The next question asks what such a deficit does to the debt.

## Congress cuts the deficit in half

[Notebook question 6 · 3 minutes]

[The United States has a debt of 99.5 percent of GDP and a primary deficit of about 2 percent. Interest and growth are both 4 percent. Congress cuts the primary deficit in half, for good.]

1. **Predict.** After 20 years, is the debt below 99.5 percent of GDP, about the same, or about 120?
2. **Test.** Move the slider **d** from 2 to 1, and read year 20.
3. **Explain.** A politician says: a lower deficit means a lower debt. Is this true here?

[**Finished early?** Move **i** to 0.05. Which **d** keeps the debt constant?]

The deficit is a flow, and the debt is a stock. The bathtub of the growth chapters helps: less water runs in, but it still runs in.

The next slides give the answer. Collect predictions first.

## Half the deficit makes the debt grow half as fast

| Primary deficit, $i = g = 4\%$ | Debt after 20 years |
|:------------------------------------|:----------------------------:|
| 2% of GDP | $99.5 + 20 \times 2 = 139.5$ |
| 1% of GDP | $99.5 + 20 \times 1 =$ [119.5] |
| 0 | 99.5 |

[A smaller deficit is still a deficit. With $i = g$, the debt ratio stops growing only when the primary deficit is zero.]

Compare with the predictions of the room. This is the middle row of the table on the race between interest and growth: with i = g, the ratio adds up all the primary deficits.

The politician mixed up a flow and a stock. The deficit is the water that runs into the bathtub in one year, and the debt is the water in the tub.

Finished early: with i = 5 percent, the ratio is constant with a primary surplus of 0.96 percent, so d is near −1 on the slider.

## A primary deficit that is 2 points lower every year holds the debt ratio near its level of 2025

[Data: Office of Management and Budget, [Historical Tables](https://www.whitehouse.gov/omb/budget/historical-tables/), Table 7.1; Congressional Budget Office, [*The Long-Term Budget Outlook: 2026 to 2056*](https://www.cbo.gov/data/budget-economic-data) (primary deficits). Projection with equation (5). Chart inspired by the discussion of Fig. 18.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: debt held by the public in percent of GDP. Actual to FY2025, then a projection that runs CBO's primary deficits through equation (5), with i = g = 4 percent. The shaded band is the projection period; the dotted line marks the FY2025 level, 99.5 percent. The slider cuts the primary deficit in every year from FY2026 by 0 to 3 points of GDP, by raising taxes or cutting spending, the textbook's two "possible solutions". The title gives the FY2056 ratio.

Do live:

1. Cut 0.0: the ratio reaches 164.2 percent in FY2056.
2. Move to 1.0: 133.2 percent. Then 2.0: 102.2 percent, almost flat.
3. Move to 3.0: 71.2 percent, a primary surplus of about 0.9 percent a year.

The Colab version also has sliders for i and g; the website version fixes i = g.

## The same deficits can end in a debt of 130 or of 209 percent of GDP

| Interest rate, with growth of 4% | Debt in 2056, % of GDP |
|:------------------------------------|:------:|
| 3% | 130 |
| 4% | 99.5 + 64.7 ≈ [164] |
| 5% | 209 |

- The deficits are the same in all three rows: the official projection.
- A deficit that is 2 points lower every year ends near 102% of GDP.

[The gap between interest and growth matters as much as policy.]

Numbers: the book chapter's "What the projection means for the debt" (cell outputs: 129.9, 164.2 and 208.8 percent for i = 3, 4 and 5 percent with g = 4 percent).

Two points of GDP is a large number. In FY2025 dollars per person it is about 1,800 dollars a year (2 points out of 23.1 points of spending ≈ 20,500 dollars), or roughly one third of all federal health spending per person in Table 18.1.

The question before used 2 percent in every year. The projection has different deficits in each year, 2.09 percent on average.

Your turn in the book: with i = 4.5 and g = 3.5 percent, how large must the yearly cut be to hold the FY2056 ratio near today's? (Use the Colab widget.)

## Pensions or health?

[Notebook question 7 · 3 minutes]

[Two large U.S. programs: Social Security (pensions), and Medicare with Medicaid (health). In 2025 they cost 5.2 and 6.0 percent of GDP. The numbers after 2025 are official projections.]

1. **Predict.** Between 2035 and 2056, which one still rises by more than 1 percent of GDP: pensions, health, or both?
2. **Test.** Run the cell. Read both lines in 2035 and in 2056.
3. **Explain.** More older people push up both lines. What else can make a program grow?

[**Finished early?** Write **"other"** as a third name in the list. What happens to all other spending?]

Both programs pay mainly for older people, but Medicaid also pays for poor people of all ages. The dashed lines are projections under the laws of today, and not a forecast of what Congress will do.

The next slides give the answer. Collect predictions first.

## Health is the part of the budget that keeps growing

[Data: Office of Management and Budget, [Historical Tables](https://www.whitehouse.gov/omb/budget/historical-tables/) (FY2027 Budget), Tables 1.2, 3.1 and 8.5; Congressional Budget Office, [*The Long-Term Budget Outlook: 2026 to 2056*](https://www.cbo.gov/data/budget-economic-data). Chart inspired by Fig. 18.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: Fig. 6's spending excluding interest, split into three parts, in percent of GDP: Social Security; Medicare and Medicaid; all other spending (defense, income security, education, roads and everything else). Solid lines are actual data, dashed lines CBO projections; the three add up to non-interest spending.

Point at:

1. All other spending: about 13–14 percent of GDP before 1980, 8.4 percent in 2000, a jump to 17.7 percent in 2020, and 6.9 percent projected for 2056.
2. Social Security: about 4 percent by 1980, 5.2 percent today, leveling off near 6 percent.
3. Medicare and Medicaid: from the mid-1960s, 3.1 percent in 2000, 6.0 percent in 2025, 8.1 percent in 2056. The crossing with all other spending: 2041.

## Pensions level off; health spending does not

| % of GDP, United States | 2025 | 2035 | 2056 |
|:-------------------------------------|:-----:|:-----:|:-----:|
| Social Security (pensions) | 5.2 | 5.9 | 6.0 |
| Medicare and Medicaid (health) | 6.0 | 6.6 | [8.1] |
| All other spending without interest | 8.8 | 7.4 | 6.9 |

- When the large generation of the baby boom is retired, pensions stop growing faster than GDP.
- Health goes on: the cost of each patient grows faster than income.

[Pensions rise because people are older. Health rises for one more reason.]

Compare with the predictions of the room. From 2035 to 2056, pensions rise by 0.1 points, and health by 1.5 points. In 2000 they were at 4.0 and 3.1 percent.

Finished early: all other spending, defense included, shrinks as a share of GDP. This is an assumption of current law, and not a promise.

Numbers: the book chapter's Fig. 7 key numbers. The textbook's case study on Social Security: spending rises "from about 4.2 percent of GDP to about 6 percent". The new data: 4.0 → 5.6 → 6.0 percent, close to it.

Social Security is pay-as-you-go: current workers' payroll taxes, split between workers and employers, pay current retirees. As the ratio of workers to retirees falls, either the tax rate rises or benefits fall. Once the baby boom has retired, the ratio stabilizes, and so does spending.

Health is different: the 2002 projection had health at 7.7 percent of GDP by 2030 and 14.9 percent by 2075. The new projection is slower (6.0 percent in 2030), but still rising. The next slide splits the reasons.

## Aging and rising costs both raise the share of health in GDP

$$h = \frac{H}{Y} = \frac{N_r}{N}\times\frac{c}{y} \qquad\Longrightarrow\qquad g_h = \underset{\text{aging}}{g_{N_r/N}} + \underset{\text{excess cost growth}}{(g_c - g_y)}$$

- $h$: health spending as a share of GDP. $N_r/N$: the share of people who receive it. $c/y$: cost per patient over income per person.
- Costs grow by 3% a year and income by 2%: the share grows by [1%] a year. It doubles in about 70 years.
- Add 1% a year of aging: it doubles in about 35 years.

[If revenue stays at the same share of GDP, the deficit grows every year.]

With a deficit that grows every year, the debt ratio has no resting point. Taxes must rise, or spending must fall.

Equation (11). Health spending H is the number of recipients $N_r$ times the cost per recipient c; GDP is the population N times GDP per person y. The growth rate of a product is the sum of the growth rates; that of a ratio is the difference.

The book chapter's Check 8: with costs growing 3 percent and income 2 percent a year, the share after 70 years is 9.90 percent of GDP, 1.98 times its start; the exact yearly growth is 0.980 percent. The rule of 70 at work.

The textbook notes that CBO's long-run projections assume costs per recipient grow one point faster than GDP per person, slower than in recent decades.

Why might costs grow faster than income? New medical technology (Newhouse 1992, Journal of Economic Perspectives), and the value of life itself (the policy slide on health).

## Health spending everywhere

[Is the rise of health spending an American problem, or a rich-country one?]

Ask: the U.S. health system is famously expensive. Do countries with public health systems avoid the rise? Collect answers.

## Health takes a rising share of GDP in almost every rich country

[Data: OECD Health Statistics, System of Health Accounts, current health expenditure, % of GDP (`DSD_SHA@DF_SHA`), via the [OECD Data Explorer](https://data-explorer.oecd.org/). Chart inspired by Fig. 18.8 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: total current health spending, public and private, as a percent of GDP, from 1970, for 45 countries. It starts with the textbook's five countries in the textbook's colors (the U.S., Germany, France, Japan, the U.K.). Click names in the legend, or a group button. The 2025 values are provisional estimates; the OECD's current data start in 1970, so the textbook's 1960 and 1965 points cannot be drawn.

Do live:

1. The five: the U.S. from 6.2 percent in 1970 to 17.6 percent in 2025; the U.S. pulls away in the 1980s.
2. Point at 2020: a spike (U.S. 18.7, U.K. 12.0 percent): health spending rose and GDP fell at once.
3. Add South Korea: 2.6 percent in 1970, 8.4 percent in 2023, as it grew rich and aged. Then India (3.3) and Indonesia (2.7).

## The share grew 1.4% to 1.9% a year in each of the five countries

- In the United States, health spending nearly tripled as a share of GDP, from [6.2%] in 1970 to [17.6%] in 2025. In the other four it rose from about 4 to 6% to about 10 to 13%.
- Of 43 countries with data for both years, 38 spent a larger share in 2023 than in 2000.
- In 2023 the United States spent 16.9% of GDP. Germany was next, with 11.6%.

[Health spending grows faster than income nearly everywhere, whoever pays for it.]

Numbers: the book chapter's Fig. 8 key numbers: average yearly growth of the share from 1970 to 2025 of 1.90 percent (U.S.), 1.47 (Germany), 1.42 (France), 1.62 (Japan) and 1.93 (U.K.).

Since 2010 the U.S. share has stayed near 16–18 percent, while Japan and the U.K., the lowest spenders until 2010, came close to Germany and France.

This figure counts public and private spending. In most European countries the government pays most of it, so a rising health share shows up directly in the budget. In the U.S. the government's share (Medicare, Medicaid, insurance subsidies) is also rising, as Fig. 7 showed.

## The rise of health spending is not only an American problem

[Health spending is an American problem. Countries with public health systems do not have it.]

[The *level* is American: 16.9% of GDP in 2023, against 11.6% in Germany. The *rise* is not. In the United Kingdom the share went from 4.0% in 1970 to [11.4%] in 2025. It rose in 38 of 43 countries between 2000 and 2023.]

Ask first: who in the room comes from a country with public health insurance? Is the budget for health a topic in the news there?

Health spending here is public and private together, in percent of GDP (Fig. 8 of the book chapter, OECD). The numbers of 2025 are early estimates. The share of the United Kingdom grew by 1.93 percent a year from 1970 to 2025, about as fast as in the United States (1.90).

In most European countries the government pays most of this bill, so a rising share shows up directly in the budget.

## Should a law cap government debt?

[The rules of the European Union have reference values of 3% of GDP for deficits and 60% for debt. Should countries tie their hands with debt limits?]

### What the framework says
- No ratio is dangerous on its own: the United Kingdom carried 270% in 1946.
- What matters is $i - g$, the debt, and the primary balance.
- A rule for $d$ is clearer than a rule for $b$.

### What is debated
- Does growth fall sharply when debt is near 90% of GDP?
- The effect became small when errors were corrected.
- Strict rules can force cuts in a recession.

The left column is Act II. Equation (7) says the surplus needed to hold the ratio depends on (i − g) b; equation (8) says that with i < g the ratio converges whatever its start. So a single ceiling for every country and every interest rate has no basis in the arithmetic. A rule on the primary balance, or on spending growth, targets the variable the government controls.

The research. Reinhart and Rogoff (2010, "Growth in a Time of Debt", American Economic Review Papers and Proceedings) reported that growth falls sharply in countries whose debt exceeds about 90 percent of GDP. Herndon, Ash and Pollin (2014, Cambridge Journal of Economics) replicated the study, found a spreadsheet error and debatable weighting choices, and found no sharp threshold. Debt and growth are negatively correlated, but causality runs both ways: slow growth also raises debt ratios. Contested.

The EU's reference values date from the Maastricht Treaty of 1992 and the Stability and Growth Pact. They were often broken and were reformed in 2024 toward country-specific paths for net spending.

Ask the policy students: should a debt rule be suspended in a recession or a pandemic? Who decides when the emergency is over?

## Raise taxes or cut spending?

[If interest and growth are equal, a primary balance of zero holds the U.S. debt ratio. With higher taxes, lower spending, or both?]

### What the accounting says
- For the debt, a point is a point.
- Revenue has stayed between 14% and 20% of GDP.
- Health and pensions are the largest programs.

### What is debated
- Spending cuts may cost less output than higher taxes.
- That result depends on how plans are measured.
- A cut in a recession makes it deeper.

The left column: equation (5) does not care whether d falls because T rises or G falls. Fig. 6b: a cut of 2 points of GDP every year keeps the ratio near 102 percent. Table 18.1: health, Social Security and interest take 14.9 of the 23.1 points of spending; interest cannot be cut directly.

The research. Alesina, Favero and Giavazzi (2019, Austerity: When It Works and When It Doesn't, Princeton University Press) study fiscal plans in 16 OECD countries and find that consolidations based on spending cuts cost much less output than those based on tax increases. Guajardo, Leigh and Pescatori (2014, Journal of the European Economic Association), using IMF narrative data on consolidations, find that consolidations are contractionary on average, and that earlier evidence of "expansionary austerity" came partly from how fiscal changes were measured. The size of the difference between tax- and spending-based plans is contested.

Timing links to the short-run model of Chapters 11–13: a consolidation in a recession lowers demand when output is already below potential.

Ask the policy students: which would you cut first, and which group would bear the cost?

## Who should pay for rising health spending?

[Richer people may want to spend more of their income on health. How should a government pay for it?]

### It can be a good choice
- When we are richer, more consumption adds less.
- One more year of life does not lose its value.
- New treatments cost more, and people want them.

### The case for limits
- Regions of the United States spend very different amounts, with similar results.
- Higher taxes have their own costs.
- Each generation gets a bill from the one before.

The left column is the textbook's argument, from Hall and Jones (2007, "The Value of Life and the Rise in Health Spending", Quarterly Journal of Economics): because the marginal utility of consumption falls as income rises while the value of an extra year of life does not, the optimal health share rises with income. Their simulations suggest the optimal U.S. share could exceed 30 percent by mid-century. Newhouse (1992, Journal of Economic Perspectives) found that new medical technology, not aging or insurance alone, explains most of the long-run rise in costs.

The right column. Fisher and coauthors (2003, Annals of Internal Medicine) found that U.S. regions with much higher Medicare spending per person did not deliver better quality or survival, evidence that part of U.S. spending is waste. Financing a rising share through taxes raises tax rates, with their own effects on work and saving. Generational accounting (Auerbach, Gokhale and Kotlikoff 1994) shows how current policy shifts the bill to later cohorts.

Options the textbook mentions besides taxes: private insurance and mandated health-saving accounts, each with its own problems.

Ask the policy students: should the government pay for every new treatment that works, whatever it costs?

## "The debt never has to be repaid"

[A skeptic says: "The United States never repaid its debt. New bonds replace old ones. The debt of Japan is above 230% of GDP, and it borrows cheaply. The budget constraint exists only in textbooks."]

[Reply: new bonds for old ones are fine, as long as $i < g$. This is how the war debt shrank. But nobody can promise that it stays so. If $i$ rises above $g$, only primary surpluses hold the ratio. And interest already costs more than defense.]

Take the objection seriously. The skeptic is right that governments almost never repay debt in the household sense, and that Japan (gross debt 237 percent of GDP in 2024) has not had a crisis. Blanchard (2019, "Public Debt and Low Interest Rates", American Economic Review) argued that when the safe interest rate is below the growth rate, as it was for most of U.S. history, debt may have no fiscal cost and a limited welfare cost. Mian, Straub and Sufi (2022, "A Goldilocks Theory of Fiscal Deficits", NBER Working Paper 29707) model how the room for deficits depends on how much interest rates rise as debt grows.

The reply uses Act II. Equation (8): with i  g, b* becomes a tipping point and equation (7) asks for a surplus proportional to the debt (0.96 percent of GDP at i = 5, g = 4). Fig. 6b: one point of i above g turns 164 percent into 209 percent in 2056.

Since 2022, interest rates have risen: U.S. net interest was 3.2 percent of GDP in FY2025, more than defense (3.0). And a higher debt makes i itself sensitive to lenders' confidence.

Ask: what would have to be true for the U.S. to keep rolling over forever?

## Two minutes about one government

[Notebook question 8 · to present after class · 4 minutes]

[Tell the story of one government and its debt since the year 2000, with one graph and one number.]

1. **Choose.** Take one country, and write what you expect: did the debt rise or fall in percent of GDP, and was it the deficits or the growth of GDP?
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** Keep one graph. Compare **i**, **g**, and **d** in the table. Write the fact, the number, and what you do not know yet.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. In the table, i and g are averages for the country, and d is the average primary deficit: below zero, it is a surplus. The model does not explain every year. The text above the last graph names what it leaves out, such as help for banks.

This question has no answer in the slides. Every student brings a different one.

## Back to the 99.5 percent: two eras, one equation

| Debt of the United States | 1950 to 1974 | 2026 to 2056, projection |
|:-----------------------------|:--------------:|:--------------:|
| Primary budgets | surpluses: −14 points | deficits: [+65] points |
| Interest and growth | growth won: [−41] points | equal, if $i = g$: 0 |
| Debt ratio | 79 → 23% | 99.5 → 164% |

- **Again?** With a primary deficit of 2%, growth must stay 2 points above the interest rate, just to hold 99.5%.
- Health costs make the deficit larger.

[After the war, the primary deficits had ended. This time they have not.]

Return to the number of the first slide and to the explanations on the board. Ask one student to explain it now with the three acts, in three sentences.

Act I: the government did not pay the debt back. It had a deficit in 21 of 29 years, and it owed more dollars in 1974 than in 1946.

Act II: the change of the ratio has two parts, the primary deficits and the race between interest and growth. The numbers of the first column are in the table of the four periods (−14.1 and −41.3, together −55.4 points, from 78.6 to 23.2 percent).

Act III: the second column adds the 64.7 points of projected deficits to 99.5, with i = g = 4 percent.

The number in the first bullet: to hold the ratio b with a deficit d, the gap g − i must be d (1 + g)/b = 2 × 1.04/99.5 = 2.1 points. Such gaps did exist. From 2010 to 2019, the average interest rate on the debt was 2.1 percent, and growth was 3.9 percent (solution of practice problem 7). Nobody knows the gap of the next thirty years.

## What to remember from this chapter

- **The budget:** the U.S. government spends about 23% of GDP and collects about 17%. Each year, the debt grows by the interest plus the primary deficit.
- **Over time**, a tax cut without a spending cut is a later tax.
- **Interest and growth:** with $g > i$ the debt ratio falls without repayment. With $i > g$, only primary surpluses hold it.
- **Saving:** a deficit crowds out investment, unless somebody else saves more.
- **The future:** health spending grows faster than income almost everywhere.

Ask each student to write one sentence answering the opening question: how much can a government borrow, and why does growth matter more than repayment? A good answer: as much as lenders believe it can service out of future taxes; what matters is the debt relative to GDP, which falls on its own when GDP grows faster than the interest rate, and rises unless the primary balance is in surplus when it does not.

For the policy students, three habits: ask whether a deficit is primary or total; compare i with g before judging a debt; and look at the projections, not only today's numbers.

##

Walk the three branches of the mind map in about a minute each: spending, taxes and debt (cyan), the budget arithmetic (lavender), the fiscal problem ahead (green). Click the image to zoom in.

## Growth can shrink a debt, but it will not pay for health costs that grow faster than income

[Next: Chapter 19, International Trade]

In one sentence: a budget must balance in present value.

This chapter used accounting relations, not a behavioral model, and they hold whatever governments decide. Chapter 19 turns to the international economy, including the foreign saving that has financed much of the U.S. deficit, the third term of the saving-investment identity.

## Sources: data and figures

- **Figs. 1 and 2, U.S. budget and debt; Table 18.1.** Office of Management and Budget, [Historical Tables](https://www.whitehouse.gov/omb/budget/historical-tables/) of the FY2027 Budget, Tables 1.2, 3.1, 7.1 and 8.5. Inspired by Figs. 18.1 and 18.2 and Table 18.1 in Jones (2024).
- **Two centuries of debt.** International Monetary Fund, [*Public Finances in Modern History*](https://www.imf.org/external/datamapper/datasets/FPP), gross debt; Mauro, P., R. Romeu, A. Binder and A. Zaman (2015), *Journal of Monetary Economics* 76. Inspired by Fig. 18.2 in Jones (2024).
- **Figs. 3 and 4, spending and net debt.** OECD, *Government at a Glance* (`DSD_GOV@DF_GOV_PF_YU`), government balance sheets (`DSD_NASEC20@DF_T720GOV_A`), national accounts (`DSD_NASEC10@DF_TABLE12`, `DSD_NAMAIN10@DF_TABLE1_EXPENDITURE`), via the [OECD Data Explorer](https://data-explorer.oecd.org/). Inspired by Figs. 18.3 and 18.4 in Jones (2024).
- **Fig. 5, investment and deficits.** BEA via FRED: [`GPDI`](https://fred.stlouisfed.org/series/GPDI), [`FGDEF`](https://fred.stlouisfed.org/series/FGDEF), [`GDP`](https://fred.stlouisfed.org/series/GDP); OECD national accounts for 36 countries. Inspired by Fig. 18.5 in Jones (2024).
- **Figs. 6 and 7, projections.** OMB Historical Tables; Congressional Budget Office, [*The Long-Term Budget Outlook: 2026 to 2056*](https://www.cbo.gov/data/budget-economic-data) (February 2026); CBO (2002), Long-Range Fiscal Policy Brief No. 1, projections for 1950–2075 (the textbook's markers). Inspired by Figs. 18.6 and 18.7 in Jones (2024).
- **Fig. 8, health spending.** OECD Health Statistics, System of Health Accounts (`DSD_SHA@DF_SHA`), via the [OECD Data Explorer](https://data-explorer.oecd.org/). Inspired by Fig. 18.8 in Jones (2024).
- **Tables from the class notebook.** Government spending in 2007 and 2024 (OECD), and federal spending by type (Office of Management and Budget; Congressional Budget Office), through the library `pymacro102` 0.8.0. The debt in dollars is the ratio times GDP, both from the Historical Tables.
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton. **Book chapter**, with the data, code and derivations: [Intermediate Macroeconomics: An Interactive Python Approach, Chapter 18](https://quarcs-lab.github.io/macro102-site/notebooks/ch18-the-government-and-the-macroeconomy.html).

## Sources: research cited

- **Debt and taxes over time.** Barro, R. J. (1974), *Journal of Political Economy* 82(6); Auerbach, A. J., J. Gokhale and L. J. Kotlikoff (1994), "Generational Accounting: A Meaningful Way to Evaluate Fiscal Policy", *Journal of Economic Perspectives* 8(1); Hall, G. J. and T. J. Sargent (2011), *American Economic Journal: Macroeconomics* 3(3).
- **Debt limits and low interest rates.** Reinhart, C. M. and K. S. Rogoff (2010), "Growth in a Time of Debt", *American Economic Review* 100(2); Herndon, T., M. Ash and R. Pollin (2014), *Cambridge Journal of Economics* 38(2); Blanchard, O. (2019), "Public Debt and Low Interest Rates", *American Economic Review* 109(4); Mian, A., L. Straub and A. Sufi (2022), "A Goldilocks Theory of Fiscal Deficits", NBER Working Paper 29707.
- **Fiscal consolidation.** Alesina, A., C. Favero and F. Giavazzi (2019), *Austerity: When It Works and When It Doesn't*, Princeton University Press; Guajardo, J., D. Leigh and A. Pescatori (2014), "Expansionary Austerity? International Evidence", *Journal of the European Economic Association* 12(4).
- **Health spending.** Hall, R. E. and C. I. Jones (2007), "The Value of Life and the Rise in Health Spending", *Quarterly Journal of Economics* 122(1); Newhouse, J. P. (1992), "Medical Care Costs: How Much Welfare Loss?", *Journal of Economic Perspectives* 6(3); Fisher, E. S. et al. (2003), "The Implications of Regional Variations in Medicare Spending", *Annals of Internal Medicine* 138(4).

## Three questions that the book answers

1. In 2011, lenders asked Greece for 16 percent interest. Could any budget surplus have stopped the debt? (Practice problem 2)
2. Norway saves its oil money. How much of it can the government spend each year? (Practice problem 3)
3. What lowers a debt more: a primary surplus of 1 percent of GDP, or 1 point more of growth? (Practice problem 9)

[Read and run Chapter 18 online](https://quarcs-lab.github.io/macro102-site/notebooks/ch18-the-government-and-the-macroeconomy.html). Each problem has a hint and a solution.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions.
