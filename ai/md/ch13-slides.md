# Lecture slides: 13. Stabilization Policy and the AS/AD Framework

The deck: https://quarcs-lab.github.io/macro102-site/slides/ch13/

## Inflation rose to 65%, and the central bank of Türkiye cut its interest rate in half

[19% → 9.5%]
[Interest rate of the central bank of Türkiye, from the spring of 2021 to the end of 2022]

[In the same months, inflation without food and energy rose from 17% to 65%. What should a central bank do when inflation rises, and what happens when it does the opposite?]

Ask the room: inflation goes from 17 to 65 percent. You run the central bank. What do you do with the interest rate, and how much? Let three students give a number, and leave the numbers on the board. The class comes back to this case before the end, with one explanation from each act.

The numbers come from the data of Fig. 16 and from practice problem 5 of the book chapter: the policy rate (Bank for International Settlements) was 19 percent in the second quarter of 2021 and 9.5 percent in the fourth quarter of 2022. Core inflation (OECD, without food and energy) was 16.6 percent and then 65.0 percent.

Do not explain it yet. Say only that this central bank did the opposite of the rule of this class.

## Today: three questions

- **What does a rule for the interest rate do?** It turns the short-run model into one diagram, AS/AD.
- **How does the economy return to normal?** An oil shock, a lower target, and a boom, year by year.
- **Do real central banks follow a rule, and who can lower inflation cheaply?** The United States, the United Kingdom, and the value of trust.

These are the three acts of the deck and the three branches of the mind map on the title slide.

Do not give the results yet. Students find most of them in the notebook: how long a shock lasts, what lower inflation costs, and what trust is worth.

Chapters 11 and 12 built the pieces: the IS curve and the Phillips curve, with the central bank choosing the real interest rate case by case. Here the bank follows a fixed recipe.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch13/ch13-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/ch13-stabilization-policy-and-the-as-ad-framework.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch13/ch13-class-notebook.ipynb", "sections": {"rule": ["The policy rule and the AD curve", "the-policy-rule-and-the-ad-curve"], "nominal": ["The rule for the nominal interest rate", "the-rule-for-the-nominal-interest-rate-and-richer-rules"], "ad": ["The aggregate demand curve", "fig.-1-the-aggregate-demand-curve"], "tough": ["An aggressive monetary policy rule", "fig.-3-an-aggressive-monetary-policy-rule"], "as": ["The Phillips curve as the AS curve", "the-phillips-curve-as-the-as-curve"], "asad": ["The AS/AD framework", "fig.-5-the-asad-framework"], "model": ["The AS/AD model: steady state and dynamics", "the-asad-model-steady-state-and-dynamics"], "shock": ["The first year after an inflation shock", "fig.-6-the-initial-response-to-an-inflation-shock"], "return": ["Three periods after an inflation shock", "fig.-8-three-periods-after-an-inflation-shock"], "episode": ["The effects of an inflation shock", "fig.-9-the-effects-of-an-inflation-shock-summary"], "disinflation": ["The dynamics of disinflation", "fig.-11-the-dynamics-of-disinflation"], "demand": ["A positive aggregate demand shock", "event-3-a-positive-aggregate-demand-shock"], "loop": ["The whole demand shock", "fig.-15-a-positive-aggregate-demand-shock-summary"], "fed": ["The federal funds rate, actual and predicted", "fig.-16-the-fed-funds-rate-actual-and-predicted"], "gaps": ["How closely does the Fed follow the rule?", "key-numbers-how-closely-does-the-fed-follow-the-rule"], "usloops": ["Inflation-output loops in the United States", "fig.-17-inflation-output-loops-in-the-u.s.-economy"], "loops": ["Loops in other countries", "loops-in-other-countries"], "vintages": ["Two vintages of the same year", "key-numbers-two-vintages-of-the-same-year"], "forecasts": ["Forecasting and the Great Recession", "fig.-18-forecasting-and-the-great-recession"], "oecd": ["Inflation in the OECD", "fig.-19-inflation-in-the-oecd"], "trust": ["Expectations and credibility", "expectations-and-credibility"], "free": ["Costless disinflation", "fig.-20-costless-disinflation-by-coordinating-expectations"], "uk": ["Nearly 300 years of inflation in the United Kingdom", "fig.-21-nearly-300-years-of-inflation-in-the-united-kingdom"], "end": ["Concluding remarks", "concluding-remarks"]}};

# A rule and one diagram

[Act I]

## The short-run model so far: two curves and a central bank

$$\text{IS:}\quad \widetilde{Y}\!_t = \bar{a} - \bar{b}\,(R_t - \bar{r}) \qquad\qquad \text{Phillips:}\quad \Delta\pi_t = \bar{\nu}\,\widetilde{Y}\!_t + \bar{o}$$

- $\widetilde{Y}\!_t$ is short-run output: how far output is from potential, in percent.
- **IS:** a real interest rate $R$ above its normal level $\bar{r}$ lowers spending. $\bar{b}$ says how much. $\bar{a}$ is a demand shock.
- **Phillips:** a boom raises inflation $\pi$. $\bar{\nu}$ says how much. $\bar{o}$ is a price shock.

[In Chapter 12, the central bank chose $R$ for each shock. Now it announces a rule.]

The IS curve (Chapter 11): spending falls below normal when the real interest rate R is above the marginal product of capital r̄; ā is the aggregate demand shock and b̄ the interest sensitivity. The Phillips curve (Chapter 12): inflation rises when output is above potential, plus any inflation shock ō, such as an oil price jump.

Notation of the book chapter: a bar marks a parameter (ā, b̄, m̄, ν̄, ō, r̄, π̄), a tilde marks short-run output, the subscript t counts years.

The baseline numbers used in every figure: target π̄ = 2 percent, Taylor's policy response m̄ = 1/2, interest sensitivity b̄ = 2 (Chapter 11's example), Phillips-curve slope ν̄ = 1. The shocks: ō = 2 for one period, ā = 2 for nine periods, and a cut in the target from 4 to 2 percent.

Ask: what does a central bank really observe each month? (Inflation, quickly. The output gap, only roughly and with revisions. Act III comes back to this.)

## A policy rule turns inflation into an interest rate

$$R_t - \bar{r} = \bar{m}\,(\pi_t - \bar{\pi})$$

- $\bar{\pi}$ is the **target** for inflation, and $\bar{m}$ says how strongly the bank reacts.
- Islandia, our imaginary country: $\bar{\pi} = 2\%$ and $\bar{m} = \tfrac{1}{2}$. The normal real rate is $\bar{r} = 2\%$.
- When inflation is 3%, it is one point too high. The real rate goes [half a point] above normal.
- Banks announce the **nominal** rate: $i_t = R_t + \pi_t$ (Fisher, Chapter 8).

Equation (1) of the book chapter. A rule is a fixed recipe: measure how far inflation is from the target, and set the real rate m̄ times that many points above r̄. With inflation below the target, the real rate goes below normal.

The numbers m̄ = 1/2 and π̄ = 2 are the ones that John Taylor suggested for the United States. Act III tests them.

Islandia also has b̄ = 2, the interest sensitivity of Chapter 11, and ν̄ = 1 for the Phillips curve. The first question of the notebook uses the last bullet: from the real rate to the nominal rate. Do not compute an example for the nominal rate now.

## Inflation rises by two points

[Notebook question 1 · 3 minutes]

[Inflation in Islandia rises from 4 to 6 percent. The central bank follows its rule, with m = 0.5 and a target of 2 percent.]

1. **Predict.** By how many points does the central bank raise its nominal interest rate: 1, 2, or 3?
2. **Test.** Move the slider **pi** from 4 to 6, and compare the two nominal rates above the graph.
3. **Explain.** One part of the rise only keeps up with inflation. Which part makes loans more expensive?

[**Finished early?** Move **m** to 0, and move **pi** again. Does the central bank still fight inflation?]

The rule on the slide before gives the real rate, and the question asks for the nominal rate. Many students answer 1. In the library, x = 0 means that this rule looks only at inflation. Question 5 changes that.

The next slides give the answer. Collect predictions first.

## Two points more inflation: the nominal rate rises by three points

$$i_t = \bar{r} + \pi_t + \bar{m}\,(\pi_t - \bar{\pi})$$

$$\text{here:}\ \ i_t = 1 + 1.5\,\pi_t$$

| Inflation $\pi$ | Nominal $i$ | Real $i - \pi$ |
|:--------:|:--------:|:--------:|
| 2% | 4% | 2% |
| 4% | 7% | 3% |
| 6% | [10%] | [4%] |

- Two points keep up with inflation. The third point makes loans more expensive.

[The nominal rate must rise by more than inflation. Only then does the real rate rise.]

Compare with the predictions of the room. One point is the answer for the real rate: 0.5 × 2. The nominal rate also has to follow inflation itself: 2 + 1 = 3.

The fast student: with m = 0, the nominal rate rises one for one with inflation, and the real rate stays at 2 percent. The bank looks active, and it does nothing against inflation. Act III has the case in which the nominal rate rises even less.

Add π_t to both sides of the rule R_t − r̄ = m̄(π_t − π̄); the left side becomes R_t + π_t = i_t, by the Fisher equation of Chapter 8. Collect the π terms: i_t = (r̄ − m̄π̄) + (1 + m̄)π_t. With Taylor's numbers, 2 − 1 = 1 and 1 + 0.5 = 1.5.

Numbers: the check of equation (10) in the book chapter, for π = 0.5, 2, 4 and 6 percent. At 0.5 percent the rule gives 1.75, a real rate of 1.25 percent. At the 2 percent target the rule gives 4 percent, which is r̄ + π̄.

A limit: the rule asks for a negative nominal rate when inflation falls below −2/3 percent, which banks can hardly set. Chapter 14 returns to this zero lower bound.

The full Taylor rule also reacts to output, R − r̄ = m̄(π − π̄) + x̄Ỹ. Question 5 of the notebook uses it. Substituted into IS, it gives an AD curve of the same shape, steeper; with b̄ = 2 and x̄ = 1/2 the bank cancels half of a demand shock at once (check of the book chapter: Ỹ = 1.00 instead of 2.00 for ā = 2 at the target).

## What happens to output when inflation rises?

[The central bank follows its rule. What does this mean for output?]

[Inflation is 3%, one point above the target. The rule raises the real rate by half a point, and $\bar{b} = 2$. What is output? Then draw the answer: output across, and inflation up. Where does the line go when demand rises, $\bar{a} = 2$?]

Ask for numbers. A good answer: the real rate rises by 0.5 × (3 − 2) = 0.5 points, the IS curve turns that into 2 × 0.5 = 1 point of lost output, so Ỹ = −1 percent. A demand shock moves the curve to the right by 2 points.

Common wrong answer: "output does not depend on inflation". Ask students to follow the chain: inflation → the rule → the interest rate → spending.

## Two equations make the AD curve

$$\text{IS:}\ \ \widetilde{Y}\!_t = \bar{a} - \bar{b}\,(R_t - \bar{r}) \qquad \text{rule:}\ \ R_t - \bar{r} = \bar{m}\,(\pi_t - \bar{\pi})$$

