# Lecture slides: I. The DSGE Model of Smets and Wouters

The deck: https://quarcs-lab.github.io/macro102-site/slides/appI/

## In 1981 the interest rate was at its highest, and output was lowest a year and a half later

[6 quarters]
[United States: from the highest interest rate of the central bank (19.1 percent, June 1981) to the lowest output (7.3 percent below potential, end of 1982)]

[When output was lowest, the interest rate was already back at 9 percent. Why does an economy answer so late?]

Ask the room first: the central bank raises its interest rate today. When does output feel it most: this month, in half a year, or later? Collect two or three answers, and leave them on the board.

Then show the number. The interest rate is the federal funds rate, average of the month: 19.1 percent in June 1981, the highest number since the data begin in 1960, and 8.95 percent in December 1982. Short-run output is GDP compared with the potential GDP of the Congressional Budget Office: minus 2.0 percent in the second quarter of 1981, and minus 7.3 percent in the fourth quarter of 1982, the lowest number between 1970 and 2019. Library pymacro102, functions policy_interest_rate and short_run_output.

Two events after each other are not a proof. The class builds a model that gives a reason for the delay, and comes back to 1981 before the end.

## Four questions for today

- **The model.** What do households, firms, and the central bank do in it?
- **Solving and checking.** How do we know that a solution is right?
- **Three shocks.** What do a higher interest rate, better technology, and public spending do?
- **Frictions.** Which part of the model causes which pattern?

The four acts are the four branches of the mind map on the title slide. A closing block follows: a Devil's advocate, the common errors, where to go further, and the takeaways.

How the deck works:
- Violet slides are the questions of the class notebook: predict, test, explain.
- COMMON MISTAKE (red) and IN FACT (green).
- Five figures are live: a menu over the seven shocks, and four sliders. They are for home.

Chapter 15 showed five charts of an estimated model and did not compute them. Appendix I computes them again with the package Snowdrop. The code is on slides for home, and in the appendix (Sections I.2, I.4, and I.5).

From Appendix H the class needs three ideas: a model file lists the equations, solving gives decision rules, and a residual says how far an equation is from holding. Chapters 11 to 13 have the IS curve, the Phillips curve, and the policy rule. Chapter 15 has the first DSGE models.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/appI/appI-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/appI-the-dsge-model-of-smets-and-wouters.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/appI/appI-class-notebook.ipynb", "sections": {"I.1": ["From Chapter 15 to an estimated model", "i.1-from-chapter-15-to-an-estimated-model"], "I.2": ["Setup", "i.2-setup"], "I.3": ["The model, equation by equation", "i.3-the-model-equation-by-equation"], "I.4": ["Reading the model file with care", "i.4-reading-the-model-file-with-care"], "I.5": ["Solving the model", "i.5-solving-the-model-and-the-impulse-response-function"], "I.6": ["A monetary policy shock", "i.6-a-monetary-policy-shock"], "I.7": ["A TFP shock", "i.7-a-tfp-shock"], "I.8": ["A rise in government purchases", "i.8-a-rise-in-government-purchases"], "I.9": ["A financial friction shock", "i.9-a-financial-friction-shock"], "I.10": ["The shocks that Chapter 15 does not show", "i.10-the-shocks-that-chapter-15-does-not-show"], "I.11": ["Which frictions matter? Experiments", "i.11-which-frictions-matter-experiments"], "I.12": ["The numbers of the file, and the corrected equation", "i.12-the-files-own-numbers-and-the-corrected-equation"], "I.13": ["Go further", "i.13-go-further"], "I.14": ["Concluding remarks", "i.14-concluding-remarks"]}};

## Chapter 15 showed five charts of an estimated model, and we compute them again

[−0.20, then −0.35]
[GDP in percent after a rise of the interest rate by 1 point: at once, and a year later. The textbook of Jones (2024) shows about −0.2 and −0.33.]

[This appendix solves the model of Smets and Wouters in Python. For the right answer we need a solver that works, a model file that we read with care, and the right units.]

For home. The five charts of Chapter 15 come from a model with 14 equations, 7 shocks, and 36 estimated parameters. The chapter did not compute them.

The numbers are from Section I.6 of the appendix: −0.195 percent in the first quarter, and −0.354 percent in quarter 4. The numbers of the textbook are read off its chart.

## The tools come from Appendix H, and the model is new

### From Appendix H
- a **model file**: names, equations, and values
- **solving**: to find the decision rules
- Snowdrop: `importModel`, `run`, `checkSolution`
- the habit to check every result

### New in Appendix I
- a research model with **14 equations** and **7 shocks**
- a model file that differs from its paper
- a solver that gives a **wrong** answer
- **units** of shocks that we must translate

For home. The models of Appendix H had at most four equations. This one has 37 lines in its file: 13 for the economy with sticky prices, 11 for the flexible copy, 9 for the shocks, and 4 for growth rates.

## Setup: a fixed version of Snowdrop, and the model file inside it

For home. The class notebook does not need this: only the appendix solves the full model.

The install is the one of Appendix H: a fixed version, without the old limits on NumPy and SciPy. It takes about 20 seconds. The address is split in two lines here, to fit on the slide.

The model file is in the folder of the COVID-19 examples of the package. This explains why its numbers differ from the paper (the end of Act I).

# The model, read with care

[Act I]

## Smets and Wouters put the pieces of Chapter 15 into one estimated model

**Households**

have **habits**: they compare consumption with the last quarter. Their wages are **sticky**.

**Firms**

have **sticky** prices. Fast changes of investment are costly.

**Central bank**

follows a **Taylor rule**: it answers inflation and the output gap

**Seven shocks**

for example technology (TFP), public purchases, and monetary policy

[14 equations, 7 shocks. The numbers were estimated with data of the United States from 1966 to 2004.]

DSGE means dynamic stochastic general equilibrium: a model of many quarters, with shocks, in which all markets fit together. A friction is anything that stops prices, wages, or people from adjusting at once. Not on the slide: firms choose how hard they run their capital (utilization), and the other shocks are the risk premium, the efficiency of investment, and the markups of prices and wages.

Chapter 15 answered one question at a time: TFP in a Solow model, a labor market with labor supply and demand, sticky wages, sticky prices. Each piece took "consumption as given". Smets and Wouters (2007) put everything in one system, building on Christiano, Eichenbaum and Evans (2005).

The seven observed series: growth of GDP, consumption, investment and the real wage; hours worked; inflation; the federal funds rate.

We do not re-estimate. We take their posterior mode (Table 1 of the paper) and study what the model says. "Estimated" matters for the interpretation: every friction's strength was chosen by the data, not by the modeler.

## Every variable is a percent deviation from the growth path

- $y_t = 0.5$: GDP is **0.5 percent above its trend** in quarter $t$.
- Inflation $\pi_t$ and the interest rate $r_t$: percentage points **per quarter**. Times 4, they are yearly rates.
- $E_t x_{t+1}$: what people expect today for the next quarter. They use the model itself for this forecast.
- Each equation is a **weighted average** of a few variables. So the model is linear: two effects add up.

The equations are approximations around the growth path, with the growth rules of Appendix C.5. This is why they are linear.

This is the single most important convention of the deck: units. Every response we compute is a percent deviation from trend, and the two rates are quarterly in the model. We report them × 4, as the textbook does. Act II comes back to this: a factor of 4 is the most common mistake when comparing responses.

