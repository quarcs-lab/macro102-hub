# Quiz: 10. The Great Recession and the Covid-19 Pandemic: A First Look

Interactive version: https://quarcs-lab.github.io/macro102-site/quizzes/ch10.html

Two sets. The **Practice** set below comes with the correct answers and the feedback on every option. The **Exam** set gives the questions only: its key stays in the interactive quiz (shown at 80 percent).

## Practice set (30 questions)

### P01. Peaks, troughs, and the drawdown (Model overview, Measuring booms, busts and recoveries)

Suppose a house price index starts at 100, rises to a record of 120, falls to 90, and then climbs to 130. What is the drawdown in the month when the index is at 130? (one answer)

- A. +8.3 percent — This is the rise from the old record of 120 to 130. The drawdown compares the current value with the highest value reached so far, and at a new record that highest value is the current value itself.
- B. +44.4 percent — This is the rise from the trough of 90. The drawdown is measured from the highest value reached so far, not from the lowest.
- C. 0 percent **(correct)** — Correct. 130 is a new record, the highest value so far, so the drawdown \( 100\times(X_t/\max_{s\le t}X_s - 1) \) is zero.
- D. −25 percent — −25 percent was the drawdown at the trough, \( 100\times(90/120 - 1) \). At 130 the index is at a new record.

### P02. Percent changes and percentage points (Model overview, Key result: the percent change)

Islandia's unemployment rate rises from 5 to 8 percent. Which descriptions of the change are correct? (Select all that apply.) (select all that apply)

- A. It rose by 3 percent. — 3 is the difference between the two rates, so it is 3 percentage points. Relative to the starting value, the rise is 60 percent.
- B. It rose by 3 percentage points. **(correct)** — Correct. For a rate, the difference \( u_t - u_s = 8 - 5 = 3 \) is measured in percentage points.
- C. It rose by 60 percent of its starting value. **(correct)** — Correct. By equation (1), \( 100\times(8/5 - 1) = 60 \) percent.
- D. It rose by 37.5 percent of its starting value. — 37.5 percent divides the change by the end value, 8. Equation (1) measures the change relative to the starting value, 5.

### P03. Average growth over many years (Key result: average growth and the climb back)

Suppose a price index rises from 100 to 133.1 over 3 years. What average growth rate per year does equation (2), \( g = (X_T/X_0)^{1/T} - 1 \), give? (one answer)

- A. 10.0 percent **(correct)** — Correct. \( 1.331^{1/3} = 1.1 \), so \( g = 0.10 \): three years of 10 percent growth multiply the index by \( 1.1^3 = 1.331 \).
- B. 11.0 percent — 11.0 percent divides the total rise, 33.1 percent, by 3. Growth compounds, so this simple average overstates the yearly rate.
- C. 9.5 percent — 9.5 percent is the log shortcut, \( 100\ln 1.331/3 \). It is close to, but not the same as, the rate of equation (2).
- D. 33.1 percent — 33.1 percent is the total rise over the three years, not the average rate per year.

### P04. The climb back after a fall (Key result: average growth and the climb back)

Islandia's real house prices fall by 20 percent from their peak. By how much must they rise to get back to the peak? (one answer)

- A. 25 percent **(correct)** — Correct. By equation (3), \( 100\times0.2/0.8 = 25 \) percent: the climb back starts from a lower base.
- B. 20 percent — A rise of 20 percent from the trough brings prices only to \( 0.8\times1.2 = 0.96 \) of the peak. The rise is measured from a lower base.
- C. 16.7 percent — 16.7 percent is \( 0.2/1.2 \). Equation (3) divides the fall by what is left after it, \( 1 - f = 0.8 \).
- D. 125 percent — 125 percent is the factor \( 1/(1-f) = 1.25 \) written as a percent. The rise needed is that factor minus one.

### P05. How the climb back grows with the fall (Model overview, What the measures tell us)

After a fall of 50 percent, a rise of 50 percent brings a series back to where it started. (true or false)

- A. True — The rise starts from half the old level: \( 0.5\times1.5 = 0.75 \), so the series is still 25 percent below its start. By equation (3), it must rise by 100 percent.
- B. False **(correct)** — Correct. \( 0.5\times1.5 = 0.75 \): the series ends 25 percent below its start. By equation (3), the climb back needs \( 100\times0.5/0.5 = 100 \) percent.

### P06. Reading a ratio scale (Model overview, Step 3: why a ratio scale)

