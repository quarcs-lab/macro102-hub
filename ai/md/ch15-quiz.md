# Quiz: 15. DSGE Models: The Frontier of Business Cycle Research

Interactive version: https://quarcs-lab.github.io/macro102-site/quizzes/ch15.html

Two sets. The **Practice** set below comes with the correct answers and the feedback on every option. The **Exam** set gives the questions only: its key stays in the interactive quiz (shown at 80 percent).

## Practice set (25 questions)

### P01. The building blocks of a DSGE model (Model overview, Definitions)

In the name DSGE, what does <i>general equilibrium</i> mean? (one answer)

- A. Random shocks keep hitting the economy. — That is the S, <i>stochastic</i>.
- B. Today's choices shape tomorrow's economy. — That is the D, <i>dynamic</i>: saving today becomes capital tomorrow.
- C. Prices adjust until every market clears. **(correct)** — Correct. General equilibrium means that all markets, for goods, labor, and capital, clear at once.
- D. Each market is solved on its own, with the others held fixed. — That is partial equilibrium, the shortcut the chapter takes for the labor market.

### P02. The building blocks of a DSGE model (Model overview, Definitions)

Which of these Islandian events are <i>shocks</i> in the chapter's sense, rather than frictions or goals? (Select all that apply.) (select all that apply)

- A. The Treasury raises the sales tax. **(correct)** — Correct. A change in taxes is a policy shock.
- B. Harbor Boatworks can change its prices only once a year. — This is a friction, a nominal rigidity (sticky prices): it shapes how any shock spreads.
- C. Islanders hear that new fishing grounds will open in five years. **(correct)** — Correct. This is a <b>news</b> shock: it changes what people know today about the future.
- D. Banks suddenly make credit harder to get for firms. **(correct)** — Correct. A change in financial conditions is a shock.
- E. Islanders want the highest lifetime utility. — This is the goal of an agent, the household; it is not a shock.

### P03. Real business cycles (Model overview, Real business cycles: the Solow model with TFP shocks)

The first real business cycle models took the Solow model and changed one thing: TFP becomes a variable that shocks push around. (true or false)

- A. True **(correct)** — Correct. Kydland and Prescott, and Long and Plosser, replaced the constant \( \bar A \) with a variable \( A_t \) hit by shocks; in a complete RBC model households also choose saving and hours.
- B. False — The RBC models kept the Solow model's production and capital accumulation and let TFP move with shocks.

### P04. The impulse response of a fading shock (Key result: the impulse response of a fading shock)

A shock to Islandia has persistence \( \rho = 0.8 \), and no new shocks arrive. About how much of it is left after one year (4 quarters)? (one answer)

- A. 41 percent **(correct)** — Correct. By equation (1), \( 0.8^4 \approx 0.41 \).
- B. 20 percent — The shock does not lose 20 percent of its <i>original</i> size each quarter: it keeps 80 percent of what is left, so the losses shrink.
- C. 64 percent — 64 percent is \( 0.8^2 \), what is left after two quarters.
- D. 33 percent — 33 percent is \( 0.8^5 \), one quarter too many.

### P05. The impulse response of a fading shock (Key result: the impulse response of a fading shock)

What is the half-life, in quarters, of a shock with \( \rho = 0.8 \)? (one answer)

- A. About 3.1 quarters **(correct)** — Correct. \( h = \ln 2/(-\ln 0.8) \approx 0.693/0.223 \approx 3.1 \).
- B. 2.5 quarters — 2.5 assumes the shock loses 0.2 of its original size every quarter. It keeps 80 percent of what is left, so it fades more slowly.
- C. 5 quarters — 5 is \( 1/(1 - \rho) \), not the half-life.
- D. About 0.32 quarters — This turns the ratio upside down: the half-life is \( \ln(1/2)/\ln\rho \).

### P06. The adjustment-cost rule (Model overview, The building blocks: Solving the model)

Even without adjustment costs (\( \lambda = 1 \)), the response to a fading shock is largest a few quarters after the shock. (true or false)

- A. True — With \( \lambda = 1 \), \( y_t = x_t \), and by equation (1) \( x \) is largest in the quarter of the shock. Only adjustment costs (\( \lambda &lt; 1 \)) push the peak later.
- B. False **(correct)** — Correct. With \( \lambda = 1 \) the variable equals the shock, which is largest right away and then fades.

