# Lecture slides: 14. Financial Crises and the Short-Run Model

The deck: https://quarcs-lab.github.io/macro102-site/slides/ch14/

## In 2008 the Fed cut its rate toward zero, and companies paid more to borrow

[6.69%]
[The average interest rate on bonds of very solid U.S. companies in 2008, up from 5.69% in 2006]

[The Fed, the central bank of the United States, pushed its own rate down. The rate that companies pay went up. How can that happen, and what does it do to output and prices?]

Ask the room: you run a firm in late 2008, and you want to build a new plant. Which rate do you care about, the overnight rate of the Fed or the rate on your own bonds?

Collect two or three explanations for the higher rate, and leave them on the board. The class comes back to this number before the end, with one explanation from each act.

The number is an annual average of the corporate bond yield of the U.S. Treasury (the key numbers of Fig. 1 in the book chapter). It covers companies with a rating of A or better: they are very solid, but not free of risk. Over the same two years, the rate on government bonds of ten years fell from 4.79 to 3.67 percent.

Chapters 11 to 13 assumed that the Fed sets the real interest rate at which firms and households borrow. This chapter drops that assumption. Between the Fed's rate and the rate on a loan sits a premium for the risk of not being repaid, and in a financial crisis it jumps.

Chapter 10 told the story of the crisis with the finance toolkit: balance sheets, leverage, runs. This chapter puts the crisis inside the short-run model and asks what policy can do when the interest rate reaches zero.

## Today: three questions

- **What does a financial crisis look like in the data?** The price of risk, the rate of the central bank, and the price of shares.
- **What does it do to output and prices?** The short-run model with a risk premium, and with an interest rate that is stuck.
- **What can policy do at a rate of zero?** Buying bonds, making promises, and spending. And what came after the crisis.

These are the three acts and the three branches of the mind map on the title slide.

Do not give the results yet. Students find most of them in the notebook: what a premium costs, what stays low in the end, and what falling prices do.

The model is the one of Chapters 11 to 13 (the IS curve, the MP curve, the Phillips curve and the AS/AD diagram) with one new parameter, the financial friction f̄.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch14/ch14-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/ch14-financial-crises-and-the-short-run-model.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch14/ch14-class-notebook.ipynb", "sections": {"14.1.1": ["The IS/MP model with a financial friction", "the-ismp-model-with-a-financial-friction"], "14.1.2": ["The new AD curve", "the-new-ad-curve-a-financial-friction-in-the-asad-model"], "14.1.3": ["Deflation and the zero lower bound", "deflation-and-the-zero-lower-bound"], "14.1.4": ["Asset prices and the policy responses", "balance-sheets-leverage-and-the-policy-responses"], "spread": ["The spread between corporate bonds and Treasuries", "fig.-1-the-spread-between-corporate-bonds-and-10-year-treasuries"], "numbers": ["Key numbers: the spread", "key-numbers-the-spread"], "housing": ["A housing bubble and a financial crisis", "fig.-2-a-housing-bubble-and-a-financial-crisis"], "zero": ["Key numbers: the zero lower bound", "key-numbers-the-zero-lower-bound"], "asad": ["The financial crisis in the AS/AD framework", "fig.-3-the-financial-crisis-in-the-asad-framework"], "rule": ["The fed funds rate and the Taylor rule", "fig.-4-the-fed-funds-rate-and-the-taylor-rule"], "potential": ["What happened to potential GDP?", "fig.-5-what-happened-to-potential-gdp"], "gap": ["Two estimates of the output gap", "key-numbers-two-estimates-of-the-output-gap"], "money": ["The growth of money", "fig.-6-the-growth-rate-of-various-money-supply-measures"], "shares": ["The price-earnings ratio in the stock market", "fig.-7-the-price-earnings-ratio-in-the-stock-market"], "assets": ["Financial assets of the Federal Reserve", "fig.-9-financial-assets-of-the-federal-reserve"], "expected": ["The fed funds rate: actual and expected", "fig.-10-the-fed-funds-rate-actual-and-expected"], "tfp": ["Total factor productivity in the United States", "fig.-11-u.s.-total-factor-productivity"], "14.8": ["The Great Depression in the short-run model", "the-great-depression-in-the-short-run-model"], "14.9": ["Concluding remarks", "concluding-remarks"]}};

# The crisis in the data

[Act I]

## The spread is a risk premium, and in 2008 it more than tripled

| Average of the year | 2006 | 2008 |
|:------------------------------------|:------:|:------:|
| Companies (rated A or better) pay | 5.69% | [6.69%] |
| The government pays (bonds of ten years) | 4.79% | 3.67% |
| **Spread:** the difference, in points | 0.90 | [3.02] |

- The spread is a **risk premium**. Lenders ask for it because a company may not pay back.
- From 1996 to 2007 it was 1.07 points on average. In October 2008 it was [4.83].

[The cuts of the Fed did not reach the companies that invest.]

Numbers: Fig. 1 of the book chapter (annual averages for 2006 and 2008; monthly peak of the spread). The third row is the difference of the first two. Why did the first two rows move in opposite directions? Lenders were afraid: they bought government bonds, and they sold the bonds of firms that might not pay back.

Two names for one thing: risk premium, and financial friction. The spread is our measure of f̄ in Act II: the extra interest a lender asks a risky borrower to pay. In calm times it is small and stable. In a crisis it jumps, because lenders fear default and because they want safe assets that they can sell fast.

Contrast with Chapter 10, which used the TED spread, a 3-month rate between banks. This one is a 10-year rate for companies, closer to the rate that matters for building a factory.

The mind map and the podcast quote another measure, for companies with the lower rating BAA: 2.16 points on average, and 6.01 points in December 2008. Riskier companies pay more, and the story is the same.

Ask: why does the Treasury yield fall in a panic? (Demand for the safest asset rises, so its price rises and its yield falls.)

## Fear in the spring of 2020

[Notebook question 1 · 4 minutes]

[In October 2008, U.S. companies paid 4.8 points more interest than the government. In the spring of 2020, output fell even more than in 2009.]

1. **Predict.** How high was this premium in 2020: about 1, 2, or 6 points? For how many months was it above 1.5?
2. **Test.** Run the cell. Point at the highest month of 2020, and count the months above 1.5.
3. **Explain.** Why were lenders less afraid in 2020?

[**Finished early?** Write **"2007-01"** and **"2010-12"** in the place of the two months. How many months in a row was it above 1.5 then?]

The text above the graph names the highest number, so students write their prediction before they run the cell. Output: in Chapter 9, the lowest quarter was 8.8 percent below potential in 2020, and 5.0 percent in 2009.

The next slides give the answer. Collect predictions first.

## In 2020 the premium peaked at 2 points

| | From the end of 2007 | Spring 2020 |
|:----------------------------------|:------:|:------:|
| Highest premium | 4.8 points | [2.0 points] |
| Months in a row above 1.5 points | 26 | [4] |
| Lowest output | 5.0% below potential | 8.8% below potential |

- The shock was a disease, and not bad loans.
- The Fed cut to near zero and bought bonds at once.

[A deep recession is not always a financial crisis.]

Compare with the predictions of the room. Many students say 6 points, because output fell more in 2020. The premium shows the difference between a deep recession and a financial crisis.

The numbers are monthly, from the graph of the class notebook (the data of Fig. 1). The premium was 1.01 points in February 2020, 2.00 in March, 2.03 in April, 1.84 in May, 1.54 in June, and 1.36 in July. In the crisis of 2008 it was above 1.5 points from November 2007 to December 2009, 26 months in a row. It was above 1.5 again in February 2010, and from May to November 2010, so the true difference is even larger. The rate of the Fed was 1.58 percent in February 2020 and 0.05 percent in April. The numbers for output come from Chapter 9 (the second quarter of 2009, and the second quarter of 2020).

Be careful with the reason. The graph shows that lenders were less afraid; it does not prove why. The purchases of the Fed (Act III) and the relief programs of the government came fast, and all this happened together.

Finished early: 26 months in a row, from November 2007 to December 2009. It was above 3 points in 9 of them, from September 2008 to May 2009.

## The government borrowed more cheaply, companies more dearly