On a ratio (log) scale, a fall by one half and a rise of 100 percent cover the same vertical distance. (true or false)

- A. True **(correct)** — Correct. The distance is \( \ln(X_t/X_s) \), which depends only on the ratio: halving and doubling both cover \( \ln 2 \approx 0.69 \).
- B. False — On a ratio scale the vertical distance is \( \ln(X_t/X_s) \). Halving and doubling both change the level by a factor of 2, so they cover the same distance, \( \ln 2 \approx 0.69 \).

### P07. Log changes and percent changes (Key result: from a log change to a percent change)

Suppose the 12-month inflation rate of a price index, measured as a log change, is \( \pi^{\log}_t = 50 \). What is the same inflation rate as a percent change, by equation (4)? (one answer)

- A. 50.0 percent — Log and percent changes are close only when inflation is low. At 50, equation (4) gives a clearly different number.
- B. 40.5 percent — 40.5 is \( 100\ln 1.5 \): it treats 50 as a percent change and turns it into a log change, the opposite direction.
- C. 62.5 percent — 62.5 is the approximation \( \pi^{\log} + (\pi^{\log})^2/200 \). At such high inflation the higher terms of \( e^x \) still matter; equation (4) is exact.
- D. 64.9 percent **(correct)** — Correct. \( 100\times(e^{0.5} - 1) \approx 64.9 \) percent.

### P08. Real prices (The Great Recession of 2007–2009, Figs. 1 and 4)

Two analysts deflate the same stock price index by the consumer price index, one in dollars of an earlier year and one in dollars of a later year. How do their measures of a crash compare? (one answer)

- A. The later-dollar measure shows a larger percent fall, because its levels are higher. — Changing the base year multiplies every value by the same number. The levels move, but the ratio of the trough to the peak does not.
- B. The levels differ, but the percent fall from peak to trough is the same. **(correct)** — Correct. Expressing a real index in the dollars of another year rescales all its values by one factor, so percent changes are unchanged.
- C. The levels and the percent fall are both the same, because both indexes are real. — Both are real, but in dollars of different years, so their levels differ by a constant factor. Only the percent changes are the same.
- D. The percent falls differ by the inflation between the two base years. — Inflation between the base years rescales every value by the same factor, which cancels in the ratio of the trough to the peak.

### P09. The balance sheet and leverage (Key result: the balance sheet and leverage)

Suppose a bank has assets of 400 and net worth of 25. What is its leverage ratio \( \ell = D/E \)? (one answer)

- A. 16 — 16 is \( A/E = 400/25 \), which equals \( 1+\ell \). Leverage counts only the borrowed dollars per dollar of equity.
- B. 0.0625 — 0.0625 is the capital ratio \( E/A \), the share of assets paid for by the owners.
- C. 0.94 — 0.94 is \( D/A = 375/400 \), the share of assets paid for with borrowed money.
- D. 15 **(correct)** — Correct. \( D = A - E = 400 - 25 = 375 \), so \( \ell = 375/25 = 15 \).

### P10. Capital requirements and leverage (Balance sheets and leverage, Step 1)

Islandia's regulators raise the capital requirement from 6 to 8 percent of assets. What is the highest leverage ratio a bank may now have? (one answer)

- A. 12.5 — 12.5 is \( A/E = 1/0.08 \), which equals \( 1+\ell \). Leverage is one less.
- B. 15.7 — 15.7 was the limit under the old requirement of 6 percent, \( 1/0.06 - 1 \).
- C. 11.5 **(correct)** — Correct. \( E/A = 1/(1+\ell) \ge 0.08 \) means \( 1+\ell \le 12.5 \), so \( \ell \le 11.5 \).
- D. 0.92 — 0.92 is \( D/A \) at the limit, the share of assets paid for with debt, not leverage.

### P11. Leverage and the owners' returns (Key result: leverage magnifies returns)

Suppose a bank has 19 dollars of debt per dollar of equity, \( \ell = 19 \). The value of its assets falls by 1 percent, and its debts do not change. By how much does its net worth fall? (one answer)

- A. 1 percent — The debts do not move, so the whole loss lands on the owners, whose stake is small. The percent change in net worth is much larger than the percent change in assets.
- B. 20 percent **(correct)** — Correct. By equation (6), \( \Delta E/E = (1+\ell)\,\Delta A/A = 20\times(-1) = -20 \) percent.
- C. 19 percent — 19 uses \( \ell \) as the multiplier. Equation (6) multiplies by \( A/E = 1+\ell \).
- D. About 0.05 percent — This divides the return on assets by \( 1+\ell \). Leverage magnifies the owners' return; it does not shrink it.