### P07. The impulse response of a fading shock (Key result: the impulse response of a fading shock)

What does an impulse response function show? (one answer)

- A. The size of the new shock that arrives each quarter. — That is \( \varepsilon_t \). The impulse response follows what happens after one push.
- B. The correlation between a shock and GDP in the data. — An impulse response is a path over time in a model, not a correlation.
- C. How a variable's long-run trend changes when policy changes. — An impulse response follows short-run movements away from the normal level after a shock.
- D. The path of a variable, quarter by quarter, after one push from a shock. **(correct)** — Correct. The sequence \( x_t, x_{t+1}, x_{t+2}, \dots \) after a single shock is the impulse response.

### P08. TFP growth as a Solow residual (Key result: TFP growth as a Solow residual)

In a year when Islandia's output grows by 3 percent, its capital by 3 percent, and its hours by 1.5 percent, what is TFP growth by equation (3)? (one answer)

- A. −1.5 percent — Capital and hours enter with the weights 1/3 and 2/3, their shares of income, not with weight one.
- B. 1 percent **(correct)** — Correct. \( g_A = 3 - \tfrac{1}{3} \times 3 - \tfrac{2}{3} \times 1.5 = 3 - 1 - 1 = 1 \) percent.
- C. 0.5 percent — The weights are swapped: capital gets 1/3 and labor 2/3.
- D. 2 percent — Hours grew too, and their contribution, \( \tfrac{2}{3} \times 1.5 = 1 \), must also be subtracted.

### P09. What the raw residual measures (Key result: what the raw residual measures; Fig. 1)

In a bad year Islandia's output falls by 1 percent, its capital grows by 3 percent, and its hours fall by 3 percent, so the raw Solow residual is 0. Utilization fell by 1.5 percent that year. What was true TFP growth? (one answer)

- A. 0 percent — 0 is the raw residual. By equation (4), it also contains the fall in utilization.
- B. −1.5 percent — This adds utilization to the residual. The raw residual equals true TFP growth <i>plus</i> utilization growth, so subtract it.
- C. 1.5 percent **(correct)** — Correct. By equation (4), \( g_A = 0 - (-1.5) = 1.5 \) percent: TFP rose, so this slump was not caused by a fall in TFP.
- D. 0.5 percent — 0.5 subtracts utilization from output growth and leaves out capital and hours; start from the raw residual.

### P10. What the raw residual measures (Key result: what the raw residual measures; Fig. 1)

Which statements about measuring TFP are correct? (Select all that apply.) (select all that apply)

- A. TFP growth is the part of output growth that the growth of capital and labor cannot account for. **(correct)** — Correct. That is why it is called the Solow residual (equation 3).
- B. A fall in measured TFP requires that people forget how to produce, for example how to build boats. — A clumsy regulation or a trade disruption can lower TFP, which measures how well the inputs are used.
- C. Equation (3) weights capital growth by 1/3 and hours growth by 2/3, their shares of income. **(correct)** — Correct. These are the exponents of the production function (2), which are capital's and labor's shares of income.
- D. Equation (3) assumes that utilization falls in recessions. — Equation (3) assumes the opposite: that workers and machines are used equally hard in every year.
- E. Utilization-adjusted TFP growth is the raw residual plus utilization growth. — By equation (4), the raw residual already <i>contains</i> utilization growth, so the adjustment subtracts it.

### P11. Real business cycles (Model overview, Real business cycles: the Solow model with TFP shocks)

In the RBC model, a persistent TFP shock raises output at its peak by exactly as much as the shock itself, no more. (true or false)

- A. True — Capital accumulation adds to the direct effect: higher output brings more investment, so capital rises in the following quarters and lifts output on top of TFP.
- B. False **(correct)** — Correct. The peak exceeds the shock, because the extra output is partly invested and the new capital raises output again (step 3).

### P12. Labor demand (Key result: the two curves of the labor market)

Why does Harbor Boatworks' labor demand curve, equation (5), slope down? (one answer)