[Data: U.S. Treasury, 10-year high quality market corporate bond par yield ([`HQMCB10YRP`](https://fred.stlouisfed.org/series/HQMCB10YRP)); Federal Reserve Board, 10-year Treasury constant maturity ([`GS10`](https://fred.stlouisfed.org/series/GS10)), via FRED; the spread is our calculation. Chart inspired by Fig. 14.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: monthly yields in percent. A yield is the interest rate that a bond pays at its price of today. The top line is the yield on corporate bonds with a rating of A or better (very solid, but not risk-free), the middle line the 10-year Treasury yield, and the bottom line their difference, the spread, in percentage points. The hover box shows all three for one month. Click a line in the legend to hide it.

Do live:

1. Hover over 2006, then over October 2008: the spread jumps to about 5 points.
2. Hide the spread and look at the two yields in 2007–2008: they move in opposite directions.
3. Point at the smaller spikes: the end of 2000 after the dot-com boom, late 2011 with the debt crisis of the euro area, spring 2020, the case of question 1.

The euro-area version of this chart is in the book chapter: government bond spreads over Germany, which exploded in 2010–2012 (Greece 27.4 points in February 2012). Chapter 20 returns to that crisis.

## A zero policy rate does not mean cheap credit

[The rate of the Fed was zero, so money was cheap for everyone.]

[Companies pay a risk premium on top. In 2008 the premium rose by 2.1 points, and the rate on government bonds fell by only 1.1. So the rate for companies went [up].]

The numbers are in the table of the slide on the spread: 3.02 minus 0.90, and 4.79 minus 3.67.

A common mistake in the news and among students: equating the central bank's rate with "the" interest rate.

The policy rate is an overnight rate between banks. Households and firms borrow for years, from lenders who can lose money. Their rate is the policy rate, plus a term premium for lending long, plus a risk premium for default. In a financial crisis the last term can swamp the first.

For the policy students: when a minister says "rates are at record lows", ask "which rates, and for whom?"

## Loose or tight?

[After 2008 the rate of the Fed was at zero for seven years. Compare it with a Taylor rule: was this policy too loose, too tight, or about right?]

Remind the room of the Taylor rule from Chapter 13: the rate rises with inflation above target and with output above potential. Ask students to guess what the rule recommended in 2009, with output far below potential and inflation low.

## Before 2008 the Fed sat below its rule; after 2008 it was stuck at zero

[Data: Federal Reserve Board ([`FEDFUNDS`](https://fred.stlouisfed.org/series/FEDFUNDS)); BEA ([`PCEPILFE`](https://fred.stlouisfed.org/series/PCEPILFE), [`GDPC1`](https://fred.stlouisfed.org/series/GDPC1)); CBO ([`GDPPOT`](https://fred.stlouisfed.org/series/GDPPOT)); NBER ([`USREC`](https://fred.stlouisfed.org/series/USREC)), via FRED; the rule is our calculation. Chart inspired by Fig. 14.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: quarterly, in percent. One line is the actual fed funds rate, the other the rate a Taylor rule recommends: i = r̄ + π + 0.5(π − 2) + 0.5Ỹ, with core PCE inflation over four quarters and short-run output measured against the CBO's potential GDP. With r̄ = 2 this is i = 1% + 1.5π + 0.5Ỹ. Shaded bands are NBER recessions. The slider sets r̄, the long-run real rate in the rule; the title reports the average gap between the rule and the actual rate in 2002–2006.

Do live:

1. Start at r̄ = 2 (the traditional value): from 2002 to 2006 the rule sits above the actual rate by 1.4 points on average.
2. Move r̄ to 1, the value many economists now prefer: the rule drops by one point in every quarter, and the 2002–2006 gap falls to 0.4 points.
3. Point at 2021–2022: with core inflation near or above 5 percent, even the lower rule called for rates far above the actual ones.

The inputs of the rule (a deep slump after 2008, low inflation until 2021) are drawn in the book chapter; data revisions have raised short-run output by 1 to 2 points since 2013.

## By the rule, the Fed looked loose both before 2006 and after 2011

- **2009:** the rule itself was near zero, or below it.
- **2011 to 2015:** the rule asked for at least [1.05%]. The rate was never above [0.19%]. But firms did not borrow at this rate: they paid the premium too.
- **2002 to 2006:** the rate was [1.4 points] below the rule. This may have fed the boom in housing.

[A rule is a benchmark, and not a verdict. It ignores the risk premium, and it moves one for one with $\bar{r}$.]

Numbers: the key numbers and the titles of Fig. 4 in the book chapter. In the four quarters of 2009 the rule was between −0.48 and 0.95 percent. The highest rule rate in the sample, 9.84 percent in January 2022, came when the fed funds rate was 0.12 percent: the inflation surge of Chapter 10 caught the Fed far behind its rule.

Beyond the U.S. (Fig. 4c in the book chapter): in 2022 all 14 central banks were far below their rules, by 6.8 points in the U.S., 6.5 in the euro area and 13.8 in the U.K.; in 2002–2006 the euro area was also below its rule, by 1.4 points a year on average. "Too low for too long" was not only an American story.

The debate on 2002–2006 returns in Act III (should central banks lean against bubbles?).

Why inflation did not keep falling after 2008, although output was far below potential, is the Devil's advocate at the end.

## Bubbles in the stock market

[Stock prices are high today relative to company profits. How can we tell when prices have run too far ahead of what firms earn?]

Ask: what is a share of a company worth? Let students arrive at "the profits it will pay its owners, now and in the future". Then ask how we would compare prices across a century in which the economy grew many times over.

## Prices ran far ahead of profits before the crashes of 1929 and 2000

[Data: Robert J. Shiller, cyclically adjusted price-earnings ratio (CAPE), [shillerdata.com](https://shillerdata.com/). Chart inspired by Fig. 14.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Ask first: what is a share of a company worth? (The profits that it will pay to its owners, now and later.) The line compares the price with the profits. It says for how many years of profits a buyer pays.

How to read it: Shiller's price-earnings ratio, the real S&P stock price index divided by the average real earnings of the previous ten years (smoothing out the swings of profits over the cycle). Monthly since 1881. The dashed line is the average from the year on the slider to today.

Do live:

1. Point at the two labelled peaks: September 1929 (32.6) and December 1999 (44.2). Both were followed by long falls.
2. Move the slider from 1881 to 2001: the average rises from 17.8 to 27.6. Today's ratio, 40.7, looks extreme against the long average and less so against the recent one.

Why only the U.S.: Shiller's long series is free only for the U.S. market.

## Two crashes: the ratio fell by 83 and by 70 percent

| Price of a share, in years of profits | Peak | Low | Change |
|:----------------------------|:------:|:------:|:------:|
| September 1929 to June 1932 | 32.6 | 5.6 | [−83%] |
| December 1999 to March 2009 | 44.2 | 13.3 | [−70%] |

In October 2026 the ratio is [40.7]. The average since 1881 is 17.8, and since 2001 it is 27.6. Is this a bubble?

[A bubble is easy to see afterwards, and hard to prove in real time.]

Numbers: the key numbers and the titles of Fig. 7 in the book chapter. Against the average since 1881, 40.7 is a bubble. Against the average since 2001, this is less clear.

Shiller used this ratio to warn of a bubble in the late 1990s, before the dot-com crash. But the ratio has stayed above its long-run average for most of the time since 1990. Either markets have been overvalued for thirty years, or something changed: lower real interest rates, a different mix of firms, different accounting of earnings. Question 2 of the notebook shows how much the "right" ratio moves when investors ask for another return.

Home prices tell a similar story; Chapter 10 drew them (real prices fell 35.7 percent from 2005 to 2012). The book chapter adds 58 economies: Ireland −56.7 percent, Spain −44.5 percent.

## The price of a share is the value today of all future profits

$$\frac{P}{E} = \frac{1}{R-g}$$

- $P$ is the price of a share, and $E$ is the profit of the next year. Profits grow at the rate $g$.
- $R$ is the return that investors ask for. When they are afraid, they ask for more.
- With $R = 10\%$ and $g = 2\%$: $P/E = 1/0.08 = 12.5$. A buyer pays 12.5 years of profits.

[A share is a claim on all profits of the future, seen from today.]

The derivation (in the book chapter's Model overview): the price is a geometric series E/(1+R) + E(1+g)/(1+R)² + …, with ratio (1+g)/(1+R) < 1, which sums to E/(R − g). Do not say yet how much the price moves when R changes. Question 2 of the notebook asks for it.

Units: R and g are fractions in the formula, 0.10 and 0.02.

## Investors ask for more

[Notebook question 2 · 3 minutes]

[The profits of Harbor Boatworks grow by 2 percent a year. Investors ask for a return of 5 percent. Then they become afraid, and they ask for 7 percent.]

1. **Predict.** Does the price of a share fall by about 2, 20, or 40 percent?
2. **Test.** Move the slider **R** from 0.05 to 0.07. Compare the two ratios.
3. **Explain.** The profits did not change. Why does the price react so strongly?

[**Finished early?** Move **R** to 0.10, and then to 0.12. Two points more again: is the fall larger or smaller, and why?]

The profits are the same, so the price falls by the same percentage as the ratio. In the cell, payout=1 means that the firm pays all its profits to the owners, as in the formula of the chapter.

The next slides give the answer. Collect predictions first.

## Two points more return cut the price of a share by 40 percent

| Investors ask for | $R - g$ | $P/E$ | Price of a share |
|:----------------------|:------:|:------:|:------:|
| 5% | 3% | 33.3 | |
| 7% | 5% | [20] | [−40%] |

- The price depends on the *difference* $R - g$. When it is small, two points more are a lot.
- When shares and houses lose value, households are poorer, and they spend less: demand $\bar{a}$ falls.

[This is one road from a financial crisis to demand. The next act opens the second one: the price of a loan.]

Compare with the predictions of the room. Two percent is the answer of someone who looks only at R. The ratio falls from 1/0.03 = 33.3 to 1/0.05 = 20, and 20/33.3 = 0.6.

Finished early: from 10 to 12 percent the ratio falls from 12.5 to 10, by 20 percent. The same two points matter less when the difference is already large.

The numbers of the book chapter: with R = 7 percent the ratio is 20, and with 8 percent it is 16.7, so one point costs 17 percent. The chapter adds up 2,000 years of profits and finds the same 20.

The letter ā is the demand shock of Chapter 11: spending that does not depend on the interest rate.

A ratio that no sensible R and g can explain is a sign of a bubble. Whether a central bank should act against it is a policy slide for home in Act III.

# Friction, deflation and the zero lower bound

[Act II]

## Firms borrow at the rate of the central bank plus a risk premium

$$R_t = R^{ff}_t + \bar{f}$$

- $R_t$ is the real rate that firms pay. $R^{ff}_t$ is the real rate of the central bank.
- $\bar{f}$ is the risk premium, or **financial friction**. We count only the part above its usual level.
- **IS** (Chapter 11): short-run output is $\widetilde{Y}\!_t = \bar{a} - \bar{b}\,(R_t - \bar{r})$. $\bar{a}$ is a demand shock. Here $\bar{b} = 1$, and the normal real rate is $\bar{r} = 2\%$.

[The central bank sets the first part. Lenders set the second one.]

The new assumption: the Fed sets the real fed funds rate R^ff, and lenders add a premium f̄ ≥ 0 for the risk of not being repaid. In calm times f̄ is close to zero (the textbook's normalization); Fig. 1 measured it as the spread of corporate bonds.

In the data the premium is never zero: its usual level is about 1 point, and r̄ can include it.

The IS curve in words: when a loan costs more than r̄, firms invest less, and output falls below potential. One point more costs b̄ = 1 percent of output. Do not put the premium into the IS curve yet: question 3 of the notebook does it with numbers.

Baseline values used in every diagram (the book chapter's illustrative set): r̄ = 2 percent, b̄ = 1, π̄ = 2 percent, m̄ = 1, ν̄ = 0.5. The 2008 shocks: the housing bust lowers demand by ā′ = −2, and the crisis adds f̄ = 4 points.

## The banks of Islandia become afraid

[Notebook question 3 · 4 minutes]

[Demand in Islandia fell by 2 percent. The central bank cut its real rate from 2 to 0 percent, and output came back to potential. Now lenders ask for a premium of 3 points.]

1. **Predict.** Where does output go: to 0, −1, or −3 percent?
2. **Test.** Move the slider **f** from 0 to 3.
3. **Explain.** Which rate do firms pay now? What is left of the cut?

[**Finished early?** Move **i**, the nominal rate of the central bank, from 2 to 0. How much of the recession is left?]

The graph starts after the cut: the nominal rate is 2 percent and inflation is 2 percent, so the real rate is 0. Hint for a quiet room: compare the rate that firms pay with 2 percent, the rate that keeps output at potential when demand is normal.

The next slides give the answer. Collect predictions first.

## The premium works like a second fall in demand: output goes to −3%

$$\widetilde{Y}\!_t = \underset{\text{demand}}{(\bar{a} - \bar{b}\bar{f})} - \bar{b}\,(R^{ff}_t - \bar{r})$$

- Firms pay $0 + 3 = 3\%$. This is one point *more* than $\bar{r}$, although the central bank has cut.
- Demand is still weak: $\widetilde{Y} = -2 - 1 \times (3 - 2) = -3\%$.

[A firm does not care why its loan is expensive. A higher premium looks exactly like a fall in $\bar{a}$.]

Compare with the predictions of the room. A frequent wrong answer is −1: the premium brings the rate one point above r̄, and students forget that demand is still 2 percent lower.

The equation: put R = R^ff + f̄ into the IS curve and split the bracket, Ỹ = ā − b̄(R^ff + f̄ − r̄) = (ā − b̄f̄) − b̄(R^ff − r̄). One point of premium costs b̄ points of output, exactly like a fall of b̄ in ā.

What is left of the cut? The cut was worth 2 points of output. The premium took these 2 points back, and one more.

Finished early: with a nominal rate of 0 and inflation of 2 percent, the real rate of the central bank is −2, firms pay 1 percent, and output is −1 percent. The rest of the recession stays. The slide on the rate that the Fed needed in 2008 picks this up.

## The same story with the numbers of 2008: a premium of 4 points

[Model figure: the IS/MP model with a financial friction, $R = R^{ff} + \bar{f}$; baseline $\bar{r} = 2$, $\bar{b} = 1$, $\bar{a}' = -2$. Adapted from Fig. 14.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

The baseline of the book chapter for 2008 has the same fall in demand, −2, and a premium of 4 points. So output ends at −4 percent.

How to read it: two IS/MP diagrams, output Ỹ across and the real interest rate R up. Panel (a): the housing bust shifts IS back to IS′; with no Fed action the economy moves from A to B; the Fed cuts to MP′ and reaches potential at C. Panel (b) adds the crisis: firms pay R = R^ff + f̄ (MP″), and the economy lands at D. The slider sets the friction f̄; the title computes B, the rate firms pay, and D.

Do live:

1. Start at f̄ = 4: R = 4 percent, D at −4 percent.
2. Move to 0: D and C coincide, the cut fully offsets the bust.
3. Move to 2: D sits exactly at B, as if the Fed had done nothing.
4. Move to 6: D at −6 percent.

Ask: does the size of the housing shock matter for D, once the Fed has cut to 0? (No: the cut removed it; D = −b̄f̄.)

## With a premium of 4 points, output falls to −4%: twice the recession without any cut

- With $\bar{f} = 0$, the cut to 0% brings the economy back to potential, at $C$.
- With $\bar{f} = 2$, the premium cancels the cut: $D$ is at the same place as $B$, at [−2%].
- With $\bar{f} = 4$, firms pay 4%, two points above $\bar{r}$, and output falls to [−4%].

[Two shocks came together: households spent less, and credit cost more.]

Numbers: the book chapter's "quick check of the 2008 story": B −2.0 percent, C 0.0 percent, D −4.0 percent.

After the cut that offsets the bust, what is left is −b̄f̄: every point of premium costs one point of output, whatever the size of the housing shock.

The textbook's panel (b) only says "a deep recession at D"; the baseline numbers make it concrete.

## To close the gap the Fed needed a real rate of −4%

$$R^{ff,*} = \bar{r} + \frac{\bar{a}}{\bar{b}} - \bar{f} = 2 + \frac{-2}{1} - 4 = -4\%$$

- For each point of premium, the Fed must cut one point more.
- With inflation of 2%, a real rate of −4% is a nominal rate of [−2%].

[The rate that the economy needed was below zero.]

The star means: the rate that brings output back to potential. Set Ỹ = 0 in the IS curve with the premium, and solve: 0 = ā − b̄f̄ − b̄(R^ff − r̄), so R^ff − r̄ = ā/b̄ − f̄. The book chapter's zero-lower-bound key numbers: the real fed funds rate needed is −4.0 percent, a nominal rate of −2.0 percent; the best the Fed can do is R^ff = −2 percent, so firms pay R = 2 percent and output is −2 percent, point B.

This is why the Fed turned to other tools (Act III). The floor itself comes after question 4 of the notebook. In question 3, with a premium of 3 points, the real rate had to be −3 percent, and the nominal rate −1 percent.

## The friction enters the AD curve as one more demand shock

$$\widetilde{Y}\!_t = (\bar{a} - \bar{b}\bar{f}) - \bar{b}\bar{m}\,(\pi_t - \bar{\pi})$$
$$\pi_t = \pi_{t-1} + \bar{\nu}\,\widetilde{Y}\!_t$$

- **AD:** the central bank follows a rule. When inflation $\pi$ is below the target $\bar{\pi}$, it cuts. $\bar{m}$ says how strongly.
- **AS:** firms expect the inflation of last year. When output is low, inflation falls. $\bar{\nu}$ says how much.

[The curves are those of Chapter 13. The premium moves only the first one.]

Add the monetary policy rule of Chapter 13, R^ff − r̄ = m̄(π − π̄), to the friction equation: firms pay the premium on top of whatever the rule sets. The rate that firms pay is then R − r̄ = f̄ + m̄(π − π̄). Substitute into the IS curve: the new AD curve. It slopes down because higher inflation makes the Fed raise rates.

The AS curve is the Phillips curve with adaptive expectations, π^e = π_{t−1}. The economy sits where AD and AS cross; solving the two gives this year's output:
Ỹ_t = [ā − b̄f̄ − b̄m̄(π_{t−1} − π̄)] / (1 + b̄m̄ν̄).

With b̄ = m̄ = 1 and ν̄ = 0.5 the denominator is 1.5. Question 4 of the notebook uses these numbers. Do not say yet what happens in the long run.

## A premium that lasts

[Notebook question 4 · 4 minutes]

[Another crisis: demand is normal, and inflation is 2 percent. A premium of 3 points begins, and it lasts twelve years. The central bank cuts when inflation falls.]

1. **Predict.** After ten years, what is still low: output, inflation, or both?
2. **Test.** Move the slider **f** from 0 to 3. Point at year 1 and at year 10.
3. **Explain.** The premium is still there in year 10. What brings output back?

[**Finished early?** Write **"interest rate"** in the place of **"path"**, and move **f** again. Can a central bank do this in year 10?]

Look only at the first ten years. After year 12 the premium ends, and the graph shows a boom. The sentence about oil above the graph belongs to Chapter 13: tell students to go past it.

The next slides give the answer. Collect predictions first.

## After ten years output is back, and inflation is 3 points lower

| Year | 0 | 1 | 2 | 5 | 10 |
|:--------------------------------|:---:|:---:|:---:|:---:|:---:|
| Short-run output | 0 | [−2%] | −1.3% | −0.4% | −0.1% |
| Inflation | 2% | 1% | 0.3% | −0.6% | [−0.9%] |
| Nominal rate of the rule | 4% | 2% | 0.7% | −1.2% | [−1.9%] |

- Low output lowers inflation, and then the central bank cuts. Each cut brings output closer to potential.
- Inflation stops falling only when the cuts are as large as the premium.

[But from year 3 on, the rule asks for a rate below zero.]

Compare with the predictions of the room. "Both" is the most frequent answer, because the premium is still there.

Year 1: output is −3/1.5 = −2 percent, and inflation is 2 + 0.5 × (−2) = 1 percent. Then one third of the rest closes each year. In the long run the real rate of the central bank is 3 points lower, so R = r̄ again for the firms, and inflation is 2 − 3 = −1 percent. The rule here gives a nominal rate of 2π.

In year 3 inflation is −0.11 percent, so the rule asks for −0.22 percent.

The sum of the lost output: inflation falls by 3 points, and each point costs 1/ν̄ = 2 percent, so 6 percent of the output of one year, as long as the premium lasts. The text above the graph also counts the boom after year 12, so its sum is zero.

Finished early: the graph with the interest rates shows a rate below zero from year 3 on. The central bank cannot do this. The next slides ask what happens then.

## A deep recession, then inflation slides below zero

[Model figure: the AS/AD model with a financial friction; $\bar{a} - \bar{b}\bar{f} = -6$, $\bar{b} = \bar{m} = 1$, $\bar{\nu} = 0.5$. Adapted from Fig. 14.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the shocks of 2008 in the diagram of Chapter 13. Demand falls by 2, and the premium is 4 points, so the AD shock is −6, twice as large as in question 4.

How to read it: output Ỹ across, inflation π up. AD is the old aggregate demand curve, AD′ the new one after the shocks. AS is this period's aggregate supply curve, which shifts down each period because firms expect last period's inflation. A is the start, B the first period, C the long run. D is where the economy would jump if the shocks suddenly ended: today's AS curve meets the old AD curve. The slider sets the period t; the title reports output and inflation in that period.

Do live:

1. Period 1: Ỹ = −4 percent, π = 0 percent, at B.
2. Period 2: −2.7 percent and −1.3 percent. Period 4: −1.2 and −2.8.
3. Period 12: output back at potential, inflation −4 percent, at C.

Point at how far D drifts from A as AS moves down: ending the crisis late would bring an inflationary boom on the way back.

## The recession fades; the deflation stays

- Year 1: output is [−4%], and inflation is 0%. Without the rule, the shock would cost 6% of output.
- Then the AS curve moves down each year, and the economy slides along AD′.
- In the long run output is back at potential, but inflation is [−4%]: **deflation**.

[Inflation was only 2% at the start. A large shock then ends in falling prices.]

Falling inflation makes the Fed cut, and this is why the first year costs 4 and not 6 percent.

Numbers: the book chapter's Check 2: year 1 −4.00 percent and 0.000 percent; year 2 −2.67 and −1.333; year 3 −1.78 and −2.222; year 8 −0.23 and −3.766. Long-run inflation, equation (6): −4.00 percent.

The textbook's figure ends at −2 percent inflation; with our baseline (m̄ = 1) it is −4. The book chapter's "Your turn" asks which m̄ gives −2 (answer: m̄ = 1.5).

Deflation ends when the rule has cut the borrowing rate enough to offset both shocks. That only works if the rule can deliver the negative real rate it asks for, the hidden assumption of the AS/AD diagram.

## Each year the economy closes one third of the remaining gap

$$\pi_C = \bar{\pi} + \frac{\bar{a} - \bar{b}\bar{f}}{\bar{b}\bar{m}} = 2 + \frac{-6}{1} = -4\%$$

$$\pi_t - \pi_C = \left(\frac{1}{1 + \bar{b}\bar{m}\bar{\nu}}\right)^{t} (\pi_0 - \pi_C) = \left(\frac{2}{3}\right)^{t} \times 6$$

[When the central bank reacts more strongly (a larger $\bar{m}$), the first recession is milder, and the economy comes back faster.]

Long run: inflation stops changing only when Ỹ = 0 (the AS curve). Put Ỹ = 0 into the AD curve and solve for π.

Speed: write x_t = π_t − π_C. Using the long-run equation, the solution for output becomes Ỹ_t = −b̄m̄x_{t−1}/(1 + b̄m̄ν̄), and the AS curve then gives x_t = x_{t−1}/(1 + b̄m̄ν̄). With 1 + b̄m̄ν̄ = 1.5, two thirds of the gap remain each year: π₁ = −4 + 6 × 2/3 = 0, π₂ = −4 + 6 × 4/9 ≈ −1.3. The book chapter's Check 2 confirms the closed form year by year to three decimals.

This is a stable difference equation: the factor is below one. Compare it with the spiral, where the factor is above one.

## A higher premium lowers output for a while and inflation for good

| A one-point rise in … | AD curve | Output, year 1 | Inflation, year 1 | Long-run $\pi_C$ | Long-run output |
|:---------------------------|:------------------:|:-------------:|:---------------:|:---------------:|:---------------:|
| demand shock $\bar{a}$ | right by 1 | +0.67 | +0.33 | +1 | 0 |
| risk premium $\bar{f}$ | left by $\bar{b} = 1$ | [−0.67] | −0.33 | [−1] | 0 |

[Each point of premium leaves inflation $1/\bar{m}$ points lower in the long run.]

The table is the book chapter's comparative statics, from the derivatives of the period-1 solution and of π_C: first-year output ∓1/1.5 = ∓0.67, first-year inflation ∓ν̄/1.5 = ∓0.33, long-run inflation ±1/(b̄m̄) or −1/m̄. The book chapter's Check 3 raises the premium by one point and gets −0.667, −0.333 and −1.000.

The friction moves only the AD curve. A recession that comes from a premium is temporary; the disinflation it causes is lasting unless policy or the target changes.

Ask: with inflation starting at 2 percent and m̄ = 1, how large must the AD shock be for long-run inflation to turn negative? (Worse than −2.)

## The nominal rate cannot go much below zero

$$R_t = i_t - \pi_t + \bar{f} \qquad\qquad i_t \geq 0$$

- A loan costs the nominal rate $i$. What it costs in goods is the real rate: $i - \pi$. Firms pay the premium too.
- Cash always pays zero. So nobody lends for much less than zero.
- This is the **zero lower bound**.

[At zero, the central bank cannot cut. Then other things decide the real rate.]

The Fisher equation of Chapter 12, rearranged for the real rate: R = i − π. (The textbook's display of the rearranged equation prints a plus sign; it is a typo, and the text around it uses the minus.)

The zero lower bound: a nominal rate cannot go much below zero, because savers can always hold cash, which pays exactly zero. Several central banks set slightly negative rates in the late 2010s, by fractions of a point, so the floor is a little below zero, but it exists.

Question 5 of the notebook asks what a change of inflation does at this bound. Do not say it yet.

A liquidity trap: at a zero rate, money and short-term government bonds both pay zero, so swapping one for the other (an ordinary open-market operation) changes nothing.

## Prices begin to fall

[Notebook question 5 · 3 minutes]

[The premium is 3 points, and demand is weak again. The central bank has cut its nominal rate to zero, and output is 1 percent below potential. Then inflation falls from 2 to −1 percent.]

1. **Predict.** Everything becomes cheaper. Does output rise to 0, stay at −1, or fall to −4 percent?
2. **Test.** Move the slider **pi** from 2 to −1.
3. **Explain.** The nominal rate and the premium are the same. Why do firms pay a higher real rate?

[**Finished early?** The government makes the banks safe: move **f** to 0. Is output back at potential?]

This is the economy of question 3 after the cut to zero. Hint: a firm repays its loan next year with money that buys more than today.

The next slides give the answer. Collect predictions first.

## At a zero rate, 3 points less inflation cost 3 percent of output

$${\widetilde{Y}}^{\max}_t = \bar{a} - \bar{b}\bar{f} + \bar{b}\,(\bar{r} + \pi_t)$$

| Inflation | Firms pay | Best output |
|:----------------------|:------:|:------:|
| +2% | $0 - 2 + 3 = 1\%$ | −1% |
| −1% | $0 + 1 + 3 = 4\%$ | [−4%] |

[Falling prices make a loan more expensive in goods. The central bank has no room to answer.]

Compare with the predictions of the room. "Output rises" is a serious answer: cheaper goods sound like good news. Keep it for the slide with the common mistake.

Ỹmax is the best output that the central bank can reach, with its nominal rate at zero. At the bound its real rate is −π, and firms pay f̄ − π. Put this into the IS curve. The bound matters when Ỹmax is below zero.

Finished early: without the premium, firms pay 0 + 1 = 1 percent, and output is −1 percent. Safe banks bring back 3 of the 4 points. The rest needs more demand, or more inflation.

## With the numbers of 2008, deflation of 2% would leave output at −6%

| Inflation $\pi$ | Lowest real rate of the Fed | Rate firms pay ($\bar{f} = 4$) | Best output ${\widetilde{Y}}^{\max}$ |
|----------------------|:------:|:------:|:------:|
| +2% | −2% | 2% | [−2%] |
| 0% | 0% | 4% | −4% |
| −2% | +2% | 6% | [−6%] |

[In 2008, with 2% inflation, even a zero rate left output at $-2\%$; with 2% deflation it would leave $-6\%$.]

Numbers: the book chapter's Check 4, which computes the best output both from the formula and step by step (zero nominal rate → Fisher equation → friction → IS curve): −2.0, −4.0 and −6.0 percent.

The same check shows the policy rule of our AS/AD baseline, i = 2π, asking for i = +4, 0 and −4 percent at these inflation rates: as soon as inflation turns negative, the rule asks for a negative nominal rate. In the path of Fig. 3 that happens from period 2 on, so the AS/AD figure quietly assumed something the Fed could not do. That is why the textbook switches back to the IS/MP diagram for deflation.

Each point of deflation costs b̄ = 1 point of reachable output.

## Falling prices are not good news when rates are stuck

[Deflation is good for consumers: everything gets cheaper.]

[A debt stays the same when prices and incomes fall, so it is harder to pay back. With the nominal rate at zero, each point of deflation adds [one point] to the real rate. Firms invest less, and output falls.]

Deflation that comes from faster productivity growth (cheaper computers) is not the problem. The danger is a general fall in prices in a slump, when the nominal rate cannot fall with it.

The textbook's example: repaying a 100-dollar loan in a year with dollars that buy more than when you borrowed. A borrower's real burden rises; borrowers spend less, and lenders do not spend the gain one for one.

Ask the policy students: why do central banks aim for 2 percent inflation rather than zero? (A buffer above the floor, so the real rate can go negative in a slump; and measured inflation overstates true inflation a little.)

## A frozen nominal rate makes the slump grow by half each year, in five steps

| Step | Reason |
|:-------------------------------------------------|:---------------------------------------------------|
| $\widetilde{Y}\!_t = \bar{a} - \bar{b}\,(\bar{i} + \bar{f} - \bar{r}) + \bar{b}\,\pi_{t-1}$ | IS curve: $i$ is stuck, and people expect the inflation of last year |
| $\widetilde{Y}\!_t - \widetilde{Y}\!_{t-1} = \bar{b}\,(\pi_{t-1} - \pi_{t-2})$ | subtract the same line, one year earlier |
| $\widetilde{Y}\!_t - \widetilde{Y}\!_{t-1} = \bar{b}\bar{\nu}\,\widetilde{Y}\!_{t-1}$ | the AS curve of the year before |
| $\widetilde{Y}\!_t = (1 + \bar{b}\bar{\nu})\,\widetilde{Y}\!_{t-1}$ | add $\widetilde{Y}\!_{t-1}$ on both sides |
| $(1 + 1 \times 0.5) \times (-6) = -9$ | a slump of 6 percent becomes 9 percent, then 13.5 |

[Low output lowers inflation. This raises the real rate, and output falls more.]

Write the first line on the board, and let students write the second one. All the terms with a bar are the same in both years, so they drop out.

Compare with question 4. There the central bank followed its rule, and the distance to the long run became smaller each year: the factor was 1/(1 + b̄m̄ν̄) = 0.67. With a frozen rate the factor is 1 + b̄ν̄ = 1.5.

Derivation: with the nominal rate stuck at ī and adaptive expectations, firms pay R_t = ī − π_{t−1} + f̄. The IS curve becomes Ỹ_t = ā − b̄(ī + f̄ − r̄) + b̄π_{t−1}. Write it one year earlier and subtract: every barred term cancels, and Ỹ_t − Ỹ_{t−1} = b̄(π_{t−1} − π_{t−2}) = b̄ν̄Ỹ_{t−1} by the Phillips curve.

Numbers: the book chapter's Check 5 freezes the nominal rate at the 1929 level (5 percent) and starts from the crash: −6.00, −9.00, −13.50, −20.25 percent, a ratio of 1.50 each year.

There is no resting point except Ỹ = 0, and the economy moves away from it. A frozen nominal rate behaves like a policy rule with a negative m̄. This is the deflationary spiral; the next figure applies it to the 1930s.

## The Great Depression, one shock at a time

[Late 1920s: output at potential, inflation about zero. First the Fed raises the interest rate by 3 points. Then the stock market crash lowers demand by $\bar{a}' = -3$. Then prices start to fall, and the Fed does not change the nominal rate. Predict output after each of the three steps.]

The textbook's worked exercise. With b̄ = 1, each of the first two steps costs 3 points of output: students should get −3 and −6. The third step needs the Phillips curve: at −6 percent, inflation falls by 0.5 × 6 = 3 points, so the real rate rises by 3 points if the nominal rate is fixed.

Ask: why would a central bank raise rates in 1928? (It worried about a stock market bubble; Act I showed the 1929 peak of the price-earnings ratio.)

## Each step of the 1930s cost another 3 points of output

[Model figure: the IS/MP model with the Fisher equation, $R = i - \pi$; a 3-point rate hike, $\bar{a}' = -3$, $\bar{\nu} = 0.5$. Adapted from Fig. 14.12 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

This is the start of the spiral, with the numbers of the book for 1929. Ask before each step: what happens to the rate that firms pay, and to output?

How to read it: output Ỹ across, the real interest rate R up. IS slopes down; each MP line is the real rate the economy faces. The slider walks through the steps: 0 = A, 1 = B, 2 = C, 3 = D. The title reports output, the real rate and inflation at each point.

Do live:

1. Step 0, A: the late 1920s, Ỹ = 0, R = 2 percent.
2. Step 1, B: the Fed raises rates, MP → MP′, R = 5 percent, Ỹ = −3 percent.
3. Step 2, C: the crash shifts IS back to IS′, Ỹ = −6 percent at the same R.
4. Step 3, D: deflation of 3 percent with a fixed nominal rate raises R to 8 percent (MP″), Ỹ = −9 percent.

## First −3%, then −6%, then −9%, and the last step feeds itself

- $B$: the Fed raises $R$ from 2% to 5%. Output: [−3%].
- $C$: the crash moves the IS curve back. Output: [−6%], at the same real rate.
- $D$: prices fall by 3%. With $i$ fixed, $R = i - \pi$ rises to 8%. Output: [−9%].

[At $D$ the slump is deeper, so prices fall faster, and the real rate rises again: the spiral.]

Numbers: the book chapter's depression steps (and the slider titles): A (0, 2, 0), B (−3, 5, 0), C (−6, 5, 0), D (−9, 8, −3) for (Ỹ, R, π).

Nothing in the model stops the spiral unless policy changes. In the book chapter, setting ν̄ = 0 (prices that never react) puts D on top of C: the spiral needs prices that fall in a slump.

History: the economy turned around after 1933, when the Fed eased and the U.S. left the gold standard. Chapter 20 returns to the gold standard.

## Deflation in the 1930s

[Every point $B$, $C$ and $D$ lies below potential. With $\bar{\nu} = 0.5$, by how much does inflation fall each year at each point?]

Students apply Δπ = ν̄Ỹ: −1.5, −3 and −4.5 points. Ask: inflation was about zero in the late 1920s; what does a fall of 3 points mean for the price level? (Prices fall: deflation.)

## The deeper the slump, the faster prices fall

[Model figure: the Phillips curve $\Delta\pi = \bar{\nu}\widetilde{Y}$ with $\bar{\nu} = 0.5$, at the points of the Great Depression exercise. Adapted from Fig. 14.13 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: output Ỹ across, the change in inflation Δπ up. The Phillips curve goes through the origin. The dots are the points A to D of the last figure; the slider walks through them. Below the dotted horizontal line, next year's inflation is lower than this year's.

Do live: step through 0 to 3 and read Δπ in the title: 0, −1.5, −3 and −4.5 points.

## Recession lowers inflation, deflation deepens the recession

- Inflation falls by [1.5] points a year at $B$, by [3] at $C$, and by [4.5] at $D$.
- The fall at $C$ raises the real rate from $C$ to $D$. The larger fall at $D$ would raise it again.
- From 1929 to 1933, prices fell by about a quarter.

[With a steeper Phillips curve, prices fall faster, and the spiral is faster too.]

Numbers: the book chapter's d_pi column of the depression steps; "about a quarter" is the book chapter's figure for the fall in prices from 1929 to 1933.

The two diagrams tell one story: the IS/MP diagram turns a real rate into output, and the Phillips curve turns output into the next change in inflation, which, through the Fisher equation with a fixed nominal rate, becomes the next real rate.

Friedman and Schwartz (1963) blamed the Depression on a Fed that let the money supply collapse. Act III checks whether the Fed repeated that mistake after 2008.

## Did the spiral come to Japan?

[Notebook question 6 · 4 minutes]

[In 1998, the interest rate in Japan was below 1 percent, and output was 2 percent below potential. With a rate that is stuck, the model sees a spiral.]

1. **Predict.** How low did inflation really go until 2003: to about −21, −5, or −1 percent?
2. **Test.** Run the cell, and compare the model with the data. Then move **nu** from 0.5 to 0.1.
3. **Explain.** What was different in Japan: the slump, or how prices reacted to it?

[**Finished early?** Write **"United States"**, **1931**, **1933**, and **a=1.2** in the cell. What happened to output there?]

The value a=-5.2 lets the model start at the output of Japan in 1998. nu is the slope of the Phillips curve: how much inflation falls when output is one percent below potential.

The next slides give the answer. Collect predictions first.

## Mild deflation in Japan, and a collapse in the United States

| | Japan, 1998–2003 | United States, 1931–33 |
|:----------------------------|:------:|:------:|
| Lowest inflation | [−0.9%] (2002) | [−11.7%] (1932) |
| Output in the first year | −2.3% | −2.4% |
| Output in the last year | −1.2% | [−23.3%] |

- In Japan, prices hardly reacted. With $\bar{\nu} = 0.1$, inflation in the model ends at 0%, and in the data at −0.3%.
- In the 1930s, prices and output fell fast.

[A stuck rate is a danger, not a fate. The spiral needs prices that react, and people who expect them to fall.]

Compare with the predictions of the room. Minus 21 percent is the answer of the model with ν̄ = 0.5.

The numbers come from the graph of the class notebook. Japan: inflation was 0.7 percent in 1998, −0.3 in 1999, and −0.9 in 2002, the lowest year. In 2003 it was −0.3 percent. Output was 2.3 percent below potential in 1998 and 1.2 percent in 2003. With ν̄ = 0.1 the model has inflation of 0.0 percent in 2003, and output of −3.6 percent, so it still sees a slump that is too deep.

The United States: inflation of the GDP deflator was −10.3, −11.7, and −2.8 percent. Output was −2.4, −18.7, and −23.3 percent. The numbers for output before 1949 are only rough estimates of the book. The model with a = 1.2 starts at the output of 1931 and reaches only −5.5 percent in 1933: the money supply also fell from 1929 to 1933 (Friedman and Schwartz 1963), and this is not in the model.

A slope of 0.1 is one way to describe Japan. The other way: people did not expect that prices would fall faster and faster. The two are hard to tell apart in the data. The slide with the skeptic in Act III comes back to this.

## At a rate of zero, five other roads lead out of the slump

| Policy | What it changes in the model |
|:-----------------------------------|:-------------------------------------------|
| rescue banks | lower premium $\bar{f}$ |
| buy bonds: **quantitative easing** | lower rates for long loans |
| promise low rates: **forward guidance** | lower expected rates in the future |
| spend more: **fiscal stimulus** | higher demand $\bar{a}$ |
| keep a target that people believe | expected inflation stays up |

[At a rate of zero, policy has to work on the other terms.]

The table is the book chapter's summary of the policy block of the model. Each row raises Ỹmax = ā − b̄f̄ + b̄(r̄ + π) or lowers the rates that firms pay. A cut of the rate itself is missing here, because it stops at the floor. Act III asks which of these tools were used after 2008, and how well they worked.

Bank rescues and capital requirements were Chapter 10's policy slides (the TARP capital injections lowered leverage and the premium). This deck focuses on the tools of the central bank at the floor and on fiscal stimulus.

Secular stagnation (Summers, 2014): the case in which the rate the Fed would need, R^ff*, stays below the floor for years, because saving is high and investment demand weak.

# Policy and the aftermath

[Act III]

## Did the Fed repeat the 1930s?

[In the Great Depression the U.S. money supply shrank. After 2008, did money shrink, stall, or grow fast?]

[Predict the growth of currency, M1 and M2 at the end of 2008.]

Remind the room: currency is notes and coins; M1 adds checking accounts; M2 adds savings accounts and small time deposits (Chapter 8). Ask for a direction and a rough size, and a reason.

Bernanke, then a Fed governor, told Friedman and Schwartz at a 2002 celebration that the Fed had caused the Depression and would not do it again. This chart is the test.

## This time the money supply grew fast

[Data: Federal Reserve Board, H.6 money stock: currency ([`CURRSL`](https://fred.stlouisfed.org/series/CURRSL)), [`M1SL`](https://fred.stlouisfed.org/series/M1SL), [`M2SL`](https://fred.stlouisfed.org/series/M2SL); NBER ([`USREC`](https://fred.stlouisfed.org/series/USREC)), via FRED; 12-month growth is our calculation. Chart inspired by Fig. 14.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the growth of each money measure over the previous 12 months, in percent, monthly since 1990. Shaded bands are NBER recessions. Click a measure in the legend to hide it.

Do live:

1. Zoom on 2008–2009: M1 growth jumps from about 7 to about 17 percent between October and December 2008, currency from 4 to 7 percent.
2. Move to 2020–2021: M2 grows by up to 27 percent with the Covid-19 relief programs.
3. Point at the gap in M1: the annotation explains it.

Data hygiene: in May 2020 the Fed redefined M1 to include savings deposits, and M1 jumped by about 11 trillion dollars in one month. Growth rates that compare the new definition with the old, May 2020 to April 2021, are meaningless (291 to 357 percent), so the chart leaves them out.

## Money did not collapse: it grew faster in the crisis

- From October to December 2008, the growth of M1 rose from about 7% to about [17%].
- In 2020 and 2021, M2 grew by up to [27%]. From late 2022 to early 2024 it **fell**, for the first time since 1959.
- In 2009, broad money stopped growing in the euro area (−0.3%) and in the United Kingdom (−0.1%).

[The Fed did not repeat the mistake that Friedman and Schwartz described. But money growth alone did not end the slump.]

Numbers: the book chapter's Fig. 6 "What to notice" and the world broad-money chart (Fig. 6b in the book chapter): of the 160 economies with data for 2009, 13 saw broad money shrink. China's grew 28 percent with its stimulus.

A single year of fast money growth does not mean inflation is coming. At a zero interest rate, people and banks are happy to hold money that pays nothing, so velocity falls (Chapter 8). The quantity theory's link from money to prices loosens.

Data hygiene from the world chart: Sierra Leone shows +131,119 percent in 2001; that is a break in how the stock was recorded, not money creation. Always check a surprising growth rate against inflation.

## With its rate at zero, what else could the Fed do?

[The fed funds rate cannot go below zero. Which other assets could the Fed buy, and how would that lower the rates firms pay?]

Let students name candidates: long-term government bonds, mortgage-backed securities, loans to banks, commercial paper. Ask how buying a bond changes its yield (a higher price is a lower yield).

## The balance sheet of the Fed grew about tenfold, in waves

[Data: Federal Reserve Board, H.4.1: total assets ([`WALCL`](https://fred.stlouisfed.org/series/WALCL)), Treasuries by maturity (e.g. [`TREAS1T5`](https://fred.stlouisfed.org/series/TREAS1T5), [`TREAS10Y`](https://fred.stlouisfed.org/series/TREAS10Y)), MBS ([`WSHOMCB`](https://fred.stlouisfed.org/series/WSHOMCB)), [`FEDDT`](https://fred.stlouisfed.org/series/FEDDT), [`WCPFF`](https://fred.stlouisfed.org/series/WCPFF), via FRED; our five layers. Chart inspired by Fig. 14.9 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Ask first: the rate of the Fed is at zero. What else could the Fed buy, and how would this lower the rates that firms pay? (When somebody buys a bond, its price rises, and its interest rate falls.)

How to read it: the Fed's assets in billions of dollars, weekly, stacked by type: Treasuries with more than a year to maturity ("long-term"), mortgage-backed securities, Treasuries due within a year, credit-market facilities, and lending to banks and other. The labels mark QE1, QE2, QE3 and the Covid-19 purchases. Hover to read each layer.

The textbook reprints a Cleveland Fed chart that is no longer published; we split Treasuries by remaining maturity instead, so our long-term layer is not zero before 2009.

Do live: point at late 2008 (the lending layers swell and disappear within two years), then the steps of QE1 to QE3, then the jump of 2020 and the slow run-off since 2022.

## First the Fed lent; then it bought long-term assets

- **Late 2008:** loans to banks and credit markets, paid back within about two years.
- **2008 to 2015:** bonds of the government and of housing loans. The total reached about [4.5 trillion] dollars.
- **The pandemic:** 4 trillion more in two years. The peak was 10.3 times the level of January 2007.

[**Quantitative easing** (QE): the central bank buys long-term bonds, to lower the rates that it does not set.]

The purchases came in three rounds until 2015: QE1, QE2, and QE3. The bonds of housing loans are called mortgage-backed securities.

Numbers: Fig. 9 and Table 14.1 of the book chapter. The peak was 8,965 billion dollars, in one week of 2022. In 2026 the total is about 6.8 trillion.

Beyond the U.S. (Fig. 9b in the book chapter, central bank assets as a share of GDP from the BIS): at their 2021 peaks the Eurosystem held 68 percent of GDP, the Bank of England 48 and the Bank of Japan 129, against 37 for the Fed. The Bank of Japan was already at 21 percent in 2007: its zero rates and asset purchases started a decade earlier. Switzerland's 145 percent is mostly foreign currency, bought to hold down the franc, not QE.

The 2008 lending is the lender-of-last-resort role of Chapter 10; QE is the new tool.

## Bank reserves, not new currency, paid for the expansion

| Billions of dollars | May 2007 | May 2015 | Sep 2026 |
|-------------------------------------|:------:|:------:|:------:|
| **Assets:** Treasury securities | 790 | 2,460 | 4,556 |
| mortgage-backed securities | 0 | 1,731 | 1,910 |
| everything else | 118 | 333 | 329 |
| **Liabilities:** currency | 811 | 1,366 | 2,483 |
| bank reserves | 11 | [2,595] | 2,948 |
| everything else | 86 | 563 | 1,364 |
| **Total** (both sides) | 908 | [4,524] | 6,795 |

[The balance sheet grew fivefold from 2007 to 2015; new currency paid for only 15.3% of it.]

The book chapter rebuilds the textbook's Table 14.1 from monthly averages of the weekly H.4.1 data and matches it within 11 billion dollars in every cell; the last column is the latest month. Total 2007 → 2015: 908 → 4,524 billion, 4.98 times as large, plus 3,616 billion.

The identity: Treasuries + MBS + other assets = currency + reserves + other liabilities. When the Fed buys a bond from a dealer, it credits the dealer's bank with reserves: both sides grow by the same amount, and no currency is printed. Unusually, banks kept those reserves at the Fed (which since 2008 pays interest on them) instead of lending them out.

The book chapter's "Your turn" asks for May 2022, near the peak.

## Quantitative easing is not the same as printing money

[QE means that the Fed printed trillions of dollars, so high inflation had to follow.]

[The Fed paid with deposits of banks at the Fed (**reserves**). New banknotes and coins paid for only [15.3%] of the growth from 2007 to 2015. Inflation stayed low until 2021.]

The mistake mixes up two liabilities of the Fed. Currency circulates and is spent; reserves are deposits of banks at the Fed. At a zero interest rate and with interest paid on reserves, banks were willing to hold them.

Inflation did rise in 2021–2022 (Chapter 10), but economists still debate how much of it came from the 2020 QE, from fiscal transfers, from supply bottlenecks and from energy prices. The 2009–2015 rounds came with low inflation.

Ask: if QE is not printing money, how is it supposed to work? (Lower rates for long loans.)

## A long loan costs the average of the short rates that people expect

$$i^{L}_t \approx \frac{i_t + i^e_{t+1} + \dots + i^e_{t+n-1}}{n}$$

- $i^L$ is the rate of a loan of $n$ years. $i^e$ is a short rate that people *expect*.
- An example with four years: people expect 0, 1, 2, and 3%. Then the long rate is $6/4 = 1.5\%$.

[Firms borrow for years. So they pay for the rates of the future, and not only for the rate of today.]

The term structure of Chapter 12: a long rate is roughly the average of the short rates expected over its life (plus a term premium, ignored here). Firms borrow for years, so long rates matter for investment.

Ask: today the short rate is zero. How can the rate for four years be 1.5 percent? (Because people expect that zero ends soon.) Question 7 of the notebook looks at what people expected.

## What did the bond market expect?

[Notebook question 7 · 3 minutes]

[From the end of 2008, the rate of the Fed was close to zero. In June 2010, the bond market had a forecast for December 2012.]

1. **Predict.** Which rate did it expect: about 0, 0.5, or 2 percent?
2. **Test.** Run the cell. Compare the dashed lines of 2010 and 2012 with what happened.
3. **Explain.** In January 2012, the Fed promised low rates until late 2014. How does this help a firm that needs a long loan?

[**Finished early?** Write 2021 in the place of 2012. Was the mistake in the same direction?]

Students know today that the rate stayed at zero. Ask them to think like a trader in June 2010.

The next slides give the answer. Collect predictions first.

## The market expected 1.8 percent, and the rate was 0.16

| Forecast of June | for the end of | Expected | What happened |
|:----------------------|:------:|:------:|:------:|
| 2010 | 2012 | [1.78%] | 0.16% |
| 2012, after the promise | 2014 | [0.57%] | 0.12% |
| 2021 | 2023 | 0.88% | 5.33% |

An example with four years: after a promise, people expect 0, 0, 0, and 2%, and not 0, 1, 2, and 3%. The rate for four years falls from 1.5% to [0.5%].

[**Forward guidance:** even at a rate of zero, a central bank can lower long rates with a promise.]

Compare with the predictions of the room. Most students say zero, because they know what happened. In 2010 the market looked at the past: after earlier recessions the Fed had raised its rate within a couple of years.

The numbers come from the graph of the class notebook and from Fig. 10 of the book chapter. Every forecast from June 2009 to June 2015 was too high.

In January 2012 the Fed said that its rate would likely stay exceptionally low at least through late 2014. A firm that needs a loan for four years pays the average of the short rates that people expect. The promise moves this average today.

Whether markets believe such a promise depends on the credibility of the central bank. A promise to keep rates low after the economy recovers is a promise to allow some inflation later. The 0.5 percent is Check 6 of the book chapter, an example and not a measure of the effect of 2012.

Finished early: the mistake of 2021 had the other sign. Inflation came, and the Fed raised its rate far above the forecast.

## Markets kept expecting hikes that did not come

[Data: Federal Reserve Board ([`FEDFUNDS`](https://fred.stlouisfed.org/series/FEDFUNDS)); Treasury constant-maturity yields, H.15 ([`DGS3MO`](https://fred.stlouisfed.org/series/DGS3MO), [`DGS6MO`](https://fred.stlouisfed.org/series/DGS6MO), [`DGS1`](https://fred.stlouisfed.org/series/DGS1), [`DGS2`](https://fred.stlouisfed.org/series/DGS2), [`DGS3`](https://fred.stlouisfed.org/series/DGS3)), via FRED; expected paths (forward rates) are our calculation. Chart inspired by Fig. 14.10 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: all forecasts of question 7, one for each June.

How to read it: the solid line is the actual fed funds rate, monthly, in percent. Each dashed line is the path that markets expected in June of one year, read off the Treasury yield curve (forward rates). The textbook uses fed funds futures, which are not public; forward rates are a close proxy with a small term premium. The slider highlights one year's forecast; the title compares the rate expected for the end of the forecast with the actual one.

Do live:

1. June 2009: markets expected 2.70 percent for December 2011; the actual rate was 0.07 percent.
2. Step through 2010, 2011, 2012: the June 2012 path, after the January 2012 guidance, is the flattest (0.57 percent expected for December 2014).
3. Jump to 2021: markets expected 0.88 percent for the end of 2023; the Fed had raised the rate to 5.33 percent.

## Every forecast from 2009 to 2015 was too high; guidance flattened them

- June 2009: the market expected [2.70%] for December 2011. The rate was 0.07%.
- Each June from 2009 to 2015, the forecast was too high.
- June 2012, after the promise of the Fed: [0.57%] for December 2014. This mistake is one of the two smallest.
- June 2021: 0.88% for December 2023. The Fed was at 5.33%.

[The promise moved expectations. But markets can be wrong in both directions.]

Numbers: the book chapter's "how wrong were the markets?" key numbers: errors +2.63, +1.62, +1.44, +0.45, +1.02, +1.16, +0.45 points for June 2009 to June 2015; and the Fig. 10 slider titles for 2021.

Why the persistent optimism? After every earlier recession the Fed had raised rates within a couple of years. The recovery after 2008 was slower, and the Fed's own projections also kept forecasting hikes.

Why only the U.S.: fed funds futures and a free daily yield curve at five maturities exist only for the Fed and Treasuries in FRED. The ECB publishes a euro-area yield curve for anyone who wants to try the method.

## Did the economy recover?

[By about 2018, U.S. GDP was back at the official estimate of potential GDP. Did the economy recover what it lost after 2008?]

[Predict how far GDP in 2017 was from the potential GDP that the same office expected in 2007, before the crisis.]

Short-run output Ỹ is the gap between actual and potential GDP, and potential cannot be observed: the Congressional Budget Office (CBO) estimates it with an extended Solow model and revises it as new data arrive. Ask: if the gap closed, which of the two lines moved?

## The gap closed mostly because potential GDP was revised down

[Data: BEA, real GDP ([`GDPC1`](https://fred.stlouisfed.org/series/GDPC1)); CBO, potential GDP ([`GDPPOT`](https://fred.stlouisfed.org/series/GDPPOT)), latest and the June 2007 vintage from [ALFRED](https://alfred.stlouisfed.org/series?seid=GDPPOT), via FRED. Chart inspired by Fig. 14.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Ask first: Chapter 9 said that output was back at potential in 2018. Did GDP come back to its old path? There are two ways to close a gap: GDP can grow faster, or potential GDP can be lower than people thought.

The Congressional Budget Office (CBO) is the budget office of the U.S. parliament.

How to read it: trillions of chained 2017 dollars (the textbook used 2012 dollars, so its numbers are lower). Three lines: actual GDP, the CBO's latest estimate of potential, and the estimate the CBO made in 2007, which ends in 2017, the last year it projected then.

Do live: hover over 2017 and read the three values. Then follow the 2007 estimate back to 2002, where the two estimates of potential are within half a percent of each other.

## The gap closed, but the old path was lost

| Output in 2017, compared with potential GDP | |
|:---------------------------------------------|:------:|
| as people saw it in 2007, before the crisis | [−10.8%] |
| as we see it today | [−0.6%] |

- Potential GDP is an estimate. After 2008, the new estimates came down to meet GDP.
- With little investment and slow productivity growth, an economy can really produce less later.

[The slump ended, but GDP never came back to its old path.]

Numbers: the book chapter's "two estimates of the output gap": 2009 −4.66 (latest) and −8.81 (2007 estimate); 2015 −0.82 and −10.22; 2017 −0.63 and −10.78.

The two estimates were already different before the crisis: in 2007 the latest one was 2.3 percent lower. So not all of the revision comes from the crisis.

Two implications. For policy: the Taylor rule of Act I uses the latest estimate; with the 2007 estimate, the gap would have been much larger and the rule lower. For theory: a financial crisis may lower the long-run path, through lower investment and slower productivity, a link between the short run and the long run that research is still working out.

Beyond the U.S. (Fig. 5b in the book chapter, OECD data against the 1997–2007 trend extended): in 2019 U.S. GDP was 14.2 percent below that trend, the euro area's 16.9, Spain's 30.9 and Greece's 52.4. The U.S. did not lose more than others. An extrapolated trend is a counterfactual, not a fact: for boom economies such as Latvia or Ireland it gives absurd paths.

## A productivity slowdown?

[The recovery after 2009 was slow. Did the crisis also slow the growth of total factor productivity, or had that started earlier?]

TFP is output divided by a weighted combination of capital and labor, the Ā of the production model (Chapter 4). Ask: through which channels could a financial crisis slow it? (Credit-constrained firms with good projects cannot expand; less investment in new technology; resources stuck in weak firms.)

## TFP growth slowed around 2004, before the crisis

[Data: BLS productivity program, total factor productivity, private business ([`MFPPBS`](https://fred.stlouisfed.org/series/MFPPBS)) and manufacturing ([`MFGPROD`](https://fred.stlouisfed.org/series/MFGPROD)), via FRED, 2009 = 100. Chart inspired by Fig. 14.11 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: TFP for the private business sector and for manufacturing, set to 100 in 2009, on a ratio scale (equal slopes are equal growth rates). The slider picks the first year of the growth rate; the title reports average annual growth from that year to the latest, g = 100 × ln(x_end/x_start)/years.

Do live:

1. "Growth since 1995": 1.00 percent a year in private business.
2. "Since 2004": 0.72 percent; manufacturing 0.06 percent.
3. "Since 2010": manufacturing turns negative (−0.21).

## Since 2004, productivity has grown at half its earlier pace

- From 1995 to 2004, productivity (TFP) of private business grew by more than 1.5% a year: the boom of information technology.
- Since 2004: [0.72%] a year in private business, and [0.06%] in manufacturing.
- It is not only the United States: in 56 of 120 countries, TFP was lower in 2023 than in 2004.

[The slowdown began before 2008, so the crisis cannot be its only cause.]

Since 2004, TFP also fell in the United Kingdom, France, and Italy.

Numbers: the book chapter's Fig. 11 key numbers; with the textbook's data (through 2022) the numbers were 0.5 and 0.2 percent; revisions and strong years since 2022 raised them. The PWT 11.0 chart (Fig. 11b in the book chapter) uses whole-economy TFP with schooling-adjusted labor: U.S. 1.19 percent a year in 1995–2004 and 0.39 in 2004–2023; Germany 0.32, U.K. −0.22, France −0.42, Italy −0.80 since 2004; China 2.94, still catching up.

The causes are debated: fewer big ideas, mismeasurement of digital goods, more misallocation after the crisis. If the slowdown is real and lasting, it is a long-run problem (Chapters 5 and 6), and the CBO was right to lower potential.

Data hygiene: oil producers' TFP (Kuwait −5.2 percent a year) moves with oil output and prices more than with technology.

## Did quantitative easing and forward guidance work?

[The Fed bought trillions of dollars of bonds, and it promised low rates for years. Did this help?]

### What the model says
- Lower rates for long loans.
- This raises demand even at a rate of zero.
- The loans of 2008 lowered $\bar{f}$.

### What the evidence says
- Long rates fell on the days of the news: clear.
- Effects on output and jobs: smaller, and debated.
- Later rounds did less than the first one.

The left column is Act II: QE works on the long-term and mortgage rates (the present value and term-structure equations), guidance on expected future short rates; both lower the rates firms pay beyond R^ff.

The evidence. Gagnon, Raskin, Remache and Sack (2011, International Journal of Central Banking) find that the first round of purchases lowered the 10-year term premium substantially, by tens of basis points, mostly on announcement days. Krishnamurthy and Vissing-Jorgensen (2011, Brookings Papers on Economic Activity) find large effects on the yields of the assets bought (mortgage-backed securities in QE1), smaller ones elsewhere. Swanson (2021, Journal of Monetary Economics) separates forward guidance from asset purchases in announcement data and finds that both moved yields, guidance mostly at short maturities. Engen, Laubach and Reifschneider (2015, Federal Reserve FEDS working paper) estimate, in a macro model, that the programs together lowered unemployment by about 1.25 points at their peak in 2016, the "larger estimate" the textbook mentions. Greenlaw, Hamilton, Harris and West (2018, U.S. Monetary Policy Forum) are skeptical: many announcement effects reversed, and the measured effects are small. The size of the effects on output is contested; that QE1 in a panic mattered is widely accepted.

Ask the policy students: QE leaves the central bank holding trillions of long-term bonds. What happens to its profits, and to the Treasury, when rates rise? (Since 2022 the Fed pays more interest on reserves than it earns on its bonds.)

## Should the government spend more when rates are stuck at zero?

[Congress passed a large stimulus in 2009. How much output does each dollar buy?]

### What the model says
- Spending raises $\bar{a}$, and the rate does not rise against it.
- In question 5, it takes 1% of output to close the gap, and 4% after prices begin to fall.

### What the evidence says
- Some models: well above one dollar.
- Data since 1889: mostly below one dollar, and not clearly more near zero.
- Future taxes may take back a part.

The stimulus of 2009 is the Recovery Act. The output that one dollar of spending buys is called the multiplier.

The left column is the zero-lower-bound block of Act II: government purchases are part of ā, and at the bound the Fed does not raise the rate when ā rises, so reachable output rises one for one. The numbers on the slide are those of question 5, with a premium of 3 points: output is 1 percent below potential when inflation is 2 percent, and 4 percent below when inflation is −1 percent. In the 2008 example, with a premium of 4 points, closing the gap needs Δā = 2 percent of potential output with 2 percent inflation, but 6 percent once deflation of 2 percent has set in.

The evidence. Christiano, Eichenbaum and Rebelo (2011, Journal of Political Economy) show that in a New Keynesian model the spending multiplier can be well above 1 when the zero bound binds, because spending also stops the fall in expected inflation. Ramey and Zubairy (2018, Journal of Political Economy), with U.S. data back to 1889, find multipliers mostly below 1, with no robust evidence that they are higher near the zero bound. Chodorow-Reich (2019, American Economic Journal: Economic Policy) surveys cross-state evidence, including the Recovery Act, and finds local multipliers around 1.8, which do not translate one for one into a national multiplier. Ramey (2019, Journal of Economic Perspectives) reviews the debate. The size of the multiplier at the bound is contested.

Ricardian equivalence (Chapter 11): spending financed by future taxes may lead households to save more today. Chapter 18 returns to fiscal policy and debt.

Ask: which would you choose at the bound, tax cuts or spending, and why?

## Should central banks raise rates to prick asset bubbles?

[The Fed raised its rate in 1928 to cool the stock market. In 2002 to 2006 it stayed below its rule while house prices rose. Should it act against bubbles?]

### The case for it
- After a bubble, wealth and $\bar{a}$ fall (Act I).
- Low rates in 2002 to 2006 may have fed the boom.
- Bubbles with a lot of credit end in the worst slumps.

### The case against it
- Bubbles are hard to see in real time.
- A higher rate hits the whole economy, as in 1928.
- Rules for banks and loans aim better.

The left column. Act I: the price-earnings ratio peaked before the 1929 and 2000 crashes; a small change in R − g moves prices a lot, and a collapse lowers ā. Fig. 4: from 2002 to 2006 the fed funds rate was 1.4 points below the Taylor rule (r̄ = 2). Taylor (2007, Jackson Hole symposium of the Federal Reserve Bank of Kansas City) argues that these low rates fuelled the housing boom. Jordà, Schularick and Taylor (2015, Journal of International Economics) show with 140 years of data that bubbles financed by credit are followed by much deeper recessions than equity bubbles without leverage.

The right column. Bernanke and Gertler (2001, American Economic Review Papers and Proceedings) argue that central banks should respond to asset prices only through their effect on the inflation and output forecast. Bernanke (2010, speech to the American Economic Association) argues that the Fed's rates in 2002–2006 explain little of the boom, which happened in countries with different policies. Svensson (2017, Journal of Monetary Economics) estimates that the costs of leaning (a weaker economy now) exceed the benefits (a smaller chance of a crisis later). The 1920s are the cautionary tale of the model: the 1928 hike was step 1 of the Great Depression exercise.

The alternative is "macroprudential" policy: capital requirements and limits on loan-to-value ratios aimed at the credit that feeds the bubble (Chapter 10's policy slide on capital). The question is contested; most central banks today lean on macroprudential tools first.

Ask the policy students: who should decide that a market is in a bubble, the central bank, a financial-stability council, or nobody?

## "The spiral of the model never came"

[A skeptic says: "After 2008, output was far below potential for years. Yet U.S. inflation barely fell. No spiral came, so the model is wrong."]

[The spiral assumes that people expect the inflation of last year. But people believed that the Fed keeps inflation near 2%. So the real rate did not climb: this is one of the roads out of the slump. Why inflation fell so little is still a puzzle.]

Take the objection seriously: it is the "missing disinflation" after 2008. Fig. 4 showed core inflation low after 2008 but not falling much, though short-run output was far below potential; a Phillips curve with adaptive expectations (Chapter 12) predicts much lower inflation.

Explanations, all debated. Hall (2011, American Economic Review, "The Long Slump") argues that inflation behaves as if it were nearly unresponsive to slack, a near-exogenous force. Ball and Mazumder (2011, Brookings Papers on Economic Activity) find that the Phillips curve became flatter and that anchored expectations held inflation up. Coibion and Gorodnichenko (2015, American Economic Journal: Macroeconomics) argue that households' and firms' inflation expectations rose with oil prices in 2009–2011, which explains the missing disinflation. The textbook's own reading: the Fed's credibility in managing expectations.

The reply also shows why the model is useful: it tells policymakers what to protect. Compare with question 6 of the notebook: in Japan mild deflation lasted for years, and there was no spiral either. An argument for credibility is not an argument against the model.

Ask: what could a central bank do to keep expected inflation from falling? (Announce and defend a target; forward guidance; some economists propose a higher inflation target, to stay farther from the floor.)

## Two minutes about one country in the crisis of 2008

[Notebook question 8 · to present after class · 4 minutes]

[Tell the story of one country between 2005 and 2015, with one graph and one number.]

1. **Choose.** Take one country, and write what you expect: did its output fall in 2009, and did prices fall too?
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** Keep one graph. Write the fact, the number, the part of the model that fits, and what you do not know yet.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. The three graphs exist for most countries, rich and poor. A country without a crisis in 2009 is a good story too: ask why it was safe. Bank loans in percent of GDP can rise only because GDP falls.

This question has no answer in the slides. Every student brings a different one.

## Back to 2008: each act explains a piece of the 6.69 percent

- **The data:** companies paid the rate of the government, 3.67%, plus a premium of [3.02 points]. Lenders were afraid.
- **The model:** with our numbers, each point of premium costs [1 percent] of output. The Fed needed a rate below zero.
- **Policy:** the Fed bought bonds and made promises. In December 2009, the premium was down to [1.60 points].

[One piece is missing: the model says that inflation falls much more than it did.]

Return to the number of the first slide, and to the explanations on the board. Ask one student to answer with the three acts, in three sentences.

Act I: 3.67 + 3.02 = 6.69 percent, the averages of 2008.

Act II: the premium rose by 2.1 points from 2006 to 2008, and by 3.76 points from its usual level to October 2008. With b̄ = 1, this is 3.76 percent of output. In the data, output was 4.7 percent below potential in 2009. The value of b̄ is an example of the book, so do not read the two numbers as a test.

Act III: the premium fell from 4.83 points in October 2008 to 1.60 in December 2009. The model cannot say how much of this comes from the rescue of the banks, from the loans and the purchases of the Fed, or from the recovery itself (practice problem 8 of the chapter).

What the class cannot explain: with adaptive expectations, inflation should have fallen for years. The slide with the skeptic gives the debate.

## What to remember from this chapter

- **Firms pay** $R = R^{ff} + \bar{f}$. In 2008 the premium more than tripled, and the cuts of the Fed did not reach them.
- **A higher premium** works like a fall in demand: a recession first, and lower inflation in the end.
- **At a rate of zero,** falling prices raise the real rate. A slump can then feed itself.
- **Policy** still has roads out: banks, bonds, promises, spending, and a target that people believe.

Ask each student to answer in one sentence: why did the crisis of 2008 cause such a deep slump, although the Fed cut its rate to zero? A good answer: the crisis raised the risk premium, so firms' borrowing rates rose; to offset it the Fed needed a negative real rate below what a zero nominal rate allows, and falling inflation made the gap worse.

For the policy students, three habits: ask which interest rate a policy moves, and for whom; check whether the zero lower bound binds; and judge a recovery against more than one estimate of potential.

##

Walk the three branches of the mind map in about a minute each: the crisis in the data (cyan), friction, deflation and the zero lower bound (lavender), policy and the aftermath (green). Click the image to zoom in.

## A jump in the risk premium is a fall in demand that the central bank cannot always offset

[Next: Chapter 15, DSGE Models: The Frontier of Business Cycle Research]

The thesis: a jump in the risk premium works like a collapse in demand, and the zero lower bound stops the Fed from offsetting it; deflation can then turn a recession into a spiral, so central banks and governments need tools beyond the interest rate.

The next chapter looks at the modern models of business cycles, built from the decisions of households and firms, that researchers developed further after the crisis, adding financial frictions like the one in this chapter.

## Sources: data and figures

- **Fig. 1, the spread.** U.S. Department of the Treasury ([`HQMCB10YRP`](https://fred.stlouisfed.org/series/HQMCB10YRP)); Federal Reserve Board ([`GS10`](https://fred.stlouisfed.org/series/GS10)), via FRED. Inspired by Fig. 14.1 in Jones (2024).
- **Fig. 4, the Taylor rule.** Federal Reserve Board ([`FEDFUNDS`](https://fred.stlouisfed.org/series/FEDFUNDS)); BEA ([`PCEPILFE`](https://fred.stlouisfed.org/series/PCEPILFE), [`GDPC1`](https://fred.stlouisfed.org/series/GDPC1)); CBO ([`GDPPOT`](https://fred.stlouisfed.org/series/GDPPOT)); NBER ([`USREC`](https://fred.stlouisfed.org/series/USREC)), via FRED. Inspired by Fig. 14.4 in Jones (2024).
- **Fig. 5, potential GDP.** BEA ([`GDPC1`](https://fred.stlouisfed.org/series/GDPC1)); CBO ([`GDPPOT`](https://fred.stlouisfed.org/series/GDPPOT)), latest and June 2007 vintage ([ALFRED](https://alfred.stlouisfed.org/series?seid=GDPPOT)). Inspired by Fig. 14.5 in Jones (2024).
- **Fig. 6, money.** Federal Reserve Board, H.6 ([`CURRSL`](https://fred.stlouisfed.org/series/CURRSL), [`M1SL`](https://fred.stlouisfed.org/series/M1SL), [`M2SL`](https://fred.stlouisfed.org/series/M2SL)), via FRED. Inspired by Fig. 14.6 in Jones (2024).
- **Fig. 7, price-earnings ratio.** Robert J. Shiller, CAPE, [shillerdata.com](https://shillerdata.com/). Inspired by Fig. 14.7 in Jones (2024).
- **Figs. 9 and 10, the Fed's balance sheet and expected rates.** Federal Reserve Board, [H.4.1](https://www.federalreserve.gov/releases/h41/) ([`WALCL`](https://fred.stlouisfed.org/series/WALCL), [`WSHOMCB`](https://fred.stlouisfed.org/series/WSHOMCB), [`TREAS10Y`](https://fred.stlouisfed.org/series/TREAS10Y), [`FEDDT`](https://fred.stlouisfed.org/series/FEDDT), [`WCPFF`](https://fred.stlouisfed.org/series/WCPFF)) and [H.15](https://www.federalreserve.gov/releases/h15/) ([`DGS3MO`](https://fred.stlouisfed.org/series/DGS3MO) to [`DGS3`](https://fred.stlouisfed.org/series/DGS3)), via FRED. Inspired by Figs. 14.9 and 14.10 and Table 14.1 in Jones (2024).
- **Fig. 11, TFP.** BLS ([`MFPPBS`](https://fred.stlouisfed.org/series/MFPPBS), [`MFGPROD`](https://fred.stlouisfed.org/series/MFGPROD)), via FRED. Inspired by Fig. 14.11 in Jones (2024).
- **Japan and the United States of the 1930s (question 6).** OECD, *Economic Outlook*; World Bank, World Development Indicators; U.S. Bureau of Economic Analysis, through FRED. U.S. short-run output before 1949 is a rough estimate of the book.
- **Figs. 2, 3, 12 and 13, the model.** Adapted from Figs. 14.2, 14.3, 14.12 and 14.13 in Jones (2024); baseline values and derivations are the book chapter's own.
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton. **Book chapter**, with the data, code and every figure: [Intermediate Macroeconomics: An Interactive Python Approach, Chapter 14](https://quarcs-lab.github.io/macro102-site/notebooks/ch14-financial-crises-and-the-short-run-model.html).

## Sources: research cited

- **Money and the Depression.** Friedman, M. and A. J. Schwartz (1963), *A Monetary History of the United States, 1867–1960*, Princeton University Press.
- **QE and forward guidance.** Gagnon, J., M. Raskin, J. Remache and B. Sack (2011), *International Journal of Central Banking* 7(1); Krishnamurthy, A. and A. Vissing-Jorgensen (2011), *Brookings Papers on Economic Activity*, Fall; Swanson, E. (2021), *Journal of Monetary Economics* 118; Engen, E., T. Laubach and D. Reifschneider (2015), Federal Reserve Board, FEDS 2015-005; Greenlaw, D., J. Hamilton, E. Harris and K. West (2018), U.S. Monetary Policy Forum.
- **Fiscal multipliers.** Christiano, L., M. Eichenbaum and S. Rebelo (2011), *Journal of Political Economy* 119(1); Ramey, V. and S. Zubairy (2018), *Journal of Political Economy* 126(2); Chodorow-Reich, G. (2019), *American Economic Journal: Economic Policy* 11(2); Ramey, V. (2019), *Journal of Economic Perspectives* 33(2).
- **Bubbles and monetary policy.** Bernanke, B. and M. Gertler (2001), *American Economic Review* 91(2); Taylor, J. (2007), Federal Reserve Bank of Kansas City, Jackson Hole symposium; Bernanke, B. (2010), speech to the American Economic Association, January 3; Jordà, Ò., M. Schularick and A. Taylor (2015), *Journal of International Economics* 96(S1); Svensson, L. (2017), *Journal of Monetary Economics* 90.
- **The missing disinflation.** Hall, R. (2011), *American Economic Review* 101(2); Ball, L. and S. Mazumder (2011), *Brookings Papers on Economic Activity*, Spring; Coibion, O. and Y. Gorodnichenko (2015), *American Economic Journal: Macroeconomics* 7(1). **Secular stagnation.** Summers, L. (2014), *Business Economics* 49(2).

## Three questions that the book answers

1. In 2007, a bank had 12 billion dollars of its own, and debts of 384 billion. How small a loss could break it? (Practice problem 1)
2. In 2012, the European Central Bank promised to do "whatever it takes". What happened to the risk premiums of Italy and Spain? (Practice problem 4)
3. Would faster price cuts have ended the Great Depression? (Practice problem 10)

[Read and run Chapter 14 online](https://quarcs-lab.github.io/macro102-site/notebooks/ch14-financial-crises-and-the-short-run-model.html). Each problem has a hint and a solution.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions.