### P12. The cushion against a fall in asset prices (Key result: the cushion and the forced sales)

Suppose a bank's leverage ratio is 24. How large a fall in the value of its assets would wipe out its net worth? (one answer)

- A. About 4.2 percent — About 4.2 percent is \( 1/24 = 1/\ell \). The cushion is equity over assets, \( 1/(1+\ell) \).
- B. 4 percent **(correct)** — Correct. By equation (7), \( f^* = 1/(1+\ell) = 1/25 = 4 \) percent.
- C. 24 percent — 24 is the leverage ratio itself. The fall that wipes out the owners is the share of assets they paid for, \( E/A \).
- D. 96 percent — 96 percent is \( D/A \), the share of assets funded with debt. The owners are wiped out once the fall equals their own share, \( E/A \).

### P13. Forced sales after a loss (Key result: the cushion and the forced sales)

Suppose a bank with a leverage ratio of 20 loses 2 on its loans. It wants its leverage back at 20 and cannot raise new equity. How many assets must it sell, by equation (8)? (one answer)

- A. 40 **(correct)** — Correct. Each dollar lost forces \( \ell \) dollars of sales: \( 20\times2 = 40 \).
- B. 42 — 42 uses \( (1+\ell)x \). Equation (8) gives \( \ell x \): the loss itself already removed \( x \) of the assets.
- C. 2 — Selling only the amount lost leaves leverage above 20, because the equity has shrunk by the whole loss.
- D. 0 — After the loss, equity falls by 2 while debt is unchanged, so leverage rises. Bringing it back down takes asset sales.

### P14. Leverage, losses, and fire sales (Balance sheets and leverage, What the model predicts)

An islander family buys a house, paying 20 percent of the price itself and borrowing the other 80 percent with a mortgage. Which statements are correct? (Select all that apply.) (select all that apply)

- A. Each 1 percent change in the price of the house changes the family's equity by 5 percent. **(correct)** — Correct. \( E/A = 0.2 \), so \( 1+\ell = 5 \) and equation (6) multiplies every price change by 5.
- B. If the house price rises by 10 percent, the mortgage owed rises by 10 percent too. — The mortgage is a promise to repay a fixed amount; only the value of the house moves.
- C. A 20 percent fall in the house price wipes out the family's equity. **(correct)** — Correct. By equation (7), \( f^* = E/A = 0.2 \): after a 20 percent fall the house is worth just the mortgage.
- D. The family's leverage ratio \( D/E \) is 4. **(correct)** — Correct. It borrows 80 for every 20 of its own money, so \( \ell = 80/20 = 4 \).
- E. A 10 percent rise in the house price raises the family's equity by 10 percent. — The whole gain goes to the family's small stake: a 10 percent rise in the price is a 50 percent rise in its equity.

### P15. The cost of a run (Key result: the cost of a run)

Islandia's bank holds cash of 100. Suppose depositors withdraw 300 and its illiquid assets sell at a fire-sale discount of \( \delta = 0.2 \). How much net worth does the run cost the bank, by equation (9)? (one answer)

- A. 40 — 40 is \( \delta(W-R) \). To raise 200 in cash at a 20 percent discount, the bank must sell assets with a book value of 250, so it loses more than 40.
- B. 60 — 60 is \( \delta W \). The first 100 of withdrawals are paid from cash, at no loss; only the remaining 200 require fire sales.
- C. 250 — 250 is the book value of the assets sold, \( S = 200/0.8 \). The loss is only the part of it that the sale destroys, \( \delta S \).
- D. 50 **(correct)** — Correct. The bank sells \( S = (300-100)/0.8 = 250 \) of assets and receives 200 in cash, so it loses \( \delta S = 50 \).

### P16. The run that bankrupts a bank (Bank runs and liquidity crises, Solving the model)

Islandia's bank holds cash of 100, has net worth of 200, and owes 1,000 in deposits. Suppose the fire-sale discount is only \( \delta = 0.2 \). How large a run would bankrupt it, as a share of its deposits? (one answer)

