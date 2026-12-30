# Lecture slides: 10. The Great Recession and the Covid-19 Pandemic: A First Look

The deck: https://quarcs-lab.github.io/macro102-site/slides/ch10/

## In 2008, a loss of 2.8% was enough to destroy a large U.S. bank

[2.8%]
[A fall of this size in the value of its assets leaves the owners of Bear Stearns with nothing]

[In the same years, house prices in the United States fell by more than a third. How did cheaper houses bring down large banks? And was the slump of 2020 the same story again?]

Ask the room: where were you, or your family, in 2008 and in April 2020? What changed first: jobs, prices, or the news? Collect two or three answers, and leave one question on the board: how can such a small loss destroy a large bank? The class comes back to it before the end.

Bear Stearns was an investment bank of the United States. It collapsed in March 2008. The number is a calculation of the book chapter, and not a loss that the bank reported. Do not explain it yet: Act II does it in four steps.

For the lecturer: with 35 dollars of debt for each dollar of net worth, the fall that destroys the bank is 1/(1 + 35) = 1/36, about 2.8 percent. A household that pays 20 percent of the price of its house loses everything after a fall of 20 percent. The bank had a cushion seven times thinner.

Two shocks, twelve years apart: the financial crisis of 2007 to 2009 and the pandemic of 2020. The chapter has no new model. It measures the two recessions, and it adds the finance that explains the first one.

## Today: three questions

- **How did a fall in house prices become a crash?** House prices, the interest rate of the Fed, fear between banks, and stock prices.
- **Why did it break the banks?** Balance sheets, leverage, sales in a hurry, and bank runs.
- **How did the two recessions compare, and what can policy do?** Lives, output, jobs, and inflation. Then rules for banks, rescues, and help for workers.

These are the three acts of the deck and the three branches of the mind map on the title slide.

Do not give the results yet. Students find most of them in the notebook. The Fed is the Federal Reserve, the central bank of the United States.

The chapter is a first look. Chapters 11 to 14 build the short-run model (the IS curve, monetary policy, aggregate demand and supply) that explains these booms, slumps and inflation. Here we collect the facts and the finance.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch10/ch10-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/ch10-the-great-recession-and-the-covid-19-pandemic-a-first-look.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch10/ch10-class-notebook.ipynb", "sections": {"10.1.1": ["Measuring booms, busts and recoveries", "measuring-booms-busts-and-recoveries"], "10.1.2": ["Balance sheets and leverage", "balance-sheets-and-leverage"], "10.1.3": ["Bank runs and liquidity crises", "bank-runs-and-liquidity-crises"], "10.1.4": ["Interest rate spreads: a thermometer of fear", "interest-rate-spreads-a-thermometer-of-fear"], "10.1.5": ["Short-run output and the cost of a slump", "short-run-output-and-the-cost-of-a-slump"], "10.1.6": ["The components of GDP in a recession", "the-components-of-gdp-in-a-recession"], "10.1.7": ["Lives lost and their value", "lives-lost-and-their-value"], "houses": ["House prices in the United States", "fig.-1-a-bursting-bubble-in-u.s.-housing-prices"], "world": ["House prices in other countries", "beyond-the-u.s.-house-prices-in-other-countries"], "fed": ["The Fed funds rate", "fig.-2-the-fed-funds-rate"], "spread": ["Interest rate spreads between banks", "fig.-3-liquidity-and-risk-shocks-from-interest-rate-spreads"], "shares": ["Real stock prices", "fig.-4-the-sp-500-stock-price-index-real"], "deaths": ["Deaths and lost output in the pandemic", "fig.-5-international-covid-19-deaths-and-lost-gdp"], "gdp": ["GDP in the pandemic", "fig.-6-gdp-in-select-oecd-countries"], "jobs": ["Jobs in the United States", "fig.-7-nonfarm-employment-in-the-u.s.-economy"], "workers": ["Employment in other countries", "beyond-the-u.s.-employment-in-other-countries"], "gap": ["Short-run output in the United States", "fig.-8-u.s.-short-run-output-ỹ"], "unemployment": ["The unemployment rate", "fig.-9-the-u.s.-unemployment-rate"], "table": ["Two recessions and the average one", "table-10.1-changes-in-key-macroeconomic-variables-in-recessions"], "crises": ["A comparison with other financial crises", "table-10.2-a-comparison-to-other-financial-crises"], "inflation": ["Inflation after the pandemic", "key-numbers-when-inflation-returned"], "core": ["Core inflation", "key-numbers-food-and-energy"], "end": ["Concluding remarks", "concluding-remarks"]}};

# The crash of 2007–09

[Act I]

## In real terms, U.S. house prices had their largest fall since 1953