$$\text{AD:}\quad \widetilde{Y}\!_t = \bar{a} - \bar{b}\bar{m}\,(\pi_t - \bar{\pi})$$

- Inflation of 3% in Islandia, with $\bar{b} = 2$: $\widetilde{Y} = 0 - 2 \times \tfrac{1}{2} \times (3 - 2) = -1\%$.
- A boom in demand ($\bar{a} > 0$) shifts AD to the right. A higher target shifts it up.

[The interest rate drops out. AD links the two things that people feel: output and inflation.]

The rule gives exactly the interest-rate gap R − r̄ that appears in the IS curve, so substitute it. The result has no interest rate in it: AD is a relation between two endogenous variables.

ā is the demand shock: more spending at every interest rate, for example more exports. Read the equation as a chain: inflation above the target, a higher real rate, less spending.

Do not solve for π yet, and do not speak about the slope of the line. Question 2 of the notebook asks about it.

Full derivation: the book chapter's Model overview, "The policy rule and the AD curve".

## Higher inflation means lower output, because the central bank raises rates

[Model figure: the AD curve $\widetilde{Y}\!_t = \bar{a} - \bar{b}\bar{m}(\pi_t - \bar{\pi})$ with $\bar{b}\bar{m} = 1$ and $\bar{\pi} = 2$. Adapted from Fig. 13.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: output Ỹ (percent from potential) on the horizontal axis, inflation π on the vertical axis, as for the IS curve. The dot marks inflation on target. The title writes the equation with the current numbers. The slider sets the demand shock ā; the baseline curve stays behind as a dashed gray line.

Do live:

1. At ā = 0 the dot is at (0, 2): inflation on target, output at potential.
2. Read the curve at π = 3: output is −1 percent. Each point of inflation above target costs b̄m̄ = 1 point of output.
3. Move ā to +2: the whole line shifts 2 points to the right, and the dot moves to (2, 2). Move to −2: it shifts left.

Point out that a change in inflation itself is a movement along the line, not a shift.

## The AD curve describes the central bank, not shoppers

- Each point of inflation above the target costs $\bar{b}\bar{m} = 1$ percent of output.
- When inflation is on target and there is no shock, the bank wants output at potential.
- $\bar{b}$ and $\bar{m}$ enter only as a product. A bank that reacts twice as strongly, or people who react twice as strongly to interest rates: the same AD curve.

[AD slopes down because the central bank raises the interest rate when inflation is high.]

Numbers: the Model overview's chain for 3 percent inflation, 0.5 × (3 − 2) = 0.5 and 0 − 2 × 0.5 = −1, and the Fig. 1 readout. The book chapter's key numbers: inflation 2 points above target raises the real rate by 1 point and costs b̄ × 1 = 2 points of output (the textbook's example); at π = 4 the AD curve gives Ỹ = −2 percent.

The second bullet, from the Model overview: when inflation is on target and there is no demand shock, the bank wants output at potential, whatever m̄ is.

The comparative statics table of the book chapter: a rise in π is a movement along AD; ā shifts it right by one point per point; π̄ shifts it up by one point per point. The dot in Fig. 1 always sits at (ā, π̄).

## The AD curve is not a demand curve for goods

[The AD curve slopes down because people buy less when prices are high.]

[The vertical axis is the **inflation rate**, not a price. AD slopes down because the central bank raises the real interest rate, and then spending falls. With another rule, the curve is another one.]

The textbook's review question: how is the AS/AD graph like a supply-and-demand diagram, and how is it different? Like one: two curves, one sloping down and one up, crossing at an equilibrium; shocks shift them. Different: the axes are output relative to potential and the inflation rate; AD summarizes the central bank's reaction plus the IS curve; AS is the Phillips curve, firms' pricing.

Act III has a rule that does not raise the real rate with inflation (m̄ < 0). It makes AD slope up, and inflation is unstable.

## The Phillips curve becomes the aggregate supply curve

$$\text{AS:}\quad \pi_t = \pi_{t-1} + \bar{\nu}\,\widetilde{Y}\!_t + \bar{o}$$

- Firms expect the inflation of last year, $\pi^e_t = \pi_{t-1}$, and raise their prices by as much.
- In a boom they pay overtime, and prices rise **faster** than expected. So AS slopes up.
- $\bar{o}$ is a price shock, such as expensive oil.
- When inflation changes, the AS curve of the next year moves.

[The AS curve carries expectations into the diagram. It is the engine of Act II.]

Write out Δπ = π_t − π_(t−1) and add π_(t−1) to both sides of the Phillips curve. With adaptive expectations the same line reads π_t = π^e_t + ν̄Ỹ_t + ō: inflation is what firms expected, plus a push from a hot economy, plus any shock.

The book chapter's AS table: Ỹ up one point raises π by ν̄ (a movement along); last year's inflation up one point shifts AS up one point; a shock ō shifts it up while it lasts; a larger ν̄ turns it steeper.

The book chapter has a separate AS figure (Fig. 4, with a slider for last year's inflation). The deck skips it: the figure with both curves has the same slider, now called expected inflation.

A check from the book chapter: with π_(t−1) = 2 and ν̄ = 1, inflation reaches 3.5 percent when output is 1.5 percent above potential.

## Where do the two curves cross?

[Is the point where AS and AD cross a place of rest?]

[Expected inflation equals the 2% target. Where do AS and AD cross? Now firms expect 4% instead: what happens to inflation and output this year? Will the economy stay there?]

Ask for the crossing point in both cases. Good answers: at (0, 2) when expectations are on target; with 4 percent expected inflation the AS curve shifts up, inflation rises and output falls. Whether the economy stays there is the key question; most students say yes.

## AS and AD cross at potential output when firms expect the target

[Model figure: AS $\pi_t = \pi^e_t + \bar{\nu}\widetilde{Y}\!_t$ and AD with $\bar{m} = 0.5$, $\bar{b} = 2$, $\bar{\nu} = 1$, $\bar{\pi} = 2$. Adapted from Fig. 13.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: AS (rising) and AD (falling) on the same axes. The slider sets expected inflation, which is last year's inflation. The title says where the curves cross and whether that point is a steady state.

Do live:

1. At 2 percent: the curves cross at Ỹ = 0.00, π = 2.00, "the steady state".
2. Move to 4 percent: the crossing moves to Ỹ = −1.00, π = 3.00, "not a steady state".
3. Move to 1 percent: Ỹ = +0.50, π = 1.50, again not a steady state.

Ask: in the 4 percent case, inflation turned out to be 3 percent. What will firms expect next year? (3 percent: the AS curve moves again.)

## Only on target is the crossing a steady state

| Firms expect | Inflation this year | Output | Next year |
|:------:|:------:|:------:|:--------------------|
| 2% | 2% | 0% | the same: a **steady state** |
| 4% | [3%] | [−1%] | firms expect 3%, and AS moves down |

- A **steady state** is a place of rest: inflation is what firms expected.
- Then AS says that output is at potential, and AD says that inflation is on target.

[In the long run, the target of the central bank becomes the inflation rate of the economy.]

Read the second row slowly, because question 2 of the notebook uses the same diagram with other numbers. Firms expect 4 percent. The bank sees inflation above its target and raises the interest rate, output falls, and firms raise their prices by less than they planned.

Numbers: the Fig. 5 readouts and the book chapter's steady-state check: for (m̄, ν̄) = (0.25, 0.5), (0.5, 1) and (2, 2), the solution with expected inflation at the target is Ỹ = 0.00 percent and π = 2.00 percent every time, equation (4).

Derivation, step 1 of the Model overview: no shocks and π_t = π_(t−1) in AS give ν̄Ỹ* = 0, so Ỹ* = 0; then AD with ā = 0 gives π* = π̄.

The inputs of the diagram are the parameters (π̄, m̄, ν̄, b̄) and expected inflation; the outcomes are this year's output and inflation.

## A new governor

[Notebook question 2 · 4 minutes]

[Firms expect inflation of 6 percent, and the target is 2 percent. With m = 0.5, inflation falls to 4 percent in year 1, and output is 2 percent below potential. A new governor reacts three times as strongly.]

1. **Predict.** Draw the new AD curve. Is output now 2, 3, or 6 percent below potential?
2. **Test.** Move the slider **m** from 0.5 to 1.5.
3. **Explain.** Why is the recession not three times as deep?

[**Finished early?** Move **b** to 1: spending reacts less to interest rates. What happens to inflation?]

Let students draw the new AD curve before they move the slider. A steep line sounds tough, so many draw it steeper. Do not show the mind map now: one of its branches has this curve.

The next slides give the answer. Collect predictions first.

## A flatter AD curve and a deeper recession

$$\text{AD, solved for inflation:}\quad \pi_t = \bar{\pi} + \frac{\bar{a} - \widetilde{Y}\!_t}{\bar{b}\bar{m}} \qquad \text{slope } -\frac{1}{\bar{b}\bar{m}}$$

| Firms expect 6% | Slope of AD | Inflation | Output |
|:----------------------|:------:|:------:|:------:|
| $\bar{m} = 0.5$ | $-1$ | 4% | −2% |
| $\bar{m} = 1.5$ | $-\tfrac{1}{3}$ | [3%] | [−3%] |

- Inflation falls too, so the bank has less to fight.

[The slope of AD is a choice: how much output does the bank give up for one point of inflation?]

Compare with the drawings of the room. The recession is deeper, but not three times as deep. The slope: a small change in inflation now brings a large change in output, so the line is flat.

Six percent is the answer without the AS curve: three times −2. But the bank reacts to the inflation that comes out, 3 percent, one point above the target: b̄m̄ × 1 = 3.

Each point of inflation that the bank avoids costs 1/ν̄ = 1 percent of output in this year, because the economy moves along the same AS curve.

The fast student: with b = 1 and m = 1.5, inflation is 3.6 percent and output −2.4 percent. Where spending reacts less to interest rates, the same rule does less.

For Fig. 3, the slide for home after this one:

Numbers: the Fig. 3 readouts for m̄ = 0.25, 0.5, 1 and 1.75 (output −0.50, −1.00, −2.00, −3.50 percent at π = 3).

The slope of the line in the diagram is −1/(b̄m̄): with b̄ = 2, it is −1 at m̄ = 0.5 and −0.5 at m̄ = 1.

Do not say yet how long the recession lasts: question 4 of the notebook compares a gentle bank and a tough bank.

## A tougher rule flattens the AD curve and deepens the recession

[Model figure: the AD curve with policy response $\bar{m}$; the dashed line is $\bar{m} = 0.5$. Adapted from Fig. 13.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: only the AD curve, with inflation of 3 percent.

How to read it: the same axes. A is the steady state (0, 2); B is where the economy lands when inflation is 3 percent. The dashed gray line is the baseline AD curve with m̄ = 0.5. The title follows the chain: inflation, then the rise in the real rate R − r̄, then output. The slider sets m̄.

Do live:

1. Start at m̄ = 1: R − r̄ = 1.00 and output falls to −2.00 percent.
2. Move to 0.5: the baseline case of the textbook's Fig. 13.2, R − r̄ = 0.50 and Ỹ = −1.00. (This is why the deck skips that figure.)
3. Move to 0.25: the curve is steep, and the bank barely reacts: −0.50 percent.
4. Move to 1.75: −3.50 percent.

Both curves pass through A, whatever m̄.

## Solving AS and AD gives output and inflation of this year

$$\widetilde{Y}\!_t = \frac{\bar{a} - \bar{b}\bar{m}\,(\pi_{t-1} - \bar{\pi} + \bar{o})}{1 + \bar{b}\bar{m}\bar{\nu}}$$

$$\pi_t - \bar{\pi} = \lambda\left[(\pi_{t-1} - \bar{\pi}) + \bar{o} + \bar{\nu}\bar{a}\right], \qquad \lambda \equiv \frac{1}{1 + \bar{b}\bar{m}\bar{\nu}}$$

- The bracket is the pressure on inflation: the past, a price shock, and a boom.
- Only the share $\lambda$ reaches inflation. In Islandia, $\lambda = 1/2$.

[Half of every push reaches inflation. The other half is paid with lost output.]

For home: the general formula. In class, the slide with the five steps in Act II derives the case without shocks.

Step 2 of the Model overview: substitute AS for π_t in AD, collect the Ỹ_t terms, (1 + b̄m̄ν̄)Ỹ_t, and divide. For inflation, subtract π̄ from AS and insert the result; the bracket simplifies to 1/(1 + b̄m̄ν̄).

The bracket is the inflation pressure that reaches the economy in period t: the gap inherited from last period, plus the inflation shock, plus the push from a demand shock.

λ is the book chapter's shorthand, not the textbook's. It lies between 0 and 1 and falls when m̄ or ν̄ rises.

The book chapter checks the formula: with ō = 2 hitting the steady state, the solution gives Ỹ = −1.00 percent and π = 3.00 percent, and the share of the gap left each period is 1/(1 + b̄m̄ν̄) = 0.50.

# Three events

[Act II]

## Event 1: an inflation shock

[Oil becomes expensive for one year. What does the rule of the central bank do to output?]

[The economy is in its steady state at 2% inflation. A shock $\bar{o} = 2$ hits for one year only. Where do inflation and output land this year: does inflation reach 4%?]

Ask students to draw it: the AS curve shifts up by 2 points. If output stayed at potential, inflation would rise to 4 percent. Does it? The solution of Act I gives λō = 1.

Ask also for the sign of output. Some students expect output to rise "because prices rise".

## The shock raises inflation and lowers output at the same time

[Model figure: inflation shock $\bar{o}$ in period 1 only, baseline $\bar{m} = 0.5$, $\bar{b} = 2$, $\bar{\nu} = 1$. Adapted from Fig. 13.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: AS is the original curve, AS₁ the curve shifted up by the shock, AD the unchanged policy curve. A is the old steady state, B the economy in period 1. The slider sets the size of the shock; the title gives period-1 inflation and output.

Do live:

1. At ō = 2: B is at π = 3.00, Ỹ = −1.00.
2. Move to 4: π = 4.00, Ỹ = −2.00. Half the shock, again.
3. Move to 0.5: π = 2.25, Ỹ = −0.25.

The economy slides down AD from A to B: the bank fights the higher inflation with a higher interest rate.

## A price shock brings stagflation: higher inflation and a recession

- A price shock of 2 points moves AS up. Inflation rises to [3%], and not to 4%.
- Why? The central bank raises its interest rate, and output falls to [−1%].
- Half of the shock becomes inflation, and half becomes a recession.

[**Stagflation**, as after the oil shocks of the 1970s, is what a rule does with a price shock.]

Half and half holds because b̄m̄ν̄ = 1 in Islandia. A tougher bank (a higher m̄) gets less inflation and a deeper recession in year 1. A fall in the price of oil gives the mirror image.

Numbers: the check of the book chapter (ō = 2: Ỹ = −1.00, π = 3.00) and the readouts of Fig. 6. Formulas: π₁ − π̄ = λō = 1 and Ỹ₁ = −b̄m̄λō = −1.

Why a recession? The rule sees inflation above target and raises the real rate. That is the bank's choice: it accepts lower output to keep inflation from rising one for one.

An exercise of the book chapter: with ō = 3, B is at π = 3.50, Ỹ = −1.50 (the Fig. 6 slider); with m̄ = 1, inflation rises less and output falls more.

## The oil price is back to normal

[Notebook question 3 · 3 minutes]

[Oil becomes expensive in Islandia, for one year only: a shock of 3 points. In year 1, inflation is 3.5 percent. In year 2, the shock is over.]

1. **Predict.** Where is inflation in year 2: at 2, at 2.75, or still at 3.5 percent?
2. **Test.** Run the cell, and read inflation and output in years 2, 3, and 4.
3. **Explain.** The shock is over. Which curve is still in the wrong place, and why?

[**Finished early?** Move **nu** to 0.5: prices react less to a slump. Does the recession become shorter or longer?]

Hint for a quiet room: what do firms expect at the start of year 2?

The next slides give the answer. Collect predictions first.

## Each year, half of the distance to the target is left: why, in five steps

| Step | Reason |
|:----------------------------------------------|:------------------------------------------------------|
| $\pi_t - \bar{\pi} = (\pi_{t-1} - \bar{\pi}) + \bar{\nu}\,\widetilde{Y}\!_t$ | AS without a shock, minus the target on both sides |
| $\widetilde{Y}\!_t = -\bar{b}\bar{m}\,(\pi_t - \bar{\pi})$ | AD without a shock |
| $(1 + \bar{b}\bar{m}\bar{\nu})(\pi_t - \bar{\pi}) = \pi_{t-1} - \bar{\pi}$ | put AD into AS, and collect the terms |
| $\pi_t - \bar{\pi} = \lambda\,(\pi_{t-1} - \bar{\pi}),\quad \lambda = \dfrac{1}{1 + \bar{b}\bar{m}\bar{\nu}}$ | divide: $\lambda$ is the share that is left |
| $\lambda = 1/(1 + 2 \times 0.5 \times 1) = 0.5$ | year 2: inflation is $2 + 0.5 \times 1.5 = 2.75\%$ |

[A tougher bank has a smaller $\lambda$: it returns to the target faster.]

Compare with the predictions of the room. Many say 2 percent, because the oil price is back to normal. But firms expect the inflation of last year, 3.5 percent, so the AS curve is still too high.

Write the first two lines on the board. Students do the third line: put Ỹ from the second line into the first, and move everything with π_t to the left.

Lambda is the short name of the book chapter for this share. It is between 0 and 1, so the distance always gets smaller.

Do not say yet what a faster return costs. Question 4 of the notebook asks for it.

## Inflation is slow, because firms remember the shock

| Year | 1 | 2 | 3 | 4 | 5 |
|:------------------------|:---:|:---:|:---:|:---:|:---:|
| Inflation (%) | 3.50 | [2.75] | 2.38 | 2.19 | 2.09 |
| Short-run output (%) | −1.50 | −0.75 | −0.38 | −0.19 | −0.09 |

- The shock lasts one year. Firms then **expect** more inflation, so AS stays high.
- Only a slump teaches them to expect less.
- The economy moves fastest when it is far from the target, as in the Solow model.

[Sticky expectations keep inflation high, and they keep the economy in a slump.]

Read the columns of years 1 to 3 only. The numbers are the ones of question 3, a shock of 3 points. The exact values of year 3 are 2.375 and −0.375.

The fast student with nu = 0.5: λ is now 2/3, so the recession becomes longer. It also costs more in total, 6 and not 3 percent of the output of one year.

The book chapter has the same path for a shock of 2 points: inflation of 3.0000, 2.5000, 2.2500, 2.1250, 2.0625 percent, and output of −1, −0.5, −0.25, −0.125, −0.0625. From year 2 on, the ratio of two gaps is exactly 0.5.

Equation (7) of the Model overview is a difference equation: applied again and again, the gap after s periods is λ^s times the starting gap. Because λ < 1, the gap always dies out.

The fall in the gap from one year to the next is (1 − λ) times the gap, proportional to the gap: the principle of transition dynamics from the Solow model (Chapter 5) holds here too.

The book chapter asks: how many periods until inflation is within 0.1 point of the target? (Period 5: 2.0625.)

## Expectations keep the AS curve high, so the economy returns only step by step

[Model figure: the path after a one-period shock $\bar{o} = 2$, baseline parameters. Adapted from Figs. 13.7 and 13.8 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the same story with a smaller shock, 2 points, in the diagram.

How to read it: the slider picks the period t. Earlier AS curves are drawn in light teal, the current one in full color; the path so far carries the textbook's letters B, C, D for periods 1, 2 and 3. AD never moves.

Do live:

1. t = 1: B, π = 3.00, Ỹ = −1.00.
2. t = 2: C, π = 2.50, Ỹ = −0.50. AS₂ sits between the original AS and AS₁, because firms expect 3 percent.
3. t = 3: D, π = 2.25, Ỹ = −0.25.
4. Step to 6 and 8: π = 2.03 and 2.01. The AS curve creeps back toward its original position.

This slider replaces the textbook's Fig. 13.7 (period 2), which the book chapter also draws as Fig. 7 with two panels.

## A one-time shock to prices has lasting effects

[An oil shock lasts a year, so it raises inflation for a year.]

[After a shock of 2 points, firms **expect** more inflation, and the AS curve stays high. Inflation is still [2.25%] in year 3, and the slump that undoes the shock adds up to 2% of the output of one year.]

Numbers: the Fig. 8 path (π₃ = 2.25 percent) and the total cost of −2.00 from the book chapter.

This is the textbook's point that price shocks are insidious. It is also why central banks watch measures of expected inflation so closely: if a shock does not move expectations, the AS curve can return at once and the slump is not needed (Fig. 20 in Act III).

## From 8 to 2 percent

[Notebook question 4 · 4 minutes]

[Inflation in Islandia is 8 percent. Now the central bank wants 2 percent. A gentle bank has m = 0.25, and a tough bank has m = 2.]

1. **Predict.** Add up the lost output of all years. Which bank loses less: the gentle one, the tough one, or neither?
2. **Test.** Move the slider **m** to 0.25, and then to 2. Each time, read the total loss above the graph.
3. **Explain.** Compare the two recessions, year by year. What must happen before firms expect less inflation?

[**Finished early?** Move **nu** to 0.5. What happens to the total loss?]

The loss is in percent of the potential output of one year. The total appears above the graph only after a slider moves. Collect the votes for the three answers first, and write them on the board.

The next slides give the answer. Collect predictions first.

## Gentle or tough: the total loss is the same, 6 percent of the output of one year

| From 8% to 2% | Inflation in year 1 | Output in year 1 | All years together |
|:----------------------|:------:|:------:|:------:|
| Gentle, $\bar{m} = 0.25$ | 6.0% | −2.0% | [−6%] |
| Tough, $\bar{m} = 2$ | 3.2% | −4.8% | [−6%] |

- The tough bank has a deep and short recession. The gentle bank has a mild and long one.
- Firms change their expectations only when they see less inflation.

[The central bank chooses the shape of the recession, not its size.]

Compare with the votes on the board. Most students choose one of the two banks: the tough one, because it is fast, or the gentle one, because it hurts less each year.

The first year: λ is 2/3 for the gentle bank and 1/5 for the tough one. So inflation is 2 + 6 × 2/3 = 6, and 2 + 6 × 1/5 = 3.2 percent.

The fast student: with nu = 0.5 the total loss is 12 percent, with every m. When prices react less to a slump, the slump has to be longer. The next slide has the formula.

This is the question of Paul Volcker, who led the central bank of the United States from 1979: how fast should inflation come down? The model says that the speed does not change the bill. Act III asks what can change it.

## Adding up the AS curve gives the cost of any episode

$$\text{AS, all years added:}\quad \pi_T - \pi_0 = \bar{\nu}\,\textstyle\sum_t \widetilde{Y}\!_t + \sum_t \bar{o}_t$$

$$\text{without price shocks:}\quad \textstyle\sum_t \widetilde{Y}\!_t = \dfrac{\pi_T - \pi_0}{\bar{\nu}} = \dfrac{2 - 8}{1} = -6$$

- $\bar{m}$ is not in the formula. This is why both banks pay the same.
- One point less inflation costs $1/\bar{\nu}$ percent of the output of one year: the **sacrifice ratio**.

[A steep AS curve makes low inflation cheap. A flat one makes it expensive.]

Step 4 of the Model overview. Add the AS curve, π_t − π_(t−1) = ν̄Ỹ_t + ō_t, over the periods 1 to T. On the left every middle term cancels (a telescoping sum), leaving π_T − π₀. Take T large enough for the economy to be back in a steady state.

Inflation shock: π_T − π₀ = 0 and the shocks add up to 2, so the sum is −2/ν̄. Disinflation from 8 to 2, as in question 4: −6/ν̄. Disinflation from 4 to 2, as in Fig. 11: π_T − π₀ = −2 with no shocks, so the sum is −2/ν̄. Demand boom: inflation starts and ends at 2 with no inflation shocks, so the sum is 0.

Chapter 9 measured the U.S. Phillips curve slope at about 1/3; the baseline ν̄ = 1 here is illustrative.

## A tougher central bank does not make a disinflation cheaper

[A tough central bank gets inflation down at a lower cost.]

[As long as firms expect the inflation of last year, a tough bank only makes the slump deeper and shorter. The bill is the same. A lower bill needs firms that change their **expectations** without a slump.]

Numbers: the book chapter's check of equation (8) for m̄ = 0.25, 0.50 and 2.00.

The two readings of "tough" need to be kept apart. In the model with adaptive expectations, toughness (m̄) changes only the timing. In the real world, a reputation for toughness may lower expected inflation directly, which is a change in how expectations form, not in m̄. That is the subject of Fig. 20 and the Lucas critique.

This is a result of the model, and not a law. Ball (1994) finds in data that quick disinflations cost less output per point than slow ones. The policy slide at the end of Act III has this study.

## Lowering the target costs a recession while expectations catch up

[Model figure: target cut from 4% to 2% in period 1, with policy response $\bar{m}$. Adapted from Figs. 13.10 and 13.11 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the same experiment from 4 to 2 percent, the numbers of the book chapter.

How to read it: panel (a) shows the old AD curve and the new one, AD₁, shifted down by 2 points because the target appears only in AD. The economy jumps from A to B in period 1, then slides down AD₁ to the new steady state C as the AS curve shifts down period by period (AS₂₀ is the last one drawn). Panel (b) shows inflation and output over 20 periods. The slider sets m̄; the title gives the output lost over 20 periods.

Do live:

1. m̄ = 0.5: B is at π = 3, Ỹ = −1 (the textbook's Fig. 13.10, which this figure includes as its first period). Output lost: 2.00 percent.
2. m̄ = 2: in panel (b) the slump is much deeper at first and much shorter. The title still says 2.00.
3. m̄ = 0.25: a shallow, long slump. Still 2.00.

## From 4 to 2 percent, the total cost is 2% of the output of one year

- In year 1, inflation falls only to [3%], halfway to the new target, and output falls to −1%.
- Then the economy moves down the new AD curve to $C$: inflation of 2%, output at potential.
- The total loss is $(\bar{\pi} - \bar{\pi}')/\bar{\nu} = 2$. Only $\bar{\nu}$ changes it.

[The recession is needed only because firms expect the old inflation. Act III asks what happens when they believe the new target.]

Numbers: the book chapter's total-cost check, target 4 → 2 with m̄ = 0.25, 0.5 and 2.00: −2.0000 each time; the Fig. 11 readouts (2.00 percent for every m̄); and the formulas π₁ − π̄′ = λ(π₀ − π̄′) = 1 and Ỹ₁ = −b̄m̄(π₁ − π̄′) = −1.

Why does the cut shift AD down? At any inflation rate, the new rule sees more "excess" inflation and sets a higher real rate. Four percent is now too high.

An exercise of the book chapter asks for the total loss with ν̄ = 0.5, 1 and 2; equation (8) gives 2/ν̄ = 4, 2 and 1.

## What does an oil shock cost in total?

[Back to the oil shock of 2 points. How much output does it cost in total?]

[Use the formula with all years added. Then make AS flatter (a smaller $\bar{\nu}$): is the total loss larger or smaller?]

Ask for a number for the total. Some students will add −1 − 0.5 − 0.25 − … and get −2. Ask them to guess the effect of a flatter AS curve before the reveal: does it spread the same loss over more years, or raise the loss?

## A one-year shock leaves a recession that lasts many years

[Model figure: the inflation shock $\bar{o} = 2$ in period 1, with AS slope $\bar{\nu}$; panel (b), the time paths, is an addition of the book. Adapted from Fig. 13.9 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: panel (a) is the textbook's summary in the AS/AD diagram, the jump from A to B and the slow return along AD. Panel (b) shows the same path as two time series, inflation and output, against the 2 percent target. The slider sets the slope ν̄ of the AS curve; the title gives the inflation peak and the sum of output.

Do live:

1. ν̄ = 1: inflation peaks at 3.00 percent; sum of Ỹ = −2.00.
2. ν̄ = 0.5: peak 3.33, sum −4.00. ν̄ = 0.25: peak 3.60, sum −7.91 (the 20 periods drawn do not quite finish the episode).
3. ν̄ = 2: peak 2.67, sum −1.00.

Point at panel (b): the shock lasts one period, but inflation stays above target, and output below potential, for years.

## The total cost of a price shock is $\bar{o}/\bar{\nu}$

- With $\bar{\nu} = 1$, a shock of 2 points costs [2%] of the output of one year.
- A flatter AS curve makes it **more expensive**: with $\bar{\nu} = 0.5$ the loss is 4%. With $\bar{\nu} = 2$ it is 1%.
- When prices react little to a slump, the slump must be longer.

[A price shock costs twice: first more inflation, and then the recession that brings it down.]

Numbers: the book chapter's total-cost check (equation 8): inflation shock ō = 2 with ν̄ = 0.5, 1 and 2 gives sums of −4.0000, −2.0000 and −1.0000, exactly as the formula says.

Why the shock costs more than one period: it raised expected inflation. The AS curve of the next year starts from the higher inflation, and only a slump brings it down.

The Model overview's prediction "shocks to prices hurt twice".

## Event 3: a demand boom

[Other countries buy more boats from Islandia. What do output and inflation do?]

[A demand shock $\bar{a} = 2$ starts in year 1 and lasts nine years. How much of it goes into output in year 1, and how much into inflation?]

The textbook's example: a boom in Europe raises the demand for U.S. exports. Ask for the split between output and inflation. Students who remember λ = 1/2 get half and half: Ỹ = λā = 1, π − 2 = λν̄ā = 1.

## A demand boom moves the economy up the AS curve

[Model figure: demand shock $\bar{a}$ in periods 1–9, baseline parameters. Adapted from Fig. 13.12 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: AD shifts out to AD₁, by ā points at every inflation rate. Firms see the extra demand and raise prices, so the economy moves up the unchanged AS curve from A to B. The slider sets ā; the title gives period-1 inflation and output.

Do live:

1. ā = 2: B at π = 3.00, Ỹ = 1.00.
2. ā = 4: π = 4.00, Ỹ = 2.00.
3. ā = −2, a fall in demand: π = 1.00, Ỹ = −1.00. Both fall.

## Half of the boom goes into output, half into inflation

- Other countries buy more boats from Islandia: $\bar{a} = 2$ for nine years. AD moves to the right.
- In year 1, output rises by [1%], and inflation by [1 point], to 3%.
- This is not a place of rest. Firms expected 2%, so AS moves up next year.

[Demand shocks move output and inflation in the same direction. Price shocks move them in opposite directions.]

The third event. A fall in demand is the mirror image: output and inflation both fall.

Numbers: the Fig. 12 readouts and the first-period table of the Model overview (Ỹ₁ = λā, π₁ − π̄ = λν̄ā).

The takeaway is a practical diagnostic for policymakers: if inflation and output rise together, think demand; if inflation rises while output falls, think supply or prices. It is the same distinction the textbook uses to read the 1970s.

An exercise of the book chapter: with ν̄ = 2 (prices react strongly), more of the shock goes into inflation and less into output.

## While the boom lasts

[The boom goes on. Does the economy return to $A$, or does it go to another place?]

[The shock $\bar{a} = 2$ stays in place for nine years. Firms keep updating their expectations. Where do inflation and output go? Hint: at the place of rest, output is at potential.]

Most students expect the economy to return to A, as after the inflation shock. Ask them: with ā still positive, can inflation be at the target with output at potential? (No: the shifted AD curve gives output above potential at the target.)

## As the boom goes on, inflation climbs to a higher level

[Model figure: the path while $\bar{a} = 2$ lasts, periods 1–9, baseline parameters. Adapted from Fig. 13.13 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the slider picks the period. Inflation at B is above the 2 percent firms expected, so next year's AS curve shifts up, and the economy climbs AD₁ from B toward C.

Do live:

1. t = 1: B, π = 3.00, Ỹ = 1.00.
2. t = 2: π = 3.50, Ỹ = 0.50. t = 3: 3.75 and 0.25.
3. t = 8: π = 3.99, Ỹ = 0.01: point C, the textbook's period 8. t = 9: 4.00 and 0.00.

The same gap-halving as before, now toward C instead of A.

## A long boom ends with normal output and too much inflation

$$\widetilde{Y} = 0 \text{ on the new AD curve} \quad\Longrightarrow\quad \pi^c = \bar{\pi} + \frac{\bar{a}}{\bar{b}\bar{m}} = 2 + \frac{2}{1} = 4\%$$

- Each year firms expect more inflation, and AS moves up. Output falls back to potential.
- Inflation goes to [4%]. The bank then keeps the interest rate so high that it cancels the extra demand.
- A tougher bank stays closer to its target: with $\bar{m} = 1$, inflation goes to 3%.

[A rule that sees only inflation reacts to a boom late.]

Point C is not a steady state: inflation is above the target, and one day the boom ends. The next figure shows what happens then.

Equation (9). At C the AS curve gives π_t = π_(t−1) (output at potential, so inflation is stable) and the shifted AD curve gives 0 = ā − b̄m̄(π^c − π̄).

Numbers: the book chapter's key numbers, π_c = 4.000 percent; simulated inflation in period 8 of 3.992 percent and output of 0.008 percent. The textbook's label "eight periods" is arbitrary: the economy gets close to C and never quite reaches it. The book chapter's long simulations: after 60 periods π = 4.0000 with m̄ = 0.5 and π = 3.0000 with m̄ = 1.0, as the formula says.

The Model overview's fifth prediction: the rule reacts to a demand shock only after it has raised inflation. A bank that could see ā directly could offset it with the interest rate, as in the example of the housing bubble in Chapter 12. Act III shows why seeing it in real time is hard.

## The whole boom

[What happens when the boom ends?]

[The boom ends after year 9 and AD returns to where it started. Sketch the path from $A$ through $B$ and $C$: where does the economy go next, and in which direction does the loop turn?]

Give students 30 seconds to sketch. The key step: when ā returns to zero, the economy is at C with inflation near 4 and expectations near 4, so it jumps to a point with high inflation and output below potential. Ask for the direction of the loop: clockwise or counterclockwise?

## A boom and its unwinding trace a counterclockwise loop

[Model figure: demand shock $\bar{a} = 2$ ending in the period set by the slider; panel (b) shows the time paths. Adapted from Figs. 13.14 and 13.15 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: panel (a) is the loop in the AS/AD diagram, A → B → C → D → A. The slider sets the last period of the shock; C and D mark that period and the next one. Panel (b) shows inflation and output over 20 periods. The title gives the inflation peak and the sum of output.

Do live:

1. Last period 9 (the textbook): inflation peaks at 4.00 percent; sum of Ỹ = 0.00. D is at π = 3, Ỹ = −1, the textbook's point after the shock ends (its Fig. 13.14, period 10).
2. Move to 2: peak 3.50, sum still 0.00. Move to 3: peak 3.75. The loop is smaller.
3. Move to 12: peak 4.00, sum 0.01 (20 periods do not quite finish the slump).

Trace the loop with the pointer: right and up, up and left, down and left, back. Counterclockwise.

## Booms are paid for with recessions

| | Output | Inflation |
|:-----------------------------------|:------:|:------:|
| $A$, before the boom | 0% | 2% |
| $B$, first year of the boom | +1% | 3% |
| $C$, after eight years | 0% | 4% |
| $D$, first year after the boom | [−1%] | 3% |

- Added up over all years, output is [zero]: the slump takes back what the boom gave.
- The path turns against the clock: first more output, then more inflation, then less output.

[A boom is a loan, and a slump pays it back.]

Read the table while you point at the loop of Fig. 15. After D, both gaps halve each year until the economy is back at A. What remains is many years of high inflation.

Keep the direction in mind: question 6 of the notebook looks for this loop in real data.

Numbers: the Fig. 15 readouts and the Model overview's event 3: π₁₀ − π̄ = λ(π₉ − π̄) ≈ 1, so inflation is about 3 percent and output about −1 percent at D. The textbook's label π₁ = π₁₀ holds here because b̄m̄ν̄ = 1; the book chapter asks whether it still holds with ν̄ = 2.

Equation (8): inflation starts and ends at 2 percent with no inflation shocks, so the sum of output is zero.

Why central banks try to keep output at potential: the boom brings no net gain in output, only a long spell of high inflation and then a recession. An exercise of the book chapter: for a shock that lasts 3 periods, inflation peaks at 3.75 percent.

The loop is the prediction of the model that Act III tests.

## The central bank sets the shape of a slump, and the AS curve sets its size

| A higher … | First year of recession | Return to target | Total loss of output |
|:-----------------------------|:----------------:|:--------------:|:---------------:|
| response of the bank, $\bar{m}$ | deeper | faster | [the same] |
| slope of AS, $\bar{\nu}$ | milder | faster | [smaller] |

- Which of the two would you like to change, as a central banker?
- The bank chooses $\bar{m}$. The slope $\bar{\nu}$ and expectations come from firms.

[To pay less for low inflation, a bank must change what firms expect.]

The table is "the role of the parameters" of the book chapter, from equations (5) to (9) with λ = 1/(1 + b̄m̄ν̄), which falls when m̄ or ν̄ rises. In a boom, a higher m̄ also keeps inflation at C closer to the target, and ν̄ does not change that point.

The question on the slide: ν̄, or better, expectations themselves. The bank chooses m̄, but m̄ only gives the slump another shape.

## Three events in one table

| Event in Islandia | Output, year 1 | Inflation, year 1 | Output, all years |
|:----------------------------------------------|:---------------:|:------------------:|:---------------------:|
| Price shock of 2 points, one year | −1% | 3% | −2% |
| Target from 4% to 2% | −1% | 3% | −2% |
| Demand shock of 2%, nine years | +1% | 3% | 0% |

[One diagram, three shocks, one rule. Every path home follows the same law: half of the distance each year.]

For home: the results of the book chapter for the three events, with m̄ = 1/2, b̄ = 2, and ν̄ = 1. "Output, all years" is in percent of the potential output of one year.

# Rules meet the data

[Act III]

## The Fed and the rule in three years

[Notebook question 5 · 4 minutes]

[The Fed is the central bank of the United States. In 1975, 2009, and 2022, its interest rate was below our rule.]

1. **Predict.** In which year was the distance smallest? In which years does it shrink when the rule also looks at output?
2. **Test.** Run the cell, and read the three years. Then move **x** from 0 to 0.5: now the rule also looks at output.
3. **Explain.** One of the three gaps disappears. What was special about that year?

[**Finished early?** Move **r_bar** to 0. Does a lower normal interest rate explain 2022?]

Our rule looks only at inflation (x = 0). The graph has averages of each year. Ask first what the room knows about output in the three years.

The next slides give the answer. Collect predictions first.

## A slump can explain 2009, but not 1975 or 2022

| Interest rate, percent | 1975 | 2009 | 2022 |
|:-----------------------------------|:------:|:------:|:------:|
| The Fed | 5.8 | 0.2 | 1.7 |
| Rule with inflation only | 13.6 | 2.4 | 9.0 |
| Rule with inflation and output | 11.5 | [0.1] | [9.5] |

- In 2009, output was 4.7% below potential. The full **Taylor rule** also asks for a rate near zero.
- In 1975 and in 2022, the rate of the Fed was far below both rules.

[A rule is a yardstick. A large distance is a question, not yet a mistake.]

Compare with the predictions of the room. The distances to the rule with inflation only: 7.8 points in 1975, 2.2 points in 2009, and 7.4 points in 2022.

The full rule of John Taylor: i = r̄ + π + ½(π − 2) + ½Ỹ. Core inflation was 8.39, 0.93, and 5.36 percent, and short-run output −4.12, −4.66, and +0.92 percent. In 1975 there was a deep slump too, so x brings the rule closer, from 13.6 to 11.5. It does not close the gap.

The numbers are averages of each year, from the class notebook. The book chapter works with quarters, so its numbers for a period are a little different.

The fast student with r_bar = 0: the rule of 2022 asks for 7.0 percent, still 5.4 points above the Fed. For 2009, a normal rate of zero also closes the gap (0.4 against 0.2 percent). So the data of one year cannot say which of the two explanations is right.

## The simple rule follows the big swings of the Fed, with three large gaps

[Data: Board of Governors of the Federal Reserve System, effective fed funds rate ([`FEDFUNDS`](https://fred.stlouisfed.org/series/FEDFUNDS)); U.S. Bureau of Economic Analysis, core PCE price index ([`JCXFE`](https://fred.stlouisfed.org/series/JCXFE)), via FRED. Chart inspired by Fig. 13.16 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home, or for a class with more time: the same two lines by quarter.

How to read it: quarterly, in percent. The actual fed funds rate against the rule i = r̄ + π + m̄(π − π̄) with m̄ = 1/2 and π̄ = 2, using core PCE inflation over the last four quarters (prices of consumer spending without food and energy, the measure that reproduces the textbook's line). The slider sets r̄; the title gives the average gap, actual minus rule, since 2009.

Do live:

1. r̄ = 2 (Taylor): point at the rise in the 1970s, the peak around 1980, the long decline. The highest rule rate is 16.15 percent in 1975Q1.
2. Point at 1967–1980: the actual rate is well below the rule.
3. Point at 2009–2020 and 2021–2022: far below again.
4. Lower r̄ to 0: the gap since 2009 shrinks from −2.89 to −0.89 points. Many economists now think the neutral real rate fell, but 2021–22 is still far off.

The book chapter also has the same test for 33 economies (BIS policy rates, OECD core CPI): the euro area, the U.K. and Canada were also below the rule after 2009, by 2.2, 3.3 and 2.6 points on average, and by 4.7, 5.9 and 5.5 points in 2021–2022.

## The rule describes the Fed well, except in the 1970s, after 2008 and in 2021–22

| Fed minus rule, on average | Points |
|:-----------------------------------|:------:|
| 1967–1980 | −2.3 |
| 2009–2020 | −2.7 |
| 2021–2022 | [−6.7] |

- From 1960 to 2023, the two lines moved together: a correlation of [0.75].
- From 1967 to 1980, the rate was too low, and inflation rose.
- In 2021 and 2022, the Fed raised its rate late.

[One line of algebra describes most of 60 years. The rest is judgment, or error.]

Numbers: the book chapter's key numbers. Average gap (actual minus rule): 1967–1980, −2.29 points; 1990–1993, −0.94; 2001–2004, −1.67; 2009–2020, −2.71; 2021–2022, −6.74. Correlation 0.75 from 1960Q1 to 2023Q1.

Interpretation, with care. After 2008 the Fed was at the zero lower bound: it could not go much below zero, and it used other tools (Chapter 14). The simple rule did not ask for a negative rate: it asked for 2.4 percent in 2009 and 3.2 percent in 2010. Only the rule that also looks at output asked for about zero in 2009. In 2021–22 the Fed raised rates late after the pandemic; the debate is whether it misread the inflation as temporary.

Latest data in the file: fed funds 3.67 percent in 2026Q3; core inflation 3.10 percent in 2026Q2.

## When the interest rate rises less than inflation, inflation explodes

[When inflation rises, raising the interest rate a bit is enough to fight it.]

[If the interest rate rises by less than inflation, the **real** rate falls. People spend more, and inflation grows. With $\bar{m} = -\tfrac{1}{4}$, the distance to the target doubles each year: [2, 4, 8, 16] points.]

Question 1, turned around: when inflation rises by one point, this bank raises its rate by only 0.75 points. The real rate falls by a quarter of a point. This slide is the key to the case of the first slide.

Numbers: the book chapter's check with m̄ = −0.25 in the baseline: b̄m̄ν̄ = −1/2, λ = 1/(1 − 0.5) = 2, and the inflation gap is 2.00, 4.00, 8.00 and 16.00 points in periods 1 to 4.

This is often called the Taylor principle. Clarida, Galí and Gertler (2000) estimate that the Fed's response to inflation was below one for one before 1979 and well above one afterwards, one explanation for the high and unstable inflation of the 1970s (Fig. 16 shows the actual rate far below the rule then).

## A formula of one line follows the interest rate of the Fed

[0.75]
[Correlation between the interest rate of the Fed and the rule $i = 1 + 1.5\,\pi$, 1960–2023]

[Could a robot lead the Federal Reserve? When is a rule good enough, and when do we need judgment?]

For home, before the policy slide. The number comes from the check of Fig. 16 in the book chapter: the correlation of the actual fed funds rate with John Taylor's simple rule, quarterly, from 1960Q1 to 2023Q1, is 0.75. The rule uses only one input, core PCE inflation, and three numbers that are all 2: r̄ = 2, m̄ = 1/2, π̄ = 2. Then i = 1 + 1.5π.

The textbook opens with a provocative question: could we replace the chair of the Fed with a robot? Nobody proposes it seriously, but the question is useful. If one line of algebra describes decades of policy, what are the hundreds of economists at the Fed doing? And what goes wrong when the Fed departs from the line, as in the 1970s or in 2021–22?

Ask the room: who sets interest rates where you live? Do they follow a formula? Would you trust one?

## Should the Fed follow a rule?

[The parliament of the United States gives the Fed its goals, not its methods. Should the Fed promise to follow a formula, or decide freely each time?]

### What the model says
- People can predict a rule, so they know what to expect.
- The rule must react more than one for one.

### What it leaves out
- New shocks: 2008 and 2020.
- Nobody knows $\bar{r}$, and it moves.
- Output data are revised later.

The left column is Act I and the Fig. 16 test. The right column: no rule could have foreseen the financial crisis or the pandemic, when the Fed's discretion (emergency lending, asset purchases) mattered a lot; the rule's answer depends on r̄, as the Fig. 16 slider shows (a 2-point change in r̄ moves the rule by 2 points every quarter); and data that are new get revised (the slides on Fig. 17).

The research. Taylor (1993, Carnegie-Rochester Conference Series on Public Policy) proposed the rule as a description and a guide, not as a formula to follow mechanically. Kydland and Prescott (1977, Journal of Political Economy) show why commitment can beat discretion: a bank free to surprise the public with inflation ends up with higher inflation and no gain in output (the time consistency problem; Nobel Prize 2004). Barro and Gordon (1983, Journal of Monetary Economics) add that reputation can do part of a rule's work. The Fed's Monetary Policy Report to Congress has compared its rate with several simple rules since 2017.

The textbook's answer: no robot, but rules as guidelines. Bernanke calls the middle ground "constrained discretion": flexibility in the short run, a firm commitment to the inflation target over the long run.

Ask the policy students: if a rule is published, who gains from it: the central bank, markets or voters?

## A boom in the United Kingdom

[Notebook question 6 · 4 minutes]

[In 1988, output in the United Kingdom was 5.7 percent above potential. Inflation was 4.2 percent.]

1. **Predict.** When was inflation highest: in 1988, in 1990, or in 1993?
2. **Test.** Run the cell. Start at 1986, and follow the thin line from year to year until 1995.
3. **Explain.** In which direction does the line turn? Tell the story of each side of the loop with the AS curve or the AD curve.

[**Finished early?** Write **"Sweden"** in the place of the United Kingdom. Is the loop the same?]

The straight line in the graph is not the story: it says that boom years have only a little more inflation. The order of the years is the story.

The next slides give the answer. Collect predictions first.

## Inflation was highest two years after the boom: the loop is real

| United Kingdom | 1986 | 1988 | 1990 | 1991 | 1993 |
|:------------------------|:---:|:---:|:---:|:---:|:---:|
| Short-run output (%) | +0.4 | [+5.7] | +2.7 | −1.4 | −4.1 |
| Inflation (%) | 3.4 | 4.2 | [8.0] | 7.5 | 2.6 |

- First the boom, then inflation (AS moves up), then the slump, then less inflation.
- The line turns against the clock, as in the model.
- A straight line misses this: it does not know which year comes first.

[Inflation comes late, and it leaves late. A central bank must act before it sees the result.]

Compare with the predictions of the room. Most say 1988, the year of the boom.

Walk along the loop: from 1986 to 1988 to the right, from 1988 to 1990 up, from 1990 to 1993 to the left, and then down. The first part is the shift of AD, the second one the shift of AS, as firms expect more inflation. The third one is the reaction to high inflation.

The numbers are from the OECD (output gap) and the World Bank (inflation). The book chapter calls it a textbook loop. One loop is no proof: other shocks hit the United Kingdom in these years too.

The fast student with Sweden: output was highest in 1989 (+3.1 percent), inflation in 1990 (10.4 percent), and the slump was deepest in 1993 (−5.8 percent). The same direction.

## U.S. years also turn in loops, and the largest are before 1985

[Data: BEA real GDP ([`GDPC1`](https://fred.stlouisfed.org/series/GDPC1)); CBO potential GDP ([`GDPPOT`](https://fred.stlouisfed.org/series/GDPPOT)); BLS CPI ([`CPIAUCSL`](https://fred.stlouisfed.org/series/CPIAUCSL)), via FRED; the textbook's data vintage of 30 March 2023 from [ALFRED](https://alfred.stlouisfed.org/series?seid=GDPPOT). Chart inspired by Fig. 13.17 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

Ask first: in which decades should the loops be largest?

How to read it: each point is one year, connected in order. Horizontal: the output gap, actual GDP relative to the CBO's estimate of potential, in percent. Vertical: CPI inflation. A few key years are labeled; hover shows the rest. The buttons pick the period and the data vintage.

Do live:

1. "1960–1985": the boom of the late 1960s raises inflation; the high inflation of 1974–75 and 1979–80 is followed by deep recessions (1975, 1982), and inflation falls. Counterclockwise.
2. "1985–2025": smaller loops, the Great Moderation. The exceptions: 2009–2011, when inflation rose despite the slump, and the jump to 8 percent in 2022.
3. "1985–2022, textbook data": the whole cloud moves left by about 1 point. Same shape, different level.

## The gap that a central bank sees today may change tomorrow

| Output gap (short-run output), U.S. | Data of 2023 | Data of today |
|:------------------------------------|:------:|:------:|
| 2009 | −5.2% | −4.7% |
| 2021 | [−1.3%] | [+0.8%] |

- The year 2021 was a slump, and then it became a boom. The main reason: the estimate of potential output is lower now.
- Before 1985, the loops of the United States are large. After 1985, they are smaller.

[Nobody can observe potential output. A rule that looks at the gap inherits every error.]

Numbers: the book chapter's key numbers. 2009 gap: −5.20 percent (textbook vintage), −4.66 (current); 2021: −1.29 vs +0.81; 2022: −1.04 vs +0.92. Current minus textbook gap, 1985–2022: 1.03 points on average, 2.10 at most. Inflation rose from −0.32 percent in 2009 to 3.14 percent in 2011, partly because of energy and commodity prices: an inflation shock during a slump.

Other countries (fig. 17b in the book chapter, OECD gaps for 40 economies): the United Kingdom of question 6, and Japan. Japan from 1995 to 2013: inflation between −1.4 and +1.8 percent whatever the gap did, as if ν̄ were close to zero. The OECD's U.S. gap for 2009 is −3.98 percent: another model, another number.

For the policy students: a rule that reacts to the output gap inherits all of these revisions.

## Forecasting the Great Recession

[Did professional forecasters see the collapse in jobs of 2008–09 coming?]

Ask: if the Fed could forecast demand shocks well, it could offset them before they raise inflation (the boom of Act II). How good are forecasts? Let students guess how far off the one-year-ahead forecasts were in 2008.

## Forecast after forecast expected a mild slowdown while jobs collapsed

[Data: Federal Reserve Bank of Philadelphia, Survey of Professional Forecasters, median forecasts of payroll employment ([`EMP`](https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/emp)); BLS payroll employment ([`PAYEMS`](https://fred.stlouisfed.org/series/PAYEMS)), via FRED; after Stock and Watson (2017). Chart inspired by Fig. 13.18 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the thick line is actual U.S. nonfarm payroll employment, in millions. Each thin line is the median forecast made in one quarter, from 2007Q4 to 2009Q4, for that quarter and the next four. Click legend entries to show or hide single forecasts.

Do live:

1. Show only the 2007Q4 and 2008Q1 forecasts: employment was expected to keep growing or hold steady.
2. Add 2008Q4, made after the panic of October 2008: a far milder fall than what happened.
3. Add the 2009 forecasts: only from mid-2009, near the trough, do they catch up.

James Stock and Mark Watson called this the "mother of all forecast errors". The survey covers only the U.S.

## Forecasters missed the collapse by millions of jobs

- From 2007 to 2009, every forecast for the next year was too high, by up to [7.2 million] jobs.
- Each new forecast was lower, and still too high. Only in the middle of 2009 did the error fall to about [1 million].
- A central bank that cannot see a shock coming reacts only when the data show it.

[This is one reason why rules look at inflation, which we observe, and not at shocks, which we see too late.]

Numbers: the book chapter's forecast errors, four quarters ahead (the largest is the survey of 2008Q3): 2007Q4 survey 4.25 million jobs too high; 2008Q1 6.18; 2008Q2 6.83; 2008Q3 7.24; 2008Q4 5.86; 2009Q1 3.04; 2009Q2 0.90; 2009Q3 1.27; 2009Q4 0.95.

The link to the model: the textbook's "further thoughts on demand shocks". In principle the bank could set the interest rate to offset ā exactly and skip the whole boom-bust loop of Fig. 15. In practice ā is seen late and imperfectly, even by professionals. A rule that reacts to inflation reacts to the shock indirectly, through the AS curve.

## Inflation in rich economies

[Was the fall of inflation since the 1980s a U.S. achievement?]

U.S. Fed chairs Volcker, Greenspan, Bernanke and Yellen get much credit for low inflation. Ask: did inflation fall just as much elsewhere? If so, what does that say about the credit?

## Inflation was high everywhere in the 1970s and low almost everywhere after the 1980s

[Data: OECD consumer price indices (`DSD_PRICES@DF_PRICES_ALL`), via the [OECD Data Explorer](https://data-explorer.oecd.org/); World Bank, World Development Indicators ([`FP.CPI.TOTL.ZG`](https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG)) for the euro area and other economies. Chart inspired by Fig. 13.19 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: annual CPI inflation, in percent. The buttons list a group of countries in the legend ("Textbook" = the U.S., the U.K., the euro area and Japan); a click on a country in the legend adds or removes it.

Do live:

1. "Textbook": the 1970s peaks, the U.K. 24.2 percent in 1975, Japan 23.2 percent in 1974. Then low and stable from the 1990s; Japan near zero or below for almost two decades.
2. 2021–2022: inflation returns in the U.S., the U.K. and the euro area, then falls back in 2023–2024. Japan later, from 2022, still about 3 percent in 2025.
3. Add Germany and Switzerland: 1970s peaks of only 7.0 and 9.8 percent.

Data note: the textbook's U.S. line ends at about 6.3 percent in 2022, but the full-year value is 8.0 percent; the textbook probably used an early partial-year number.

## The taming of inflation was global

| Average inflation | U.S. | U.K. | Euro area | Japan |
|:-----------|:----:|:----:|:----:|:----:|
| 1970s | 7.1% | [12.6%] | 8.5% | 9.0% |
| 1990s | 3.0% | 3.6% | 3.8% | 1.2% |
| 2010s | 1.8% | 2.1% | 1.3% | 0.5% |

- Germany and Switzerland had central banks that were known for fighting inflation. Their highest rates in the 1970s were only 7.0% and 9.8%.

[Inflation fell everywhere. Either good policy spread to all countries, or all of them were lucky.]

Numbers: the book chapter's inflation by decade and peaks in 1970–1979 (U.S. 11.25, U.K. 24.21, euro area 14.66, Japan 23.20 percent); Germany and Switzerland from the Fig. 19 notes.

Latest values: 2025 inflation, U.S. 2.69, U.K. 3.9, euro area 2.47, Japan 3.17 percent.

The textbook: a precise accounting of the taming of inflation is not available. The next slide is the debate.

## Good policy or good luck?

[After the middle of the 1980s, inflation and output became much more stable. Was it the work of the central banks?]

### Better policy
- The Fed reacts more strongly after 1979.
- Germany and Switzerland: low peaks.
- Independent banks with a public target.

### Good luck
- Smaller shocks than in the 1970s.
- Many series became calmer, not only inflation.
- Luck ended in 2008 and in 2021–22.

The left column: Clarida, Galí and Gertler (2000, Quarterly Journal of Economics) estimate policy rules before and after Volcker; the Fed's response to inflation rose from below one for one to well above it. Romer and Romer (2004, Journal of Economic Perspectives), a case study in the textbook, argue that Fed chairs who understood the costs of inflation and the limits of policy did much better, and that their views were visible before they were appointed. The Bundesbank and the Swiss National Bank peaked low in the 1970s (Fig. 19).

The right column: Stock and Watson (2002, NBER Macroeconomics Annual) attribute much of the fall in U.S. output volatility after the mid-1980s to smaller shocks, with improved policy a smaller part. The answer is contested; most estimates leave a role for both.

The model gives a way to think about it: a smaller ō and ā give smaller loops (good luck); credibility and a well-chosen m̄ make shocks fade faster and cost less (good policy).

Ask: what evidence would separate the two? (Compare countries with different policies but similar shocks, or periods with similar shocks and different policies.)

## Firms can also look ahead, to the target

$$\text{AS:}\quad \pi_t = \pi^e_t + \bar{\nu}\,\widetilde{Y}\!_t + \bar{o}$$

- Until now: $\pi^e_t = \pi_{t-1}$. Firms look back.
- **Rational expectations:** firms use all they know, also the target that the bank announces.
- **Credibility** $c$: how much firms trust the announcement, from 0 (not at all) to 1 (fully).
- The new expectation is an average: $\pi^e = c \times \text{new target} + (1 - c) \times \text{old inflation}$.

[When firms believe the target, expected inflation falls before inflation does.]

Stop here: question 7 of the notebook asks what this does to the bill. The formula, for after the question: Ỹ₁ = −b̄m̄λ(1 − c)(π̄ − π̄′).

Equation (11) keeps expected inflation in the AS curve instead of last year's inflation. Robert Lucas developed the idea of rational expectations (Nobel Prize 1995).

The credibility share c is the book chapter's addition, not the textbook's: after a cut in the target from π̄ to π̄′, firms build the share c of the cut into their expectations. The algebra of step 2 goes through with π^e in place of π_(t−1); expected inflation is above the new target by (1 − c)(π̄ − π̄′).

The book chapter's check: c = 0 gives Ỹ₁ = −1.00 and π₁ = 3.00 (Event 2), c = 1/2 gives −0.50 and 2.50, c = 1 gives 0.00 and 2.00.

## When firms believe the central bank

[Notebook question 7 · 3 minutes]

[Inflation is 6 percent, and the target is 2 percent. Half of the firms believe the target. On average, firms expect 4 percent.]

1. **Predict.** Without trust, the total loss of output is 4 percent. Is it now 4, 2, or 0 percent?
2. **Test.** There is no slider for trust. When firms expect 2 points less, AS starts 2 points lower: move **o** from 0 to -2.
3. **Explain.** What can trust do that a higher interest rate cannot do?

[**Finished early?** All firms believe it: move **o** to -4. What is left of the recession?]

Say this before students start: the page calls o an inflation shock, and here it stands for trust. AS is expected inflation, plus the effect of output, plus o. So 2 points less expected inflation and o = -2 give the same curve, and the same years after it. The text above the graph gives the total loss after the slider moves. Compare with question 4: there, the reaction of the bank did not change the total.

The next slides give the answer. Collect predictions first.

## Half of the trust removes half of the bill

| From 6% to 2%, credibility $c$ | 0 | ½ | 1 |
|:-------------------------------------|:------:|:------:|:------:|
| Firms expect | 6% | 4% | 2% |
| Inflation in year 1 | 4% | 3% | 2% |
| Loss of output, all years | 4% | [2%] | [0%] |

[Inflation never falls without a recession.]

[It can, if firms believe the bank. But a bank that is tempted to surprise them is not believed: the **time consistency problem**.]

Compare with the predictions of the room. In question 4, a tougher bank changed the shape of the recession, and not the bill. Trust changes the bill: the total loss is (1 − c)(6 − 2)/ν̄.

The fast student: with o = −4, all firms expect 2 percent. Inflation is 2 percent in the first year, and output stays at potential.

The book chapter has the numbers for a target from 4 to 2 percent: with c = 0, 0.5, and 1, output in year 1 is −1.00, −0.50, and 0.00 percent, and inflation 3.00, 2.50, and 2.00 percent. Over 20 years, output lost is 2.00 percent without trust. In that example and in ours, trust counts only in the first year: after that, firms look back again.

The time consistency problem (Kydland and Prescott): once firms and workers have set prices and wages on the basis of low expected inflation, a central bank is tempted to stimulate for a quick boom. Firms anticipate the temptation and build it into their prices: high inflation, no gain in output. A commitment, like Ulysses tied to the mast so as not to steer toward the Sirens, can be worth more than discretion.

The Lucas critique: a model with fixed expectations gives wrong answers about a new policy, because people change their expectations when the policy changes.

## If firms believe the new target, inflation falls with no recession

[Model figure: target cut from 4% to 2%, with expected inflation $c\cdot 2 + (1-c)\cdot 4$; the slider for credibility is an addition of the book. Adapted from Fig. 13.20 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

For home: the same experiment from 4 to 2 percent, with a slider for trust.

How to read it: AD and AS are the old curves through A (0, 4); AD′ is the new policy curve, shifted down by 2 points; AS′ is the AS curve with the expectations set by the slider. B is the economy in period 1. The title gives expected inflation, inflation and output.

Do live:

1. Credibility 1.00: expected 2.00, π = 2.00, Ỹ = 0.00. Both curves move down together; A to B at potential output. The textbook's figure.
2. Credibility 0.50: expected 3.00, π = 2.50, Ỹ = −0.50.
3. Credibility 0: expected 4.00, π = 3.00, Ỹ = −1.00, the adaptive case of Event 2.

## Can a central bank make a disinflation cheap?

[A central bank must lower inflation. Can announcements, targets, and a good name do a part of the work?]

### What the model says
- The bill shrinks with $1 - c$.
- A public target tells firms what to expect.

### What the evidence adds
- Trust must be earned first.
- A new policy regime can end a hyperinflation fast.
- How much a target helps is debated.

The left column is question 7 of the notebook. The right column: in practice credibility is earned, and disinflations have rarely been free.

The research. Goodfriend and King (2005, Journal of Monetary Economics), "The incredible Volcker disinflation", argue that the 1979–84 disinflation was costly because the public did not believe the Fed at first; expected inflation, measured in long-term interest rates, stayed high for years. Sargent (1982, "The ends of four big inflations", in Hall, ed., Inflation: Causes and Effects, University of Chicago Press) shows that the hyperinflations of the 1920s in Austria, Hungary, Poland and Germany stopped abruptly when fiscal and monetary regimes changed, with smaller output costs than the adaptive model predicts. Ball (1994, "What determines the sacrifice ratio?", in Mankiw, ed., Monetary Policy, University of Chicago Press) finds that quick disinflations cost less output per point than slow ones. On inflation targeting itself, Ball and Sheridan (2005, in Bernanke and Woodford, eds., The Inflation-Targeting Debate) find that OECD countries that adopted targets did not perform much better than those that did not, once other factors are accounted for; others find larger gains in emerging economies. Name it as contested.

The U.S. adopted an explicit 2 percent target in 2012, Japan in 2013. Bernanke calls it "constrained discretion".

Ask the policy students: would you rather have a central bank with a published target and less discretion, or a trusted chair with more?

## Three centuries of U.K. inflation

[Which period of U.K. history came closest to low and stable inflation?]

Explain the goal first: a central bank wants inflation of about 2 percent, every year, with as little variation as possible. Ask students to guess which period of the last 300 years came closest: the gold standard, the postwar decades, or the age of inflation targets.

## Only 1997–2016 came close to low and stable inflation

[Data: Bank of England, *A millennium of macroeconomic data for the UK* (Thomas and Dimsdale, version 3.1), CPI inflation to 2016, [research datasets](https://www.bankofengland.co.uk/statistics/research-datasets); ONS CPI index ([`D7BT`](https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7bt/mm23)) from 2017; after Reis (2022). Chart inspired by Fig. 13.21 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: each point is a 20-year window of U.K. history since 1737. Horizontal: average yearly inflation in the window. Vertical: its volatility, the standard deviation of the yearly rates. The goal is the point (2, 0): 2 percent inflation with no variation. The last window, 2017–2025, has only 9 years and is marked differently. Hover over a point to see its distance to the goal.

Point at:

1. The war years, 1797–1816 and 1917–1936: low average inflation but huge volatility.
2. Deflation in much of the 19th century, and high inflation from 1937 to 1996.
3. 1997–2016, the years of Bank of England independence and inflation targeting: 1.9 percent on average with a volatility of 1.1.
4. 2017–2025 drifting away, pulled by the burst of 2021–2023.

## With a target and an independent bank, the U.K. had its best two decades in 300 years

| United Kingdom | Average inflation | Volatility |
|:-----------------------------------|:------:|:------:|
| The goal | 2% | 0 |
| 1997–2016 | [1.9%] | [1.1] |
| 1877–1896, the next best period | −1.0% | 1.7 |
| 2017–2025, only nine years | 3.6% | 2.7 |

- Volatility says how much the rate changes from year to year.
- This is one country in one period. It shows no cause.

[Low and stable inflation is young, and it can be lost.]

Numbers: the book chapter's key numbers. Distances to the goal (2, 0): 1997–2016, 1.07; 2017–2025 (9 years, average 3.63, volatility 2.70), 3.16; 1877–1896 (average −1.02, volatility 1.73), 3.48; 1897–1916, 4.67; 1857–1876, 4.85. 1977–1996: average 6.34, volatility 4.07.

Other countries (fig. 21b in the book chapter, the Jordà–Schularick–Taylor Macrohistory Database for 17 more countries since 1870): in 16 of the 18 countries, the window closest to the goal is 1997–2016. Canada's is even closer than the U.K.'s (1.86 percent, volatility 0.68). In Japan and Switzerland, where inflation averaged close to zero in 1997–2016, the partial window 2017–2025 comes closest. Germany's 1917–1936 window holds the hyperinflation of 1923, so the chart leaves it out.

The textbook's conclusion: the Great Moderation was a great accomplishment of monetary policy, but the name seems quaint after 2008, the pandemic and 2021–22.

## "Real people are not that naive"

[A skeptic says: "Your firms expect the inflation of last year. Real firms read the news and listen to the central bank. When policy changes, their expectations change too. So the model is wrong: this is the Lucas critique."]

[Reply: the model needs only expectations that move **slowly**. The loops in the data say that they do, and lower inflation has cost real recessions. With more trust, the same model gives a smaller bill.]

Take the objection seriously. Lucas (1976, Carnegie-Rochester Conference Series on Public Policy) showed that a model with fixed expectations can give wrong answers about a new policy, and modern models build rational expectations in. The textbook itself presents rational expectations as a second benchmark.

The reply. First, sticky expectations are an empirical fact more than a theory: the Volcker disinflation cost a deep recession (Goodfriend and King 2005 attribute it to low credibility), and the loops of question 6 and of Fig. 17, against the clock, appear only if inflation adjusts slowly. Second, the textbook's case study raises the question whether people can compute the implications of a policy change, and whether the cost of doing so keeps inflation sticky; research continues. Third, reality is somewhere between the two cases, and the slider for credibility in Fig. 20 is a way to think about it.

Ask: what measure of expected inflation would you watch if you were a central banker? (Surveys of households and firms, professional forecasts, the gap between nominal and inflation-protected bond yields.)

## Two minutes about one central bank

[Notebook question 8 · to present after class · 4 minutes]

[Tell the story of one central bank in one period, with one graph and one number.]

1. **Choose.** Take one country, and write what you expect: was its interest rate above or below the rule when inflation was high?
2. **Look.** Write its name in the first line, and run the two cells one after another.
3. **Prepare.** Keep one graph. Write the fact, the number, and what the rule does not see in this country.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. The first graph has 46 countries, such as Japan, Bolivia, Peru, Indonesia, India, and South Africa. Countries with the euro have no interest rate of their own: France, Italy, and Spain end in 1998, and Germany does not work. The graph says above it which inflation it uses.

This question has no answer in the slides. Every student brings a different one.

## Back to Türkiye: the central bank turned the rule around

| Percent, average of the year | 2021 | 2022 | 2024 | 2025 |
|:--------------------------------|:------:|:------:|:------:|:------:|
| Inflation, without food and energy | 17.4 | [58.2] | 61.3 | 35.8 |
| Rate of the central bank | 17.6 | [12.6] | 49.0 | 42.8 |
| Real rate | 0.2 | −45.6 | −12.3 | [+7.0] |
| Rate of the simple rule | 27.0 | 88.3 | 93.0 | 54.7 |

- **The rule:** inflation rose, and the real rate fell. Loans became cheap.
- **Expectations:** high inflation today is high expected inflation next year.
- **Trust:** a new policy must be believed before low inflation is cheap.

Return to the numbers of the board. Ask one student to explain the case now with the three acts, in three sentences. Then ask which number on the board was close to the rule.

Act I: with inflation of 58 percent, the simple rule asks for 1 + 1.5 × 58 = 88 percent. In one quarter, the third of 2022, the policy rate was 13 percent and core inflation 67 percent: a real rate of −54 percent (practice problem 5).

Act II: when the shock is over, firms still expect high inflation. In the model it needs a slump, or trust, to come down.

Act III: with a real rate that falls when inflation rises, the distance to the target grows each year. In 2023 the central bank changed its policy and raised its rate. In 2025 the real rate was above zero, and core inflation fell from 61 to 36 percent.

What we do not know: how much of the inflation came from the interest rate, and how much from other shocks, such as energy prices and the exchange rate. The model explains the direction, and not the size. For numbers as large as these, i − π is only a rough measure of the real rate.

Data, through the library pymacro102: policy rate of the Bank for International Settlements, core inflation of the OECD. With two decimals: inflation 17.36, 58.18, 61.30, 35.79; policy rate 17.58, 12.62, 48.96, 42.83; rule 27.04, 88.27, 92.95, 54.69.

## What to remember from this chapter

- **The rule** makes AD slope down. In the long run, inflation is on target.
- **Shocks fade slowly**, because firms expect the inflation of last year.
- **The bill** for one point less inflation is $1/\bar{\nu}$, for a gentle and for a tough bank. A slump pays back a boom.
- **The Fed** is often close to the rule, with large gaps in the 1970s and in 2021–22.
- **Trust** makes low inflation cheap.

Ask each student to write one sentence answering the question on the title slide: what happens to output and inflation when the central bank follows a rule? A good answer: the rule makes AD slope down, the economy always returns to the target with output at potential, but because expectations are sticky the return is slow and costs output; a credible target makes it cheaper.

For the policy students, three habits: ask whether a shock is a price shock or a demand shock (opposite or same signs); judge a disinflation by its total cost, not its depth; and ask how much the public believes the central bank.

##

Walk the three branches of the mind map in about a minute each: a rule and one diagram (cyan), three events (lavender), rules meet the data (green). Click the image to zoom in.

## A rule keeps inflation near its target, and trust makes low inflation cheap

[Next: Chapter 14, Financial Crises and the Short-Run Model]

This chapter gave the central bank a rule and put the short-run model into one diagram. Chapter 14 adds financial crises: what happens when the interest rate the bank sets is not the rate firms and households pay, and when the rule asks for a rate below zero.

## Sources: data and models

- **Figs. 1, 3, 5, 6, 8, 9, 11, 12, 13, 15 and 20, the AS/AD model.** Simulations of the book chapter with the baseline $\bar{\pi} = 2$, $\bar{m} = 1/2$, $\bar{b} = 2$, $\bar{\nu} = 1$. Adapted from Figs. 13.1, 13.3, 13.5–13.15 and 13.20 in Jones (2024); the credibility slider and the time-path panels are additions of the book.
- **Fig. 16, the policy rule.** Federal Reserve Board, [`FEDFUNDS`](https://fred.stlouisfed.org/series/FEDFUNDS); BEA, [`JCXFE`](https://fred.stlouisfed.org/series/JCXFE), via FRED; other economies: BIS policy rates (`WS_CBPOL`), OECD CPI excluding food and energy. Inspired by Fig. 13.16 in Jones (2024).
- **Tables from the class notebook.** The Fed in 1975, 2009, and 2022: Federal Reserve Board, BEA, and CBO, via FRED. Türkiye: BIS policy rates, OECD consumer prices without food and energy. The United Kingdom from 1986 to 1995: OECD *Economic Outlook*; World Bank WDI. All through the library `pymacro102` 0.8.0.
- **Fig. 17, inflation-output loops.** BEA [`GDPC1`](https://fred.stlouisfed.org/series/GDPC1); CBO [`GDPPOT`](https://fred.stlouisfed.org/series/GDPPOT); BLS [`CPIAUCSL`](https://fred.stlouisfed.org/series/CPIAUCSL), via FRED and [ALFRED](https://alfred.stlouisfed.org/series?seid=GDPPOT); OECD *Economic Outlook* No. 119 output gaps. Inspired by Fig. 13.17 in Jones (2024).
- **Fig. 18, forecasts.** Federal Reserve Bank of Philadelphia, Survey of Professional Forecasters ([`EMP`](https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/emp)); BLS [`PAYEMS`](https://fred.stlouisfed.org/series/PAYEMS), via FRED; Stock, J. and M. Watson (2017), [*Journal of Economic Perspectives* 31(2)](https://www.aeaweb.org/articles?id=10.1257/jep.31.2.59). Inspired by Fig. 13.18 in Jones (2024).
- **Fig. 19, OECD inflation.** OECD consumer price indices (`DSD_PRICES@DF_PRICES_ALL`); World Bank WDI ([`FP.CPI.TOTL.ZG`](https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG)). Inspired by Fig. 13.19 in Jones (2024).
- **Fig. 21, U.K. inflation since 1737.** Bank of England, *A millennium of macroeconomic data for the UK* (Thomas and Dimsdale, v3.1); ONS [`D7BT`](https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7bt/mm23); Jordà–Schularick–Taylor [Macrohistory Database](https://www.macrohistory.net/database/); Reis, R. (2022), LSE working paper. Inspired by Fig. 13.21 in Jones (2024).
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton. **Book chapter**, with the data, code and every figure: [Intermediate Macroeconomics: An Interactive Python Approach, Chapter 13](https://quarcs-lab.github.io/macro102-site/notebooks/ch13-stabilization-policy-and-the-as-ad-framework.html).

## Sources: research cited

- **Rules and commitment.** Taylor, J. B. (1993), *Carnegie-Rochester Conference Series on Public Policy* 39; Kydland, F. and E. Prescott (1977), *Journal of Political Economy* 85(3); Barro, R. and D. Gordon (1983), *Journal of Monetary Economics* 12(1); Bernanke, B. (2003), "Constrained discretion" and monetary policy, speech, Federal Reserve Board; Board of Governors of the Federal Reserve System, *Monetary Policy Report* (semiannual); Clarida, R., J. Galí and M. Gertler (2000), *Quarterly Journal of Economics* 115(1).
- **Expectations and disinflation.** Lucas, R. E. (1976), *Carnegie-Rochester Conference Series on Public Policy* 1; Goodfriend, M. and R. King (2005), *Journal of Monetary Economics* 52(5); Sargent, T. (1982), in R. Hall (ed.), *Inflation: Causes and Effects*, University of Chicago Press; Ball, L. (1994), in N. G. Mankiw (ed.), *Monetary Policy*, University of Chicago Press.
- **Inflation targeting and the Great Moderation.** Ball, L. and N. Sheridan (2005), in B. Bernanke and M. Woodford (eds.), *The Inflation-Targeting Debate*, University of Chicago Press; Stock, J. and M. Watson (2002), *NBER Macroeconomics Annual* 17; Romer, C. and D. Romer (2004), *Journal of Economic Perspectives* 18(1).

## Three questions that the book answers

1. Home loans have a fixed rate in one country, and a rate that moves in another. Where must the central bank react more strongly? (Practice problem 1)
2. Energy becomes very expensive. How strongly must the bank react to keep inflation at 3 percent? (Practice problem 9)
3. Inflation must not go above 3 percent. How large can a stimulus of four years be? (Practice problem 11)

[Read and run Chapter 13 online](https://quarcs-lab.github.io/macro102-site/notebooks/ch13-stabilization-policy-and-the-as-ad-framework.html). Each problem has a hint and a solution.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions.