- A. 15 percent — This uses \( W^* = R + E\,\delta/(1-\delta) = 150 \), with the fraction upside down. Solve loss \( = E \) for \( W \): \( W^* = R + E(1-\delta)/\delta \).
- B. 80 percent — 80 percent leaves out the cash: the first 100 of withdrawals are paid from reserves at no loss, so \( W^* = R + E(1-\delta)/\delta \).
- C. 90 percent **(correct)** — Correct. \( W^* = R + E(1-\delta)/\delta = 100 + 200\times0.8/0.2 = 900 \), or 90 percent of the deposits.
- D. 30 percent — 30 percent is \( R + E = 300 \). It ignores the discount: at \( \delta = 0.2 \), each dollar of loss takes four dollars of extra withdrawals.

### P17. Liquidity and solvency (Bank runs and liquidity crises, What the model predicts)

In the bank-run model, a larger fire-sale discount \( \delta \) lowers the bank's net worth even when withdrawals stay below its cash and reserves \( R \). (true or false)

- A. True — With \( W \le R \), the bank pays everyone from its cash. It sells no illiquid assets, so the discount never comes into play.
- B. False **(correct)** — Correct. With \( W \le R \), the bank pays out of its cash and sells nothing, so the discount never applies.

### P18. Policies against bank runs (Bank runs and liquidity crises, What the model predicts)

Islandia introduces deposit insurance. Which statements about it are correct? (Select all that apply.) (select all that apply)

- A. Insured depositors get their money back whatever the others do, so no one needs to rush. **(correct)** — Correct. The guarantee takes away the reason to run.
- B. It prevents runs mainly through the large sums that the insurance fund pays out to depositors in quiet years. — In quiet years it pays out nothing. It works by changing what depositors expect, not by paying.
- C. It works by lowering the fire-sale discount \( \delta \) on the bank's loans. — The guarantee does not change how much the bank's loans fetch in a hurried sale; it removes the reason for the hurry.
- D. Without a run, withdrawals stay below the bank's cash, and equation (9) gives no fire-sale loss. **(correct)** — Correct. With \( W \le R \), nothing is sold, so nothing is lost.
- E. It does not protect a bank's short-term debt, which lenders can simply refuse to renew. **(correct)** — Correct. Unlike insured deposits, short-term debt can simply not be renewed, so runs on it remain possible.

### P19. Interest rate spreads (Key result: the spread measures the fear of default)

On Islandia the safe rate is 2 percent, and banks lend to one another at 3 percent. What probability of default does this imply exactly, from \( (1-p)(1+i) = 1+i^f \)? (one answer)

- A. About 0.97 percent **(correct)** — Correct. \( p = 1 - 1.02/1.03 \approx 0.0097 \), or about 0.97 percent a year.
- B. 1 percent — 1 percent is the shortcut \( p \approx i - i^f \). It is very close here, but the exact solution is slightly smaller.
- C. About 99.0 percent — \( 1.02/1.03 \approx 0.990 \) is \( 1-p \), the probability that the borrower repays. The probability of default is one minus that.
- D. 3 percent — 3 percent is the interest rate on the risky loan, not the probability of default.

### P20. What moves a spread (Interest rate spreads, What the model predicts)

In a panic, lenders on Islandia pull their money out of interbank loans and buy Treasury bills instead. Which statements are correct? (Select all that apply.) (select all that apply)

- A. The safe rate \( i^f \) is pushed down. **(correct)** — Correct. More demand for Treasury bills lowers the rate the Treasury must pay.
- B. The spread narrows, because the two rates move toward each other. — The two rates move apart: the safe rate falls while the interbank rate rises.
- C. The interbank rate \( i \) is pushed up. **(correct)** — Correct. Fewer lenders in the interbank market means banks must pay more to borrow.
- D. The spread stops measuring fear, since the safe rate itself has changed. — The fall in the safe rate is part of the same fear, a flight to safety; it widens the spread.

### P21. Short-run output (Key result: short-run output)

Suppose actual GDP is 520 and potential output is 500. What is short-run output \( \tilde Y \)? (one answer)

- A. −4 percent — The sign is wrong: GDP is above potential, so short-run output is positive.
- B. +4 percent **(correct)** — Correct. \( \tilde Y = (520-500)/500 = 0.04 \): GDP is 4 percent above potential.
- C. About +3.8 percent — This divides by actual GDP, 520. Equation (11) measures the gap relative to potential output.
- D. +20 percent — 20 is the gap in levels, \( Y - \bar Y \). Equation (11) divides it by potential output.

### P22. Growth and the output gap (Short-run output and the cost of a slump, Step 2)