- A. Because a higher wage makes islanders want to work less. — That describes labor supply, which in fact slopes up: islanders work more at a higher wage.
- B. Because the sales tax takes a larger share of revenue when more workers are hired. — The tax takes the same share \( \tau \) at every level of employment.
- C. Because consumption falls as employment rises. — In this block consumption \( c \) is taken as given, and it does not enter labor demand.
- D. Because of diminishing returns: each extra worker adds less output than the last. **(correct)** — Correct. The marginal product of labor, \( \tfrac{2}{3}\bar A K^{1/3}/L^{1/3} \), falls as \( L \) rises, so firms hire more only at a lower wage.

### P13. Labor supply (Key result: the two curves of the labor market)

In the labor supply curve \( L^s = \bar\ell\,w/c \), why do islanders who consume more work fewer hours at the same wage? (one answer)

- A. Because they must pay more taxes on their consumption. — The only tax here, \( \tau \), is paid by the firm on its sales revenue and enters labor demand; the answer lies in the household's utility.
- B. Because an extra unit of income is worth less to them, so the lost free time wins sooner. **(correct)** — Correct. The gain from an extra hour is the wage valued at the marginal utility of consumption, \( 1/c \), which is lower when \( c \) is higher.
- C. Because firms pay a lower wage to workers who consume more. — The wage is the same for everyone; it is the value of that wage to the islander that changes.
- D. Because a higher \( c \) lowers the scale \( \bar\ell \) of labor supply. — \( \bar\ell \) is a fixed parameter; consumption enters through \( w/c \).

### P14. Equilibrium employment and the real wage (Key result: equilibrium employment and the real wage)

Islanders become more willing to work: \( \bar\ell \) rises from 0.9 to 1.2, with \( \bar A = 1 \), \( K = 1 \), \( c = 0.6 \), and no tax. What is equilibrium employment \( L^* \)? (one answer)

- A. 1.33 — 1.33 is the bracket of equation (7), \( \tfrac{2}{3} \times 1.2/0.6 \); it must still be raised to the power 3/4.
- B. 1.24 **(correct)** — Correct. \( L^* = (\tfrac{2}{3} \times 1.2/0.6)^{3/4} = (4/3)^{3/4} \approx 1.24 \), and the wage falls to \( 0.6 \times 1.24/1.2 \approx 0.62 \).
- C. 1.07 — 1.07 is \( (4/3)^{1/4} \); the power in equation (7) is 3/4.
- D. 1.2 — 1.2 is \( \bar\ell \) itself. Islanders supply exactly \( \bar\ell \) hours only when \( w = c \); solve equation (7) instead.

### P15. Comparative statics of the labor market (Model overview, The labor market: What the model predicts)

Islandia's TFP rises by 2 percent for one quarter, with consumption unchanged. By about how much does output rise? (one answer)

- A. 3 percent **(correct)** — Correct. The elasticity of output with respect to TFP is 3/2: 2 percent directly, plus \( \tfrac{2}{3} \times 1.5 = 1 \) percent from the extra hours.
- B. 2 percent — 2 percent is the direct effect with hours fixed. Hours rise too, by about 1.5 percent, and add to output.
- C. 1.5 percent — 1.5 percent is the rise in employment (elasticity 3/4), not in output.
- D. 4 percent — The elasticity of output is 3/2, not 2.

### P16. Real shocks in the labor market (Real shocks: productivity, taxes and government purchases; Figs. 3–5)

A 20 percent sales tax lowers employment by less than a 20 percent fall in TFP does, because the tax leaves technology unchanged. (true or false)

- A. True — In equation (7), \( \tau \) and \( \bar A \) enter only through the product \( (1-\tau)\bar A \). Both shocks cut it from 1 to 0.8, so employment and the wage end at the same point.
- B. False **(correct)** — Correct. Both shocks shift labor demand down by the same amount, so they lead to the same \( L^* \approx 0.85 \) and \( w^* \approx 0.56 \).

### P17. Real shocks in the labor market (Real shocks: productivity, taxes and government purchases; Figs. 3–5)

The Islandia Treasury permanently raises its purchases by 0.05, so consumption falls from 0.6 to 0.55 (baseline: \( \bar A = 1 \), \( K = 1 \), \( \bar\ell = 0.9 \), and no tax). What is the new employment \( L^* \)? (one answer)

