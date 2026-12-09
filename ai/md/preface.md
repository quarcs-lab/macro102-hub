
# Preface {.unnumbered}

**Welcome to *Data Science and Macroeconomic Models*!** This is an interactive, AI-powered Python book on
intermediate macroeconomics. It brings real economic data and macroeconomic models together, with Python code you
can run and change and an AI assistant to help you along the way. Its aim is that you *do* macroeconomics, not only
read about it: you find the big facts in the data yourself, and then you build, operate and question the models
behind them.

[Listen to the podcast on Spotify](https://open.spotify.com/show/5MpdN8gos8te393uEr4ooK){target="_blank" rel="noopener noreferrer"}

Macroeconomics begins with facts. How fast have living standards risen? Why are some countries so much richer than
others? How do output, unemployment and inflation move when the economy turns down? We need answers from the data
before we can build a model. Models are our best attempt to explain the facts, and the facts tell us which models
deserve our attention. My hope is simple: by the end of this book, you will be as comfortable asking the data a
question as you are drawing a diagram, and you will enjoy doing both.

## Why this book

The book rests on three pillars:

1. **Data science: find the facts.** You download, plot and explore real macroeconomic data, and you decide for
   yourself what pattern the data show.
2. **Macroeconomic models: explain the facts.** You move sliders, change parameters and edit the Python code of
   each model, and you check how well it accounts for the facts you found.
3. **AI-powered learning: learn faster, and check everything.** An AI assistant helps you write and understand the
   code, and AI-drawn mind maps, lecture slides and podcasts give you the big picture of every chapter.

Each chapter is an interactive notebook. You can read it on this website or run it in Google Colab, with nothing
to install.

## Stylized facts: where models begin

A **stylized fact** is a broad pattern in the data that holds across many countries or over long periods. It is
"stylized" because it leaves out details and exceptions. Not every year or every country fits it exactly, but the
pattern is strong enough that a good theory should explain it.

The term comes from the economist Nicholas Kaldor. In Kaldor (1961), he argued that theory should start from a
summary of the facts, not from convenient assumptions. He then listed six stylized facts of economic growth:

1. Output per worker grows at a roughly constant rate over long periods.
2. Capital per worker also grows over time.
3. The rate of return on capital is roughly constant.
4. The ratio of capital to output is roughly constant.
5. The shares of labor and capital in national income are roughly constant.
6. The growth rate of output per worker differs widely across countries.

These six facts set the agenda for growth theory. With technological progress, the Solow model (Chapters 5 and 6)
reproduces the first five. The sixth raised a new question, why countries differ so much, which Chapters 3 to 6
take up.

Stylized facts are not carved in stone. They summarize the data, so new data can revise them. Take labor's share
of income, long described as "about two-thirds." Jones (2024, Chapter 2) notes that it has drifted down since
around 1970. In the Chapter 2 notebook, you check this yourself with the latest U.S. national accounts. Labor
earned 0.65 of income on average from 1950 to 2025, close to two-thirds, but its share has been below 0.60 since
2022. Is the old fact still a fact? The data alone do not settle it, but they tell you exactly which question to ask.

## Pillar 1: From data to facts

Jones (2024) gives data a central role. Its chapters are full of figures of real economies, and its models are
judged by how well they explain what those figures show. This book takes one more step. Instead of reading the
facts from a printed figure, you **derive them yourself**.

Every data figure in this book is interactive. Each one is built from public data, usually updated to the latest
available year. You can:

- **Explore the figures.** Hover over any point to read its value, zoom into a period, or press *play* to watch
  countries move over time.
- **Change the question.** Switch countries, years and variables with simple widgets or a one-line change in the
  code. Does the fact you see for the United States also hold for Japan, Brazil or Nigeria? Does it survive if the
  sample starts in 1990 instead of 1960?
- **Check the numbers.** Many figures end with a *Key numbers* cell that computes, in a few lines of code, the
  numbers behind the fact: a growth rate, a ratio, a gap between two countries.
- **Use the Data Apps.** Every chapter has a code-free *Data Apps* page that collects its interactive data charts
  in one place, each with a one-line hint and its sources.
- **Get fresh data.** [Appendix B](https://quarcs-lab.github.io/macro102-site/notebooks/appB-accessing-macroeconomic-data-with-python.ipynb) shows how to
  download data directly from FRED, the World Bank, the IMF, the ECB, Eurostat, the OECD, the Penn World Table, the
  Maddison Project and Our World in Data. Your facts can be as current as the data.
- **Snapshot a country's long run.** The [PWT Snapshots](https://quarcs-lab.github.io/macro102-site/apps/pwt-snapshots.html) put twelve interactive charts of
  any of 185 countries on one page, from the Penn World Table: GDP per capita and its growth, investment, human
  capital, productivity, trade and prices since 1950. Compare up to five countries, measured against a benchmark
  country or the world average.
- **Snapshot a country's short run.** The [WEO Snapshots](https://quarcs-lab.github.io/macro102-site/apps/weo-snapshots.html) do the same for business cycles
  and economic policy, from the IMF's *World Economic Outlook*: growth, inflation, unemployment, the output gap,
  government budgets and debt, and the current account of 197 countries and 12 country groups since 1980, with the
  IMF's projections for the coming years.
- **Snapshot a country's whole history.** The [GMD Snapshots](https://quarcs-lab.github.io/macro102-site/apps/gmd-snapshots.html) cover each economy over
  its whole recorded history, from the Global Macro Database: sixteen charts of output and growth, inflation,
  interest rates and money, exchange rates, spending, trade, government budgets and debt, and house prices of 239
  countries, back to the 1700s and earlier for some, with the GMD's projections. Under every chart of the three
  pages is the Python code that rebuilds it in Colab.

The aim is not to replace the facts in Jones (2024). It is to make you comfortable asking the data a question and
judging the answer, which is what macroeconomists do every day.

## Pillar 2: From facts to models

Once you have a fact, you want to know why it holds. That is the job of a model. The models in this book follow
those in Jones (2024):

- **The long run:** the production model, the Solow model and the Romer model of ideas.
  [Appendix D](https://quarcs-lab.github.io/macro102-site/notebooks/appD-growth-and-development-accounting.ipynb) takes them to the Penn World Table: growth
  accounting splits each economy's GDP growth into capital, labor and TFP, and development accounting splits its
  income gap with the United States the same way, for any economies you choose.
  [Appendix E](https://quarcs-lab.github.io/macro102-site/notebooks/appE-growth-and-convergence-across-countries.ipynb) asks whether poor countries catch up: it
  derives the speed of convergence from the Solow model and measures β- and σ-convergence across 84 countries
  since 1960. [Appendix F](https://quarcs-lab.github.io/macro102-site/notebooks/appF-augmented-solow-growth-model.ipynb) adds human capital to the Solow model and
  replicates Mankiw, Romer and Weil (1992): saving, schooling and population growth explain most of the income
  differences across countries, then and with the Penn World Table 11.0.
  [Appendix G](https://quarcs-lab.github.io/macro102-site/notebooks/appG-growth-and-institutions.ipynb) asks where the productivity gaps come from: it
  replicates Acemoglu, Johnson and Robinson (2001), who use the mortality of early European settlers as an
  instrument to estimate the effect of institutions on income, with pyfixest and linearmodels.
- **The short run:** the IS curve, monetary policy, the Phillips curve and the AS/AD framework.
- **Applications:** consumption, investment, government budgets, trade and exchange rates.
- **The frontier:** the dynamic stochastic general equilibrium (DSGE) models of Chapter 15, which central banks use
  for policy analysis and forecasting. [Appendix H](https://quarcs-lab.github.io/macro102-site/notebooks/appH-dsge-modeling-with-python.ipynb) shows how to
  write them, solve them with rational expectations and estimate them, with Snowdrop, a free Python package
  developed at the IMF. [Appendix I](https://quarcs-lab.github.io/macro102-site/notebooks/appI-the-dsge-model-of-smets-and-wouters.ipynb) is the advanced
  version of Chapter 15: it solves the estimated Smets–Wouters model and recomputes the chapter's impulse responses.

Each chapter builds its main model in the same way. Its **Model overview** starts from a running example,
**Islandia**, a small imaginary island country that appears in every chapter, and works from the assumptions to the
solution and the predictions, with short questions to check your understanding along the way. Then **Model in code**
writes the key results as Python functions and checks them with numbers.

Here, however, you can **operate** every model:

- **On this website**, each model figure of the chapters has a slider. Move it to see how the outcome changes with a
  parameter.
- **In the Model Apps**, a code-free page in most chapters collects the chapter's interactive model figures, each
  with its key equations, a hint and a short takeaway.
- **In Colab**, each model figure has live sliders and buttons that solve the model again as you move them.
- **In the code**, each model is a few lines of plain Python, right next to its figure. Change a parameter, add a
  shock or replace an equation, and see what happens. This is where you can go beyond the textbook.

Then you close the loop by putting the model next to the data. Which facts does the model explain? Which does it
miss? A model that misses an important fact is not a failure; it is the reason for the next chapter. For example,
the Solow model explains much of why some countries are rich and others poor. On its own, however, it cannot
explain why growth continues decade after decade. The economics of ideas in Chapter 6 fills that gap.

The chapters compare models with data by eye. Appendix H takes the last step that research takes: it
**estimates** a model. The data choose the parameter values that make them most likely, by maximum likelihood or by
Bayesian methods, and the estimation shows which parameters the data can pin down and which they cannot. There you
estimate Ireland's (2004) New Keynesian model on U.S. data from 1948 to 2002 and reproduce its published estimates.

## Pillar 3: AI-powered learning

AI tools are changing how we learn, write code and do research. This book puts them to work for you in three ways:

- **An AI assistant at your side.** Colab includes Gemini, an AI assistant that can explain a line of code, fix an
  error or write a new plot from a plain-language request. Other assistants, such as Claude or ChatGPT, work just as
  well. Ask one to explain a model's equations in plain words, to suggest another country to compare, or to turn
  your own idea into code.
  [Section A.5](https://quarcs-lab.github.io/macro102-site/notebooks/appA-google-colab-and-ai-powered-python.ipynb#a.5-ai-powered-coding-in-colab) of
  Appendix A shows how to use Colab's AI tools, how to write good prompts and how to check the answers.
- **AI-drawn mind maps.** Every chapter and appendix opens with a mind map: a hand-drawn visual summary of its
  questions, its facts and its models. The maps were drawn with AI image generation, and I checked every label,
  equation and number on them against the chapter. Look at the map before you start a chapter, and come back to it
  when you finish.
- **Lecture slides.** Every chapter and appendix has a lecture deck, made with AI assistance from the chapter
  itself, with live charts you can hover over and play with. The *Open Lecture Slides* badge at the top of each
  chapter opens it.
- **AI podcasts.** Every chapter has a podcast of about 20 minutes: a conversation between two AI voices, a curious
  host and an economist, that walks through the chapter's mind map in plain words. The *Listen AI Podcast* button
  under the chapter's badges opens a player where you can jump to a section, change the speed and read the
  transcript as you listen. The episodes are also on
  [Spotify](https://open.spotify.com/show/5MpdN8gos8te393uEr4ooK), and in Japanese on a separate show.

**Use AI, but check it.** An AI assistant can write code that runs and still answers the wrong question. Read what
it writes, run it, and compare the result with what you know. Treat it as a fast and tireless study partner, not
as an oracle.

**How AI helped build this book.** I wrote this book with the help of AI tools, and I want to be open about it.
Claude (Anthropic) helped me write the code, the text, the lecture slides and the podcast scripts. Codex (OpenAI)
drew the mind maps. Gemini (Google) is the assistant built into Colab, where every notebook runs, and its
text-to-speech voices read the podcasts. I checked every result: the code is
run and tested, the numbers are computed from the data, and every figure names its sources.

> **Key resources for learning**
>
> **This book**
>
> - **The website**, <https://quarcs-lab.github.io/macro102-site/>: every chapter, with its interactive figures and
>   model sliders, and the PWT, WEO and GMD Snapshots in the sidebar.
> - **The companion site**, <https://quarcs-lab.github.io/macro102-hub/>: the whole book at a glance (its home page
>   also in Spanish and Japanese), with every chapter's question, mind map and podcast, and all the Data Apps and
>   Model Apps (called Figure Apps there) in one place.
> - **For AI**, <https://quarcs-lab.github.io/macro102-hub/for-ai.html>: connect your AI assistant to the book. A
>   local MCP server, `llms.txt` and a knowledge pack let ChatGPT, Claude, Gemini or NotebookLM answer your questions
>   through the book's chapters and models first, and then fit news and new data into that frame.
> - **The GitHub repository**, [quarcs-lab/macro102-site](https://github.com/quarcs-lab/macro102-site): the
>   notebooks, their sources and the data files behind every figure.
>
> **The badges at the top of each chapter**
>
> - **Open AI Notebook:** run the chapter's notebook in Google Colab, with live sliders and buttons, and ask
>   Gemini, Colab's AI assistant, for help with the code.
> - **Open Lecture Slides:** the chapter's lecture deck, with live charts.
> - **Open Data Apps:** a code-free page that collects the chapter's interactive data charts.
> - **Open Model Apps:** a code-free page that collects the chapter's interactive model figures, in the chapters that
>   have one.
> - **Open PWT Snapshots**, **Open WEO Snapshots** and **Open GMD Snapshots:** the three snapshot pages, opened on
>   the countries and the chart the chapter discusses, in the chapters that link to them.
> - **Listen AI Podcast:** the button under the badges opens the chapter's podcast player.

## The cycle of the book

```mermaid
%%| fig-align: center
flowchart LR
  A["Data"] --> B["Explore"] --> C["Stylized facts"] --> D["Model"] --> E["Compare with data"] --> F["Revise"]
  F -- "a sharper question" --> A
  F -- "a better idea" --> D
  %% Colors live in the theme files (_includes/theme-*.scss), so the diagram follows the light/dark toggle
  classDef data stroke-width:1.5px;
  classDef model stroke-width:1.5px;
  class A,B,C data;
  class D,E,F model;
```

Every chapter runs through this cycle at least once. The blue steps are data science; the green steps are
macroeconomic modeling. You start with the data and explore them until a pattern stands out. The pattern becomes a
stylized fact. A model proposes an explanation, and you compare its predictions with the data. The comparison sends
you back either to the data with a sharper question, or to the model with a better idea. In Appendix H the
comparison becomes formal: the data estimate the model's parameters, and the likelihood measures the fit.

## A companion to Jones (2024), not a substitute

This book is an interactive data-science companion to [Jones (2024)](https://wwnorton.com/books/9781324063612). Its
21 chapters have the same titles and follow the same order, so you can work through the two books side by side. I
recommend reading a chapter of Jones (2024) first, for the economic reasoning and the full discussion. Then open the
matching notebook to work with the data and the models. The notebooks do not repeat the textbook's explanations,
and they do not replace it.

This book is independent. It is not affiliated with or endorsed by the author or the publisher of the textbook.
Every figure is an original adaptation, drawn with this book's own code:

- **Data figures** are *inspired by* figures in Jones (2024). They are rebuilt from public data, usually updated
  to the latest year and extended to other countries.
- **Model figures** are *adapted from* its diagrams, with their own parameter values, layout and
  interactive controls.

A **Sources** note below every figure names the figure in Jones (2024) that inspired it and links to the data
sources, so you can open them and explore the data yourself.

## Who this book is for

I wrote this book for anyone who wants to see macroeconomics at work in real data:

- **Undergraduate students** in intermediate macroeconomics, who want to see the ideas of the course at work in
  real data and learn practical Python along the way.
- **Master's students** in business, public policy and development programs, who need a hands-on, data-driven
  understanding of the macroeconomy for analysis and policy work.
- **Self-learners**, who want a hands-on path through macroeconomics at their own pace, with no software to install.
- **Data-science learners**, who know some Python and want meaningful economic questions to apply it to.
- **Macroeconomists**, who know the theory and want to learn Python for data science with models they already know,
  and who want a free Python alternative to Dynare and IRIS for solving and estimating DSGE models (Appendices H and I).

No programming experience is assumed.
[Appendix A](https://quarcs-lab.github.io/macro102-site/notebooks/appA-google-colab-and-ai-powered-python.ipynb) is a guided tour of Colab,
Python, Colab's AI tools for coding and learning, and the data-science libraries used in the book.
[Appendix C](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.ipynb) reviews the math, with Python code for each
calculation.

## How the book is organized

Like Jones (2024), this book is built around one famous graph: U.S. GDP per person since 1870. The graph shows a
long-run upward trend and short-run fluctuations around it, and it raises the question of what the future holds. The
chapters are grouped into four parts, as in the sidebar:

- **Preliminaries (Chapters 1–2):** what macroeconomics studies and how we measure the macroeconomy.
- **The Long Run (Chapters 3–8):** economic growth, production, the Solow model, ideas, the labor market and
  inflation.
- **The Short Run (Chapters 9–15):** economic fluctuations, the Great Recession and the Covid-19 pandemic, the IS
  curve, monetary policy and the Phillips curve, the AS/AD framework, financial crises and DSGE models.
- **Applications (Chapters 16–21):** consumption, investment, the government, international trade and exchange
  rates, and parting thoughts on what macroeconomics has learned and what remains open.
- **Appendices A–I:** first the tools (A–C): Colab and Python, live access to macroeconomic data and a math
  review. Then economic growth (D–G): growth and development accounting, growth and convergence across
  countries, the augmented Solow growth model, and growth and institutions. Last, DSGE models (H–I): DSGE modeling with Python, and the
  Smets–Wouters model of Chapter 15 solved in Python.

Every chapter has the same structure:

- A **mind map**, the chapter's badges and its podcast open the chapter, followed by its **Learning goals**.
- A **Model overview** builds the chapter's main model step by step with the running example of Islandia: the big
  idea and a road map, the assumptions, the solution and the predictions, the key results in words, questions to
  check your understanding (with hidden answers) and a recap.
- **Model in code** writes the model's key results as Python functions, with comments and docstrings, and checks
  them with numbers.
- **Thematic sections** work through the chapter's figures (**Fig. 1**, **Fig. 2**, …). Each figure comes with a
  goal, the economics in short code cells, the figure itself (its plotting code folded under *Show the drawing
  code*), a "What to notice" summary and, for many, its key numbers.
- **Your turn** tasks, with hints, ask you to change the data or the model and interpret the result.
- **Concluding remarks** sum up what the data showed and what the models explained.
- **Practice problems** (conceptual, data-based and modeling), with hints and full solutions, close Chapters 1–20.

## How to use this book

### Getting started

- **On this website** you can read every chapter, see all the figures, hover over the data points and move the
  precomputed sliders under each model figure. The button at the top of the sidebar switches between the dark and
  the light theme, and the language menu at the top of each page translates its text into your language (code, math
  and charts stay as they are).
- **In Google Colab** you can run the code yourself. Click the *Open AI Notebook* badge at the top of a chapter, then
  choose *Runtime → Run all*. Every model figure gets live sliders and buttons, and you can try every "Your turn"
  task in an empty code cell.
- **No installation is needed.** Colab already has `numpy`, `pandas`, `plotly` and `ipywidgets`, and the data are
  read directly from this book's GitHub repository. The appendices that need extra packages install them in
  their first code cell: Appendix B its data libraries, and Appendices H and I the Snowdrop package (about 20 seconds).
- **New to Python or Colab?** Start with
  [Appendix A](https://quarcs-lab.github.io/macro102-site/notebooks/appA-google-colab-and-ai-powered-python.ipynb).

### For each chapter

**Read the chapter in Jones (2024) first.** The textbook gives you the economic reasoning and the full discussion.
The notebook then lets you work with the data and the models behind it.

**Look at the mind map and the learning goals.** The map at the top of the chapter shows its questions, its facts and
its models at a glance. Click it to open the full-size image.

**Listen to the podcast.** Press *Listen AI Podcast* for a 20-minute conversation about the chapter's big ideas,
before you start or as a review. Turn on *Read along* to follow the transcript.

**Open the notebook.** Read it on this website, or click *Open AI Notebook* and choose *Runtime → Run all* to bring
every chart and slider to life.

**Explore the data figures.** Hover, zoom, press *play* and switch countries. Ask yourself whether the fact holds
for other countries and other years.

**Operate the models.** Before you move a slider, predict what will happen. Then move it and check your
prediction against the chart.

**Do the "Your turn" tasks.** Each one asks you to change the data or the model and to interpret the result. Try
it yourself before you open the hint.

**Ask an AI assistant when you are stuck.** Ask Gemini in Colab to explain a line of code or an equation, or to
help you with a "Your turn" task. Then check its answer.

**Study the lecture slides.** The *Open Lecture Slides* badge opens the chapter's deck, a compact review of its
facts and models with live charts.

**Open the Data Apps and Model Apps.** The *Open Data Apps* badge opens a code-free page with all the chapter's
interactive data charts in one place, and the *Open Model Apps* badge, when the chapter has one, does the same for
its model figures.

**Open the PWT, WEO and GMD Snapshots.** In the chapters that link to them, the *Open PWT Snapshots*, *Open WEO
Snapshots* and *Open GMD Snapshots* badges, and a link in the text, open the snapshot pages on the countries and
the chart the chapter discusses. Then look up any other country. The three pages are also in the book's sidebar
(on phones, in the top bar).

**Try the practice problems.** Conceptual, data-based and modeling problems close the chapter. Work on each one
before you look at the hints and the full solution.

## Chapters

| Chapter | Notebook | AI Notebook |
|---|---|---|
| 1 | [Introduction to Macroeconomics](https://quarcs-lab.github.io/macro102-site/notebooks/ch01-introduction-to-macroeconomics.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch01-introduction-to-macroeconomics.ipynb) |
| 2 | [Measuring the Macroeconomy](https://quarcs-lab.github.io/macro102-site/notebooks/ch02-measuring-the-macroeconomy.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch02-measuring-the-macroeconomy.ipynb) |
| 3 | [An Overview of Long-Run Economic Growth](https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch03-an-overview-of-long-run-economic-growth.ipynb) |
| 4 | [A Model of Production](https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch04-a-model-of-production.ipynb) |
| 5 | [The Solow Growth Model](https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch05-the-solow-growth-model.ipynb) |
| 6 | [Growth and Ideas](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch06-growth-and-ideas.ipynb) |
| 7 | [The Labor Market, Wages, and Unemployment](https://quarcs-lab.github.io/macro102-site/notebooks/ch07-the-labor-market-wages-and-unemployment.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch07-the-labor-market-wages-and-unemployment.ipynb) |
| 8 | [Inflation](https://quarcs-lab.github.io/macro102-site/notebooks/ch08-inflation.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch08-inflation.ipynb) |
| 9 | [An Introduction to the Short Run](https://quarcs-lab.github.io/macro102-site/notebooks/ch09-an-introduction-to-the-short-run.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch09-an-introduction-to-the-short-run.ipynb) |
| 10 | [The Great Recession and the Covid-19 Pandemic: A First Look](https://quarcs-lab.github.io/macro102-site/notebooks/ch10-the-great-recession-and-the-covid-19-pandemic-a-first-look.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch10-the-great-recession-and-the-covid-19-pandemic-a-first-look.ipynb) |
| 11 | [The IS Curve](https://quarcs-lab.github.io/macro102-site/notebooks/ch11-the-is-curve.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch11-the-is-curve.ipynb) |
| 12 | [Monetary Policy and the Phillips Curve](https://quarcs-lab.github.io/macro102-site/notebooks/ch12-monetary-policy-and-the-phillips-curve.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch12-monetary-policy-and-the-phillips-curve.ipynb) |
| 13 | [Stabilization Policy and the AS/AD Framework](https://quarcs-lab.github.io/macro102-site/notebooks/ch13-stabilization-policy-and-the-as-ad-framework.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch13-stabilization-policy-and-the-as-ad-framework.ipynb) |
| 14 | [Financial Crises and the Short-Run Model](https://quarcs-lab.github.io/macro102-site/notebooks/ch14-financial-crises-and-the-short-run-model.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch14-financial-crises-and-the-short-run-model.ipynb) |
| 15 | [DSGE Models: The Frontier of Business Cycle Research](https://quarcs-lab.github.io/macro102-site/notebooks/ch15-dsge-models-the-frontier-of-business-cycle-research.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch15-dsge-models-the-frontier-of-business-cycle-research.ipynb) |
| 16 | [Consumption](https://quarcs-lab.github.io/macro102-site/notebooks/ch16-consumption.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch16-consumption.ipynb) |
| 17 | [Investment](https://quarcs-lab.github.io/macro102-site/notebooks/ch17-investment.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch17-investment.ipynb) |
| 18 | [The Government and the Macroeconomy](https://quarcs-lab.github.io/macro102-site/notebooks/ch18-the-government-and-the-macroeconomy.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch18-the-government-and-the-macroeconomy.ipynb) |
| 19 | [International Trade](https://quarcs-lab.github.io/macro102-site/notebooks/ch19-international-trade.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch19-international-trade.ipynb) |
| 20 | [Exchange Rates and International Finance](https://quarcs-lab.github.io/macro102-site/notebooks/ch20-exchange-rates-and-international-finance.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch20-exchange-rates-and-international-finance.ipynb) |
| 21 | [Parting Thoughts](https://quarcs-lab.github.io/macro102-site/notebooks/ch21-parting-thoughts.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/ch21-parting-thoughts.ipynb) |

## Appendices

| Appendix | Notebook | AI Notebook |
|---|---|---|
| A | [Google Colab and AI-powered Python](https://quarcs-lab.github.io/macro102-site/notebooks/appA-google-colab-and-ai-powered-python.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appA-google-colab-and-ai-powered-python.ipynb) |
| B | [Accessing Macroeconomic Data with Python](https://quarcs-lab.github.io/macro102-site/notebooks/appB-accessing-macroeconomic-data-with-python.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appB-accessing-macroeconomic-data-with-python.ipynb) |
| C | [Math Review for Macroeconomics](https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appC-math-review-for-macroeconomics.ipynb) |
| D | [Growth and Development Accounting](https://quarcs-lab.github.io/macro102-site/notebooks/appD-growth-and-development-accounting.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appD-growth-and-development-accounting.ipynb) |
| E | [Growth and Convergence Across Countries](https://quarcs-lab.github.io/macro102-site/notebooks/appE-growth-and-convergence-across-countries.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appE-growth-and-convergence-across-countries.ipynb) |
| F | [Augmented Solow Growth Model](https://quarcs-lab.github.io/macro102-site/notebooks/appF-augmented-solow-growth-model.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appF-augmented-solow-growth-model.ipynb) |
| G | [Growth and Institutions](https://quarcs-lab.github.io/macro102-site/notebooks/appG-growth-and-institutions.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appG-growth-and-institutions.ipynb) |
| H | [DSGE Modeling with Python](https://quarcs-lab.github.io/macro102-site/notebooks/appH-dsge-modeling-with-python.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appH-dsge-modeling-with-python.ipynb) |
| I | [The DSGE Model of Smets and Wouters](https://quarcs-lab.github.io/macro102-site/notebooks/appI-the-dsge-model-of-smets-and-wouters.ipynb) | [![Open AI Notebook](https://img.shields.io/badge/Open-AI_Notebook-2980b9?logo=googlecolab&logoColor=white)](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/notebooks/appI-the-dsge-model-of-smets-and-wouters.ipynb) |

## Acknowledgments

This book stands on the shoulders of many people, institutions and projects.

**Jones (2024).** [*Macroeconomics*](https://wwnorton.com/books/9781324063612) is the textbook this book
accompanies. Its clear models and its use of data in every chapter inspired the questions, the figures and the order
of this book. This book is independent of it, and any errors here are my own.

**The data producers.** Every figure is built from data that public institutions collect and share freely: the
Federal Reserve Bank of St. Louis (FRED), the U.S. Bureau of Economic Analysis, the Bureau of Labor Statistics and
the Congressional Budget Office, the World Bank, the IMF, the OECD, Eurostat, the European Central Bank, the Bank for International Settlements, the
Penn World Table, the Maddison Project, Our World in Data and many others. The Sources note under each figure names
them.

**The open-source community.** Python, NumPy, pandas, Plotly, ipywidgets, SciPy, SymPy, statsmodels, Jupyter and
Quarto make this book possible, and Snowdrop, developed at the IMF, brings DSGE models to Python. I am grateful to
everyone who writes, maintains and documents these tools.

**Google Colab and Gemini.** Colab gives every reader a free Python environment in the browser, and Gemini an AI
assistant right next to the code.

Now, let's begin. Open Chapter 1, run the first cell, and start asking the data your own questions.

---

© 2026 Carlos Mendez. Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/).

You may share and adapt this material for non-commercial purposes, with attribution. The license covers
the text, code and charts written for this book. It does not cover Jones (2024), *Macroeconomics*, whose
figures and equations these notebooks adapt with attribution, nor third-party data, which keep their
producers' terms (see each chapter's Sources notes).