Islandia's GDP is 3 percent below potential, and potential output grows by 2 percent a year. Using \( g_{Y} \approx \bar g + \Delta\tilde Y \), how fast must GDP grow to close the gap in three years? (one answer)

- A. 2 percent a year — Growing as fast as potential keeps the gap exactly where it is. GDP must grow faster than potential to catch up.
- B. 5 percent a year — 5 percent a year closes the whole gap in one year. Over three years the gap must shrink by only 1 point a year.
- C. 1 percent a year — 1 point a year is the speed at which the gap must close. Potential output keeps growing, so GDP must also grow by its 2 percent.
- D. 3 percent a year **(correct)** — Correct. The gap must shrink by 1 point a year, so \( g_Y \approx 2 + 1 = 3 \) percent.

### P23. The cumulative loss of output (Key result: the cumulative loss of output)

In a pandemic, Islandia's quarterly GDP drops 4 percent below its pre-pandemic level at once and then climbs back in a straight line: the shortfalls are 4, 3, 2, and 1 percent in four quarters, and zero after that. What is the GDP loss of equation (12), in percent of one year's GDP? (one answer)

- A. 10 — 10 is the sum of the quarterly shortfalls. Each quarter is only a quarter of a year, so the sum must be divided by 4.
- B. 2 — 2 is the triangle \( \tfrac12\times4\times1 \). Equation (12) adds the actual quarterly shortfalls, which give a bit more.
- C. 4 — 4 is the depth of the drop. The loss adds up the shortfall in every quarter of the slump.
- D. 2.5 **(correct)** — Correct. \( (4+3+2+1)/4 = 2.5 \) percent of one year's GDP.

### P24. Depth and length of a slump (Short-run output and the cost of a slump, What it predicts)

A slump that keeps Islandia's output 4 percent below normal for five years costs more output than one that keeps it 10 percent below normal for one year. (true or false)

- A. True **(correct)** — Correct. \( 4\times5 = 20 \) against \( 10\times1 = 10 \) percent of a year's GDP: the long, mild slump costs twice as much.
- B. False — The loss is depth times length when the gap is constant: \( 4\times5 = 20 \) against \( 10\times1 = 10 \) percent of a year's GDP. The long, mild slump costs more.

### P25. Comparing countries in international data (Figs. 5–7, Beyond the U.S.)

An analyst compares how the pandemic hit employment and lives in many countries. Which choices are sound? (Select all that apply.) (select all that apply)

- A. Treat a country whose series stops before 2019Q4 as one whose employment did not fall. — A series that stops before the base date has no data for the pandemic at all; the chart should say “no data”, not zero.
- B. Compare employment as an index with 2019Q4 = 100 rather than in thousands of people. **(correct)** — Correct. Countries differ hugely in size; an index puts them on a common base, so the lines show percent changes.
- C. Check the first and last dates of each country's series before comparing changes. **(correct)** — Correct. Series start and stop at different dates, so a long-run change may not cover the same years.
- D. Remember that countries that paid firms to keep workers on reduced hours may show the slump in hours rather than in jobs. **(correct)** — Correct. Short-time work schemes kept people employed, so the fall in output showed up in hours worked.
- E. Count deaths per million people rather than total deaths. **(correct)** — Correct. Per-million counts compare countries of different size; \( 10^6/m \) gives “one out of every \( X \) people”.

### P26. Contributions to GDP growth (Key result: contributions to GDP growth)

In a recession on Islandia, consumption, 65 percent of GDP, falls by 2 percent, and investment, 17 percent of GDP, falls by 20 percent. Nothing else changes. By about how much does GDP fall? (one answer)

- A. About 4.7 percent **(correct)** — Correct. By equation (13), \( 0.65\times(-2) + 0.17\times(-20) = -1.3 - 3.4 = -4.7 \).
- B. 22 percent — 22 adds the two percent changes. Each change must first be weighted by the component's share of GDP.
- C. 11 percent — 11 averages the two percent changes without weighting them by their shares in GDP.
- D. About 1.3 percent — 1.3 points is only consumption's contribution. Investment, though smaller, subtracts 3.4 points.

### P27. Consumption in recessions (The components of GDP in a recession, What it predicts)

Because consumption is the largest component of GDP, it is usually the component that pulls GDP down the most in a recession. (true or false)

- A. True — Size is only half of a contribution; the swing matters too. Investment is a much smaller slice but can fall by a large percent, so its contribution is usually larger.
- B. False **(correct)** — Correct. A contribution is a share times a percent change. Investment is smaller but swings far more, so it usually pulls GDP down the most.

