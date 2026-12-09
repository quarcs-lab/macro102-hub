# H. DSGE Modeling with Python

> **Question:** How do we solve a DSGE model, and how do we take it to the data?

This appendix deck has **five acts** (appendix decks may use 3–6), one per stage of the work, plus a closing
block (going further, common errors, takeaways), so the mind map has five branches.

## Act I: Ideas and tools

- **Dynamic, stochastic, general equilibrium**
  - expectations link the periods; shocks make the cycle; all markets clear
- **The workflow**
  - write → calibrate → solve → simulate → estimate
- **Snowdrop**
  - a free Python toolbox from the IMF (Goumilevski and Otterson, 2025)

## Act II: Solving with expectations

- **Guess and verify** $x_t = \phi z_t$
  - $\phi = b/(1 - a\rho) = 0.5$
- **Blanchard–Kahn**
  - one stable path, the others explode: unstable root $1/a = 1.11 > 1$
- **Newton's method on the whole path**
  - perfect foresight: ABLR and LBJ
- **A model file in YAML**
  - symbols, equations, calibration, options

## Act III: Simulating three models

- **AS/AD of Chapter 13**
  - Snowdrop matches Chapter 13 exactly (difference 0)
- **The paper's Fig. 1**
  - 2% output shock + 3-point policy-rate revision; contribution charts
- **Real business cycle model**
  - technology +10.5%: output +5.1%, consumption +0.6%

## Act IV: From model to data

- **State space**
  - Ireland's model: 3 of 7 variables observed
- **Kalman filter: predict, compare, update**
  - error 1.07 (data) → 0.76 (filtered)
- **Maximum likelihood**
  - peak = estimate, curvature = precision: $\hat\rho = 0.85$ (s.e. 0.04), truth 0.9

## Act V: Estimating Ireland (2004)

- **Maximum likelihood reproduces Ireland's Table 1**
  - $\rho_\pi = 0.36$, $\rho_g = 0.25$
- **A flat ridge**
  - start from several points: log-likelihood 2646.66 vs 2648.47
- **Priors decide where the data are silent**
  - $\omega$: 0.06 (ML) → 0.15 (tight normal prior) → 0.09 (beta prior)

## Thesis

Solving a DSGE model means finding the one stable path that satisfies every equation; estimating it means
filtering the data through the model to find the parameters that make them most likely, with priors where the data
are silent. Snowdrop does both for free in Python, and the habit that makes it reliable is to check every result:
against a hand solution, the residuals, a second starting point and the published numbers.


The drawn mind map: https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/images/mindmaps/appH-dsge-modeling-with-python-v2.png