- A. 0.94 — 0.94 is \( (0.55/0.6)^{3/4} \): the ratio is upside down. Lower consumption <i>raises</i> labor supply.
- B. 1.09 — 1.09 is \( 0.6/0.55 \) without the power 3/4 of equation (7).
- C. 1.07 **(correct)** — Correct. Only \( c \) changes, so \( L^* = (0.6/0.55)^{3/4} \approx 1.067 \). The wage falls to about 0.652.
- D. 1.00 — Government purchases appear in neither curve, but they lower consumption, which shifts labor supply.

### P18. Comparative statics of the labor market (Model overview, The labor market: What the model predicts)

Which statements about the curves of Islandia's labor market are correct? (Select all that apply.) (select all that apply)

- A. A rise in government purchases shifts labor demand up, because the government buys more output. — Purchases appear in neither curve. They work through consumption, which is in labor supply.
- B. A temporary fall in TFP shifts labor demand down and leaves labor supply in place. **(correct)** — Correct. \( \bar A \) appears only in labor demand, and a temporary shock barely changes consumption.
- C. A new sales tax shifts labor supply to the left, because islanders keep less of what they earn. — The sales tax is in labor demand, equation (5): it lowers the after-tax marginal product.
- D. Higher consumption shifts labor supply up and to the left. **(correct)** — Correct. Richer islanders want more leisure, so they work less at any wage.
- E. A higher \( \bar\ell \) shifts labor supply down and to the right. **(correct)** — Correct. \( \bar\ell \) enters \( L^s = \bar\ell w/c \) like \( 1/c \): islanders offer more hours at any wage.

### P19. Comparative statics of the labor market (Model overview, The labor market: What the model predicts)

A permanent rise in TFP raises \( \bar A \) by 10 percent, and consumption rises by 10 percent too. What happens to employment and the real wage? (one answer)

- A. Employment and the real wage both rise by about 7.5 percent. — That is the effect of \( \bar A \) alone. Higher consumption also shifts labor supply up and to the left.
- B. Employment falls by about 7.5 percent, and the real wage rises by about 2.5 percent. — That is the effect of the rise in consumption alone. Labor demand shifts up too.
- C. Employment rises by 10 percent, and the real wage is unchanged. — The two shifts cancel for employment, not for the wage: \( w^* = cL^*/\bar\ell \) rises with \( c \).
- D. Employment is unchanged, and the real wage rises by 10 percent. **(correct)** — Correct. \( \bar A \) and \( c \) enter equation (7) only as the ratio \( \bar A/c \), which is unchanged; the wage \( cL^*/\bar\ell \) rises with \( c \).

### P20. Employment with a sticky wage (Key result: employment with a sticky wage; Figs. 6–7)

The nominal wage stays at \( \bar W = 0.75 \), but the Bank of Islandia's expansion lifts the price level from 1 to \( P = 1.1 \). Employment was about 0.70 at \( P = 1 \). What is employment now? (one answer)

- A. About 0.77 — 0.77 raises employment in proportion to the price level. Along labor demand, employment has an elasticity of 3 with respect to \( P \).
- B. About 0.70 — The higher price level lowers the real wage \( \bar W/P \), so firms hire more.
- C. About 1.02 — About 1.02 is what islanders would like to supply. The real wage is still above \( w^* \), so firms are the short side and decide.
- D. About 0.93 **(correct)** — Correct. Employment rises by the factor \( 1.1^3 = 1.331 \), from about 0.70 to about 0.935, and unemployment falls to about 0.088.

### P21. Employment with a sticky wage (Key result: employment with a sticky wage; Figs. 6–7)

The nominal wage is stuck at a level that puts the real wage above the market-clearing \( w^* \). Which statement describes the labor market? (one answer)

- A. Firms are the short side, and the gap \( L^s - L^d \) is involuntary unemployment. **(correct)** — Correct. At a wage above \( w^* \), islanders offer more hours than firms want, and trade is voluntary, so firms decide (equation 8).
- B. Islanders are the short side, and firms cannot find all the workers they want. — That happens when the stuck real wage is <i>below</i> \( w^* \).
- C. The market clears, because the nominal wage adjusts to the price level at once. — A sticky nominal wage does not adjust at once; that is what makes it sticky.
- D. Employment is set by labor supply, so everyone who wants to work finds a job. — Trade needs both sides. Above \( w^* \), firms want fewer hours than islanders offer.

### P22. Employment with sticky prices (Key result: employment with sticky prices; Fig. 8)

