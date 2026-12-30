# Lecture slides: H. DSGE Modeling with Python

The deck: https://quarcs-lab.github.io/macro102-site/slides/appH/

## One number for the United States, estimated twice: 0.19 and 0.06

[0.19 or 0.06?]
[One parameter of a model of the United States, estimated twice. Both times: the same model, the same 220 quarters of data from 1948 to 2002, and the same program]

[Which number do you report? How can the same data give two answers?]

Ask the room: you run a program twice with the same data, and you get 0.19 and 0.06. Which number goes into your report? Most students say: the answer of the computer. But the computer gave both.

The parameter is ω in the model of Ireland (2004). It says how much the normal level of output moves when the wishes of households change. The meaning is not important yet. The numbers come from Section H.11: 0.193 in the first run, and 0.062 in the second run. The published number is 0.0617.

Do not tell the difference between the two runs yet: only the start of the search was different. On another computer, in Colab, the first run stopped at about 0.16. The class comes back to the two numbers before the end.

The habit of this appendix, from the first slide to the last: check every result. Against a case that you can solve by hand, against the errors that are left in the equations, against a second start, and against the published numbers.

## Five questions, from equations to estimates

- **Ideas and tools.** What is a DSGE model, and who uses it?
- **Expectations.** How do we solve a model in which the future matters today?
- **Simulation.** What do the models say, and how do we check them?
- **From model to data.** How likely are the data, if the model is right?
- **Estimation.** What do the data of the United States say, and how much do beliefs matter?

These are the five acts of the class and the five branches of the mind map on the title slide.

Students need Chapters 12, 13, and 15 (the short-run model, AS/AD, and DSGE models), and Appendices A (Python) and C (mathematics). Everything else is built from zero.

The class version has no code. The slides for home show the program Snowdrop with its code. Students who want to run it open Appendix H in Colab. The class notebook needs only the library of the book.

The cards: CHECK IT (teal) is a test that a result is right. COMMON MISTAKE (red) and IN FACT (green) are an error that many people make, and its correction. Six charts are live: move their sliders.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/appH/appH-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/appH-dsge-modeling-with-python.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/appH/appH-class-notebook.ipynb", "sections": {"H.1": ["What a DSGE model is", "h.1-what-a-dsge-model-is-and-what-estimating-one-means"], "H.2": ["The Snowdrop paper", "h.2-the-snowdrop-paper"], "H.3": ["Setup", "h.3-setup"], "H.4": ["Rational expectations from small pieces", "h.4-rational-expectations-from-small-pieces"], "H.5": ["Anatomy of a Snowdrop model file", "h.5-anatomy-of-a-snowdrop-model-file"], "H.6": ["The AS/AD model of Chapter 13", "h.6-your-first-model-file-the-asad-model-of-chapter-13"], "H.7": ["A monetary policy model with expectations", "h.7-the-papers-example-a-monetary-policy-model-with-expectations"], "H.8": ["A real business cycle model", "h.8-a-real-business-cycle-model"], "H.9": ["State space and the Kalman filter", "h.9-from-model-to-data-state-space-and-the-kalman-filter"], "H.10": ["Maximum likelihood from small pieces", "h.10-maximum-likelihood-from-small-pieces"], "H.11": ["Estimating the model of Ireland (2004)", "h.11-estimating-ireland-2004-by-maximum-likelihood"], "H.12": ["Bayesian estimation", "h.12-bayesian-estimation-priors-and-the-posterior-mode"], "H.13": ["Going further", "h.13-going-further"], "H.14": ["Concluding remarks", "h.14-concluding-remarks"]}};

# Ideas and tools

[Act I]

## Each word of "DSGE" names one feature of the model

**Dynamic**

Decisions link the periods: households save today to consume tomorrow. What people **expect** changes what they do today.

**Stochastic**

Random **shocks** hit the economy: to productivity, to the wishes of households, to costs, to monetary policy.

**General equilibrium**

All markets clear **at once**. The plans of all households and firms fit together.

[A DSGE model is a model of the business cycle. Each equation comes from a choice, or from the balance of a market.]

Link back to Chapter 15, which showed what DSGE models say about business cycles; this appendix opens the machine.