### P28. The value of a year of life (Key result: the value of a year of life)

The pandemic cuts Islandia's life expectancy by half a year. With a value of a statistical life of \( V = 10 \) million dollars, \( T = 40 \) years ahead, and no discounting, what is the loss per person? (one answer)

- A. 250,000 dollars — 250,000 dollars is the value of one full year of life, \( V/T \). The loss is half a year.
- B. 5,000,000 dollars — This multiplies the whole value of a life, \( V \), by half a year. First spread \( V \) over the 40 years.
- C. 125,000 dollars **(correct)** — Correct. \( v = V/T = 250{,}000 \) dollars, and half a year costs \( 0.5\times250{,}000 = 125{,}000 \) dollars.
- D. 500,000 dollars — This divides \( v \) by half a year instead of multiplying by it. The loss is \( \Delta\times v \).

### P29. Discounting and the value of a year of life (Lives lost and their value)

With the value of a statistical life \( V \) fixed and no discounting, a person with fewer years of life ahead has a higher value per year of life. (true or false)

- A. True **(correct)** — Correct. \( v = V/T \) rises when \( T \) falls: the same total is spread over fewer years.
- B. False — Without discounting, \( v = V/T \): the same \( V \) spread over fewer years gives more per year.

### P30. Headline and core inflation (Macroeconomic outcomes since 2007, Fig. 11)

What does core inflation leave out of the consumer price index, and why? (one answer)

- A. Housing costs, because they are measured with a long delay. — Core inflation keeps housing costs. It leaves out the prices that jump around the most.
- B. Food and energy, because their prices jump around with harvests and oil markets. **(correct)** — Correct. Leaving out these volatile prices shows the slower-moving part of inflation.
- C. Imported goods, because their prices depend on the exchange rate. — Core inflation keeps imported goods. It leaves out the prices that jump around with harvests and oil markets.
- D. Services, because their prices are set in long contracts. — Core inflation keeps services. It leaves out the most volatile prices.

## Exam set (30 questions)

### E01. Peaks, troughs, and the drawdown (Model overview, Measuring booms, busts and recoveries)

Suppose a stock index reaches a record of 160, falls to 100, and then recovers to 140, without passing 160 at any point. What is its drawdown when it stands at 140? (one answer)

- A. +40 percent
- B. −12.5 percent
- C. −37.5 percent
- D. About −14.3 percent

### E02. Percent changes and percentage points (Model overview, Key result: the percent change)

Suppose a news report says that a central bank's policy rate “rose by 50 percent” from 4 percent. Which statements are correct? (Select all that apply.) (select all that apply)

- A. It rose by 50 percentage points.
- B. It is now 6 percent.
- C. It is now 4.5 percent.
- D. It is now 54 percent.
- E. It rose by 2 percentage points.

### E03. Average growth over many years (Key result: average growth and the climb back)

Suppose an index rises by 60 percent in one year and falls by 10 percent the next. What average growth rate per year over the two years does equation (2) give? (one answer)

- A. 25 percent
- B. About 18.2 percent
- C. 22 percent
- D. 20 percent

### E04. The climb back after a fall (Key result: average growth and the climb back)

Suppose a stock index must rise by 300 percent to get back to its record. By how much had it fallen from the record? (one answer)

- A. About 33.3 percent
- B. About 66.7 percent
- C. 25 percent
- D. 75 percent

### E05. How the climb back grows with the fall (Model overview, What the measures tell us)

By equation (3), the rise needed to climb back grows in proportion to the fall: a fall twice as large needs a rise twice as large. (true or false)

- A. True
- B. False

### E06. Reading a ratio scale (Model overview, Step 3: why a ratio scale)

On a ratio (log) scale, a series that grows by the same percent every year is drawn as a straight line. (true or false)

- A. True
- B. False

### E07. Log changes and percent changes (Key result: from a log change to a percent change)

Suppose the 12-month change in a price index, measured as a log change, is \( \pi^{\log}_t = 30 \). What is the same change as a percent change, by equation (4)? (one answer)

- A. 35.0 percent
- B. 30.0 percent
- C. 26.2 percent
- D. 39.0 percent

### E08. Real prices (The Great Recession of 2007–2009, Figs. 1 and 4)

Suppose that over one year a nominal house price index rises by 3 percent while the consumer price index rises by 9 percent. What happens to a real house price index like the one in Fig. 1? (one answer)

