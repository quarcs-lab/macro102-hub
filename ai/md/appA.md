<!-- A. Google Colab and AI-powered Python — from "Intermediate Macroeconomics: An Interactive Data Science Approach" by Carlos Mendez, https://quarcs-lab.github.io/macro102-site/ (CC BY-NC 4.0). Web page: https://quarcs-lab.github.io/macro102-site/notebooks/appA-google-colab-and-ai-powered-python.html -->

# A. Google Colab and AI-powered Python

## Learning goals

This book asks you to *run* economics, not only to read it. Everything happens in a web browser, with nothing
to install, and with an AI assistant one click away. By the end of this appendix you will be able to:

- explain what **Google Colab** is, why this book uses it, and what its limits are;
- open any notebook of the book in Colab, run it, move its sliders, save your own copy and close it properly;
- write short **Python** programs with numbers, variables, lists, loops, `if` statements and functions,
  using examples from the book's models;
- use **Gemini in Colab** to explain code, write new code, fix errors, run a whole analysis and tutor you
  step by step, and **check** what it produces before you trust it;
- load, explore and reshape a real data table with **pandas**, compute with **NumPy**, draw interactive
  charts with **Plotly**, and add sliders with **ipywidgets**;
- put these pieces together in a small data project, first by hand and then with AI: which economies grew
  fastest after 1990?

## A.1 What is Google Colab?

A **notebook** is a document that mixes three things: text (like this paragraph), code, and the results of
that code (numbers, tables and charts). You read it from top to bottom. When you change a piece of code and
run it again, its result updates right below it. The explanation, the computation and the evidence sit side by
side, which makes notebooks a good way to learn.

**Google Colab** (short for Colaboratory) is a free Google service that runs notebooks inside your web
browser. Its notebooks use the open Jupyter format (`.ipynb` files), the standard in data science. The code
does not run on your laptop. It runs on a computer in one of Google's data centres, called the **runtime**,
and the results come back to your browser.

Colab also has an AI assistant built in: **Gemini**, Google's large language model. You can ask it, in plain
English, to explain a line of code, write a chart, fix an error or carry out a whole analysis. Section A.5
shows how, and why you still need to know some Python to use it well.

### Why this book uses Colab

- **Nothing to install.** Python and all the libraries this book needs (NumPy, pandas, Plotly and
  ipywidgets) are already installed in Colab. You only need a web browser and a Google account.
- **The same setup for everyone.** Every reader runs the same versions of the same tools. Code that works
  for the author works for you, on Windows, macOS, Linux or a Chromebook.
- **Live models.** In Colab, the model figures of the book get sliders and buttons. Move a slider and the
  model is solved again on the spot.
- **AI built in.** Gemini sees your notebook, so it can explain the code in front of you, write the next
  cell, and fix the error you just got. It can also act as a tutor that guides you instead of giving away
  the answer.
- **Easy to save and share.** You can save your own copy of any notebook in Google Drive, and share it with a
  classmate or an instructor with a link, much like a Google Doc.
- **Data straight from the source.** Each notebook reads its data files over the internet from the book's
  GitHub repository, so you never have to download or upload a data file.

### What to keep in mind