Contrast with the short-run model of Chapters 11–13. There, the IS curve, the Phillips curve and the policy rule were simply assumed, and expectations were adaptive (last year's inflation). A DSGE model derives such curves from optimization, and lets people look forward.

Ask: which of the three words does the AS/AD model of Chapter 13 lack? (It is dynamic through past inflation, and shocks hit it, but nobody looks forward and nothing is derived from optimization. Act III still solves it with Snowdrop, because the tools are the same.)

## A DSGE model is a list of equations from five ingredients

- **Choices** of households and firms: how much to save, to invest, to charge
- **Expectations:** people use the model to forecast
- **Limits and markets:** output is consumed or invested
- **Shocks:** each one fades, $z_t = \rho\, z_{t-1} + \varepsilon_t$
- **Policy rules:** how the central bank sets the interest rate (Ch. 13)

[$\rho$ is the part of the shock of the last quarter that is left. $\varepsilon_t$ is a new surprise.]

Every equation in the three models of this deck comes from one of these five ingredients. Point back to them as each model appears.

AR(1) means "autoregressive of order one": today's shock is a fraction ρ of yesterday's plus a new random surprise ε. With ρ = 0.8 a shock loses a fifth of its size each period. Appendix C's difference equations (x_{t+1} = a x_t + b) are the same object.

Rational expectations: people know the model and the odds of each shock, so they make no systematic mistakes. They do not know future shocks (a misconception we come back to in Act II).

The chapters of the ingredients: the Euler equation is in Chapter 16, the demand for capital in Chapter 17, and the policy rule in Chapter 13. The next slide is the first question, and it needs only the equation of the shock.

## A shock that lasts

[Notebook question 1 · 3 minutes]

[In 2009, productivity in the United States was 0.8 percent below its trend. In the model, 80 percent of this distance is left after one quarter: rho is 0.8. Half of it is gone after 3 quarters.]

1. **Predict.** With rho = 0.9, when is half of it gone: after about 3.5, 5, or 7 quarters?
2. **Test.** Run the cell. Move the slider **rho** to 0.9, and read the text above.
3. **Explain.** The number rho went up by only 0.1. Why does the shock last so much longer?

[**Finished early?** Move **rho** to 0.95. What happens now?]

The number for the United States is 0.795, and the slider moves in steps of 0.01. The slider A is the size of the shock: leave it. Hint for a quiet room: with 0.8, how much is lost in one quarter? And with 0.9?

The next slides give the answer. Collect predictions first.

## When half as much is lost each quarter, the shock lasts twice as long

| Persistence $\rho$ | 0.80 | 0.90 | 0.95 |
|:------------------------------------|:-------:|:-------:|:-------:|
| Lost in each quarter | 20% | 10% | 5% |
| Half of the shock is gone after | 3 quarters | [7 quarters] | 14 quarters |

[The path of the economy after one shock is an **impulse response**. It is the main picture of every DSGE model.]

Compare with the predictions of the room. The exact numbers are 3.1, 6.6, and 13.5 quarters. The formula is the logarithm of 0.5 divided by the logarithm of ρ.

The point: look at what is lost, 1 minus ρ, and not at ρ. From 0.8 to 0.9, the loss is cut in half, so the time doubles.

The persistence of the United States comes from yearly data. In this simple model, output and employment follow productivity down and up again. The model does not say that productivity caused the recession of 2009: productivity also falls when machines stand still.

## To solve a model is to find its decision rules

[A **decision rule** says what people do today. It needs only what we know today: the past, and the shocks of today.]

$$\underset{\text{today}}{x_t} \;=\; f\big(\underset{\text{what the past left}}{s_{t-1}},\ \underset{\text{shocks of today}}{\varepsilon_t}\big)$$

[With the rules, we can compute the path of the economy after any shock.]

This is the single most important definition of the deck. The model's equations hold expectations of the future; the decision rule has none: it is a plain formula in things known today. Turning one into the other is what "solving" means.

Example to come in Act II: in a one-equation model, the rule is x_t = φ z_t, with φ = 0.5 for the teaching values.

For a nonlinear model there may be no formula. Then "solving" means finding the whole path of every variable after a shock, by Newton's method (Act II and III).

## Five steps take a model from equations to estimates

| Step | What happens |
|:----------------|:------------------------------------------------------------|
| 1. Write | equations, shocks, and parameters go into a **model file** |
| 2. Calibrate | parameter values come from long-run facts and other studies |
| 3. Solve | find the decision rules |
| 4. Simulate | compute the path after a shock |
| 5. Estimate | let the **data** choose the values |

[To estimate a DSGE model is one command of a program.]

[It is the last of five steps, and each step before it can go wrong.]

These are the five boxes of the mind map. Calibration borrows the numbers from outside the model, and estimation asks the data.

The common mistake is a real one: a program for DSGE models has a command with the name estimate, and it always prints a number. The first slide showed two such numbers. The appendix checked one published program, Snowdrop, and found five gaps in it. A check found each one: a solution by hand, a look at the errors, a graph. This is the habit of the class.

For home, the next slides have the seven steps of the appendix, the two ways to choose the parameters, and the five gaps.

## The appendix has the same way in seven steps

| Step | What happens | Section |
|:-----------------|:---------------------------------------------------------------------|:------------|
| 1. Write | equations, shocks, and parameters go into a **model file** | H.5, H.6 |
| 2. Calibrate | the values come from long-run facts and other studies | H.6 to H.8 |
| 3. Steady state | find the values of the model when no shock hits | H.8 |
| 4. Solve | decision rules (linear model), or the whole path (nonlinear model) | H.4, H.7, H.8 |
| 5. Simulate | compute the path after a shock, and what each term adds | H.6 to H.8 |
| 6. Take to data | the **Kalman filter** gives the likelihood of the data | H.9 to H.11 |
| 7. Estimate | find the values that make the data most likely | H.10 to H.12 |

[Steps 1 to 5 solve and simulate. Steps 6 and 7 take the model to the data.]

The workflow of every DSGE study, and the map of the deck. Students often think "estimating a DSGE model" is a single command. It is the last step of seven, and each earlier step can break it.

Steps 1–5 are the "solve and simulate" half (Acts II and III). Steps 6–7 are the "estimate" half (Acts IV and V).

## Calibration borrows the values, and estimation asks the data

### Calibration
- each value comes from **outside the model**
- the share of capital comes from the national accounts, and the discount factor from interest rates
- the way of the real business cycle school (Ch. 15)

### Estimation
- the data of the model choose the values
- **maximum likelihood:** the values that make the data most likely
- **Bayesian:** outside evidence enters as a **prior**, and the data correct it

[Bayesian estimation joins the two. Many central banks estimate their DSGE models in this way.]

Calibration and estimation are not enemies. A calibrated model is a prior with no uncertainty; maximum likelihood is Bayesian estimation with a flat prior. Bayesian estimation sits in between: it says how sure we are about each parameter before seeing the data.

The appendix uses all three: calibration in Act III (AS/AD, JLMP98, RBC), maximum likelihood in Acts IV and V, Bayesian posterior mode in Act V.

Smets and Wouters (2007) is the reference Bayesian DSGE study; the New York Fed's DSGE model (Del Negro et al., 2013) is estimated the same way.

## Central banks use estimated DSGE models to forecast and to test policies

| Institution | Model | Used for |
|:------------------------------|:---------------------------------|:------------------------------------------|
| Federal Reserve Bank of New York | FRBNY model (Del Negro et al., 2013) | forecasts and policy analysis |
| European Central Bank | New Area-Wide Model (Christoffel, Coenen, and Warne, 2008) | projections for the euro area |
| Bank of England | COMPASS (Burgess et al., 2013) | the center of its forecasts |
| International Monetary Fund | GIMF (Kumhof et al., 2010) | fiscal and monetary policy in many countries |

[These models are larger, but they have the same ingredients.]

All four are documented in public working papers (Sources slide). Sizes differ: the FRBNY model builds on Smets and Wouters (2007) with financial frictions added; the NAWM and GIMF are open-economy models with many sectors.

The Snowdrop paper's statement of need cites DSGE work at the IMF, the ECB, the Federal Reserve Bank of New York and the Japanese Ministry of Finance.

For the public-policy students: when a central bank publishes "the forecast says inflation returns to target in two years because the energy shock fades", that sentence is often read off a DSGE model's shock decomposition.

Note the variety: central banks also use large semi-structural models (the Federal Reserve Board's FRB/US) and purely statistical forecasting models. DSGE models are one tool among several.

## A DSGE model answers "what if" questions that data alone cannot

[Suppose the central bank had followed another rule. What would inflation and output have done?]

### What the models do well
- change the policy rule, and keep the wishes of people
- tell a forecast as a **story of shocks**

### What they leave out
- financial crises, in the models before 2008
- very large events, such as a pandemic
- the differences between households

At the Federal Reserve Bank of New York, the European Central Bank, the Bank of England, and the IMF, such models are part of the work on forecasts and policy. The slide before this one has their names.

Why not just regress inflation on the interest rate? The Lucas (1976) critique: the relationships seen in past data depend on the policy in place. Change the policy and people change their behavior, so the old correlation breaks. A DSGE model separates the policy rule from preferences and technology, which (the hope goes) do not change when policy does. That is what makes counterfactuals meaningful.

The right column is honest about limits, and it is contested how serious they are: we return to it with the Devil's advocate near the end. Christiano, Eichenbaum and Trabandt (2018) describe how post-2008 models added financial frictions and the zero lower bound; Blanchard (2018) argues for using several kinds of models side by side. Heterogeneous-agent New Keynesian (HANK) models are the current frontier for inequality.

Ask the policy students: which question in your field is a "what if" question that past data cannot answer directly?

## Three programs dominate, and Snowdrop joins them with free Python

| Program | Cost | Strength | Limit |
|:------------|:-------------------------------|:-----------------------------------|:-------------------------------|
| **Dynare** | free, but it needs MATLAB or Octave | the standard in research | variables without a trend only |
| **IRIS** | free, but it needs MATLAB | growing variables, forecasts | a paid license for MATLAB |
| **TROLL** | paid | very large models | a paid program |
| **Snowdrop** | free, Python (IMF, 2025) | many kinds of models | young, with few users |

[Snowdrop: Goumilevski and Otterson (2025), *Journal of Open Source Software*. Code: [github.com/gumilevskij/Framework](https://github.com/gumilevskij/Framework)]

The table summarizes the Snowdrop paper's statement of need (Goumilevski and Otterson, 2025). Dynare is the research standard, and it is free, but MATLAB costs money (Octave is a free alternative that runs most Dynare code). IRIS was developed for central-bank forecasting.

"Stationary": a variable whose average and variance do not drift over time. GDP grows, so Dynare users model GDP growth or GDP relative to trend. Snowdrop, like IRIS, can handle growing levels directly.

The "limit" in Snowdrop's row is our assessment, not the paper's: a new package has fewer users finding its bugs. That is why this deck keeps checking results.

## Snowdrop is a free Python package from the IMF

### The package
- the paper: Goumilevski and Otterson (2025), *Journal of Open Source Software* 10(112), 8197
- the code: [github.com/gumilevskij/Framework](https://github.com/gumilevskij/Framework)
- free, with the GNU General Public License
- a User Guide of 56 pages

### What the journal checks
- the paper is only a **short summary**
- the reviewers test the **software**: does it install, is it explained, are there tests?
- the details are in the package

Both authors work at the International Monetary Fund. The doi is 10.21105/joss.08197.

The Journal of Open Source Software (JOSS) is unusual: its papers are two or three pages long, and the reviewers install and test the software. So "reading the paper" is only the start; the real documentation is the User Guide that ships with the code (supplements/docs/UserGuide.pdf) and the code itself.

We install a fixed version: the GitHub commit of 3 October 2026, which corrected the standard errors of estimated parameters (Act I setup slides).

## Why the authors wrote it: Python had no such program

- DSGE models are a **basic tool** of central banks for policy and forecasts
- Python had many scientific libraries, but no **complete** program for DSGE models
- the other programs cost money, or they run on MATLAB, which costs money (Dynare also runs on the free Octave)
- Snowdrop is **free**, and it handles many kinds of models. On models with several hundred equations it is **about as fast as Dynare and IRIS, with less memory**

[These are the reasons of the authors. The speed is their test. We did not repeat it.]

This is the statement of need of the paper, in our words. The benchmark claim is the authors'; we have not re-run it.

"A wide range of models": New Keynesian, real business cycle, gap models, overlapping-generations models, and non-stationary ones.

## One model file, many ways to solve and to estimate

| Part | In Snowdrop | In this appendix |
|:----------------------|:---------------------------------------------------------------------|:-----------------|
| Model files | plain text (**YAML**); also Python, Dynare, IRIS, and Sirius XML | H.5 to H.8, H.11 |
| Nonlinear models | the whole path at once, with the **method of Newton** | H.4, H.7, H.8 |
| Linear models | decision rules, with four methods | H.8, H.11 |
| Moving parameters | a parameter can change over time | H.5 |
| Estimation | maximum likelihood, and **Bayesian** with priors | H.11, H.12 |
| Whole posterior | MCMC: the sampler emcee, and Metropolis–Hastings | H.13 |
| Filters | Kalman, particle, Hodrick–Prescott, and others | H.9 to H.11 |
| Output | charts, contributions of each term, files for Excel and SQLite | everywhere |

[Snowdrop can do much more than this appendix shows.]

Do not read the table aloud. Point at the right column: this deck touches almost every row.

Two families of solution method, which Act II explains from scratch:
- Nonlinear models are solved along the whole path after a shock, by Newton's method. ABLR stacks all periods into one large system; LBJ (after Juillard, Laxton, McAdam and Pioro, 1998) solves the same system period by period, forward and then backward.
- Linear models are solved once, for decision rules. Generalized Schur ("Klein", Klein 2000) is the method of IRIS; Dynare uses a close relative.

It runs on Windows, macOS and Linux, on CPUs and, through the CuPy library, on GPUs.

## The paper has three examples, and this appendix runs two

**A monetary policy model**

Four equations. In Figure 1 of the paper, output jumps by 2%. In period 4, the central bank raises its rate by 3 points more than its rule says.

*Act III repeats the figure.*

**Ireland (2004)**

A model of the United States with four kinds of shocks, and data from 1948 to 2002.

*Act V estimates it, without and with priors.*

**A model of an epidemic**

Eichenbaum, Rebelo, and Trabandt (2020): 64 equations, far from linear.

*Too large for this appendix. Its files are in Section H.13.*

The paper runs a model in three steps: write or edit a YAML model file, open the test script tests/test_toy_models.py and set fname to the file's name, then run the script. In a notebook, two functions do the same: importModel reads the file, run solves and simulates.

Homotopy: to solve a very nonlinear model, start from a version that is easy to solve and move the parameters step by step toward the real values, using each solution as the starting guess for the next. The paper's Figs. 2 and 3 forecast infections, deaths and the economy for 2020–2022 this way.

The epidemic model is published as Eichenbaum, Rebelo and Trabandt (2021) in the Review of Financial Studies; the paper cites its 2020 working-paper version.

## Research software needs checks: five gaps in one program

- the list of equations in the paper has a **wrong layout**, and other names than the file
- one method, ABLR, **leaves out** a planned change, without a warning
- the search for the steady state **stops 0.3% too high** for capital
- the file of the model of Ireland (2004) gives three shocks a **wrong name**
- two of the three **inverse gamma** priors have the wrong mean

[No gap is serious. A check found each one: a solution by hand, a look at the errors, or a graph.]

The program is Snowdrop, a free Python package from the IMF. In class, the common mistake on the slide with the five steps has the same message: an estimate is the last step, and each step before it can go wrong.

Preview of the appendix's running theme. Each gap gets its own slide later, at the moment it matters: the listing in Act III (JLMP98), ABLR in Act III, the steady state in Act III (RBC), the labels and the priors in Act V.

The point is not that Snowdrop is bad. All research software has such gaps, and a short paper cannot document everything. The point is the habit: compare with a case you can solve by hand, look at the residuals of the equations, try more than one starting point, plot what you feed in.

## Snowdrop installs in Colab in 20 seconds

- Snowdrop asks for old versions of NumPy and SciPy that **do not exist** for the Python of Colab
- `--no-deps` installs only the packages that we name, and they run with the new versions
- `particles` and `ruamel.yaml` are small libraries that Snowdrop needs, and that Colab does not have

`%pip install` is a notebook command that installs packages into the computer running the appendix. -q keeps it quiet. A GitHub address ending in .tar.gz is a compressed copy of the code at one commit: pinning the commit means the appendix keeps working when the package changes.

pip then prints "you may need to restart the kernel". You do not: the install changes nothing Colab has already loaded.

The 20 seconds were measured in Colab. The appendix's Colab "Run all" passed with this recipe.

## Work in one folder, because Snowdrop writes many files

[Snowdrop writes files next to each model that it reads. So we copy the examples into our own folder.]

Three quirks, three lines:
1. Snowdrop first tries CuPy, a GPU library; Colab has CuPy installed, which breaks a CPU runtime. Setting sys.modules["cupy"] = None tells Python that CuPy is not available.
2. Importing Snowdrop (and, later, its estimation module) changes Python's working folder. os.chdir(WORK) moves back. If you later see FileNotFoundError for a file you just wrote, this is why.
3. importModel writes a cache (.bin and .yaml.txt files) next to each model file. Copying the examples into WORK keeps the package's own folder clean.

SUPP is the package's supplements folder, found from snowdrop.src.__file__. It holds the example models (TOY: Ireland2004, JLMP98, MVF_US, RBC, RBC1) and data.

## Four small helpers make Snowdrop quiet

| Helper | What it does | Built on |
|:---------------------------------------|:-------------------------------------------------------|:--------------------|
| `load_model(file)` | reads a model file. With `verbose=True` it prints the report | `driver.importModel` |
| `simulate(model)` | solves, simulates, and gives a table with a row for each period | `driver.run` |
| `set_values(model, "parameters",)` | changes parameters or first values, and not the file | `model.calibration` |
| `estimate(model, ...)` | estimates, and gives a table of the results | `driver.estimate` |

[The code on the next slides uses these four names. The rest is plain Snowdrop.]

Snowdrop prints a lot: reports, progress, colored tables. The helpers capture the printout (contextlib.redirect_stdout) and keep what matters.

Two of them fix real quirks:
- set_values: Snowdrop's calibration arrays are read-only, so the helper changes a copy and puts it back.
- estimate: Snowdrop keeps a list of shock names between estimation runs (est_shocks_names); a second run in the same session would list the std_ parameters twice. The helper clears it first. It also reads the standard errors, which Snowdrop only prints, into a pandas table.

The appendix also has helpers that restyle Snowdrop's charts in the book's colors; they do not matter for the economics, and the deck skips them.

## Act I in one table: the words to know

| Word | Meaning |
|:----------------------|:------------------------------------------------------------------------------|
| DSGE | dynamic, stochastic, general equilibrium: choices, shocks, and all markets clear |
| Steady state | the values of the model when no shock hits |
| Decision rule | what people do today, as a formula of the past and the shocks of today |
| Calibration | the values of the parameters come from outside the model |
| Estimation | the data choose the values: maximum likelihood, or Bayesian with priors |
| Model file | a text file with the names, the equations, the values, and the options of a model |
| Snowdrop | a free Python package (IMF, 2025): `importModel`, `run`, `estimate` |
| Check it | compare with a solution by hand, the errors, a second start, the published numbers |

A summary to photograph. Quick round before Act II: ask a student to define "decision rule" in one sentence, and another to name one ingredient of a DSGE model and the chapter where it appeared.

# Solving with expectations

[Act II]

## Inflation today depends on the inflation people expect tomorrow

$$x_t = a\,\mathbb{E}_t[x_{t+1}] + b\,z_t \qquad\qquad z_t = \rho\, z_{t-1} + \varepsilon_t$$

- $x_t$: inflation. $\mathbb{E}_t[x_{t+1}]$: the inflation that people **expect** for the next quarter
- $z_t$: a **shock to costs**. A part $\rho$ of it is left after each quarter
- $a$: the weight of the next quarter, close to 1. $b$: the effect of costs on prices

[The problem: inflation tomorrow depends on the day after, and so on, without an end.]

This is the New Keynesian Phillips curve of Ireland's model (Act V), stripped to its core: equations (H.1) and (H.2) of the appendix.

Why expectations? Firms that cannot change prices every period set today's price with an eye on the costs they expect while the price is stuck. If they expect high inflation tomorrow, they raise prices today.

Contrast with Chapter 12–13's Phillips curve, π_t = π_{t−1} + ν Ỹ_t: there, last year's inflation enters (adaptive expectations). Here, next year's expected inflation enters. That one change makes the model forward-looking, and solving it needs new tools.

## Expectations form a chain: firms look at all future costs

[Write the equation for the next quarter, with what people expect today:]
$$\mathbb{E}_t[x_{t+1}] = a\,\mathbb{E}_t[x_{t+2}] + b\,\mathbb{E}_t[z_{t+1}]$$

[Put it into the equation of today. Do it again and again:]
$$x_t = b\,z_t + a\,b\,\mathbb{E}_t[z_{t+1}] + a^2 b\,\mathbb{E}_t[z_{t+2}] + \dots$$

[Inflation today is a **sum**: the costs of today, and the costs that firms expect for all later quarters.]

The chain is not in the appendix, which goes straight to guess and verify. It shows WHY the answer has its form: inflation today is a sum of all the costs that price setters expect, and later costs count less, because a is below 1.

Do not give the formula of the sum yet. The question that follows lets students see its size, and the five steps after it give the formula. For your own use: the expected shock j quarters ahead is ρ^j times the shock of today, so the sum is b(1 + aρ + (aρ)² + …) = b/(1 − aρ), if aρ < 1 (Appendix C, present value). A shock that people expect to last forever (ρ = 1) with a = 1 would make inflation infinite.

## Costs that stay high

[Notebook question 2 · 3.5 minutes]

[Today, costs rise by 1, and a part rho of it is left after each quarter. Firms look at all future costs when they set prices, so inflation today is a sum. With rho = 0.8, it jumps by 0.5.]

1. **Predict.** With rho = 0.9, by how much does inflation jump today: 0.55, 0.75, or 1?
2. **Test.** Run the cell. Then write **0.9** for rho, and run it again.
3. **Explain.** The costs of today are the same in both cases. Why do firms raise their prices more?

[**Finished early?** Write **0** for rho. Which part of the sum is left?]

Each bar is one term of the sum on the last slide. The first bar has the costs of today, and the others have the expected costs of later quarters. The title of the graph gives the sum.

The next slides give the answer. Collect predictions first.

## What people expect about tomorrow moves prices today

| Persistence of the shock, $\rho$ | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 0.95 |
|:---------------------------------------|:-----:|:-----:|:-----:|:-----:|:-----:|:-----:|
| Jump of inflation today | 0.25 | 0.30 | 0.38 | 0.50 | [0.74] | 0.97 |

[The costs of today are the same in every column. The only difference is how long firms expect them to last.]

Compare with the predictions of the room: 0.74, so "0.75" was the best answer. With ρ = 0, only the first bar is left: 0.14 times the shock of today.

This is why central banks watch what people expect, and why they ask if an energy shock is short or long: the same shock moves prices very differently.

The numbers are 0.14/(1 − 0.9ρ). The formula comes on the next slide.

## The decision rule, in five steps

| Step | Reason |
|:----------------------------------------------------|:------------------------------------------------|
| $x_t = \phi\, z_t$ | a guess: only the shock moves inflation |
| $\mathbb{E}_t[x_{t+1}] = \phi\,\rho\, z_t$ | a part $\rho$ of the shock is left |
| $\phi\, z_t = a\,\phi\,\rho\, z_t + b\, z_t$ | put both into $x_t = a\,\mathbb{E}_t[x_{t+1}] + b\,z_t$ |
| $\phi = b/(1-a\rho)$ | cancel $z_t$ and solve for $\phi$ |
| $\phi = 0.14/(1 - 0.9 \times 0.8) = 0.5$ | the numbers of the appendix |

[The rule $x_t = 0.5\,z_t$ has no expectation left. We need only the shock of today.]

This way is called guess and verify. Write the guess on the board, and let students do the second line.

Guess and verify is the workhorse for linear rational-expectations models: guess the form of the solution, plug it in, and solve for the unknown coefficients. "For every z_t" means the coefficients on z_t must match on both sides.

The sum of all expected costs gives the same answer. Snowdrop's linear solvers do a matrix version of this for many variables at once.

Interpretation of φ: a shock that lasts longer (larger ρ) moves inflation more, because price setters expect it to raise their costs for longer. The live chart that follows lets you check it.

## The rule in Python: inflation moves by half of the shock

[Inflation is 0.5, 0.4, 0.32: always half of the shock. Nothing else moves it.]

φ = 0.14/(1 − 0.9 × 0.8) = 0.14/0.28 = 0.5.

The check: once the shock has hit, there are no more surprises, so E_t[x_{t+1}] = x_{t+1} and the equation can be tested with the simulated path itself. The largest error is 5.6e−17, which is zero up to the computer's rounding (about 1e−16 for numbers near 1). This is the first "check it" of the deck.

Half the shock, and the same rate of decay. No build-up: inflation has no memory of its own here, because the model has no lagged inflation. Ireland's model adds a backward-looking term (α_π), and the paper's model (Act III) mixes past and expected inflation; then inflation does have momentum.

0.5 × 0.8 = 0.4, 0.4 × 0.8 = 0.32.

## Inflation follows the shock, and a longer shock moves it more

[Small model from equations (H.1) to (H.3) of [Appendix H](https://quarcs-lab.github.io/macro102-site/notebooks/appH-dsge-modeling-with-python.html) ($a = 0.9$, $b = 0.14$, a shock to costs of 1 in period 1).]

How to read it: periods on the horizontal axis; dashed gray is the cost shock z, blue is inflation x = φ z. The slider sets the persistence ρ; the title reports φ.

Do live:
1. Start at ρ = 0.8: φ = 0.50.
2. Move to 0.95: φ = 0.97, almost one for one, and the shock fades slowly.
3. Move to 0.5: φ = 0.25, and both lines die out within a few periods.

Point at the denominator 1 − aρ: as aρ approaches 1, φ grows without bound. That is the sum of all expected future costs.

How to read it: periods on the horizontal axis. Dashed gray: the cost shock, 1 in period 1, then 0.8, 0.64, … Blue dots: inflation from the decision rule.

Point at period 1: the shock is 1, inflation 0.5. Then both fade at the same rate 0.8, and inflation is always half the shock.

Click the chart to zoom.

## What if inflation starts a little above the rule?

[After the shock there are no more surprises. Then every path has to satisfy]
$$x_t = a\,x_{t+1} + b\,z_t$$

[The rule, $\phi z_t$, satisfies the same equation. Subtract it, and call the difference the **gap** $d_t$:]
$$d_t = a\,d_{t+1}$$

[A path with a gap fits the equation too. So the equation alone does not tell us where inflation starts.]

This is equation (H.4) of the appendix. The gap is d_t = x_t − φ z_t. The rule solves the same equation, so subtracting it takes the shock away.

Read the second line aloud: the gap of today is a times the gap of the next quarter. Do not say yet if the gap grows or shrinks. This is the question that follows.

The key idea: the equation says how inflation today and tomorrow must fit together, and many paths do. We need one more reason to choose one of them.

## Five paths of inflation

[Notebook question 3 · 3.5 minutes]

[Inflation can start on the rule, or a little above or below it. Then the model fixes the gap: the gap of today is a times the gap of the next quarter.]

1. **Predict.** With a = 1.1, how many of the five paths stay close to the rule: none, one, or all?
2. **Test.** Run the cell with a = 0.9. Then write **1.1** for a, and run it again.
3. **Explain.** All five paths fit the equation. In which case does the model tell you what inflation will be?

[**Finished early?** Write **1**. What do the paths do now?]

Let students first say what happens with a = 0.9. If a times the gap of the next quarter is the gap of today, then the gap of the next quarter is the gap of today divided by a. The letter a is the weight of the inflation that people expect for the next quarter.

The next slides give the answer. Collect predictions first.

## With a above 1, all five paths stay, and the model cannot choose

- $a = 0.9$: each quarter, the gap grows by the factor $1/a =$ [1.11]. **One** path stays.
- $a = 1.1$: the factor is [0.91]. All gaps vanish, so **all** paths stay close to the rule.
- The model is then **indeterminate**. Beliefs alone can move inflation.

[In New Keynesian models, where prices change slowly, a central bank prevents this when it raises its rate by more than one point for each point of inflation (Ch. 13).]

Compare with the predictions of the room: all five. With a = 0.9, the gap is 21 times as large after 29 quarters. With a = 1, each gap stays as it is, so again all paths stay.

The rule of the central bank on the slide is the Taylor principle.

The gaps shrink, and every path is a valid equilibrium. Blanchard–Kahn fails with fewer unstable roots than jump variables.

Why it matters for policy: in the 1970s, some economists argue, the Fed raised rates less than one for one with inflation, which in New Keynesian models allows self-fulfilling inflation (Clarida, Galí and Gertler, 2000, is the classic study; the interpretation is debated). The Taylor principle restores determinacy.

In the full Ireland model of Act V, determinacy depends on the policy rule's coefficients; Snowdrop checks the root count each time it solves the model.

## When a is below 1, one path stays; when it is above 1, all of them do

[Small model from equations (H.1) to (H.4) of [Appendix H](https://quarcs-lab.github.io/macro102-site/notebooks/appH-dsge-modeling-with-python.html) ($b = 0.14$, $\rho = 0.8$; starting gaps of ±0.05 and ±0.1).]

How to read it: the same chart as before, live. The slider sets a; the title reports the root 1/a and what it means.

Do live:
1. Start at a = 0.90: the gray paths explode.
2. Move to 0.80: they explode faster (1/a = 1.25).
3. Move to 0.95: slower (1.05), but still away from the rule.
4. Move to 1.05 and 1.10: now every gray path converges back toward the blue one.

How to read it: thick blue is the decision rule (gap 0). The four gray paths start 0.05 and 0.1 above and below it. All five satisfy the model's equation in every period.

Point: the gray paths fan out, slowly at first, then fast; they leave the chart (cut at −1.5 and 2.0) before period 30.

## Inflation jumps to the one path that stays

$$d_{t+1} = \frac{1}{a}\,d_t \qquad\qquad (a = 0.9:\ \text{the gap grows by 11\% each quarter})$$

- inflation is a **jump variable**: nothing from the past holds it, so it can jump in quarter 1
- it jumps to the **one** value that starts the path without a gap: $x_1 = \phi z_1 =$ [0.5]
- any other start fits the equation too, but then inflation explodes

[Two ideas give one solution: people use the model to forecast, and inflation does not explode.]

The gap grows, to about 21 × 0.05 ≈ 1.06 by period 30 (1.111^29 ≈ 21.2).

Jump variables vs predetermined variables: capital is predetermined (this period's stock was decided last period), so it cannot jump; prices, inflation, consumption and asset prices can jump when news arrives. The distinction matters for the Blanchard–Kahn count on the next slide.

This is equation (H.4) of the appendix. The algebra: the rule satisfies φ z_{t+1} = (φ z_t − b z_t)/a (it solves the same equation), so subtracting gives d_{t+1} = d_t / a.

The key idea: the equation alone does not pin down inflation. It says how inflation today and tomorrow must relate, and many paths satisfy it. We pick the one that does not explode, because an explosive inflation path is not an equilibrium anyone would expect (prices would have to rise or fall without limit for no reason).

## Count the paths that explode, and the variables that can jump

| Factors above 1, compared with variables that can jump | Paths that stay | Name |
|:------------------------------------------------|:----------------------:|:---------------------:|
| **equal** | exactly one | [determinate] |
| **fewer** | very many | indeterminate |
| **more** | none | no stable solution |

- Prices and inflation can **jump** when news arrives. The stock of capital cannot.
- Our model with $a = 0.9$: one factor above 1, and one variable that can jump.

[This is the condition of Blanchard and Kahn (1980).]

A factor above 1 is called an unstable root.

Blanchard and Kahn (1980) is the classic statement for linear models. Intuition: each unstable root is a direction in which deviations explode, and each jump variable is one free choice in period 1. Each free choice can kill one explosive direction. Equal numbers: every explosive direction is killed, uniquely. Fewer explosive directions than free choices: some choices are left free, so many paths are fine. More: some explosive direction cannot be killed.

Snowdrop counts both for every model it solves; the last slides of this act show the count for the paper's model.

## Rational expectations do not mean that people know the future

[Rational expectations means that everyone knows what will happen.]

[People know the model and how likely each shock is, but not the shocks. Their forecasts are right **on average**. Each new shock is a surprise.]

A frequent confusion. In the one-equation model, before period 1 nobody expects the cost shock; when it hits, people revise their forecasts at once to φρ z_t, the model's own forecast. Forecast errors are unpredictable, not zero.

Act III shows a concrete trap: Snowdrop's stochastic simulations, by default, let households know all future shocks at once, which is perfect foresight, not rational expectations. The option anticipate=False fixes it.

## The method of Newton finds the whole path at once

1. **Guess** a path for all quarters, for example: nothing happens.
2. **Look at the errors.** How far is each equation from being true?
3. **Correct** the path, along a straight line, and start again. Stop when the errors are gone.

[We need it when the equations are curved, and there is no formula for the rule. In a linear model, one step is enough.]

In symbols: the errors are the residuals r(x), J is the matrix of their derivatives (the Jacobian), and the correction is x ← x − J⁻¹ r(x). The slide after this one has them, for home.

This is how a program finds the path of a nonlinear model. The first step solves the straight version of the model, and each later step is closer to the true one. In Act III, the second model needs five steps.

## The method of Newton in symbols

[1. Guess a path $x$. For example, nothing happens: $x = 0$.]

[2. Compute the **errors** $r(x)$ of all equations, in all quarters. They are also called residuals.]

[3. Correct the guess with $J$, the table of the slopes of the errors (the **Jacobian**). Repeat until the errors are gone.]
$$x \;\leftarrow\; x - J^{-1}\, r(x)$$

[With one unknown, this means: follow the tangent line down to zero. With 80 quarters, it does the same for all of them at once.]

Appendix C's root finders search for x with f(x) = 0. Newton's method uses the slope: from a guess x, the tangent line f(x) + f'(x)(y − x) hits zero at y = x − f(x)/f'(x). In many dimensions, f'(x) becomes the Jacobian matrix J, and dividing becomes solving a linear system.

For a linear model the tangent IS the function, so one step lands exactly on the solution. A nonlinear model needs a few steps, each one closer (Act III shows five steps on the paper's model, live).

## In the linear model, one step solves 80 quarters

[Write the equation of each quarter below the other. The last row says: at the end, inflation is back to normal.]

$$\begin{pmatrix} 1 & -a & 0 & 0 \\ 0 & 1 & -a & 0 \\ 0 & 0 & 1 & -a \\ 0 & 0 & 0 & 1 \end{pmatrix}
\begin{pmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \end{pmatrix} = b \begin{pmatrix} z_1 \\ z_2 \\ z_3 \\ z_4 \end{pmatrix}
\qquad (T = 4)$$

[This is the second way to solve a model: find the whole path at once. Snowdrop does this for nonlinear models. With 80 quarters, one step is enough here.]

Each row is one period's equation, x_t − a x_{t+1} = b z_t. The last row uses the terminal condition x_5 = 0.

Why "perfect foresight": once the shock has hit, the whole future path of z is known (it just fades), so expectations equal the actual future. There is no randomness left to average over.

The terminal condition is an approximation: the economy is assumed back at its steady state at T + 1. With a long horizon the error is negligible (the next slide has the numbers).

## The same in Python: after one step, the errors are gone

[Two methods, one answer: this path is the one of the decision rule.]

np.eye(T) is the identity matrix and np.eye(T, k=1) has ones just above the diagonal, so J @ x gives x_t − a x_{t+1} for every t: exactly the matrix of the previous slide, 80 × 80.

Newton's first step already solves it (residual 2.8e−17, rounding error), and the second step changes nothing. The largest distance to the decision rule in the periods 1 to 30 is 4.1e−11 (the appendix prints it).

The gap of 4.1e−11 is the terminal condition's doing: the true value of x_81 is 0.5 × 0.8^80 ≈ 9e−9, not 0. Eighty periods back, that error has shrunk to almost nothing.

## Two methods of Newton in Snowdrop: ABLR and LBJ

**ABLR: one large system**

It puts the equations of all periods into one large table, as on the last slides. Then it corrects all periods together.

**LBJ: period by period**

It solves the same system one period after the other, forward and then backward (Juillard, Laxton, McAdam, and Pioro, 1998). This costs less when there are many periods.

**The answer must be the same**

Both solve the same equations. In the model of the paper they agree up to $10^{-17}$, until a planned change enters (Act III).

Both are Newton methods for perfect-foresight paths. They differ in how they solve the linear system J Δx = −r at each Newton step: ABLR builds the whole sparse Jacobian; LBJ exploits its block structure (each period's equations involve only the previous, current and next period), which is much faster for long horizons and many equations.

Teaser for Act III: on the paper's Fig. 1 experiment the two methods disagree, and only a residual check reveals which one is wrong.

## YAML: four rules explain almost every model file

- `key: value`, one pair on each line
- **spaces** at the start of a line show what belongs together (never tabs)
- a list is in brackets, `[x, z]`, or has one item on each line after `- `
- `#` starts a comment

YAML ("YAML Ain't Markup Language") is a plain-text format for structured data, widely used for configuration files. Python reads it into dictionaries and lists, as the output shows: symbols is a dictionary whose values are lists.

The most common error: a tab instead of spaces, or one space too many. YAML reads the structure from the indentation.

## A model file looks like the model on paper

[Four variables, and four equations: inflation `PDOT`, the real rate `RR`, the rate of the central bank `RS`, and the output gap `Y`.]

In the file, the equation of inflation stands on one line. The slide breaks it in two, so that it fits.

The file is JLMP98.yaml from Snowdrop's examples (supplements/models/TOY). JLMP98 refers to Juillard, Laxton, McAdam and Pioro (1998), the paper behind the LBJ method. Act III reads these equations as economics.

symbols has four lists: variables (endogenous: the model determines them), exogenous (paths set from outside), shocks (random disturbances) and parameters.

The ^ means "to the power of", as in g^2.

## The other half of the file: numbers, names, and the experiment

[**The experiment:** 14 periods. In period 1, the first shock in the list, `ey`, is 0.02: output jumps by 2 percent.]

[Change the numbers here, and you have another experiment. The equations stay the same.]

Shortened from the file (it has more labels and a few commented-out lines, such as a time-varying p_pdot1: [0.4,0.5,0.6,0.7]).

- calibration: parameter values, and starting values of the variables (all zero: the model is written in deviations from the steady state). std is a helper value used in options.
- labels: readable names for charts, also for leads and lags such as PDOT(-1).
- options: T is the number of periods; periods: [1] and shock_values: [std] mean "in period 1 the shocks take these values", in the order of the shock list: the first shock, ey, equals 0.02. Shocks not given are zero.

So a model file has six blocks: name, symbols, equations, calibration, labels, options. Models that are estimated have four more (measurement_variables, measurement_shocks, measurement_equations, estimated_parameters); Act V reads them in Ireland's file.

## Time stands in brackets: x(−1) is the past, x(+1) is expected

- `PDOT(-1)` is the inflation of the last period, a **lag**. `PDOT(+1)` is the inflation that people expect for the next period, a **lead**
- a **shock** hits in the periods of `periods`, with the size in `shock_values`
- an **exogenous variable** is a path that we choose, such as a planned change of the interest rate
- a parameter can **change over time**: `p_pdot1: [0.4, 0.5, 0.6]` means 0.4 in period 1, 0.5 in period 2, and 0.6 from period 3

[An equation with a lead looks forward. This is what makes a model difficult to solve.]

Leads are the "E_t[x_{t+1}]" of the equations on paper: Snowdrop treats PDOT(+1) as the rational expectation of next period's inflation (under perfect foresight, the actual value).

Exogenous variables vs shocks: a shock is a one-off random disturbance in the equations; an exogenous variable is a whole path that we choose, like a planned policy change. In the paper's Fig. 1, the policy-rate revision is an exogenous path: 0.03 in period 4, zero after.

Time-varying parameters are one of Snowdrop's features that Dynare lacks in this simple form.

## The program reads the file and shows the error of each equation

[The number before each equation is its error at the first values. With 0.000 in every line, the model starts at rest.]

importModel parses the file, checks its syntax, and writes Python functions for the equations and their derivatives (that is the cache it saves next to the file). "Non-Linear Model" because of the g^2/(g − Y) term.

The residual column is a free check. If a residual is not 0.000, your starting values are not a steady state, and a simulation will drift even with no shock (Act III shows this with the RBC model).

## The model in Python holds everything that the file says

[`symbols`, `calibration`, and `options` are Python dictionaries. So we change an experiment in Python, and the file stays as it is.]

The appendix also prints the parameters as a dictionary (zip of names and values). Notice that shock_values is now [0.02]: Snowdrop replaced std by its value from the calibration block.

Act III changes options (periods, shock_values) and calibration (with set_values) to run experiments without touching the file.

## Snowdrop counts: one root above 1, and one variable that can jump

[A root is the factor of a gap from one period to the next. One root is above 1 (1.42), and one variable can jump (inflation). So exactly one path stays.]

findEigenValues linearizes the model around its steady state and computes the roots of its dynamics: the same count we did by hand with 1/a = 1.11. Here the roots are 0, 0.015, 0.015, 0.995 and 1.42. Only 1.42 exceeds 1 in absolute value.

The one forward-looking variable is inflation, which appears with a lead in two equations. One unstable root, one jump variable: determinate.

The root 0.995 is close to 1: some deviations die out very slowly in this model.

## Act II in one table: solving with expectations

| Idea | Formula | In Snowdrop or Python |
|:-------------------------|:-------------------------------------------------|:----------------------------------------|
| Model with expectations | $x_t = a\,\mathbb{E}_t x_{t+1} + b z_t$, $\ z_t = \rho z_{t-1} + \varepsilon_t$ | `PDOT(+1)` in a model file |
| Decision rule | $x_t = \phi z_t$, $\ \phi = b/(1 - a\rho)$ | `phi = b / (1 - a * rho)` |
| Gap from the rule | $d_{t+1} = d_t / a$: explodes if $1/a > 1$ | the count of the roots |
| Blanchard and Kahn | roots above 1 = variables that can jump: one path | `driver.findEigenValues` |
| The whole path at once | all $T$ periods, and at the end $x_{T+1} = 0$ | `options: T` |
| Method of Newton | $x \leftarrow x - J^{-1} r(x)$ | `np.linalg.solve(J, r)`; ABLR, LBJ |
| Model file | names, equations, values, labels, options | `load_model` |
| Time | `x(-1)` the past, `x(+1)` expected | |

A summary to photograph. Quick check before Act III: "a = 1.1 — unique solution or not?" (No: no unstable root, one jump variable, indeterminate.) "What does a residual of 0.000 in importModel's report tell you?" (The starting values satisfy that equation: you start from a steady state.)

# Simulating three models

[Act III]

## Start with a model that you know: AS/AD of Chapter 13

$$\widetilde{Y}\!_t = \bar{a}_t - \bar{b}\bar{m}\,(\pi_t - \bar{\pi}) \qquad \text{(AD: spending and the policy rule)}$$
$$\pi_t = \pi_{t-1} + \bar{\nu}\,\widetilde{Y}\!_t + \bar{o}_t \qquad \text{(AS: the Phillips curve)}$$

- $\widetilde{Y}\!_t$: the output gap. $\pi_t$: inflation, with the target $\bar{\pi} = 2$ percent
- $\bar{m} = 0.5$: how strongly the central bank reacts to inflation. $\bar{b} = 2$: how strongly spending reacts to the interest rate. $\bar{\nu} = 1$: how strongly inflation reacts to output
- $\bar{a}_t$: a shock to spending. $\bar{o}_t$: a shock to inflation, such as a higher price of oil

[We know the answers from Chapter 13. So we can test the program.]

Equations (H.5) and (H.6) of the appendix, which are Chapter 13's AD curve (the IS curve with the central bank's rule R_t − r̄ = m̄(π_t − π̄) substituted in) and AS curve (the Phillips curve with adaptive expectations).

Why start here: students know the answers from Chapter 13, so they can focus on the tool. If Snowdrop reproduces Chapter 13 exactly, we trust the workflow before moving to models we cannot solve by hand.

## The whole model fits in one short file

[Never call a variable `pi`: for the program, `pi` is the number 3.14159. So inflation is `infl`.]

The appendix writes this file from a cell with the %%writefile asad.yaml command, which saves the rest of the cell as a file. The deck leaves out the labels block (readable chart names).

Read it block by block with the room: two variables, two shocks, four parameters; two equations; the baseline values; and the experiment in options. shock_values: [[0.0, 2.0]] lists one row per shock period, one value per shock in the order [a, o]: a = 0, o = 2.

The pi trap is real: Snowdrop parses equations with SymPy, where pi is the number π. A variable named pi would silently become 3.14159.

## A tougher central bank

[Notebook question 4 · 3 minutes]

[An oil shock adds 2 points to inflation in Islandia, the country of the book. With m = 0.5, it loses 2 percent of the output of one year in all.]

1. **Predict.** The central bank now reacts twice as strongly: m = 1. Is the loss of all years smaller, equal, or larger?
2. **Test.** Move the slider **m** from 0.5 to 1. Read the text above the graph.
3. **Explain.** Compare the first year with all years. What does the tougher bank change?

[**Finished early?** Move **nu** from 1 to 0.5: inflation reacts less to output. What happens to the loss?]

The letter m is the response of the real interest rate to one point of inflation above the target. Leave the other sliders. This is Event 1 of Chapter 13, so students have seen the case with m = 0.5.

The next slides give the answer. Collect predictions first.

## The loss is the same, but it comes sooner

| Response of the central bank, $\bar{m}$ | 0.5 | 1 | 2 |
|:--------------------------------------------|:--------:|:--------:|:--------:|
| Output gap in year 1 | −1% | [−1.33%] | −1.6% |
| Part of the inflation gap left after a year | 1/2 | [1/3] | 1/5 |
| Loss of all years together | 2% | [2%] | 2% |

[A tougher central bank ends inflation sooner. The bill is the same, and it comes in the first years.]

Compare with the predictions of the room. Many say larger, because the first recession is deeper. But it is also shorter.

Why equal: in the AS curve with ν = 1, each point of inflation needs 1 percent of lost output. The shock adds 2 points, so the loss is 2 percent, now or later. The part of the gap that is left after a year is λ = 1/(1 + b m ν).

The extra line of the question: with ν = 0.5, the loss is 4 percent, because each point of inflation costs twice as much output.

## Snowdrop solves the model: one row for each year

- year 0 is the start: no output gap, and inflation of 2 percent
- year 1: the shock of 2 points hits. Inflation is 3 percent, and output is 1 percent below normal
- then both gaps are cut in half each year

[The shock is 2 points, but inflation rises by only 1. The recession takes away the other half.]

importModel's report (verbose=True) says "Linear Model" this time and lists both equations with residual 0.000 at the starting values (the steady state: gap 0, inflation 2).

Output falls 1 percent in period 1, inflation rises to 3 (not 4): the central bank's reaction absorbs half the shock. Then each period both gaps halve.

## Snowdrop gives exactly the numbers of Chapter 13

[Chart: Snowdrop, equations (H.5) and (H.6), a shock to inflation of 2 points in period 1; Appendix H, Section H.6.]

The largest difference between the path of Snowdrop and the formula of Chapter 13 is zero. This is the strongest check that there is: a case with a known answer.

plot(...) draws every variable of a simulation in its own panel. In the appendix we ask it to return the figure (show=False, save=False) and restyle it in the book's colors.

Point at the shape: a jump in period 1 and a smooth return, exactly Chapter 13's Event 1 chart.

## The formula of Chapter 13 gives the same path

[In each year, AD and AS are two equations with two unknowns. The solution is]
$$\widetilde{Y}\!_t = \frac{\bar{a}_t - \bar{b}\bar{m}\,(\pi_{t-1} + \bar{o}_t - \bar{\pi})}{1 + \bar{b}\bar{m}\bar{\nu}}$$

- year 1: $\widetilde{Y}\!_1 = -\,2 \times 0.5 \times (2 + 2 - 2) / (1 + 1) =$ [−1 percent]
- each year, the part $\lambda = 1/(1 + \bar{b}\bar{m}\bar{\nu}) =$ [1/2] of the gap is left

[The largest difference between Snowdrop and this formula, over 20 years, is exactly 0.]

The formula: given last period's inflation, the AD and AS equations are two linear equations in this period's Ỹ and π; solving them gives the line above. The appendix codes it as ch13_path(...) and subtracts it from Snowdrop's table.

Zero difference, not just a small one: both compute the same arithmetic. This is the strongest possible check, and it is why we started with a model we already know.

With b̄ = 2, m̄ = 0.5, ν̄ = 1: λ = 1/(1 + 1) = 1/2. Output in period 1: −b̄ m̄ λ ō = −2 × 0.5 × 0.5 × 2 = −1.

## Another experiment: change the start, or change the shock

[The file stays the same. Read it again before each experiment, so that the old changes are gone.]

Two ways to change a model without editing the file:
- set_values(model, "variables",) changes starting values (or "parameters" for parameters). Our helper handles Snowdrop's read-only arrays.
- model.options is a dictionary: periods lists when shocks hit, and shock_values gives one row of shock values per period. [[2.0, 0.0]] * 9 repeats the row nine times.

Each experiment reloads the model first, so the previous experiment's changes do not leak into the next.

## A lower target: a recession brings inflation from 4 to 2 percent

[Chart: Snowdrop, equations (H.5) and (H.6), inflation starts at 4 percent and the target is 2 percent; Appendix H, Section H.6.]

How to read it: left panel output gap, right panel inflation; period 0 is the old steady state (inflation 4, gap 0).

Point at period 1: output falls 1 percent, inflation drops to 3. Then both gaps halve each period.

## The price of 2 points less inflation is 2 percent of output

| Year | 0 | 1 | 2 | 3 | 4 |
|:--------------------|:------:|:------:|:------:|:------:|:------:|
| Inflation, percent | 4 | 3 | 2.5 | 2.25 | 2.125 |
| Output gap, percent | 0 | [−1] | −0.5 | −0.25 | −0.125 |

- year 1: $\widetilde{Y}\!_1 = -\bar{b}\bar{m}\,(4-2)/(1+\bar{b}\bar{m}\bar{\nu}) = -1$
- all years together: $1 + 0.5 + 0.25 + \dots = 2$ percent of the output of one year
- the oil shock has the same path: there, a shock puts inflation 2 points above the target

[Again, the difference between Snowdrop and the formula of Chapter 13 is exactly 0.]

A recession, deepest in period 1 (−1 percent) and halving each period. The cumulative output loss is 1 + 0.5 + 0.25 + … ≈ 2 percent of a period's output, for 2 points less inflation: a sacrifice ratio of 1 in Chapter 13's sense (output lost per point of disinflation).

A tougher central bank (m̄ = 1, the appendix's Your turn for H.6) would make λ = 1/3: faster disinflation, a deeper first recession (−1.33 percent with the inflation shock of Event 1).

## A boom raises inflation, and the end of the boom needs a recession

[Chart: Snowdrop, equations (H.5) and (H.6), demand is 2 percent higher in the years 1 to 9; Appendix H, Section H.6.]

How to read it: left panel output gap, right panel inflation. Point at period 10, when the shock ends: output drops below potential, because inflation (near 4) is far above the target and the rule keeps the real rate high.

## During the boom, the central bank pulls output back

- inflation rises, so the rule raises the real interest rate. Output falls **back toward normal**, though demand is still high
- inflation climbs toward [4%], and stays there as long as demand is high
- when demand is normal again, a **recession** brings inflation back to 2%

[The three events of Chapter 13, and three times the difference is exactly 0. Now we can trust the program with a model that we cannot solve by hand.]

Output does not stay 2 percent above potential; it is pulled back while the shock lasts. After the shock, a recession.

The economics is Chapter 13's: the central bank cannot offset a demand shock immediately because it reacts to inflation, not to the shock itself.

From here on, the models have expectations, and there is no Chapter 13 formula to check against. We will need other checks: residuals, two solvers, steady states by hand.

## A second model: people look forward, and output has a limit

$$\pi_t = p_1\,\pi_{t+1} + (1-p_1)\,\pi_{t-1} + p_2\Big(\frac{g^2}{g-y_t}-g\Big) + \dots$$

- Inflation has a part from **expected** inflation, $p_1 = 0.414$, and a part from the **last quarter**
- $y_t$ is the output gap. It enters with the term $\frac{g^2}{g-y}-g$, and its weight is $p_2$
- $g = 0.049$ is a limit: output cannot be more than 4.9 percent above normal

[The interest rate follows a policy rule, and a higher real rate lowers output.]

The dots stand for the same term with the output gap of the last quarter (weight p3) and a shock. This is the first example of the Snowdrop paper.

The question that follows draws the term with the limit g. Do not say yet that booms count more than slumps.

The third model of this act, a household that saves, is on the slides for home. Say so, because the mind map shows three models.

Equation (H.7) of the appendix, with the paper's names p1…p7 (the package's file calls them p_pdot1 and so on).

A convex Phillips curve: an economy near full capacity sees inflation accelerate, because bottlenecks multiply. Booms raise inflation more than slumps of the same size lower it. Such curves were a feature of the IMF's models of the 1990s.

Because inflation depends on expected inflation, the model is forward-looking; because of the convex term, it is nonlinear. So: Newton's method on the whole path.

## Three more equations: real rate, policy rule, and IS curve

$$r_t = i_t - p_1\,\pi_{t+1} - (1-p_1)\,\pi_{t-1} + \varepsilon^{r}_t$$
$$i_t = p_4\,\pi_t + y_t + \varepsilon^{i}_t + \text{exo}_t$$
$$y_t = p_5\,y_{t-1} - p_6\,r_t - p_7\,r_{t-1} + \varepsilon^{y}_t$$

- **real rate:** the interest rate of the central bank minus the inflation that people expect
- **policy rule:** the rate rises by $p_4 = 3$ points for each point of inflation, and by 1 for each point of output. $\text{exo}_t$ is a planned change
- **IS curve:** a higher real rate, now or in the last period, lowers output (Ch. 11, 12)

Equations (H.8)–(H.10). In the file: RR is the real rate r, RS the policy rate i, Y the output gap y, PDOT inflation π.

p4 = 3 is far above 1: the Taylor principle holds, consistent with the root count of Act II (determinacy).

exo is an exogenous variable: a path we set from outside. The paper's Fig. 1 uses it for a policy revision of 3 points in period 4.

## A boom and a slump of the same size

[Notebook question 5 · 3.5 minutes]

[In this Phillips curve, the output gap moves prices along a curved line. Output cannot be more than 4.9 percent above normal.]

1. **Predict.** Is the push of a boom of 3 percent as strong as the pull of a slump of 3 percent, twice as strong, or four times?
2. **Test.** Run the cell. Read the line at 3 and at -3.
3. **Explain.** Where does the curve leave a straight line through 0, and why?

[**Finished early?** Write **0.1** for the limit g: more free capacity. How different are the two sides now?]

The formula is the one of the slide with the second model. The vertical axis shows the term before its weight in the equation, so compare the two sides and do not read the numbers as inflation. Students move the mouse over the line, or touch it on a phone.

The next slides give the answer. Collect predictions first.

## A boom pushes four times as hard as a slump pulls

[Chart: equation (H.7), $g = 0.049$; Appendix H, Section H.7.]

- gap of +3%: [+7.7]
- gap of −3%: [−1.9]
- near 0: almost a straight line
- inflation in the whole model: up to [+1.2] after a shock of +2% to output, and [−0.55] after −2%

[The answer depends on the **size** and the **sign** of the shock. A straight line cannot do this.]

Compare with the predictions of the room: 7.7 divided by 1.9 is about four. The two numbers are the term before its weight in the equation, in percent.

The extra line of the question: with a limit of 10 percent, the numbers are 4.3 and 2.3, so the boom is less than twice as strong.

How to read it: output gap in percent on the horizontal axis; dashed gray is a linear Phillips curve (the effect equals y); blue is the paper's convex term.

Point: near zero the two lines touch; at −4 percent the blue curve is above the dashed line (a slump lowers inflation by less); at +3 percent it is far above (a boom raises inflation by more).

The numbers are the appendix's "Your turn" for Section H.7 (simulate with shock_values [0.02] and [−0.02], no policy revision, and compare the largest movement of inflation).

Policy reading: in a convex world, letting the economy run hot is more inflationary than a slump is disinflationary, which argues for tightening early in a boom (Laxton, Meredith and Rose, 1995, made this case at the IMF; how convex the real-world Phillips curve is remains debated).

## The paper and the file of the program are not the same

| | In the paper | In the file `JLMP98.yaml` |
|:-------------------|:-------------------------------------------|:-------------------------------------------------|
| Parameters | `p1` to `p7` | `p_pdot1`, `p_rs1`, `p_y1`, and so on |
| Shocks | one, `ey`, to output | four: `ey`, `err`, `ers`, `epdot` |
| Layout | equations inside `symbols`: Snowdrop stops | separate blocks |
| Planned change | `exo: [0,0,0,0.03,0]` | not there: we write it in Python |
| Size of the shock | `std: 0.02`, in period 1 | the same |

[The differences do no harm. But you must know them to repeat the figure of the paper.]

This is the first entry of the "five gaps" from Act I. A printed listing in a short paper is a summary; the package's own file is what runs. When you replicate a paper, always start from the authors' code and compare it with the printed equations.

The layout slip: in YAML, indentation is structure. Indenting equations under symbols makes them part of symbols, which Snowdrop does not accept.

## Two methods, five steps each, and the same path

[This model is curved, so one step is not enough. Here the two methods agree, because no planned change is in the experiment.]

Solver="LBJ" or "ABLR" is set when the model is read. driver.run solves and simulates; quietly keeps Snowdrop's printout so we can show its last two lines.

Both methods take 5 Newton iterations and reach an error of 1.9e−11. LBJ is ten times faster here. The two paths differ by 1.3e−17: the same solution.

This is the output shock alone. With the policy revision, the two methods part ways.

## Each step of Newton brings the path closer, and the errors vanish

[Small model from equations (H.7) to (H.10) of [Appendix H](https://quarcs-lab.github.io/macro102-site/notebooks/appH-dsge-modeling-with-python.html): 14 periods, solved with the method of Newton. It gives the numbers of the table for Fig. 1 in the appendix.]

How to read it: left, the inflation path (percent) after k Newton steps (blue) and the final solution (dashed amber). Right, the largest residual of the 56 equations after each step, on a log scale; the current step is highlighted. The slider sets k.

Do live:
1. k = 0: the guess is "nothing happens"; the residual is 3.0e−2 (the shock itself).
2. k = 1: the linearized solution. Inflation in period 1 is 0.62 percent against the true 0.94: a third too low. Residual 2.6e−3.
3. k = 2: almost on the dashed line; residual 6.3e−5.
4. k = 3, 4, 5: 7.6e−8, 1.2e−13, 6.9e−18. The number of correct digits roughly doubles each step: quadratic convergence.

## The first step misses a third of the inflation

| Step of Newton | 0 | 1 | 2 | 3 | 4 | 5 |
|:--------------------|:--------:|:--------:|:--------:|:--------:|:---------:|:---------:|
| Inflation in period 1, % | 0 | [0.62] | 0.937 | 0.942 | 0.942 | 0.942 |
| Largest error | $3 \times 10^{-2}$ | $3 \times 10^{-3}$ | $6 \times 10^{-5}$ | $8 \times 10^{-8}$ | $1 \times 10^{-13}$ | $7 \times 10^{-18}$ |

- the first step puts a **straight line** in the place of the curve. In a boom, the line is below the curve, so inflation is too low
- each step has about twice as many correct digits as the last one

[A linear model would say 0.62%, and the true answer of this model is 0.94%.]

The first step is too low, because for y > 0 the convex term exceeds y. A model solved by linearization (Dynare's first-order perturbation, Snowdrop's Klein solver) would understate the inflation of a large boom in this model.

Quadratic convergence is the signature of Newton's method near a solution: the error after a step is roughly the square of the error before it (2.6e−3 → 6.3e−5 → 7.6e−8 …). Snowdrop stops at an error of about 1e−11.

## A planned change of policy is a path that we choose

[In period 4 alone, the interest rate is 3 points higher than the rule says. The next slide has the table.]

pd.Series([0.03, 0.0], index=[4, 5]) is a column of two numbers labelled by the periods 4 and 5. Snowdrop keeps the last value (0) for all later periods. getExogenousSeries turns the path into the form Snowdrop uses internally.

Why an exogenous path rather than a shock? A shock in the policy rule (ers) would do the same arithmetic here; the paper models the revision as an exogenous variable, a planned deviation from the rule, and we follow it.

## Our numbers match the figure of the paper

[PDOT: inflation. RR: real rate. RS: rate of the central bank. Y: output gap. All in percent.]

### Figure 1 of the paper shows
- inflation: about [0.9%] in period 1, [1.1%] in period 2, and [−0.45%] in period 5
- the real rate jumps to about [4%]
- the output gap: [1.6%] in period 1, and [−0.9%] in period 2

[The table has the same numbers. So the replication works, with the method LBJ.]

The experiment: output jumps by 2 percent in period 1. In period 4, the central bank raises its rate by 3 points more than its rule says.

Columns, in percent: PDOT inflation, RR the real rate, RS the policy rate, Y the output gap. Periods 0 to 8.

Inflation peaks in period 2 (1.14); the gap turns negative in period 2 (−0.94), because the policy rate jumps 4.44 points in period 1; the revision in period 4 raises the real rate to 1.97 and deepens the slump in period 5 (gap −0.52, inflation −0.46).

## The figure of the paper: what each term adds

[Replication of Fig. 1 in Goumilevski and Otterson (2025), with Snowdrop; Appendix H, Section H.7.]

Four panels, one per equation: inflation, the real interest rate, the policy rate, the output gap. In each period, the colored bars are the terms on the right-hand side of that variable's equation; positive above zero, negative below. The white line (TOTAL) is the variable itself, the sum of the bars.

Click to zoom, then read the inflation panel with the room (next slide gives the numbers).

## Inflation is the sum of its four terms

| Period | Expected inflation | Inflation of the last period | Output gap | Gap of the last period | Sum: inflation |
|:------:|:-------:|:-------:|:-------:|:-------:|:-------:|
| 1 | 0.471 | 0.000 | 0.471 | 0.000 | [0.942] |
| 2 | 0.079 | 0.552 | −0.155 | 0.663 | [1.139] |
| 3 | −0.126 | 0.667 | −0.134 | −0.218 | 0.190 |
| 4 | −0.191 | 0.111 | −0.037 | −0.188 | −0.304 |
| 5 | −0.138 | −0.178 | −0.093 | −0.051 | [−0.461] |
| 6 | −0.013 | −0.270 | 0.080 | −0.131 | −0.334 |

[In every period, the terms add up to inflation (in percent, up to rounding). The function `decompose` gives these numbers.]

Inflation's equation (H.7) has five terms: the lead of inflation (p1 π_{t+1}), the lag ((1 − p1) π_{t−1}), the output-gap term, the lagged output-gap term and the inflation shock (zero throughout here, so not shown). In percent.

The check: the sum of the terms equals inflation in every row, to three decimals.

## One figure tells the whole story

- **period 1:** the boom raises inflation in two ways: output is high, and people expect more inflation
- the central bank answers. The real rate jumps to [4%], and from period 2 output is **below normal**
- **period 2:** inflation has its top, [1.14%], because the boom and the inflation of period 1 still count
- **periods 4 and 5:** the planned change raises the real rate again. The slump is deeper, and inflation falls to [−0.46%]

Walk the inflation panel of the chart with these four points. Then ask: which bar would disappear if people did not look forward (p1 = 0)? (The lead of inflation; inflation in period 1 would then rise only through the gap term.)

The point of contribution charts for policy: they answer "why" questions. "Why is inflation negative in period 5?" Because of its own lag (−0.178), the expected future (−0.138) and the slump (−0.093 and −0.051), all set off by the policy revision.

## A program without an error message can still be wrong

[The program finished, and the path looks good. So the result is right.]

[Two methods of the same program gave two different paths. One of them had left out a planned change of the interest rate. **It gave no warning.** The appendix saw it because it put both paths back into the equations: one path fits, and the other one misses the policy rule by 3 points.]

The method with the gap is ABLR, in the version of October 2026. The other one, LBJ, is right. This is the check of every solution: put it back into the equations, and look at what is left. The slide after this one has the code, for home.

## The check in Python: put the path back into the equations

[ABLR leaves an error of 0.03 in the policy rule: exactly the planned change of 3 points. The program gives no warning. Only this check finds it.]

checkSolution puts a path back into the model's equations and returns what is left over in each equation and period. A correct solution leaves only rounding errors (3.5e−18 for LBJ).

ABLR's residual is exactly 0.03, the size of the revision: its path is the solution of the model WITHOUT the revision, so the policy-rule equation is off by exo = 0.03 in period 4. It solved the output shock alone correctly.

This is why the paper's model runs with LBJ, and why every nonlinear solution in your own work deserves a residual check.

## A third model: one household, no money, no central bank

- The household chooses: **consume today, or save** and consume more tomorrow (Ch. 16)
- What it does not consume becomes **capital**, for the output of the next quarters
- Firms use capital until it pays only its cost: the interest rate and the wear (Ch. 17)
- The only shock is to **technology**, and a part of 0.8 is left after each quarter

[This is a real business cycle (RBC) model, as in Chapter 15.]

The third model, for home. If there is time in class, show this slide and the one with the picture of output and consumption. Say first that technology jumps by 10.5 percent and that everybody knows that the shock fades. Then ask which jumps more, output or consumption.

## The third model has five equations

$$\frac{1}{C_t}=\beta\,\frac{1+r_t}{C_{t+1}} \qquad\qquad Y_t = C_t + K_t-(1-\delta)K_{t-1}$$
$$Y_t = K_{t-1}^{\gamma}\,A_t^{1-\gamma} \qquad\qquad \gamma\,\frac{Y_{t+1}}{K_t}=r_t+\delta$$
$$\log A_t=\rho\log A_{t-1}+(1-\rho)\log a+\varepsilon_t$$

[$C$: consumption. $r$: interest rate. $Y$: output. $K$: capital. $A$: technology.]

[The numbers: $\beta = 0.99$, $\gamma = 0.5$, $\delta = 0.03$, $\rho = 0.8$, $a = 0.1$. One period is a quarter, and the hours of work do not change.]

Equations (H.11)–(H.15): Snowdrop's RBC.yaml, the simplest RBC model with a household that chooses how much to save. Chapter 15 described RBC models: an economy without frictions, hit by productivity shocks.

The next slide reads each equation. Note the timing: capital chosen in period t, K_t, produces in t + 1, so production uses K_{t−1}.

## Each equation is a choice, a limit, or a shock

- **save or consume** (the Euler equation, Ch. 16): consume less today if the return $1+r_t$ pays for the waiting
- **the limit:** output is consumed, or it becomes new capital. A part $\delta$ of capital wears out (Ch. 17)
- **production** (Ch. 4): output needs capital and technology $A_t$
- **use of capital:** firms use capital until one more unit adds just its cost, $r_t+\delta$ (Ch. 17)
- **the shock to technology:** a part $\rho$ is left after each quarter

Map each to the five ingredients of Act I: optimizing households (Euler) and firms (capital demand), constraints (resources, production), shocks (technology). No policy rule: an RBC economy has no money and no central bank.

Ask: which equations are forward-looking? (The Euler equation has C_{t+1}; the capital demand has Y_{t+1}.) Two leads: consumption is a jump variable; capital is predetermined.

## At rest: four formulas give every value of the third model

[1. Consumption does not change, so the first equation becomes $1 = \beta(1+r)$:]
$$r^* = \frac{1}{\beta} - 1$$

[2. Output does not change, so the use of capital gives]
$$\frac{K^*}{Y^*} = \frac{\gamma}{r^* + \delta}$$

[3. Production gives output, and the limit gives consumption:]
$$Y^* = a\Big(\frac{K^*}{Y^*}\Big)^{\gamma/(1-\gamma)} \qquad C^* = Y^* - \delta K^*$$

Equation (H.16) of the appendix. Step 3's rearrangement: Y = K^γ A^{1−γ}; divide both sides by Y^γ: Y^{1−γ} = (K/Y)^γ A^{1−γ}; raise to 1/(1 − γ): Y = (K/Y)^{γ/(1−γ)} A.

In the steady state, investment just replaces depreciation: K_t − (1 − δ)K_{t−1} = δK.

## Capital is about 12 times the output of a quarter

[Capital 15.5, output 1.25: about 12 quarters, or 3 years, of output.]

r* = 1/0.99 − 1 = 0.0101 per quarter (about 4 percent a year). K/Y = 0.5/(0.0101 + 0.03) = 12.47 quarters of output, about 3 years: a plausible capital–output ratio. Y* = 0.1 × 12.47 = 1.247; K* = 15.55; C* = 1.247 − 0.03 × 15.55 = 0.780. Consumption is about 63 percent of output, investment 37 percent (high, because γ = 0.5 is a large capital share).

## The search of the program stops 0.3% too high: use the formula

| | $K$ | $r$ | $A$ | $Y$ | $C$ |
|:-------------------|:--------:|:--------:|:--------:|:--------:|:--------:|
| by hand | 15.54638 | 0.01010 | 0.10000 | 1.24685 | 0.78046 |
| search of Snowdrop | 15.58878 | 0.01008 | 0.10000 | 1.24856 | 0.78090 |
| difference, % | [0.27] | −0.21 | 0.00 | 0.14 | 0.06 |

- the search stops when the errors are about 0.00003
- a model that starts a little away from rest **moves** without any shock
- with the values of the formula, the largest move without a shock is $2 \times 10^{-16}$: nothing

[If the steady state has a formula, use it. Then run the model without a shock: nothing may move.]

driver.findSteadyStateSolution starts from the starting values in the file (C 0.78046, K 15.5546, Y 1.25, r 0.0101) and searches with Newton's method. It stops 0.27 percent too high for capital.

Why it matters: in a dynamic simulation, a start 0.3 percent off the steady state looks like a small shock, and the model moves back toward the true steady state. That movement would contaminate the impulse responses.

The fix in the appendix: set_values(rbc, "variables", steady); then findSteadyStateSolution returns the formula's values unchanged, and a no-shock run moves by 2.2e−16.

## After the shock: technology falls back, and capital rises for years

[Chart: Snowdrop, `RBC.yaml`, a shock to technology of 0.1 in period 1, 60 quarters; Appendix H, Section H.8.]

Five panels, in levels: capital, the interest rate (quarterly), technology, output, consumption. Point at the shapes: technology and output spike and fade; capital and consumption rise slowly in humps.

Levels hide the sizes: capital around 15.5 and consumption around 0.78 are on different scales. Next: percent deviations.

## The same response in numbers: consumption is still rising in quarter 8

| Quarter | 1 | 2 | 4 | 8 | 16 | 40 |
|:-------------------------------|------:|------:|------:|------:|------:|------:|
| Technology $A$ | 10.52 | 8.33 | 5.25 | 2.12 | 0.35 | 0.00 |
| Output $Y$ | [5.13] | 4.28 | 3.05 | 1.73 | 0.86 | 0.38 |
| Consumption $C$ | [0.61] | 0.76 | 0.96 | 1.11 | 1.02 | 0.55 |
| Capital $K$ | 0.38 | 0.67 | 1.07 | 1.39 | 1.35 | 0.74 |
| Interest rate $r$ (points, per year) | 0.62 | 0.47 | 0.25 | 0.02 | −0.09 | −0.06 |

[After 40 quarters, technology is normal again. Output is still higher, because the households have more capital.]

An impulse response is the path of a variable after one shock, measured relative to where it would have been (here the steady state). The interest rate is in percentage points at an annual rate (400 × the quarterly deviation).

Read across a row: output follows technology down; consumption keeps rising until quarter 8; capital peaks between quarters 8 and 16.

## Households save most of a short piece of luck

[Chart: model `RBC.yaml`, percent from the steady state; Appendix H, Section H.8.]

- technology: [+10.5%] in the first quarter
- output: [+5.1%]
- consumption: only [+0.6%]
- the rest becomes **capital**, which grows for years

[The shock is short, so households spread the gain over many years. Capital carries it into the future.]

Output jumps far more than consumption; capital does not jump (it is predetermined) but rises from period 1 through investment.

Connect to Chapter 15's critique of RBC models: in this calibration, output's response mostly mirrors technology, and the propagation through capital is modest. Ireland's estimation in Act V asks how important technology shocks really are once other shocks are allowed.

How to read it: quarters after the shock; percent deviation from the steady state. Dashed gray: technology. Blue: output. Teal: consumption. Green: capital.

Point at the crossing: after about a year and a half, output is below its peak but consumption and capital are still rising.

## Small shocks scale, and large ones do not

[Chart: response of output for each 1% of the shock, `RBC.yaml`; Appendix H, Section H.8.]

- shocks of 1% and 10%: the lines lie **on each other**
- shocks of +30% and −30%: they come apart
- normal business cycles are small, so a **linear** model is good enough to estimate

[Pandemics and financial crises need nonlinear methods.]

How to read it: quarters after the shock; output's percent response per percent of shock. Gray (1%) and blue (10%) lie on top of each other. Teal (+30%) is above them, rust (−30%) below.

## A large shock up is not the mirror of a large shock down

| Shock $\varepsilon$ (in logs) | 0.01 | 0.10 | 0.30 | −0.30 |
|:-----------------------------------|:---------:|:---------:|:---------:|:---------:|
| Technology changes by | +1.0% | +10.5% | [+35%] | [−26%] |
| Is a straight line good enough? | yes | yes | no | no |

- technology is in **logs**: $e^{0.3} - 1 = 0.35$, but $e^{-0.3} - 1 = -0.26$
- normal business cycles are small. So **linear** models are good enough for the estimation in Act V
- a pandemic, a financial crisis, or an interest rate stuck at zero needs a nonlinear method

Linear solution methods, like Klein's and Dynare's first-order perturbation, replace the model by a straight-line approximation around the steady state. They are fast and they are what the Kalman filter needs (Act IV). The test on this slide is a cheap way to see whether linearization is safe for the shocks you care about.

1 − e^{−0.3} = 0.26.

## Random shocks: the program writes ten histories

RBC1.yaml adds a second shock (to output) and draws both every period from a multivariate normal distribution (!MvNormal), for ten histories (Npaths). The file gives the shocks means of −0.05 and 0.05; the appendix writes a copy, RBC1_zero.yaml, with means of zero, so the shocks only add noise around the steady state.

np.random.seed(2026) fixes the random numbers. The result has three dimensions: 10 paths, 53 periods, 5 variables.

anticipate=False is the subject of the next slide.

## Careful: by default, the households know every future shock

[In a simulation with random shocks, the program gives people only the information that they have.]

[In Snowdrop, the households know **all** shocks of the history already in period 1, if we do not write `anticipate=False`. With it, each shock is a surprise when it comes.]

This connects to the rational-expectations misconception of Act II. With anticipate on, households "know" the whole sequence of future technology draws: consumption jumps once in period 1 to its new permanent level and then drifts, and capital wanders far from its steady state. That is not a business cycle; it is clairvoyance.

anticipate=False makes Snowdrop solve the model period by period and reveal each shock as a surprise. It takes a few seconds longer.

## Ten histories of the same economy

[Chart: Snowdrop, `RBC1` with random shocks, ten paths, `anticipate=False`; Appendix H, Section H.8.]

Five panels, ten colored lines in each: one per simulated history.

Point at consumption versus output: consumption's lines are much smoother. Capital moves slowly around its steady state.

## Shocks make the cycle: one model, and every history is different

- the equations and the parameters are the same. Only the random shocks differ, and we get **ten different histories**
- in every history, consumption is much **smoother** than output, and capital moves slowly
- no cycle is built into the model. The shocks start it, and the model makes it last

[Estimation turns the question around: we have one history. Which parameters fit it best? This is the subject of Acts IV and V.]

Frisch's (1933) rocking-horse image, which he credited to Wicksell, fits: hit a rocking horse with a stick and it rocks; the shape of the rocking comes from the horse (the model), the timing from the blows (the shocks).

Transition: so far we chose parameters and simulated data. Now we turn it around: take data, and ask which parameters could have generated them.

## Act III in one table: simulating three models

| Idea | Formula or rule | In Snowdrop or Python |
|:-------------------------|:------------------------------------------------------|:------------------------------------------|
| Gap in AS/AD | the part $\lambda = 1/(1+\bar{b}\bar{m}\bar{\nu})$ is left each year | `simulate(asad)` |
| Another experiment | other first values, shocks, periods | `set_values`, `model.options[...]` |
| Planned change | a path that we choose, such as 0.03 in period 4 | `exog_data`, `getExogenousSeries` |
| Check a solution | put the path back into the equations | `checkSolution` |
| Contributions | a variable is the sum of the terms of its equation | `plotDecomposition`, `decompose` |
| Third model at rest | $r^* = 1/\beta - 1$, $\ K^*/Y^* = \gamma/(r^*+\delta)$ | the formula, then `set_values` |
| Impulse response | $100\,(X_t/X^* - 1)$ | `simulate` with one shock |
| Is it linear? | the response for each 1% of the shock, for several sizes | compare the paths |
| Random histories | new shocks in each period, as surprises | `Npaths`, `anticipate=False` |

A summary to photograph. Quick round: "Name the three checks we used in this act." (A known answer — Chapter 13; a residual check — checkSolution; a steady state by formula and a no-shock run.)

# From model to data

[Act IV]

## We see three variables, and the model has seven

$$s_t = T\,s_{t-1} + R\,\varepsilon_t \quad \text{(the model)} \qquad\qquad y_t = Z\,s_t + u_t \quad \text{(what we see)}$$

- $s_t$: the **state**, all variables of the model. $y_t$: the data, with errors $u_t$. $T$, $R$, and $Z$ hold the numbers of the solved model
- In the model of Ireland (2004) for the United States, we see growth, inflation, and the interest rate
- Nobody sees the output gap, normal output, or the shocks

[The **Kalman filter** guesses what we do not see. It also tells how likely the data are.]

So far, we chose the parameters and simulated an economy. Now we turn the question around: we have the data of one country, and we ask which parameters fit them.

Ireland (2004) is an author, and his data are from the United States. T, R, and Z are tables of numbers from the solution of the model.

Act II solved models for decision rules: variables today as functions of variables yesterday and today's shocks. Stack all variables into s_t and those rules are the transition equation. T is a matrix of coefficients from the solution (not the T of "number of periods"; the notation is standard, sorry).

The measurement equation is new: data are not the model's variables, but some of them, possibly transformed (e.g., output growth instead of the output level) and possibly measured with error.

Preview of Act V. Ireland's state has seven variables (y, x, r, g, π, a, e); the data have three columns. A central bank faces exactly this problem in real time: it sees GDP growth, inflation and interest rates, and must infer the output gap and the shocks hitting the economy.

We build the filter for the smallest possible case first: one state, one observation.

## The model of Ireland (2004): what we see, and what we never see

### We see, every quarter
- growth of output $g_t$
- inflation $\pi_t$
- the interest rate $r_t$

### We never see
- the output gap $x_t$, and output without its trend $y_t$
- the shock to the wishes of households $a_t$
- the shock to costs $e_t$

[The filter has two jobs: it guesses the four hidden variables in each quarter, and it computes the **likelihood** of the data.]

Preview of Act V. Ireland's state has seven variables (y, x, r, g, π, a, e); the data have three columns. A central bank faces exactly this problem in real time: it sees GDP growth, inflation and interest rates, and must infer the output gap and the shocks hitting the economy.

We build the filter for the smallest possible case first: one state, one observation.

## The smallest case: one hidden number, seen with an error

$$s_t=\rho\,s_{t-1}+e_t \ \text{ (what is true)} \qquad\qquad y_t=s_t+u_t \ \text{ (what we see)}$$

[We make the data ourselves, so we know the truth. Then we can see how well the filter works.]

Equations (H.17) and (H.18). Think of s_t as the true output gap and y_t as a noisy first estimate of it. Because we simulate, we know the truth and can grade the filter.

np.random.default_rng(2026) creates a random number generator with a fixed seed, so the numbers are the same every time.

The data vary more than the state (2.25 vs 2.00) because noise adds variance: 2.00² + 1² ≈ 2.25².

## Each quarter, the filter predicts, compares, and updates

[We want to know the output gap, and we get a number with an error. **Predict** with the model, before the number arrives:]
$$\text{forecast} = \rho \times \text{last guess}$$

[**Compare** the new number with the forecast:]
$$\text{surprise} = \text{new number} - \text{forecast}$$

[**Update** the guess, but only a part $K$ of the way:]
$$\text{new guess} = \text{forecast} + K \times \text{surprise}$$

[$K$ is the **Kalman gain**, between 0 and 1.]

An example from the appendix (its simulated data, Section H.9): the forecast is 0, the new number is −0.553, and K is 0.840. The new guess is 0 + 0.840 × (−0.553) = −0.464. In the next quarter the forecast is 0.9 × (−0.464) = −0.418.

Do not say yet what makes K large or small: this is the question that follows.

The formulas with the uncertainties P and F are (H.19) to (H.21) of the appendix, and the slide with the three steps in symbols, for home, has them.

## A noisy number for the output gap

[Notebook question 6 · 3 minutes]

[Each quarter, a central bank gets a new number for the output gap, with an error. When the size of the error is 1, the filter moves 60 percent of the way from its forecast to the new number.]

1. **Predict.** With an error of 2, how far does it move: 60, 35, or 10 percent?
2. **Test.** Run the cell. Then write **2** for the noise, and run it again.
3. **Explain.** Does the filter now trust the model more, or the data? Is this a good idea?

[**Finished early?** Write **0.25**: almost no error. What happens?]

Students do not have to read the lines of the loop: they change the noise. The loop runs 50 quarters, until the uncertainty is the same in every quarter. The sizes are standard deviations.

The next slides give the answer. Collect predictions first.

## With noisy data, the filter trusts the model more

$$K = \frac{\text{uncertainty of the forecast}}{\text{uncertainty of the forecast} + \text{noise}^2}$$

| Error of the data | 0.25 | 0.5 | 1 | 2 | 3 |
|:---------------------------------|:----:|:----:|:----:|:----:|:----:|
| Kalman gain $K$ | 0.94 | 0.82 | 0.60 | [0.35] | 0.23 |
| Mistake if we take the data as they are | 0.27 | 0.54 | 1.07 | 2.14 | 3.21 |
| Mistake of the filter | 0.26 | 0.47 | 0.76 | [1.07] | 1.26 |

[The more noise, the more the model helps. A central bank should not follow every new number.]

Compare with the predictions of the room: 35 percent of the way. With an error of 2, the filter is wrong by 1.07 on average, and the data by 2.14: the filter cuts the mistake in half.

The mistakes are typical errors (standard deviations) in the 200 simulated quarters of the appendix, where we know the truth.

The filter follows the data less (gain 0.23), its estimate becomes smoother, and its error rises (to 1.26) but much less than the data's (3.21).

Policy reading: real-time GDP and output-gap estimates are noisy and revised later. A central bank that knows this should react less to each new release, exactly what a small Kalman gain does.

Same logic as averaging two measurements of the same thing: weight each by its precision (one over its variance). The updated estimate is (1 − K) × prediction + K × data.

Because K depends only on variances, you can compute the whole path of gains before seeing any data (the appendix's Your turn for H.9 does exactly that). The live chart after this slide changes σ_u and shows the gain fall.

## The filter follows the truth more closely than the data do

[Small model from equations (H.17) to (H.21) of [Appendix H](https://quarcs-lab.github.io/macro102-site/notebooks/appH-dsge-modeling-with-python.html), with the simulated state of the appendix ($\rho = 0.9$) and its noise times $\sigma_u$.]

How to read it: the same chart as before, live. The true state (green) never changes; the slider scales the noise in the data (gray dots); the blue line is the filter's estimate. The title reports the gain and the two typical errors.

Do live:
1. σ_u = 1: gain 0.60, errors 1.07 and 0.76 (the appendix's case).
2. σ_u = 3: gain 0.23; the blue line becomes smooth and slow; the dots scatter widely.
3. σ_u = 0.25: gain 0.94; the filter follows the dots, which are nearly the truth.

How to read it: gray dots are the data; the teal line is the true state (which in real life we never see); the blue line is the filtered state.

Point at a stretch where the dots jump around: the blue line stays close to the teal one.

0.76, against 1.07 for the raw data: (1.07 − 0.76)/1.07 ≈ 29 percent smaller.

"Best" in a precise sense: for a linear model with normal shocks, the Kalman filter gives the most accurate estimate (the smallest mean squared error) that uses only data up to period t. The smoother (closing block) also uses later data.

## The three steps of the filter in symbols

[**Predict.** The guess $\widehat{s}$, and its uncertainty $P$, before the new number:]
$$\widehat{s}_{t|t-1}=\rho\,\widehat{s}_{t-1|t-1} \qquad P_{t|t-1}=\rho^2P_{t-1|t-1}+\sigma_e^2$$

[**Compare.** The surprise $v$, and its uncertainty $F$:]
$$v_t=y_t-\widehat{s}_{t|t-1} \qquad F_t=P_{t|t-1}+\sigma_u^2$$

[**Update.** The gain is $K_t = P_{t|t-1}/F_t$:]
$$\widehat{s}_{t|t}=\widehat{s}_{t|t-1}+K_t\,v_t \qquad P_{t|t}=(1-K_t)\,P_{t|t-1}$$

Equations (H.19)–(H.21). Notation: ŝ_{t|t−1} is the best guess of the state before seeing y_t; ŝ_{t|t} after. P is the variance (the uncertainty) of each guess.

Read step 1: the model says the state shrinks by ρ, so the guess does too; uncertainty shrinks by ρ² but a new shock adds σ_e².
Step 2: the data's surprise relative to the guess; its variance is the guess's uncertainty plus the noise.
Step 3: move the guess part of the way toward the data. After updating, uncertainty is smaller: (1 − K) times.

Before the first observation we start from the state's long-run mean (0) and variance, σ_e²/(1 − ρ²). Snowdrop calls this choice Prior="Equilibrium".

## The first two quarters of the filter by hand

| | Quarter 1 | Quarter 2 |
|:------------------------------------|:------------------------------------:|:--------------------------------------------:|
| Forecast | 0 | $0.9 \times (-0.464) = -0.418$ |
| Its uncertainty $P$ | 5.263 | $0.81 \times 0.840 + 1 = 1.681$ |
| New number | −0.553 | −1.214 |
| Surprise | −0.553 | −0.796 |
| Gain $K = P/(P+1)$ | [0.840] | [0.627] |
| New guess | $0.840 \times (-0.553) = -0.464$ | $-0.418 + 0.627 \times (-0.796) = -0.917$ |

[At first the filter knows little, so it follows the data. Later, the gain falls to 0.60.]

The numbers come from the appendix's own data (seed 2026), computed with the equations of the previous slide. The starting variance is the long-run variance 1/(1 − 0.81) = 5.263.

Period 1: before any data, the filter's guess is 0 with a large variance, so it trusts the data: gain 0.84. The true state was −0.793; the filter says −0.464, closer than 0 but cautious.

Period 2: the prediction is 0.9 times the last estimate, with variance 1.681 (much smaller). The gain falls to 0.63. True state −2.610: the filter moves toward it (−0.917) but is still behind; it will catch up over the next periods.

After a few periods the gain settles at 0.60 (with σ_u = 1): the variances stop changing.

## The whole filter is one short loop in Python

[The mistake of the filter is smaller than the one of the data: 0.76, and not 1.07.]

Each line maps to one equation of the three steps; the last line of the loop is the likelihood sum. Run on the 200 simulated observations at the true parameters, the log-likelihood is −381.78.

The "typical error" is the standard deviation of (data − truth) and of (filtered − truth): 1.07 and 0.76.

## With many variables, the numbers become tables of numbers

$$P_{t|t-1}=T\,P_{t-1|t-1}\,T'+R\,Q\,R' \qquad F_t=Z\,P_{t|t-1}\,Z'+H \qquad K_t=P_{t|t-1}\,Z'\,F_t^{-1}$$

$$\log L = -\frac{1}{2}\sum_t\Big(n\log 2\pi+\log\det F_t+v_t'\,F_t^{-1}\,v_t\Big)$$

- $Q$ and $H$ hold the uncertainty of the shocks and of the errors in the data. $n$ is the number of variables that we see
- the steps are the same: predict, compare, update, and add up the likelihood
- in Snowdrop, this is `Filter="Durbin_Koopman"` (Durbin and Koopman, 2012)

Line by line: the predicted state's covariance matrix (the model moves it with T, shocks add R Q R'); the forecast errors' covariance (Z picks the observed part, H adds measurement noise); the gain (a matrix: how much each data surprise moves each state).

For Ireland's model: 7 states, 3 observed series, 4 shocks, H = 0.

Durbin and Koopman (2012) is the reference text. Hamilton (1994), Chapter 13, is a gentler introduction.

## The likelihood adds up the surprises

$$\log L=-\frac{1}{2}\sum_{t}\Big(\log 2\pi+\log F_t+\frac{v_t^2}{F_t}\Big)$$

- $v_t$: the **surprise** of each quarter. Large surprises make the model less likely
- $F_t$: how large a surprise the model expects. A model that expects everything has a penalty too
- One number tells how well the model, with these parameters, predicts the data

[Here $\pi$ is the number 3.14, and not inflation.]

[A good model predicts well, and it knows how well it predicts.]

The likelihood answers: if this model with these parameters is right, how probable are the data that we have?

The first quarter of the worked example in the appendix adds −1.86: the surprise is −0.553, and F is 6.263.

Equation (H.22). The forecast errors are independent over time (each is the new information of its period), so the joint density of the data is the product of the one-period densities. Logs turn the product into a sum, and keep the number in a range computers handle.

The two penalties pull in opposite directions: a model can avoid large standardized surprises by claiming huge variances, but then log F_t is large. The likelihood rewards a model that predicts well AND knows how well it predicts.

This is the number maximum likelihood maximizes, and the number Snowdrop's filter returns for Ireland's model.

## Maximum likelihood: choose the parameters that make the data most likely

1. Take a value for the parameter, such as $\rho = 0.7$.
2. Run the filter over all quarters, and write down the likelihood.
3. Take another value. Keep the value with the **highest** likelihood.

[**The top** of the hill is the estimate.]

[**A sharp top** is a sure estimate. A flat top is not: many values are almost as good.]

Pretend we do not know ρ in our simulated data. For each candidate ρ, run the filter on the data and record log L. The candidate with the highest log L wins.

Careful with the words: the likelihood is a function of the parameters, with the data held fixed. It is not the probability that θ is true (that is the Bayesian posterior of Act V).

## More data, a sharper hill

[Small model from equation (H.22) of [Appendix H](https://quarcs-lab.github.io/macro102-site/notebooks/appH-dsge-modeling-with-python.html) and its 200 simulated observations (the first 25, 50, 100, or 200).]

The standard error is a number for the width of the hill: about two of them on each side hold the plausible values.

How to read it: each curve is the log-likelihood minus its own peak, so every curve tops out at 0 and their widths compare directly. Dashed gray: the true 0.9. Rose: the estimate. The title reports the estimate and standard error.

Do live:
1. 200 observations: 0.851 (0.038), a narrow hill.
2. 50: 0.810 (0.081), wider.
3. 25: 0.825 (0.129), very flat: values from 0.6 to 1 are all plausible.

## The hill for all 200 quarters: the top is near the true value

[Chart: log-likelihood, equation (H.22), of our 200 simulated quarters for each value of $\rho$; Appendix H, Section H.10.]

How to read it: ρ on the horizontal axis; the log-likelihood on the vertical axis (only the top 40 units shown). Dashed gray: the true value 0.9. Rust: the grid's maximum, 0.85.

Point at the shape: a hill with a rounded top. How sharply it falls on each side tells how precise the estimate is: next slide.

## The standard error in Python: how sharp is the top?

$$\text{standard error} = \frac{1}{\sqrt{-\,\text{curvature at the top}}}$$

A steep peak means values away from it are much less likely: a precise estimate. A flat peak means many values fit almost as well. The curvature (second derivative) at the peak measures it, computed numerically from three nearby points (Appendix C's finite differences).

The estimate is 0.8512 with a standard error of 0.0376; the 95 percent interval (± 1.96 s.e.) is 0.778 to 0.925 and contains the true 0.9.

Snowdrop does exactly this for all its parameters at once.

## Four times the data, and half of the standard error

| Quarters of data | 25 | 50 | 100 | 200 |
|:------------------------------|:-----:|:-----:|:-----:|:-----:|
| Estimate of $\rho$ (the truth is 0.9) | 0.825 | 0.810 | 0.830 | 0.851 |
| Standard error | 0.129 | [0.081] | 0.054 | [0.038] |

[To cut the uncertainty in half, we need four times as many quarters. Economists cannot wait for that: 200 quarters are 50 years.]

About twice as large with 50 observations (0.081 vs 0.038: a factor 2.2).

The estimates also move around (0.81 to 0.85): each sample is random. None is exactly 0.9, and all lie within two standard errors of it.

For DSGE estimation: Ireland's sample has 220 quarters, a long sample by macro standards and still short for many parameters.

## The estimate is not the truth

[Maximum likelihood finds the true parameter.]

[It finds the value that fits **this sample** best. With 200 quarters from a model with a true value of 0.9, the estimate is 0.851. Its **standard error**, the usual size of the mistake, is 0.038. Another sample gives another number.]

Another sample from the same model would give another estimate; the standard error measures how much estimates vary from sample to sample. Always report it.

With 50 observations, 0.810 (0.081); estimating all three parameters at once, ρ = 0.747 (0.080). Each is a reasonable estimate; none is 0.9.

## A search finds the top for all three parameters at once

- `x0` is the start of the search, and `bounds` are its limits
- `L-BFGS-B` is the name of the search. Snowdrop uses it too
- the **Hessian** is the table of the curvatures

optimize.minimize finds a minimum, so we give it minus the log-likelihood. x0 is the starting point (0.5 for every parameter, far from the truth); bounds keep ρ between 0 and 1 and the standard deviations positive.

The Hessian is the matrix of second derivatives (the appendix computes it by central differences with a small helper). With one parameter it is the curvature of one hill; with several it also captures how parameters trade off against each other.

## The data cannot tell shocks from errors

| | Truth | Estimate | Standard error |
|:----------------------------------|:-------:|:---------:|:---------:|
| Size of the shocks, $\sigma_e$ | 1 | 1.455 | 0.243 |
| Size of the errors in the data, $\sigma_u$ | 1 | [0.546] | [0.417] |

- we see only the sum, $y_t = s_t + u_t$. Large shocks with small errors fit almost as well as the truth
- the standard error of $\sigma_u$ is almost as large as the estimate

[Such a parameter is **weakly identified**. Do not build a conclusion on it. Act V has a famous case.]

Why: with 200 observations, the data cannot tell well how much of the movement in y_t comes from shocks to the state (σ_e) and how much from measurement noise (σ_u). A lower ρ with bigger shocks and less noise produces similar-looking data.

This is a first taste of what Act V meets in Ireland's model: ω and α_x are weakly identified there, and the first optimizer run stops in a different place.

## Act IV in one table: from model to data

| Idea | Formula | In Snowdrop or Python |
|:--------------------|:-----------------------------------------------------------|:-------------------------------------|
| Model and data | $s_t = T s_{t-1} + R\varepsilon_t$, $\ y_t = Z s_t + u_t$ | `measurement_equations` |
| Predict | $\widehat{s}_{t\mid t-1} = \rho\,\widehat{s}_{t-1\mid t-1}$, $\ P_{t\mid t-1} = \rho^2 P_{t-1\mid t-1} + \sigma_e^2$ | `kalman_filter` |
| Compare | $v_t = y_t - \widehat{s}_{t\mid t-1}$, $\ F_t = P_{t\mid t-1} + \sigma_u^2$ | |
| Update | $K_t = P_{t\mid t-1}/F_t$, $\ \widehat{s}_{t\mid t} = \widehat{s}_{t\mid t-1} + K_t v_t$ | `Filter="Durbin_Koopman"` |
| First guess | 0, with uncertainty $\sigma_e^2/(1-\rho^2)$ | `Prior="Equilibrium"` |
| Likelihood | $\log L = -\tfrac12\sum(\log 2\pi + \log F_t + v_t^2/F_t)$ | |
| Estimate | the values with the highest $\log L$ | `optimize.minimize` |
| Standard error | $1/\sqrt{-\text{curvature}}$ | the table of Snowdrop |

A summary to photograph. Quick check: "Data get noisier: does the gain rise or fall?" (Falls.) "Four times the data: what happens to the standard error?" (Roughly halves.)

# Estimating Ireland (2004)

[Act V]

## Four kinds of shocks compete to explain the United States

**Wishes** $a_t$

Households want to spend more or less.

**Costs** $e_t$

Prices move without a change in demand.

**Technology** $\varepsilon_{zt}$

Output moves to a new level.

**Policy** $\varepsilon_{rt}$

The central bank leaves its rule.

[Ireland (2004) asks: when all four compete, how much of the cycle comes from **technology**?]

The appendix calls the first two the preference shock and the cost-push shock.

Ireland, P. N. (2004), "Technology Shocks in the New Keynesian Model", Review of Economics and Statistics 86(4), 923–936. The Snowdrop paper uses this model as its estimation example, and the package ships its model file and data.

The answer, which we read off our estimates later: technology matters, but it is part of the story, not all of it.

## Seven equations, and each one has a simple meaning

$$a_t=\rho_a\,a_{t-1}+\varepsilon_{at} \qquad\qquad e_t=\rho_e\,e_{t-1}+\varepsilon_{et}$$
$$x_t=\alpha_x\,x_{t-1}+(1-\alpha_x)\,\mathbb{E}_tx_{t+1}-(r_t-\mathbb{E}_t\pi_{t+1})+(1-\omega)(1-\rho_a)\,a_t$$
$$\pi_t=\beta\,[\alpha_\pi\,\pi_{t-1}+(1-\alpha_\pi)\,\mathbb{E}_t\pi_{t+1}]+\psi\,x_t-e_t$$
$$x_t=y_t-\omega\,a_t \qquad\qquad g_t=y_t-y_{t-1}+\varepsilon_{zt}$$
$$r_t-r_{t-1}=\rho_\pi\,\pi_t+\rho_g\,g_t+\rho_x\,x_t+\varepsilon_{rt}$$

[Two shocks, the IS curve, the Phillips curve, the output gap, growth, and the policy rule. All variables are quarterly distances from the steady state.]

Equations (H.23)–(H.29) of the appendix. Next slide reads them one by one. Do not derive them here: Galí (2015) is the textbook derivation of the New Keynesian IS and Phillips curves.

## The seven equations in words

- **IS curve:** the output gap falls when the real interest rate rises. It rises when households want to spend more
- **Phillips curve:** as in Act II, with a part $\alpha_\pi$ for the inflation of the past. A **fall** in $e_t$ raises inflation
- **output gap:** output minus its normal level. The normal level moves with the wishes of households, by the factor $\omega$
- **growth:** a shock to technology moves the level of output for good
- **policy rule:** the central bank **changes** the rate when inflation, growth, or the gap is high (Ch. 13)

[The number $\omega$ of the first slide is here: how much normal output moves when the wishes of households change.]

The Phillips curve is Act II's x_t = a E_t x_{t+1} + b z_t, with a = β = 0.99, b = ψ = 0.1, a backward-looking term, and the cost-push shock entering with a minus sign (Ireland's convention).

The policy rule in changes means the responses accumulate: a persistent rise in inflation keeps raising the rate quarter after quarter.

β = 0.99 and ψ = 0.1 are fixed; the other twelve parameters are estimated: eight coefficients (ω, α_x, α_π, ρ_π, ρ_g, ρ_x, ρ_a, ρ_e) and four shock standard deviations (σ_a, σ_e, σ_z, σ_r).

## The data: the United States, 1948 to 2002

[Data: Ireland (2004), growth of real GDP per person, inflation of the GDP deflator, and the three-month Treasury bill rate (file `gpr_1948.csv` of Snowdrop). Chart: Appendix H, Section H.11.]

Three panels, in percent per year: output growth (very volatile, especially before 1960), inflation (the hump of the 1970s), the interest rate (rising to its peak around 1980–81, then falling).

Ask the room what they expect to see in the 1970s and early 1980s (Chapter 8's Great Inflation and the Volcker disinflation).

## 220 quarters: the model explains the distance from the average

| Average, 1948 to 2002, percent per year | |
|:----------------------------------------------|:---------:|
| Growth of output per person | [1.94] |
| Inflation | [3.43] |
| Interest rate (Treasury bill, three months) | [5.00] |

- the model describes movements around the steady state. So we subtract the average from each series
- three series, and four kinds of shocks: the model must explain all three at the same time

The file has two versions of each series: obsg, obspie, obsr are the raw quarterly rates; obs_g, obs_pie, obs_r subtract the sample means. The averages are printed in the appendix at annual rates (400 × the quarterly mean).

There are no measurement errors (Ireland's choice), so the model must match the three series exactly, period by period: with three series and four shocks, it can.

## The model file says what to estimate, and where to start

- the first block connects the data (`obs_`) with the variables of the model. The errors of the data (`res_`) are zero here
- `START`: where the search begins. `LOWER` and `UPPER`: its limits
- the last three columns are a belief (a **prior**), for later

Three of the twelve lines of estimated_parameters, with a header comment we added. The full list is in the appendix. Shock standard deviations are estimated too, as std_epsa and so on.

Maximum likelihood uses only the first four entries (name, start, lower, upper bound). The last three are the prior; we come back to them, and to their problems, later in this act.

The calibration block of the file holds Ireland's own estimates, and options sets the sample (range, and filter_range for the filter).

## The file gives three shocks a wrong name

| Symbol | Name in the file | What it is in the equations |
|:---------|:----------------------------------|:------------------------------|
| `a` | "Total Factor Productivity" | the shock to the **wishes** of households |
| `e` | "Aggregate Technology" | the shock to **costs** |
| `epsz` | "Shock to Output Gap" | the shock to **technology** |

[The names are only on the charts, but a wrong name leads to a wrong story. So read the equations, and correct the names in your copy of the file.]

The fourth of the five gaps from Act I. A reader who trusted the labels would read the smoothed "Total Factor Productivity" chart as technology, when it is the preference shock. The equations are what count; read them before the labels.

The appendix fixes eight labels with a few lines of re.sub (regular-expression replacement) and writes ireland.yaml.

## The estimation needs four settings

| Setting | What it does |
|:------------------------------|:-------------------------------------------------------------------------|
| `Solver="Klein"` | finds the decision rules of the linear model, as IRIS does |
| `Filter="Durbin_Koopman"` | the Kalman filter of Act IV |
| `Smoother="Durbin_Koopman"` | also guesses the hidden variables, with the data of all quarters |
| `Prior="Equilibrium"` | the filter starts from the long-run uncertainty of the model |

[Careful with the word `Prior`: here it is the start of the filter. It is not the belief about a parameter.]

Careful with the word: Prior="Equilibrium" is the filter's starting point (Act IV's σ_e²/(1 − ρ²)), not a Bayesian prior.

estimate_ML=True maximizes the likelihood, starting from the second column of estimated_parameters. It takes about a minute locally and two in Colab.

Two mistakes are common: without a smoother, estimate stops with "TypeError: 'NoneType' object is not subscriptable"; with another filter, the estimation does not run correctly. Both are in the common-errors table at the end.

## Two starts, two answers: a search can stop too early

[$\omega$: how much normal output moves when the wishes of households change]

| The search starts from | $\omega$ | Likelihood (in logs) |
|:------------------------------------------|:----------:|:------------------:|
| rough values in the file, $\omega = 0.20$ | 0.193 | 2646.66 |
| the values that Ireland (2004) published | [0.062] | [2648.47] |
| *for comparison: Ireland (2004), Table 1* | *0.0617* | |

[The program stopped, so it has found the top of the hill.]

[A search stops when no small step is better. The second answer has the **higher** likelihood, so the first search stopped too early.]

This is the opening case. The difference in the likelihood is small, 1.81, and this is the point: the hill is almost flat between the two values. The next slide of the class explains it. Look at the first row: the search started at 0.20 and stopped at 0.193. It hardly moved.

One detail for experts: the program computes the start of the filter once, from the first values of the search. So the two runs do not have exactly the same likelihood function, and a comparison of the two numbers is not perfect. A clean test puts both answers into one function. The published numbers are the third check, and they agree with the second run.

ireland_start.yaml is ireland.yaml with Ireland's published estimates written into the starting-value column (a few lines of re.sub in the appendix).

The first run did not reach the numbers of Ireland. The second run stays at them and reaches a higher log-likelihood (2648.47 vs 2646.66), so it is the better estimate: maximum likelihood means the HIGHEST likelihood.

Machine dependence: our Colab test of the first run stopped elsewhere again (ω ≈ 0.16), with a log-likelihood close to the second run's. Numerical details (the computer's linear-algebra library) change where a search stops on a flat surface. The second run gives 2648.47 everywhere.

Numerical optimizers find local maxima (or stop on flat ground) and report success. "Converged" means the steps became small, not that the answer is global. Always compare runs from different starting points.

## The first search stopped close to its start

| | Steps | $\omega$ | $\rho_\pi$ | $\rho_g$ | Likelihood |
|:----------------------------------------|:------:|:-------:|:-------:|:-------:|:-----------:|
| first search: its start | | 0.200 | 0.300 | 0.200 | |
| first search: where it stopped | 57 | [0.193] | 0.301 | 0.211 | 2646.66 |
| second search: its start (Ireland, 2004) | | 0.0617 | 0.3597 | 0.2536 | |
| second search: where it stopped | 14 | [0.062] | 0.360 | 0.254 | [2648.47] |

- the first search made 57 steps, but these three numbers moved very little
- on a flat hill, no small step is much better. So the search stops, and on another computer it can stop at another place

[The two answers are close to their starts. So start from several places, and compare the likelihoods.]

ireland_start.yaml is ireland.yaml with Ireland's published estimates written into the starting-value column (a few lines of re.sub in the appendix).

The first run did not reach the numbers of Ireland. The second run stays at them and reaches a higher log-likelihood (2648.47 vs 2646.66), so it is the better estimate: maximum likelihood means the HIGHEST likelihood.

Machine dependence: our Colab test of the first run stopped elsewhere again (ω ≈ 0.16), with a log-likelihood close to the second run's. Numerical details (the computer's linear-algebra library) change where a search stops on a flat surface. The second run gives 2648.47 everywhere.

## On a flat hill, many values are almost as good

- For $\omega$ the estimate is [0.062], and the standard error is [0.063]: as large as the estimate
- So the data say little about $\omega$. It is **weakly identified**
- For the reaction of the Fed to inflation, the estimate is 0.36, and the standard error is 0.05: the data say a lot

[**Start from several places.** Keep the highest likelihood.]

[**Read the standard error** next to each estimate.]

The same is true for another parameter, α_x, the weight of the past in the output gap: the estimate is 0.084, and the standard error is 0.12.

Picture the likelihood as a mountain range: a weakly identified parameter is a direction along which the ridge is flat. An optimizer walking uphill reaches the ridge and stops wherever the slope becomes too small to measure.

Habit 3: Prior="Equilibrium" computes the filter's starting variance once, at the starting values, before the search begins. So the likelihood itself depends a little on where you start: one more reason to start near the answer.

Bayesian estimation is the other standard remedy: a prior adds curvature exactly where the likelihood is flat.

## From the second start, our estimates match the ones of Ireland (2004)

[Chart: our maximum likelihood estimates (Snowdrop) with 1.96 standard errors on each side, next to Ireland (2004), Table 1; Appendix H, Section H.11.]

How to read it: left panel, the eight coefficients; right panel, the four shock standard deviations in percent. Blue dots with bars: our estimates and 95 percent intervals. Orange diamonds: Ireland's estimates.

Point at the wide bars of ω and α_x (weakly identified) and at α_π, a dot with no bar at zero.

## Our estimates and the ones of Ireland (2004), number by number

| | $\omega$ | $\alpha_x$ | $\alpha_\pi$ | $\rho_\pi$ | $\rho_g$ | $\rho_x$ | $\rho_a$ | $\rho_e$ | $\sigma_a$ | $\sigma_e$ | $\sigma_z$ | $\sigma_r$ |
|:----------------|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Ireland | 0.0617 | 0.0836 | 0.0001 | 0.3597 | 0.2536 | 0.0347 | 0.9470 | 0.9625 | 0.0405 | 0.0012 | 0.0109 | 0.0031 |
| his error | 0.0634 | 0.1139 | 0.0737 | 0.0469 | 0.0391 | 0.0152 | 0.0250 | 0.0248 | 0.0157 | 0.0003 | 0.0028 | 0.0003 |
| ours | 0.0619 | 0.0836 | 0.0000 | 0.3597 | 0.2536 | 0.0346 | 0.9470 | 0.9626 | 0.0402 | 0.0012 | 0.0109 | 0.0031 |
| our error | 0.0627 | 0.1225 | [0.0000] | 0.0514 | 0.0396 | 0.0157 | 0.0149 | 0.0275 | 0.0093 | 0.0002 | 0.0028 | 0.0004 |

- for $\omega$ and $\alpha_x$, the standard error is as large as the estimate, or larger: in our table, and in his
- one of our errors is exactly 0. This is not good news: see the next slide

The appendix's comparison table (four decimals). The largest difference between the two rows of estimates is 0.0003 (σ_a), and seven of the twelve agree in all four decimals.

Standard errors: close for most; ρ_a and σ_a differ by a third or more. Numerical second derivatives are sensitive to the step size, and Ireland's sample has one more quarter. And α_π: next slide.

## A standard error of exactly zero is a warning

- the estimate of $\alpha_\pi$ is at its **limit**, zero, and the program gives a standard error of [0]
- the standard error comes from the curvature: the program takes a small step to each side of the estimate
- at the limit, one side is closed. So the number has **no meaning**
- Ireland (2004) reports 0.0737 for the same estimate, with another method

[A standard error of zero says that the calculation failed. It does not say that we are sure.]

What it means economically: the data prefer a purely forward-looking Phillips curve (no weight on past inflation). That is itself a finding, but its uncertainty cannot be read off this table.

Bayesian estimation with a prior that puts no mass exactly at zero (a beta prior) moves α_π off the bound; we will see it later in this act.

## The estimates describe a Fed that reacts to inflation and growth

- One point more **inflation** raises the rate by about [0.36] points in the same quarter, and again in the next one, as long as inflation is higher
- One point more **growth** raises it by about [0.25] points. The output gap counts little: 0.03
- The shocks to wishes and to costs are very **persistent**: about 0.95 is left after each quarter
- The weights of the past are small: households and firms look **forward**

Reading the policy rule: if inflation rises by 1 point and stays there, the rate rises by 0.36 points this quarter, and again next quarter, and so on. Over a year that is about 1.4 points: more than one for one, consistent with the Taylor principle and with determinacy.

The persistence of the shocks: much of the slow movement in the data is attributed to slow-moving shocks rather than to slow-moving behavior (small α's). This trade-off between persistence in shocks and in behavior is a recurring theme in DSGE estimation.

## Oil, the Fed, and a quarter from technology

[Chart: Snowdrop, the model at our estimates, with the data (dots); Appendix H, Section H.11. Last point: Ireland (2004), Table 2.]

- **1974, and 1979 to 1980:** shocks to costs (oil)
- **early 1980s:** output far below normal. The Fed fought inflation
- **surprises in growth:** [a quarter] from technology, [more than a third] from policy

[Technology is a part of the cycle in the United States, not all of it.]

Six panels: output growth, inflation, the interest rate (each with the data as dots, matched exactly because there is no measurement error), then the output gap, the preference shock and the cost-push shock, which we never observe.

Point at the cost-push panel in 1974 and 1979–80, and at the output gap in the early 1980s.

A large positive preference shock (strong demand) pushed the other way in the early 1980s.

The variance decomposition is Ireland's, not computed in the appendix: it splits the uncertainty of forecasts of output growth by the shock that causes it. Preference and cost-push shocks explain the rest.

Policy reading: the same data that an RBC economist reads as technology, a New Keynesian model reads as a mix of demand, cost and policy shocks. The model you choose shapes the story you tell, which is why estimated models are compared on their fit (the likelihood) and their plausibility.

Remind the room: the smoother uses all 220 quarters for each estimate, unlike the filter, which uses only data up to each quarter.

Hint for the cost-push shock: it enters the Phillips curve with a minus sign, so an inflationary cost shock is a fall in e_t.

## What the model sees in the history of the United States

[Chart: Snowdrop, the model of Ireland (2004) at our estimates, with the data (dots); Appendix H, Section H.11.]

Six panels: output growth, inflation, the interest rate (each with the data as dots, matched exactly because there is no measurement error), then the output gap, the preference shock and the cost-push shock, which we never observe.

Point at the cost-push panel in 1974 and 1979–80, and at the output gap in the early 1980s.

## Bayesian estimation adds what we believed before

$$\underbrace{\text{posterior}}_{\text{what we say now}} \;\propto\; \underbrace{\text{likelihood}}_{\text{the data}} \;\times\; \underbrace{\text{prior}}_{\text{what we believed before}}$$

- The **prior** comes from other studies or from experience
- It has a center, and an **uncertainty**: how sure are we?
- The posterior is a compromise of the two

[Many central banks estimate their DSGE models in this way.]

The sign ∝ means: proportional to. The posterior is the product of the two, up to a constant that does not change where its top is.

Examples of central banks are on the slide for home in Act I. Do not say yet which side has more weight. The question that follows shows it.

## In logs, the prior is one more term

$$\log p(\theta\mid y)=\underbrace{\log L(\theta)}_{\text{the data}}+\underbrace{\log p(\theta)}_{\text{the prior}}+\text{constant}$$

- $\theta$: the parameter. $y$: the data. $\log L(\theta)$: the likelihood of Act IV, from the Kalman filter
- the **posterior mode** is the value with the highest sum. The search is the same as before, with one more term
- a **beta** prior stays between 0 and 1, so it fits a persistence. From its center $m$ and its uncertainty $s$: $k = m(1-m)/s^2 - 1$, and the shapes are $mk$ and $(1-m)k$

Equation (H.30). "∝" means "proportional to": the constant that makes the posterior integrate to one does not change where its peak is.

The beta's two shape parameters from a mean and a standard deviation: k = 0.25/0.0225 − 1 = 10.11, so both shapes are 5.06. stats.beta.logpdf(x, a, b) in SciPy is the log of its density.

Back to the AR(1) of Act IV, with only 40 observations, and an economist who believes shocks fade fast: prior mean 0.5, s.d. 0.15.

## How strongly does the Fed react?

[Notebook question 7 · 3.5 minutes]

[The data say: one point more inflation raises the interest rate of the United States by 0.36 points in the same quarter. An economist believes 0.50. Both have an uncertainty of 0.05, so the estimate is 0.43.]

1. **Predict.** The economist is now five times surer: 0.01. Is the estimate 0.43, 0.46, or 0.49?
2. **Test.** Run the cell. Then write **0.01** for belief_error, and run it again.
3. **Explain.** The data did not change. What should a study tell you about its estimate?

[**Finished early?** Write **0.2**: an economist who is not sure. Who decides now?]

The estimate is the coefficient of inflation in the policy rule, from the data of 1948 to 2002. Its standard error in the appendix is 0.051, rounded to 0.05 here. The cell uses a short formula for one parameter alone. The full model moves all parameters together.

The next slides give the answer. Collect predictions first.

## The surer side gets the larger weight

| Uncertainty of the belief | 0.20 | 0.05 | 0.01 |
|:-------------------------------------|:-------:|:-------:|:-------:|
| Weight of the belief, 0.50 | 6% | 50% | [96%] |
| Weight of the data, 0.36 | 94% | 50% | 4% |
| Estimate | 0.37 | 0.43 | [0.49] |

[A very sure belief turns the "estimate" into the opinion of the author. So a study must show its priors.]

Compare with the predictions of the room: 0.49. The weights are one divided by the uncertainty squared.

The table uses the short formula of the class notebook for one parameter. In the full model, with a belief of 0.50 and an uncertainty of 0.05, the estimate is about 0.41 (Section H.12), because the other priors and the other parameters move too. So the direction is right, and the exact number needs the full model.

## A sure belief pulls the estimate; without a belief, the data decide

[Small model from equation (H.30) of [Appendix H](https://quarcs-lab.github.io/macro102-site/notebooks/appH-dsge-modeling-with-python.html): its first 40 observations, and beliefs with the center 0.5.]

How to read it: the same chart as before, live. The likelihood (green) never changes. The slider sets the prior's standard deviation; the title reports the posterior mode.

Do live:
1. s.d. 0.15: the appendix's case, mode 0.740.
2. s.d. 0.05: the prior is a spike at 0.5, and the posterior mode falls to 0.565.
3. Flat: the prior is a horizontal line, and the posterior coincides with the likelihood (0.815).

How to read it: ρ on the horizontal axis; densities on the vertical axis (the likelihood is scaled to integrate to one, so all three can share the axis). Dashed gray: prior. Teal: likelihood. Blue: posterior. The thin line marks the truth, 0.9.

The estimate is 0.740: closer to the data than halfway (0.66).

The posterior is also narrower than either the prior or the likelihood alone: two sources of information add up.

This prepares the model of Ireland: ω and α_x were weakly identified (flat likelihood). A prior there will decide the estimate.

## The surer the belief, the more it decides

| Uncertainty of the belief | 0.05 | 0.10 | 0.15 | 0.20 | 0.25 | no belief |
|:-----------------------------|:-----:|:-----:|:-----:|:-----:|:-----:|:-----:|
| Estimate of $\rho$ | [0.565] | 0.670 | 0.740 | 0.780 | 0.805 | [0.815] |

- the belief has its center at 0.5, and the 40 quarters of data alone say 0.815
- a sure belief keeps the estimate close to 0.5
- with more data, the hill gets sharper, and the same belief counts less

[Before you read an estimate, look at the table of the priors.]

0.565 with s.d. 0.05; 0.815 (the maximum likelihood estimate) with a flat prior.

The lesson for reading Bayesian DSGE studies: look at the prior table. A tight prior on a weakly identified parameter turns the "estimate" into the author's assumption.

## For the opening number, the belief decides

| What we use to estimate $\omega$ | Belief, and its uncertainty | Estimate |
|:-----------------------------------|:----------------------:|:------------:|
| the data alone | | [0.062] |
| the data, and a loose belief | 0.20, ± 0.10 | [0.094] |
| the data, and a sure belief | 0.20, ± 0.02 | [0.155] |

- The data say little about $\omega$, so the belief has a large weight
- The sure belief stands in the file of the program, **without a reason**

[Where the data are silent, the prior speaks.]

The answer to a question that many students have: does a long sample not make the prior unimportant? Only where the hill of the likelihood is sharp. On a flat hill, the prior counts even with 220 quarters.

The "prior washes out" result is true for parameters the data identify well (the shock standard deviations here). For weakly identified parameters, more data of the same kind may help little, because the ridge stays flat.

Fernández-Villaverde and Guerrón-Quintana (2021) discuss identification problems in estimated DSGE models.

## The estimate with the priors of the file needs one line

| | $\omega$ | $\alpha_x$ | $\rho_\pi$ | $\rho_g$ | $\rho_x$ | $\sigma_a$ |
|:-------------------------------|:---:|:---:|:---:|:---:|:---:|:---:|
| prior: center | 0.20 | 0.10 | 0.30 | 0.30 | 0.25 | 0.03 |
| prior: uncertainty | 0.02 | 0.05 | 0.10 | 0.10 | 0.0625 | 1.80 |
| the data alone | 0.062 | 0.084 | 0.360 | 0.254 | 0.035 | 0.040 |
| the data and the prior | [0.155] | 0.110 | 0.348 | 0.276 | 0.070 | [0.025] |

[Six of the twelve parameters. The one with the weak data and the sure prior, $\omega$, moves most.]

estimate_Posterior=True maximizes log-likelihood plus log-prior, starting from the same values as the maximum likelihood run. Six of the twelve parameters shown; the appendix prints all of them, with posterior standard errors.

The value of the objective at the mode is 2640.56 (log-likelihood plus log-prior). It is not comparable with the maximum likelihood value, because it includes the prior densities.

## The priors of the file: twelve normal curves

[Chart: prior (area), maximum likelihood (dashed), posterior mode (line); Snowdrop, Appendix H, Section H.12.]

Twelve panels, one per parameter. Shaded: the prior density as estimate() evaluates it. Dashed rust: maximum likelihood estimate. Solid blue: posterior mode.

Snowdrop draws prior-versus-posterior charts only for MCMC, so the appendix draws these from Snowdrop's own pdf function.

Point at ω (the posterior mode sits deep inside a narrow prior, far from the ML line), at α_π (a prior squeezed at zero) and at σ_a (a prior so wide it looks flat).

## A narrow prior decides, and a flat one says nothing

| Parameter | Prior in the file | The data alone | With the prior |
|:-----------------------|:----------------------------------|:---------------:|:---------------:|
| $\omega$ | center 0.2, very narrow (0.02) | 0.062 | [0.155] |
| $\alpha_\pi$ | center 0.000005, almost a point | 0.000 | 0.000 |
| $\sigma_a$ | center 0.03, almost flat (1.8) | 0.040 | [0.025] |

- $\alpha_\pi$ cannot move: the prior fixed it at zero before the data came
- the prior of $\sigma_a$ is flat, but the estimate moves. It follows $\omega$: the two work together in the model

[Some priors of the file are very narrow, and some are very wide. The file gives no reason.]

The number ω moves most, as expected.

Normal priors also put probability on negative values and, for persistence parameters, on values above one, which the model rules out (the bounds then cut the distribution off). The next slides replace them with the shapes DSGE studies usually use.

## Match the shape of the prior to the range of the parameter

| Parameters | Range | Usual prior | Our center and uncertainty |
|:-------------------------------|:----------------|:----------------|:--------------------------------------------|
| $\omega$ | 0 to 1 | **beta** | 0.2 and 0.1 |
| $\alpha_x$, $\alpha_\pi$ | 0 to 1 | **beta** | 0.1 and 0.05 |
| $\rho_a$, $\rho_e$ | 0 to 1 | **beta** | 0.85 and 0.1 |
| $\rho_\pi$, $\rho_g$; $\rho_x$ | positive | **gamma** | 0.3 and 0.1; 0.1 and 0.05 |
| $\sigma_a$, $\sigma_e$, $\sigma_z$, $\sigma_r$ | positive | **inverse gamma** | both the same: 0.03, 0.002, 0.01, 0.003 |

[For $\omega$, the center is 0.2 as in the file, but the prior is five times wider. Now the data have a voice.]

This is the convention of Smets and Wouters (2007) and most Bayesian DSGE studies: beta for parameters between 0 and 1, gamma for positive coefficients, inverse gamma for standard deviations (it has a long right tail, so large shocks are not ruled out).

The set builds on the one in Snowdrop's own file distributions.py.

## From a center and an uncertainty to a prior in the file

- **beta:** $k = m(1-m)/s^2 - 1$, and the shapes are $mk$ and $(1-m)k$
- **gamma:** shape $m^2/s^2$, and scale $s^2/m$
- **inverse gamma:** use `inv_gamma1_pdf`, as in Dynare

[Careful: `inv_gamma_pdf` and `inv_gamma2_pdf` build a prior with the wrong mean. Draw every prior that you use.]

Snowdrop takes the mean and standard deviation from the file and computes each distribution's own parameters. Example: the gamma prior for ρ_π with mean 0.3 and s.d. 0.1 has shape 9 and scale 0.033.

The fifth gap from Act I: two of the three inverse-gamma variants mis-handle their inputs, so a prior written as "mean 0.03" is not centred there. The chart on the next slides (plotting each prior from Snowdrop's own density function) is how to catch it.

One more detail: a beta prior has almost no density at zero, so α_π starts at 0.05 instead of its ML value 0. The appendix writes the twelve lines into ireland_conventional.yaml.

## The usual priors: each in the range of its parameter

[Chart: prior (area), maximum likelihood (dashed), posterior mode (line); Snowdrop, Appendix H, Section H.12.]

The same layout as before. Now every prior lives on the parameter's own range: the betas between 0 and 1, gammas and inverse gammas on positive values, with long right tails.

Point at ω (the posterior mode lands between the ML line and the prior's peak) and α_π (no longer at zero).

## Who decided, the data or the prior?

| | $\omega$ | $\alpha_x$ | $\alpha_\pi$ | $\rho_\pi$ | $\rho_g$ | $\rho_x$ | $\rho_a$ | $\rho_e$ | $\sigma_a$ | $\sigma_e$ | $\sigma_z$ | $\sigma_r$ |
|------------------------------|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| maximum likelihood | 0.062 | 0.084 | 0.000 | 0.360 | 0.254 | 0.035 | 0.947 | 0.963 | 0.040 | 0.0012 | 0.011 | 0.0031 |
| posterior, priors of the file | 0.155 | 0.110 | 0.000 | 0.348 | 0.276 | 0.070 | 0.925 | 0.963 | 0.025 | 0.0009 | 0.012 | 0.0034 |
| posterior, usual priors | [0.094] | 0.078 | [0.031] | 0.353 | 0.262 | 0.039 | 0.930 | 0.955 | 0.031 | 0.0012 | 0.011 | 0.0032 |
| uncertainty after / before | 0.50 | [0.88] | 0.38 | 0.40 | 0.37 | 0.24 | 0.17 | 0.24 | 0.19 | [0.10] | 0.21 | 0.11 |

[Last row: a small number means that the data taught us a lot. A number near 1 means that the data said little, and the prior decided.]

The last row compares the uncertainty after seeing the data (the posterior standard error, conventional priors) with the uncertainty before (the prior standard deviation).

ω lands at 0.094, between the ML estimate (0.062) and the prior mean (0.2); α_π moves off its bound to 0.031.

## Three lessons from the last row

- **the data speak:** the reaction of the Fed to inflation and to growth moves very little. For the persistence of the shocks and their size, a quarter or less of the uncertainty is left
- **the data are silent:** for $\alpha_x$, the ratio is [0.88]. We know almost as little as before
- **one prior moves another number:** the prior of the file pushes $\omega$ up, and $\sigma_a$ falls from 0.040 to 0.025. The data fix only the two **together**

[Always show the priors, and compare the result with them. A careless prior can look like a finding.]

Ratios 0.10–0.24 for the persistence parameters and the shock standard deviations.

Spillovers: ω and σ_a both shape how preference shocks enter the model (through the IS curve and the output gap), so the likelihood constrains a combination of them. Push one with a prior and the other adjusts to keep the fit.

The appendix's Your turn for H.12: a tight gamma prior on ρ_π (mean 0.5, s.d. 0.05) pulls ρ_π from about 0.35 to about 0.41, halfway to the prior mean, with a posterior standard error of about 0.03: prior and data both carry information.

## Act V in one table: estimating a DSGE model

| Idea | Formula or rule | In Snowdrop |
|:--------------------------|:------------------------------------------------------|:---------------------------------------------|
| Read the model | solver, filter, smoother, and data | `load_model(..., measurement_file_path=DATA)` |
| Maximum likelihood | the values with the highest $\log L(\theta)$ | `estimate(model, estimate_ML=True)` |
| Several starts | keep the run with the highest likelihood | first values in `estimated_parameters` |
| At a limit | the standard error has no meaning | |
| Bayes | $\log p(\theta\mid y) = \log L(\theta) + \log p(\theta) + c$ | `estimate(model, estimate_Posterior=True)` |
| Beta prior | $k = m(1-m)/s^2 - 1$; shapes $mk$, $(1-m)k$ | `beta_pdf, m, s` |
| Gamma prior | shape $m^2/s^2$, scale $s^2/m$ | `gamma_pdf, m, s` |
| Inverse gamma prior | the version of Dynare | `inv_gamma1_pdf, m, s` |
| Who decided? | uncertainty after / before: small = the data, near 1 = the prior | compare the tables |

A summary to photograph. Quick check: "Two runs give different estimates. Which do you report?" (The one with the higher log-likelihood, after trying more starting points.) "What does a ratio of 0.88 tell you?" (The data said almost nothing; the prior decided.)

## Going further: the whole posterior, and history shock by shock

### Draw the whole posterior (MCMC)
- the program draws many values from the whole hill: the sampler **emcee** (Goodman and Weare, 2010)
- `SamplingMethod="emcee"`, then `estimate(..., sample=True)`
- it can take **hours**

### Tell history shock by shock
- `estimate` also gives the hidden **shocks** of each quarter
- how much of the recession of 1980 to 1982 came from **policy**?
- start with `kalman_filter` and `plotDecomposition(..., isKF=True)`

Both are left out of the appendix on purpose: they are the natural next steps.

MCMC draws a sequence of parameter values whose distribution approaches the posterior; with Plot=True Snowdrop draws prior and posterior densities and a corner plot of the draws. Herbst and Schorfheide (2016) explain how to check convergence and how many draws are enough.

A historical decomposition is the contribution chart of Act III applied to the data: each quarter's output growth split into the parts due to each shock.

## Larger models wait in the package

| File, in the folder `supplements` | What it is |
|:----------------------------------------------|:-----------------------------------------------------------------|
| `models/COVID19/ert_model.yaml` | the epidemic model of the paper, with 64 equations |
| `models/COVID19/sw_model.yaml` | Smets and Wouters (2007): the responses of Chapter 15 |
| `models/COVID19/gsw_model.yaml` | a model of Galí, Smets, and Wouters for the lockdowns |
| `models/MPAF/model.mod`, `model.yaml` | a model of the IMF for forecasts, for Dynare and for Snowdrop |
| `docs/UserGuide.pdf` | every option, explained |
| `docs/NumericalAlgorithms.pdf` | the methods to solve and to filter |

[Read the file of a large model first. Then simulate it with the tools of Act III.]

The paper's epidemic model runs from snowdrop/src/epidemic/ert.py with its data in supplements/data/COVID19. importModel also reads Dynare (.mod) and IRIS model files, so models from the literature can be tried without rewriting them.

## The model of Ireland with the data of today, in five steps

1. Take `GDPC1`, `CNP16OV`, `GDPDEF`, and `TB3MS` from FRED (Appendix B)
2. Turn the monthly series into averages of each quarter
3. Compute the growth of output per person and inflation (differences of logs). Divide the yearly interest rate by 400
4. Subtract the averages, and save `Date`, `obs_g`, `obs_pie`, `obs_r` as a CSV file
5. Change `range` and `filter_range` in the model file, and give the new file as `measurement_file_path`

[Two warnings: the interest rate was stuck at zero from 2009 to 2015, and the quarters of the pandemic are far from normal.]

A good term project: compare the estimates for 1948–2002 with those for a sample that ends in 2008 or 2019, and discuss which parameters move. The zero lower bound and the 2020 outliers are exactly the "big nonlinear events" where Act III said linear methods struggle.

## Common errors, part 1: files and simulations

| What you see | Why | What to do |
|:--------------------------------------------|:------------------------------------------------|:-------------------------------------------|
| `No module named 'snowdrop'` | Colab forgets packages after a restart | run the first cell again |
| pip tries to build NumPy 1.26, and fails | the first cell has no `--no-deps` | copy the line of Section H.3 |
| `FileNotFoundError` for a file that you wrote | Snowdrop moved Python into its own folder | `os.chdir(WORK)` |
| a variable `pi` gives strange results | for the program, it is the number 3.14159 | another name, such as `infl` |
| `run(..., irf=True)` fails | it does not work for nonlinear models yet | simulate with and without the shock |
| the model moves without a shock | it does not start at rest | take the steady state from the formula |
| random histories look too smooth | the households know all future shocks | `anticipate=False` |
| a good path that is wrong | ABLR leaves out planned changes | `checkSolution`; use LBJ |

The appendix's table of common errors, first half. Each row was met while building the appendix. Students who run the appendix can keep this slide open.

## Common errors, part 2: the estimation

| What you see | Why | What to do |
|:--------------------------------------------|:------------------------------------------------|:-------------------------------------------|
| strange estimates, or "Model calibration failed" | the filter cannot estimate, or a start is outside its limits | `Filter="Durbin_Koopman"`; check the limits |
| `'NoneType' object is not subscriptable` | there is no smoother | `Smoother="Durbin_Koopman"` |
| the second estimation shows `std_` twice | Snowdrop keeps an old list | use our helper `estimate`; read the model again |
| the estimates change from run to run | the hill is flat | several starts; the highest likelihood |
| a prior with the wrong mean | two inverse gamma priors have a mistake | `inv_gamma1_pdf`; draw every prior |
| `algorithm="..."` changes nothing | for standard errors, Snowdrop always takes L-BFGS-B | nothing |

[Every error on these two slides happened when the appendix was written.]

Second half of the appendix's table. The last row is a quirk, not an error: the option is accepted and ignored.

## Why learn DSGE models if they missed the crisis of 2008?

[A skeptic: "Before 2008, the models of central banks had no banks and no financial crises. We learn to be wrong with precision."]

[Reply: the criticism is fair, and economists disagree on how far it goes. New models have financial problems (Christiano, Eichenbaum, and Trabandt, 2018). Critics say that the core still fails (Stiglitz, 2018). Others keep DSGE models as one tool among several (Blanchard, 2018). A model that we test shows us where it is wrong.]

Present both sides fairly; this is a live debate among macroeconomists, and the policy students should know it.

- Christiano, Eichenbaum and Trabandt (2018, Journal of Economic Perspectives) defend DSGE models and describe how post-crisis models added financial frictions, the zero lower bound and heterogeneity.
- Stiglitz (2018, Oxford Review of Economic Policy) argues that the core assumptions (rational expectations, representative agents, the focus on small shocks around a steady state) are what failed.
- Blanchard (2018, same issue) argues for several classes of models side by side: foundational, DSGE, policy, toy and forecasting models.
- Lindé (2018, same issue) argues DSGE models remain useful for policy analysis, provided they are extended with financial frictions and nonlinearities.

Connect to the deck: Act III showed where linear methods fail (big shocks), and Act V showed where data are silent (flat ridges). Knowing the tools is what lets you see those limits.

## Two minutes about one country

[Notebook question 8 · to present after class · 4 minutes]

[When productivity falls in one country, how long does it last, and does output fall with it? Tell the story with one graph and one number.]

1. **Choose.** Take one country, and write what you expect: does a shock last longer there than in the United States, or shorter?
2. **Look.** Write its name in the first line, and run the three cells one after another.
3. **Prepare.** Keep one graph. Write the fact, the number, and one event of the country that this model does not explain.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. The number rho in the first table is the persistence, and the United States has 0.795. 120 countries work. Some others, such as Vietnam, Pakistan, and Uganda, have no productivity data: then students choose another country.

This question has no answer in the slides. Every student brings a different one.

## Back to 0.19 and 0.06

| Number | Where it comes from | Report it? |
|:----------|:------------------------------------------------|:--------------------------------------|
| 0.19 | a search that stopped before the top | no |
| 0.06 | the highest point that we found, with the data alone | [yes, with its error of 0.06] |
| 0.09 to 0.16 | the data and a belief | only with the belief |

[The same data gave two answers, because the hill is almost flat: the data say little about this number.]

[We know it because we checked: a second start, the likelihood, the standard error, and the published number.]

Go back to the answers on the board from the first slide. Ask again: which number do you report?

The numbers: 0.193 and 0.062 from the two starts, with likelihoods of 2646.66 and 2648.47 in logs. The standard error of the second one is 0.063. With a loose prior the estimate is 0.094, and with the narrow prior of the file 0.155.

So the honest report has three parts: the estimate 0.06, its standard error, and the sentence that the data say little about ω. The first number is only the place where a search stopped. In a test in Colab, the first run stopped at 0.16 with the same likelihood to two decimals (Section H.11). So even the top is not one point: it is a flat ridge.

The policy numbers of the same model, such as the reaction of the Fed to inflation, are much surer. A model can be good for one question and silent on another.

## What to remember from this appendix

- A **DSGE model** is a list of equations from choices, markets, shocks, and policy rules
- To **solve** it is to find what people do today. Many paths fit, and we need the one that stays
- **Simulate**, and then check: a known answer, the errors in the equations, a second method
- The **Kalman filter** turns the model into a likelihood. The top is the estimate, and the width is the uncertainty
- **Priors** decide where the data are silent. A study must show them

One takeaway per act, in the order of the mind map's branches. Ask students which one surprised them most.

The thesis of the appendix and of the mind map: solve for the one stable path, let the data speak through the filter, let priors speak only where the data are silent, and check every result.

The habit that runs through the appendix: check every result, against a case you can solve by hand, against the residuals of the equations, against a second starting point, against the published numbers. Research software is powerful, and like any tool it is only as reliable as the checks you run on it.

##

Walk the five branches in a minute each, clockwise from the top left: Ideas and tools; Simulating three models; From model to data; Estimating Ireland (bottom); Solving with expectations. End with the thesis: solve for the one stable path, let the data speak through the filter, let priors speak only where the data are silent, and check every result.

## Sources: figures, data and software

- **Charts by hand (the curved term; impulse responses; small and large shocks; the hill of the likelihood).** Our computations in [Appendix H](https://quarcs-lab.github.io/macro102-site/notebooks/appH-dsge-modeling-with-python.html), Sections H.7, H.8, and H.10.
- **Snowdrop's charts (AS/AD events 1–3; RBC after a technology shock; ten random histories; Ireland's smoothed variables).** Snowdrop's `plot`, restyled in the book's colors; Appendix H, Sections H.6, H.8, H.11.
- **Replication of the paper's Fig. 1.** Snowdrop's `plotDecomposition`; Goumilevski and Otterson (2025), Fig. 1; Appendix H, Section H.7.
- **Ireland's data.** U.S. per-capita real GDP growth, GDP-deflator inflation and the three-month Treasury bill rate, 1948Q1–2002Q4, from Ireland (2004), as shipped with Snowdrop (`supplements/data/gpr_1948.csv`).
- **Estimates and priors charts.** Our maximum likelihood and posterior-mode estimates with Snowdrop; Ireland (2004), Table 1; priors from Snowdrop's `pdf`; Appendix H, Sections H.11–H.12.
- **Live mini-models (six).** Built for this deck from equations (H.1)–(H.4), (H.7)–(H.10), (H.17)–(H.22) and (H.30) of Appendix H, with its parameters and random seeds; they reproduce the printed numbers of the appendix.
- **Software.** Snowdrop, commit 47a63b2 of 3 October 2026, [github.com/gumilevskij/Framework](https://github.com/gumilevskij/Framework) (GNU GPL); model files `JLMP98.yaml`, `RBC.yaml`, `RBC1.yaml`, `Ireland2004.yaml`. The class notebook uses pymacro102, with productivity from the Penn World Table 11.0 (Feenstra, Inklaar, and Timmer, 2015).
- **Book appendix.** [Intermediate Macroeconomics: An Interactive Python Approach, Appendix H: DSGE Modeling with Python](https://quarcs-lab.github.io/macro102-site/notebooks/appH-dsge-modeling-with-python.html).

## Sources: research cited (A–H)

- Blanchard, O. (2018). On the future of macroeconomic models. *Oxford Review of Economic Policy* 34(1–2), 43–54.
- Blanchard, O. J., and Kahn, C. M. (1980). The solution of linear difference models under rational expectations. *Econometrica* 48(5), 1305–1311.
- Burgess, S., et al. (2013). The Bank of England's forecasting platform: COMPASS, MAPS, EASE and the suite of models. Bank of England Working Paper 471.
- Christiano, L. J., Eichenbaum, M. S., and Trabandt, M. (2018). On DSGE models. *Journal of Economic Perspectives* 32(3), 113–140.
- Christoffel, K., Coenen, G., and Warne, A. (2008). The New Area-Wide Model of the euro area. ECB Working Paper 944.
- Clarida, R., Galí, J., and Gertler, M. (2000). Monetary policy rules and macroeconomic stability. *Quarterly Journal of Economics* 115(1), 147–180.
- Del Negro, M., et al. (2013). The FRBNY DSGE model. Federal Reserve Bank of New York Staff Report 647.
- Durbin, J., and Koopman, S. J. (2012). *Time Series Analysis by State Space Methods*, 2nd ed. Oxford University Press.
- Eichenbaum, M., Rebelo, S., and Trabandt, M. (2021). The macroeconomics of epidemics. *Review of Financial Studies* 34(11), 5149–5187.
- Fernández-Villaverde, J., and Guerrón-Quintana, P. A. (2021). Estimating DSGE models: recent advances and future challenges. *Annual Review of Economics* 13, 229–252.
- Frisch, R. (1933). Propagation problems and impulse problems in dynamic economics. In *Economic Essays in Honour of Gustav Cassel*. Allen and Unwin.
- Galí, J. (2015). *Monetary Policy, Inflation, and the Business Cycle*, 2nd ed. Princeton University Press.
- Goodman, J., and Weare, J. (2010). Ensemble samplers with affine invariance. *Communications in Applied Mathematics and Computational Science* 5(1), 65–80.
- Goumilevski, A., and Otterson, J. (2025). Snowdrop: Python package for DSGE modeling. *Journal of Open Source Software* 10(112), 8197. [doi:10.21105/joss.08197](https://doi.org/10.21105/joss.08197)
- Hamilton, J. D. (1994). *Time Series Analysis*. Princeton University Press.
- Herbst, E. P., and Schorfheide, F. (2016). *Bayesian Estimation of DSGE Models*. Princeton University Press.

## Sources: research cited (I–Z)

- Ireland, P. N. (2004). Technology shocks in the New Keynesian model. *Review of Economics and Statistics* 86(4), 923–936.
- Juillard, M., Laxton, D., McAdam, P., and Pioro, H. (1998). An algorithm competition: first-order iterations versus Newton-based techniques. *Journal of Economic Dynamics and Control* 22(8–9), 1291–1318.
- Klein, P. (2000). Using the generalized Schur form to solve a multivariate linear rational expectations model. *Journal of Economic Dynamics and Control* 24(10), 1405–1423.
- Kumhof, M., Laxton, D., Muir, D., and Mursula, S. (2010). The Global Integrated Monetary and Fiscal Model (GIMF): theoretical structure. IMF Working Paper 10/34.
- Laxton, D., Meredith, G., and Rose, D. (1995). Asymmetric effects of economic activity on inflation: evidence and policy implications. *IMF Staff Papers* 42(2), 344–374.
- Lindé, J. (2018). DSGE models: still useful in policy analysis? *Oxford Review of Economic Policy* 34(1–2), 269–286.
- Lucas, R. E. (1976). Econometric policy evaluation: a critique. *Carnegie-Rochester Conference Series on Public Policy* 1, 19–46.
- Smets, F., and Wouters, R. (2007). Shocks and frictions in US business cycles: a Bayesian DSGE approach. *American Economic Review* 97(3), 586–606.
- Stiglitz, J. E. (2018). Where modern macroeconomics went wrong. *Oxford Review of Economic Policy* 34(1–2), 70–106.
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton (Chapters 12, 13, 15–17, which this appendix builds on).

## Three questions that the book answers

1. A shock to technology lasts longer: 0.95 is left each quarter, and not 0.8. Do households consume more at once, or less? (Your turn, Section H.8)
2. A strong belief about one parameter of the Fed: which other estimates of the model move with it? (Your turn, Section H.12)
3. What do you need to estimate the model with the data of today? (Section H.13)

[Read and run Appendix H online](https://quarcs-lab.github.io/macro102-site/notebooks/appH-dsge-modeling-with-python.html). The sections have the code and hints.

Leave this slide on the screen at the end. Students who want to go on choose one of the three questions. The first two are exercises of the appendix with an answer, and the third one is a project with five steps.