With sticky prices, spending on Islandia's output rises by 15 percent, from \( Y_0 = 1 \) to \( Y' = 1.15 \) (with \( \bar A = K = 1 \), \( c = 0.6 \), and \( \bar\ell = 0.9 \)). What is the new real wage? (one answer)

- A. About 0.67 — The wage is not in labor demand here, but it still has to rise to attract the extra hours: it lies on the supply curve.
- B. About 0.82 **(correct)** — Correct. Employment rises to \( 1.15^{3/2} \approx 1.23 \), and on the supply curve \( w = 0.6 \times 1.23/0.9 \approx 0.82 \).
- C. About 0.77 — This puts \( L = Y' = 1.15 \) into the supply curve. Equation (9) gives \( L = (Y')^{3/2} \).
- D. About 0.88 — This uses \( L = (Y')^2 \); equation (9) has the power 3/2.

### P23. Employment with sticky prices (Key result: employment with sticky prices; Fig. 8)

With sticky prices and output demanded fixed at \( Y = 1 \), a 10 percent rise in Islandia's TFP lowers employment by about 13 percent. (true or false)

- A. True **(correct)** — Correct. By equation (9), \( L = (1/1.1)^{3/2} \approx 0.867 \): the firm makes the same output with fewer hours.
- B. False — With sticky prices, demand sets output. More productive workers can fill the same orders with fewer hours: \( L = (1/1.1)^{3/2} \approx 0.867 \).

### P24. Good news about the future (Good news about the future; Figs. 9–10)

With sticky prices, Islandia's government purchases fall for a while. Islanders expect lower taxes, so consumption rises from 0.6 to 0.65, but total demand falls to \( Y' = 0.95 \). Which statements are correct? (Select all that apply.) (select all that apply)

- A. With sticky prices, the nominal wage is stuck too. — With sticky prices the price of output is stuck; the nominal wage is flexible and moves to the supply curve.
- B. Employment falls. **(correct)** — Correct. By equation (9), \( L = 0.95^{3/2} \approx 0.93 \).
- C. Labor supply shifts up and to the left. **(correct)** — Correct. Higher consumption makes islanders work less at any wage.
- D. The real wage rises by about 10 percent. — The two shifts pull the wage in opposite directions: \( w = 0.65 \times 0.926/0.9 \approx 0.669 \), almost unchanged.
- E. The vertical labor demand curve shifts left. **(correct)** — Correct. Firms need fewer hours to produce the smaller output demanded.

### P25. Employment with sticky prices (Key result: employment with sticky prices; Fig. 8)

Why is labor demand a vertical line in the labor-market diagram when prices are sticky? (one answer)

- A. Because firms pay the same nominal wage whatever happens. — With sticky prices, the nominal wage is flexible; it is the price of output that is stuck.
- B. Because workers supply the same hours at every wage. — That would make labor <i>supply</i> vertical; labor supply still slopes up.
- C. Because firms meet demand at posted prices, so output alone sets the hours they need. **(correct)** — Correct. Equation (9) gives \( L \) from \( Y \), \( \bar A \), and \( K \) alone: the wage does not appear.
- D. Because the marginal product of labor is constant with sticky prices. — The production function, and its diminishing returns, do not change; what changes is that demand sets output.

## Exam set (25 questions)

### E01. The building blocks of a DSGE model (Model overview, Definitions)

What is a <i>representative agent</i> model? (one answer)

- A. A model in which every risk, such as losing one's job, can be insured.
- B. A model in which one household stands in for all households.
- C. A model in which the government and the central bank follow a policy rule.
- D. A model that keeps track of how households differ, for example in their wealth.

### E02. The building blocks of a DSGE model (Model overview, Definitions)

Which of these are <i>frictions</i>, in the chapter's sense, rather than shocks? (Select all that apply.) (select all that apply)

- A. Changing the capital stock a lot, and quickly, is costly.
- B. Insurance against losing one's job is missing.
- C. The price of oil falls suddenly.
- D. Households differ in the lowest wage at which they would take a job.
- E. The central bank cuts its rate by more than its rule prescribes.

### E03. Real business cycles (Model overview, Real business cycles: the Solow model with TFP shocks)

Once other shocks and frictions such as sticky prices were added, the method of real business cycle models was dropped. (true or false)

- A. True
- B. False

### E04. The impulse response of a fading shock (Key result: the impulse response of a fading shock)

A shock has persistence \( \rho = 0.85 \), and no new shocks arrive. About how much of it is left 3 quarters after it hits? (one answer)

- A. 55 percent
- B. 72 percent
- C. 52 percent
- D. 61 percent

### E05. The impulse response of a fading shock (Key result: the impulse response of a fading shock)

Suppose a shock loses half of its size in 6 quarters. What is its persistence \( \rho \) per quarter? (one answer)

- A. About 0.92
- B. About 0.83
- C. About 0.016
- D. About 0.89

### E06. The adjustment-cost rule (Model overview, The building blocks: Solving the model)

In the rule \( y_t = y_{t-1} + \lambda(x_t - y_{t-1}) \) with \( 0 &lt; \lambda &lt; 1 \), if the fading target \( x_t \) has started to fall but is still above \( y_{t-1} \), then \( y_t \) falls too. (true or false)

- A. True
- B. False

### E07. Estimated DSGE models (Model overview, The building blocks: What the model predicts)

What do estimated DSGE models such as the Smets–Wouters model mainly report? (one answer)

- A. Impulse responses: how far, and for how long, each variable moves after each kind of shock.
- B. Closed-form formulas for every variable, found with pencil and paper as in the labor-market block.
- C. Long-run growth rates of output per person, set by the saving rate as in the Solow model.
- D. The dates of past recessions, found from the quarters in which GDP fell.

### E08. TFP growth as a Solow residual (Key result: TFP growth as a Solow residual)

Suppose that in one year output grows by 2.4 percent, capital by 1.8 percent, and hours by 0.6 percent. What is TFP growth by equation (3)? (one answer)

- A. 0 percent
- B. 1.0 percent
- C. 1.4 percent
- D. 1.8 percent

### E09. What the raw residual measures (Key result: what the raw residual measures; Fig. 1)

Suppose that in a recession year output falls by 2 percent, capital grows by 1.5 percent, and hours fall by 3 percent, while true TFP grows by 1.7 percent. By how much did utilization change? (one answer)

- A. 1.2 percent
- B. −0.5 percent
- C. −2.2 percent
- D. −3.7 percent

### E10. What the raw residual measures (Key result: what the raw residual measures; Fig. 1)

Which statements about the raw Solow residual and true TFP growth are correct? (Select all that apply.) (select all that apply)

- A. If utilization falls in a recession while true TFP is unchanged, the raw residual stays unchanged as well.
- B. Fernald's utilization-adjusted series aims to measure true TFP growth rather than the raw residual.
- C. A strong correlation between GDP growth and the raw residual does not by itself show that TFP shocks cause recessions.
- D. TFP growth from plain growth accounting, as in the Penn World Table, also contains utilization growth.

### E11. Real business cycles (Model overview, Real business cycles: the Solow model with TFP shocks)

In the RBC model, a persistent TFP shock lifts output only while TFP itself is above normal: once TFP is (almost) back to normal, so is output. (true or false)

- A. True
- B. False

### E12. Labor demand (Key result: the two curves of the labor market)

Suppose \( \bar A = 1 \), \( K = 1 \), and a sales tax \( \tau = 0.15 \). At employment \( L = 1 \), what real wage lies on the labor demand curve? (one answer)

- A. About 0.67
- B. About 0.57
- C. 0.85
- D. About 0.10

### E13. Labor supply (Key result: the two curves of the labor market)

Suppose \( \bar\ell = 0.9 \), consumption is \( c = 0.5 \), and the real wage is \( w = 0.8 \). How many hours do islanders supply by equation (6)? (one answer)

- A. 1.44
- B. 0.56
- C. 0.36
- D. 1.6

### E14. Equilibrium employment and the real wage (Key result: equilibrium employment and the real wage)

Suppose \( \bar A = 1 \), \( K = 1 \), \( \bar\ell = 1.2 \), \( c = 0.5 \), and no tax. What is equilibrium employment \( L^* \)? (one answer)

- A. 1.6
- B. About 1.26
- C. About 0.59
- D. About 1.42

### E15. Comparative statics of the labor market (Model overview, The labor market: What the model predicts)

Suppose islanders become more willing to work: \( \bar\ell \) rises by 16 percent, with consumption unchanged and flexible prices. By about how much does output rise? (one answer)

- A. About 12 percent
- B. About 8 percent
- C. 16 percent
- D. 24 percent

### E16. Real shocks in the labor market (Real shocks: productivity, taxes and government purchases; Figs. 3–5)

With flexible prices, and with output given by \( Y = \bar AK^{1/3}L^{2/3} \) (the sales tax does not enter it), a new sales tax raises output per hour, \( Y/L \). (true or false)

- A. True
- B. False

### E17. Real shocks in the labor market (Real shocks: productivity, taxes and government purchases; Figs. 3–5)

Suppose a permanent rise in government purchases cuts consumption from 0.6 to 0.48, with \( \bar A = 1 \), \( K = 1 \), \( \bar\ell = 0.9 \), and no tax. What is the new real wage? (one answer)

- A. About 0.63
- B. About 0.67
- C. About 0.53
- D. About 0.79

### E18. Comparative statics of the labor market (Model overview, The labor market: What the model predicts)

In this chapter's labor market, which of these shocks move employment and the real wage in the <i>same</i> direction? (Select all that apply.) (select all that apply)

- A. A cut in the sales tax, with flexible prices.
- B. A fall in government purchases that raises consumption, with flexible prices.
- C. A fall in islanders' willingness to work \( \bar\ell \), with flexible prices.
- D. A monetary contraction, with sticky prices.

### E19. Comparative statics of the labor market (Model overview, The labor market: What the model predicts)

Suppose a permanent rise in TFP raises \( \bar A \) by 10 percent, and consumption rises by 5 percent. By about how much does employment change? (one answer)

- A. It rises by about 3.6 percent.
- B. It rises by about 7.5 percent.
- C. It does not change.
- D. It rises by about 5 percent.

### E20. Employment with a sticky wage (Key result: employment with a sticky wage; Figs. 6–7)

Suppose the nominal wage is stuck at \( \bar W = 0.8 \), the price level is \( P = 1 \), and otherwise the baseline holds (\( \bar A = K = 1 \), \( \bar\ell = 0.9 \), and \( c = 0.6 \)). How large is involuntary unemployment, \( L^s - L^d \)? (one answer)

- A. About 0.37
- B. About 0.20
- C. About 0.62
- D. 0

### E21. Employment with a sticky wage (Key result: employment with a sticky wage; Figs. 6–7)

Suppose the nominal wage is stuck, and the real wage is above the market-clearing \( w^* \) both before and after a monetary expansion that raises the price level by 4 percent. By what factor does employment rise? (one answer)

- A. 1.04
- B. About 1.06
- C. About 1.013
- D. About 1.125

### E22. Employment with sticky prices (Key result: employment with sticky prices; Fig. 8)

Suppose prices are sticky, \( \bar A = K = 1 \), and a monetary expansion raises the output demanded from 1 to 1.08. What is employment now? (one answer)

- A. 1.08
- B. About 1.12
- C. About 1.05
- D. About 1.17

### E23. Employment with a sticky wage (Key result: employment with a sticky wage; Figs. 6–7)

After a monetary expansion with a sticky nominal wage, once the nominal wage catches up with the higher price level, employment returns to its market-clearing level. (true or false)

- A. True
- B. False

### E24. Good news about the future (Good news about the future; Figs. 9–10)

Islanders learn that a discovery will make the economy more productive in a few years, and they raise their consumption today. Nothing about production changes yet. Which statements are correct? (Select all that apply.) (select all that apply)

- A. With flexible prices, employment falls today.
- B. With flexible prices, labor demand shifts up today.
- C. With flexible prices, the real wage falls today.
- D. With sticky prices, employment rises today.
- E. Today's effect works entirely through consumption.

### E25. Sticky wages and sticky prices compared (Model overview, New Keynesian additions: What the model predicts)

Why does the chapter conclude that sticky wages alone fall short as an account of how monetary policy moves the economy? (one answer)

- A. Because with a stuck nominal wage, a monetary expansion lowers employment, while in actual booms employment rises.
- B. Because with a stuck nominal wage, the labor market still clears, so money tends to change prices but not employment.
- C. Because with a stuck nominal wage, employment rises only as the real wage falls, while in booms the two tend to rise together.
- D. Because with a stuck nominal wage, involuntary unemployment cannot arise, while in actual recessions many people cannot find a job.
