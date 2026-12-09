# I. The DSGE Model of Smets and Wouters

> **Question:** What does the estimated model behind Chapter 15 really say, and how do we check it?

This appendix deck has **four acts** (user decision, 2026-10-18), so the mind map has four branches.

## Act I: The model, read with care

- **14 equations in 5 blocks**
  - demand, supply, prices, wages, policy
- **Frictions**
  - habits, investment costs, utilization, sticky prices and wages
- **Taylor rule on the output gap** $y - y^p$
  - $y^p$: the same economy with flexible prices and wages
- **The file differs from the paper**
  - 29 of 29 values; one equation corrected

## Act II: Solving and checking

- **Anderson–Moore: residuals $10^{-15}$**
  - Klein: 0.02, a wrong solution
- **Units matter**
  - rates per quarter: 1 point a year = 0.25
- **Impulse response**
  - one shock, quarter by quarter

## Act III: Chapter 15's figures recomputed

- **Monetary +1 point**
  - GDP −0.20 → −0.35 in quarter 4
- **TFP +1%**
  - GDP peak +1.49; hours −0.63 at first
- **Government purchases +1% of GDP**
  - multiplier 0.94; consumption falls
- **Financial friction**
  - consumption falls most

## Act IV: Which frictions matter?

- **Hours fall after TFP even with flexible prices**
  - flexible economy: −0.43
- **Habits shape consumption; adjustment costs shape investment**
- **Interest-rate smoothing carries policy surprises**
- **Markup shocks: inflation up, output down**

## Thesis

The Smets–Wouters model joins all the pieces of Chapter 15 in one estimated system, and with the published estimates
it reproduces the textbook's impulse responses almost number for number. Getting there took care: a solver that
gave wrong answers, a model file with other numbers and a corrected equation, and shock units to translate.
Experiments then show that the frictions work together: no single one explains the patterns of Chapter 15.


The drawn mind map: https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/images/mindmaps/appI-the-dsge-model-of-smets-and-wouters-v2.png