[Data: Robert J. Shiller, U.S. Home Price and Related Data, real home price index (from 1987 the S&P CoreLogic Case-Shiller U.S. National Index, deflated by the BLS CPI), [shillerdata.com](https://shillerdata.com/). Chart inspired by Fig. 10.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Ask before you move the slider: by how much did house prices fall after 2005? Was it the largest fall since the 1950s, or one of several?

Real means after inflation: the price of a house compared with all other prices.

How to read it: Shiller's index of the price of a typical U.S. house, divided by the consumer price index, with 1953 = 100. The vertical axis is a ratio (log) scale: equal distances are equal percent changes. The shaded band marks the bust chosen on the slider, and the two black dots are its peak and trough; the title computes the fall.

Do live:

1. Start on "2000s boom and bust": a peak of 171 in December 2005 and a fall of 35.7 percent to February 2012.
2. Move to "1970s boom and bust": a fall of 12.2 percent. Then "1980s": 14.4 percent. The 2000s bust was more than twice as large.
3. Move to "2020s so far": a fall of 6.9 percent from May 2022 to February 2023, and then a return close to the record.

Point at the years before the boom: for more than 40 years the index stayed between 88 and 114, and in the late 1990s it was near 100 again.

## The 2000s bust was more than twice the size of any earlier one

| United States | Fall of real house prices |
|:-----------------------------------|:------:|
| in the 1970s | 12.2% |
| in the 1980s | 14.4% |
| December 2005 to February 2012 | [35.7%] |

- **Real** means after inflation: compared with all other prices.
- In 1996, real prices were about the same as in 1953. Then came the boom: by 2006 they had risen by 72%.

[Ask where a number comes from: with or without inflation, the whole country or a few cities?]

Numbers: the book chapter's Fig. 1 key numbers. Largest drawdown since 1953: −35.7 percent in February 2012; quarterly averages from 2006Q2 to 2012Q1 give −35.1 percent, the textbook's "36 percent". Annual averages: 1996 to 2006, prices times 1.72, or 5.6 percent a year by equation (2), g = 1.72^(1/10) − 1.

The rise of 72 percent is a factor of 1.72, or 5.6 percent a year. On a ratio scale a fall by half and a doubling cover the same distance, so busts of different decades can be compared by eye.

The textbook's "factor of nearly 3" and "about 10 percent per year" do not match the real national index. The book chapter guesses a nominal index, or a 20-city index with the booming coastal markets. This is a teaching moment: the same story told with two series gives very different numbers.

The first question of the notebook looks at other countries.

The rule of 70: at 5.6 percent a year, prices double in about 12.5 years.

## House prices in three countries of Europe

[Notebook question 1 · 4 minutes]

[After 2005, real house prices in the United States fell by 36 percent. What happened in Germany, Ireland, and Spain?]

1. **Predict.** For each one, choose: a larger fall, a smaller one, or almost no fall.
2. **Test.** Run the cell. Every line starts at 100. Find its lowest point.
3. **Explain.** Take the largest fall. If prices then rise by the same percentage, are they back at 100? Calculate.

[**Finished early?** Write 1997 and 2007 in the place of the two years. Which countries had a boom before the fall?]

Real means after inflation. The text above the graph gives the first and the last number, and not the lowest one. Students read it with the pointer on the line. For the last step they need one division, 100 by the lowest number.

The next slides give the answer. Collect predictions first.

## House prices fell even more in Ireland and in Spain

| | From 1997 to the highest point | Fall after it | Lowest point |
|:--------------|:------:|:------:|:------:|
| Ireland | 2.6 times as high | [−56.7%] | 2013 |
| Spain | 2.3 times as high | −44.5% | 2013 |
| Germany | no boom | −2.5% | 2010 |

- The two countries with a boom had the bust. Germany had neither.
- Ireland and Spain also had a crisis of their banks.

[The crash was not only a story of the United States. Large booms came before large falls.]

Start with the predictions. Many students expect the largest fall in the United States, because the crisis began there.

The numbers are the quarterly data of the BIS, the source of the notebook. Ireland: highest in the first quarter of 2007, lowest in the second quarter of 2013. In the graph the line goes from 100 to 43. Spain: from the third quarter of 2007 to the fourth quarter of 2013. In the graph the line starts at 100, goes up to 102, and falls to 57. Germany: from 100 in the first quarter of 2007 to 97.5 in the first quarter of 2010, and 109.5 at the end of 2015.

The boom is counted from the first quarter of 1997. It is the answer for fast students. In Germany real prices fell slowly in those years, from 100 in 1997 to 81 at the end of 2007.

For the United States the BIS uses another index than our first figure. It shows a fall of 38.9 percent, and the index of Shiller 35.7 percent. The story is the same.

Three countries are no proof. Practice problem 7 of the chapter looks at 29 economies: where house prices fell more, unemployment rose more.

## Undoing a crash takes a larger rise than the fall

[House prices in Ireland fell by 57%, so a rise of 57% brings them back.]

[After a fall of a fraction $f$, prices need a rise of $f/(1-f)$. In Ireland the line fell to 43. To come back to 100, prices must rise by [131%]. In 2026 they are still 6% below their highest point.]

This is the last step of question 1. Write it on the board: 100 divided by 43.3 is 2.31, so the rise is 131 percent. A rise of 57 percent from 43 only brings the line to 68. The reason is the smaller base.

In the second quarter of 2026 the Irish index is 6.4 percent below the first quarter of 2007.

Equation (3) of the Model overview. The trough is (1 − f) times the peak, so getting back means multiplying by 1/(1 − f). The rise needed, in percent, is 100 × f/(1 − f).

The book chapter's checks: 100 → 90 → 100 needs +11.1 percent; 100 → 64.3 → 100 needs +55.5 percent (the house-price bust); 100 → 48.3 → 100 needs +107.0 percent (the stock crash).

The slope of f/(1 − f) is 1/(1 − f)², above one and rising with f: deep crashes take a long time to undo even with strong growth afterwards.

Log changes add up and percent changes do not: a fall of 50 percent then a rise of 50 percent leaves a series 25 percent below its start, because ln 0.5 + ln 1.5 = ln 0.75. This is why Figs. 1 and 4 use a ratio scale.

## Cheap money and easy loans fed the boom

- **Savings from abroad.** After their own crises in the 1990s, many poorer countries lent money to the United States.
- **Low interest rates.** The central bank, the Fed, kept its rate near 1% until 2004.
- **Easy loans.** Banks lent to buyers with little income or much debt.
- **Securities.** Many loans were put into one paper and sold. This spreads the risk of *one* house.

[It does not help when *all* house prices fall together.]

This slide summarizes the causes the textbook lists, in our own words. They are not measured in the book chapter, so the slide has almost no numbers. The belief behind all of it: house prices can only rise. The Fed rate was near 1 percent until the middle of 2004. A security is a paper that can be bought and sold, and that pays its owner. An asset is anything that a bank owns and that has a value.

Saving glut: Bernanke's 2005 Sandridge Lecture, which coined the phrase. Chapter 20 returns to the emerging-market crises of the 1990s.

Lending standards: Mian and Sufi (2009, Quarterly Journal of Economics) show that mortgage credit expanded most in ZIP codes with many subprime borrowers, where incomes were not rising, and that those areas later had the most defaults. Their reading is contested by other work that stresses middle-income borrowers and speculation; the point for us is that credit grew faster than the ability to repay.

Securitization, the last point: the originating bank sold the mortgage and no longer bore the loss if it went bad, which weakened the incentive to screen borrowers.

Ask: why would a sophisticated bank buy securities whose value depends on house prices always rising? (One answer: the bank's managers are paid on profits during the boom, and the bank is highly leveraged; Act II.)

## The interest rate of the Fed

[What did the central bank of the United States do with its interest rate before the crash, and after it?]

Ask the room first: did the Fed raise or lower rates in the years before 2007? And after the crash, how low did it go? Collect guesses.

## The Fed raised its rate before the crash, then cut it to zero for seven years

[Data: Board of Governors of the Federal Reserve System, Federal Funds Effective Rate ([`FEDFUNDS`](https://fred.stlouisfed.org/series/FEDFUNDS)); NBER recession dates ([`USREC`](https://fred.stlouisfed.org/series/USREC)), via FRED. Chart inspired by Fig. 10.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Ask first: did the Fed raise or lower its rate in the years before 2007? And how low did it go after the crash?

Two dates to read aloud: 1.00 percent in May 2004, and 5.24 percent in July 2006. Higher rates made home loans expensive, just when house prices were at their highest point. At zero, the usual tool of the Fed was used up for seven years.

How to read it: the effective Fed funds rate, the monthly average of what banks paid one another for overnight loans, in percent. Shaded bands are NBER recessions. The buttons zoom in on four periods; the title reports the lowest and highest rate in the window.

Do live:

1. "2000–2026": the whole story. The highest rate, 6.54 percent in July 2000; the lowest, 0.05 percent in April 2020.
2. "2004–06 hikes": step by step from about 1 percent to above 5 percent.
3. "2007–08 cuts": from August 2007 the Fed cut, and by December 2008 the rate was near zero.
4. "2022–23 hikes": the fastest rise in the chart, to fight the inflation of Figs. 10 and 11.

## Rates rose just as house prices peaked, then hit a floor at zero

| Interest rate of the Fed | Percent |
|:-------------------------------------|:------:|
| May 2004 | [1.00] |
| July 2006 | [5.24] |
| January 2009 to November 2015, highest | 0.22 |
| August 2023 | 5.33 |

- The rate cannot go much below zero. This is the **zero lower bound** of Chapters 11 and 14.

[At zero, the usual tool of the Fed was used up for seven years.]

Numbers: the book chapter's Fig. 2 key numbers. The textbook says the Fed raised its rate "from 1.25 to 5.25 percent" between May 2004 and May 2006. Those are the Fed's targets. The effective rate follows the target with a short delay: 1.00 percent in May 2004, 4.94 percent in May 2006, and 1.26 and 5.24 percent two months later. The latest value, September 2026: 3.75 percent.

Beyond the U.S. (fig. 2b in the chapter): Switzerland and Japan had negative policy rates for years (Switzerland −0.75 percent from 2015), so zero is not quite a floor.

A debate to flag, not settle: some economists argue the Fed kept rates too low in 2002–04 and so fed the bubble; others reply that house prices rose in many countries with different monetary policies. We return to it with the IS-MP model.

## When did banks become afraid of each other?

[Notebook question 2 · 3 minutes]

[Banks lend to one another. The extra interest over a safe loan to the government is the spread. The bank Lehman Brothers failed in September 2008.]

1. **Predict.** When did it first rise above 1 point: a year before, in that month, or later?
2. **Test.** Run the cell. On the line of loans between banks, find the first month above 1 point, and the highest.
3. **Explain.** Why do banks ask each other for more interest?

[**Finished early?** Write 2019 and 2021 in the place of the two years. How high was it in the pandemic?]

The graph has two lines. Use the one of loans between banks (LIBOR). The other line is a loan that a bank takes by selling a paper, and it tells the same story.

The next slides give the answer. Collect predictions first.

## Banks were afraid a year before Lehman Brothers failed

| Phase | Months | Spread between banks, points |
|:-----------|:-----------------------------|:------:|
| Calm | January 2002 to July 2007 | 0.33 on average |
| Doubt | August 2007 to August 2008 | [1.31] on average |
| Panic | October 2008 | [3.35] |

- In August 2007 the spread rose above 1 point for the first time since 2000.
- A lender asks for more when it fears that the other bank cannot repay.

[A jump of a spread is one of the clearest signs of a financial crisis. Act II says what it measures.]

Start with the predictions. August 2007 is 13 months before Lehman Brothers failed. In that month the spread was 1.30 points, and in July it was 0.54.

Why were banks afraid? They knew that some banks held bad papers on houses, but they did not know which banks.

Fast students with 2019 and 2021: the highest month is April 2020 with 0.96 points, and in June it was 0.15 again. The central bank lent money quickly.

The name of this spread is TED spread: the rate of loans of three months between banks (LIBOR), minus the rate of three months for the government.

Numbers: the book chapter's Fig. 3 key numbers. The two spreads correlate 0.97 over 2000–2022, so the commercial-paper spread is a good stand-in after 2022. Since February 2022 its highest value is 0.38 points (June 2022): no stress episode like 2007–08.

Flight to safety: lenders left interbank loans for T-bills, which pushed the T-bill rate down and the interbank rate up. The spread widened from both sides.

Beyond the U.S. (fig. 3b in the chapter): the euro area's and the U.K.'s interbank spreads also jumped in August 2007 and peaked in October 2008; Canada's hardly moved.

In two weeks of September 2008 the government took over Fannie Mae and Freddie Mac, Lehman failed, Bank of America bought Merrill Lynch, and the Fed lent to AIG. That is the moment of the spike.

## Banks charged one another a fear premium that exploded in 2008

[Data: ICE Benchmark Administration and Federal Reserve Board, TED Spread ([`TEDRATE`](https://fred.stlouisfed.org/series/TEDRATE)); Federal Reserve Board, 90-day AA financial commercial paper ([`RIFSPPFAAD90NB`](https://fred.stlouisfed.org/series/RIFSPPFAAD90NB)) and 3-month T-bill ([`DTB3`](https://fred.stlouisfed.org/series/DTB3)); NBER ([`USREC`](https://fred.stlouisfed.org/series/USREC)), via FRED. Chart inspired by Fig. 10.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the same two lines as in question 2, from 2000 to 2026.

How to read it: two spreads, in percentage points. The TED spread is the 3-month LIBOR rate (what banks charged one another) minus the 3-month Treasury bill rate (what the U.S. government pays). LIBOR was discontinued in 2022, so the second line, AA-rated financial commercial paper minus the T-bill rate, carries the story on. Shaded bands are NBER recessions. Click a spread in the legend to hide it.

Point at three moments: August 2007, when banks first doubted one another; the autumn of 2008, after Lehman Brothers failed in September; and March 2020, a short spike that the Fed's lending quickly calmed.

## The stock market

[How far did stock prices fall? And why did an earlier crash of almost the same size not cause a crisis?]

Ask: who remembers the dot-com crash of 2000? Were banks in trouble then? Collect answers; the next chart shows that the two crashes were of similar depth.

## Real stock prices lost about half their value, twice in a decade

[Data: Robert J. Shiller, U.S. Stock Market Data, S&P Composite price index and CPI (*Irrational Exuberance*, updated), [shillerdata.com](https://shillerdata.com/). Chart inspired by Fig. 10.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the S&P 500 index of 500 large U.S. companies, divided by the CPI, in September 2026 dollars (about 11 percent above the textbook's 2023 dollars; percent changes are the same). Ratio scale: each tick doubles the one below it. The slider picks a crash; the shaded band, the dots and the title measure it.

Do live:

1. "Financial crisis, 2007–09": −51.7 percent from October 2007 to March 2009.
2. "Dot-com bust, 2000–03": −46.8 percent from August 2000 to February 2003. Almost as deep.
3. "Covid-19, 2020": −19.1 percent from January to March 2020, and back above January's level by August.
4. "Rate hikes, 2022": −25.5 percent from November 2021 to October 2022.

## A crash on borrowed money is far more dangerous than a crash on savings

| Real stock prices, United States | 2000 to 2003 | 2007 to 2009 |
|:-------------------------|:-------------------:|:-------------------:|
| Fall | 46.8% | [51.7%] |
| Who lost | savers without debt | savers, and banks with debt |
| Crisis of the banks | no | [yes] |

- After 2009, stock prices had to rise by 107%. They were back in November 2013.

[Who bears the losses matters as much as how large they are.]

In 2007 a few banks held papers on houses, and they had paid for them with borrowed money.

Both crashes were losses on paper of about half. The first one, the end of the boom of internet companies, hurt people who had bought stocks with their own savings. The second one came together with losses on houses, and these sat in banks with high leverage. Leverage is the word for much debt and little own money. Act II begins with it.

Numbers: the book chapter's Fig. 4 key numbers. With the textbook's dates, November 2007 to March 2009, the fall is 48.9 percent. The March 2009 level, 1,194, was below the lowest month of 1997–99, 1,600. In March 2009 the index was 58.6 percent below its record of August 2000.

Beyond the U.S. (fig. 4b): the crash was global. Germany −55.4, Japan −57.6, the U.K. −45.5 percent; Iceland, whose banks collapsed, −96 percent. After 2009 the paths split: real U.S. stock prices in 2026 are about 1.5 times their 2007 high, Greece's about a third of theirs.

This slide is the bridge to Act II: much debt turns a loss into a bankruptcy.

# Why a housing bust broke banks

[Act II]

## A balance sheet lists what a bank owns and what it owes

| Assets | \$ bn | Debt and net worth | \$ bn |
|--------------------------|------:|----------------------------------|------:|
| Loans | 1,000 | Deposits | 1,000 |
| Securities | 900 | Short-term debt | 400 |
| Cash | 100 | Long-term debt | 400 |
| **Assets $A$** | **2,000** | **Debt $D$** | **1,800** |
| | | **Net worth $E$** | [**200**] |

$$A = D + E \qquad \ell \equiv \frac{D}{E}$$

- **Net worth** $E$ is the own money of the bank: what it owns minus what it owes. It belongs to the owners.
- **Leverage** $\ell$ is debt for each dollar of net worth. Here it is $1{,}800/200 = 9$.

[The debt is a promise: it stays the same when the assets lose value.]

Read the table from the left: what the bank has. Then from the right: who gave the money for it. For every 10 dollars of assets, 1 dollar is from the owners and 9 are borrowed.

Net worth has two other names: equity and capital. The capital ratio is E/A, here 10 percent. The cash is 10 percent of the deposits. The word liabilities means all debts of a bank, deposits included.

The hypothetical bank of the textbook, loosely modeled on a large commercial bank. Notation from the Model overview: A for assets (not productivity in this chapter), D for liabilities (debt), E for net worth (equity), ℓ for the leverage ratio.

Net worth is defined as A − D, so the two sides always balance. The bank satisfies an illustrative capital requirement of 6 percent of assets and a reserve requirement of 3 percent of deposits.

Step 1 of the Model overview: dividing A = D + E by E gives A/E = 1 + ℓ, so E/A = 1/(1 + ℓ). Leverage and the capital ratio carry the same information. A capital requirement of 6 percent is a ceiling on leverage: 1 + ℓ ≤ 1/0.06, or ℓ ≤ 15.7.

The key assumption of everything that follows: liabilities are promises to repay fixed amounts; the value of assets moves with house prices, stock prices and defaults.

Balance sheets work the same way for households, firms and governments.

## The same loss for two banks

[Notebook question 3 · 4 minutes]

[Two banks have assets of 100. Careful Bank has own money of 20 and debt of 80. Bold Bank has own money of 4 and debt of 96. The assets lose 3 percent.]

1. **Predict.** How much of their own money do the owners of each bank lose: 3, 15, or 75 percent?
2. **Test.** Run the cell. Then change **fall** from 3 to 5, and run it again.
3. **Explain.** Both lost the same amount. Why is one in danger? Who loses when own money is below zero?

[**Finished early?** How large a fall can Careful Bank survive?]

Students change one number, the first one. The rest of the cell only draws the table. Ask for the prediction in percent of the own money, not of the assets.

The next slides give the answer. Collect predictions first.

## Leverage multiplies every loss: 3 percent becomes 75 percent

$$\frac{\Delta E}{E} = (1+\ell)\,\frac{\Delta A}{A}$$

| Assets lose 3% | Debt | Own money | $1+\ell$ | Loss of the owners |
|:----------------|:------:|:------:|:------:|:------:|
| Careful Bank | 80 | 20 | 5 | 15% |
| Bold Bank | 96 | 4 | [25] | [75%] |

- The debt is fixed. So the owners bear every dollar of the loss.
- After a fall of 5%, Bold Bank owes more than it owns.

Read the equation in words: the change of net worth in percent is the change of the assets in percent, times one plus leverage. Leverage is 80/20 = 4 for Careful Bank, and 96/4 = 24 for Bold Bank.

The second run of the cell, a fall of 5: Careful Bank keeps 15, and Bold Bank has −1. Then the depositors and the other lenders lose money, unless somebody else pays. Fast students: Careful Bank is at zero after a fall of 20.

Ask: why do banks like debt? In good years the equation works too: a gain of 3 percent is a gain of 75 percent for the owners of Bold Bank. It is a genie in good years and a trap in bad ones.

Equation (6). Change the value of the assets by ΔA; liabilities do not move; so ΔE = ΔA. Divide by E and multiply and divide by A.

For the bank of the balance sheet 1 + ℓ = 10: a 1 percent gain on all its assets, 20 billion, raises its equity by 10 percent (the book chapter's check). When only one item changes, measure the change relative to total assets: 100 billion on the investments is 5 percent of all assets, so 50 percent for the owners.

A household is the same: a house of 500,000 dollars, bought with 100,000 of the money of the buyer. +10 percent → equity 150,000 (+50 percent); −10 percent → 50,000 (−50 percent); −20 percent → 0 (−100 percent).

Intuition: the owners hold a thin layer on top of a large pile of debt. A small change in the size of the pile is a large change in the thickness of the layer.

Ask: why do banks like leverage? (In good years the owners' return is many times the return on the assets. Before 2007, banks that took leveraged bets that paid off nine years in ten showed long runs of spectacular profits.)

## The fall that destroys a bank, in four steps

| Step | Reason |
|:----------------------------------------------|:------------------------------------------------------|
| $A = D + E$ | assets are paid with debt or with own money |
| $E' = (1-f)A - D = E - fA$ | the assets lose a fraction $f$, and the debt stays |
| $E' = 0$ when $f^* = E/A$ | then the owners have lost everything |
| $f^* = 1/(1+\ell)$ | $A/E = D/E + 1 = 1 + \ell$ |
| $f^* = 1/(1+35) = 2.8\%$ | Bear Stearns, with leverage of about 35 |

[A bank that owes more than its assets are worth is **insolvent**. If they are worth more, it is **solvent**.]

Write the first two lines on the board, and let students do the third one. E with a dash is the net worth after the fall. The last line is not a step: it puts in the numbers.

This is the number of the first slide. Ask: where does the 35 come from? For each dollar of own money, the bank had borrowed about 35. So of 36 dollars of assets, only one belonged to the owners.

Check with question 3: Careful Bank has leverage of 4, so it survives a fall of up to 1/5 = 20 percent. Bold Bank has 24, so 1/25 = 4 percent. The bank of the balance sheet has 9, so 10 percent.

A household with a loan for 80 percent of its house has leverage of 4, too. After a fall of more than 20 percent it owes more than the house is worth.

## Higher leverage hurts a bank in three ways

| Higher leverage $\ell$ means | Formula | At $\ell = 9$ | At $\ell = 35$ |
|:---------------------------------------------|:---------:|:------:|:------:|
| a larger effect on the owners | $1+\ell$ | 10 | 36 |
| a smaller fall that destroys the bank | $1/(1+\ell)$ | 10% | 2.8% |
| more sales for \$1 of losses | $\ell$ | 9 | 35 |

- The bank of the balance sheet, $\ell = 9$: securities fall from 900 to 600, so assets fall by 15%. Net worth goes from 200 to [−100].
- At Bear Stearns, one dollar of losses forced sales of 35 dollars, if it wanted to keep its leverage.

[A rule for more own money works on all three rows at once.]

For home: the three results of the chapter side by side.

Equation (7). Let the value of the assets fall by the fraction f while D stays put. Net worth becomes E − fA. It reaches zero when f = E/A = 1/(1 + ℓ).

The textbook's example: investments fall from 900 to 600 billion, so total assets fall from 2,000 to 1,700, 15 percent, and net worth goes from +200 to −100.

The table is the Model overview's comparative statics. In logs, ln f* = −ln(1 + ℓ): doubling 1 + ℓ halves the cushion.

Households: with an 80 percent mortgage, ℓ = 4 and f* = 20 percent. A larger fall leaves the house worth less than the mortgage ("under water"). Lost housing wealth is one reason consumption fell in the Great Recession (Act III).

Bear Stearns: roughly 3 dollars of equity and 97 of borrowing per 100 of assets. The next slide explains the third row of the table.

## Losses force sales, and sales cause new losses

1. A bank loses $x$ dollars. Now its leverage is too high.
2. To go back to leverage $\ell$, it sells assets of $\ell\,x$ dollars and repays debt.
3. The bank of the balance sheet: a loss of 10 forces sales of [90].
4. Many banks sell the same assets. Prices fall again. Go back to 1.

[In this circle of **fire sales**, small losses can shake the whole system of banks.]

The equation of the book chapter: assets left after the loss, A − x, minus the target, (1 + ℓ)(E − x), are the sales, ℓx.

Check with the bank of the balance sheet. After a loss of 10: assets 1,990, debt 1,800, own money 190. With leverage of 9 it can hold assets of 10 × 190 = 1,900. So it sells 90, and the debt falls to 1,710.

Ask: why is it no problem when only one bank does this?

Equation (8). After a loss of x, assets are A − x and equity E − x, so leverage jumps to D/(E − x). To restore the old leverage the assets must shrink to (1 + ℓ)(E − x). Expand and use A = (1 + ℓ)E: the sales needed are ℓx. The book chapter checks it: a loss of 10 forces sales of 90 and leaves leverage at 9.0.

This is deleveraging. One bank selling is harmless. Many leveraged banks selling the same kind of assets at the same time push those prices down, which causes new losses everywhere, which equation (8) turns into new sales.

Systemic risk: banks lend to and insure one another every day. Paul O'Neill, a former Treasury secretary, compared it to ten bottles of water with one poisoned: if no one knows which, no one drinks. Banks stopped lending to one another (the spread of Act I) because no one knew which balance sheet held the bad mortgages.

The full derivation is in the book chapter's Model overview.

## Everybody wants the money back

[Notebook question 4 · 4 minutes]

[A bank has deposits of 1,000, cash of 100, and net worth of 200. After a rumor, all depositors come on the same day. Assets sold in a hurry bring 10 percent less.]

1. **Predict.** Does the bank survive this day? And if the hurry costs 20 percent?
2. **Test.** Run the cell, and read the last row. Then change **discount** from 10 to 20, and run it again.
3. **Explain.** Yesterday the bank owned more than it owed. What destroyed it? What would you do?

[**Finished early?** Keep 20, and write 300 for **cash**. Does the bank survive now?]

Net worth is the own money of the bank, 200 on the balance sheet. The bank needs 900 more than its cash, so it has to sell assets for 900. With a discount of 10 percent, it must give away assets of 1,000 to get 900.

The next slides give the answer. Collect predictions first.

## A run can destroy a bank that was solvent in the morning

| A sale in a hurry brings less by | Loss | Net worth after the run |
|:--------------------------------------------|:------:|:------:|
| 10% | 100 | 100 |
| 18.2% | 200 | [0] |
| 20% | 225 | [−25] |

- Everybody leaves. Cash pays the first 100, and assets sold in a hurry must pay 900.
- At normal prices, the bank has enough for everybody.

[The first in the line gets all the money, and the last one may get nothing. So everybody runs.]

Start with the predictions. With a discount of 10 percent the bank survives, and with 20 percent it fails.

The calculation: to get 900 in cash with a discount of 20 percent, the bank must sell assets of 900/0.8 = 1,125. It loses 225, more than its net worth of 200. The limit is 200/1,100 = 18.2 percent.

Fast students with cash of 300: then only 700 must come from sales. The loss is 0.2 × 700/0.8 = 175, and net worth is 25. The bank survives. This is the reason for rules on cash.

In 2007 and 2008 most of the money that left was not in deposits. It was short-term debt, and the lenders did not renew it.

## The larger the run, the larger the loss

$$\text{loss} = \frac{\delta\,(W-R)}{1-\delta}$$

- $W$: deposits that leave
- $R$: cash and reserves
- $\delta$: discount of a sale in a hurry

With a discount of $\delta = 25\%$:

| Leaves | Loss | Net worth |
|:------:|:------:|:------:|
| 100 | 0 | 200 |
| 400 | 100 | 100 |
| 700 | 200 | [0] |
| 1,000 (all) | 300 | −100 |

[With a discount of 25%, it is enough that 70% of the deposits leave.]

For home: the formula behind question 4, and how large a run must be.

Equation (9). If withdrawals exceed cash, the bank must sell illiquid assets of book value S with (1 − δ)S = W − R. It gives up S and gets (1 − δ)S, so it loses δS = δ(W − R)/(1 − δ), and that comes out of net worth.

Two ways to solve the failure condition, loss ≥ E. For δ in a full run (W = all deposits, 1,000): δ* = E/(E + W − R) = 200/1,100 = 18.2 percent. For W at a given discount: W* = R + E(1 − δ)/δ; at δ = 25 percent, W* = 100 + 200 × 3 = 700, 70 percent of deposits. The table is the check of the book chapter.

Comparative statics: a run is harder to trigger (W* larger) with more cash R, more equity E or a smaller discount δ. Each policy works on one of them: reserve requirements raise R, capital requirements raise E, a lender of last resort removes the fire sale, and deposit insurance removes the reason to run.

In 2007–08 the runs were not on insured deposits but on banks' short-term debt, which lenders could simply refuse to renew.

## Illiquid is not the same as insolvent

[A bank that cannot pay its depositors today has made bad loans.]

[Our bank was **solvent**: it owned 200 more than it owed. It was **illiquid**: it could not turn its loans into cash in one day. If all expect a run, it is best to be the first, and the fear comes true.]

This is the logic of Diamond and Dybvig (1983, Journal of Political Economy): a bank turns illiquid loans into liquid deposits, and that service makes it vulnerable to self-fulfilling runs. Without a run the fire-sale discount never matters; with one, it turns a liquidity problem into a solvency problem.

Real cases mix the two. In 2008 many institutions had both: real losses on mortgage securities (solvency) and lenders who stopped renewing short-term funding (liquidity). In a panic it is hard, even for regulators, to tell which bank is which. That difficulty is at the heart of the policy debate in Act III.

Ask: why does deposit insurance stop runs even if it is almost never paid out? (If every depositor knows their money is safe, no one gains by running first, so the bad equilibrium disappears.)

## An interest rate spread is a thermometer of fear

Lend \$1 to a bank that fails with probability $p$, or lend it safely. Both must pay the same on average:

$$(1-p)(1+i) = 1+i^f \quad\Rightarrow\quad i - i^f \approx p$$

| | Spread, $i - i^f$ | Fear of failure within a year |
|:-----------------------|:------:|:------:|
| Calm years | 0.3 points | about 0.3% |
| October 2008 | 3.35 points | about [3.2%] |

[The spread rises almost one for one with the risk that lenders see. In 2008 they saw ten times more.]

This slide goes back to question 2. The letter i is the rate for the bank, and i with an f is the safe rate, the one of the government. The left side of the equation is the average payment: the bank repays with probability 1 − p, and it pays nothing if it fails.

The exact spread is (1 + i^f)p/(1 − p).

Equation (10). The approximation holds when p and the T-bill rate are small. The book chapter's check with a T-bill rate of 1 percent: a default probability of 0.3 percent gives a loan rate of 1.30 percent and a spread of 0.30 points; 3.2 percent gives 4.34 and 3.34 points. In both cases the expected payoff equals the T-bill's, 1.0100.

The slope of the spread with respect to p is (1 + i^f)/(1 − p)², close to 1.

Caveats: if lenders recover part of the loan when a borrower fails, the spread is smaller for the same p; if they dislike risk, it is larger. Banks that worry about their own funding also hoard cash rather than lend it, which adds a liquidity premium. Either way the spread moves with fear.

This closes Act II. Back to the data: what did the crisis do to output, jobs and prices, and how did the pandemic compare?

# Two recessions compared

[Act III]

## Deaths and lost output

[Notebook question 5 · 3 minutes]

[Countries paid for the pandemic with lives and output. Lost output is how far GDP was below its level of 2019, added up, in percent of the GDP of one year.]

1. **Predict.** Deaths to the right, lost output up: do the points go up, go down, or show no pattern?
2. **Test.** Run the cell. Then write **"United Kingdom"** in the place of the United States, and compare the two.
3. **Explain.** What did the two share, and what not? What could be the reason?

[**Finished early?** Find a country with few deaths and much lost output.]

The sentence above the graph names the marked country with both numbers. It also gives the slope of the line, so collect the predictions before students run the cell.

The next slides give the answer. Collect predictions first.

## The same deaths, and very different losses of output

| Until March 2023 | Deaths per million | Lost output |
|:--------------------|:------:|:------:|
| United States | 3,265 | [3.3%] |
| United Kingdom | 3,278 | [13.5%] |
| Japan | 589 | 2.4% |
| India | 372 | 8.8% |

- The points show no clear pattern. The correlation is only 0.18: zero means no line, and 1 a perfect line.
- In the United States, 1 of 306 people died of Covid-19.

[The two costs were largely separate. A cloud of points does not tell the reasons.]

Start with the predictions. Many expect a line that goes up: more deaths, more fear, more lost output. Others expect a line that goes down: a strict lockdown saves lives and costs output. The data show neither.

Fast students: India and Iceland had few deaths and lost much output. Iceland: 489 deaths in a million, and 12.3 percent of the output of one year.

Numbers: the book chapter's Fig. 5 key numbers. U.S. deaths, 3,264.6 per million by 22 March 2023, so one out of every 1,000,000/3,264.6 = 306 people, the textbook's "1 out of every 300". Brazil 1 in 300, the U.K. 1 in 305, Italy 1 in 316. U.S. death rates were 3.4 times Norway's, 5.5 times Japan's and 4.9 times South Korea's, the textbook's "lower by a factor of 3 or 5".

The U.S. GDP loss is 3.3 percent of a year's GDP with today's data; the textbook's 3.7 used GDP as published in early 2023. Data are revised long after a crisis.

A correlation across countries is not a causal trade-off. Countries differ in age structure, density, tourism, how they count deaths and how much they spent to support incomes.

## More deaths did not mean more lost output

[Data: Our World in Data, Covid-19 deaths per million ([ourworldindata.org/covid-deaths](https://ourworldindata.org/covid-deaths)), from the WHO; OECD, Quarterly National Accounts, real GDP volume index (`DSD_NAMAIN1@DF_QNA`), [OECD Data Explorer](https://data-explorer.oecd.org/). Chart inspired by Fig. 10.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the points of question 5, with a slider for the date.

How to read it: one dot per country. Across: cumulative confirmed Covid-19 deaths per million people. Up: the GDP loss, the sum of the quarterly shortfalls of real GDP below its 2019Q4 level from 2020Q1, in percent of one year's GDP (equation 12). A value of 6 means the country lost as much output as 6 percent of one year's GDP. The slider chooses the date of the death count; hover for the names.

Do live:

1. On "March 2023", the textbook's date, the title gives the correlation: 0.18.
2. Point at Spain (top: the most output lost), Bulgaria and Hungary (right: the most deaths per person), and China, Japan and South Korea (low on both).
3. Move to "August 2026": the dots move right as deaths kept rising (by more than 500 per million in Sweden), but the ranking hardly changes.

Data hygiene: Chile's cumulative count falls by 78 per million between the two dates, because Chile revised its earlier reports.

## GDP in the pandemic

[Did every economy fall as far in 2020, and come back as fast?]

Ask: which country do you expect to have fallen most in the spring of 2020: the U.S., Germany, Sweden (which avoided a strict lockdown), South Korea, Spain or the U.K.?

## The fall of spring 2020 ranged from 4% to 22%

[Data: OECD, Quarterly National Accounts, real GDP, chain-linked volumes, seasonally adjusted (`DSD_NAMAIN1@DF_QNA`), [OECD Data Explorer](https://data-explorer.oecd.org/). Chart inspired by Fig. 10.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Ask first: which country fell most in the spring of 2020: the United States, Germany, Sweden, South Korea, Spain, or the United Kingdom? Sweden had no strict lockdown.

The area below 100 is the lost output of question 5. The table for home has the numbers.

How to read it: real GDP of each country as an index with 2019Q4 = 100. A value of 90 means GDP was 10 percent below its pre-pandemic level. The menu switches between the textbook's six countries and regions of 49 economies; click a country in the legend to add or hide it.

Do live:

1. "Textbook's view": in 2020Q2, the U.K. and Spain about −22 percent; the U.S., Germany and Sweden about −9 to −11; South Korea only −4.
2. Point at the U.K.'s second dip in early 2021, during a new lockdown.
3. Add India: the deepest fall of all 49 economies, −23.8 percent, yet 46.5 percent above 2019 by 2026.
4. Data hygiene: add Ireland, 41 percent above 2019, much of it profits booked there by multinational firms.

## Deep falls, fast climbs, then paths that split

| Country | Lowest | Back at 100 | Lost output | 2026Q2 |
|:-------------|:------:|:------:|:------:|:------:|
| U.S. | 90.9 | 2021Q1 | 3.3% | [116.3] |
| S. Korea | 96.0 | 2021Q1 | 1.9% | 114.5 |
| Sweden | 91.2 | 2021Q1 | 3.5% | 109.3 |
| Germany | 89.4 | 2021Q4 | 5.0% | [101.9] |
| U.K. | 77.8 | 2021Q4 | 13.5% | 106.2 |
| Spain | 78.0 | 2022Q2 | [17.4%] | 111.9 |

[Real GDP, with the end of 2019 = 100. Lost output is counted until 2022Q3, in % of the GDP of one year.]

[Most economies were back at their level of 2019 within one or two years. The lost output is the area below 100.]

The book chapter's table for Fig. 6. GDP loss in percent of one year's GDP, equation (12): add up, quarter by quarter, 100 minus the index when it is below 100, and divide by 4 because each quarter is a quarter of a year. The U.S. value, 3.3, is the GDP loss of Fig. 5.

After the textbook's data end, the paths spread out: the U.S. kept growing fast, while German GDP has stayed close to its 2019 level for four years. That is a story for the long-run chapters (and for energy prices after 2022), not for the pandemic.

## Should governments trade output for lives?

[In 2020 governments closed schools, shops, and borders. How should they weigh lives saved against lost output?]

### What the numbers say
- A U.S. agency values a life at \$10 million. With 40 years ahead, one year is worth \$250,000.
- Three lost years of life expectancy: [\$750,000] per person.
- Lost output: 3% of the income of one year.

### What is debated
- Did rules or fear empty the shops?
- Whose lives, and whose jobs?
- One value for every life is a convention.

Numbers: the book chapter's "lives lost and their value". A value of a statistical life V of 10 million dollars, the figure the U.S. Environmental Protection Agency uses to weigh safety rules, spread over T = 40 remaining years: v = V/T = 250,000 dollars a year. Discounted at 3 percent, a year of life is worth about 433,000 dollars, because later years count for less. Three years of life expectancy lost: 750,000 dollars per person, many times the lost output of equation (12).

The research. Hall, Jones and Klenow (2020, Federal Reserve Bank of Minneapolis Quarterly Review) value the deaths of the pandemic in consumption terms and find that society would accept a large fall in consumption to avoid them. Goolsbee and Syverson (2021, Journal of Public Economics) compare neighboring counties with and without stay-at-home orders and find that most of the fall in consumer visits came from people's own fear of infection, not from legal orders: so lifting rules early would not have restored the economy. Both are contested; other studies find larger effects of orders.

The left column's numbers are the textbook's illustration. The right column's points: the elderly carried most of the deaths; the young lost schooling and jobs; a statistical life is a policy convention, and some argue for valuing life-years instead.

Ask the policy students: would you use the same value of a life for a highway rule and a pandemic lockdown? Why or why not?

## The way back to 5 percent

[Notebook question 6 · 4 minutes]

[Unemployment in the United States was 4.4 percent in May 2007 and 3.5 percent in February 2020. Then came two recessions.]

1. **Predict.** After its highest month, how long was the way back to 5 percent? For each recession: about 1, 3, or 6 years.
2. **Test.** Run the cell. For each one, find the highest month, and the first with 5 percent or less.
3. **Explain.** Compare the height of the peaks with the way back. What was different for banks?

[**Finished early?** Write **["United States", "Spain"]** in the place of the country. Was Spain back by 2022?]

The text above the graph names the peak of 2020, but not the time of the way back. Students do not need the exact month: half a year more or less is fine.

The next slides give the answer. Collect predictions first.

## The way back took 71 months, and then only 17

| Unemployment | Before | Highest | 5% again | Months |
|:-------------|:----:|:----------:|:------:|:----:|
| Great Recession | 4.4% | 10.0%, Oct. 2009 | Sept. 2015 | [71] |
| Covid-19 | 3.5% | 14.8%, April 2020 | Sept. 2021 | [17] |

- After 2008, banks and households paid back debt for years, and they spent less.
- In 2020 the balance sheets were not broken. Many workers went back to their firm.

[The size of a slump and the length of the way back are two different things.]

Start with the predictions. Most students expect a longer way back after the higher peak.

The months are counted from the highest month. September 2015 is the first month with 5.0 percent, and in September 2021 the rate was 4.7 percent.

The reasons are our reading, and not a measurement. A crisis of balance sheets (Act II) leaves households and banks with too much debt. In 2020 many workers were sent home for a time, and their employer called them back.

Fast students with Spain: 7.9 percent in May 2007, 26.4 percent in February 2013, and 13.2 percent at the end of 2022. So it was not back, and in August 2026 the rate was still 10.0 percent. Spain had a second crisis from 2010 on, the euro crisis.

## Unemployment rose by 5.6 points in the Great Recession, and by 11.3 in 2020

[Data: U.S. Bureau of Labor Statistics, Unemployment Rate ([`UNRATE`](https://fred.stlouisfed.org/series/UNRATE)); NBER ([`USREC`](https://fred.stlouisfed.org/series/USREC)), via FRED. Chart inspired by Fig. 10.9 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the data of question 6, with a slider for each recession.

How to read it: the U.S. unemployment rate, monthly, seasonally adjusted. The slider picks a recession; the title gives the lowest rate before the peak and the highest rate in the window.

Do live:

1. "Great Recession": from 4.4 percent in March 2007 to 10.0 percent in October 2009, the textbook's numbers. Then six years to get back to 5 percent.
2. "Covid-19 recession": from 3.5 percent in September 2019 to 14.8 percent in April 2020; below 4 percent again by the end of 2021.
3. "2001 recession": from 3.8 to 6.3 percent, a rise of 2.5 points whose peak came in mid-2003, long after the recession ended.

Data hygiene: October 2025 is missing; the BLS could not run its household survey during the federal government shutdown.

## The pandemic destroyed jobs faster and brought them back faster

[Data: BLS, total nonfarm payroll employment ([`PAYEMS`](https://fred.stlouisfed.org/series/PAYEMS)); NBER ([`USREC`](https://fred.stlouisfed.org/series/USREC)), via FRED. Chart inspired by Fig. 10.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the number of jobs behind the next slide.

How to read it: total nonfarm payroll employment in millions of jobs, monthly, seasonally adjusted, from a survey of employers. Shaded bands are NBER recessions.

Do live: drag the range slider under the chart to zoom in on 2007–2015, then on 2020–2023, and compare how long each climb back took.

Point at the Great Recession: employment kept falling for months after the recession officially ended in June 2009. Then the cliff of 2020: more than half of the lost jobs were back by the end of 2020.

## 8.7 million jobs took 77 months to return; 21.9 million took 28

| Recession | Jobs lost | Share | Lowest | Months |
|:-----------|:------:|:----:|:------:|:------:|
| Great Recession | 8.7 million | 6.3% | Feb. 2010 | [77] |
| Covid-19 | 21.9 million | 14.4% | April 2020 | [28] |

- The number of jobs tells the same story as unemployment.
- The smaller loss took almost three times as long.

[A recession of banks and a recession of closed shops are not the same illness.]

Numbers: the book chapter's Fig. 7 key numbers. Great Recession: 8.69 million jobs, 6.28 percent of employment, from December 2007 to February 2010, and back at the old peak in May 2014, 77 months after it. Covid-19: 21.87 million jobs, 14.36 percent, from February to April 2020, back in June 2022, 28 months after the peak. Months are counted from the month before the fall, when the number of jobs was highest. For unemployment, question 6 counts from the worst month.

The interpretation is our reading, not a measurement: a crisis rooted in balance sheets (Act II) leaves households and banks paying down debt for years, which holds back spending. In 2020 many workers were on temporary layoff and returned to the same employer.

## Jobs across countries

[Did every rich country lose as many jobs as the United States in the spring of 2020?]

Ask: in April 2020 the U.S. unemployment rate reached 14.8 percent. Guess Germany's. Then show the chart.

## Some countries kept their workers, and the U.S. let them go

[Data: OECD, Infra-annual labour statistics, employment from labour force surveys (`DSD_LFS@DF_IALFS_EMP_Q`), [OECD Data Explorer](https://data-explorer.oecd.org/). Chart inspired by Fig. 10.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: employment from each country's household survey (people aged 15 and over with a job), quarterly, as an index with 2019Q4 = 100, so countries of very different sizes can be compared. The menu shows the textbook's view or a region; click a country in the legend to add it.

Do live:

1. The title: the largest Covid-19 fall, the United States, −13.3 percent from 2019Q4 to 2020Q2. Add Canada: −13.0 percent.
2. Add Germany, Japan and the United Kingdom: falls of only 1.7 to 2.4 percent.
3. Add Spain: before Covid-19 it had a much worse crisis, −17.5 percent from 2008 to 2013.

Data hygiene: Brazil and Indonesia show no data, because their series stop before the 2019Q4 base.

## Germany, Japan and the U.K. lost hours, not jobs

| End of 2019 to the lowest quarter of 2020 | Jobs |
|:--------------------------------------|:------:|
| United States | [−13.3%] |
| Canada | −13.0% |
| Germany, Japan, United Kingdom | [−1.7% to −2.4%] |

- The last three paid firms to keep their workers with fewer hours. In Germany, this is called *Kurzarbeit*.
- The United States let jobs go, and it paid the workers who lost them.

[Two ways to share the same shock: cut the hours, or cut the job and insure the worker.]

The lowest quarter is the second one of 2020 in the United States, Canada, and Japan, the third one in Germany, and the fourth one in the United Kingdom. The numbers are for 2020 only: in the same data, employment in Germany is 5.7 percent below its old level in the first quarter of 2021.

Numbers: the book chapter's "Beyond the U.S." notes for Fig. 7. In the household survey the U.S. fall was a little larger than in payrolls (11.8 percent in quarterly averages). Unemployment tells the same story (fig. 9b): Germany's rate was at most 3.9 percent in 2020, while the U.S. rate jumped to 14.8 and Canada's to 14.2.

This slide sets up the next policy question.

## Should governments insure jobs or insure workers?

[In a sudden stop, should the state pay firms to keep their workers, or pay the workers who lose their jobs?]

### Insure the job
- Workers stay in their firm, so output can start again at once.
- Unemployment hardly moves.
- It works best when the shock ends soon.

### Insure the worker
- Workers can move to firms that grow.
- It does not keep jobs that will vanish anyway.
- No money goes to firms that would have kept their workers.

Insure the job means short-time work: the state pays a part of the wage. Insure the worker means unemployment insurance.

The data are the book's: employment fell 1.7 to 2.4 percent in Germany, Japan and the U.K., 13.3 percent in the U.S.; U.S. payroll jobs were back at their peak after 28 months.

The research. Giupponi, Landais and Lapeyre (2022, Journal of Economic Perspectives, "Should We Insure Workers or Jobs during Recessions?") compare the two tools and argue that short-time work is most useful for large, temporary shocks, while unemployment insurance is better when reallocation is needed. Giupponi and Landais (2023, Review of Economic Studies) find that Italy's short-time work saved jobs in the Great Recession but slowed the move of workers to more productive firms. Cahuc, Kramarz and Nevoux (2018, IZA working paper) find that in France it saved jobs in hard-hit firms but paid windfalls to others. On the U.S. side, Ganong, Noel and Vavra (2020, Journal of Public Economics) show that the CARES Act's flat supplement gave many unemployed workers more than their previous wage. The size of these effects is contested.

The pandemic was the ideal case for short-time work: a shock everyone expected to end. The Great Recession, which reshaped construction and finance, was less so.

Ask the policy students: which tool would you choose for a shock that permanently shrinks one industry, such as coal or retail?

## Short-run output

[Which slump cost more output in total: 5% below potential output and many years long, or 9% below it and one year long?]

Recall Chapter 9: short-run output Ỹ is the percent gap between actual GDP and potential GDP. Ask students to estimate which slump was more costly before showing the chart.

## After 2009 output stayed below potential for years; after 2020, for about a year

[Data: BEA, real GDP ([`GDPC1`](https://fred.stlouisfed.org/series/GDPC1)); CBO, real potential GDP ([`GDPPOT`](https://fred.stlouisfed.org/series/GDPPOT)), via FRED; 2023 vintage from [ALFRED](https://alfred.stlouisfed.org/series?seid=GDPC1); NBER ([`USREC`](https://fred.stlouisfed.org/series/USREC)). Chart inspired by Fig. 10.8 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Short-run output is the distance between output and potential output, in percent (Chapter 9). Ask before you point: which slump cost more output in total?

How to read it: short-run output Ỹ = (Y − Ȳ)/Ȳ, in percent, quarterly. Two vintages: today's data, and the data as published in February 2023, when the textbook was written (it stops in 2022Q4). Since then the BEA has revised GDP and the CBO has re-estimated potential output. Click a vintage in the legend to hide it.

Point at the two shapes: a long, shallow trough after 2008 and a deep, narrow one in 2020. Then at the vintages: same shape, but today's data put output higher, and above potential since 2021.

## The cost of a slump is its depth times its length

$$\text{lost output} \approx \tfrac{1}{2} \times \text{depth} \times \text{years}$$

| United States | Lowest $\widetilde{Y}$ | Below zero | Lost output |
|:-----------|:------:|:------:|:------:|
| Great Recession | −5.0% | about 9 years | [21.3%] |
| Covid-19 | [−8.8%] | about 1 year | [3.4%] |

- $\widetilde{Y}$ is the distance from **potential output**, the output with normal use of people and machines.
- The dip looks like a triangle. Lost output is in % of the GDP of one year.

[The Great Recession was less deep, but it cost about six times as much output.]

Try the rule on the board: one half times 5 times 9 years is about 22. For 2020: one half times 8.8 times about one year is about 4. The exact sums are 21.3 and 3.4.

The table has the exact sums. Output was back at potential in the first quarter of 2018, and in the second quarter of 2021.

The exact way is equation (12) of the chapter: add the quarterly gaps below potential and divide by 4. The book chapter computes the exact sums: 21.3 percent of a year's GDP for the Great Recession and 3.4 for Covid-19. The triangle rule gives about ½ × 5 × 9 ≈ 22 and about 4.

Numbers: the book chapter's Fig. 8 key numbers. Today's data: lowest −4.98 percent in 2008–09 and −8.83 in 2020; Ỹ averaged −1.48 percent from 2010 to 2019; first quarter above zero after 2009, 2018Q1; after 2020, 2021Q2. The 2023 vintage: −5.48 and −10.42, the textbook's "more than 5 percent" and "−10 percent"; back above zero only in 2021Q4.

Growth and the gap (Chapter 9): closing a gap of 5 percent in five years takes growth one point a year above potential, every year. The U.S. recovery after 2009 grew only a little faster than potential, which is why the gap closed so slowly.

Potential output is an estimate; the OECD's U.S. gap for 2020 is −4.2 percent against −3.3 for the CBO-based annual average.

## Unemployment across countries

[Was 10% unemployment high by international standards?]

Ask: name a rich country where unemployment went above 20 percent in the last two decades.

## The euro crisis pushed unemployment far above the U.S. peak

[Data: OECD, harmonised unemployment rates, monthly (`DSD_LFS@DF_IALFS_UNE_M`), [OECD Data Explorer](https://data-explorer.oecd.org/); NBER ([`USREC`](https://fred.stlouisfed.org/series/USREC)). Chart inspired by Fig. 10.9 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the OECD's harmonised unemployment rates, each country's labour force survey adjusted to one international definition. For the U.S. it is exactly the BLS rate of Fig. 9. Shaded bands are U.S. recessions. The menu shows the textbook's view or a region; click a country in the legend to add it.

Do live:

1. Add Spain and Greece: above 26 and 28 percent in 2013, during the euro crisis. The euro area as a whole peaked at 12.3 percent in 2013.
2. Add Germany: its rate fell through the Great Recession, from 11.2 percent in 2005 to below 4 percent, and in 2020 it was at most 3.9 percent.
3. Add Canada: 14.2 percent in 2020, close to the U.S.

## Both recessions were much deeper than the average one since 1953

| From the peak to the trough | Average of the 9 before | Great Recession | Covid-19 |
|:------------------------------------------|:------------------:|:---------------:|:-----------:|
| Real GDP | −1.6% | −3.8% | [−9.1%] |
| Jobs | −1.8% | −5.0% | −11.8% |
| Consumption | [+0.4%] | −2.3% | −10.2% |
| Investment | −12.9% | [−29.3%] | −16.1% |
| Exports | −1.1% | −9.2% | −23.9% |

[In a typical recession consumption hardly moves. In both recent ones it fell.]

The rows that are not on the slide, in the same order: unemployment rate +2.3, +4.5, and +9.4 points; government purchases +1.2, +5.3, and +3.3 percent; imports −4.2, −17.9, and −19.9 percent.

The book chapter's Table 10.1, with today's data: the change between the NBER peak and trough quarters, for the nine recessions from 1953 to 2001, the Great Recession (peak 2007Q4) and Covid-19 (peak 2019Q4).

Our numbers differ from the textbook's for two reasons. Data revisions: today's data make the Great Recession milder (GDP −3.8 instead of −4.7, investment −29.3 instead of −34.0); the chapter's data notes show that data as published in 2012 give the textbook's values. Dates: the textbook's employment fall of 6.3 percent is the monthly peak-to-trough fall of Fig. 7, not the change between NBER quarters (5.0).

Every pattern of the textbook's table holds. Investment, exports and imports fall sharply in every recession; government purchases rise, in part because of stimulus.

Consumption: households usually smooth consumption on their long-run income (Chapter 16). In 2008–09 the falls in house and stock prices cut household wealth, and consumption fell. In 2020 people stayed away from shops, restaurants and travel.

## Investment pulled GDP down in 2008–09; consumption in 2020

| Points of GDP growth | Great Recession | Covid-19 |
|:---------------------------------|:---------------------:|:---------------------:|
| Consumption | −1.51 | [−6.86] |
| Investment | [−4.79] | −2.89 |
| Government | +1.05 | +0.57 |
| Exports | −0.99 | −2.82 |
| Imports (a fall adds) | +2.50 | +2.88 |

[A small component that moves a lot can matter more than a large one that hardly moves.]

For home. Each number is the share of a component in GDP, times its own change. The sums are −3.74 and −9.13 points.

Equation (13): divide the change in Y = C + I + G + EX − IM by Y and write each term as a share times a percent change.

The book chapter's contributions. Great Recession: investment, 16.3 percent of GDP, fell 29.3 percent, a contribution of −4.79 points, more than the whole fall in GDP; consumption, 67.0 percent of GDP, fell 2.3 percent, −1.51 points. Covid-19: consumption, 67.3 percent of GDP, fell 10.2 percent, −6.86 points.

Imports fell 17.9 and 19.9 percent, which added 2.50 and 2.88 points: part of what households and firms stopped buying had been made abroad.

Real GDP is in chained dollars, which do not add up exactly. So the sums differ a little from the growth of GDP, −3.82 and −9.09 percent.

## Recessions are mostly investment slumps

[Recessions happen when households stop spending.]

[In the average U.S. recession from 1953 to 2001, consumption rose by 0.4%, and investment fell by [12.9%]. In 2008 and 2009, investment pulled GDP down three times as much as consumption. Only 2020 was led by consumption, when shops and travel stopped.]

In points of GDP: investment −4.79 and consumption −1.51 in the Great Recession, −2.89 and −6.86 in 2020. The government and imports pushed the other way.

The exact claim is about the component with the largest pull. Practice problem 5 finds one more exception: in 1953 it was government spending, at the end of a war.

Numbers: the book chapter's Table 10.1 and the contributions of equation (13).

Why investment swings so much: firms can postpone new machines and buildings, and households can postpone new houses (residential investment is part of investment). Postponing consumption is harder, and households smooth it on long-run income.

The exception proves the point: in 2020 consumption fell because the goods and services themselves were not available, and because people feared infection.

## Inflation after the pandemic

[When did inflation return after the pandemic began, and how high was it?]

Ask: did prices start rising in 2020, when the pandemic began, or later? Which economy had the highest inflation: the U.S., the U.K. or the euro area?

## Inflation came back a year into the pandemic, highest in Europe

[Data: BLS, CPI-U ([`CPIAUCNS`](https://fred.stlouisfed.org/series/CPIAUCNS)), via FRED; ONS, CPIH, via the OECD prices database (`DSD_PRICES@DF_PRICES_ALL`); Eurostat, HICP, euro area ([`prc_hicp_minr`](https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr/default/table)). Chart inspired by Fig. 10.10 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: 12-month inflation in the U.S., the U.K. and the euro area, monthly. The slider switches the measure: the log change 100 × ln(P_t/P_t−12), which the textbook's figure uses, or the usual percent change.

Do live:

1. On "log change": the 2022 peaks, U.S. 8.7, U.K. 9.2, euro area 10.1 percent.
2. Switch to "percent change": the peaks rise by about half a point, to 9.1, 9.6 and 10.6. Equation (4): π = 100(e^(π_log/100) − 1); the gap grows with the square of inflation, about 0.02 points at 2 percent and about 0.5 at 10.
3. Point at 2015–2019, between about −0.5 and 3 percent, and at 2020, when euro-area inflation went below zero.

Gaps: no U.S. CPI for October 2025 (government shutdown); the U.K. figure for September 2026 was not yet published.

## Inflation fell in 2020 and came back only in 2021

[The pandemic sent prices up right away.]

[In 2020 inflation *fell*, and in the euro area it was even below zero for some months. It rose above 3% in [April 2021] in the United States, and later in the same year in Europe. The highest points came in 2022.]

In percent: above 3 percent in April 2021 in the United States, in August in the United Kingdom, and in September in the euro area. The highest points in percent are in the text of question 7: 9.1 in June 2022 in the United States, and 9.6 and 10.6 in October 2022 in the United Kingdom and in the euro area.

The book chapter and the figures of this deck use changes in logs. There the same peaks are 8.7, 9.2, and 10.1 percent. The mind map on the first slide has the log numbers too.

Since the pandemic did not raise inflation at once, something else must explain 2021–22: the textbook lists the candidates and returns to them in Chapter 12 with the short-run model (large fiscal transfers, supply bottlenecks, the shift of demand from services to goods, and the energy shock after Russia invaded Ukraine). Economists still debate their weights.

By 2026 inflation was back to about 3 to 4 percent (in logs): U.S. 3.67 (September 2026), U.K. 3.19 (August), euro area 3.69 (September), still above the 2 percent the central banks aim for.

Beyond the three (fig. 10b): Germany 10.9 percent in October 2022, Brazil 11.5 in April 2022, Estonia and Hungary above 22 percent; China, Japan and Switzerland below 4.5 percent all through 2021–23.

## Inflation without energy and food

[Notebook question 7 · 3 minutes]

[In 2022, inflation reached 10.6 percent in the euro area, 9.6 in the United Kingdom, and 9.1 in the United States. Core inflation leaves out energy and food.]

1. **Predict.** Put the three in order for core inflation in 2022. Is it the same order?
2. **Test.** Run the cell. Then write **"core"** in the place of "consumer prices", and read the highest points in 2022.
3. **Explain.** What does the new order say about the reasons for inflation?

[**Finished early?** Which of the three had the highest core inflation in 2023?]

The graph shows the usual percent change over twelve months. The figure on core inflation in the deck and in the chapter uses changes in logs, which are up to half a point lower at the peaks.

The next slides give the answer. Collect predictions first.

## Without energy and food, the order turns around

| Highest in 2022 | All prices | Core |
|:----------------------|:------:|:------:|
| Euro area | [10.6%] | 5.2% |
| United Kingdom | 9.6% | 5.8% |
| United States | 9.1% | [6.6%] |

- In October 2022, the two rates of the euro area were 5.6 points apart. In the United States the distance was never more than 3.1 points.
- In 2023 core inflation was highest in the United Kingdom, 6.5%.

[In Europe a few prices rose very fast. In the United States more prices rose together.]

Start with the predictions. Most students keep the same order.

The numbers are percent changes over twelve months, as in the notebook. Core, highest month of 2022: United States 6.63 in September, United Kingdom 5.82 in October, euro area 5.18 in December. In 2023: United Kingdom 6.49 in May, euro area 5.66 in March, United States 5.59 in March.

The gap between all prices and core, largest in 2022: euro area 5.59 points in October, United Kingdom 3.79 in October, United States 3.14 in June.

The book chapter and the next figure use changes in logs. There the highest core rates of 2022 are 6.42, 5.66, and 5.05 percent, and the gap of the euro area is 5.19 points. The order is the same.

Why it matters for policy (Chapter 12): a shock to energy prices may fade on its own. Broad inflation in services and wages points to strong demand, and central banks fear that it stays. Core inflation is a guide, not a rule: high energy prices also raise the cost of everything else, with a delay. This is one reason why core inflation in Europe peaked later.

## Without food and energy, U.S. inflation was the highest of the three

[Data: BLS, CPI less food and energy ([`CPILFENS`](https://fred.stlouisfed.org/series/CPILFENS)), via FRED; ONS, CPIH excluding food and energy, via the OECD; Eurostat, HICP excluding energy, food, alcohol and tobacco ([`prc_hicp_minr`](https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr/default/table)); other economies from Eurostat, the IMF CPI dataset and the OECD. Chart inspired by Fig. 10.11 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the lines of question 7 in logs, for 46 economies.

How to read it: the menu shows the core rates of the three economies, as in the textbook ("core, all three"), or the headline and core rates of one economy (46 in all). Twelve-month changes, in percent.

Do live:

1. "core, all three": the U.S. core rate peaks at 6.4 percent in September 2022, above the U.K. and the euro area in 2022.
2. Choose "Euro area": the gap between headline and core is largest there, up to 5.2 points in October 2022, because energy prices soared after Russia invaded Ukraine.
3. Choose "Estonia": food and energy added up to 11.3 points in 2022. Choose "Türkiye": core inflation peaked at 55.9 percent in April 2024, and the axis widens.
4. Data hygiene: choose "Japan": no data for 2022, because the OECD's monthly Japanese core index stops in June 2021.

## The Great Recession was a typical financial crisis in markets, milder in output

| | U.S. 2007–09 | average financial crisis |
|-----------------------------------|:------:|:------:|
| Real house prices | −35.7% | −35.0% |
| Real stock prices | −51.7% | −56.0% |
| Unemployment rate | +5.6 pp | +7.0 pp |
| Real GDP | [−3.8%] | [−9.3%] |

[Prices of houses and stocks fell as much as in a typical crisis. Output and jobs fell less. Was that luck, or policy?]

The book chapter's comparison with the textbook's Table 10.2, which reports the averages of twentieth-century financial crises from Reinhart and Rogoff ("The Aftermath of Financial Crises", 2009, American Economic Review Papers and Proceedings): the Great Depression, Japan in the 1990s, Sweden in 1991, the Asian crisis of 1997 and others. We do not have their data, so the right column is their averages, and the left column is ours: Figs. 1 and 4 for the asset prices, Fig. 9 for unemployment and Table 10.1 for GDP.

The headline: financial crises are long and costly. In the average one, unemployment rises by 7 points over almost five years and real GDP falls by close to 10 percent. The U.S. recession was deep, but milder than that.

One reason may be the policy response: the Fed's lending and rate cuts, the bank rescues and fiscal stimulus. That is the next debate.

## How much of their own money should banks put in?

[A rule sets the lowest net worth of a bank, in percent of its assets. How high should it be?]

### What the framework says
- The cushion is $f^* = E/A$.
- With 10%, a bank survives a fall of almost 10%. Bear Stearns had 2.8%.
- More net worth makes a run less dangerous.

### What is debated
- Banks: own money is expensive, so we lend less.
- Critics: expensive for the owners, not for society.
- Risk can move to lenders without rules.

The left column is Act II: equation (7) says the fall that wipes out the owners equals the capital ratio, so a capital requirement is a ceiling on leverage (6 percent ↔ ℓ ≤ 15.7) and a floor on the cushion. The bank-run model adds that more equity E raises the run needed to sink a bank.

After 2008 the Basel III accords raised the minimum equity banks must hold and added a simple leverage-ratio floor alongside the risk-weighted rules.

The research. Admati and Hellwig (2013, The Bankers' New Clothes, Princeton University Press) argue that equity is expensive for bankers mainly because debt is subsidized (tax deductions and implicit guarantees), and that much higher equity, a multiple of the pre-crisis levels, would cost society little. Miles, Yang and Marcheggiano (2013, Economic Journal) estimate the costs and benefits and find an optimal capital ratio far above the pre-crisis requirements. Others warn that higher requirements raise loan rates and move lending to "shadow banks" that the rules do not cover. The level is contested; the direction since 2008 has been up.

Ask the policy students: if you were the regulator, would you rather set one simple leverage limit, or many risk-weighted ones that banks can game?

## Should the central bank and the government rescue banks in a panic?

[In 2008 the Fed lent to banks, and Congress created a rescue fund. Lehman Brothers was allowed to fail. Is a rescue right?]

### The case for rescues
- A run can destroy a solvent bank.
- A loan from the central bank avoids the sale in a hurry.
- The spread was highest in the month after Lehman failed.

### The case against
- Rescues reward risk.
- In a panic, nobody knows which bank is solvent.
- The next bank may take larger bets.

The rescue fund had the name TARP. The Fed also lent to AIG, an insurance company. Without insurance, depositors still run: Silicon Valley Bank in March 2023 is practice problem 9 of the chapter.

The left column is the bank-run model: with δ* = 18.2 percent a full run sinks our solvent bank, and a lender of last resort that lends against illiquid assets spares it the fire sale. Deposit insurance (FDIC, since 1933) removes the reason to run. Fig. 3: the TED spread peaked at 3.35 points in October 2008, the month after Lehman failed.

Bagehot's rule (Lombard Street, 1873): in a panic, lend freely, at a penalty rate, against good collateral, to solvent institutions. The hard part is the last word.

The research. Diamond and Dybvig (1983, Journal of Political Economy) give the case for deposit insurance. Gorton and Metrick (2012, Journal of Financial Economics) show that the 2007–08 panic was a run on short-term "repo" funding of banks, outside deposit insurance. Bernanke (2018, Brookings Papers on Economic Activity) argues that the panic in funding markets, more than the housing losses themselves, explains why the recession was so deep. In March 2023 Silicon Valley Bank lost uninsured deposits in a day; the authorities then guaranteed all its deposits (Board of Governors of the Federal Reserve System, 2023, review of the supervision of SVB). Each rescue reopens the moral-hazard debate on the next slide.

Ask the policy students: should deposit insurance cover all deposits, or only small ones?

## "Bailouts reward the reckless"

[A skeptic says: "Before 2007, banks earned high profits with borrowed money. After it, taxpayers paid for the losses. If every large bank knows that it will be rescued, the next one takes even larger bets."]

[Reply: the worry is real. But when a bank fails in a panic, each dollar of losses forces $\ell$ dollars of sales, and healthy banks lose too. It is better that owners bear the losses *before* a crisis, with more own money. Rescue the system, not the shareholders.]

Take the objection seriously: it is the moral-hazard argument, and the evidence supports it. Kelly, Lustig and Van Nieuwerburgh (2016, American Economic Review) find that options on the financial sector in 2007–09 were priced as if the government would cap losses for the sector as a whole, an implicit guarantee investors could see. Large banks borrow more cheaply than small ones, which is consistent with a too-big-to-fail subsidy.

The reply uses Act II. Equation (8): every dollar of losses forces ℓ dollars of sales; with many banks selling the same assets, prices fall for everyone. The TED spread's peak came after Lehman failed, not before. Veronesi and Zingales (2010, Journal of Financial Economics) estimate that the October 2008 capital injections raised the value of banks' debt and equity by more than they cost taxpayers, because they stopped a run, while warning that the gains went largely to bondholders.

Rescues can be designed to hurt owners: in 2008, shareholders of Bear Stearns, Fannie Mae, Freddie Mac and AIG lost most of their stake. Capital requirements (the policy slide on own money) are the ex ante answer.

Ask: what is the difference between rescuing a bank and rescuing its shareholders?

## Two minutes about two recessions

[Notebook question 8 · to present after class · 4 minutes]

[Which recession was worse for one country: the one after 2007, or the one of 2020?]

1. **Choose.** Take one country, and write what you expect for its output, its unemployment, and its house prices.
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** Keep one graph. Compare depth and length. Write the fact, the number, and what you do not know yet.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. House prices exist for 58 countries. For a country without them, such as Bolivia, the last cell says so, and students use the first two. The United States is not a good choice, because the class has just seen it.

This question has no answer in the slides. Every student brings a different one.

## Back to Bear Stearns: each part of this lecture explains a piece

- **The crash:** house prices fell by 36%, and papers on houses lost value. Banks were afraid of each other.
- **The bank:** with 35 dollars of debt for each dollar of own money, a loss of [2.8%] is enough.
- **The slump:** broken balance sheets heal slowly. Unemployment needed [71 months] to fall back to 5%. After 2020 it needed 17.

[One piece is missing: how does fear between banks lower output? Chapter 14 has the model.]

Return to the number of the first slide and to the question on the board: how can such a small loss destroy a large bank? Ask one student to answer with the three acts, in three sentences.

Then the second question of the first slide: was 2020 the same story again? No. The fall was deeper, but the banks were not broken, the spread between banks (LIBOR, question 2) stayed below 1 point in every month, and the way back was short.

Bear Stearns collapsed in March 2008, half a year before Lehman Brothers. Its shareholders lost most of their stake.

What the class cannot explain yet: how a higher spread reaches firms and output. This is Chapter 14.

## What to remember from this chapter

- **Leverage** multiplies the losses of the owners by $1+\ell$. A fall of $1/(1+\ell)$ destroys the bank.
- **A run** can destroy a solvent bank, because a sale in a hurry brings less.
- **A spread** is a thermometer of fear.
- **The cost of a slump** is its depth times its length. The Great Recession was long, and the pandemic slump was deep and short.
- **Inflation** came back a year after the pandemic began.

A habit for every number: is it percent or points, percent or logs, and from which series?

Ask each student to write one sentence: how did a fall in house prices break the banks, and how was the pandemic slump different? A good answer: banks held mortgage securities with high leverage, so a modest fall in their value wiped out equity, forced fire sales and froze lending; the pandemic was a sudden stop with no broken balance sheets, so the economy came back fast.

For the policy students, three habits: ask who holds the losses and with how much leverage; separate a liquidity problem from a solvency problem; and judge a slump by its depth times its length.

##

Walk the three branches of the mind map in about a minute each: the crash of 2007–09 (cyan), why a housing bust broke banks (lavender), two recessions compared (green). Click the image to zoom in.

## Leverage turned a fall in house prices into a long slump. The pandemic hit harder and healed faster

[Next: Chapter 11, The IS Curve]

This chapter collected the facts of two recessions and the finance behind the first. Chapters 11 to 14 build the short-run model that explains them: the IS curve (how interest rates and shocks move output), monetary policy and the Phillips curve, and aggregate demand and supply. Chapter 14 returns to the financial crisis with the full model.

## Sources: data and figures

- **Figs. 1 and 4, house and stock prices.** Robert J. Shiller, U.S. Home Price and Related Data and U.S. Stock Market Data, [shillerdata.com](https://shillerdata.com/) (S&P CoreLogic Case-Shiller index; S&P Composite; BLS CPI). Inspired by Figs. 10.1 and 10.4 in Jones (2024).
- **Figs. 2 and 3, rates and spreads.** Federal Reserve Board, [`FEDFUNDS`](https://fred.stlouisfed.org/series/FEDFUNDS), [`RIFSPPFAAD90NB`](https://fred.stlouisfed.org/series/RIFSPPFAAD90NB), [`DTB3`](https://fred.stlouisfed.org/series/DTB3); ICE Benchmark Administration, [`TEDRATE`](https://fred.stlouisfed.org/series/TEDRATE); NBER ([`USREC`](https://fred.stlouisfed.org/series/USREC)), via FRED. Inspired by Figs. 10.2 and 10.3 in Jones (2024).
- **Figs. 5 and 6, the pandemic.** [Our World in Data](https://ourworldindata.org/covid-deaths) (WHO Covid-19 deaths); OECD, Quarterly National Accounts (`DSD_NAMAIN1@DF_QNA`), [OECD Data Explorer](https://data-explorer.oecd.org/). Inspired by Figs. 10.5 and 10.6 in Jones (2024).
- **Figs. 7 to 9, jobs, the gap and unemployment.** BLS, [`PAYEMS`](https://fred.stlouisfed.org/series/PAYEMS), [`UNRATE`](https://fred.stlouisfed.org/series/UNRATE); BEA, [`GDPC1`](https://fred.stlouisfed.org/series/GDPC1); CBO, [`GDPPOT`](https://fred.stlouisfed.org/series/GDPPOT), via FRED and [ALFRED](https://alfred.stlouisfed.org/series?seid=GDPC1); OECD labour force statistics (`DSD_LFS@DF_IALFS_EMP_Q`, `DSD_LFS@DF_IALFS_UNE_M`). Inspired by Figs. 10.7 to 10.9 in Jones (2024).
- **Figs. 10 and 11, inflation.** BLS, [`CPIAUCNS`](https://fred.stlouisfed.org/series/CPIAUCNS), [`CPILFENS`](https://fred.stlouisfed.org/series/CPILFENS); ONS CPIH via the OECD (`DSD_PRICES@DF_PRICES_ALL`); Eurostat, HICP ([`prc_hicp_minr`](https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr/default/table)); IMF CPI dataset. Inspired by Figs. 10.10 and 10.11 in Jones (2024).
- **Tables and finance.** Table 10.1 from BEA/BLS quarterly data; Table 10.2 averages from Reinhart and Rogoff (2009); the hypothetical bank, leverage and bank runs follow Section 10.5 of Jones (2024); the run, spread and loss derivations are the book chapter's own.
- **House prices in Europe and core inflation in percent.** Bank for International Settlements, residential property prices, real; U.S. Bureau of Labor Statistics, Eurostat, and OECD, consumer prices without energy and food.
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton. **Book chapter**, with the data, code and every figure: [Intermediate Macroeconomics: An Interactive Python Approach, Chapter 10](https://quarcs-lab.github.io/macro102-site/notebooks/ch10-the-great-recession-and-the-covid-19-pandemic-a-first-look.html).

## Sources: research cited

- **Causes of the boom.** Bernanke, B. (2005), Sandridge Lecture on a "global saving glut" and the U.S. current account, Federal Reserve Board; Mian, A. and A. Sufi (2009), *Quarterly Journal of Economics* 124(4).
- **Financial crises, runs and rescues.** Reinhart, C. and K. Rogoff (2009), "The Aftermath of Financial Crises", *American Economic Review* 99(2); Diamond, D. and P. Dybvig (1983), *Journal of Political Economy* 91(3); Bagehot, W. (1873), *Lombard Street*; Gorton, G. and A. Metrick (2012), *Journal of Financial Economics* 104(3); Bernanke, B. (2018), *Brookings Papers on Economic Activity*, Fall; Board of Governors of the Federal Reserve System (2023), *Review of the Federal Reserve's Supervision and Regulation of Silicon Valley Bank*.
- **Capital and moral hazard.** Admati, A. and M. Hellwig (2013), *The Bankers' New Clothes*, Princeton University Press; Miles, D., J. Yang and G. Marcheggiano (2013), *Economic Journal* 123(567); Kelly, B., H. Lustig and S. Van Nieuwerburgh (2016), *American Economic Review* 106(6); Veronesi, P. and L. Zingales (2010), *Journal of Financial Economics* 97(3).
- **Jobs in 2020.** Giupponi, G., C. Landais and A. Lapeyre (2022), *Journal of Economic Perspectives* 36(2); Giupponi, G. and C. Landais (2023), *Review of Economic Studies* 90(4); Cahuc, P., F. Kramarz and S. Nevoux (2018), IZA Discussion Paper; Ganong, P., P. Noel and J. Vavra (2020), *Journal of Public Economics* 191.
- **Lives and lockdowns.** Hall, R., C. Jones and P. Klenow (2020), "Trading Off Consumption and COVID-19 Deaths", Federal Reserve Bank of Minneapolis *Quarterly Review* 42(1); Goolsbee, A. and C. Syverson (2021), *Journal of Public Economics* 193.

## Three questions that the book answers

1. Stock prices in Japan reached a record in 1989 and came back to it only in 2024. How much did they have to rise? (Practice problem 1)
2. A strict lockdown is short and deep, and mild rules are long. Which one costs more output? (Practice problem 8)
3. How large a run could Silicon Valley Bank survive in March 2023? (Practice problem 9)

[Read and run Chapter 10 online](https://quarcs-lab.github.io/macro102-site/notebooks/ch10-the-great-recession-and-the-covid-19-pandemic-a-first-look.html). Each problem has a hint and a solution.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions.