- **The runtime is temporary.** When you close the notebook, or leave it idle for a while, Colab disconnects
  the runtime and forgets every variable. Free sessions also have a maximum length of several hours (see
  the [Colab FAQ](https://research.google.com/colaboratory/faq.html)). For this book that is no problem:
  click *Runtime → Run all* again and everything is rebuilt in a few seconds.
- **Your edits are not saved automatically** in a notebook you opened from GitHub. Save your own copy in
  Google Drive first (Section A.2, step 6).
- **Free resources are shared.** The free tier limits how many notebooks can run at the same time. Close a
  runtime properly when you are done (Section A.2, step 7).
- **Not every account has Gemini.** The AI features need a Google account of someone aged 18 or older in a
  supported country. In a school or company account, the administrator decides whether Colab and its AI
  features are switched on. Everything in this book except Section A.5 and Step 5 of Section A.7 works
  without Gemini.
- **You need to be online**, because the runtime, the data and the AI assistant all live on the internet.

## A.2 A guided tour of Colab

We now walk through a whole session with the Chapter 1 notebook, *Introduction to Macroeconomics*. The
screenshots in this appendix were taken in a browser window of 1366 × 768 pixels, the screen of a typical
11-inch laptop, so they show what you will see on a small screen. They use Colab's light theme; if your Colab
looks dark, you can change it under *Tools → Settings → Theme*. They also come from a paid Colab account,
which only adds the *PRO* label under the logo and more Gemini models to choose from; a free account looks
the same otherwise. Google updates Colab often, so your menus may look a little different. Click any
screenshot to see it at full size.

**Step 1: open a notebook.** Every chapter page on the book website starts with a mind map of the chapter,
followed by a row of badges (Screenshot A.1). *Open AI Notebook* (1) opens the notebook in Colab, in a new tab.
*Open Lecture Slides* (2) opens the chapter's slide deck. Many chapters also have *Open Data Apps* (3) and *Open
Model Apps* (4), pages with the chapter's interactive charts and no code. If you are not signed in to a Google account, Colab asks you to
sign in before you can run anything.

*Screenshot A.1. The top of a chapter page on the book website: the mind map and the badges Open AI Notebook (1), Open Lecture Slides (2), Open Data Apps (3) and Open Model Apps (4).*

**Step 2: find your way around.** Screenshot A.2 shows the Colab window. The numbers mark its main parts:

1. **The menus.** *File* saves and downloads; *Runtime* runs the code; *Tools* holds the settings and the
   keyboard shortcuts.
2. **The toolbar.** *+ Code* and *+ Text* add a new cell below the selected one. *Run all* runs the whole
   notebook.
3. **The table of contents.** Click a heading to jump to it. (If you do not see it, click the list icon at
   the top of the narrow bar on the far left.)
4. **A text cell.** Text cells hold the explanations. The first one shows the chapter title and the mind
   map. Double-click a text cell to see, and edit, the text behind it.
5. **Connect**, at the top right of the window (second picture). It shows whether a runtime is attached.
   After you run a cell it turns into small *RAM* and *Disk* bars.
6. **Files.** The folder icon opens the files of the runtime. We rarely need it, because the data come from
   GitHub.

The blue star at the bottom centre of the window opens Gemini. We come back to it in Section A.5.

*Screenshot A.2. The parts of the Colab window: the left side (1–4, 6) and the top right corner (5).*

**Step 3: run the whole notebook.** Choose *Runtime → Run all* (Screenshot A.3), or press Ctrl+F9
(⌘+F9 on a Mac). Colab connects to a runtime and runs every code cell from top to bottom.

*Screenshot A.3. Runtime → Run all.*

**Step 4: accept the warning.** Because the notebook comes from GitHub and not from Google, Colab first
shows the warning in Screenshot A.4. It is a sensible reminder to run code only from a source you trust. The
book's notebooks only read public data files and draw charts, so click *Run anyway*.

*Screenshot A.4. The warning shown before a notebook from GitHub runs for the first time.*

**Step 5: read the code cells and move the sliders.** After a cell has run, a number in square brackets
appears at its left, with a green tick and the time it took (box 1 in Screenshot A.5). The number counts the
runs, so it tells you the order in which cells were run. Some cells are folded into a title with a *Show
code* link (box 2). These are helper cells and *website versions*: you must run them, but you do not need
to read them.

*Screenshot A.5. The setup cell of Chapter 1 after running (1) and a folded helper cell (2).*

Model figures come with **live sliders** in Colab (Screenshot A.6). Each time you move a slider, Python
solves the model again and redraws the chart. In Fig. 8 of Chapter 1, the labor market, we moved labor
demand at a zero wage, $\bar{f}$, from 60 to 70 (box 1). Labor demand shifts to the right, and the title
reports the new equilibrium (box 2): the wage rises from 10 to 13.33 and employment from 50 to 56.67. The
dashed gray line is the textbook's demand curve, kept for comparison.

*Screenshot A.6. Live sliders in Colab: labor demand at a zero wage moved from 60 to 70 (1) and the new equilibrium (2).*

The **book website** cannot run Python. So every interactive figure also has a *website version*: the same
chart, computed in advance for a few values of one parameter and joined by a Plotly slider under the chart
(Screenshot A.7). On the website you can move that slider, hover over points and click legend entries.
Only Colab lets you move every slider freely and change the code. On a small screen a wide chart may not fit:
scroll it sideways with the bar under it to see the legend.

*Screenshot A.7. The website version of the same figure: one precomputed slider (1) and the equilibrium in the title (2).*

**Step 6: save your own copy.** A notebook opened from GitHub is read-only: Colab says "Save in GitHub to
keep changes" next to its name, and your edits are lost when you close it. To keep your work, choose
*File → Save a copy in Drive* (Screenshot A.8), or click *Copy to Drive* in the toolbar. Colab opens your
copy in a new tab and keeps saving it, as you work, to a "Colab Notebooks" folder in your Google Drive.

*Screenshot A.8. File → Save a copy in Drive.*

**Step 7: close the runtime when you are done.** Closing the browser tab does *not* stop the runtime right
away, and the free tier allows only a few runtimes at the same time. So before you close the tab, choose
*Runtime → Disconnect and delete runtime* (Screenshot A.9). If Colab ever refuses to start because of "too
many sessions", choose *Runtime → Manage sessions* and end the sessions you no longer need.

*Screenshot A.9. Runtime → Disconnect and delete runtime.*

You can also open a notebook without the badge: go to <https://colab.research.google.com>, choose
*File → Open notebook*, pick the *GitHub* tab and paste the address of the notebook on GitHub.

**Your turn.** Open the Chapter 1 notebook in Colab with its badge, run it, and move the *demand at zero wage
f* slider of Fig. 8. Then save a copy in your Drive and delete the runtime.

**Hint.**

The badge is under the chapter title on the book website. In the Drive copy the notebook name starts with
"Copy of", and Colab says the notebook is saved instead of showing "Save in GitHub to keep changes".

## A.3 Working in a notebook

A notebook is a list of **cells**. *Text cells* are written in Markdown, a simple way to format text
(`**bold**`, `*italic*`, `# Heading`), and they can hold equations such as $y = \bar{A}k^{1/3}$.
*Code cells* hold Python. To run a code cell, click inside it and press **Shift+Enter**, or click the round
▶ button at its left. Try it on the cell below.

```python
# A code cell: Python works out the expression and shows the result of the last line
2 + 3
```

Only the result of the **last line** of a cell is shown automatically. To show anything else, use `print`.

```python
print("Hello, Colab!")
x = 10
x * 2          # the last line: its value is shown below the cell
```

Screenshot A.10 shows the same idea in Colab: a new code cell with its result underneath. The number 1 in
brackets means it was the first cell run in that session.

*Screenshot A.10. A new code cell and its result.*

### The order of cells matters

A notebook remembers every variable you have created, in the order in which **you ran** the cells, not the
order in which they appear on the page. The next two cells work only if you run the first one before the
second. If you open a notebook and run a cell in the middle, you may see a `NameError` (Section A.4.8),
because a cell above it has not run yet. The cure is almost always *Runtime → Run all*, or *Runtime → Run
before* followed by the cell itself.

```python
interest_rate = 0.05          # create a variable...
```

```python
interest_rate * 100           # ...and use it in a later cell
```

### Useful keyboard shortcuts

| Action | Windows / Linux | Mac |
|---|---|---|
| Run the cell and move to the next one | Shift+Enter | Shift+Enter |
| Run the cell and stay on it | Ctrl+Enter | ⌘+Enter |
| Run all cells | Ctrl+F9 | ⌘+F9 |
| Run all cells above | Ctrl+F8 | ⌘+F8 |
| Interrupt a running cell | Ctrl+M I | ⌘+M I |
| Show all shortcuts | Ctrl+M H | ⌘+M H |

The *Runtime* menu also has *Restart session*. It clears every variable, which helps when a notebook gets
into a confusing state. After a restart, run the cells again from the top.

### Getting help

`help(...)` prints the documentation of any Python function. Inside a code cell you can also type the name
of a function followed by `(` and wait a moment: Colab shows the arguments it takes. Gemini is a third
source of help, covered in Section A.5.

```python
help(round)
```

**Your turn.** Add a new code cell below (*+ Code*), compute how many hours there are in a year, and run it
with Shift+Enter. Then change the cell to compute the hours in a leap year and run it again.

**Hint.**

Multiply the number of days by the number of hours in a day. The star `*` multiplies.

## A.4 Python fundamentals

Python is a programming language that reads almost like English. This section covers the handful of ideas
you need for the whole book, and every example comes from the book's economics. Take your time here, even
though an AI assistant can write code for you. You can only check code you can read (Section A.5.1).

### A.4.1 Numbers and arithmetic

Python works like a calculator. `**` raises a number to a power, which is all you need for compound growth.

```python
print(7 + 3, 7 - 3, 7 * 3, 7 / 3)     # add, subtract, multiply, divide
print(7 // 3, 7 % 3)                 # whole-number division and its remainder
print(2 ** 10)                       # a power: 2 to the 10th
```

An economy that grows at 2 percent a year is multiplied by 1.02 every year. After 35 years it is
$1.02^{35}$ times as large:

```python
1.02 ** 35
```

It has almost exactly doubled. This is the *rule of 70* of Chapter 3 at work: at 2 percent a year, a
variable doubles in about 70/2 = 35 years.

### A.4.2 Variables

A **variable** is a name for a value. The `=` sign means "store the value on the right under the name on the
left". Names may contain letters, digits and underscores, but not spaces, and they are case-sensitive
(`GDP` and `gdp` are different names). In this book the names follow the notation of the textbook, such as
`s`, `d`, `A`, `k_star` and `y_star`.

```python
y_1990 = 47713      # U.S. GDP per person in 1990, 2022 dollars (Maddison data, Section A.6)
y_2022 = 75459      # the same in 2022
growth_factor = y_2022 / y_1990
growth_factor
```

From the growth factor we get the **average annual growth rate**: the rate $g$ that turns $y_{1990}$ into
$y_{2022}$ in 32 years, $y_{2022} = y_{1990}(1+g)^{32}$, so $g = (y_{2022}/y_{1990})^{1/32} - 1$.

```python
g = growth_factor ** (1 / 32) - 1
g
```

### A.4.3 Types of values and f-strings

Every value has a **type**. The four you will meet most are whole numbers (`int`), decimal numbers
(`float`), text (`str`, for *string*, written in quotes) and truth values (`bool`: `True` or `False`).

```python
country = "United States"           # a string
years = 2022 - 1990                 # an int
g = growth_factor ** (1 / years) - 1    # a float
is_rich = y_2022 > 50000            # a bool, the result of a comparison
print(type(country), type(years), type(g), type(is_rich))
```

> **Python note.** An **f-string** is a string with an `f` before the opening quote. Python replaces each
> `{...}` inside it with the value of the expression. After a colon you can set the format: `{g:.2%}` shows
> `g` as a percentage with 2 decimals, `{y:,.0f}` shows `y` with a thousands separator and no decimals.

```python
print(f"{country}: GDP per person grew from {y_1990:,.0f} to {y_2022:,.0f} dollars,")
print(f"or {g:.2%} a year on average over {years} years.")
```

### A.4.4 Lists and loops

A **list** holds several values in order, inside square brackets. Python counts positions from **0**, so
`countries[0]` is the first element and `countries[-1]` the last one.

```python
countries = ["United States", "Japan", "China"]
print(countries[0], "|", countries[-1], "|", len(countries), "countries")
countries.append("India")        # add an element at the end
countries
```

A **`for` loop** repeats the indented lines below it, once for each value. `range(1, 6)` gives the
whole numbers 1, 2, 3, 4 and 5. Note the colon at the end of the `for` line and the four spaces of
indentation: they tell Python which lines belong to the loop.

```python
# Compound growth, year by year: income grows by 2 percent each year
y = 100.0
for year in range(1, 6):
    y = y * 1.02
    print(f"year {year}: {y:.2f}")
```

Loops are how the book simulates models over time. Here is the capital accumulation equation of the Solow
model (Chapter 5), $k_{t+1} = k_t + s\,k_t^{1/3} - d\,k_t$, run for 50 years. Each year, capital per person
grows by investment and shrinks by depreciation.

```python
s, d = 0.2, 0.1        # investment rate and depreciation rate
k = 1.0                # capital per person in year 0
path = [k]             # a list that will hold the whole path
for t in range(50):
    k = k + s * k ** (1 / 3) - d * k
    path.append(k)
k_star = (s / d) ** 1.5                 # the steady state of this model, (s/d)^(3/2)
print(f"k after 10 years: {path[10]:.3f}, after 50 years: {path[50]:.3f}")
print(f"steady state k* = {k_star:.3f}")
```

Capital rises quickly at first and then slows down as it approaches the steady state: the *principle of
transition dynamics* of Chapter 5.

### A.4.5 Making decisions with `if`

`if`, `elif` (else if) and `else` run different lines depending on a condition. The comparisons are `>`,
`<`, `>=`, `<=`, `==` (equal; note the double sign) and `!=` (not equal).

```python
g_percent = 1.4                  # an average growth rate, in percent a year
if g_percent >= 3:
    label = "fast"
elif g_percent >= 1:
    label = "moderate"
else:
    label = "slow or negative"
print(f"Growth of {g_percent}% a year is {label}.")
```

### A.4.6 Dictionaries

A **dictionary** stores values under names (*keys*), inside curly braces. The book uses dictionaries for
sets of parameters and for colors.

```python
params = {"s": 0.2, "d": 0.1, "A": 1.0}
print(params["s"])               # look up a value by its key
params["s"] = 0.3                # change it
for key in params:
    print(key, "=", params[key])
```

### A.4.7 Functions

A **function** packs a few lines of code under a name, so you can reuse them. `def` starts the definition,
the names in parentheses are its *arguments*, and `return` sends back the result. An argument with a
default value (`A=1.0`) can be left out when you call the function. The text in triple quotes, the
*docstring*, says what the function does. In the chapters each model equation becomes one short function
like this one, the production function of Chapter 4.

```python
def output(k, A=1.0):
    """Output per person in the production model of Chapter 4: y = A k^(1/3)."""
    return A * k ** (1 / 3)

print(output(8))           # k = 8 and the default A = 1
print(output(8, A=2.0))    # the same capital with twice the productivity
```

A second function turns the rule of 70 into code and uses a loop to try several growth rates.

```python
def years_to_double(g_percent):
    """Rule of 70 (Chapter 3): something growing at g percent a year doubles in about 70/g years."""
    return 70 / g_percent

for g_percent in [1, 2, 3.5, 7]:
    print(f"growth of {g_percent}% a year: doubles in about {years_to_double(g_percent):.0f} years")
```

### A.4.8 Libraries and errors

A **library** (or *package*) is a collection of functions that someone else has written. `import` loads
one. The built-in `math` library, for example, has the natural logarithm, which gives the exact doubling
time $\ln 2 / \ln(1+g)$ to compare with the rule of 70. The rule is very close at low growth rates and a
little off at high ones.

```python
import math
for g_percent in [2, 7]:
    exact = math.log(2) / math.log(1 + g_percent / 100)
    rule = years_to_double(g_percent)
    print(f"At {g_percent}% a year: exactly {exact:.1f} years; rule of 70: {rule:.1f} years")
```

Everyone writes code with mistakes. When Python cannot run a line, it stops and prints an **error message**
(a *traceback*). Read it from the **bottom**: the last line names the kind of error and what went wrong, and
an arrow `---->` points to the line that failed. Screenshot A.11 shows a typo in a variable name, which gives a
`NameError`. Under the message, Colab offers an *Explain error* button that asks Gemini for help (Section
A.5.4). Read the message yourself first: most errors take a few seconds to fix once you know where to look.

*Screenshot A.11. A `NameError` (1): the variable `grwoth` was never created (the name is `growth`). Below it, the Explain error button (2).*

You can also catch an error yourself with `try ... except`. Python tries the indented lines under `try`; if
they fail with the named error, it runs the lines under `except` instead of stopping. The setup cell of every
chapter uses this to run one line that only works in Colab.

```python
try:
    "GDP in " + 2025          # text plus a number: Python refuses to guess what you mean
except TypeError as error:
    print("TypeError:", error)
print("GDP in " + str(2025))    # the fix: turn the number into text first
```

**Your turn.** Write a function `growth_rate(y_start, y_end, years)` that returns the average annual
growth rate in percent. Check it with the U.S. numbers of Section A.4.2: you should get about 1.4. Write
it yourself, without Gemini: you will need this function in your head when you check AI code in the next
section.

**Hint.**

Start from $g = (y_{end}/y_{start})^{1/years} - 1$, multiply by 100, and `return` the result. Indent the
body of the function by four spaces.

## A.5 AI-powered coding in Colab

Colab has **Gemini**, Google's AI assistant, built in. You talk to it in plain language, in English or in
your own language, and it answers with explanations and with code. Gemini in Colab is more than a chat
window, because it can see your notebook: its text, its code and the results of the cells you have run. So
you can ask about "this cell" or "the table above", and it can write a new cell straight into the notebook
and run it.

This section shows five ways to use it:

| Tool | What you do | Section |
|---|---|---|
| **Ask Gemini** | ask a question about Python, economics or a cell of the notebook | A.5.2 |
| **Generate code** | describe the code you want; Gemini writes a cell for you to accept or reject | A.5.3 |
| **Explain error** | click the button under an error; Gemini explains it and suggests a fix | A.5.4 |
| **The agent** | describe a whole analysis; Gemini plans it, writes and runs the cells, and reports | A.5.5 |
| **Learn Mode** | Gemini becomes a tutor that guides you step by step instead of giving the answer | A.5.6 |

Then come three skills that matter more than any button: writing good prompts (A.5.7), checking what the AI
produces (A.5.8), and using AI responsibly (A.5.9).

### A.5.1 Why you still need to read Python

An AI assistant writes code that *runs*. That is not the same as code that answers your question
correctly. A wrong formula, a wrong column or a wrong year range gives no error message: you get a number
that looks fine, and you only notice the mistake if you can read the code and know what the number should
be.

Here is a mistake that AI assistants (and people) make all the time. Ask for "the average growth rate"
of a series, and you often get the **average of the yearly growth rates**. Take an income that rises by 50
percent in one year and falls by 50 percent in the next:

```python
incomes = [100, 150, 75]     # income rises 50 percent, then falls 50 percent
yearly = []
for t in range(1, len(incomes)):
    yearly.append((incomes[t] / incomes[t - 1] - 1) * 100)
print("yearly growth rates (percent):", yearly)
print("average of the yearly rates:", sum(yearly) / len(yearly))

g_true = ((incomes[-1] / incomes[0]) ** (1 / 2) - 1) * 100     # the formula of Section A.4.2
print(f"true average annual growth rate: {g_true:.1f} percent")
```

The average of the yearly rates is 0, which suggests income is back where it started. In fact income fell
from 100 to 75, a loss of 25 percent, or about −13.4 percent a year. The right formula is the compound
(geometric) rate of Section A.4.2. With real data the gap can be large: in Section A.7 the average of the
yearly rates turns a country that got poorer into one that seems to grow fast.

Gemini makes this kind of mistake less often if you ask clearly (Section A.5.7), but it can still make it,
and it explains a wrong answer just as confidently as a right one. This is why the book teaches Python
first. Let the AI type for you, but keep the judgment for yourself.

### A.5.2 Asking Gemini

Click the **Gemini** button, the blue star at the bottom centre of the Colab window (box 1 in Screenshot
A.12). The Gemini panel opens on the right. Its parts are:

2. **Suggested prompts.** A few starting questions. Click one, or type your own.
3. **The prompt box.** Type your request here and press Enter.
4. **The mode menu.** *Default* gives direct answers; *Learn Mode* turns Gemini into a tutor (Section A.5.6).
5. **The model menu.** Faster or more careful versions of Gemini. The list depends on your account; the
   default works well for this book.

Your first name appears in the greeting. We blurred it in the screenshots, and replaced the profile photo
with a grey circle.

*Screenshot A.12. The Gemini panel.*

The most useful question for a learner is **"Explain this code"**. Gemini reads the whole notebook, so you
can point to a cell by its section or by what it does. In Screenshot A.13 we asked about the Solow loop of
Section A.4.4 (box 1):

> *Explain the cell in Section A.4.4 that simulates the Solow model, line by line, for a beginner. What
> does k_star mean?*

Your prompt appears at the top of the panel (box 2). Gemini's answer (box 3) goes through the code line by
line and links it to the economics: `s` is the investment rate, the loop adds investment and subtracts
depreciation every year, and `k_star` is the steady state that capital approaches. Under the prompt box,
Colab reminds you that "Gemini can make mistakes so double-check it and use code with caution" (box 4).
Take that literally. Even in this good answer, one formula is displayed twice by mistake.

*Screenshot A.13. Asking Gemini to explain a cell: the cell (1), the prompt (2), the answer (3) and the reminder (4).*

Use the panel for questions about Python (*What does `.pivot` do?*), about an output (*Why are there `NaN`
values in this table?*), and about the economics (*What is the rule of 70?*). Each answer ends with a few
suggested follow-up questions, and the thumbs up and thumbs down buttons send feedback to Google.

### A.5.3 Generating code

Every empty code cell in Colab shows the line *"Start coding or generate with AI."* Click **generate**, and
the Gemini panel opens with that empty cell attached (a small *Empty cell* label above the prompt box). You
can also simply type your request in the panel. Describe what you want:

> *Using a for loop, print how many years it takes something to double at growth rates of 1 to 7 percent a
> year, exactly (with math.log) and with the rule of 70.*

Gemini writes the code into the cell, marked with a **Gemini** label and shown as a *diff*: new lines are
green and start with `+`, and lines it would remove are red (Screenshot A.14). Nothing has run yet. You have
three buttons:

- **Accept & Run** keeps the cell and runs it;
- **Accept** keeps the cell without running it, so you can read or edit it first;
- **Cancel** throws it away.

*Screenshot A.14. A cell written by Gemini (1), waiting for Accept & Run, Accept or Cancel (2); the request in the panel (3).*

**Read the cell before you accept it.** Does it use the formula you expected? Here it does: the exact
doubling time is `math.log(2) / math.log(1 + g / 100)`, and `range(1, 8)` gives the rates 1 to 7 (not
1 to 8, because `range` stops before its end value). Does it reuse your variables and functions, or invent
new ones? Here it wrote `70 / g` again instead of calling `years_to_double` from Section A.4.7. That is
fine, but in a longer notebook duplicated code is a common source of inconsistencies.

Colab also has a quieter AI feature: **inline completions**. As you type in a code cell, it suggests the
rest of the line in grey; press Tab to accept it. You can switch it off under *Tools → Settings → AI
Assistance*, which is a good idea while you are learning to write code yourself.

### A.5.4 Explain error

When a cell fails, Colab shows **Next steps: Explain error** under the error message (Screenshot A.11).
Click it, and Gemini receives the error and the code that caused it. In Screenshot A.15 we ran the line
`print("Average growth:", sum(growth) / len(growht))` in a fresh session. It uses a list `growth` that was
never created, and misspells its name as well. Python stops at the first problem it meets (box 2).

*Screenshot A.15. Explain error: the proposed fix in the cell (1), the error (2), Gemini's explanation (3) and the buttons to accept or cancel the fix (4).*

Gemini found both problems (box 3): the list does not exist, and `growht` is a typo. Its fix appears in the
cell itself, again as a diff (box 1): the red line is the old one, the green lines the new ones. Look closely,
though. The fix corrects the typo, and it makes the error disappear by adding the line
`growth = [1.5, 2.0, 2.5]`: **made-up example data**. Click *Accept & Run* and the cell runs without an
error, but its result is about invented numbers, not your data. AI fixes often make an error disappear
without solving your problem, so treat every fix as a suggestion:

- read the explanation and check that it matches the error message;
- make sure the fixed code still uses **your** data and **your** variables;
- prefer the real cure when there is one, such as running the cell that creates the variable
  (*Runtime → Run before*).

### A.5.5 The agent: a whole analysis from one request

Gemini in Colab can also work as an **agent**. Google first launched this as the *Data Science Agent*. Give
it a goal that takes several steps, and it plans the steps, writes the cells, runs them (after you accept),
looks at the results and writes a short report. We asked:

> *Load https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/appA/maddison_panel.csv with
> pandas. Plot GDP per person of every country since 1950 on a ratio scale, and tell me which country grew
> fastest since 1950.*

Gemini first said what it would do (box 1 in Screenshot A.16). Then it wrote two cells: the first (box 2)
loads the file, pivots it and computes each country's compound growth rate from 1950 to 2022; the second
draws the chart. After we clicked *Accept & Run*, it ran both cells, read the output and summarized its
findings (box 3): China grew fastest, at 4.52 percent a year. That is the same number we compute by hand in
Section A.6.3.

*Screenshot A.16. The agent at work: its plan (1), the first of the two cells it wrote and ran (2), and its report (3).*

The agent saves a lot of typing, and its report is a good first draft. But it is still your analysis.
Check the plan (did it answer *your* question?), the code (which formula, which years, which countries?)
and the report (does every number in the text match the output?). Also check *where* it put its cells: here
it added them near the end of the notebook, not next to the section we were reading. Section A.7 checks a
full project this way.

### A.5.6 Learn Mode: Gemini as a tutor

If your goal is to *learn* Python rather than to get an answer, switch Gemini to **Learn Mode**: click the
mode icon next to the + in the prompt box and choose *Learn Mode* (box 1 in Screenshot A.17). Switching mode
starts a new chat. In Learn Mode Gemini does not hand you finished code. It explains the idea, gives you the
next small step and asks you to try it.

We asked: *How do I compute the average annual growth rate of GDP per person between two years in Python?*
In Default mode, Gemini would answer with the code. In Learn Mode, it first explains why we look for one
constant compound rate rather than the simple average of yearly changes. Then it asks you three questions
(box 2): how would you write the formula that connects $y_{start}$, $y_{end}$, $g$ and $N$; how would you
rearrange it to isolate $g$; and which Python operators would you use? You answer, and it continues from
there. (Gemini's panel sometimes shows math as raw code, with `$` signs and the formula
repeated. Read past it, or ask Gemini to write the formula in plain text.)

*Screenshot A.17. Learn Mode selected in the mode menu (1), and the questions Gemini asks instead of giving the code (2).*

Learn Mode is the best way to use AI on the *Your turn* tasks of this book. You still get stuck less often,
and you still learn to write the code yourself.

The same menu has two more entries. *Visualization Mode* makes Gemini prefer charts in its answers.
*Configure* lets you write **custom instructions** that Gemini follows in every chat in this notebook, such
as "I am a beginner; explain every new Python idea; use pandas and Plotly Express". The instructions are
saved in the notebook, so they also apply when you share it.

### A.5.7 Writing good prompts

A **prompt** is your request to the AI. Clear prompts get better code. Four habits help most:

1. **Name the data.** Give the file or the DataFrame and the exact column names (`gdp_pc`, `year`).
2. **Define the calculation.** Say which formula you want ("the compound average annual growth rate,
   $(y_{end}/y_{start})^{1/n} - 1$"), not only its name.
3. **Fix the scope.** Which years, which countries, what units?
4. **Say what the result should look like.** A table sorted by growth? A line chart on a ratio scale, with
   labeled axes?

| Vague prompt | Better prompt |
|---|---|
| *Plot GDP.* | *Plot `gdppc` from `panel` for China and the United States since 1950 as a line chart with Plotly Express, on a ratio scale, with labeled axes.* |
| *Which countries grew fastest?* | *Using `pwt`, compute the compound average annual growth rate of `gdp_pc` from 1990 to 2023 for each country, and show the ten fastest in a table.* |
| *Fix this.* | *This cell gives a KeyError for 'gdp'. The column names are in `df.columns`. Fix the column name only, and do not change the rest.* |
| *Explain the Solow model.* | *Explain the cell above line by line for a beginner, and say how it relates to the equation k(t+1) = k(t) + s k(t)^(1/3) − d k(t).* |

If the answer is not what you wanted, do not start over. Reply in the same chat ("use 1990 as the start
year", "keep Venezuela out", "make the bars horizontal"). Gemini remembers the conversation.

### A.5.8 Checking AI output

Treat AI code like code from a classmate: probably helpful, possibly wrong. Before you use a result,
run through this checklist.

- [ ] **Read every line.** If you do not understand a line, ask Gemini to explain it, or look it up.
- [ ] **Check the formula.** Is it the one you asked for (for example the compound growth rate, not the
  average of yearly rates)?
- [ ] **Check one number by hand.** Pick one country or one year and compute the result yourself in a new
  cell.
- [ ] **Check the data.** Right file, right columns, right years and units? Any missing values (`NaN`)
  dropped or filled without telling you?
- [ ] **Look at a chart.** Strange jumps, impossible values or a country you did not expect are clues.
- [ ] **Check the report.** Every number in the AI's summary should match an output in the notebook.
- [ ] **Rerun from a clean start.** *Runtime → Restart session and run all* shows whether the notebook works
  from top to bottom, and not only because of a variable left over from earlier.

### A.5.9 Using AI responsibly

- **Follow your course's rules.** Instructors have different policies on AI. Some encourage it, some limit
  it for graded work, and many ask you to say when you used it. Check the policy of your course. When you
  must disclose AI help, a short note does the job, such as a comment in the cell (`# written with Gemini,
  checked by me`) or a sentence in a text cell.
- **Protect private information.** Google stores your prompts, the related code and Gemini's answers, and
  people may read them to improve the service (see the
  [Colab FAQ](https://research.google.com/colaboratory/faq.html)). Never paste personal data, passwords or
  API keys into a prompt or a notebook you ask Gemini about. Appendix B shows how to keep keys in Colab's
  *Secrets* instead.
- **You are responsible for the result.** If AI code gives a wrong number in your assignment or your
  report, the mistake is yours. The checklist of Section A.5.8 is how you take that responsibility.
- **Use it to learn, not to skip learning.** The goal of this book is to understand macroeconomics and to be
  able to work with data yourself. Use Learn Mode and "explain this" more than "write this for me".

**Your turn.** Try each AI tool once. (If your account has no Gemini, read the tasks and skip to Section A.6.)

1. **Ask.** Select the cell of Section A.4.8 that compares the exact doubling time with the rule of 70, and
   ask Gemini to explain why the rule of 70 works.
2. **Fix.** Create a cell with the line `print(growth_factor ** (1 / yeras))`, run it, and click *Explain
   error*. Is the suggested fix right? Does it keep your variables?
3. **Generate and check.** Ask Gemini to write the function `growth_rate(y_start, y_end, years)` of the
   *Your turn* of Section A.4.8. Compare its code with yours, and check it on the U.S. numbers (about 1.4).

**Hint.**

1. Click the cell first, so Gemini knows which code you mean. A good prompt is: *Explain why 70 divided by
   the growth rate is close to the exact doubling time in this cell.*
2. The error is a `NameError`: `yeras` is a typo for `years`, which already exists (Section A.4.3). The
   right fix changes only the spelling.
3. A correct function computes `((y_end / y_start) ** (1 / years) - 1) * 100`. If Gemini's version differs,
   ask it why.

## A.6 The data science libraries of this book

Four libraries do almost all the work in this book. Every chapter uses all four. They are also the libraries
Gemini reaches for when you ask it to analyze data in Colab, so knowing them lets you read its code.

| Library | Nickname | What it does | Where you will see it most |
|---|---|---|---|
| **NumPy** | `np` | fast math on whole arrays of numbers | model curves (`np.linspace`), logs, fitted trend lines (`np.polyfit`, in Chapters 2, 9, 12, 19 and 21) |
| **pandas** | `pd` | data tables: read, filter, reshape, combine | every data figure; `groupby` in 19 chapters, `merge` in 12, `pivot` in 10 |
| **Plotly** | `px`, `go` | interactive charts: hover, zoom, legends, sliders, animations | Plotly Express (`px`) for data figures; `graph_objects` (`go`) for model figures; `make_subplots` for two-panel figures in 9 chapters |
| **ipywidgets** | — | sliders, buttons and menus that rerun a function | the live model figures and the country pickers of the data figures |

### A.6.1 The setup cell

Every chapter starts with a **setup cell** like the one below. It loads the libraries, sets one light
blue/green look for all charts, switches on Colab's support for interactive charts, and stores the web
address of the chapter's data files in `DATA_URL`. You only need to run it once per session, but it must run
before anything else, which *Run all* takes care of.

> **Python note.** `import numpy as np` loads NumPy and gives it the nickname `np`, so we can write
> `np.log` instead of `numpy.log`. `from ipywidgets import interact` loads one function from a library, so
> we can write just `interact`. Names in capital letters, such as `BLUE` or `DATA_URL`, are a convention
> for constants: values we set once and never change.

```python
# Libraries used in this appendix
import numpy as np                              # numbers and arrays
import pandas as pd                             # data tables
import plotly.express as px                     # quick charts from data tables
import plotly.graph_objects as go               # charts built piece by piece (model figures)
import plotly.io as pio
from plotly.subplots import make_subplots       # several panels in one figure
from ipywidgets import interact, FloatSlider, Dropdown, SelectMultiple

# One light blue/green look for every chart
BLUE, TEAL, GREEN, GRAY = "#16528c", "#008070", "#7fb23a", "#8a96a3"
pio.templates.default = "plotly_white"
pio.templates["plotly_white"].layout.update(width=860, height=480)   # same size in Colab and on the website
px.defaults.color_discrete_sequence = [BLUE, TEAL, GREEN, "#c4651a", "#8e5ea2", "#5aa0d8", "#0b4f47"]
WIDE = {"description_width": "initial"}         # show the full widget labels

# Colab only: let Plotly charts appear inside the interactive widgets
try:
    import google.colab
    google.colab.output.enable_custom_widget_manager()
except ImportError:
    pass                                        # not running in Colab: nothing to do

# The data files of this appendix live in the book's GitHub repository
DATA_URL = "https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/appA/"
```

Most chapters also have one or two folded **helper cells** right after the setup cell. They build the
website versions of the interactive figures. Run them and move on.

### A.6.2 NumPy: math on whole arrays

A NumPy **array** is like a list of numbers, but you can do math on all its elements at once, without a
loop. `np.linspace(start, stop, n)` makes `n` evenly spaced numbers. The chapters use it to make the
x-values of every model curve.

```python
k = np.linspace(0, 10, 6)        # 6 evenly spaced values from 0 to 10
print(k)
print(k ** (1 / 3))              # the cube root of every element at once
print(output(k))                 # our function from A.4.7 works on a whole array too
```

NumPy also has the usual math functions and summaries: `np.log` (natural log), `np.exp`, `np.sqrt`, and
`.mean()`, `.max()` and `.min()` on an array.

```python
growth_rates = np.array([1.5, 2.0, 2.5, 3.0])
print(growth_rates.mean(), growth_rates.max())
print(np.log(100), np.exp(np.log(100)))      # exp undoes log
```

### A.6.3 pandas: data tables

pandas stores data in a **DataFrame**: a table with named columns and one row per observation.
`pd.read_csv` reads a CSV file (comma-separated values, the simplest spreadsheet format) from your computer
or, as here, from a web address. Our first file holds GDP per person for seven countries since 1870, from the
Maddison Project Database. `.head()` shows the first five rows.

```python
panel = pd.read_csv(DATA_URL + "maddison_panel.csv")
panel.head()
```

The table is in **long** (or *tidy*) format: one row per country and year. `iso3` is a three-letter
country code, and `gdppc` is GDP per person in 2022 U.S. dollars. Three quick ways to look at a new table:

```python
print(panel.shape)                 # (number of rows, number of columns)
print(panel.columns.tolist())      # the column names
panel.describe()                   # count, mean, min, max ... of each numeric column
```

#### Selecting and filtering

`panel["country"]` picks one column. Putting a condition inside the brackets keeps only the rows where it
is `True`. Combine conditions with `&` (and) or `|` (or), each inside its own parentheses.

```python
japan = panel[panel["country"] == "Japan"]           # keep only Japan's rows
japan.tail(3)                                        # .tail shows the last rows
```

```python
asia = panel[(panel["year"] >= 2018) & (panel["country"].isin(["China", "India"]))]
asia
```

#### New columns, sorting and summaries by group

You create a new column by assigning to it. `sort_values` sorts the rows, and `groupby` splits the table
into groups, here one per country, and summarizes each group.

```python
panel["gdppc_thousands"] = panel["gdppc"] / 1000      # GDP per person in thousands of dollars
latest = panel[panel["year"] == 2022]
latest.sort_values("gdppc", ascending=False)
```

```python
panel.groupby("country")["gdppc"].agg(["min", "max", "count"])
```

The `count` column already tells a story about the data. The United States and the United Kingdom have all
153 years from 1870 to 2022, but China has only 89, because the historical estimates for China cover only
some of the years before 1950.

#### Reshaping with `pivot`, and missing values

`pivot` turns the long table into a **wide** one, with one row per year and one column per country. Years
with no estimate become `NaN` ("not a number"), pandas' marker for a missing value. `.loc[...]` picks rows
by their label, here by year.

```python
wide = panel.pivot(index="year", columns="country", values="gdppc")
print(wide.isna().sum())              # missing years in each column
wide.loc[[1870, 1950, 2022]]
```

With the wide table, the average annual growth rate of every country since 1950 takes one line: the formula
of Section A.4.2 applied to whole columns at once.

```python
growth_since_1950 = ((wide.loc[2022] / wide.loc[1950]) ** (1 / 72) - 1) * 100
growth_since_1950.sort_values().round(2)
```

#### Combining tables with `merge`

Often the information you need sits in two tables. Our second file has, for 111 countries, GDP per person
in 2023 relative to the United States and the average growth rate from 1960 to 2023, from the Penn World
Table. A third file lists each country's World Bank region and income group. `merge` joins them on the
column they share, the country code `iso3`.

```python
growth60 = pd.read_csv(DATA_URL + "fig3-7.csv")
names = pd.read_csv(DATA_URL + "countries.csv")
growth60 = growth60.merge(names[["iso3", "region", "income"]], on="iso3", how="left")
growth60.head()
```

```python
growth60.groupby("region")["growth_1960_2023_pct"].mean().sort_values().round(2)
```

**Your turn.** Which country in `growth60` grew fastest from 1960 to 2023, and which grew most slowly? Use
`sort_values` or the methods `nlargest` and `nsmallest`.

**Hint.**

`growth60.nlargest(3, "growth_1960_2023_pct")` shows the three largest values of that column, with their rows.
Look at the `country` column of the result.

### A.6.4 Plotly Express: charts from data tables

**Plotly Express** (`px`) draws a whole chart from a DataFrame in one call: you name the table and say which
column goes on each axis and which column sets the colors. The charts are interactive. Hover over a line to
read its values, drag to zoom, double-click to zoom back out, and click a legend entry to hide or show that
country.

```python
fig = px.line(panel, x="year", y="gdppc", color="country", log_y=True,
              labels={"year": "Year", "gdppc": "GDP per person (2022 dollars, ratio scale)",
                      "country": ""},
              title="GDP per person in seven economies, 1870-2022")
fig.update_yaxes(tickvals=[1000, 2000, 5000, 10000, 20000, 50000, 100000])
fig.show()
```

**Sources.** Data: [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023)
(Bolt and van Zanden 2024), GDP per person converted to 2022 dollars.
Prepared file: [`data/appA/maddison_panel.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appA/maddison_panel.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appA/README.md)).
Chart: inspired by the discussion of long-run growth in Chapter 3 of Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

> **Python note.** `log_y=True` puts the y-axis on a **ratio (log) scale**: equal distances mean equal
> percentage changes, so a straight line means a constant growth rate. Chapter 3 explains why economists
> prefer it for long-run data. `tickvals` chooses which numbers label the axis.

A scatter plot with `px.scatter` shows how two variables relate. `hover_name="country"` puts the country
name in the box that appears when you hover over a point, and `color="region"` gives each region its own color.
We first drop Venezuela, whose PWT GDP per person after 2017 is not plausible: hyperinflation broke the price
data (Chapter 3 discusses this).

```python
plot_data = growth60[growth60["iso3"] != "VEN"]
labels = {"gdppc_rel_us_2023": "GDP per person in 2023 (U.S. = 1, ratio scale)",
          "growth_1960_2023_pct": "Average growth, 1960-2023 (percent a year)",
          "region": "Region"}
fig = px.scatter(plot_data, x="gdppc_rel_us_2023", y="growth_1960_2023_pct", color="region",
                 hover_name="country", log_x=True, labels=labels,
                 title="Countries that grew faster since 1960 are richer today")
fig.update_xaxes(tickvals=[0.01, 0.03, 0.1, 0.3, 1])
fig.show()
```

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015), real GDP per person (`rgdpe`/`pop`); regions from the
[World Bank country classification](https://datahelpdesk.worldbank.org/knowledgebase/articles/906519).
Prepared files: [`data/appA/fig3-7.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appA/fig3-7.csv) and
[`data/appA/countries.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appA/countries.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appA/README.md)).
Chart: inspired by Fig. 3.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

`animation_frame` turns a column into a **play button and a slider**: each frame of the animation shows the
rows for one value of that column. `range_y` fixes the y-axis, so that the bars can grow from frame to frame.

```python
decades = panel[panel["year"].isin([1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020])]
fig = px.bar(decades, x="country", y="gdppc", animation_frame="year", range_y=[0, 80000],
             labels={"country": "", "gdppc": "GDP per person (2022 dollars)", "year": "Year"},
             title="GDP per person by decade: press the play button")
fig.show()
```

**Sources.** Data: [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023)
(Bolt and van Zanden 2024). Prepared file: [`data/appA/maddison_panel.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appA/maddison_panel.csv).
Chart: inspired by the discussion of long-run growth in Chapter 3 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.** China's bar barely moves until 1980 and then rises faster than any other. By 2020 it
has passed Argentina and South Africa.

### A.6.5 Plotly graph objects: charts built piece by piece

For model figures we want full control: which curves, which colors, which labels. **Plotly graph objects**
(`go`) build a chart step by step. `go.Figure()` starts an empty chart, each `add_trace` adds one curve, and
`update_layout` sets the title and the axes. Here are two production functions $y = \bar{A}k^{1/3}$ from
Chapter 4, drawn with the `output` function of Section A.4.7.

```python
k = np.linspace(0, 10, 200)
fig = go.Figure()
fig.add_trace(go.Scatter(x=k, y=output(k), mode="lines", name="A = 1",
                         line=dict(color=BLUE, width=3)))
fig.add_trace(go.Scatter(x=k, y=output(k, A=1.5), mode="lines", name="A = 1.5",
                         line=dict(color=TEAL, width=3, dash="dash")))
fig.update_layout(title="Higher productivity A shifts the production function up",
                  xaxis=dict(title="Capital per person, k", range=[0, 10],
                             tickvals=[2, 4, 6, 8, 10]),
                  yaxis=dict(title="Output per person, y", range=[0, 3.5]))
fig.show()
```

**Source.** Adapted from the production model of Chapter 4 in Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

`make_subplots` puts several panels side by side. The two panels below show the same data on a linear scale
and on a ratio scale. On the linear scale, U.S. growth seems to speed up over time. On the ratio scale, the
U.S. line is close to straight: its *percentage* growth has been fairly steady. China's line bends upward
after 1980.

> **Python note.** The loop runs once for each `(name, color)` pair in the list. `row=` and `col=` say which
> panel a trace goes to, and `showlegend=False` keeps each country only once in the legend.

```python
fig = make_subplots(rows=1, cols=2, subplot_titles=("Linear scale", "Ratio scale"))
for name, color in [("United States", BLUE), ("China", TEAL)]:
    one = panel[panel["country"] == name]
    fig.add_trace(go.Scatter(x=one["year"], y=one["gdppc"], mode="lines", name=name,
                             line=dict(color=color)), row=1, col=1)
    fig.add_trace(go.Scatter(x=one["year"], y=one["gdppc"], mode="lines", name=name,
                             line=dict(color=color), showlegend=False), row=1, col=2)
fig.update_yaxes(title_text="GDP per person (2022 dollars)", row=1, col=1)
fig.update_yaxes(type="log", tickvals=[1000, 3000, 10000, 30000, 100000], row=1, col=2)
fig.update_layout(title="The same two series on two scales")
fig.show()
```

**Sources.** Data: [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023)
(Bolt and van Zanden 2024). Prepared file: [`data/appA/maddison_panel.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appA/maddison_panel.csv).
Chart: inspired by the discussion of ratio scales in Chapter 3 of Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**Your turn.** Copy the production-function cell above into the empty cell below and add a third curve with
$\bar{A} = 0.5$, in the color `GREEN` and with `dash="dot"`.

**Hint.**

Copy one `fig.add_trace(...)` line, then change its `A=`, its `name`, its color and its dash. Put it before
`fig.show()`.

### A.6.6 ipywidgets: sliders and menus

**ipywidgets** turns the arguments of a function into controls. `interact(f, ...)` draws one control for
each argument and calls `f` again every time you move one. This is how every model figure in the book becomes
interactive: we write a function that returns a figure, and hand it to `interact`.

```python
def production_figure(A=1.0, alpha=1 / 3):
    """Production function y = A k^alpha (Chapter 4), with fixed axes so changes are visible."""
    k = np.linspace(0, 10, 200)
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=k, y=k ** (1 / 3), mode="lines", name="Baseline: A = 1, α = 1/3",
                             line=dict(color=GRAY, dash="dash")))
    fig.add_trace(go.Scatter(x=k, y=A * k ** alpha, mode="lines", name="Your production function",
                             line=dict(color=TEAL, width=3)))
    fig.update_layout(title=f"Output per person at k = 8: y = {A * 8 ** alpha:.2f} (baseline 2.00)",
                      xaxis=dict(title="Capital per person, k", range=[0, 10],
                                 tickvals=[2, 4, 6, 8, 10]),
                      yaxis=dict(title="Output per person, y", range=[0, 7]))
    return fig
```

> **Python note.** `FloatSlider` makes a slider for decimal numbers, from `min` to `max` in steps of
> `step`, starting at `value`. `Dropdown` makes a menu; each option is a pair `("label shown", value)`.
> `style=WIDE` shows the whole description. The `;` at the end hides an extra line of text.

**Source.** Adapted from the production model of Chapter 4 in Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

**What to notice.** Doubling $\bar{A}$ doubles output at every level of capital. A larger exponent $\alpha$
makes the curve bend less, so diminishing returns to capital set in more slowly.

The chapters use a few more kinds of controls:

| Control | What it does | Example in the book |
|---|---|---|
| `FloatSlider`, `IntSlider` | choose a number | the investment rate in the Solow model (Chapter 5) |
| `Dropdown` | choose one option from a menu | a country or a base year |
| `ToggleButtons` | switch between a few options | linear or ratio scale |
| `SelectMultiple` | choose several items from a list | the country pickers of the data figures |
| `interact_manual` | run only when you press a button | the "Earthquake!" button of Chapter 5 |

## A.7 Putting it together: which economies grew fastest after 1990?

Our mini project uses every tool of this appendix. The question: which economies raised their GDP per
person fastest between 1990 and 2023, and which fell behind? We answer it twice, first by hand (Steps 1 to
4), then with Gemini's agent (Step 5), and finally we use our own code to check the AI's answer (Step 6).
The data come from the Penn World Table, with one row per economy and year from 1950 to 2023.

**Step 1: load and look.**

```python
pwt = pd.read_csv(DATA_URL + "pwt_income.csv")
print(pwt.shape, "|", pwt["country"].nunique(), "economies")
print("years:", pwt["year"].min(), "to", pwt["year"].max())
pwt.head()
```

**Step 2: one row per economy with its 1990 and 2023 values.** We filter each year, keep the columns we need
and `merge` the two tables on the country code. `suffixes` tells pandas how to rename the two `gdp_pc`
columns. Then we apply the growth formula to whole columns at once.

```python
start = pwt[pwt["year"] == 1990][["iso3", "country", "gdp_pc"]]
end = pwt[pwt["year"] == 2023][["iso3", "gdp_pc"]]
both = start.merge(end, on="iso3", suffixes=("_1990", "_2023"))
both["growth"] = ((both["gdp_pc_2023"] / both["gdp_pc_1990"]) ** (1 / 33) - 1) * 100
print(len(both), "economies have data in both years")
both.sort_values("growth").head(3)
```

**Step 3: look at your data.** The slowest "grower" is Venezuela, at about −13 percent a year. As in the
chapters, that number is not plausible: hyperinflation broke the PWT price data after 2017. We drop it and
then list the five fastest and five slowest economies, adding the doubling time from our rule-of-70 function.

```python
both = both[both["iso3"] != "VEN"]
fastest = both.nlargest(5, "growth")
slowest = both.nsmallest(5, "growth")
fastest["doubles_in_years"] = years_to_double(fastest["growth"]).round(0)
columns = ["country", "gdp_pc_1990", "gdp_pc_2023", "growth"]
print("Fastest growth, 1990-2023 (percent a year):")
print(fastest[columns + ["doubles_in_years"]].round(1).to_string(index=False))
print("\nSlowest growth:")
print(slowest[columns].round(1).to_string(index=False))
print(f"\n{(both['growth'] < 0).sum()} of {len(both)} economies were poorer in 2023 than in 1990.")
```

**What to notice.**

- China grew at 7.6 percent a year. At that pace income doubles about every nine years, and it rose more
  than tenfold in 33 years.
- Guyana tops the list because of oil: production from its offshore oil fields began in 2019. Fast growth
  of GDP per person can come from a resource boom, not only from capital and ideas.
- Twelve economies were poorer in 2023 than in 1990, among them Zimbabwe, Tajikistan and the United Arab
  Emirates. In the Emirates, total GDP grew about 3.7 times, but the population grew 5.6 times, from 1.9 to
  10.6 million, so GDP *per person* fell.

**Step 4: an interactive chart.** Our last function draws GDP per person over time for any economies you
pick, on a ratio scale. In Colab, hold Ctrl (⌘ on a Mac) and click names in the list to choose several.

```python
def growth_figure(names=("China", "United States", "Zimbabwe")):
    """GDP per person since 1950 for the chosen economies, on a ratio scale."""
    chosen = pwt[pwt["country"].isin(names)]
    fig = px.line(chosen, x="year", y="gdp_pc", color="country", log_y=True,
                  range_x=[1950, 2023], range_y=[80, 400000],     # every value fits
                  labels={"year": "Year", "gdp_pc": "GDP per person (2021 dollars, ratio scale)",
                          "country": ""},
                  title=f"GDP per person since 1950: {len(names)} economies")
    fig.update_yaxes(tickvals=[100, 300, 1000, 3000, 10000, 30000, 100000, 300000])
    return fig
```

**Sources.** Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, Inklaar and
Timmer 2015), real GDP per person (`rgdpe`/`pop`) in 2021 dollars.
Prepared file: [`data/appA/pwt_income.csv`](https://github.com/quarcs-lab/macro102-site/blob/main/data/appA/pwt_income.csv)
(see the [data notes](https://github.com/quarcs-lab/macro102-site/blob/main/data/appA/README.md)).
Chart: inspired by the growth comparisons in Chapter 3 of Jones (2024),
[*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)

On the website, use the buttons above the chart to switch between the fastest and the slowest growers (the
United States is always shown for comparison), and click a legend entry to hide or show one economy.

**Step 5: the same analysis with AI.** Now we give the whole question to Gemini's agent (Section A.5.5),
with a prompt that names the file, the formula and the years (Section A.5.7):

> *Load https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/appA/pwt_income.csv with
> pandas. Compute the average annual growth rate of real GDP per person from 1990 to 2023 for each country,
> and show the 10 fastest-growing countries in a bar chart.*

The agent first stated its plan (box 1 in Screenshot A.18). In under a minute it wrote one cell (box 2) that
loads the file, merges the 1990 and 2023 values, computes the growth rates, picks the top ten and draws them
as a bar chart. After *Accept & Run*, it wrote a summary of its findings (box 3).

*Screenshot A.18. The agent's answer to our project: its plan (1), the top of its code (2) and its summary (3).*

**Step 6: check the AI's answer.** We go through the checklist of Section A.5.8.

*Read every line and check the formula.* The agent's code does what ours does: it keeps the years 1990 and
2023, merges them on `iso3` and uses the compound growth formula with 33 years. It even dropped Venezuela,
because "unreliable data such as Venezuela" is discussed in the notebook: it had read our Step 3 (in an
earlier run its plan said so: "due to the known data issues mentioned in Section A.7"). Without that text in
the notebook, it would have kept Venezuela.

*Check the numbers.* Our own top ten, computed with the code of Steps 2 and 3, should match the agent's bar
chart bar by bar (Guyana 8.4, China 7.6, Bosnia and Herzegovina 7.5, …):

```python
our_top10 = both.nlargest(10, "growth")[["country", "growth"]].round(1)
print(our_top10.to_string(index=False))
```

The two lists agree, so the agent got the arithmetic right. That is the easy part.

*Check the formula against the classic trap.* Suppose the agent had computed the average of the yearly
growth rates instead (Section A.5.1). For most countries the two numbers are close, but not for an economy
whose income swings a lot from year to year. Zimbabwe went through hyperinflation and a deep collapse in the
2000s:

> **Python note.** `pct_change()` computes the change from one row to the next, as a fraction, so
> `pct_change() * 100` gives the yearly growth rates in percent. `.between(1990, 2023)` keeps the years from
> 1990 to 2023, both included.

```python
zwe = pwt[(pwt["iso3"] == "ZWE") & pwt["year"].between(1990, 2023)].set_index("year")["gdp_pc"]
mean_of_yearly = (zwe.pct_change() * 100).mean()
compound = ((zwe.loc[2023] / zwe.loc[1990]) ** (1 / 33) - 1) * 100
print(f"Zimbabwe, GDP per person: {zwe.loc[1990]:,.0f} dollars in 1990, {zwe.loc[2023]:,.0f} in 2023")
print(f"average of the yearly growth rates: {mean_of_yearly:+.1f} percent a year  <- wrong")
print(f"compound average annual growth rate: {compound:+.1f} percent a year  <- right")
```

Averaging the yearly rates turns a country that became poorer into one that seems to grow by more than 4
percent a year. If an AI answer ever surprises you like this, look at the formula first.

*Look at the data behind a surprising result.* Bosnia and Herzegovina and Equatorial Guinea are third and
fourth. In the run of Screenshot A.18, the agent's summary simply says that Guyana, China and Bosnia and
Herzegovina "lead the list of high-growth nations". In an earlier run of the very same prompt, it added that
their growth reflects "a low war-era baseline and oil production". The same question can get a different report each time you ask. So do not rely on the
AI to add the context; look at the data around 1990 yourself:

```python
early = pwt[pwt["iso3"].isin(["BIH", "GNQ"]) & pwt["year"].between(1990, 1997)]
early.pivot(index="year", columns="country", values="gdp_pc").round(0)
```

Both are special cases. Bosnia and Herzegovina starts in the years of the breakup of Yugoslavia and the war
of 1992–1995, so its starting point is very low and its early estimates are uncertain. Equatorial Guinea's
income more than tripled in two years when its oil production took off in the mid-1990s. Their growth rates
are correct arithmetic, but "fastest-growing economy" needs this context.

The lesson of the project: the AI did the typing in seconds, and it did it correctly. Deciding whether the
answer is right, and what it means, still took the Python and the economics you learned in this appendix.

| | By hand (Steps 1–4) | With the agent (Step 5) |
|---|---|---|
| Time | many cells and some thinking | one prompt, about a minute |
| Formula | chosen by you | chosen by the AI; you must check it |
| Data problems (Venezuela) | spotted by looking at the data | handled only because our text mentioned them |
| Context (oil, war) | added by you | sometimes added, sometimes missing |
| Responsibility for the result | yours | still yours |

**Your turn.** Repeat the project for the years 2000 to 2023, by hand. Which economies are in the top five
now? Then ask Gemini the same question and compare its answer with yours.

**Hint.**

Change `1990` to `2000` in the `start` line, and `1 / 33` to `1 / 23`. The rest of the code can stay as it
is. In your prompt to Gemini, give the years and ask for the compound average annual growth rate.

## A.8 Going further

### Common errors and how to fix them

| Error message or problem | What it usually means | What to do |
|---|---|---|
| `NameError: name 'x' is not defined` | a typo, or the cell that creates `x` has not run yet | check the spelling; *Runtime → Run before* |
| `TypeError: can only concatenate str ...` | mixing text and numbers | convert with `str(...)` or use an f-string |
| `KeyError: 'gdp'` | a column name that does not exist | print `df.columns` and copy the exact name |
| `IndentationError` | the spaces at the start of a line are wrong | indent the body of `for`, `if` and `def` by 4 spaces |
| `SyntaxError` | a missing bracket, quote or colon | look at the line marked by the arrow and the one before it |
| `HTTPError: HTTP Error 404` | a data file name or web address is wrong | check the file name after `DATA_URL` |
| `ModuleNotFoundError` | a library is not installed | in Colab, run `%pip install name` in a cell; the chapters never need it, but Appendix B does |
| AI code uses a column or variable that does not exist | Gemini guessed a name | tell it the real names, or paste `df.columns` into the prompt |
| AI fix runs, but on made-up example data | Gemini invented data to make the error go away | reject the fix; run the cell that creates your data instead |
| AI code works now but fails after *Run all* | it relies on a variable from a cell run out of order | *Runtime → Restart session and run all*, then fix the order |
| No Gemini button or panel | the account has no access to the AI features | check the age and country rules (Section A.1), or ask your administrator |

### Where to learn more

- **Python:** the official [Python tutorial](https://docs.python.org/3/tutorial/), and
  [Python Programming for Economics and Finance](https://python-programming.quantecon.org/) by QuantEcon,
  written for economists.
- **NumPy:** [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html).
- **pandas:** the [pandas getting-started tutorials](https://pandas.pydata.org/docs/getting_started/intro_tutorials/index.html).
- **Plotly:** [Plotly Express in Python](https://plotly.com/python/plotly-express/) and the
  [Plotly Python gallery](https://plotly.com/python/).
- **ipywidgets:** the [ipywidgets documentation](https://ipywidgets.readthedocs.io/en/stable/).
- **Colab:** the [Colab FAQ](https://research.google.com/colaboratory/faq.html) and the
  [Colab welcome notebook](https://colab.research.google.com/).
- **Gemini in Colab:** Google's announcements of the
  [AI-first Colab](https://developers.googleblog.com/new-ai-first-google-colab-now-available-to-everyone/)
  and of [Learn Mode](https://blog.google/innovation-and-ai/technology/developers-tools/colab-updates/).

## Concluding remarks

- Google Colab runs Jupyter notebooks in your browser on Google's computers. It needs no installation, and it
  gives every reader the same tools. Run a notebook with *Runtime → Run all*, save your own copy in Drive,
  and delete the runtime when you are done.
- Python's basic building blocks are numbers and `**` for growth, variables, lists, `for` loops, `if`
  statements, dictionaries and functions. In this book each model equation becomes one short function.
- Gemini in Colab explains code, generates cells, explains errors, runs whole analyses as an agent, and
  tutors you in Learn Mode. It sees your notebook, so precise prompts that name your data and your formula
  get the best results.
- AI code can run and still be wrong. Read it, check one number by hand, look at the data and rerun from a
  clean start. The responsibility for the result stays with you.
- NumPy computes on whole arrays; pandas reads, filters, groups, pivots and merges data tables; Plotly draws
  interactive charts; ipywidgets adds sliders and menus that rerun a function.
- You are ready for Chapter 1, *Introduction to Macroeconomics*. Open it in Colab, choose *Runtime → Run
  all*, and keep Gemini open next to it for your questions.
