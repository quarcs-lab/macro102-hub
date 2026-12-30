# Lecture slides: 12. Monetary Policy and the Phillips Curve

The deck: https://quarcs-lab.github.io/macro102-site/slides/ch12/

## In June 1981, the interest rate of the Federal Reserve reached 19.1%

[19.1%]
[The federal funds rate, June 1981]

[Banks pay this rate to borrow from each other for one night. The Federal Reserve (the Fed), the central bank of the United States, pushed it up on purpose, and a deep recession followed. Why would a central bank do that?]

Ask the room: who has a loan or a credit card? What would you do if its interest rate went to 19 percent? Collect two or three answers. Then ask why a central bank would want this, and leave the explanations on the board. The class comes back to them before the end.

The number is the peak of the effective federal funds rate in Fig. 2 of the book chapter: 19.10 percent in June 1981. In 2009–2015 the same rate sat between 0.07 and 0.24 percent, and in September 2026 it was 3.75 percent.

The puzzle: the main tool of the Federal Reserve (the Fed) is a very short-term nominal rate, used only between banks. Yet a change in it moves stock prices, mortgage rates, investment plans and, in the end, GDP and inflation.

Do not answer yet. Act III explains why the rate had to go so high.

## Today: three questions

- **How does one overnight rate become the price of a loan?** The rate of the central bank, inflation, and loans of many years.
- **How does this price move output and inflation?** The IS and MP curves, the Phillips curve, and two kinds of shocks.
- **What does it take to bring inflation down?** The United States around 1980, the mistakes of the 1970s, and the pandemic.

These are the three acts of the deck and the three branches of the mind map on the title slide.

Do not give the results yet. Students find most of them in the notebook: what a rate of 12.6 percent means in two countries, what happens when a central bank waits, and what lower inflation costs.

This chapter completes the short-run model: Chapter 9 gave the Phillips curve in a simple form, Chapter 11 the IS curve. Chapter 13 adds a policy rule and expectations (the AS/AD framework).

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch12/ch12-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/ch12-monetary-policy-and-the-phillips-curve.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch12/ch12-class-notebook.ipynb", "sections": {"mp": ["The MP curve", "the-mp-curve-a-nominal-rate-that-moves-the-real-rate"], "ismp": ["The IS/MP diagram", "the-ismp-diagram"], "phillips": ["The Phillips curve", "the-phillips-curve"], "model": ["The full short-run model", "the-full-short-run-model-is-mp-and-the-phillips-curve-together"], "rule": ["An interest-rate rule", "looking-ahead-an-interest-rate-rule-the-taylor-rule"], "money": ["Money demand and money supply", "microfoundations-money-demand-money-supply-and-the-policy-rate"], "chain": ["The structure of the short-run model", "fig.-1-the-structure-of-the-short-run-model"], "fedfunds": ["The federal funds rate", "fig.-2-the-federal-funds-rate"], "raise": ["Raising the interest rate", "fig.-4-raising-the-interest-rate-in-the-ismp-diagram"], "bust": ["After a housing bubble", "fig.-5-stabilizing-the-economy-after-a-housing-bubble"], "yield": ["The yield curve", "fig.-6-the-yield-curve-for-u.s.-treasuries"], "curve": ["The figure of the Phillips curve", "fig.-7-the-phillips-curve"], "oil": ["An oil price increase", "fig.-8-an-oil-price-increase"], "history": ["Inflation in the United States", "fig.-9-inflation-in-the-united-states"], "tight": ["Tightening monetary policy", "fig.-10-tightening-monetary-policy"], "years": ["The disinflation over time", "fig.-12-the-disinflation-over-time"], "slowdown": ["A slowdown taken for a recession", "fig.-13-mistaking-a-slowdown-in-potential-for-a-recession"], "covid": ["Inflation in the pandemic", "fig.-15-consumer-price-index-inflation-in-the-united-states"], "income": ["Income and consumption", "fig.-17-income-and-consumption"], "mistake": ["The Great Inflation", "worked-exercise-the-great-inflation"], "end": ["Concluding remarks", "concluding-remarks"]}};

# The lever of the central bank

[Act I]

## The federal funds rate

[How much has the rate of the Federal Reserve moved since 1960, and what does it do in a recession?]

Ask for a range: the lowest and highest values students expect. Many will remember the near-zero rates after 2008 and the hikes of 2022; few will guess how high the rate went around 1980.

Ask also: when a recession starts, does the Fed raise or lower its rate?

## The rate of the Fed has swung from 19% to zero, and it falls in recessions