The log-linear equations are what you get from the households' and firms' optimality conditions (Chapter 15's labor supply and labor demand are two of them) after a first-order approximation. The deck does not derive them: Section I.13 of the appendix says where to find the derivations.

## How to read an impulse response

- An **impulse response**: the path of one variable after one shock, compared with the path without it.
- **Horizontal:** quarters. The shock comes once, in quarter 1.
- **Vertical:** the difference in percent, or in points for rates.
- **Zero:** no effect.

[Read three things: the sign, the quarter of the largest effect, and how long it lasts.]

Chapter 15 introduced impulse responses; this slide fixes the reading routine for the rest of the deck. Ask students to apply it out loud on the first chart of Act III.

A frequent confusion: the vertical axis is not the level of GDP but its deviation from the no-shock path. "−0.35" means GDP is 0.35 percent lower than it would otherwise have been, not that GDP growth is −0.35 percent.

## The main parameters, with the estimates of Smets and Wouters

| Symbol | Meaning | File name | Estimate |
|-------------|-----------------------------------------------------------------|---------------------|------------------|
| $\varphi$ | investment adjustment cost | `csadjcost` | 5.49 |
| $\sigma_c$ | risk aversion ($1/\sigma_c$: intertemporal substitution) | `csigma` | 1.40 |
| $h$ | habit: weight of the consumption of the last quarter | `chabb` | 0.71 |
| $\xi_w$, $\xi_p$ | share of wages / prices that stay the same in a quarter | `cprobw`, `cprobp` | 0.74, 0.66 |
| $\sigma_l$ | inverse Frisch elasticity of labor supply | `csigl` | 1.92 |
| $\iota_w$, $\iota_p$ | indexation of wages / prices to past inflation | `cindw`, `cindp` | 0.59, 0.23 |
| $\psi$ | cost of changing utilization (0 to 1) | `czcap` | 0.55 |
| $\Phi$ | fixed costs: 1 + their share of output | `cfc` | 1.61 |
| $r_\pi$, $r_y$, $r_{\Delta y}$ | Taylor rule: inflation, output gap, its change | `crpi`, `cry`, `crdy` | 2.03, 0.08, 0.22 |
| $\rho$ | interest-rate smoothing | `crr` | 0.82 |
| $\alpha$ | capital share | `calfa` | 0.19 |

The table to keep open during Act I. Each equation that follows uses a few of these.

Also fixed rather than estimated: depreciation δ = 0.025 per quarter (ctou), the wage markup λw = 1.5, government purchases at 18 percent of GDP, and the curvature of goods and labor markets εp = εw = 10. Trend growth γ̄ = 0.43 percent a quarter (1.73 percent a year), and β̄ = 0.16 for the discount factor.

Quick reading of the Calvo numbers: ξp = 0.66 means two thirds of prices are not reset in a given quarter, so a price lasts 1/(1 − 0.66) ≈ 3 quarters on average. Wages last about 4 quarters.

## Five blocks hold the fourteen equations

| Block | What it decides | Where you know it from |
|:------------------|:-------------------------------------------|:---------------------------------|
| Demand | how GDP is spent | $Y = C + I + G$; consumption (Ch. 16) |
| Supply | how GDP is produced | production function (Ch. 4) |
| Prices | inflation | Phillips curve (Ch. 12), sticky prices |
| Wages | the real wage | labor supply, sticky wages (Ch. 15) |
| Policy | the interest rate | the policy rule (Ch. 12) |

[Today we read three equations: consumption, inflation, and the rule. The appendix has all fourteen.]

The map of Act I and the first branch of the mind map ("14 equations in 5 blocks"). Read each row: the block, what it decides, and where students met the idea before. The equations: demand has the resource constraint, consumption, investment, and the value of capital; supply has production, utilization, capital, and the demand for capital; prices have marginal cost and the Phillips curve; wages have the marginal rate of substitution and the wage Phillips curve; policy has the Taylor rule. In addition there are seven shock processes, and a copy of the economy with flexible prices that measures potential output.

The file has 37 equations in all: 13 for the sticky economy (it plugs the wage markup into the wage equation, so the paper's 14 become 13 lines), 11 for the flexible copy, 9 for the shock processes and 4 that define growth rates. Snowdrop solves them all at once.

## Demand (1): GDP is consumption, investment, purchases, and the cost of running capital harder

$$y_t = c_y\,c_t + i_y\,i_t + z_y\,z_t + \varepsilon^g_t \tag{I.1}$$

- This is $Y = C + I + G$ in percent. The weight of each part is its **share of GDP**: $c_y \approx 0.65$ and $i_y \approx 0.17$.
- $z_y z_t$: what it costs to run capital harder.
- $\varepsilon^g_t$: public purchases, in **percent of GDP**.

Students know this identity from Chapter 2. The only new term is the cost of utilization: running machines harder uses up resources.

The shares come from the model's steady state, which Snowdrop computes from the deep parameters when it reads the file: ccy = 0.6469, ciy = 0.1731 (printed in the appendix, I.4). Close to U.S. data.

Units of g: a shock of 1 means purchases rise by 1 percent of GDP, about 5.5 percent of purchases themselves (purchases are 18 percent of GDP). That matters in Act III, when we compute the multiplier.

## Demand (2): consumption depends on the last quarter, the next quarter, and the real rate

$$c_t = \underbrace{0.415}_{c_1}\,c_{t-1} + \underbrace{0.585}_{1-c_1}\,E_t c_{t+1} - \underbrace{0.122}_{c_3}\,(r_t - E_t\pi_{t+1}) + \ldots \tag{I.2}$$

- $c_{t-1}$: **habits**. People compare with the last quarter.
- $E_t c_{t+1}$: people look ahead, as in Chapter 16.
- $r_t - E_t\pi_{t+1}$: the **real** interest rate. When it is high, saving is more attractive.

[Two small terms are left out here: hours of work, and the risk premium of a financial crisis.]

The full equation has two more terms: c2 times (hours today less expected hours), and the risk premium εb, which is added to the real rate. The weights come from the deep parameters: c1 = (h/γ)/(1 + h/γ) = 0.415 and c3 = (1 − h/γ)/(σc (1 + h/γ)) = 0.122, with habit h = 0.71, σc = 1.40, and trend growth γ = 1.0043.

Do not say yet what habits do to the path of consumption: this is question 6.

Read the equation term by term:
- c1 c_{t−1}: habits. Last quarter's consumption pulls today's.
- (1 − c1) E_t c_{t+1}: the permanent-income Euler equation of Chapter 16. Without habits (h = 0), c1 = 0 and consumption today equals expected consumption tomorrow, less the real-rate term.
- c2 (l − E l): a small link between consumption and hours, because utility does not separate them when σc ≠ 1.
- c3 (real rate + risk premium): the interest-rate channel.

The two numbers are printed in the appendix (I.3). c3 = 0.122 means: a 1-point rise in the quarterly real rate lowers consumption by only 0.12 percent on impact, before the effects that build up through expected future consumption.

## Demand (3): investment follows the value of capital

$$i_t = \frac{1}{1+\bar{\beta}\gamma}\left(i_{t-1} + \bar{\beta}\gamma\,E_t i_{t+1} + \frac{1}{\gamma^2\varphi}\,q_t\right) + \varepsilon^i_t \tag{I.3}$$

- $q_t$: the **value of installed capital**, the $q$ of Tobin (Chapter 17).
- $\varphi = 5.49$: the cost of a fast change. The larger it is, the less investment reacts to $q_t$.
- $i_{t-1}$ and $E_t i_{t+1}$: firms spread a change over many quarters.
- $\varepsilon^i_t$: how well investment goods become capital.

β̄γ = 0.9924 × 1.0043 ≈ 0.997, so 1/(1 + β̄γ) ≈ 0.5: today's investment is about the average of last quarter's and next quarter's, plus a small q term.

The coefficient on q is 1/(γ²φ(1 + β̄γ)) ≈ 1/(5.49 × 2.0) ≈ 0.09: a 1 percent rise in the value of capital raises investment by only about 0.09 percent at once. That is what an adjustment cost means.

Act IV moves φ from 2 to 10 with a slider and watches investment.

## Demand (4): the value of capital falls when the real rate rises

$$q_t = -(r_t - E_t\pi_{t+1} + \varepsilon^b_t) + q_1\,E_t r^k_{t+1} + (1-q_1)\,E_t q_{t+1} \tag{I.4}$$

- Who owns capital gets its **rent** $r^k$, and its value in the next quarter. Who owns a bond gets the real rate.
- The two must pay the same. So a higher real rate lowers $q_t$.
- $q_1$: the share of the rent in the return on capital.

[Real rate up, value of capital down, investment down: the channel of the IS curve (Chapter 11).]

For home. This equation prices an asset. Rolled forward, q is the expected sum of future rents less future real rates, so the whole expected path of rates matters, and not only the rate of today. This is why smoothing matters so much in Act IV.

The risk premium enters here too: a financial friction raises the cost of funds for capital.

In the model file: pk = -r+pinf(1) + (1/c3)*b + (crk/(crk+(1-ctou)))*rk(1) + ((1-ctou)/(crk+(1-ctou)))*pk(1). With b = −c3 εb, the term (1/c3)*b is −εb, as in (I.4).

## Supply (1): a Cobb-Douglas production function with fixed costs

$$y_t = \Phi\left(\alpha\,k^s_t + (1-\alpha)\,l_t + \varepsilon^a_t\right) \tag{I.5}$$

- $k^s_t$ and $l_t$: capital in use, and hours of work, as in Chapters 4 and 15. The capital share is $\alpha = 0.19$.
- $\varepsilon^a_t$: **TFP**, the $\bar{A}$ of Chapter 15, in percent.
- $\Phi = 1.61$: a part of output pays the **fixed costs**. So 1 percent more inputs give 1.61 percent more output.

The log-linear version of Y = A K^α L^(1−α) minus a fixed cost. With fixed costs, the percent change of output is Φ times the percent change of "gross" output.

Consequence: a 1 percent TFP shock raises output by Φ = 1.61 percent if inputs did not move. In Act III, GDP rises by 0.73 percent at once after a 1 percent TFP shock: less than 1.61 because hours fall at first.

Note the capital share 0.19: lower than the usual one third, because of the fixed costs and the way the model treats capital income.

## Supply (2): firms can run their capital harder before they have more of it

$$k^s_t = k_{t-1} + z_t \qquad\qquad z_t = \frac{1-\psi}{\psi}\,r^k_t \qquad\qquad r^k_t = w_t + l_t - k^s_t$$

- **Capital services** $k^s_t$: the machines that exist, times how hard they run (**utilization** $z_t$).
- Firms run them harder when capital earns more. $\psi = 0.55$ says how costly this is.
- The third equation: firms spend a fixed share of their costs on capital, and the rest on labor.

[Output can react at once, long before there are new machines.]

Files: k = kp(-1)+zcap; zcap = (1/(czcap/(1-czcap)))*rk; rk = w+lab-k.

The third equation: with Cobb–Douglas, spending on capital (r^k K) over spending on labor (W L) is a constant, α/(1 − α). In logs: r^k + k = w + l, rearranged.

In Act III, after a monetary tightening GDP falls 0.35 percent at the trough but hours only 0.23 percent: the difference is lower utilization (−0.14 percent in quarter 4, printed in the appendix's IRF table).

## Supply (3): capital grows as in the Solow model

$$k_t = (1-i_k)\,k_{t-1} + i_k\,i_t + i_k\,(1+\bar{\beta}\gamma)\,\gamma^2\varphi\,\varepsilon^i_t \tag{I.6}$$

- This is the equation of capital of **Chapter 5**, in percent.
- $i_k = 1 - (1-\delta)/\gamma = 0.029$: only 2.9 percent of the machines are new in each quarter.
- The last term is the shock to the efficiency of investment.

[The paper has the factor $(1+\bar{\beta}\gamma)$, and the model file does not. A later slide says more.]

For home. Read it as the Solow model: the capital of the next quarter is what is left of the old capital plus investment, here in percent from the growth path. Capital moves slowly: after a TFP shock it peaks about seven years later (Act III).

The shock to the efficiency of investment enters twice. In (I.3) it raises investment, and here each unit of investment makes more capital.

## Prices: a Phillips curve that looks ahead

$$\pi_t = \text{past inflation} + \text{weight} \times E_t\pi_{t+1} + \kappa_p\,mc_t + \varepsilon^p_t \tag{I.8}$$

- $mc_t$: **marginal cost**, from wages and the cost of capital. Better technology lowers it.
- $\kappa_p$: small when prices are sticky. In each quarter, 66 percent of the prices are not chosen again.
- $E_t\pi_{t+1}$: a firm that chooses a price today must live with it for a while, so it looks ahead.
- $\varepsilon^p_t$: a **markup** shock. Firms want a larger margin over their cost (the inflation shock of Chapter 13).

The full equations of the appendix: marginal cost is (I.7), mc = α r^k + (1 − α) w − εa, so TFP lowers it. The Phillips curve is (I.8), π = [β̄γ E π(+1) + ι π(−1) + κ mc] / (1 + β̄γ ι) + εp. The parameter ι is indexation: a firm that cannot choose its price raises it with past inflation. The economists call the model of prices that are chosen only from time to time the Calvo model.

A firm that can reset looks ahead, because its price may be stuck for a while: hence E_t π_{t+1}. Firms that cannot reset raise their price with past inflation: hence ι_p π_{t−1}.

The slope κp sets how strongly marginal cost moves inflation.

Files: mc = calfa*rk+(1-calfa)*w - a and pinf = (1/(1+cbetabar*cgamma*cindp))*(cbetabar*cgamma*pinf(1) + cindp*pinf(-1) + kappa_p*mc) + spinf (the file writes κp out in full).

Note that TFP lowers marginal cost directly: in Act III, inflation falls by 0.48 points at once after a TFP shock.

## The Phillips curve of Chapter 13, with expectations and a slope that depends on stickiness

### Chapter 13
$$\pi_t = \pi_{t-1} + \bar{\nu}\,\widetilde{Y}_t + \bar{o}$$

- past inflation
- the output gap
- a shock $\bar{o}$

### Smets and Wouters
$$\kappa_p = \frac{(1-\xi_p)(1-\bar{\beta}\gamma\xi_p)}{\xi_p\left((\Phi-1)\varepsilon_p + 1\right)}$$

- past inflation (indexation)
- **marginal cost**
- the markup shock $\varepsilon^p$
- and **expected** inflation

[Sticky prices ($\xi_p$ near 1) make $\kappa_p$ small: marginal cost moves prices only slowly.]

Put the two side by side and match the terms. The new ingredient is expected inflation: firms that reset prices look ahead.

The slope: with ξp → 1 (prices never reset), κp → 0. With ξp → 0, κp grows large and inflation tracks marginal cost almost one for one.

Act IV's first slider moves ξp from 0.1 to 0.8 after a TFP shock.

## How long does a wage last?

[Notebook question 1 · 3.5 minutes]

[In Islandia, a high interest rate lowers prices by 5 percent. Wages are sticky: half of them stay the same in each quarter. So a wage lasts 2 quarters on average.]

1. **Predict.** In the United States, 74 percent stay the same. How long does a wage last: 2.5, 4, or 8 quarters?
2. **Test.** Move the slider **xi** from 0.50 to 0.74. Compare employment in quarter 4.
3. **Explain.** The loss in quarter 0 is the same. Why does it last longer?

[**Finished early?** Move **xi** to 0.90. What changes?]

Chapter 15 kept the wage fixed. Here it catches up, because some wages change in every quarter. The slider xi is the share that stays. This is the simple model of Chapter 15, and not yet the one of Smets and Wouters.

The next slides give the answer. Collect predictions first.

## A wage lasts about four quarters, and a price about three

$$\text{average duration} = \frac{1}{1-\xi} \text{ quarters}$$

| Stay the same in a quarter, $\xi$ | Duration | Lost employment, quarter 0 | Quarter 4 |
|:--------------------------------------|:------------:|:-----------------:|:------------:|
| 0.50 | 2 quarters | 14% | 1% |
| 0.74: wages in the United States | [3.8 quarters] | 14% | [4.6%] |
| 0.90 | 10 quarters | 14% | 9.7% |

[For prices, the estimate is 0.66: a price lasts about 3 quarters. Wages are stickier than prices.]

Compare with the predictions of the room. In quarter 0 no wage has changed yet, so the loss is the same, 14.3 percent. After that, each quarter brings some new wages, and the real wage comes back to the level that clears the market. With 0.50 the employment that is still lost in quarter 4 is 0.98 percent, with 0.74 it is 4.6 percent, and with 0.90 it is 9.7 percent.

This is the simple labor market of Chapter 15. In the model of Smets and Wouters the same parameter works together with sticky prices, habits, and a policy rule.

1/(1 − 0.6563) = 2.9 quarters; 1/(1 − 0.7375) = 3.8 quarters.

The Calvo device: each quarter, a random share 1 − ξ of firms (or households, for wages) may reset. Those that cannot reset index to past inflation (ιp, ιw). Nobody knows how long their price will last, so those who reset look ahead: that is where expected inflation enters the Phillips curves.

Act IV moves both: ξp from 0.66 to 0.1, and ξw from 0.74 to 0.3.

## Wages (1): the marginal rate of substitution is the labor supply curve of Chapter 15

$$mrs_t = \sigma_l\,l_t + \frac{1}{1-h/\gamma}\left(c_t - \frac{h}{\gamma}\,c_{t-1}\right) \tag{I.9}$$

- The wage at which a household is **just willing** to work one more hour.
- More hours: free time is more valuable, so the wage must be higher ($\sigma_l l_t$).
- More consumption: extra income is less valuable, so people want to work less.

[Richer people want to work less. Chapter 15 calls this the wealth effect.]

σl = 1.92, the inverse of the Frisch elasticity: hours respond to the wage with an elasticity of about 0.5, holding consumption fixed.

The consumption term uses habit-adjusted consumption, c_t − (h/γ) c_{t−1}.

This equation explains two results of Act III: hours fall at first after a TFP shock (households feel richer and consume more), and hours rise after a government purchases shock (households feel poorer, future taxes).

## Wages (2): sticky wages come back to the labor supply curve only slowly

$$\begin{aligned} w_t = {} & w_1\,w_{t-1} + (1-w_1)\left(E_t w_{t+1} + E_t\pi_{t+1}\right) - w_2\,\pi_t + w_3\,\pi_{t-1} \\ & + \kappa_w\,(mrs_t - w_t) + \varepsilon^w_t \end{aligned} \tag{I.10}$$

- $-w_2\,\pi_t$: the **nominal** wage moves slowly, so the real wage falls when inflation rises.
- $\kappa_w(mrs_t - w_t)$: for a while, the labor market is **off** its labor supply curve.
- When all wages change in each quarter, $\kappa_w$ is very large, and the real wage stays on the curve.
- $\varepsilon^w_t$: the **wage markup** shock.

Weights: w1 = 1/(1 + β̄γ) ≈ 0.5, w2 = (1 + β̄γ ιw)/(1 + β̄γ), w3 = ιw/(1 + β̄γ). κw has the same form as κp, with ξw and the wage markup.

Read it as Chapter 15's sticky wage. There, the nominal wage was fixed for a period, so a monetary expansion lowered the real wage and raised employment. Here every household resets its wage with probability 1 − ξw = 0.26 a quarter.

Act IV: with more flexible wages (ξw = 0.3), a monetary tightening lowers the real wage by 0.43 percent instead of 0.14.

## From 1 percent to more than 5

[Notebook question 2 · 3 minutes]

[In June 2004, the interest rate of the central bank of the United States was 1 percent. The bank then raised it to 5.25.]

1. **Predict.** How long did this take: one month, half a year, or two years?
2. **Test.** Run the cell. Point at the last month with 1 percent, and at the first with 5.2.
3. **Explain.** The bank could have done it in one day. What do small steps tell people about the next months?

[**Finished early?** Write **1979** and **1983** as the two years. Were the steps small then?]

The graph shows the federal funds rate, the rate that the rule of the model describes. Collect one answer to the last question, and keep it on the board: the class needs it again in question 7.

The next slides give the answer. Collect predictions first.

## The central bank took two years, in small steps

| Interest rate of the central bank, United States | |
|:-------------------------------|:-----------:|
| June 2004 | 1.03% |
| June 2005 | 3.04% |
| July 2006 | [5.24%] |

- 25 months, about 0.17 points a month.
- A small step today tells people that more steps will follow. So it changes what they **expect**.

[Economists call this **interest-rate smoothing**. The model needs it, and we will see why.]

Compare with the predictions of the room. The numbers are averages of the month: 1.03 percent in June 2004, 3.04 in June 2005, 4.99 in June 2006, and 5.24 in July 2006. The step is 4.21 points in 25 months.

Inflation and output also changed in these two years, so a part of the slow rise is a slow change of what the bank wanted. The model has both: a goal that moves, and a bank that goes to it step by step.

The extra line of the question: around 1980 the steps were not small. The rate was 14.1 percent in February 1980, 17.6 in April, and 11.0 in May.

Keep the answer on the board: "it tells people what comes next". Question 7 asks what happens without it.

## Policy: the central bank follows a rule, and moves step by step

$$r_t = 0.82\,r_{t-1} + 0.18\,(2.03\,\pi_t + 0.08\,\widetilde{y}_t) + 0.22\,(\widetilde{y}_t - \widetilde{y}_{t-1}) + \varepsilon^r_t \tag{I.11}$$

- **Smoothing**, 0.82: the rate moves only a part of the way to its goal in each quarter.
- **The goal:** more inflation, or a larger output gap $\widetilde{y}_t$, asks for a higher rate.
- $\varepsilon^r_t$: the monetary policy **surprise**, the part of the rate that the rule does not explain.

[A rate can rise for two reasons: the rule answers the economy, or the bank surprises it.]

In letters: r = ρ r(−1) + (1 − ρ)(rπ π + ry gap) + rΔy (gap − gap(−1)) + εr. The estimates are ρ = 0.82, rπ = 2.03, ry = 0.08, and rΔy = 0.22. The output gap is y − yp: GDP less the GDP of the same economy with flexible prices and wages. With 0.82, half of the way to a new goal is done after about 3.4 quarters.

Compare with the Chapter 12 rule: the rate responds to inflation and output. Three changes: smoothing, a model-based output gap, and a response to its change.

Long-run response to inflation: rπ = 2.03, well above 1 (the Taylor principle). Response to the gap: small, 0.08.

File: r = crpi*(1-crr)*pinf + cry*(1-crr)*(y-yf) + crdy*(y-yf-y(-1)+yf(-1)) + crr*r(-1) + ms. The yf in the file is the flexible-price GDP of the next slide.

## Potential output moves too: it is the GDP of the same economy with flexible prices and wages

[Potential output is a smooth trend line through GDP.]

[In this model, potential output is what GDP would be **with flexible prices and wages**, and with the technology and the demand of today. After a rise in technology it rises at once. So the output gap can shrink while GDP grows.]

The file solves a second economy next to the first one. It keeps habits, the costs of changing investment, and utilization. It takes away only the sticky prices and the sticky wages: marginal cost is fixed, and the real wage is always on the labor supply curve. So a surprise of the central bank and the two markup shocks do not move it: they are not in its equations. The risk premium is in its equations, but it changes only the real interest rate, and not GDP or hours.

Chapter 9 measured potential output with a smooth trend. After a TFP shock, GDP rises, but potential output rises more. So the gap is negative, and the rule asks for a lower rate. A central bank that uses a smooth trend would raise it. This is one reason why output gaps are debated in practice.

This is the meaning of "potential output" from Chapter 9, made precise: what GDP would be if prices and wages were flexible.

Students often assume potential output is a smooth trend. Here it moves with the shocks to technology, government purchases, and investment. After a TFP shock potential output rises at once.

In Act IV, the flexible economy answers a Chapter 15 question: do hours fall after a TFP shock only because prices are sticky? (No: hours fall by 0.43 percent in the flexible economy too.)

## The flexible economy loses sticky prices and wages, and keeps the rest

### What changes
- the equations (I.1) to (I.6) again, for a second economy: `yf`, `cf`, `labf`, `wf`
- marginal cost is fixed, and the real wage is always on the labor supply curve
- policy surprises, markup shocks, and the risk premium do not move its GDP

### What stays
- habits
- costs of changing investment
- utilization of capital
- shocks to technology, purchases, and investment

[It takes away only the sticky prices and wages. Act IV uses it as an experiment that is ready.]

For home. The model file solves both economies at the same time. The difference between their GDP is the output gap of the policy rule.

The risk premium changes the real interest rate of the flexible economy (`rrf` in the file), but not its GDP or its hours.

## Seven shocks, and each one fades at its own speed

$$\varepsilon^x_t = \rho_x\,\varepsilon^x_{t-1} + \eta^x_t \tag{I.12}$$

| Shock | Persistence | Note |
|--------------------------|------------------|------------------------------------------------------------|
| TFP | $\rho_a = 0.96$ | half-life 16.5 quarters: the "4 years" of Chapter 15 |
| Public purchases | $\rho_g = 0.98$ | also rise with TFP: 0.53 percent of GDP |
| Risk premium | $\rho_b = 0.18$ | fades fast |
| Monetary policy | $\rho_r = 0.13$ | fades fast |
| Price / wage markups | $0.90$ / $0.97$ | a second term, $-\mu\,\eta_{t-1}$, makes a surprise fade faster |

η is a surprise; ρ sets how long the shock lasts. The same process as Chapter 15's equation (1).

The half-life is printed in the appendix: log(0.5)/log(0.9588) = 16.5 quarters.

The spending process moves with TFP surprises because the model counts net exports in G, and in the data they move with productivity. So a TFP shock of 1 percent also raises purchases by 0.53 percent of GDP.

The moving-average term on the markups lets a markup surprise fade fast even though the process is persistent.

## Act I in one table: the equations to know

| Block | Equation | Main number |
|------------------|--------------------------------------------------------------|---------------------------|
| How GDP is spent | $y = c_y c + i_y i + z_y z + \varepsilon^g$ | $c_y = 0.65$, $i_y = 0.17$ |
| Consumption | $c_t$ from $c_{t-1}$, $E_t c_{t+1}$, and the real rate | habit $h = 0.71$ |
| Investment | $i_t$ from $i_{t-1}$, $E_t i_{t+1}$, and $q_t$ | cost of change $\varphi = 5.49$ |
| Value of capital | $q_t$: future rents less real rates | $\delta = 0.025$ |
| Production | $y = \Phi(\alpha k^s + (1-\alpha) l + \varepsilon^a)$ | $\Phi = 1.61$, $\alpha = 0.19$ |
| Inflation | $\pi_t$ from $E_t\pi_{t+1}$, $\pi_{t-1}$, marginal cost | sticky prices $\xi_p = 0.66$ |
| Real wage | $w_t$ comes back slowly to labor supply | sticky wages $\xi_w = 0.74$ |
| Policy rule | $r_t$ from $r_{t-1}$, $\pi_t$, and the output gap | $\rho = 0.82$, $r_\pi = 2.03$ |

For home: a summary to photograph. Three of these numbers have a slider in Act IV: ξp, h, and φ. A fourth slider moves ρ.

## The model file comes from another project, so we read it before we use it

- A **model file** lists the equations for the computer. This one was the start of a study of COVID-19, and it is not a copy of the paper.
- The **risk premium** has another unit, and the opposite sign.
- One equation misses a **factor**.
- The **discount factor** is there twice: 0.9995 and 0.9926.
- One block does not load at all.

[A model file is software of a research project: shared, and not checked for your purpose.]

The header of the file says that it follows the published replication files, updated by Pfeifer. It warns about the unit of the risk premium (its b is −c3 εb) and about equation (8) of the paper, which is coded without the factor (1 + β̄γ).

Reading the rest finds more. The parameter constebeta = 0.742 gives a discount factor of 1/(1 + 0.742/100) = 0.9926, but the file also sets cbeta = 0.9995. The growth rates start at the trend, although they are deviations from it: this leaves residuals of 0.398 in four equations. The estimation block has another layout and a typing error (BETA_PD), so Snowdrop stops with the message "could not convert string to float: 'inv_gamma_pdf'". We do not estimate, so the appendix removes this block.

The appendix writes a corrected copy of the file for each experiment (Section I.4). It never changes a parameter in the loaded model, because Snowdrop computes some weights only once, when it reads the file.

The file's header is printed in the appendix (I.4). Its authors wrote it for exactly this purpose: to warn users. Four things in the header, and four more found by reading the rest.

The equation-(8) slip was noticed by Del Negro and Schorfheide (2012). The published code has the same slip, so the published estimates were computed with it.

Also: the file has Windows line endings (\r\n). Harmless here, but the appendix normalizes them before editing the text.

## Every one of its 29 values differs from the published estimates

| Parameter | In the file | Published estimate |
|:------------------------------------------|:---------------:|:----------------:|
| habit, $h$ | 0.64 | 0.71 |
| prices that stay the same, $\xi_p$ | 0.60 | 0.66 |
| answer of the bank to inflation, $r_\pi$ | 1.49 | 2.03 |
| TFP that is left in the next quarter, $\rho_a$ | 0.998 | 0.959 |
| lasting wage markup shock, $\rho_w$ | [0] | 0.97 |

[We use the published estimates. With the numbers of the file, a rate rise lowers GDP by 0.59 percent, and not by 0.35.]

Five of the 29 values. More of them: φ 6.01 and 5.49, indexation of prices 0.47 and 0.23, constebeta 0.742 and 0.161, ρb 0.58 and 0.18. The file has 0 for five persistence and moving-average terms (crhoms, crhopinf, crhow, cmap, cmaw); the estimates are 0.13, 0.90, 0.97, 0.74, and 0.89. The last line of the slide is for the largest fall after a surprise of 1 point. The figure near the end of Act IV shows it.

The last row is telling: the authors of the file switched off the lasting markup shocks. This was fine for their project, and it is wrong for computing the paper again. Section I.4 prints all 29 values.

## Three more things to know before we use the file

- **The discount factor is there twice.** `constebeta` = 0.742 gives 0.9926, and the file also sets `cbeta` = 0.9995.
- **The growth rates start at the trend,** although they are differences from it. This leaves residuals of 0.398 in four equations.
- **The block for the estimation does not load.** It has another layout and a typing error, `BETA_PD`.

For home. We find each of them when we read the file, and not when we run it.

The error message of the file as it is: "could not convert string to float: 'inv_gamma_pdf'". It does not point at the line with the typing error. We do not estimate, so we remove the block.

## The missing factor: what Del Negro and Schorfheide found

### The paper, equation (8)
$$\ldots + i_k\,(1+\bar{\beta}\gamma)\,\gamma^2\varphi\,\varepsilon^i_t$$

### The file, and the published code
$$\ldots + i_k\,\gamma^2\varphi\,\varepsilon^i_t$$

- The factor is about 2, and it multiplies only the shock to the efficiency of investment.
- Appendix I puts it back, in the sticky and in the flexible economy.
- Only the responses to this one shock change, by 1 to 2 percent.

[Replication files are where such slips are found.]

The factor (1 + β̄γ) ≈ 2, so the coded shock enters capital accumulation with half the weight the paper writes down.

Why the fix changes so little: the estimates were computed with the slip, so the estimated size of the investment shock partly absorbs it. The appendix (I.12) prints the investment response at its peak: 3.129 percent corrected, 3.169 as published; GDP 0.581 against 0.569. Every other shock's responses are identical.

Lesson for students: a code slip in a published model is not unusual. Replication files are where you find it.

## The correction in code: one factor, in two places

[Each pair is the old text and the new text. The name `qs` is the shock to the efficiency of investment, so no other shock changes.]

For home. The function on the next slide replaces the old text by the new one, and checks that it finds each old text exactly once.

## Our corrected copy: one function writes the file for any values

[`load_sw(values)` writes this file, and then Snowdrop reads it. Every experiment of Act IV begins with it.]

For home. Five changes in one function: the published estimates, one discount factor, growth rates that start at 0, no block for the estimation, and the corrected equation. The three dots stand for the replacement of the slide before.

SW_MODE is a dictionary with the 29 published values.

## To change a parameter, write the file again

[I changed `chabb` in the loaded model, so habits changed everywhere.]

[Snowdrop computes some weights only **once**, when it reads the file. They still have the old value. So write the file again: `load_sw({"chabb": 0.4})`.]

For home. This mistake gives no error message: the model solves, the chart looks fine, and the answer mixes old and new values.

The derived values are the ones that Snowdrop computes only when it reads the file. To write and to read the file again takes a fraction of a second.

# Solving and checking

[Act II]

## Solving the model means finding its decision rules

$$\underset{\text{37 variables today}}{x_t} \;=\; \underset{\text{decision rules}}{F}\; \underset{\text{last quarter}}{x_{t-1}} \;+\; \underset{\text{effect at once}}{G}\; \underset{\text{7 shocks}}{\eta_t}$$

- The equations have **expectations** in them. A solution has none: it says what happens today, from what we know today.
- Then a response is only multiplication: $x_1 = G\,\eta$, $\;x_2 = F\,x_1$, $\;x_3 = F\,x_2$, …
- A computer program finds $F$ and $G$ in a fraction of a second.

[But is its answer right?]

The appendix uses the package Snowdrop, which has several of these programs (solvers). A condition of Blanchard and Kahn says when exactly one solution stays bounded (Appendix H.4). The solution is stable, so F to the power t goes to zero, and every response returns to zero. Multiplication can still give a hump: many variables with lags feed each other, so an effect can first grow and then shrink.

Snowdrop's linear solvers: Anderson–Moore, Binder–Pesaran, Klein, Villemot (Dynare's method). In Appendix H we used Klein for Ireland's model without trouble.

## From decision rules to an impulse response in three steps

[Step 1. The shock comes in quarter 1. One entry of $\eta$ is the shock, and the others are 0.]

$$x_1 = G\,\eta$$

[Step 2. No more shocks: multiply by $F$ in each quarter.]

$$x_2 = F\,x_1, \qquad x_3 = F\,x_2, \qquad \ldots \qquad x_t = F^{\,t-1}\,G\,\eta$$

[Step 3. Read one entry of $x_t$, quarter by quarter. This is the impulse response of one variable.]

[In a stable solution $F^{\,t-1}$ goes to zero. So every response comes back to zero.]

For home. The steps are the ones of the model with one equation in Appendix H, now with 37 variables: F is a table of 37 times 37 numbers.

A response can have a hump although we only multiply: many variables with lags feed each other, so a product can first grow and then shrink.

## Two programs, two answers

[Notebook question 3 · 4 minutes]

[Costs rise by 1 percent, and 90 percent of this is left in the next quarter. Inflation is 0.997 times the inflation of the next quarter, plus 0.025 times the costs.]

1. **Predict.** Program A says that inflation rises by 0.243 points today, and B says 0.025. Which one do you believe?
2. **Test.** Run the cell: it puts the answer of B into the equation. Then write **0.243** in the first line.
3. **Explain.** The residual is the gap between the two numbers. Why are A and B so far apart?

[**Finished early?** Write 0.5 for **left_over**, and find the right answer.]

The equation is the Phillips curve of Act I without past inflation. The weight 0.025 is its slope with the estimates of Smets and Wouters. Inflation fades like the costs, so tomorrow it is 90 percent of today. A residual is what is left when we take one side of an equation from the other.

The next slides give the answer. Collect predictions first.

## Program A is right: inflation looks ahead, so it rises ten times as much

| Inflation today, in points | Program A | Program B |
|:---------------------------------------|:------------:|:------------:|
| The answer of the program | 0.243 | 0.025 |
| What the equation asks for | 0.243 | 0.047 |
| **Residual** | [0] | [0.022] |

- B counts only the costs of today: $0.025 \times 1$.
- The costs of all later quarters count too: $0.025/(1 - 0.997 \times 0.9) = 0.243$.

[Put the answer back into the equation. You need no other solution to compare with.]

Compare with the predictions of the room. Many students believe B, because its number is the one in the equation. A residual of 0.022 looks small, but the answer of B itself is 0.025: the error is as large as the answer.

The formula: inflation falls to 90 percent in each quarter, like the costs, so the equation is π = 0.997 × 0.9 π + 0.025. Solve for π. In the equation of the slide on prices, past inflation is left out here.

Where the numbers come from: κp = (1 − ξp)(1 − β̄γ ξp) / (ξp ((Φ − 1) εp + 1)) = 0.025 with the estimates of Smets and Wouters, and β̄γ = 0.9924 × 1.0043 = 0.997.

The extra line of the question: with 0.5, the answer is 0.025/(1 − 0.997 × 0.5) = 0.05. Costs that fade fast move inflation much less.

## The same thing happened with the big model: only one of two solvers passes

| After a surprise of 1 point | Solver of Anderson and Moore | Solver of Klein |
|:---------------------------------|:----------------------:|:----------------------:|
| Largest residual | [0.000000000000001] | [0.02] |
| Consumption in quarter 4 | −0.35% | −0.03% |

- Both programs stop **without an error message**, and both draw a smooth line.
- The answer of the second one is a tenth of the right one.
- A third solver agrees with the first one.

[Only the residual shows that one chart is wrong.]

The exact numbers of the appendix (Section I.5): residuals of 1.2 × 10⁻¹⁵ and 2.1 × 10⁻², and consumption of −0.3497 and −0.0301 percent. The first residual is rounding error. The third solver is the one of Binder and Pesaran. A fourth one, of Villemot, finds no solution for this model.

Snowdrop's checkSolution puts a simulated path back into every equation and returns the residuals. A correct solution leaves only rounding error.

A residual of 0.02 sounds small, but the responses themselves are of order 0.1–0.5: the error is of the same size as the answer.

Why Klein fails here: we did not track it down; this version of Snowdrop's Klein routine does not handle this model (it worked for Ireland's). For students: you do not need to know why a solver fails to know that it failed. (Villemot stops Python with "unable to find solution"; LBJ and ABLR fall back to Villemot.)

## The residual check of the big model in code

[The solver of Binder and Pesaran agrees with the first one. The solver of Villemot finds no solution here.]

For home. Three functions of Snowdrop do the work: importModel reads the file, run simulates one shock in quarter 1, and checkSolution puts the path back into every equation. The function quietly hides the messages of Snowdrop.

1.249001e-15 means 1.2 divided by 10 to the power 15: a rounding error. The choice of the solver is a word in importModel: Solver="AndersonMoore" or Solver="Klein".

## A smooth chart is not a check

[All solvers give the right answer. They differ only in speed.]

[A solver can be wrong without a warning. Compute the residuals of every new model. Compare with a published number when there is one.]

The first branch of Act II in the mind map: "Anderson–Moore: residuals 10^−15; Klein: 0.02".

This is a general lesson about research software. Snowdrop is peer-reviewed (JOSS), widely capable, and still has a routine that fails silently on one model. The same is true of any package. The two checks of this deck: the residuals (internal), and Jones's printed numbers (external).

## Units: rates are quarterly in the model, and yearly in the textbook

[0.25]
[The surprise in the model, in points per quarter, when the textbook says "1 point"]

[A rate of 1 point a year is 0.25 a quarter. We put 0.25 into the model, and we multiply inflation and the interest rate by 4 before we show them.]

The second branch of Act II in the mind map.

Smets and Wouters' estimated typical size of a monetary surprise is 0.24 (SW_SD["em"]): almost exactly one point at an annual rate.

The other textbook shocks: TFP +1 percent is η^a = 1; government purchases +1 percent is η^g = 1, which in this model means 1 percent of GDP (Act III shows that this reading reproduces the textbook's multiplier). The financial friction needs the file's rescaling (Act III).

## One function computes every impulse response of this deck

For home. The function gives one shock in quarter 1, and returns a table with one row for each quarter and one column for each variable. The version of the appendix also gives the columns better names.

Row 0 of the result is the quarter before the shock, so [1:T + 1] keeps the quarters 1 to T.

## The first impulse response: a surprise of 1 point, quarter by quarter

| Quarter | GDP | Hours of work | Investment | Inflation | Interest rate |
|:-------------:|:-----------:|:-----------:|:-----------:|:-----------:|:-----------:|
| 1 | −0.20 | −0.13 | −0.31 | −0.16 | [+0.75] |
| 2 | −0.30 | −0.20 | −0.48 | −0.20 | +0.55 |
| 4 | [−0.35] | −0.23 | −0.58 | −0.19 | +0.17 |
| 8 | −0.23 | −0.14 | −0.41 | −0.12 | −0.05 |
| 20 | −0.01 | +0.01 | 0.00 | 0.00 | −0.01 |

[The rate rises by 0.75 points, and not by 1. Inflation and output fall at once, and the rule answers.]

The table leaves out consumption on purpose, because question 6 asks for its path. It is almost the same as GDP: −0.20, −0.30, −0.35, −0.23, and −0.03 percent.

Two mistakes to avoid. First: a surprise of 1 point does not raise the rate by 1 point. The surprise is the part of the rate that the rule does not explain, and the rule is a part of the model. Second: GDP of −0.35 means 0.35 percent below the path without the shock. It is not a growth rate.

The third branch of Act II: "Impulse response: one shock, quarter by quarter".

Ask the room to read three things off the table before any chart:
1. GDP is lowest in quarter 4 (−0.354).
2. The funds rate rises by 0.75 points, not 1: the Taylor rule responds at once to lower inflation and output and offsets part of the shock.
3. By quarter 8 the rate is slightly below normal while GDP is still down: the rule is easing.

Everything in Act III is a chart of columns like these.

## The complete table: eight variables after a surprise of 1 point

| Quarter | GDP | Consumption | Investment | Hours | Real wage | Inflation | Interest rate | Utilization |
|:-------:|:------:|:-----------:|:----------:|:------:|:---------:|:---------:|:-----------:|:-----------:|
| 1 | −0.195 | −0.197 | −0.308 | −0.132 | −0.036 | −0.165 | 0.752 | −0.076 |
| 2 | −0.303 | −0.303 | −0.481 | −0.201 | −0.073 | −0.198 | 0.551 | −0.120 |
| 3 | −0.348 | −0.346 | −0.561 | −0.228 | −0.103 | −0.197 | 0.329 | −0.140 |
| 4 | −0.354 | −0.350 | −0.580 | −0.228 | −0.123 | −0.186 | 0.173 | −0.142 |
| 8 | −0.234 | −0.229 | −0.406 | −0.138 | −0.134 | −0.118 | −0.049 | −0.081 |
| 20 | −0.009 | −0.027 | 0.003 | 0.010 | −0.034 | −0.004 | −0.006 | 0.039 |

[Read one column from top to bottom: one variable, quarter by quarter. This column is the impulse response.]

For home. This is the output of the appendix (Section I.5), in percent from the trend, and in points a year for inflation and the interest rate. Utilization says how hard the firms run their capital.

## A surprise of 1 point does not raise the rate by 1 point

[A policy shock of 1 point raises the interest rate by 1 point.]

[The rule is a part of the model. Inflation and the output gap fall at once, and the rule answers them. So the rate rises by only **0.75** points in quarter 1, and by 0.33 in quarter 3.]

For home. The shock is the part of the rate that the rule does not explain. It is not the whole change of the rate.

## Act II in one table: solving and checking

| Idea | What it means here |
|------------------------|--------------------------------------------------------------------------------|
| Decision rules | $x_t = F x_{t-1} + G \eta_t$: no expectations are left |
| Solver | Anderson and Moore works for this model; Klein does not |
| Residual check | `checkSolution` puts the path back into every equation |
| Surprise of the central bank | $\eta^r = 0.25$ is 1 point a year |
| Yearly rates | inflation and the interest rate times 4 |
| TFP, purchases | $\eta^a = 1$ is 1 percent; $\eta^g = 1$ is 1 percent **of GDP** |
| Risk premium | the `b` of the file is $-c_3\,\varepsilon^b$ |
| Impulse response | `irf(model, shock, size)`: one shock, a table by quarter |

For home: a summary to photograph. A question for students: two of you get responses that differ by a factor of four. Why? (One used quarterly rates, and the other one yearly rates.)

# The figures of Chapter 15, computed again

[Act III]

## After a surprise of 1 point, GDP falls by 0.20 percent at once and by 0.35 percent a year later

[Adapted from Fig. 15.9 in Jones (2024), based on Smets and Wouters (2007); computed with the model file of Snowdrop and the published estimates. Appendix I, Section I.6.]

Before the picture, let students draw GDP over 20 quarters. Most draw the largest fall at once, because the surprise is largest at once.

The textbook, read off its chart: about −0.2 at once and about −0.33 at the lowest point, in quarter 3 or 4. The model gives −0.20 and −0.35, in quarter 4. Why the lowest point comes so late is the topic of Act IV.

How to read it: quarters after the shock on the horizontal axis; percent deviation of GDP from trend on the vertical. The two dots mark quarter 1 and the trough.

Point at the trough: quarter 4, −0.35. Then the slow recovery: after five years the effect is −0.01.

Click the chart to zoom.

## The model gives the three numbers of the textbook

| | Jones (2024) | This model |
|----------------------------------|:------------------:|:----------------------:|
| GDP in quarter 1 | about −0.2% | [−0.20%] |
| Largest fall of GDP | about −0.33% | [−0.35%] |
| Quarter of the largest fall | 3 to 4 | [4] |
| After 5 years | almost gone | −0.01% |

[The numbers of the textbook are read off its chart. A difference of 0.02 points is too small to see there.]

For home. The table is the one of Section I.6. Act IV asks why the lowest point comes so late, with one experiment for each friction.

## Four surprises in a row

[Notebook question 4 · 3.5 minutes]

[One surprise of 1 point lowers GDP most in quarters 3 and 4, by 0.35 percent. The model is linear, so effects add up. Now the central bank surprises people in each of the first four quarters.]

1. **Predict.** What is the largest fall of GDP: about 0.35, 0.7, or 1.4 percent? In which quarter?
2. **Test.** Run the cell. Then write **[1, 1, 1, 1]** in the first line.
3. **Explain.** The last surprise comes in quarter 4. Why is GDP lowest later than that?

[**Finished early?** Try **[1, -1, 0, 0]**: the bank takes its surprise back.]

The list in the cell is the response of GDP on the slide before, with two decimals. Point at the graph on the screen: the second surprise is the same curve, one quarter later. Hold the pointer over a dot to read it.

The next slides give the answer. Collect predictions first.

## Four surprises lower GDP by 1.35 percent, and most in quarter 6

| Surprises in quarters 1, 2, 3, 4 | Largest fall of GDP | In quarter |
|:----------------------------------------|:------------------:|:--------------:|
| 1, 0, 0, 0 | 0.35% | 3 and 4 |
| 1, 1, 1, 1 | [1.35%] | [6] |
| 1, −1, 0, 0 | 0.20% | 1 |

- Each surprise works most about three quarters later. In quarter 6 all four are still strong.
- The fall is less than four times 0.35, because the lowest points are in different quarters.

[Because of the delay, output falls after the central bank has stopped.]

Compare with the predictions of the room. In quarter 6, GDP is the sum of the responses in quarters 6, 5, 4, and 3 after each surprise: 0.31 + 0.34 + 0.35 + 0.35 = 1.35 percent. In quarter 5 the sum is 1.34, almost the same.

The last row is a bank that takes its surprise back: GDP is almost at zero after quarter 3. The effect was small because nobody had to expect a high rate for long.

This works because the model is linear. In the true economy a large shock can have other effects than four small ones: the model cannot say this.

## Consumption falls as much as GDP, hours fall less, and inflation falls by 0.2 points

[Adapted from Fig. 15.10 in Jones (2024), based on Smets and Wouters (2007); computed with the model file of Snowdrop and the published estimates. Appendix I, Section I.6.]

Numbers of the appendix (Section I.6): the largest falls are 0.35 percent for GDP, 0.35 for consumption, 0.23 for hours, and 0.20 points for inflation. Inflation is below −0.15 for six quarters; the textbook says about two years.

Jones (2024) explains the large fall of consumption with the costs of changing investment. Act IV tests this.

How to read it: four panels, the same 20 quarters. Inflation is in percentage points at an annual rate.

Point at:
- GDP and consumption: almost the same curve, trough −0.35 in quarter 4.
- Hours: trough −0.23. The gap with GDP is lower capacity utilization (−0.14 in quarter 4).
- Inflation: down by up to 0.20 points, below −0.15 for six quarters.

## What to read in the four panels

- **Consumption:** [−0.35%] at the lowest point, the same as GDP.
- **Hours of work:** [−0.23%]. Output falls more, because firms also run their capital less.
- **Inflation:** [−0.20] points, and below −0.15 for six quarters. The textbook says about two years.
- **The interest rate** itself rises by only [0.75] points.

[Jones explains the large fall of consumption with the costs of changing investment. Act IV tests this.]

For home. The numbers are the ones that Section I.6 prints. The rate is 0.33 points higher in quarter 3.

## A surprise that lasts longer almost doubles the fall of GDP

[Raise the part of the surprise that is left in the next quarter from 13 to 50 percent: `load_sw({"crhoms": 0.5})`.]

- The largest fall of GDP is about [0.65] percent, and not 0.35. It is still in quarter 4.
- People expect high rates for longer, so real rates for long periods rise more.
- Consumption (I.2) and the value of capital (I.4) depend on the **whole** path of rates that people expect.

[A central bank can move spending with words about later rates. Chapter 13 calls this forward guidance.]

For home. This is the exercise "Your turn" of Section I.6. The first quarter has the same surprise. What changes is the path that people expect.

## After better technology, GDP rises by 1.5 percent, but people first work less

[Adapted from Fig. 15.11 in Jones (2024), based on Smets and Wouters (2007); computed with the model file of Snowdrop and the published estimates. Appendix I, Section I.7.]

TFP (total factor productivity) rises by 1 percent in quarter 1, and half of the gain is left after 16.5 quarters. Ask first: do people work more or less? The labor market of Chapter 15 said more, because labor demand rises. With sticky prices it said less, because demand rises slowly.

Why the numbers: GDP rises by more than TFP, because capital grows as in the Solow model. Consumption rises about half as much, because households save a part of the gain. Hours fall by 0.63 percent at once and are above zero from quarter 6. Inflation falls by 0.48 points at once, because better technology lowers marginal cost. The shock also raises public purchases by 0.53 percent of GDP, which adds a little to GDP. The next act asks why hours fall.

How to read it: four panels, 20 quarters.

Point at:
- GDP: 0.73 at once, peak 1.49 in quarter 8.
- Consumption: 0.19 at once, peak 0.81.
- Hours: −0.63 at once, first positive in quarter 6.
- Inflation: −0.48 points at once.

## The patterns are the ones of the textbook

- **GDP:** at most [+1.49%], in quarter 8. This is **more** than the 1 percent of TFP, because capital grows too.
- **Consumption:** at most [+0.81%], about half as much. Households save a part of the gain.
- **Hours:** [−0.63%] at first, and above zero only from quarter 6.
- **Inflation:** [−0.48] points at first. Better technology lowers marginal cost.

[The fall of hours is the puzzle of Chapter 15. Act IV asks how much of it comes from sticky prices.]

For home. The numbers are the ones that Section I.7 prints. At once, GDP rises by 0.73 percent and consumption by 0.19 percent.

## Over ten years, capital keeps GDP up while TFP fades

[Computed with the model file of Snowdrop and the estimates of Smets and Wouters (2007); related to Chapter 15 of Jones (2024). Appendix I, Section I.7.]

How to read it: 40 quarters now; GDP, consumption, investment and the capital stock.

Point at: investment peaks at almost 3 percent after two years; the capital stock builds up slowly and peaks after about seven years. After ten years TFP is back to a fifth of its first rise (0.96^40 ≈ 0.19), but capital is still well above trend and keeps GDP and consumption up.

This is the Solow model's transition dynamics inside a business-cycle model.

## What if better technology stays almost forever?

[Set `crhoa` = 0.99: the gain almost never fades. Do hours still fall at first?]

### Less work?
- Households are richer for a longer time. So they want to consume more, and to work less.
- With habits and sticky prices, demand rises slowly.

### More work?
- An hour of work makes more output for many years. So firms can pay higher wages.

[Which side wins? Run the exercise "Your turn" in Section I.7 of the appendix.]

For home. The answer is in the appendix: the last slide of the deck asks the same question. Connect it to Chapter 16: consumption depends on the income of the whole life, so a gain that stays raises it more.

## One dollar of public spending

[Notebook question 5 · 3.5 minutes]

[The government buys more: 1 percent of GDP in quarter 1, and a little less in each later quarter. GDP rises by 0.94 percent at once, so the multiplier is 0.94.]

1. **Predict.** Add up five years of GDP and five years of purchases. Is the multiplier then about 0.5, 0.9, or 2?
2. **Test.** Run the cell. Then write **20** in the first line.
3. **Explain.** Purchases fade slowly, and the gain of GDP fades fast. Which other part of GDP could fall, and why?

[**Finished early?** Write 4, and then 8. When is the multiplier below 0.7?]

The multiplier says how much GDP rises for each dollar of purchases. Over several quarters, we divide the sum of the gains by the sum of the purchases. Purchases keep 97.6 percent of their size from one quarter to the next. Ask for a show of hands before the room runs the cell with 20.

The next slides give the answer. Collect predictions first.

## Over five years the multiplier is about 0.5, because private spending falls

| Added up over | 1 quarter | 4 quarters | 8 quarters | 20 quarters |
|:----------------------------------|:-----------:|:-----------:|:-----------:|:-----------:|
| Multiplier | 0.94 | 0.80 | 0.68 | [0.52] |
| Consumption in the last of them | −0.11% | −0.35% | −0.47% | [−0.48%] |

- Households expect higher taxes for many years. They feel poorer, so they **consume less** and work more.
- Public purchases replace a part of private spending: **crowding out**.

[The multiplier is not one number. It depends on how long we count.]

Compare with the predictions of the room. The extra line of the question: after 7 quarters the multiplier is 0.71, and after 8 quarters it is 0.68. So it is below 0.7 from quarter 8.

The textbook says "around 1" in the short run. Investment falls too, because the real interest rate rises.

Numbers printed by the appendix (I.8). The cumulative multiplier over N quarters is the sum of the GDP responses divided by the sum of the purchases responses.

For the policy students: estimated multipliers are contested and depend on monetary policy, the state of the economy and how the spending is financed. In this model, with an active Taylor rule and Ricardian households, the multiplier is about 1 at most. Models with constrained households or a central bank stuck at zero give larger multipliers. Do not present 0.94 as "the" multiplier.

## In this model, more public purchases do not mean more consumption

[The government buys more, so people earn more and consume more. The multiplier must be above 1.]

[Here consumption **falls**, by up to 0.50 percent. The spending lasts for many years, and so do the taxes that pay for it. The multiplier stays below 1.]

The Keynesian-cross intuition (Chapter 11) says more income, more consumption. In this model households look at lifetime wealth: persistent purchases mean higher future taxes, so they consume less and work more.

The multiplier is not a constant of nature: it depends on how long the spending lasts, on monetary policy, and on whether households can borrow.

## Purchases raise GDP and hours, and crowd out consumption

[Adapted from Fig. 15.12 in Jones (2024), based on Smets and Wouters (2007); computed with the model file of Snowdrop and the published estimates. Appendix I, Section I.8.]

How to read it: four panels, 20 quarters. The shock is in percent of GDP, so the GDP response in quarter 1 is the impact multiplier.

Point at: GDP +0.94 at once and declining; consumption −0.11 at once, falling steadily to −0.50; hours up; inflation at most 0.13 points.

## Public spending that ends soon crowds out less

[Let the purchases fade fast: `crhog` = 0.5 in the place of 0.98.]

- A short program costs little in taxes over a whole life. So households do not feel much poorer.
- Consumption does not fall. It even rises a little, with the extra income from work.
- The multiplier in quarter 1 is about [1.1], and not 0.94.

[People look at the income of their whole life (Chapter 16). So spending that lasts crowds out more.]

For home. This is the exercise "Your turn" of Section I.8. A program of one year and a program without an end have different multipliers in this model. The debate on multipliers in the data is open. The model shows one mechanism: taxes in the future.

## The risk premium: households pay more than the rate of the central bank

- In a financial crisis, households and firms pay **more** than the interest rate of the central bank. The difference is the **risk premium** $\varepsilon^b_t$.
- It is added to the real rate in the equation of consumption (I.2), and in the value of capital (I.4).
- It fades fast: 18 percent is left in the next quarter.
- The model file calls it `b`, with another unit and the opposite sign: $b_t = -c_3\,\varepsilon^b_t$.

[Predict before the next figure: which falls most, GDP, consumption, hours, or inflation?]

In the model file, the coefficient of the real rate in the consumption equation is exactly c3. The risk premium does not appear multiplied by c3: the file folds c3 into the shock and calls the product b, and adds it instead of subtracting it.

So b = −c3 εb. A rise in the premium of x points per quarter is a shock b = −c3 x = −0.122 x. Act III needs this to compare with the textbook (the dashed and solid lines of the financial-friction chart).

The file's own header warns about the rescaling; the sign is something you find by reading the equation.

## A higher risk premium lowers consumption most

[Adapted from Fig. 15.13 in Jones (2024), based on Smets and Wouters (2007); computed with the model file of Snowdrop and the published estimates. Appendix I, Section I.9.]

How to read it: two lines. Solid: a shock of −0.25 to the file's b, which reproduces the textbook's chart. Dashed: what the textbook's caption describes, a wedge of 1 point at an annual rate (b = −0.25 c3).

Point at the solid line: consumption falls most, about half a percent, GDP a little less, and everything is largest at once. Then at the dashed line: about eight times smaller.

## Units matter: the chart of the textbook shows a premium of 8 points a year, and not of 1

| Response in quarter 1 | Jones (2024), read off the chart | $b = -0.25$ | Premium of 1 point |
|:------------------------------|:---------------------:|:-----------------:|:-------------------:|
| GDP (%) | −0.47 | −0.43 | −0.05 |
| consumption (%) | −0.55 | −0.52 | −0.06 |
| hours (%) | −0.31 | −0.29 | −0.04 |
| inflation (points) | −0.12 | −0.07 | −0.01 |

[$b = -0.25$ is a premium of $0.25/0.122 = 2.05$ points a quarter, so 8.2 a year. The shape fits the chart. The "1 point" of its text does not.]

Table printed by the appendix (I.9). The textbook's numbers are read off its chart at the trough.

Why the gap: the file rescales the shock by c3 = 0.122 (Act I). A shock of 0.25 in the file's units is 0.25/0.122 = 2.05 points per quarter in the paper's units. The textbook's chart matches that size, not the "1 point" of its caption.

Our responses fade slightly faster, and inflation falls a little less, than in the printed chart; the textbook does not say which version of the model or estimates it plotted.

Your-turn in the appendix: with a persistent wedge (crhob = 0.7), a 1-point wedge lowers GDP by about 0.19 percent, almost four times more. Persistence turns a small wedge into a recession: the reason models built after 2008 put financial frictions at their center (Chapter 14).

## A risk premium that lasts turns a small shock into a recession

[Give the premium of 1 point again, and let it last: `crhob` = 0.7 in the place of 0.18.]

- GDP now falls by about [0.19] percent. The lowest point is in quarter 3.
- This is almost **four times** as much as with the estimated value.
- It is about half of the effect of a policy surprise of the same size.

[A financial crisis does not end in one quarter. So the models after 2008 give more room to financial frictions (Chapter 14).]

For home. This is the exercise "Your turn" of Section I.9. A premium that people expect to last raises the whole path of the rates that households pay.

## A risk premium and a policy surprise: the same signs, at another time

### Risk premium
- hits consumption **directly**
- fades fast: 18 percent is left in the next quarter
- the effect is largest **at once**

### Policy surprise
- works through a rate that the bank **smooths**
- the rate stays high for about a year
- the effect grows until **quarter 4**

[Both raise the rate that households pay. So both lower consumption, GDP, hours, and inflation.]

For home. A question for students: if the central bank did not smooth, which of the two would its surprise look like? (The risk premium: largest at once, and gone fast. The last slider of Act IV shows it.)

## How long a shock lasts matters as much as its size

| Shock | Left in the next quarter | What changes |
|:------------------------------|:---------------------:|:------------------------------------|
| surprise of the central bank | 13% → 50% | largest fall of GDP: 0.35% → [0.65%] |
| risk premium of 1 point | 18% → 70% | largest fall of GDP: 0.05% → [0.19%] |
| public purchases | 98% → 50% | multiplier in quarter 1: 0.94 → [1.1] |

- People look ahead. A high rate that lasts changes the whole path that they expect.
- Purchases for a short time cost little in taxes, so consumption does not fall.

[A financial crisis lasts. So a small risk premium can become a recession (Chapter 14).]

The slides before have each row alone. The numbers come from three exercises of the appendix ("Your turn" in I.6, I.8, and I.9).

- Central bank: with a surprise that lasts, the largest fall is still in quarter 4. Announcing that rates will stay high is a policy tool of its own: forward guidance (Chapter 13).
- Risk premium: the lowest point is now quarter 3. The effect is almost four times larger, and about half of the effect of a policy surprise of the same size.
- Purchases: for a program of one year, consumption even rises a little with the extra income from work. The debate on multipliers in the data is open. The model shows one mechanism: taxes in the future.

Compare the premium with the policy surprise. Both raise the rate that households pay, so both lower consumption, GDP, hours, and inflation. The premium hits consumption directly and fades fast, so its effect is largest at once. The policy rate is smoothed, so its effect builds up until quarter 4.

## A shock that the textbook does not show: investment becomes more efficient

[Computed with the model file of Snowdrop and the estimates of Smets and Wouters (2007); a typical (1 s.d.) shock; related to Chapter 15 of Jones (2024). Appendix I, Section I.10.]

Ask before the picture: is this a supply shock (output up, inflation down) or a demand shock (both up)? It looks like technology, but in the short run it acts like demand.

A shock the textbook does not show. Its size: Smets and Wouters' estimated standard deviation, a typical surprise.

Point at: investment +3 percent at its peak, GDP +0.6, hours up, inflation slightly up. In the short run it looks like a demand shock: more efficient investment raises the demand for investment goods before it raises capacity. Consumption barely moves at first, because the higher real interest rate makes saving attractive; it rises later, when the extra capital pays off.

## Seven shocks, one menu: compare their shapes

[Computed for this deck with the model file, the estimates of Smets and Wouters (2007), and the functions of the appendix (20 quarters; the units of the book). [Appendix I](https://quarcs-lab.github.io/macro102-site/notebooks/appI-the-dsge-model-of-smets-and-wouters.html).]

How to read it: four panels (GDP, consumption, hours, inflation at an annual rate); one button per shock. The axes rescale with each shock, so read the numbers, not the heights.

Do live:
1. Monetary: the hump, trough in quarter 4.
2. TFP: GDP up, hours down at first, inflation down.
3. Government purchases: GDP and hours up, consumption down.
4. Financial friction: everything largest at once.
5. Investment-specific: GDP and hours up, inflation slightly up.
6. Price markup and wage markup: inflation up, GDP down (Act IV comes back to them).

Ask: which shocks move GDP and inflation in the same direction (demand-like), and which in opposite directions (supply-like)? Demand-like: monetary, purchases, financial friction, investment-specific. Supply-like: TFP and the two markups.

## Demand shocks move output and inflation together, and supply shocks move them apart

| Shock | GDP, quarter 1 | Inflation, quarter 1 | Type |
|:-----------------------------------|:---------------:|:----------------:|:------------:|
| surprise of the central bank | −0.20 | −0.16 | demand |
| public purchases | +0.94 | +0.11 | demand |
| risk premium | −0.43 | −0.07 | demand |
| better technology (TFP) | +0.73 | [−0.48] | supply |
| higher markups of firms | −0.11 | [+0.97] | supply |

[After a demand shock, one change of the interest rate helps both. After a supply shock, the central bank must choose.]

This is the AS/AD logic of Chapter 13 in an estimated model. A markup is the part of the price above the cost: when firms want a larger one, prices rise. Two rows are left out: more efficient investment (+0.31 and +0.13, demand) and a higher wage markup (−0.04 and +0.51, supply). The sizes of the shocks are the ones of the textbook, or a typical surprise for the markups. The purchases row has the multiplier of question 5.

Numbers from the live chart's data (the appendix's irf, quarter 1; inflation in points at an annual rate).

The distinction is Chapter 13's AS/AD logic, now in an estimated model. The central bank can offset demand shocks without a trade-off; supply shocks create one (the markup slide in Act IV).

## The same table with all seven shocks

| Shock | GDP, quarter 1 | Inflation, quarter 1 | Type |
|-----------------------------------------|:---------------:|:------------------:|:--------------:|
| surprise of the central bank | −0.20 | −0.16 | demand |
| public purchases | +0.94 | +0.11 | demand |
| risk premium (chart of the textbook) | −0.43 | −0.07 | demand |
| more efficient investment (typical size) | +0.31 | +0.13 | demand |
| better technology (TFP) | +0.73 | −0.48 | supply |
| higher markup of prices (typical size) | −0.11 | +0.97 | supply |
| higher markup of wages (typical size) | −0.04 | +0.51 | supply |

[The same sign in both columns: demand. Different signs: supply.]

For home. GDP in percent, inflation in points a year. The typical size is one estimated standard deviation of the shock.

## The model gives almost the numbers of the textbook

| Shock (size in the textbook) | Shock in the model | This model | Jones (2024) |
|:---------------------------|:---------------------|:----------------------------------------|:------------------------|
| Interest rate +1 point | $\eta^r = 0.25$ | GDP −0.20, then −0.35 in quarter 4 | −0.2, then −0.33 |
| TFP +1 percent | $\eta^a = 1$ | GDP +1.49 in quarter 8; hours −0.63 at first | above 1; hours fall |
| Purchases +1 percent | $\eta^g = 1$ (of GDP) | multiplier 0.94; consumption −0.50 | around 1 |
| Financial friction | $b = -0.25$ | consumption −0.52, GDP −0.43 | −0.55, −0.47 |
| Efficient investment | a typical surprise | investment +3, GDP +0.6 | not shown |

A summary to photograph. The third branch of the mind map.

The financial-friction row is the one with a units story: the textbook's chart is a wedge of 8.2 points a year in the paper's units, not the 1 point of its caption.

Before Act IV, ask: each pattern has a story in Chapter 15 (sticky prices for hours, adjustment costs for consumption, the rule for the hump). How could we test which story is right inside this model? (Change one parameter, solve again, compare.)

# Which frictions matter?

[Act IV]

## An experiment: change one number of the model, solve it again, and compare

| Pattern | Chapter 15 explains it with | We change |
|:-------------------------------------------|:-------------------------------|:----------------------------|
| After better technology, hours fall | sticky prices | $\xi_p$: 0.66 → 0.1 |
| After a rate rise, employment falls and real wages rise | sticky wages | $\xi_w$: 0.74 → 0.3 |
| After a rate rise, consumption falls a lot | costs of changing investment | $\varphi$: 5.49 → 2 |

[Chapter 15 used **one** friction for each pattern. Here all frictions work at the same time, so we can test the explanations.]

The appendix has a function for this (Section I.11). For each value it writes the model file again, solves the model, and computes the responses to the same shock.

ξp and ξw are the shares of prices and of wages that stay the same in a quarter, as in question 1. φ is the cost of changing investment fast.

The first two explanations come from the simple models of Chapter 15. The third one is the explanation of the textbook. The act starts with the first one. The second one is for home, and the third one follows after question 6.

## The experiment in code

[The last line asks: what does a TFP shock do when prices are less and less sticky?]

For home. This is a shorter version of the function of Section I.11, which also stores a color and a style of line. Each pass of the loop writes the model file again, so all weights have the new value.

## Less sticky prices raise GDP faster, but hours still fall at first

[Computed with the model file of Snowdrop and the estimates of Smets and Wouters (2007); related to Fig. 10 of Chapter 15. Appendix I, Section I.11.]

How to read it: four values of ξp; solid = the estimate, dashed = less sticky prices. Panels: GDP, hours, inflation, real wage.

Point at the hours panel: every line starts below zero. Less sticky prices make the fall smaller, not positive.

## Move the Calvo parameter yourself

[Computed for this deck with the model file, the estimates of Smets and Wouters (2007), and the functions of the appendix (a TFP shock of 1 percent; dotted: the flexible economy of the model). [Appendix I](https://quarcs-lab.github.io/macro102-site/notebooks/appI-the-dsge-model-of-smets-and-wouters.html).]

How to read it: the slider sets ξp; amber is hours, blue is GDP; dashed gray lines are the estimate; dotted lavender is hours in the flexible economy (the same at every step). The title reports hours in quarter 1 and the GDP peak.

Do live:
1. Start at the estimate (0.66): hours −0.63.
2. Move to 0.1: hours −0.52, GDP rises faster and higher.
3. Move to 0.8: hours −0.64, GDP slower.

Ask: at which ξp do hours rise at once? (None. The dotted line, the flexible economy, still starts at −0.43.)

## Less sticky prices make GDP rise more, and hours still fall

| After a rise of technology by 1 percent | Largest rise of GDP | Hours in quarter 1 |
|---------------------------------------------|:-------------:|:---------------------:|
| $\xi_p = 0.66$ (the estimate) | 1.49% | [−0.63%] |
| $\xi_p = 0.5$ | 1.64% | −0.60% |
| $\xi_p = 0.3$ | 1.80% | −0.57% |
| $\xi_p = 0.1$ | 1.93% | −0.52% |
| flexible prices **and** wages | 1.59% | [−0.43%] |

[Sticky prices make the fall of hours larger. They are not its only cause.]

For home. The table of Section I.11. The last row is the flexible economy that the model uses for potential output: it keeps habits, the costs of changing investment, and utilization.

## Hours fall even when prices and wages are flexible

| After a rise of technology by 1 percent | Hours in quarter 1 |
|:------------------------------------------------------------|:-------------------:|
| estimated model | −0.63% |
| prices change almost every quarter ($\xi_p = 0.1$) | −0.52% |
| flexible prices **and** flexible wages | [−0.43%] |
| weak habits only ($h = 0.1$) | about −0.3% |
| all frictions weak | [−0.15%] |

[With habits and costs of changing investment, demand rises slowly. So firms need fewer hours at first, even with flexible prices.]

Numbers of the appendix (Section I.11). Ask before you show the rows: if prices were not sticky, would hours rise?

- Rows 1 and 2: the estimate, and prices that change almost every quarter. With ξp = 0.5 the number is −0.60, and with 0.3 it is −0.57.
- Row 3: the flexible economy that the model solves for potential output. It keeps habits, the costs of changing investment, and utilization.
- Row 4: from the exercise of the appendix. Low costs of changing investment alone change almost nothing.
- Row 5: ξp = 0.1, ξw = 0.3, h = 0.1, and φ = 2. Hours are above zero from quarter 2 (+0.07). This is close to the simple labor market of Chapter 15. With only the first two of these changes, hours fall by 0.54 percent.

A second reason works in all rows: people are richer, so they want to work less. Whether hours fall after better technology in the data is still debated.

## Hours stop falling only when habits and the costs of change are weak too

| | Largest rise of GDP | Hours, quarter 1 | Hours, quarter 2 |
|---------------------------------------------------|:-------------:|:------------------:|:------------------:|
| the estimated model | 1.49% | −0.63% | −0.43% |
| prices and wages change often | 1.65% | −0.54% | −0.27% |
| the same, with weak habits and low costs of change | 1.83% | [−0.15%] | [+0.07%] |

[The simple labor market of the textbook has no habits and no costs of change. It is close to the last row.]

For home. The table of Section I.11. Prices and wages that change often: ξp = 0.1 and ξw = 0.3. Weak habits and low costs: h = 0.1 and φ = 2.

The estimation decides which frictions are strong. Whether hours fall after better technology in the data is still debated.

## One friction at a time: hours fall in every case

| We change only | Hours in quarter 1 |
|-----------------------------------------------|:--------------------------:|
| nothing (the estimated model) | −0.63% |
| weak habits, $h = 0.1$ | about −0.3%, the largest change |
| prices that change often, $\xi_p = 0.1$ | −0.52% |
| low costs of changing investment, $\varphi = 2$ | almost the same |
| all of them, and wages that change often | −0.15%, above zero from quarter 2 |

[The frictions help each other: demand rises slowly when **any** of them is strong.]

For home. This is the exercise "Your turn" of Section I.11. When you hear "sticky prices explain it", ask: in which model, and with which other frictions?

## Sticky prices are not the only reason why hours fall

[Hours fall after better technology because prices are sticky. With flexible prices they would rise.]

[Hours fall with flexible prices and wages too, by 0.43 percent. When many frictions work together, a pattern has more than one cause.]

A misconception the textbook's simple models invite: each one isolates one friction, so students attribute each pattern to one cause.

The broader lesson: in a model with many frictions, the "cause" of a pattern is often several frictions together. That is the thesis of the deck.

## With flexible wages, inflation and the real wage fall more

[Computed with the model file of Snowdrop and the estimates of Smets and Wouters (2007); related to Figs. 6 and 7 of Chapter 15. Appendix I, Section I.11.]

Ask before the picture: with less sticky wages, does the real wage fall more or less after a rate rise? With sticky wages only (Chapter 15), it rises. Here prices are sticky too.

How to read it: three values of the Calvo wage parameter ξw: 0.74 (estimate), 0.5, 0.3. Panels: GDP, hours, inflation, real wage.

Point at the real-wage panel: the lowest point is −0.14 at the estimate, −0.43 with ξw = 0.3.

## Flexible wages move prices, and sticky wages move quantities

| | GDP | Hours | Inflation | Real wage |
|-------------------------------|-------|-------|-----------|-----------|
| $\xi_w = 0.74$ (estimate) | −0.35 | −0.23 | −0.20 | −0.14 |
| $\xi_w = 0.5$ | −0.32 | −0.19 | −0.30 | −0.29 |
| $\xi_w = 0.3$ | −0.31 | −0.17 | −0.35 | −0.43 |

[Here prices are sticky too, so the real wage falls together with employment. With sticky wages only (Chapter 15), it rises.]

Largest responses within 20 quarters, printed by the appendix (I.11).

Mechanism: more flexible wages → the real wage falls more → marginal cost (I.7) and inflation fall more → the economy adjusts through prices rather than quantities, so GDP and hours fall a little less.

Link to Chapter 15, Fig. 7: with sticky wages only, a monetary tightening raises the real wage and lowers employment (countercyclical real wage). Here prices are sticky too, so the real wage falls a little.

## People with habits

[Notebook question 6 · 4 minutes]

[The central bank surprises with 1 point, and the rate fades slowly. Without habits, consumption falls most at once, by almost 1 percent.]

1. **Predict.** Now habits are strong: people compare with the last quarter. Is the largest fall smaller or larger? Does it come at once, after a year, or after three years?
2. **Test.** Run the cell. Then write **0.71** for **habit**.
3. **Explain.** The interest rate is highest in quarter 1. Why does consumption still fall after that?

[**Finished early?** Write 0.4, and then 0.9. What happens to the quarter of the largest fall?]

The cell has only the consumption equation (I.2), without hours of work, and the real rate falls by the same share in each quarter. Students change the first line only. A surprise of 1 point a year is 0.25 a quarter. The sum in the loop is the rate of today and of all later quarters.

The next slides give the answer. Collect predictions first.

## With habits, the largest fall is half as large, and it comes after a year

| Largest fall of consumption | No or weak habits | Strong habits |
|:------------------------------------|:------------------------:|:------------------------:|
| The equation alone ($h = 0$, then 0.71) | 0.99%, quarter 1 | [0.52%, quarter 4] |
| The whole model ($h = 0.1$, then 0.71) | 0.60%, quarter 1 | [0.35%, quarter 4] |

- People do not want to be far from the consumption of the last quarter. So they go down in small steps.

[Habits give the hump: a smaller fall, and a later one.]

Compare with the predictions of the room. The first row is the cell of the notebook, with h = 0 and h = 0.71. The second row is the full model of the appendix, with h = 0.1 and h = 0.71.

Why is the full model smaller? In it, the rule answers at once, so the rate rises by 0.75 points and not by 1. The cell keeps the path of the rate fixed, and it leaves out hours of work. The quarter of the lowest point is the same.

The extra line of the question: with h = 0.4 the largest fall is 0.73 percent in quarter 2, and with h = 0.9 it is 0.28 percent in quarter 7. Stronger habits: smaller and later.

Habits entered these models because responses with a hump fit the data better (Christiano, Eichenbaum, and Evans 2005).

## What strong habits do to the two weights of the equation

### Without habits, $h = 0$
- $c_1 = 0$: the last quarter does not count
- $c_3 = 1/\sigma_c = 0.72$
- consumption jumps at once when the rate moves

### With $h = 0.71$
- $c_1 = 0.415$: the last quarter holds it back
- $c_3 = 0.122$
- consumption moves slowly, and in a **hump**

[With habits, the real rate of one quarter has only a sixth of the weight.]

For home. The two weights are the ones of equation (I.2) in Act I. 1/σc = 1/1.3952 = 0.717, and 0.717 divided by 0.122 is 5.9.

Habits came into these models because the data show a hump in the response of consumption to a policy surprise (Christiano, Eichenbaum, and Evans 2005).

## Habits shape consumption, and the costs of change shape investment

| Largest falls after a surprise of 1 point | GDP | Consumption | Investment |
|:------------------------------------------|:-------:|:-------------:|:------------:|
| estimated model | −0.35 | −0.35 | −0.58 |
| low cost of changing investment ($\varphi = 2$) | −0.45 | [−0.35] | [−1.08] |
| high cost ($\varphi = 10$) | −0.32 | −0.35 | −0.38 |
| weak habits ($h = 0.1$) | −0.49 | [−0.60] | −0.80 |

[The textbook explains the large fall of consumption with the costs of changing investment. In this model, the habits do it.]

Numbers in percent, Section I.11 of the appendix. The middle case h = 0.4: −0.44, −0.49, and −0.73. Read the column of consumption from top to bottom: it moves only in the last row. Consumption falls about as much as GDP because GDP falls less than one expects: investment is held back by its costs, and lower utilization takes a part of the shock.

Largest falls within 20 quarters, printed by the appendix (I.11).

The second branch of Act IV in the mind map.

So the textbook's explanation (adjustment costs make consumption fall a lot) does not hold in this model: φ changes the investment response a lot and the consumption trough not at all. What makes consumption's fall similar to GDP's is that GDP falls less than you might expect.

## Weaker habits make consumption fall more, and sooner

[Computed with the model file of Snowdrop and the estimates of Smets and Wouters (2007); related to Chapter 15 of Jones (2024). Appendix I, Section I.11.]

How to read it: three values of h: 0.71 (estimate), 0.4, 0.1. Panels: GDP, consumption, investment, hours.

Point at the consumption panel: with h = 0.1 consumption falls about 0.6 percent at once and its trough comes at once; at the estimate it falls 0.2 at once and its trough comes after a year.

## Move the habit parameter

[Computed for this deck with the model file, the estimates of Smets and Wouters (2007), and the functions of the appendix (a monetary shock of 1 point at an annual rate). [Appendix I](https://quarcs-lab.github.io/macro102-site/notebooks/appI-the-dsge-model-of-smets-and-wouters.html).]

How to read it: the slider sets h; green is consumption, blue is GDP; dashed gray lines are the estimate. The title reports consumption at once and its lowest point.

Do live:
1. Estimate (0.71): consumption lowest −0.35 in quarter 4: a hump.
2. h = 0.1: lowest −0.60, at once: no hump.
3. h = 0.85: lowest −0.27, later.

The hump in consumption comes from habits: the equation's c1 term.

## Move the adjustment cost

[Computed for this deck with the model file, the estimates of Smets and Wouters (2007), and the functions of the appendix (a monetary shock of 1 point at an annual rate). [Appendix I](https://quarcs-lab.github.io/macro102-site/notebooks/appI-the-dsge-model-of-smets-and-wouters.html).]

How to read it: the slider sets φ; rose is investment, green is consumption; dashed gray lines are the estimate. The title reports the lowest points of both.

Do live:
1. Estimate (5.5): investment −0.58, consumption −0.35.
2. φ = 2: investment −1.08, almost twice as much; consumption still −0.35.
3. φ = 10: investment −0.38; consumption still −0.35.

The consumption line barely moves with φ. Adjustment costs shape investment, not consumption.

## A surprise that is over at once

[Notebook question 7 · 3.5 minutes]

[The cell is the one of question 6 with strong habits. Consumption falls by 0.52 percent at most. Now the central bank does not smooth: its rate is back to normal after one quarter.]

1. **Predict.** The first quarter has the same rate as before. Is the largest fall now half of 0.52, a quarter, or a tenth?
2. **Test.** Run the cell. Then write **0** for **smoothing**.
3. **Explain.** What do people look at when they decide how much to spend today?

[**Finished early?** Write 0.90, a bank that smooths more. How large is the fall?]

The equation is the one of question 6. Remind the room of question 2: the central bank of the United States moved in small steps for two years. Many students say half, because the first quarter is the same.

The next slides give the answer. Collect predictions first.

## Without smoothing, the fall is only a tenth

| Smoothing, $\rho$ | All rates to come, added up | Consumption, the equation alone | GDP, the whole model |
|:-------------|:-----------------:|:-------------------:|:-------------------:|
| 0 | 0.25 | [−0.05%] | [−0.05%] |
| 0.5 | 0.5 | −0.13% | −0.12% |
| 0.82 | 1.4 | [−0.52%] | [−0.35%] |
| 0.9 | 2.5 | −1.12% | −0.59% |

[People look at **all** the rates that they expect, and not only at the rate of today.]

Compare with the predictions of the room: 0.05 of 0.52 is a tenth. The first quarter has the same rate in every row, 0.25 points. What differs is the path that people expect. This is why the central bank of question 2 can move the economy with small steps.

The second column is 0.25/(1 − ρ): 0.25 today, plus ρ times 0.25, and so on. With 0 the largest fall comes at once, although people have habits: the late lowest point needs both habits and smoothing. The sum with 0.82 is 5.6 times the one with 0. The fall is ten times larger, because the high rates also come while habits still hold consumption down.

The last column has the largest falls of GDP in the model of the appendix (Section I.11, and the live figure for 0.9). The two last columns are different variables, but consumption and GDP fall by almost the same.

A stronger answer to inflation makes the falls smaller: with rπ = 1.5 GDP falls by 0.41 percent and inflation by 0.26 points, and with rπ = 3 by 0.30 percent and 0.14 points. People know that the bank will push inflation back hard, so it moves less in the first place.

## Why habits and smoothing matter, in five steps

| Step | Reason |
|:-------------------------------------------------------------|:--------------------------------------------|
| $c_t = c_1\,c_{t-1} + (1-c_1)\,c_{t+1} - c_3\,R_t$ | equation (I.2), with real rate $R_t$ |
| $c_{t+1} - h\,c_t = (c_t - h\,c_{t-1}) + \tfrac{1-h}{\sigma_c}\,R_t$ | multiply by $1+h$, and put in order |
| $c_t - h\,c_{t-1} = -\tfrac{1-h}{\sigma_c}\,(R_t + R_{t+1} + \ldots)$ | use step 2 again for each later quarter |
| $R_t + R_{t+1} + \ldots = R_t/(1-\rho)$ | the rate fades: $R_{t+1} = \rho R_t$ |
| $-\tfrac{0.29}{1.4} \times 0.25/0.18 = -0.29$ percent | quarter 1, with $h = 0.71$ and $\rho = 0.82$ |

[Habits $h$ carry the past into today. Smoothing $\rho$ carries the future into today.]

Step 1: c1 = h/(1 + h) and c3 = (1 − h)/(σc (1 + h)), as on the slide of equation (I.2). To keep the letters simple, h stands for h/γ here, and γ is 1.0043. We leave out hours of work, and we write what people expect as what will happen.

Step 2: after the multiplication, the left side is (1 + h) c. Take h c to the other side.

Step 3: the difference of today is the difference of tomorrow less the rate term. Put in the difference of tomorrow, then the one after it, and so on. Far in the future consumption is back at its trend.

Step 5: this is the first dot of question 6, −0.288 percent. The second one: 0.71 × (−0.288) − 0.207 × 0.82 × 1.389 = −0.440 percent. So consumption goes on falling although the rate is lower.

## Without smoothing, a policy surprise is over in a quarter

[Computed with the model file of Snowdrop and the estimates of Smets and Wouters (2007); related to Chapters 12 and 13 of Jones (2024). Appendix I, Section I.11.]

How to read it: three values of ρ: 0.82 (estimate), 0.5, 0. Panels: GDP, inflation, the interest rate, consumption.

Point at the interest-rate panel: without smoothing the rate is back to normal in the next quarter. Then at GDP: the fall shrinks to about 0.05.

## Move the smoothing parameter

[Computed for this deck with the model file, the estimates of Smets and Wouters (2007), and the functions of the appendix (a monetary shock of 1 point at an annual rate). [Appendix I](https://quarcs-lab.github.io/macro102-site/notebooks/appI-the-dsge-model-of-smets-and-wouters.html).]

How to read it: the slider sets ρ; amber is the interest rate (points, annual), blue is GDP; dashed gray lines are the estimate. The title reports the lowest GDP and the rate in quarter 4.

Do live:
1. ρ = 0: GDP lowest −0.05.
2. ρ = 0.5: −0.12. ρ = 0.7: −0.22.
3. Estimate (0.82): −0.35.
4. ρ = 0.9: −0.59.

The effect grows fast as ρ approaches 1: the expected path of rates gets longer.

## Smoothing makes a surprise strong, and a strong answer to inflation makes it weaker

| | Largest fall of GDP | Largest fall of inflation |
|------------------------------------------|:---------------------:|:---------------------------:|
| the estimate ($\rho = 0.82$, $r_\pi = 2.03$) | −0.35% | −0.20 points |
| less smoothing, $\rho = 0.5$ | −0.12% | −0.04 points |
| no smoothing, $\rho = 0$ | [−0.05%] | −0.01 points |
| weaker answer to inflation, $r_\pi = 1.5$ | −0.41% | −0.26 points |
| stronger answer to inflation, $r_\pi = 3$ | −0.30% | −0.14 points |

[People know that the bank will push inflation back. So with a stronger answer, inflation moves less from the start.]

For home. The table of Section I.11, for a surprise of 1 point.

## Higher markups raise inflation and lower output: the inflation shocks of Chapter 13

[Computed with the model file of Snowdrop and the estimates of Smets and Wouters (2007); typical (1 s.d.) shocks; related to Chapter 13 of Jones (2024). Appendix I, Section I.10.]

A markup is the part of a price above the cost, or the part of a wage above what households ask for. The price markup raises inflation by about 1 point at once, it is back within two years, and the real wage falls. The wage markup raises the real wage, lasts much longer (97 percent is left in the next quarter), and lowers GDP and hours for years. In the variance decompositions of Smets and Wouters (2007), markup shocks explain most movements of inflation, and the wage markup a large part of output at long horizons. We cite this result and did not compute it.

How to read it: two shocks on one chart. Blue: price markup; teal: wage markup. Typical surprise sizes (estimated standard deviations), since the textbook gives none.

Point at inflation: the price markup raises it by about 1 point at once and it is back within two years; the wage markup raises it less but for much longer. Then at GDP: both lower it, the wage markup for many years.

## Two supply shocks: one is short, and one lasts for years

### Higher markup of prices
- inflation rises by about **1 point** at once
- it is back to normal within two years
- the real wage **falls**: prices rise faster than wages

### Higher markup of wages
- the real wage rises
- the shock lasts long: 97 percent is left in the next quarter
- GDP and hours are lower **for years**

[Smets and Wouters (2007): markup shocks explain most movements of inflation, and the markup of wages a large part of output over many years.]

For home. Both are inflation shocks of Chapter 13: inflation rises, the rule raises the rate, and GDP and hours fall.

The last sentence cites the paper. The appendix did not compute it.

## Should the central bank fight inflation that comes from higher markups?

[Firms want larger markups, and prices rise. How hard should the central bank answer?]

### What the model predicts
- A stronger answer lowers inflation a little.
- It costs **more** output.
- After a supply shock, the bank cannot save both.

### What it leaves out
- How much a society dislikes inflation, and how much a recession.
- How long the shock lasts: nobody knows this on the first day.

From the appendix's Your-turn task in I.10.

Policy discussion for the public-policy students: ask which shocks of the last years looked like this one. The model shows the choice, and does not make it. The answer depends on how much weight society puts on inflation versus output, and on how persistent the shock is.

## With the numbers of the file, a policy surprise is almost twice as strong

[Computed with the model file of Snowdrop, its own numbers, and the estimates of Smets and Wouters (2007); related to Chapter 15 of Jones (2024). Appendix I, Section I.12.]

How to read it: solid = the published estimates; dashed = the file's own calibration (with the corrected equation). Same shock, same equations.

Point at GDP: −0.35 against −0.59. Inflation: −0.20 against −0.41.

The table of the appendix (Section I.12). With the published estimates the largest falls are 0.354 percent for GDP and 0.198 points for inflation, with or without the missing factor. With the numbers of the file they are 0.593 and 0.407. The factor changes only the response to the investment shock: investment peaks at 3.129 percent with it and at 3.169 without it, and at 3.391 with the numbers of the file.

A file with the right equations and the wrong numbers gives confident and wrong answers.

## The corrected equation changes little, and the numbers change a lot

| Largest response | GDP, policy surprise | Inflation, policy surprise | Investment, investment shock |
|------------------------------|:------------:|:---------------:|:----------------:|
| estimates, corrected (I.6) | −0.354 | −0.198 | 3.129 |
| estimates, as published | −0.354 | −0.198 | 3.169 |
| numbers of the file, corrected | [−0.593] | [−0.407] | 3.391 |

[Right equations with wrong numbers give a confident and wrong answer. Compare the numbers of a file with the paper that it follows.]

For home. The table of Section I.12: the largest response within 20 quarters, in percent, and in points a year for inflation. The missing factor multiplies only the shock to the efficiency of investment. With the numbers of the file, a policy surprise lowers GDP 1.7 times as much, and inflation twice as much.

## The frictions work together

**Hours after better technology**

They fall with sticky prices, and less with flexible prices. They stop falling only when habits and the costs of change are weak too.

**Consumption after a rate rise**

Habits give it its shape. The costs of change move investment.

**The size of a policy surprise**

It comes from smoothing. Without it, GDP falls by 0.05 percent, and not by 0.35.

**Supply shocks**

Higher markups raise inflation and lower output. The rule can save only one of them.

[No single friction explains the patterns of Chapter 15.]

For home: Act IV on one slide. Choose one explanation of Chapter 15, and say how the estimated model changes it.

## Act IV in one table: the experiments

| Experiment | We change | Result |
|-------------------------------|--------------------------------|--------------------------------------------------------------|
| Prices, technology | $\xi_p$: 0.66 → 0.1 | hours −0.63 → −0.52; flexible economy −0.43 |
| All frictions, technology | also $\xi_w = 0.3$, $h = 0.1$, $\varphi = 2$ | hours −0.15 at first, above zero from quarter 2 |
| Wages, policy surprise | $\xi_w$: 0.74 → 0.3 | real wage −0.14 → −0.43; inflation −0.20 → −0.35 |
| Habits, policy surprise | $h$: 0.71 → 0.1 | consumption −0.35 → −0.60, and at once |
| Costs of change, policy surprise | $\varphi$: 5.49 → 2 | investment −0.58 → −1.08; consumption the same |
| Smoothing, policy surprise | $\rho$: 0.82 → 0 | GDP −0.35 → −0.05 |
| Numbers of the file, policy surprise | all 29 values | GDP −0.35 → −0.59 |

For home: a summary to photograph. Every number is in Section I.11 or I.12 of the appendix.

## A skeptic: with seven shocks and many frictions, the model can fit anything

[A skeptic says: "The data chose seven shocks and many frictions, so it fits. But what is a wage markup shock? We cannot use this for policy."]

[Reply: a serious point. Chari, Kehoe, and McGrattan (2009) say that some shocks are not structural. Del Negro and others (2007) find a good fit, with signs of errors. Christiano, Eichenbaum, and Trabandt (2018) answer that evidence supports each friction. Switching frictions off shows which result needs which assumption.]

Present both sides fairly; this is a live debate.

- Chari, Kehoe and McGrattan (2009, AEJ: Macroeconomics) argue that New Keynesian models like Smets–Wouters are "not yet useful for policy analysis": some shocks (notably the wage markup shock) are hard to interpret and could be other things (for example, changes in labor supply), with different policy implications.
- Del Negro, Schorfheide, Smets and Wouters (2007, Journal of Business and Economic Statistics) compare the model with a less restricted vector autoregression around it (DSGE-VAR) and find that the model's restrictions are useful but not exactly right.
- Christiano, Eichenbaum and Trabandt (2018, Journal of Economic Perspectives) defend the approach and describe how later models added financial frictions and other features.

Structural means that a shock has one clear cause, and that it stays the same when policy changes.

Connect to Act IV: the experiments showed that conclusions about causes (why hours fall, why consumption falls) depend on frictions whose strength the data chose. That is both the model's strength and the skeptic's point.

## Two minutes about one central bank

[Notebook question 8 · to present after class · 3.5 minutes]

[Does the central bank of your country move in small steps, and what does output do after a high rate? Use one graph and one number.]

1. **Choose.** Take one country and one period since 1990. Write what you expect: small steps or large ones, and how long until output is lowest?
2. **Look.** Write its name in the first line, and run the three cells.
3. **Prepare.** Keep one graph. Write the fact, the number, and one reason why output could have moved without the central bank.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. The second graph has about 40 countries, for example Mexico, Japan, South Korea, Bolivia, the United Kingdom, and Canada. Members of the euro have no rate of their own today. For a country without short-run output, the third graph is enough: what did inflation do after the high rate?

This question has no answer in the slides. Every student brings a different one.

## Back to 1981

| | GDP is lowest |
|:----------------------------------------------------|:------------------------------------------:|
| One surprise in the model | 3 quarters after it |
| Four surprises in a row in the model | 5 quarters after the first one |
| United States | [6 quarters] after the highest rate |

- **Habits:** people reduce consumption in small steps.
- **Smoothing:** a high rate today means high rates to come.
- **The rule:** inflation was above 10 percent in 1981. So a part of the 19.1 percent was an answer to it, and not a surprise.

Return to the number of the first slide, and to the answers on the board. Ask one student to explain the six quarters in three sentences.

Inflation in the United States: 13.5 percent in 1980, 10.4 in 1981, 6.2 in 1982, and 3.2 in 1983. The model separates the two parts of a high rate: the rule, and the surprise. We did not measure how large the surprises of 1981 were.

What the class cannot explain: the size. Four surprises of 1 point lower GDP by 1.35 percent, and output was 7.3 percent below potential at the end of 1982. The surprises may have been larger, other shocks came at the same time, and the two numbers do not measure the same thing: the model compares with a path without the shock, and the data compare with an estimate of potential GDP. The years from 1966 to 2004, and so also 1981, are in the data of Smets and Wouters.

## Common errors in the code, and how to correct them

| What you see | Why | What to do |
|--------------------------------------------|----------------------------------------------------|--------------------------------------------|
| `could not convert string to float: 'inv_gamma_pdf'` | the layout of the estimation block | remove the block, as `write_sw` does |
| a plausible chart, residual 0.02 | Klein fails on this model | `Solver="AndersonMoore"`; check residuals |
| "unable to find solution" | Villemot fails on this model | Anderson and Moore, or Binder and Pesaran |
| a change of a parameter has no effect | some weights are computed only when the file is read | write the file again: `load_sw()` |
| risk premium: wrong sign or size | the `b` of the file is $-c_3\varepsilon^b$ | a rise of $x$ points is `b` $= -c_3 x$ |
| responses 4 times off | rates are quarterly in the model | × 4 for annual rates, as `irf` does |
| a crash after setting a Calvo parameter to 0 or 1 | $\xi$ is in a denominator | values strictly between 0 and 1 |

The appendix's table (I.13), for students who open the appendix.

Rows 1, 4, and 5 are about the model file (Act I), and rows 2, 3, and 6 about solving and units (Act II). Row 4 is a trap without an error message: the model solves, the chart looks fine, and the answer mixes old and new numbers. The last row: κp and κw divide by ξ, so ξ = 0 gives a division by zero; ξ = 1 makes the slope 0, and prices never move.

## Go further: estimate the model, derive it, and see where it is used

### Estimate
- the steps of Appendix H.11 and H.12, with seven series of data
- the data: the replication files, or FRED (Appendix B)
- 36 parameters: the computer needs a long time

### Derive and use
- the derivations: Smets and Wouters (2007) and its online appendix; Galí (2015); Del Negro and Schorfheide (2012)
- why each friction: Christiano, Eichenbaum, and Evans (2005)
- a version for the euro area (Smets and Wouters, 2003); the model of the New York Fed (Del Negro et al., 2013)

The appendix's Section I.13, plus pointers to where models of this family are used.

Christiano, Eichenbaum and Evans (2005) chose the frictions to match the responses of the U.S. economy to a monetary shock estimated without a model (a VAR). That is why the Smets–Wouters monetary responses look so much like the data.

Smets and Wouters first estimated the model on euro-area data (2003, Journal of the European Economic Association); the U.S. version (2007) is the one Chapter 15 uses. The FRBNY DSGE model (Del Negro et al., 2013) builds on it, adding financial frictions.

## What to remember from this appendix

- **The model** puts habits, sticky prices, sticky wages, and a policy rule into 14 equations. In five of them, people look ahead.
- **Checking** is part of solving. A residual found the solver that was wrong.
- **Shocks:** a rate rise lowers GDP most after a year. Better technology first lowers hours. Lasting public purchases crowd out consumption.
- **Frictions work together.** With habits and smoothing, the effect of a rate rise comes late. Smoothing also makes it large.

The five equations that look ahead are consumption, investment, the value of capital, inflation, and wages.

One takeaway per act, in the order of the mind map's branches. Ask students which one surprised them most.

##

Walk the four branches in a minute each: The model, read with care (top left); Solving and checking (top right); Chapter 15's figures recomputed (bottom left); Which frictions matter? (bottom right). Then the main idea on the slide that follows.

## With habits and smoothing together, the effect of a rate rise comes late, and no single friction explains every pattern

[Open Appendix I in Colab, and run every experiment yourself]

The thesis of the appendix and of the mind map. The Smets–Wouters model joins all the pieces of Chapter 15 in one estimated system, and with the published estimates it reproduces the textbook's impulse responses almost number for number. Getting there took care: a solver that gave wrong answers, a model file with other numbers and a corrected equation, and shock units to translate. Experiments then show that the frictions work together.

## Sources: figures, model, and software

- **Recomputed textbook charts (monetary policy: GDP and four panels; TFP; government purchases; financial friction).** Adapted from Figs. 15.9–15.13 in Jones (2024), based on Smets and Wouters (2007); computed with the model file of Snowdrop and the published estimates; [Appendix I](https://quarcs-lab.github.io/macro102-site/notebooks/appI-the-dsge-model-of-smets-and-wouters.html), Sections I.6 to I.9.
- **Other charts (TFP over ten years; investment-specific and markup shocks; the four experiments with frictions; the numbers of the file).** Our computations in Appendix I, Sections I.7 and I.10 to I.12.
- **Live charts (five).** Built for this deck with the functions `load_sw` and `irf` of the appendix; they give the numbers that the appendix prints.
- **Parameters.** The posterior mode of Smets and Wouters (2007, Table 1), from the mode file of the replication by Pfeifer ([github.com/JohannesPfeifer/DSGE_mod](https://github.com/JohannesPfeifer/DSGE_mod)).
- **Model file.** `supplements/models/COVID19/sw_model.yaml` in Snowdrop, with the missing factor of equation (8) (Del Negro and Schorfheide, 2012).
- **Interest rate and output of the United States.** Board of Governors of the Federal Reserve System and U.S. Bureau of Economic Analysis, through FRED; U.S. Congressional Budget Office; library `pymacro102` 0.8.0.
- **Tables from the class notebook.** The labor market of Chapter 15 (`pymacro102` 0.8.0); sums of the responses of Appendix I; the consumption equation (I.2) and the Phillips curve (I.8) in a short form, with the published estimates.
- **Software.** Snowdrop, commit 47a63b2 of 3 October 2026, [github.com/gumilevskij/Framework](https://github.com/gumilevskij/Framework) (GNU GPL).
- **Book appendix.** [Intermediate Macroeconomics: An Interactive Python Approach, Appendix I: The DSGE Model of Smets and Wouters](https://quarcs-lab.github.io/macro102-site/notebooks/appI-the-dsge-model-of-smets-and-wouters.html).

## Sources: research cited

- Chari, V. V., Kehoe, P. J., and McGrattan, E. R. (2009). New Keynesian models: not yet useful for policy analysis. *American Economic Journal: Macroeconomics* 1(1), 242–266.
- Christiano, L. J., Eichenbaum, M., and Evans, C. L. (2005). Nominal rigidities and the dynamic effects of a shock to monetary policy. *Journal of Political Economy* 113(1), 1–45.
- Christiano, L. J., Eichenbaum, M. S., and Trabandt, M. (2018). On DSGE models. *Journal of Economic Perspectives* 32(3), 113–140.
- Del Negro, M., and Schorfheide, F. (2012). Notes on New-Keynesian models. Unpublished notes, cited in the header of the model file.
- Del Negro, M., Schorfheide, F., Smets, F., and Wouters, R. (2007). On the fit of New Keynesian models. *Journal of Business and Economic Statistics* 25(2), 123–143.
- Del Negro, M., et al. (2013). The FRBNY DSGE model. Federal Reserve Bank of New York Staff Report 647.
- Galí, J. (2015). *Monetary Policy, Inflation, and the Business Cycle*, 2nd ed. Princeton University Press.
- Goumilevski, A., and Otterson, J. (2025). Snowdrop: Python package for DSGE modeling. *Journal of Open Source Software* 10(112), 8197. [doi:10.21105/joss.08197](https://doi.org/10.21105/joss.08197)
- Smets, F., and Wouters, R. (2003). An estimated dynamic stochastic general equilibrium model of the euro area. *Journal of the European Economic Association* 1(5), 1123–1175.
- Smets, F., and Wouters, R. (2007). Shocks and frictions in US business cycles: a Bayesian DSGE approach. *American Economic Review* 97(3), 586–606. [doi:10.1257/aer.97.3.586](https://doi.org/10.1257/aer.97.3.586)
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton (Chapter 15, and Chapters 5, 11–13, 16–17 for the pieces).

## Three questions that the book answers

1. How strongly does consumption react to the interest rate when habits are as strong as 0.9? (Section I.3)
2. Better technology stays almost forever. Do people still work less at first? (Section I.7)
3. A central bank answers a markup shock twice as hard. How much inflation does it save, and how much output does it lose? (Section I.10)

[Read and run Appendix I online](https://quarcs-lab.github.io/macro102-site/notebooks/appI-the-dsge-model-of-smets-and-wouters.html). Look for "Your turn": each exercise has an answer.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions. They are the exercises "Your turn" of Sections I.3, I.7, and I.10, with code to run and an answer.