- A. It rises by 3 percent, because house prices rose in dollars.
- B. It is unchanged, because a real index removes all price changes.
- C. It falls by about 5.5 percent, because houses became cheaper relative to other goods.
- D. It rises by about 12.3 percent, because both increases push prices up.

### E09. The balance sheet and leverage (Key result: the balance sheet and leverage)

Suppose a bank holds loans and securities of 520 and cash and reserves of 80. It owes 400 in deposits and 150 in short-term debt. What is its leverage ratio? (one answer)

- A. 12
- B. 11
- C. 8
- D. 0.92

### E10. Capital requirements and leverage (Balance sheets and leverage, Step 1)

Suppose regulators cap every bank's leverage ratio at 19. What is the lowest capital ratio \( E/A \) a bank may have? (one answer)

- A. 5 percent
- B. About 5.3 percent
- C. 95 percent
- D. 0.05 percent

### E11. Leverage and the owners' returns (Key result: leverage magnifies returns)

Suppose a bank's assets gain 2 percent in value, its debts do not change, and its owners' net worth rises by 30 percent. What is the bank's leverage ratio? (one answer)

- A. 15
- B. 28
- C. 14
- D. About 0.07

### E12. The cushion against a fall in asset prices (Key result: the cushion and the forced sales)

Bank X has a leverage ratio of 7 and bank Y a leverage ratio of 15. Compared with bank Y, how large a fall in the value of its assets can bank X absorb before its net worth is wiped out? (one answer)

- A. Half as large.
- B. About 2.1 times as large.
- C. Twice as large.
- D. The same, since the fall that wipes out a bank does not depend on its leverage.

### E13. Forced sales after a loss (Key result: the cushion and the forced sales)

Suppose a bank has net worth of 20 and a leverage ratio of 12. It loses 5 on its loans. It cannot raise new equity, and it wants a leverage ratio of 12 again after selling assets and repaying debt. How many assets must it sell? (one answer)

- A. 65
- B. 195
- C. 12
- D. 60

### E14. Losses at leveraged banks (Balance sheets and leverage, What the model predicts)

Suppose all of an economy's highly leveraged banks lose money on housing loans at the same time, none of them can raise new equity, and regulators require each to bring its leverage back to its old level. Which statements follow from the chapter's frameworks? (Select all that apply.) (select all that apply)

- A. Many banks selling the same assets at once can push the prices of those assets down.
- B. Further falls in asset prices create new losses, which force new sales.
- C. Once a bank has sold enough assets to restore its leverage, its losses stop affecting other banks.
- D. The banks' owners bear the losses first, because the banks' debts are promises to repay fixed amounts.
- E. The same losses would bankrupt more institutions if they were spread over many shareholders who had not borrowed.

### E15. The cost of a run (Key result: the cost of a run)

Suppose a bank holds cash and reserves of 10. Depositors withdraw 130, and the fire sales needed to pay them cost the bank 80 of net worth. What fire-sale discount \( \delta \) on its illiquid assets does equation (9) imply? (one answer)

- A. 0.4
- B. About 0.67
- C. About 0.38
- D. 0.6

### E16. The run that bankrupts a bank (Bank runs and liquidity crises, Solving the model)

Suppose a bank holds cash and reserves of 20 and has net worth of 50, and its illiquid assets would sell at a fire-sale discount of \( \delta = 0.25 \). What is the largest run it can survive, that is, the withdrawals at which the run's cost just equals its net worth? (one answer)

- A. 150
- B. 170
- C. About 37
- D. 70

### E17. Liquidity and solvency (Bank runs and liquidity crises, What the model predicts)

In the chapter's bank-run model, a bank that cannot pay all the depositors who ask for their money without selling loans at a fire-sale discount is, for that reason alone, insolvent. (true or false)

- A. True
- B. False

### E18. Comparative statics of the bank-run model (Bank runs and liquidity crises, What the model predicts)

In the chapter's bank-run model, which of these changes make a run harder to trigger, that is, raise the size of run \( W^* \) that the bank can survive? (Select all that apply.) (select all that apply)

- A. The bank's illiquid assets would sell at a larger fire-sale discount.
- B. The bank holds more cash and reserves.
- C. The bank has more equity, for example because of a higher capital requirement.
- D. The central bank stands ready to lend against the bank's illiquid assets, so the bank need not sell them in a hurry.

### E19. Interest rate spreads (Key result: the spread measures the fear of default)