[Data: Federal Reserve Board, effective federal funds rate ([`FEDFUNDS`](https://fred.stlouisfed.org/series/FEDFUNDS)), via FRED; BIS central bank policy rates ([`WS_CBPOL`](https://data.bis.org/topics/CBPOL)); NBER recessions ([`USREC`](https://fred.stlouisfed.org/series/USREC)). Chart inspired by Fig. 12.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

The Fed is the Federal Reserve, the central bank of the United States. Ask before you point: when a recession begins (gray), does the rate go up or down?

How to read it: the monthly effective federal funds rate in percent since 1960, with the NBER recessions shaded. The menu picks a period; the buttons above the chart list a group of countries in the legend, and a click on a name adds that central bank's policy rate (BIS data).

Do live:

1. "1960–2026, all the data": the peak of 19.1 percent in June 1981; near zero in 2009–2015 and again in 2020–2021.
2. Choose "The Volcker years, 1977–1987": 17.6 percent in April 1980, 18.9 percent in December 1980, above 19 percent in 1981.
3. If there is time, choose "Covid-19 and after, 2019–2026", press G7, and add the euro area, the United Kingdom and Japan. Before the pandemic the ECB was at zero and the Bank of Japan at −0.1 percent. The Bank of England moved first (December 2021), then the Fed (March 2022), then the ECB (July 2022); the Bank of Japan waited until March 2024.

Data caveats: the euro-area series switches in September 2024 from the main refinancing rate to the deposit rate; eight euro countries stop in 1998 (Greece in 2000) because the ECB took over; in hyperinflations some policy rates reached hundreds of percent (Brazil around 1990), and the title warns when a line leaves the chart.

## The overnight rate is the one lever of the central bank

- Banks lend to each other for one night. The Federal Reserve (the Fed) sets the rate of these loans.
- It makes a standing offer: banks can borrow from it, or lend to it, at this rate.
- So no bank pays more, and no bank accepts less.

[A family borrows for 20 years, not for one night. How does the lever reach it?]

All numbers come from Fig. 2 of the book chapter. The latest value in the data is 3.75 percent (September 2026). In and after nearly every recession, the rate falls: the Fed leans against the slump. It rose fast in 2022 and 2023, and it was cut from September 2024 on.

How the Fed makes the rate stick: it stands ready to lend to banks, or to pay them, at its chosen rate. No bank will pay a higher rate to borrow overnight, since it could borrow from the Fed. And no bank can keep lending below the rate, since others would borrow from it cheaply and park the money at the Fed for a riskless profit, an arbitrage.

For home: the next slides show the same idea in the money market, with supply and demand. In class, go on with the real interest rate.

## The interest rate is the price of holding money

$$M^d = m_0 - i \qquad M^s = \bar{M}^s$$

$$i^* = m_0 - \bar{M}^s$$

- Cash pays nothing, and a savings account pays $i$. So $i$ is the **opportunity cost** of holding money. Money demand slopes down.
- The central bank chooses the supply: a vertical line.
- At the start: $m_0 = 10$, $\bar{M}^s = 5$, so $i^* = 5\%$.

[In the short run prices are sticky, so the interest rate clears the money market.]

The money demand line is illustrative (straight, in made-up units); the book chapter's Microfoundations section has the derivation. Higher prices or output shift m0 to the right; new ways of paying (cards, phones) shift it to the left.

Above i*, people want to hold less money than there is: they buy bonds or move money to savings accounts, and the rate falls. Below i*, they want more money than there is, and the rate rises.

Contrast with Chapter 8: in the quantity theory, the price level adjusts to make money demand equal supply. Here inflation is sticky over a short horizon, so the interest rate does the adjusting (and with it the velocity of money).

## Experiment: the central bank cuts the money supply

[Money demand is $M^d = 10 - i$ and the supply is 5, so $i^* = 5\%$. The central bank cuts the supply to 4. What happens to the interest rate, and by how much?]

Collect guesses. Students who think of money as "cheaper when there is less of it" may say the rate falls. Ask: if there is less money and people still want the same amount at 5 percent, who has to offer a better deal?

## Less money means a higher interest rate

[Model figure: money demand $M^d = 10 - i$, money supply cut from 5 to $M^{s\prime}$ (illustrative units). Adapted from Fig. 12.19 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the quantity of money across, the nominal interest rate up. Money demand slopes down; the supply is vertical. The old supply stays behind as a dashed line. The title gives the old and the new rate.

Do live:

1. At a new supply of 4: the rate rises from 5 to 6 percent.
2. Move the slider to 3.5: the rate rises to 6.5 percent.
3. Move it to the right of 5 ("loose" money): the rate falls below 5 percent.

The story behind the arrow: at the old 5 percent, people want 5 units but only 4 exist. Households ask their banks for cash; banks raise the rates they offer on savings until people are content to hold just 4 units.

## Tight money is a higher rate, carried out by selling bonds

- One unit less of money raises $i^*$ by one point: [5% → 6%].
- The Fed changes the supply by **open-market operations**: it sells bonds to take money in, buys bonds to put money out.
- The price of a bond and its interest rate move in opposite directions.

$$P_B = \frac{100}{1+i}$$

| Price of a \$100 bond | Interest rate |
|-----------------|:------:|
| \$95 | 5.26% |
| \$96 | 4.17% |
| \$98 | 2.04% |
| \$99 | 1.01% |

[When the Fed sells bonds, their price falls and the interest rate rises: tight money.]

Numbers: the book chapter's money-market check (supply 5 gives 5 percent, supply 4 gives 6 percent) and its bond-price key numbers. A bond that pays 100 dollars in one year and costs P_B today earns 100 − P_B on P_B, so i = (100 − P_B)/P_B; at 96 dollars that is 4/96 = 4.17 percent.

Why selling bonds lowers their price: the Fed adds to the supply of bonds that the public must absorb, and buyers take more only at a lower price, which is a higher yield.

Ask: the Fed buys bonds. What happens to their price, the money supply and the interest rate? (Price up, money up, rate down.)

## Targeting the interest rate

[Money demand rises from $10 - i$ to $11 - i$: people want more money at every rate. The central bank wants to keep the rate at exactly 5%. What must it do with the money supply?]

A good answer: supply one more unit, 6 instead of 5. Ask what would happen if the bank did nothing: the rate would rise to 6 percent, although nothing real changed in the economy.

## Pegging the rate makes the supply follow demand

[Model figure: money demand $M^d = m_0 - i$ with the interest rate pegged at 5% (illustrative units). Adapted from Fig. 12.20 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the same axes as before. The central bank now supplies whatever money is demanded at its target, so the supply curve is horizontal at 5 percent. The slider shifts money demand (m0 is demand at a zero rate).

Do live:

1. At m0 = 11 (the baseline after the shift): the money supplied is 6 units and the rate stays at 5 percent.
2. Move the slider from 8 to 12: the quantity of money changes one for one, the rate never moves.

Compare with the previous figure, where the supply was fixed: there, the same rise in demand would have lifted the rate to 6 percent. The interactive version in the book chapter has a toggle for the two policies.

## Central banks set a rate, not a quantity of money

- With the rate pegged, demand up by 1 unit is met by 1 more unit: [6 instead of 5], and $i$ stays at 5%.
- With the supply fixed, the same shift would raise $i$ to 6%: with sticky inflation, a higher real rate and lower output, for no real reason.
- Money demand shifts all the time: prices, output, new ways to pay.
- **IS/LM**: hold the supply fixed and the rate rises with output (an upward "LM" curve). Pegging the rate flattens it into our MP line.

[Targeting the rate shields output from noise in money demand. That is why the MP curve is a flat line.]

Numbers: the book chapter's money-market check: demand 11 − i with the supply fixed gives 6 percent; with the rate held at 5 percent the supply needed is 6.

The IS/LM model is the older textbook version of the short-run model; it assumes a fixed money supply. Because real central banks adjust the supply to hit a rate, the two approaches give the same answers once the LM curve is replaced by the MP curve.

Ask: why did some central banks target the money supply in the past? (Money growth and inflation go together in the long run, Chapter 8. The Fed under Volcker described its policy as targeting money growth, which meant very high interest rates.)

## Because inflation is sticky, setting $i$ means setting $R$

$$R_t = i_t - \pi_t$$

- $i$ is the **nominal** rate, in money. $\pi$ is inflation. $R$ is the **real** rate, in goods.
- **Inflation is sticky:** many prices and wages change only now and then. For about six months, inflation does not react to policy.
- So one point more on $i$ is one point more on $R$.

[The central bank picks $i$, and with it $R$. This choice is the **MP curve**.]

An example for the board: i = 7 percent and π = 2 percent give R = 5 percent. MP stands for monetary policy. A family that borrows wants to know how many goods it must give back, not how much money.

The Fisher equation (Chapter 8) says a nominal rate pays for the real return plus the loss of purchasing power. Subtract inflation from both sides and compare the moments just before and after a policy move: if inflation does not move, the real rate moves one for one with the nominal rate. The book chapter's Check 1 confirms: i from 7 to 8 with inflation stuck at 2 raises R by 1.0 point; if inflation also rises to 3, R does not move.

If inflation were not sticky (the classical dichotomy holding even in the short run), a higher nominal rate could simply come with lower inflation and the real rate, and output, would be untouched. Stickiness is what gives monetary policy real effects.

Ex ante and ex post: a borrower decides with expected inflation, i − π^e; the realized rate is i − π. Inflation above what was expected lowers the real rate paid: with i = 7, expected inflation 2 and actual 4, the ex ante rate is 5 percent and the ex post rate 3. The model ignores the difference.

To hit a real rate R^T, the central bank sets i = R^T + π. With inflation of 10 percent, as in 1979, a real rate of 5 percent needs a nominal rate of 15 percent.

## The same interest rate in two countries

[Notebook question 1 · 4 minutes]

[In 2022, the central banks of Brazil and Türkiye had the same interest rate on average: 12.6 percent.]

1. **Predict.** After inflation, where was it expensive to borrow: in both countries, in one of them, or in neither?
2. **Test.** Run the two cells. Subtract inflation from the interest rate, for each country.
3. **Explain.** Who gains when inflation is far above the interest rate: the person who borrows, or the one who lends?

[**Finished early?** Write 2025 in the place of 2022, in both cells. Where is it expensive to borrow now?]

The graphs do not show the difference, so students must calculate it. Collect the two numbers on the board, with their sign.

The next slides give the answer. Collect predictions first.

## In 2022, 12.6% was expensive in Brazil and almost a gift in Türkiye

| In 2022 | Interest rate | Inflation | After inflation |
|:----------------|:------:|:------:|:------:|
| Brazil | 12.6% | 9.3% | [+3.3%] |
| Türkiye | 12.6% | 72.3% | [−59.7%] |

- In Türkiye, a firm could borrow, buy goods, and sell them one year later at a much higher price.
- The person who borrows gains. The one who lends loses.

[The nominal rate alone says nothing. Look at $R = i - \pi$.]

Start with the predictions of the room. Many students say "in both", because 12.6 percent is a high rate.

The rates are the averages of the monthly policy rates: 12.62 percent in both countries (BIS). Inflation: 9.28 percent in Brazil and 72.31 percent in Türkiye (World Bank). The book uses these numbers in Fig. 9.

A detail for the strong student: with very high inflation, the simple difference is far from the exact real rate, which divides: 1.1262/1.7231 − 1 = −34.6 percent in Türkiye. In Brazil the two are close, 3.3 and 3.1 percent.

The fast student with 2025: 14.56 − 5.02 = +9.5 percent in Brazil, and 42.83 − 34.88 = +8.0 percent in Türkiye. Now it is expensive in both.

## A high interest rate is not the same as tight money

[Interest rates are very high, so monetary policy must be very tight.]

[Money is tight when the **real** rate is high. Türkiye raised its rate from 8.5% in May 2023 to [50%] in March 2024. Inflation was still higher in 2024: 58.5%. Only in 2025 was the real rate above zero again.]

The words: money is "tight" when borrowing is expensive, and "loose" when it is cheap.

The numbers: the policy rate of Türkiye was 8.5 percent until May 2023, 15 percent in June 2023, and 50 percent from March to November 2024 (BIS). The averages of the years: 48.96 percent in 2024 with inflation of 58.51 percent, and 42.83 percent in 2025 with inflation of 34.88 percent.

Inflation as the average of the year was 72 percent in 2022, 54 in 2023, 59 in 2024, and 35 in 2025. 

Do not say that inflation fell only after the rate went up. The book chapter has the inflation of each month against the month one year before: 85.5 percent in October 2022, and 38.2 in June 2023, when the rate was still low. Then it rose again, to 75.4 percent in May 2024, and fell to 30.9 in December 2025. This second fall came after the high rate. Practice problem 4 tells the story from 2021 on.

The opposite mistake also happens. A nominal rate near zero can be tight money when prices fall. Ask: with inflation at −1 percent and a nominal rate of 0, what is the real rate? (+1 percent.)

Act III has the case of the United States.

## A long rate is roughly the average of the short rates that people expect

$$i^{(n)} \approx \frac{i_1 + i^e_2 + \dots + i^e_n}{n}$$

- You can lend for five years, or five times for one year.
- If one plan paid more, everybody would choose it. So both pay about the same.
- An example: expected rates of 2, 3, 4, 5, and 6% give a rate for five years of about [4%].

[So a loan of many years depends on what people expect the central bank to do.]

The letters: i with (n) is the yearly rate of a loan of n years, i₁ is the rate for this year, and the e means expected. The exact form multiplies: (1 + i⁽ⁿ⁾)ⁿ = (1 + i₁)(1 + i₂ᵉ)…(1 + iₙᵉ).

Take logs of both sides: the log of a power is the exponent times the log, the log of a product is the sum of the logs, and ln(1 + x) ≈ x for small rates. Divide by n. This is the term structure of interest rates (expectations version).

The book chapter's Check 2 computes the exact five-year rate that matches five one-year bonds in a row: 3.990 percent, against a simple average of 4.000 percent.

This is how an overnight rate reaches the rates firms and homebuyers pay: by changing what markets expect the overnight rate to be over the next years. In practice long rates also include a risk premium, which shows up in the figure of other countries, a slide for home.

## Ten years, or three months

[Notebook question 2 · 3 minutes]

[From January 2022 to April 2023, the central bank of the United States raised its rate from 0.1 to 4.8 percent. The rate that the government pays for three months followed.]

1. **Predict.** By how much did its rate for a loan of ten years rise: about 5 points, about 2, or 0?
2. **Test.** Run the cell. Compare the two lines at 3 months, and at 10 years.
3. **Explain.** What did lenders expect for the interest rates of the years after 2023?

[**Finished early?** Add **"2026-10"** to the list of dates. What is different now?]

These are loans to the government of the United States, on the first trading day of the month. Hint for a quiet room: a lender can give one loan of ten years, or ten loans of one year.

The next slides give the answer. Collect predictions first.

## The ten-year rate rose by only 1.8 points, because lenders expected cuts

| Loan of | January 2022 | April 2023 | Change |
|:----------------|:------:|:------:|:------:|
| 3 months | 0.1% | 4.9% | +4.8 points |
| 10 years | 1.6% | 3.4% | [+1.8] points |

- Lenders expected lower short rates after 2023, so the average rose less.
- The line of all rates is the **yield curve**. In 2023 it was **inverted**: short loans paid more than long loans.

[The yield curve shows what lenders expect.]

Start with the predictions of the room. Then use the formula: if the rate of ten years is below the rate of three months, the average of the expected short rates must be below the short rate of today.

The fast student with October 2026: the curve slopes up again, from 4.1 percent for one month to 5.2 percent for ten years. Lenders expect rates to stay or to rise, or they ask for more because of the risk.

Numbers: the days are January 3, 2022 and April 3, 2023 (U.S. Treasury): 0.08 and 4.90 percent for three months, 1.63 and 3.43 percent for ten years. The first month with an inverted curve was November 2022, and the difference was largest in June 2023, −1.89 points. In September 2026 it was +1.05 points (OECD).

Markets were betting that the Fed would win against inflation and then cut. A long rate also contains some extra pay for risk, so it is not a pure forecast.

Ask: why should anyone hold a 10-year bond paying less than a 3-month bill? (Because they expect to roll the bill over at lower rates later, and they lock in today's long rate.)

## Month by month, short rates overtook long rates

[Data: U.S. Department of the Treasury, [Daily Treasury Par Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve), first trading day of each month. Chart inspired by Fig. 12.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the same curve as in question 2, for all months.

How to read it: the yield of U.S. Treasury securities (percent) against maturity, from 1 month to 30 years. As in the textbook, maturities are equally spaced on the axis, not drawn to scale. Press play, or drag the slider through the months of 2022, 2023 and 2026.

Do live:

1. January 2022: short yields near zero (0.05 percent at 1 month), rising with maturity to 1.63 percent at 10 years: the usual shape.
2. Play through 2022: the left end climbs above 4 percent faster than the right end.
3. Stop in April 2023: 4.70 percent at 1 month, 3.43 at 10 years. Inverted.
4. Jump to 2026: upward-sloping again, at a higher level than in 2022 (on October 15, 2026: 4.17 percent at 1 month, 5.10 at 10 years).

Data caveat: the file has no curves for 2024 and 2025, so the animation jumps from December 2023 to January 2026.

## The slope of the yield curve around the world

[Here is the term spread, the 10-year yield minus a 3-month rate, for 47 economies since 2000. Before which U.S. recessions did it turn negative?]

Students may have heard that an inverted yield curve "predicts recessions". Ask them to name the recessions since 2000 (2001, 2007–09, 2020) and to watch where the U.S. line crosses zero.

## Inverted curves came before the last three U.S. recessions

[Data: OECD, Financial market statistics (`DSD_STES@DF_FINMARK`), 3-month interbank rate (`IR3TIB`) and long-term government bond yield (`IRLT`), on the [OECD Data Explorer](https://data-explorer.oecd.org/). Chart inspired by Fig. 12.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the term spread in percentage points, monthly since 2000; below zero the yield curve is inverted. The buttons above the chart list a group of countries in the legend; click a name to add it.

Do live:

1. The United States: below zero in 2000, in 2006–2007 and in 2019, each time before a recession; and again from November 2022 to April 2025, this time with no recession so far.
2. Add the United Kingdom, Germany and Canada: their curves inverted too, for about two years from late 2022, as central banks everywhere raised short rates fast.
3. Add Japan: its curve never inverted. The Bank of Japan kept its short rate near zero.
4. Add Greece: +28 points in February 2012, when investors feared default on its 10-year bonds. Russia: −18 points in January 2009, when short rates soared in a banking and currency crisis.

Data caveat: the U.S. 3-month rate here is an interbank rate; it differs from the Treasury bill rate of the yield curve by 0.18 points on average.

## A spread mixes expected policy with risk

- An inversion says markets expect short rates to fall, often because they expect a slump that will make the central bank cut.
- That forecast was right in 2000, 2006–07 and 2019. In 2022–25 it was not, at least so far.
- A long yield also carries a risk premium: the +28 points of Greece in 2012 were fear of default, not a forecast of Greek monetary policy.

[Read the yield curve as expectations plus risk, not as a recession alarm.]

The predictive record of the term spread is a well-known empirical result: Estrella and Hardouvelis (1991, Journal of Finance) and Estrella and Mishkin (1998, Review of Economics and Statistics) find that the spread forecasts U.S. recessions a year or more ahead better than most indicators. The 2022–25 inversion without a recession is a warning against reading it mechanically: the inversion may have reflected an expected fall in inflation, and with it in nominal rates, rather than a slump.

The book chapter's U.S. dates: below zero before the recessions of 2001, 2007–09 and 2020; again from November 2022 to April 2025.

Bridge to Act II: the overnight rate now reaches the real rate and longer rates. Next, how the real rate moves output and inflation.

# IS, MP and the Phillips curve

[Act II]

## The IS/MP diagram: the central bank picks the height, the IS curve picks the output

$$\widetilde{Y}\!_t = \bar{a} - \bar{b}\,(R_t - \bar{r})$$

- $\widetilde{Y}$: output above or below potential, in percent.
- $\bar{r} = 5\%$: what a new machine earns. When a loan costs more, firms wait.
- $\bar{b} = 2$: one point more on $R$ takes away 2% of output.
- $\bar{a}$: a shock to demand. Normally it is zero.

[IS slopes down, and MP is flat at the chosen $R$. The economy is where they cross.]

The IS curve comes from Chapter 11. When borrowing costs more than new capital earns, firms and families postpone investment. Potential output is the normal level of output, the word of Chapter 9. Draw the two lines on the board: output across, the real rate up.

The start of every diagram: ā = 0, b̄ = 2, r̄ = 5 percent. With R = 5 percent, output is at potential.

Do not say yet what a central bank must do after a shock. Questions 3 and 4 of the notebook ask for it.

## Inflation rises, and the central bank waits

[Notebook question 3 · 3 minutes]

[Islandia is our imaginary country. Its central bank has an interest rate of 7 percent. Inflation is 2 percent, and output is at potential. Now inflation rises to 4 percent, and the central bank does nothing.]

1. **Predict.** What happens to output: a slump, a boom, or nothing?
2. **Test.** Move the slider **pi** from 2 to 4.
3. **Explain.** The central bank did not touch its rate. What became cheaper, and for whom?

[**Finished early?** Move **i** until output is back at potential. By how many points did the rate have to rise?]

Introduce Islandia: the imaginary island of the book, with its own central bank. The line above the graph suggests another experiment, with the slider a. It is question 4, so ask students to leave a at zero for now.

The next slides give the answer. Collect predictions first.

## If the central bank waits, loans become cheaper and output booms

- The real rate falls: $R = 7\% - 4\% = 3\%$. This is below $\bar{r} = 5\%$.
- Firms and families borrow more: $\widetilde{Y} = -2 \times (3 - 5) = +4\%$.
- To bring output back to potential, $i$ must rise from 7% to 9%.

[Inflation rose by 2 points, so the rate must rise by 2 points too. Doing nothing is not neutral: it is looser policy.]

Start with the predictions of the room. Many students say "nothing", because the central bank did nothing. Others say "a slump", because higher prices sound bad.

The MP line moved down although nobody at the central bank moved it. The boom then pushes inflation up further, which the Phillips curve explains in a few minutes. This is how a small rise of inflation can become a large one. Practice problem 4 follows this spiral with the numbers of Türkiye.

The rule that the nominal rate must rise at least as much as inflation is called the Taylor principle. A slide for home, on policy rules, comes back to it.

## A higher real rate moves the economy along the IS curve into a recession

[Model figure: $\widetilde{Y} = \bar{a} - \bar{b}(R - \bar{r})$ with $\bar{a} = 0$, $\bar{b} = 2$, $\bar{r} = 5\%$; MP line raised to $R'$. Adapted from Fig. 12.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: short-run output Ỹ across (percent), the real interest rate R up. The downward line is the IS curve; the horizontal line is the MP curve. A is the starting point at R = r̄ = 5 percent; the old MP line stays behind as a dashed gray line, and B is the new point.

Do live:

0. Before you touch the slider, ask: which curve moves when the central bank raises its rate? Many students say "the IS curve".
1. At R′ = 6: B at Ỹ = −2 percent. Only the MP line moved.
2. Move the slider to 7: Ỹ = −4 percent.
3. Back to 5: the economy returns to A.

This is the opposite direction of question 3: there the real rate fell, and here it rises.

## Each point on the real rate costs $\bar{b}$ points of output

- $R$ from 5% to 6%: output falls from potential to [−2%].
- A change in $R$ moves the economy **along** the IS curve. A shock to demand **shifts** the IS curve.
- Where spending reacts more to the rate, the same step hurts more. With $\bar{b} = 2.5$, output falls to −2.5%.

[A central bank can cause a recession on purpose. It only has to hold the real rate above $\bar{r}$.]

Numbers: the book chapter's model checks (R = 6 gives Ỹ = −2.0 percent; the slope of the IS curve is −2.0) and the Fig. 4 "What to notice".

Why would it want to? To bring inflation down, as in 1979–1982 (Act III), or to cool a boom.

## Demand falls, and the central bank answers

[Notebook question 4 · 3 minutes]

[House prices in Islandia fall, and families spend less. At the old interest rate, output is 4 percent below potential.]

1. **Predict.** Which cut of the interest rate brings output back: 1, 2, or 4 points?
2. **Test.** Move the slider **a** from 0 to −4. Then move **i** down until output is at potential.
3. **Explain.** Why is the cut not as large as the slump? What must a central bank know to do this in real life?

[**Finished early?** Firms react less to interest rates: move **b** to 1. How large is the cut now?]

Give the unit: a is a fall of demand in percent of potential output. The mind map of the title slide shows a smaller fall of demand, so its cut is not the answer here. After students move a, the text above the graph names the new rate, so the predictions must be on paper before.

The next slides give the answer. Collect predictions first.

## A cut of 2 points brings back a loss of 4 percent

$$\widetilde{Y}\!_t = 0 \quad\Longleftrightarrow\quad R_t = \bar{r} + \frac{\bar{a}}{\bar{b}}$$

- With $\bar{a} = -4$ and $\bar{b} = 2$: $R = 5 - 2 = 3\%$. So $i$ falls from 7% to [5%].
- Each point of the cut brings back $\bar{b} = 2$ percent of output.
- With $\bar{b} = 1$, the cut must be 4 points.

[Where spending reacts little to interest rates, the central bank has to move them more.]

Start with the predictions of the room. The most common one is 4 points, because demand fell by 4 percent.

The equation is the IS curve solved for the rate that gives output at potential (equation 3 of the book chapter). In terms of the nominal rate: i = r̄ + ā/b̄ + π.

More values from the book chapter: ā = −2 gives R = 4.00 percent, ā = −1 gives 4.50, and ā = +1.5, a boom, gives 5.75.

The second part of the question, what a central bank must know: the size of the shock, the reaction b̄, and r̄. The next slide of the class version says why this is hard.

## Cutting the real rate can offset a fall in demand

[Model figure: the IS curve shifts left by the demand shock $\bar{a}'$; the MP line is cut to $R' = \bar{r} + \bar{a}'/\bar{b}$. Adapted from Fig. 12.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the graph of question 4 in two steps, with a shock of 2 percent.

How to read it: two panels with the same axes as before. Panel (a): the bust shifts the IS curve left; at the unchanged rate the economy moves from A to B. Panel (b): the central bank cuts the rate to R′; the economy moves down the new IS curve to C, back at potential. The slider sets the size of the shock.

Do live:

1. At ā′ = −2: B at −2 percent; R′ = 4 percent brings C back to 0.
2. Move to −3: the cut must go to 3.5 percent.
3. Move to −1: a cut to 4.5 percent is enough.

## In the model, policy can undo any demand shock; in practice it is late

- In the model, the cut repairs all of the damage at once.
- In practice, nobody sees the size of a shock on the day it hits.
- A new rate needs about [6 to 18 months] to change spending.
- Near zero, there is little left to cut (Chapter 14).

[The equation is easy to write, and hard to use in real time.]

Milton Friedman spoke of "long and variable lags". The lags come from the book chapter. Practice problem 10 asks how large the cut should be when nobody knows b̄ for sure.

In 2008 the housing bust turned out to be much more than an ordinary demand shock: a financial crisis that pushed the policy rate to zero (Chapter 14).

Ask: the Fed waits and cuts only to 4.5 percent after a bust of −2. Where does output end up? (On the new IS curve: −2 − 2 × (4.5 − 5) = −1 percent.)

## The Phillips curve: output moves the change in inflation

$$\pi_t = \pi_{t-1} + \bar{\nu}\,\widetilde{Y}\!_t + \bar{o}$$

- $\pi_{t-1}$: firms start from the inflation of last year. This is what they expect.
- $\bar{\nu}\,\widetilde{Y}$: with many customers, they add more. With few, they add less. We use $\bar{\nu} = 0.5$.
- $\bar{o}$: a price shock, such as oil, or a large rise of wages. It lasts one year.

[In changes: $\Delta\pi_t = \bar{\nu}\,\widetilde{Y}\!_t + \bar{o}$. Two forces move inflation: demand and price shocks.]

The symbols: ν̄ (nu) is the slope of the curve, and Δ is the change from last year. Do not say yet what a shock of one year does to later years. Question 5 of the notebook asks for it.

Inflation here is the rise of prices over the coming year, π_t = (P_{t+1} − P_t)/P_t, set by firms during year t when they choose next year's prices. That timing is why a recession this year already lowers this year's inflation.

The slope ν̄ is illustrative: 0.5 in all the figures. Chapter 9 estimated about 1/3 for the United States.

Two names for the two terms: ν̄Ỹ is demand-pull inflation (strong demand pulls prices up); ō is cost-push inflation (higher costs push them up).

## Experiment: a boom

[Inflation has been 2% for years, and $\bar{\nu} = 0.5$. This year output is 2% above potential. What happens to inflation this year? And next year, if output is still 2% above potential?]

Ask for both numbers. A common wrong answer for the second part: "inflation stays at 3 percent". Ask what firms expect next year after a year of 3 percent inflation.

## Above potential, inflation rises; below it, inflation falls

[Model figure: $\Delta\pi = \bar{\nu}\widetilde{Y} + \bar{o}$ with $\bar{\nu} = 0.5$, $\bar{o} = 0$. Adapted from Fig. 12.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Ask before you move the slider: output is 2 percent above potential. By how much does inflation change this year?

How to read it: short-run output Ỹ across, the change in inflation Δπ up. The line rises through the origin; the dot is the economy at the output on the slider. The title does the arithmetic.

Do live:

1. Ỹ = 0 (point A): Δπ = 0, inflation steady.
2. Ỹ = +2: Δπ = +1 point.
3. Ỹ = −2: Δπ = −1 point. This is the textbook's recession figure (12.11), which the book chapter draws separately.
4. Ỹ = −4: Δπ = −2 points.

The book chapter's version also has a slider for the slope: with ν̄ = 1, the textbook's example of firms raising prices by 8 instead of 10 percent in a recession of 2 percent.

## A boom raises inflation every year it lasts

- At $\widetilde{Y} = +2\%$: inflation rises by $0.5 \times 2 =$ [1 point], from 2% to 3%.
- Next year firms expect 3%, so a boom that continues takes it to 4%, then 5%…
- To keep output above potential for ever, inflation must rise without limit: there is **no lasting trade-off**.
- History: the 1960s curve linked the *level* of inflation to activity. Friedman and Phelps argued that firms would build higher inflation into their prices; the 1970s proved them right.

[A steeper curve means prices react more to demand; a flat curve means a deep slump is needed to lower inflation.]

Numbers: the live figure and the Fig. 7 "What to notice": output 2 percent above potential raises inflation by 0.5 × 2 = 1 point a year.

The algebra: with Ỹ held at x every year, inflation after t + 1 years is the starting inflation plus ν̄x(t + 1). Inflation is a running total of all past gaps.

Friedman (1968, American Economic Review) and Phelps (1967, Economica) are the classic statements of the natural-rate hypothesis.

Quantity theory or Phillips curve? In Chapter 8, faster growth of real GDP lowers inflation; here a boom raises it. The quantity theory is about the long run, where more output is more supply; here a positive Ỹ is demand above what the economy normally supplies.

## Oil becomes more expensive, once

[Notebook question 5 · 3 minutes]

[Inflation in Islandia is 2 percent. The price of oil jumps, and adds 3 points to inflation in year 1. Then oil stays at its new price. Output is always at potential.]

1. **Predict.** What is inflation in year 10: 2 percent, 5 percent, or more than 10 percent?
2. **Test.** Move the slider **o** from 0 to 3.
3. **Explain.** The shock came only once. Who keeps inflation where it is in the years after?

[**Finished early?** Which **Y_tilde**, for five years, brings inflation back to 2 percent?]

The line above the graph also speaks about inflation of 10 percent and pi_start. That is another experiment. Ask students to move only o. Hint: which inflation do firms expect when they set the prices of year 2?

The next slides give the answer. Collect predictions first.

## Inflation does not return to 2% by itself

[The shock is over, and output is at potential. So inflation goes back to 2%.]

[In the model it stays at [5%], in year 2 and in year 10. Firms saw prices rise by 5% last year. They expect 5% again, and they set their own prices for it. Any rate of inflation can go on for ever, until something moves it.]

Start with the predictions of the room. Two percent is the answer of people who think that inflation has a normal level. More than 10 percent is the answer of people who add the shock every year.

Firms and workers keep inflation where it is: each one only follows the others. With adaptive expectations, they expect the inflation of last year.

The fast student: Y_tilde = −1.2 for five years brings inflation back to 2 percent, because 5 × 0.5 × 1.2 = 3. The country loses 6 percent of the output of one year. The next slide shows this choice.

What can change this: a central bank that reacts to inflation by a rule, and people who trust its target (Chapter 13).

## Demand-pull and cost-push inflation add up

| What happens this year | Demand $\bar{\nu}\widetilde{Y}$ | Price shock $\bar{o}$ | Change of inflation |
|:--------------------------------------|:-------------:|:-------------:|:-----------------:|
| oil shock, output at potential | 0 | +1 | +1 |
| boom of 2% | +1 | 0 | +1 |
| both | +1 | +1 | +2 |
| slump of 2% with the oil shock | −1 | +1 | [0] |

[A price shock leaves a hard choice: a slump now, or higher inflation that stays.]

Read the first and the last row. The names: demand-pull inflation is the part of demand, and cost-push inflation is the part of the price shock. The table uses ν̄ = 0.5 and a shock of 1 point.

The slump that keeps inflation steady after a shock is −ō/ν̄, here −2 percent.

Why it stays up: by the Phillips curve, a one-year shock raises this year's inflation; next year firms expect the higher rate, and with output at potential nothing pulls it back. The book chapter's Check 4: a one-year shock of 1 point at R = r̄ takes inflation from 2 to 3 percent, and it stays at 3. Undoing it later costs a recession of 2 percent-years in total.

This dilemma returns in Act III, with the inflation after the pandemic.

## A price shock shifts the whole curve up

[Model figure: $\Delta\pi = \bar{\nu}\widetilde{Y} + \bar{o}$ with $\bar{\nu} = 0.5$, the curve shifted by the price shock $\bar{o}$. Adapted from Fig. 12.8 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the shock of question 5 in the diagram of the Phillips curve.

How to read it: output across, the change in inflation up. The old curve stays behind dashed; the new curve is shifted up by ō for one period. The economy stays at potential, Ỹ = 0.

Do live:

1. At ō = +1: at potential, inflation rises by 1 point.
2. Move to +2: the curve shifts up 2 points.
3. Move to −1 or −2: a favorable shock (cheaper energy, an inflow of workers) shifts it down.

Ask: where on the new curve is Δπ = 0? (At Ỹ = −2 percent.)

## One more point on the interest rate: the whole chain

[Inflation is 2%, and the central bank raises $i$ from 7% to 8%. Use the three curves of this act. What happens to the real rate $R$, to output $\widetilde{Y}$, and to the change in inflation $\Delta\pi$?]

For home, or as a quick check at the end of the act. Ask for three numbers, or at least three signs. The slope parameters are b̄ = 2 (IS curve) and ν̄ = 0.5 (Phillips curve); give them if students want numbers.

Expected answer: R from 5 to 6 percent, output −2 percent, inflation falling by 1 point a year.

## Each link of the chain turns one number into the next

[Model figure: $R = i - \pi$, $\widetilde{Y} = \bar{a} - \bar{b}(R - \bar{r})$, $\Delta\pi = \bar{\nu}\widetilde{Y}$, with $\pi = 2\%$, $\bar{r} = 5\%$, $\bar{b} = 2$, $\bar{\nu} = 0.5$. Adapted from Fig. 12.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

This figure puts the act together. Ask for the three numbers at i = 8 before you move the slider.

How to read it: four circles, from left to right: the nominal rate the central bank sets, the real rate (MP curve), short-run output (IS curve) and the change in inflation (Phillips curve). The title repeats the chain in numbers. The slider sets the nominal rate; inflation is held at 2 percent and there is no demand shock.

Do live:

1. At i = 7: R = 5 = r̄, output at potential, inflation steady.
2. Move to 8: R = 6, Ỹ = −2 percent, Δπ = −1 point.
3. Move to 5: R = 3, Ỹ = +4 percent, Δπ = +2 points: a boom that speeds up inflation.

The interactive version in the book chapter also has sliders for inflation and the demand shock: raise inflation and the nominal rate by the same amount, and nothing real changes.

## Monetary policy in a nutshell: $\uparrow i \;\Rightarrow\; \uparrow R \;\Rightarrow\; \downarrow \widetilde{Y} \;\Rightarrow\; \downarrow \Delta\pi$

| Curve | What it does | At $i = 8\%$, $\pi = 2\%$ |
|:-------------------|:-----------------------------------------|:-------------------|
| MP curve | the nominal rate sets the real rate | $R = 6\%$ |
| IS curve | a real rate above $\bar{r}$ lowers output | $\widetilde{Y} = -2\%$ |
| Phillips curve | output below potential slows inflation | $\Delta\pi = -1$ point |

[The central bank reaches inflation only indirectly: first the real rate, then output.]

Numbers: the live figure at i = 8 and the book chapter's "model in a nutshell" table, which runs the chain with inflation stuck at 10 percent: i = 15 gives R = 5, Ỹ = 0, Δπ = 0; i = 16 gives R = 6, Ỹ = −2, Δπ = −1; i = 17 gives R = 7, Ỹ = −4, Δπ = −2.

Act III runs this chain for the United States around 1980.

Ask: inflation is stuck at 4 percent and there is no demand shock. What nominal rate keeps output at potential? (9 percent: R must equal r̄ = 5.)

## Which shock moves which curve

| A rise of 1 in … | Effect on $\widetilde{Y}$ | Effect on $\Delta\pi$ | What moves |
|--------------------------------------------------------|:------------------:|:------------------:|----------------------------------------|
| the real rate $R$ (nominal rate, with $\pi$ sticky) | $-\bar{b} = -2$ | −1 | MP line up, along the IS curve |
| the demand shock $\bar{a}$ | +1 | +0.5 | IS curve right |
| the price shock $\bar{o}$ | 0 | +1 | Phillips curve up, one period |
| $\pi$ and $i$ together | 0 | 0 | nothing |

[Policy moves output through $R$; output and price shocks move inflation.]

The table combines the book chapter's "What the model predicts" tables for the MP curve, the IS/MP diagram and the Phillips curve, at the baseline b̄ = 2 and ν̄ = 0.5.

Read the rows as a checklist for any news headline: is it a change in the policy rate, a change in spending at every rate, or a change in costs? Then trace it through the chain.

The last row is the classical dichotomy: if inflation and the nominal rate rise together, the real rate, output and the change in inflation do not move.

## The whole model is one equation for inflation

$$\pi_t = \pi_{t-1} + \bar{\nu}\left[\bar{a} - \bar{b}\,(R_t - \bar{r})\right] + \bar{o}$$

- From the inflation of last year, the policy $R_t$, and the shocks, it gives the inflation of this year: a **difference equation**.
- Within a year the chain runs one way: $R_t \Rightarrow \widetilde{Y}\!_t \Rightarrow \pi_t$.
- When policy returns to $R = \bar{r} + \bar{a}/\bar{b}$, output is at potential, and inflation stays where it is.

[Nothing inside the model pulls inflation back to 2%. Only policy can move it.]

Substitute the IS curve for Ỹ in the Phillips curve in levels. The book chapter's simulate function applies this equation year after year; the book chapter checks it against the closed form for inflation as a running total of past gaps and shocks.

Act III runs this equation for the Volcker disinflation and for the 1970s.

# Disinflation and the Great Inflation

[Act III]

## Was money expensive in 1980?

[Notebook question 6 · 3 minutes]

[The government of the United States paid 7.2 percent for a loan of three months in 1978, and 11.4 percent in 1980.]

1. **Predict.** After inflation, was this loan in 1980 more expensive than in 1978, cheaper, or the same?
2. **Test.** Run the cell. Compare the two lines in 1978, in 1980, and in 1982.
3. **Explain.** In which year does the real rate jump? What did the central bank do differently in that year?

[**Finished early?** Write 2015 and 2025 in the place of the two years. How expensive was this loan in 2022?]

This is the rate of a safe loan of three months, which stays close to the rate of the central bank. The next table has the rate of the central bank itself, so the numbers differ a little.

The next slides give the answer. Collect predictions first.

## Inflation fell only when the real rate jumped in 1981

[Data: BLS CPI ([`CPIAUCSL`](https://fred.stlouisfed.org/series/CPIAUCSL)) and Federal Reserve Board fed funds rate ([`FEDFUNDS`](https://fred.stlouisfed.org/series/FEDFUNDS)), via FRED; World Bank WDI inflation ([`FP.CPI.TOTL.ZG`](https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG)); BIS policy rates; NBER recessions. Chart inspired by Fig. 12.9 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

This is the data of question 6 for all years since 1960, with the rate of the Fed. Turn on the real rate, and point at 1980 and 1981.

How to read it: annual CPI inflation as a filled area, with U.S. recessions shaded. Click the legend to add the policy rate and the real interest rate (the ex post rate, policy rate minus actual inflation). The menu picks one of the 49 countries with a policy rate.

Do live:

1. Inflation: 1.1 to 1.5 percent in the early 1960s, 11.0 percent in 1974, 13.5 percent in 1980, down to 3.2 percent by 1983.
2. Turn on the real rate: −0.06 percent in 1979 and −0.15 in 1980; then 6.00 in 1981, 6.10 in 1982, 5.93 in 1983.
3. 2021–2022: inflation back (8.0 percent in 2022), with a deeply negative real rate.
4. Choose Türkiye: 72 percent inflation in 2022 with a policy rate averaging 12.6 percent.

Data caveats: the October 2025 CPI was never collected (government shutdown), so 2025 averages the other 11 months. The real rate is ex post: investors decide with the inflation they expect, which the chart cannot show.

## In 1980 a loan was cheaper than in 1978. The real rate jumped only in 1981

| Year | Inflation | Rate of the Fed | Real rate |
|:--------|:------:|:------:|:------:|
| 1978 | 7.63% | 7.93% | +0.30% |
| 1980 | [13.50%] | 13.36% | −0.15% |
| 1981 | 10.38% | 16.38% | [+6.00%] |
| 1982 | 6.16% | 12.26% | +6.10% |
| 1983 | [3.16%] | 9.09% | +5.93% |

[Until 1980 the rate only followed inflation. In 1981 the Fed moved far ahead of it. Inflation came down: a **disinflation**.]

Start with the predictions of the room. In the graph of the notebook, the loan of three months went from 7.19 to 11.43 percent, and after inflation from −0.44 to −2.07 percent: cheaper. In 1981 the real rate was +3.65 percent.

The table has the rate of the Federal Reserve, so its numbers are a little higher. Both say the same: the jump came in 1981. Annual averages, Fig. 9 of the book chapter. 1979: inflation 11.25, rate 11.19, real rate −0.06. 1984: 4.37, 10.22, and 5.86.

Paul Volcker became the chair of the Fed in 1979. The fall of inflation is called the Volcker disinflation. Disinflation means that inflation becomes lower. Prices still rise.

The fast student with 2022: the loan paid 2.0 percent, and inflation was 8.0 percent, so −6.0 percent after inflation.

The model's reading: before 1981 the nominal rate rose roughly with inflation, so the real rate stayed near zero and output was not pushed below potential. In 1981 the Fed raised the nominal rate far above inflation; because inflation is sticky, the real rate jumped, and through the IS and Phillips curves inflation came down.

Inflation usually falls after recessions (the shaded bands), as the Phillips curve predicts.

## How to pay less for lower inflation

[Notebook question 7 · 4 minutes]

[Islandia lowers inflation from 10 to 4 percent. Plan A: output is 4 percent below potential for three years. The loss is 12 percent of the output of one year.]

1. **Predict.** What makes this cheaper: a slow plan of six years, or firms that react twice as fast?
2. **Test.** Slow plan: **Y_tilde** −2, **years** 6. Fast firms: **Y_tilde** −2, **years** 3, **nu** 1. Read the loss above the graph.
3. **Explain.** Why does one of the two not help? What could make firms react faster?

[**Finished early?** Fast firms, and only one year: which **Y_tilde**?]

Explain the unit first: 4 percent of the output of one year, three times, is 12 percent. The book calls it 12 percent-years. Check that inflation ends at 4 percent in all plans, because only then the losses can be compared.

The next slides give the answer. Collect predictions first.

## Time does not change the bill: 12 percent of one year, fast or slow

| From 10% to 4% inflation | Output | Years | Lost output |
|:------------------------------|:------:|:------:|:------:|
| Plan A | −4% | 3 | 12% |
| Slow plan | −2% | 6 | [12%] |
| Firms react twice as fast, $\bar{\nu} = 1$ | −2% | 3 | [6%] |

[The bill is the fall of inflation divided by $\bar{\nu}$: $6/0.5 = 12$, or $6/1 = 6$. Only a steeper Phillips curve makes it smaller.]

Start with the predictions of the room. Most students say that the slow plan is cheaper, because it hurts less each year.

The lost output is in percent of the potential output of one year. The book chapter calls the unit percent-years. The time cancels: twice as long, and half as deep.

What makes firms react faster: shorter contracts, prices that change more often, and people who believe the central bank. The last point is not in this model. Chapter 13 adds it.

The fast student: Y_tilde = −6 for one year, with nu = 1. The loss is again 6.

Which plan would students choose? The total is the same, so the answer depends on who loses the job, and for how long.

## A faster disinflation is deeper, not cheaper

[A slow disinflation spreads the pain thin, so it costs less output.]

[In the model the pain is only thinner, and it lasts longer. The sum is the same. To go from 10% to 5%, a country can lose 4% for 2.5 years, or 2% for 5 years. Both are [10%] of the output of one year.]

Numbers: the Fig. 12 "What to notice" (a deeper recession, Ỹ = −4, takes 2.5 years at about the same total cost). The general result: any path of output whose gaps add up to (π^T − π_{−1})/ν̄ does the job, whatever its shape.

Real-world caveats, which the simple model leaves out: if the central bank is credible, expectations may fall faster than last year's inflation and the cost may be lower (Chapter 13). Ball (1994) found smaller sacrifice ratios in faster disinflations across OECD countries, a contested finding discussed in the Chapter 9 deck.

Ask: which costs more in human terms, two years at −5 percent or five years at −2 percent? (Same output in total; the answer depends on who loses jobs and for how long.)

## How high must the rate go? To 17 percent, in four steps

| Step | Reason |
|:--------------------------------------------------------------|:----------------------------------------------|
| $4 = 10 + 0.5 \times \widetilde{Y} \times 3$ | the Phillips curve, for three equal years |
| $\widetilde{Y} = -\dfrac{10 - 4}{0.5 \times 3} = -4$ | solved for output |
| $R = \bar{r} - \dfrac{\widetilde{Y}}{\bar{b}} = 5 + \dfrac{4}{2} = 7$ | the IS curve, solved for the real rate |
| $i = R + \pi = 7 + 10 = 17$ | the MP curve: inflation is still 10% |

[Three curves, one number. When inflation falls, the same real rate needs a lower $i$.]

This is plan A of question 7: from 10 to 4 percent in three years. Go backward through the three curves: from the inflation that we want, to the output that brings it, to the real rate, and to the rate that the central bank can set.

Write only the left side on the board, and let students give the reasons.

With letters, the first three lines are equation (8) of the book chapter: R = r̄ + (π₋₁ − πᵀ)/(ν̄ b̄ T) = 5 + 6/(0.5 × 2 × 3) = 7.

The number 17 is close to the average of 1981, 16.4 percent. This is luck, because Islandia has invented parameters. But the reason is the same: when inflation is 10 percent, a tight real rate needs a very high nominal rate. A slide for home shows the first step in the IS/MP diagram.

Ask: what is i at the end, when inflation is 4 percent and output goes back to potential? (5 + 4 = 9 percent.)

## Experiment: the first step of the Volcker disinflation

[It is 1979. Inflation is stuck at 10%, and a nominal rate of 15% keeps the real rate at $\bar{r} = 5\%$. The Fed raises the nominal rate to 16%. What happens to the real rate, and to output?]

The point is that the numbers look scary but the logic is the same as with 2 percent inflation: only i − π matters. Collect answers: R = 6 percent, Ỹ = −2 percent.

## With inflation stuck at 10%, a 16% rate is a real rate of 6%

[Model figure: $R' = i' - \pi$ with sticky $\pi = 10\%$; IS curve $\widetilde{Y} = -\bar{b}(R - \bar{r})$ with $\bar{b} = 2$, $\bar{r} = 5\%$. Adapted from Fig. 12.10 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the IS/MP diagram again. The slider sets the new nominal rate; the title subtracts the sticky 10 percent inflation to get the real rate, and reads output off the IS curve.

Do live:

1. At i′ = 15: R′ = 5, output at potential.
2. At 16: R′ = 6, Ỹ = −2 percent.
3. At 17: R′ = 7, Ỹ = −4 percent.

## Only the real rate matters, and stickiness is what makes it move

- $i' = 16\%$ with $\pi = 10\%$ does what $i' = 7\%$ does with $\pi = 1\%$: [$R' = 6\%$, $\widetilde{Y} = -2\%$].
- If inflation fell at once with the nominal hike (the classical dichotomy in the short run), the real rate and output would not move.
- In 1981 the fed funds rate averaged 16.4% and the real rate was about 6%.

[Step one of a disinflation: a real rate above $\bar{r}$, which means a recession.]

Numbers: the live figure, the book chapter's "nutshell" table with inflation at 10 percent, and the Fig. 9 key numbers for 1981 (16.38 and 6.00).

Step two is the Phillips curve: with Ỹ = −2 and ν̄ = 0.5, inflation falls by 1 point, from 10 to 9 percent in the first year. The textbook's own example (firms raise prices by 8 instead of 10 percent) corresponds to a steeper curve, ν̄ = 1.

## Five years at −2% bring inflation from 10% to 5%, and it stays there

[Model figure: the IS, MP and Phillips curves simulated year by year, $\pi_t = \pi_{t-1} + \bar{\nu}\widetilde{Y}\!_t$, with $\pi_{-1} = 10\%$, $\bar{\nu} = 0.5$, $\bar{b} = 2$. Adapted from Fig. 12.12 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: another plan, from 10 to 5 percent, with all three variables over time.

How to read it: three panels over time: the real interest rate, short-run output and inflation. The Fed raises R in year 0 and keeps it high until year t*, set by the slider; then it returns R to r̄. The title gives the final inflation and the output lost.

Do live:

1. t* = 5: inflation 9, 8, 7, 6, 5 percent, then flat at 5. Output lost: 10 percent-years.
2. t* = 2: inflation stops at 8 percent and stays there.
3. t* = 8: inflation falls to 2 percent; the cost grows to 16 percent-years.

Inflation already falls in year 0, because π_0 is the price rise from year 0 to year 1: firms set next year's prices when they see this year's recession.

The interactive version in the book chapter also lets you choose the depth of the recession and the slope.

## The cost of a disinflation: $1/\bar{\nu}$ percent-years per point

$$R = \bar{r} + \frac{\pi_{-1} - \pi^T}{\bar{\nu}\,\bar{b}\,T}$$

$$\text{lost output} = \frac{\pi_{-1} - \pi^T}{\bar{\nu}}$$

- 10% to 5% in 5 years: $R = 6\%$, $\widetilde{Y} = -2\%$ a year, path 9, 8, 7, 6, 5.
- Cost: $5/0.5 =$ [10 percent-years] of output.
- Once $R = \bar{r}$, output returns to potential and inflation stays at 5%.

[Disinflation is a temporary recession, not a permanent loss. Its total size is fixed by the slope.]

The first equation: hold the rate constant for T years and solve the running-total formula for the output gap, then the IS curve for the rate. The second: add up the gaps; the T cancels.

The book chapter's checks: holding R at 6.00 percent for 5 years gives 9, 8, 7, 6, 5 and an output loss of 10.0 percent-years, equal to equation (9). Another design: from 10 to 4 percent in 4 years needs R = 6.50 percent, with inflation 8.5, 7, 5.5, 4.

In reality U.S. inflation fell from 13.5 percent in 1980 to 3.2 percent in 1983, faster than in this example, and the recession of 1981–82 was the deepest in decades. Chapter 13 explains part of the speed with expectations.

## Should a central bank follow a rule instead of its judgment?

[Instead of choosing the rate by judgment in each year, the central bank could commit to a rule: raise the real rate by $\bar{m}$ points for each point of inflation above its target, $R_t - \bar{r} = \bar{m}(\pi_t - \bar{\pi})$.]

### What the model says
- Each year the inflation gap shrinks to $\lambda$ of itself: [2/3] at $\bar{m} = 1/2$.
- From 10%: 7.3, 5.6, 4.4%… toward the 2% target.
- Any $\bar{m}$ costs the same 16 percent-years.

### What is debated
- How strongly to respond.
- Whether to respond to output as well.
- A rule is predictable; judgment can react to surprises.

The model numbers are the book chapter's preview of Chapter 13 (equations 10 and 11) and the book chapter's Check 5: λ = 1/(1 + ν̄b̄m̄), so with ν̄ = 0.5, b̄ = 2 and m̄ = 1/2, λ = 2/3. Starting from 10 percent with a 2 percent target, inflation runs 7.33, 5.56, 4.37, 3.58 percent and output −5.33, −3.56, −2.37, −1.58 percent. For m̄ = 0.25, 0.5 and 1, output in year 0 is −3.20, −5.33 and −8.00 percent, but the total loss is 16.00 percent-years in every case: a tougher rule front-loads the recession without making it cheaper.

The nominal rate rises by 1 + m̄ points for each point of inflation, more than one for one, so that the real rate rises: the Taylor principle.

The research. Taylor (1993, Carnegie-Rochester Conference Series on Public Policy) proposed the rule that bears his name, responding to inflation and the output gap, and showed that it tracked Fed policy in 1987–1992. Clarida, Galí and Gertler (2000, Quarterly Journal of Economics) estimate that before 1979 the Fed raised nominal rates by less than inflation, violating the Taylor principle, and that it raised them by more after 1979. Orphanides (2003, Journal of Monetary Economics) argues that with the output-gap estimates available in real time, 1970s policy looked closer to a rule than it does with today's data. How mechanically central banks should follow rules is debated.

Ask the policy students: what would you lose by tying the central bank to a formula? (Room to respond to a financial crisis or a pandemic; a rule also needs an estimate of r̄ and of the output gap.)

## A productivity slowdown

[After 1973 potential output grew more slowly, but policymakers still believed in the old trend. Output fell behind it. What did they think they saw, what did they do, and what happened to inflation?]

This is the textbook's explanation of part of the Great Inflation. Let students reason: if you think potential is higher than it is, an economy at its true potential looks like a recession. You stimulate. Then?

## Policymakers saw a slump, but output was above its true potential

[Model figure: believed potential growth 3.5% a year; true growth after 1973 on the slider; output index 1973 = 100 (illustrative). Adapted from Fig. 12.13 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Why did inflation become so high before 1980? One answer is a mistake. After 1973, potential output grew more slowly, and policymakers did not know it. Ask: if you believe in the old trend, what do you see when output falls behind it, and what do you do?

How to read it: output index (1973 = 100). The believed potential path keeps the old 3.5 percent growth; true potential grows more slowly after 1973, by the rate on the slider; actual output is pushed gradually above true potential by the stimulus. The title gives the perceived and the true gap in 1980 and the rise in inflation.

Do live:

1. At 2.5 percent true growth: in 1980 output is 3.7 percent below the believed path (a "recession") but 3.3 percent above true potential; inflation is up about 8 points since 1973 with ν̄ = 0.5.
2. Move to 3.5 percent: no slowdown, the two dashed paths coincide, and the stimulus is plainly a boom.
3. Move to 1.5 percent: a larger slowdown, a larger illusion of a slump.

The model is stylized: the three growth rates are illustrative.

## A misread slowdown turned stimulus into inflation

- In our example for 1980, they saw a slump of [−3.7%]. In truth, output was [3.3%] above potential.
- So they kept interest rates low, and inflation rose every year: by about 8 points from 1973 to 1980.
- In the data, this is the **Great Inflation**: from 6.3% to 13.5%. The oil shocks of 1974 and 1979 helped.

[Nobody sees potential output. A central bank that takes a slower trend for a slump feeds inflation.]

The first two points are the model of Fig. 13 with invented growth rates, 3.5 and 2.5 percent. The third point is data. The warning sign is rising inflation, but an oil shock also raises inflation, so the lesson came slowly.

The research. Orphanides (2002, American Economic Review Papers and Proceedings; 2003, Journal of Monetary Economics) uses the Fed's real-time data to show that output gaps believed in the 1970s were far more negative than today's estimates, so policy that followed a sensible rule on those numbers was too loose. Romer and Romer (2002) stress instead policymakers' beliefs, such as an optimistic natural rate of unemployment. The weight of each is debated.

## The Great Inflation in the IS/MP diagram

[Policymakers believe demand fell by $\bar{a}' = -2$ and cut the real rate to $R' = 4\%$. But demand never fell. Where does output go, and what happens to inflation each year?]

This is the textbook's Exercise 12, worked in the book chapter. Ask for the true output gap and the change in inflation, with b̄ = 2 and ν̄ = 0.5.

## The cut moves the economy down the true IS curve, into a boom

[Model figure: believed IS curve shifted by $\bar{a}'$, true IS curve unchanged, MP cut to $R' = \bar{r} + \bar{a}'/\bar{b}$, Phillips curve with $\bar{\nu} = 0.5$. Adapted from Fig. 12.21 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612), the worked answer to Exercise 12.]

How to read it: four panels. (a) What policymakers believe: the IS curve shifted left to IS′, the economy at B below potential. (b) What they do: cut the real rate to R′, which they think brings the economy back to C at potential. (c) The truth: the IS curve never moved, so the lower rate takes the economy down the true IS curve to a point above potential. (d) The Phillips curve: output above potential raises inflation. The slider sets the shock policymakers believe in.

Do live:

1. Believed −2: R′ = 4 percent, true Ỹ = +2 percent, Δπ = +1 point a year.
2. Believed −1.5: R′ = 4.25 percent, true Ỹ = +1.5 percent.
3. Believed −3: a bigger cut (R′ = 3.5 percent), a bigger boom (+3 percent), faster inflation.

## Believing in a shock that never happened creates a boom of the same size

- The cut to $R' = \bar{r} + \bar{a}'/\bar{b}$ gives true output $\widetilde{Y} = -\bar{b}(R' - \bar{r}) = -\bar{a}'$: [+2%] for a believed −2.
- Inflation rises by 1 point a year for as long as the mistake lasts: $\downarrow R \Rightarrow \uparrow\widetilde{Y} \Rightarrow \uparrow\pi$.
- Add oil shocks and the belief in a lasting trade-off, and you have the Great Inflation.

[The same tool that cures a demand shock causes inflation when the shock is imaginary.]

Numbers: the book chapter's Check 4 (believed −2: R cut to 4.00 percent, true Ỹ = +2.0 percent; believed −1: 4.50 percent, +1.0 percent).

The book chapter's practice question: once the Fed discovers the mistake, to what rate should it return? (To r̄ = 5 percent, which stops the rise in inflation; to bring inflation back down by 1 point a year it must go higher, to 6 percent.)

## Should a central bank fight an oil shock or let it pass?

[Oil prices jump and inflation rises at once, with output at potential. Should the central bank raise rates and cause a recession, or accommodate the shock and accept higher inflation?]

### What the model says
- Accommodate: inflation up by $\bar{o}$, and it stays up.
- Fight: output at $-\bar{o}/\bar{\nu}$; undoing a 1-point shock costs [2 percent-years].
- No option avoids both costs.

### What it leaves out
- Expectations: if people trust the target, a one-off shock may not stick.
- Oil can lower potential output too.
- Part of the 1970s damage came from the policy response.

Model numbers: the book chapter's Check 4 (a one-year shock of 1 point raises inflation from 2 to 3 percent for good; undoing it costs 2.0 percent-years) and the Fig. 8 key numbers.

The research. Bernanke, Gertler and Watson (1997, Brookings Papers on Economic Activity) argue that much of the output loss after the oil shocks of the 1970s came from the Fed's tightening response rather than from oil itself, a conclusion others dispute. Blanchard and Galí (2007, NBER Working Paper 13368; published 2010 in Galí and Gertler, eds., International Dimensions of Monetary Policy) find that the oil shocks of the 2000s did far less damage than those of the 1970s, and attribute it partly to more credible monetary policy, more flexible labor markets and a smaller oil share. In the model of this chapter, with adaptive expectations, credibility has no role; Chapter 13 adds it.

Today's version: in 2022 energy prices jumped after Russia's invasion of Ukraine, and central banks had to decide how much of the inflation to fight. The figure of inflation in the pandemic comes next.

Ask the policy students: how would you explain to the public that you are causing a recession to fight an inflation that came from abroad?

## Inflation during the pandemic

[In the first half of 2020 U.S. real GDP fell 9.1%. What does the Phillips curve predict for inflation in 2020? And what actually happened in 2021–22?]

Let students apply the curve: output far below potential should lower inflation. Then ask whether they remember what happened two years later.

## Inflation dipped in 2020, then rose to a 40-year high

[Data: BLS CPI, all items ([`CPIAUCSL`](https://fred.stlouisfed.org/series/CPIAUCSL)) and less food and energy ([`CPILFESL`](https://fred.stlouisfed.org/series/CPILFESL)), via FRED; BIS consumer prices (`WS_LONG_CPI`); OECD and Eurostat core CPI; NBER recessions. Chart inspired by Fig. 12.15 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Ask first: in 2020 output fell deep below potential. What does the Phillips curve say about inflation? Then show what came after.

How to read it: 12-month CPI inflation, all items and core (without food and energy, the most volatile prices), monthly, with the 2020 recession shaded. The menu picks another of the 64 economies.

Do live:

1. Early 2020: from 2.6 percent in January to 0.2 percent in May, as the Phillips curve predicts for a slump.
2. June 2022: 9.0 percent, the highest since November 1981 (9.6 percent). Core peaked later, 6.6 percent in September 2022.
3. Mid-2024 through 2025: between 2.3 and 3.0 percent, with no recession.
4. 2026: headline back above 3 percent from March (4.2 percent in May) while core stayed near 2.5 percent: the sign of a new price shock.
5. Choose the euro area or the United Kingdom: peaks of 10.6 and 11.1 percent in October 2022, pushed by energy prices; core peaked only in 2023 (5.7 percent in March and 6.5 percent in May).

Data caveats: October 2025 has no CPI (government shutdown), so the line breaks there. Core data are missing or stop early for some countries.

## Supply shocks and strong demand brought inflation back

- **2020:** a slump slows inflation, from 2.6% in January to [0.2%] in May. This is the Phillips curve.
- **2021 and 2022:** inflation rises to [9.0%] in June 2022.
- **Price shocks:** energy, and goods that did not arrive ($\bar{o} > 0$).
- **Demand:** the state sent money to families, while the economy could produce less than before.

[The 1970s again, on a smaller scale: price shocks, strong demand, and a late answer.]

Numbers: Fig. 15 of the book chapter. Headline inflation above core inflation is a sign of price shocks: in 2022, and again in 2026. Central banks did not expect the surge, and they were slow to raise their rates.

The textbook's three forces, in our words: supply-chain disruptions and energy shocks are temporary increases in ō; demand pressure came because the pandemic also lowered potential output, so a recovering economy could end up above potential; government transfers (a figure for home) and low interest rates added to demand.

The Fed's rate stayed near zero until March 2022 (Fig. 2), while inflation was already high: the real rate was deeply negative in 2021–22 (Fig. 9).

## Income and consumption in the pandemic

[In April 2020 U.S. unemployment reached 14.8%. What do you expect happened to the income of families, after taxes and payments from the state?]

Most students expect income to collapse with jobs. Ask them to commit before the reveal.

## Government payments raised household income in a deep recession

[Data: BEA real disposable personal income ([`DSPIC96`](https://fred.stlouisfed.org/series/DSPIC96)) and real personal consumption expenditures ([`PCEC96`](https://fred.stlouisfed.org/series/PCEC96)), via FRED; NBER recessions. Chart inspired by Fig. 12.17 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: real disposable personal income and real consumption, trillions of chained 2017 dollars at annual rates, monthly. The three markers are the government payment months.

Do live:

1. Consumption: down 16.8 percent from February to April 2020, back above its February level by early 2021.
2. Income: three spikes, April 2020, January 2021 and March 2021, the months of the payments of 1,200, 600 and 1,400 dollars per person. The three largest monthly jumps in the data are exactly those months.
3. After March 2020 income never fell below its February 2020 level.

Data check: the textbook's caption says the payments totaled 3,000 dollars per person; 1,200 + 600 + 1,400 = 3,200.

Background, from Fig. 16 of the book chapter: federal outlays rose from 20.7 percent of GDP in FY2019 to 30.5 percent in FY2020 and 28.8 percent in FY2021.

## Transfers kept income up, and the savings fed the recovery

- Income **rose** while unemployment hit 14.8%; consumption fell [16.8%] in two months.
- Households saved much of the money: in the model, transfers raised $\bar{a}_c$ and so $\bar{a}$.
- Per person, U.S. real income rose [17.6%] from 2019Q4 to 2021Q1; consumption only 1.1%.
- Germany and the United Kingdom paid firms to keep workers instead: their income barely moved.

[Fiscal support turned a collapse in demand into a fast recovery, and later into demand pressure on prices.]

Numbers: the Fig. 17 "What to notice" and its cross-country key numbers (OECD household dashboard, real income and consumption per person). Canada and Japan also show income jumps in 2020Q2: emergency benefits in Canada and 100,000 yen to every resident in Japan.

The Covid-19 shock in the model, from the textbook: partly a fall in demand (people avoided shops and restaurants), which lowered inflation at first; partly a fall in potential output (people stopped going to work), which by itself leaves Ỹ unchanged and does not push inflation down. That mix helps explain why inflation fell so little in 2020.

Real GDP, Fig. 14 of the book chapter: down 9.1 percent from 2019Q4 to 2020Q2, back within about 1 percent of its pre-Covid trend from 2021Q2. Chapter 10 told that story in detail.

## What caused the 2021–22 inflation, and should the Fed have moved sooner?

[Was it a price shock that a central bank should wait out, or too much demand that it should have fought earlier?]

### Price shocks
- Energy, food, and supply chains.
- Most of the rise (Bernanke and Blanchard 2023), or half of it (Shapiro 2022).

### Demand
- Payments to families, savings, and rates near zero.
- About a third of the rise (Shapiro 2022).
- Later, firms that could not find workers.

The two columns sort the forces of the slide on the surge. Fighting a price shock means a recession. Numbers: Fig. 15 (headline peak 9.0 percent in June 2022, core 6.6 percent in September).

The research. Bernanke and Blanchard (2023, Brookings Hutchins Center Working Paper 86, "What Caused the U.S. Pandemic-Era Inflation?") estimate that most of the surge came from price shocks in energy, food and supply chains, with tight labor markets playing a growing and more persistent role later. Shapiro (2022, Federal Reserve Bank of San Francisco Working Paper 2022-18) splits PCE inflation into supply- and demand-driven parts and finds that supply factors explained about half of the rise, demand about a third. The share each side deserves, and whether the Fed waited too long to raise rates, is still argued.

Ask the policy students: if most of the surge was supply, was the Fed's fast hiking in 2022 a mistake? (The model's answer: it depends on whether the shock would have stuck in expectations. That is Chapter 13's subject.)

## "Inflation fell without a recession, so the model is wrong"

[A skeptic says: "U.S. inflation fell from 9.0% in June 2022 to between 2.3% and 3.0% from the middle of 2024 through 2025. There was no recession. The model says that lower inflation costs output. It cannot be right."]

[Reply: the bill is for inflation that people *expect*. A price shock that goes away ($\bar{o} < 0$) lowers inflation for free. Such shocks made much of the rise of 2021 and 2022. And if people trust the target, they do not expect high inflation to last. Chapter 13 adds this to the model.]

Take the objection seriously: it is the main empirical challenge to this chapter's model, and economists argued about it in real time. Blanchard, Domash and Summers (2022, Peterson Institute Policy Brief 22-7) argued from the Beveridge curve that bringing inflation down would likely require a sizable rise in unemployment; it did not happen.

The reply in the model's own terms: in Δπ_t = ν̄Ỹ_t + ō, inflation can fall because Ỹ < 0 (costly) or because ō < 0 (free). When energy prices and supply chains normalized, ō turned negative. The key caveat of the model is adaptive expectations: if people expected inflation to return to 2 percent, expected inflation did not follow last year's 8 percent, and the Phillips curve did not have to grind it down.

The research. Benigno and Eggertsson (2023, NBER Working Paper 31197) argue that the Phillips curve is steeper when labor markets are very tight, so that inflation rose fast in 2021–22 and could fall back quickly as the labor market cooled, without large job losses. Bernanke and Blanchard (2023) find that the price shocks that caused much of the surge faded on their own. Neither view is settled.

The book's numbers: Fig. 15 (9.0 percent in June 2022; 2.3 to 3.0 percent from mid-2024 through 2025).

Ask: what would the 2022–24 episode have looked like if expectations had followed the adaptive rule? (Inflation would have stayed high until a recession brought it down, as in 1981–82.)

## Two minutes about one central bank

[Notebook question 8 · to present after class · 4 minutes]

[Tell the story of one central bank since 2015, with one graph and one number.]

1. **Choose.** Take one country, and write what you expect: when prices rose fast in 2021 and 2022, was the real interest rate above or below zero?
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** Keep one graph. Write the fact, the number, and what you do not know yet.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. The data have about 50 countries with an interest rate. Members of the euro area, such as Germany, have no rate of their own: write "Euro area" in the second cell. Ecuador, Nigeria, and Vietnam have no interest rate in these data.

This question has no answer in the slides. Every student brings a different one.

## Back to June 1981: why the rate went to 19.1%

- **The lever:** inflation was 10%. A real rate of [6%] in 1981 needed a very high nominal rate.
- **The way:** at the end of 1982, output was [7.3%] below potential. Unemployment was 10.8%.
- **The result:** inflation fell from 13.5% in 1980 to [3.2%] in 1983.
- **The bill:** about 15% of the output of one year. The model says 21%.

[Lower inflation cost less than the model says. One missing piece may be what people expect.]

Return to the number of the first slide and to the explanations on the board. Ask one student to explain it now with the three acts, in three sentences.

Act I: the averages of 1981 are 16.38 percent for the rate and 10.38 percent for inflation, so 6.00 percent after inflation. In 1980 it was −0.15 percent.

Act II: the lowest quarter is the last one of 1982, −7.29 percent (GDP and official potential output, through the library). Unemployment was 10.8 percent in November and December 1982. The model with b̄ = 2 says only −2 percent for a real rate of 6 percent, so the slump was deeper than our invented numbers say.

Act III: the lost output from the first quarter of 1980 to the last quarter of 1983 is 14.9 percent of the potential output of one year. If we count until output was back at potential in 1987, it is 17.2 percent. The model with ν̄ = 0.5 says (13.50 − 3.16)/0.5 = 20.7 percent. The number of the data depends on the estimate of potential output, so compare the size and not the decimals.

What the class cannot explain yet: why the bill was smaller. One answer is that people began to believe the central bank. Chapter 13 adds expectations and a policy rule.

## What to remember from this chapter

- **MP:** inflation is sticky, so the central bank sets the real rate: $R = i - \pi$. Long rates follow what people expect.
- **IS:** a real rate above $\bar{r}$ lowers output. To wait when inflation rises is looser policy.
- **Phillips curve:** $\Delta\pi = \bar{\nu}\,\widetilde{Y} + \bar{o}$. Inflation stays where it is until something moves it.
- **The bill:** lower inflation costs $(\pi_{-1} - \pi^T)/\bar{\nu}$ percent of the output of one year, fast or slow.

The last line in words: the fall of inflation, divided by the slope of the Phillips curve. It holds for inflation that people expect, and not for a price shock that goes away.

Ask each student to write one sentence answering the opening question: how does the central bank's rate move output and inflation, and why does bringing inflation down take a recession? A good answer: with sticky inflation, a higher nominal rate is a higher real rate, which lowers spending and output; output below potential slows inflation; so inflation built into expectations can be lowered only by a period of output below potential.

For the policy students, three habits: judge policy by the real rate, not the nominal one; ask whether a rise in inflation is demand or a price shock; and ask how sure anyone is about potential output.

##

Walk the three branches of the mind map in about a minute each: the central bank's lever (cyan), IS, MP and the Phillips curve (lavender), disinflation and the Great Inflation (green). Click the image to zoom in.

## Sticky inflation lets the central bank steer output, so bringing inflation down takes a recession

[Next: Chapter 13, Stabilization Policy and the AS/AD Framework]

This chapter completed the short-run model: the MP curve, the IS curve and the Phillips curve. Chapter 13 replaces the central bank's year-by-year judgment with a policy rule, adds expectations, and turns the model into the AS/AD framework.

## Sources: data and models

- **Fig. 2, the federal funds rate.** Federal Reserve Board, effective federal funds rate ([`FEDFUNDS`](https://fred.stlouisfed.org/series/FEDFUNDS)), via FRED; BIS, [central bank policy rates](https://data.bis.org/topics/CBPOL) (`WS_CBPOL`); NBER recessions ([`USREC`](https://fred.stlouisfed.org/series/USREC); [NBER dating page](https://www.nber.org/research/business-cycle-dating)). Inspired by Fig. 12.2 in Jones (2024).
- **Fig. 6, the yield curve.** U.S. Treasury, [Daily Treasury Par Yield Curve Rates](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve); OECD, Financial market statistics (`DSD_STES@DF_FINMARK`: `IR3TIB`, `IRLT`), [OECD Data Explorer](https://data-explorer.oecd.org/). Inspired by Fig. 12.6 in Jones (2024).
- **Fig. 9, inflation and the real rate.** BLS CPI ([`CPIAUCSL`](https://fred.stlouisfed.org/series/CPIAUCSL)) and the fed funds rate, via FRED; [World Bank WDI](https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG) (`FP.CPI.TOTL.ZG`); BIS policy rates. Inspired by Fig. 12.9 in Jones (2024).
- **Fig. 15, pandemic inflation.** BLS CPI ([`CPIAUCSL`](https://fred.stlouisfed.org/series/CPIAUCSL), [`CPILFESL`](https://fred.stlouisfed.org/series/CPILFESL)), via FRED; BIS, [consumer prices](https://data.bis.org/topics/CPI) (`WS_LONG_CPI`); OECD core CPI (`DSD_PRICES@DF_PRICES_ALL`); [Eurostat HICP](https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr/default/table) (`prc_hicp_minr`). Inspired by Fig. 12.15 in Jones (2024).
- **Fig. 17, income and consumption.** BEA, real disposable personal income ([`DSPIC96`](https://fred.stlouisfed.org/series/DSPIC96)) and real consumption ([`PCEC96`](https://fred.stlouisfed.org/series/PCEC96)), via FRED; OECD household dashboard (`DSD_HHDASH@DF_HHDASH_INDIC`). Inspired by Fig. 12.17 in Jones (2024).
- **Models, Figs. 1, 4, 5, 7, 8, 10, 12, 13, 19, 20 and 21.** The MP curve, the IS/MP diagram, the Phillips curve, the money market and the Great Inflation exercise follow Sections 12.2 to 12.7 of Jones (2024) and are adapted from Figs. 12.1, 12.4, 12.5, 12.7, 12.8, 12.10, 12.12, 12.13, 12.19, 12.20 and 12.21; the numerical baseline, the cost of a disinflation and the rule come from the book chapter.
- **Tables from the class notebook.** Brazil and Türkiye: BIS policy rates and World Bank inflation. Treasury bills of three months: Federal Reserve Board, through FRED. Output and unemployment in 1982: U.S. Bureau of Economic Analysis, Congressional Budget Office, and Bureau of Labor Statistics, through FRED. All through the library `pymacro102` 0.8.0.
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton.
- **Book chapter, with the data, code and every figure.** [Intermediate Macroeconomics: An Interactive Python Approach, Chapter 12](https://quarcs-lab.github.io/macro102-site/notebooks/ch12-monetary-policy-and-the-phillips-curve.html).

## Sources: research cited

- **The yield curve and recessions.** Estrella, A. and G. Hardouvelis (1991), *Journal of Finance* 46(2); Estrella, A. and F. Mishkin (1998), *Review of Economics and Statistics* 80(1).
- **No lasting trade-off.** Phelps, E. (1967), *Economica* 34(135); Friedman, M. (1968), *American Economic Review* 58(1).
- **Disinflation.** Ball, L. (1994), "What Determines the Sacrifice Ratio?", in N. G. Mankiw (ed.), *Monetary Policy*, University of Chicago Press.
- **Rules and the 1970s.** Taylor, J. (1993), *Carnegie-Rochester Conference Series on Public Policy* 39; Clarida, R., J. Galí and M. Gertler (2000), *Quarterly Journal of Economics* 115(1); Orphanides, A. (2002), *American Economic Review* 92(2); Orphanides, A. (2003), *Journal of Monetary Economics* 50(3); Romer, C. and D. Romer (2002), Federal Reserve Bank of Kansas City, *Rethinking Stabilization Policy*.
- **Oil shocks.** Bernanke, B., M. Gertler and M. Watson (1997), *Brookings Papers on Economic Activity* 1997(1); Blanchard, O. and J. Galí (2007), NBER Working Paper 13368.
- **The pandemic inflation.** Bernanke, B. and O. Blanchard (2023), Hutchins Center Working Paper 86, Brookings; Shapiro, A. H. (2022), Federal Reserve Bank of San Francisco Working Paper 2022-18; Benigno, P. and G. Eggertsson (2023), NBER Working Paper 31197; Blanchard, O., A. Domash and L. Summers (2022), Peterson Institute for International Economics Policy Brief 22-7.

## Three questions that the book answers

1. One day in August 2011, the Federal Reserve changed no interest rate, and long rates fell. What had it done? (Practice problem 1)
2. In 2023 a large American bank failed after interest rates went up. How can a higher rate sink a bank? (Practice problem 3)
3. A central bank fights a slump that does not exist. What does the mistake cost? (Practice problem 12)

[Read and run Chapter 12 online](https://quarcs-lab.github.io/macro102-site/notebooks/ch12-monetary-policy-and-the-phillips-curve.html). Each problem has a hint and a solution.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions.