Suppose the safe rate is 4 percent, and lenders believe a bank will fail within the year with probability 0.04, in which case they get nothing back. What spread over the safe rate must the bank pay, exactly, by equation (10)? (one answer)

- A. 4.00 points
- B. 4.16 points
- C. 8.33 points
- D. 4.33 points

### E20. What moves a spread (Interest rate spreads, What the model predicts)

Which statements about interest rate spreads are consistent with the chapter? (Select all that apply.) (select all that apply)

- A. If lenders dislike risk, they accept less than equation (10) gives, so the spread understates the fear of default.
- B. If lenders recover part of their money after a default, the spread is smaller for the same probability of default.
- C. When banks worry about their own funding and hoard cash, a liquidity premium can widen the spread.
- D. A higher safe rate lowers the spread for the same probability of default.

### E21. Short-run output (Key result: short-run output)

Suppose potential output is 400 and actual GDP is 392. What is short-run output \( \tilde Y \)? (one answer)

- A. +2 percent
- B. About +2.04 percent
- C. −2 percent
- D. About −2.04 percent

### E22. Growth and the output gap (Short-run output and the cost of a slump, Step 2)

Suppose short-run output is −6 percent. Potential output grows by 2 percent a year, and GDP grows by 3.5 percent a year for two years. About what is short-run output after the two years? (one answer)

- A. About −3 percent
- B. About +1 percent
- C. About −4.5 percent
- D. About −6 percent

### E23. The cumulative loss of output (Key result: the cumulative loss of output)

Suppose real GDP, as an index with its pre-slump level equal to 100, is 90, 96, 103, and 97 in four quarters, and back above 100 after that. What is the cumulative GDP loss of equation (12), in percent of one year's GDP? (one answer)

- A. 17
- B. 4.25
- C. 3.5
- D. 10

### E24. The cost of a slump (Short-run output and the cost of a slump, What it predicts)

Suppose slump A cuts output by \( d \) percent at once, after which output climbs back in a straight line over \( T \) years. Slump B cuts output by only half as much but takes three times as long to climb back. By the triangle rule \( \tfrac12 dT \), slump B costs less output in total than slump A. (true or false)

- A. True
- B. False

### E25. Measuring a slump in practice (Short-run output and the cost of a slump; Fig. 8)

Two analysts measure how deep the same country's slump was and get different numbers. Which of these can explain the difference? (Select all that apply.) (select all that apply)

- A. One uses GDP as first published, the other revised GDP.
- B. They use different estimates of potential output, which is never observed.
- C. One measures the shortfall against GDP's level before the slump, the other against potential output.
- D. One draws GDP on a ratio (log) scale in its charts, the other on an ordinary linear scale.
- E. One uses a series whose definition changed partway through the period.

### E26. Contributions to GDP growth (Key result: contributions to GDP growth)

Suppose consumption is 70 percent of GDP and falls by 1 percent, investment is 20 percent of GDP and falls by 15 percent, and imports are 15 percent of GDP and fall by 10 percent. Nothing else changes. By about how much does GDP change? (one answer)

- A. About −5.2 percent
- B. About −2.2 percent
- C. About −3.7 percent
- D. About −6.0 percent

### E27. Consumption in recessions (The components of GDP in a recession, What it predicts)

Households that base their consumption on their long-run income cut their consumption by much less than the fall in their income when they expect that fall to be temporary. (true or false)

- A. True
- B. False

### E28. The value of a year of life (Key result: the value of a year of life)

Suppose a pandemic kills 2,000 people per million, and each death costs 10 years of life. Value a statistical life at \( V = 8 \) million dollars spread evenly over \( T = 40 \) years, with no discounting. What is the value of the life-years lost per person in the population? (one answer)

- A. 4,000 dollars
- B. 2,000,000 dollars
- C. 400 dollars
- D. 40,000 dollars

### E29. Discounting and the value of a year of life (Lives lost and their value)

For a given value of a statistical life \( V \) and a given number of years ahead \( T \), discounting the future at a positive rate raises the value of one year of life. (true or false)

- A. True
- B. False

### E30. Headline and core inflation (Macroeconomic outcomes since 2007, Fig. 11)

Suppose that in some month headline inflation is 7 percent and core inflation is 4 percent. What does the gap between them show? (one answer)

- A. Food and energy prices rose by 3 percent over the year.
- B. Inflation was 3 points higher as a log change than as a percent change.
- C. Food and energy prices rose faster over the year than the other prices in the index.
- D. Food and energy make up 3 percent of the consumer price index.
