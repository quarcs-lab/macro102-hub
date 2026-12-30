# Lecture slides: 6. Growth and Ideas

The deck: https://quarcs-lab.github.io/macro102-site/slides/ch06/

## Japan grew by 8.6 percent a year, and thirty years later by only 1 percent

[8.6% → 1.0%]
[Growth of GDP per person a year in Japan, in the ten years before 1970 and in the ten years before 2000]

[Chapter 5 showed that machines alone cannot keep growth going. What made Japan grow so fast, and why did it slow down?]

Ask the room: if your country grew by 8.6 percent a year, how old would you be when income has doubled? (About 8 years from now, by the Rule of 70. At 1 percent it takes about 70 years.) Then ask: what do you think Japan did right before 1970, and what went wrong later?

The mind map on the title slide shows results of questions 4, 6, and 7. So do not leave it on the screen while students come in.

Collect two or three explanations and leave them on the board. The class comes back to this number before the end, with one explanation from each act.

The numbers are the key numbers of the country chart in the book chapter (Penn World Table 11.0). They are average yearly changes of the log of real GDP per person: 8.6 percent before 1970 and 1.0 percent before 2000. In the usual way of counting, the first one is 9.0 percent, and this is the number that the library shows in question 8.

Link back to Chapter 5: piling up machines cannot keep income per person growing, because each machine adds less than the last one. The question of today is whether ideas, the recipes for using objects, can do what machines could not.

## Today: three questions

- **Why ideas are different.** What makes a recipe unlike a machine, and who pays for it?
- **The Romer model.** Can ideas produce growth that never ends, and what sets its speed?
- **Ideas in the data.** Do raw materials run out? Is growth slowing down, and why?

These are the three acts of the deck and the three branches of the mind map on the title slide. Act I builds the economics of ideas from one property, nonrivalry. Act II puts that property into a growth model and adds back the capital of Chapter 5. Act III takes the theory to a century of commodity prices and to the growth of Japan, the United States, and other countries.

The headline result: growth in income per person comes from growth in the stock of ideas, and that comes from the number of people looking for them.

## Open your notebook

1. Scan the code, or press the button in the online slides.
2. Save a copy in your Drive, and run the first cell.
3. On a [violet] slide, you work: predict, test, explain.
4. After class, you present one question in two minutes.

[[Open the class notebook in Colab](https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch06/ch06-class-notebook.ipynb)]

[Keys: T class version or all slides, S notes and clock, B chalkboard, M menu]

Let everybody open the notebook now, and go on when the first cell has run. It installs the library of the book, so do not leave it for the first question.

The notebook has 8 questions. Each violet slide shows one of them with the same number and the same words. Walk through the room while students work, and collect two answers before you go on. Students write their prediction before they run the cell: a wrong prediction that they can explain is worth more than a right one that they cannot.

In class, press T for the class version. It keeps the slides of the plan and leaves out the others.

window.DECK_CLASS = {"page": "https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html", "minutes": 90, "notebook": "https://colab.research.google.com/github/quarcs-lab/macro102-site/blob/main/slides/ch06/ch06-class-notebook.ipynb", "sections": {"ideas": ["The economics of ideas", "the-economics-of-ideas"], "code": ["Checking the key results", "checking-the-key-results"], "fixed": ["A fixed cost leads to increasing returns", "fig.-1-a-fixed-cost-leads-to-increasing-returns"], "price": ["Pricing at marginal cost", "key-numbers-pricing-at-marginal-cost"], "software": ["Fixed costs in practice: software", "fig.-7-the-word-processor-production-function"], "romer": ["The Romer model", "the-romer-model"], "predicts": ["What the Romer model predicts", "what-the-model-predicts-1"], "path": ["The balanced growth path", "fig.-2-the-balanced-growth-path-in-the-romer-model"], "research": ["A rise in research productivity", "fig.-3-a-rise-in-research-productivity"], "share": ["A rise in the research share", "fig.-4-a-rise-in-the-research-share"], "best": ["The best research share", "key-numbers-the-best-research-share"], "combined": ["Combining Solow and Romer", "combining-solow-and-romer"], "invest": ["A rise in the investment rate", "fig.-8-output-after-a-rise-in-the-investment-rate"], "prices": ["The real price of industrial commodities", "fig.-5-the-real-price-of-industrial-commodities"], "forty": ["Beyond the six: 40 commodities", "beyond-the-six-40-commodities"], "slowdown": ["A slowdown in economic growth?", "fig.-6-a-slowdown-in-u.s.-economic-growth"], "accounting": ["Growth accounting", "growth-accounting"], "table": ["The slowdown and growth accounting", "key-numbers-the-slowdown-and-growth-accounting-table-6.2"], "world": ["Beyond the United States", "beyond-the-united-states"], "end": ["Concluding remarks", "concluding-remarks"]}};

# Why ideas are different

[Act I]

## Objects are rival; ideas are nonrival

### Objects
- Land, oil, machines, workers.
- **Rival:** when one factory uses a machine, no other factory can use it.
- This is why objects are scarce.

### Ideas
- Designs, formulas, recipes, code.
- **Nonrival:** a second factory can follow a design, and the first one still has all of it.
- An idea says how to use objects.

[Nonrival does not mean free. A patent can keep others out, but it does not use up the idea.]

Romer (1990) sorted all goods into these two groups. Ask for examples of each: a phone is an object; its design is an idea. A dose of a drug is an object; its chemical formula is an idea. Management methods count as ideas too, such as just-in-time inventories or a checklist that cuts hospital infections.

Excludability is the legal or technical ability to stop others from using a good. Patents, copyrights and trade secrets give it to some ideas for a while. Rivalry is a physical property; excludability is an institution. Keep the two apart: much of the policy debate in this chapter is about excludability.

The production function of Chapters 4 and 5 now has a time subscript on productivity: Y = A_t K^(1/3) L^(2/3), where A_t is the stock of ideas, which keeps growing.

Say it before the first question: from now on the letter A, a fixed number in Chapters 4 and 5, is the stock of ideas.

## A vocabulary of 20,000 words holds an almost endless supply of new texts

[10^430^]
[The number of different 100-word paragraphs that can be written with 20,000 words]

[Machines have diminishing returns, and raw materials are limited. Can the number of useful recipes be a limit too?]

Read the number. It comes from the book chapter, section "Model in code": with 20,000 words, there are 20,000^100 possible strings of 100 words, which is 10 to the power 100 × log10(20,000), about 10^430. Most of them are nonsense, of course, but even a tiny fraction of useful ones is a vast store.

The same logic holds for chemicals, genes, machine parts or lines of code: combining a finite set of objects in new ways gives an enormous number of possible recipes.

This is why an idea is more than one more object: the store of possible ideas is far larger than the store of raw materials.

## Two more boatyards, and a better drawing

[Notebook question 1 · 3 minutes]

[Islandia opens two more boatyards, each with as many machines K and workers L as the first. Later, a new drawing triples the ideas A.]

1. **Predict.** How many times the old output after the first step, and after both: 3 and 6, 3 and 9, or 9 and 27?
2. **Test.** Move the sliders **K** and **L** from 1 to 3. Then move **A** from 1 to 3.
3. **Explain.** Each new yard needs its own machines and workers. What about the drawing?

[**Finished early?** Move all three sliders to 2. What is the rule?]

The graph is the production function of Chapter 4, and A was a fixed number there. Now A is the stock of ideas. The graph calls it total factor productivity. The text above the graph gives the new output.

The next slides give the answer. Collect predictions first.

## Nonrivalry alone implies increasing returns

$$(\lambda A)(\lambda K)^{1/3}(\lambda L)^{2/3} = \lambda^{2}\,Y$$

| Multiply ... | by | Output is multiplied by |
|---|:---:|:---:|
| machines and workers only | 3 | 3 |
| machines, workers, **and** ideas | 3 | [9] |
| machines, workers, **and** ideas | 2 | 4 |

[All inputs become $\lambda$ times as large. Copies of the factory need new machines and workers, but no new drawing. So with a better drawing, output grows by more than $\lambda$: **increasing returns**.]

The production function is Y = A K^(1/3) L^(2/3), as in Chapter 4. Compare with the predictions of the room: 3 after the first step, and 9 after both.

This is the replication argument. A second identical factory needs its own machines and its own workers, but not its own design: both factories follow the same one. So there are constant returns to objects (the exponents 1/3 and 2/3 add to one).

Once ideas count as an input, scaling every input by λ multiplies output by λ²: doubling everything quadruples output, tripling it gives nine times as much. The book chapter checks the table with numbers (2.00, 4.00, 9.00).

Increasing returns are not an extra assumption here. They follow from nonrivalry. The next slides show the same thing through a fixed cost, which is how firms experience it.

## A new antibiotic: research first, then cheap doses

[Discovering a new antibiotic costs \$2.5 billion. After that, each dose costs \$10 to make. If a firm doubles its total spending from \$3.6 billion to \$7.2 billion, how many times more doses does it make?]

Let students compute before the reveal. A common first answer is "twice as many", which would be right without the research cost.

The calculation: with spending X and research cost F̄, the firm makes (X − F̄)/10 doses. At 3.6 billion: 1.1 billion dollars of production, 110 million doses. At 7.2 billion: 4.7 billion dollars, 470 million doses. That is more than four times as many.

## Without the fixed cost, returns are constant; with it, they are increasing

[Model figure: an antibiotic with a research cost $\bar{F}$ and \$10 a dose; spending $X$ in billions of dollars, doses $Y$ in millions. Adapted from Fig. 6.1 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: panel (a) has no fixed cost, Y = X/10. Panel (b) has the research cost, so output is zero until spending covers F̄ and then rises one for one. The black dots mark spending of 3.6 and 7.2 billion. The dashed rays from the origin show the average product, doses per billion dollars. The slider sets F̄ from 0 to 3.5 billion; the title reports the output gain from doubling spending.

Do live:

1. At F̄ = 2.5: doubling spending multiplies output by 2 in (a) and by 4.27 in (b). The annotation gives the ray slopes: 31 million doses per billion dollars at 3.6 billion, 65 at 7.2.
2. Point out that the ray to the larger scale is steeper: output per dollar rises with scale.
3. Move the slider to 0: panel (b) becomes panel (a). Then to 3.5: the gain jumps to 37, because the smaller scale barely covers the research cost.

## The larger the market, the cheaper each dose

[A new antibiotic costs \$2.5 billion to discover. After that, each dose costs \$10 to make.]

| Total spending | Doses | Doses for each billion |
|:---:|:---:|:---:|
| \$3.6 billion | 110 million | [31] million |
| \$7.2 billion | 470 million | [65] million |

$$\frac{Y}{X} = \frac{1}{c}\left(1 - \frac{\bar{F}}{X}\right)$$

$X$: spending. $\bar{F}$: cost of research. $c$: cost of one dose.

[Twice the money buys more than four times the doses, because the cost of research is paid only once.]

The slides for home show the figure. There, the output gain from twice the spending depends on the cost of research: 2.00 times without it, 2.38 with 1 billion, 3.25 with 2 billion, 4.27 with 2.5 billion, and 7.00 with 3 billion dollars. The increasing returns come only from the fixed cost of the idea.

The numbers are the slider titles and the annotation of Fig. 1.

The formula: total spending X buys (X − F̄)/c doses. Divide by X to get the average product. Without the fixed cost it is 1/c, a constant. With it, the term F̄/X shrinks as the firm grows, so each extra billion buys more doses than the last.

Equivalently, average cost per dose, c + F̄/Y, falls with scale. This is why bigger markets make more ideas worth inventing, a point that comes back in the software example and in the second question of the notebook.

## If the price equals marginal cost, nobody pays for the research

$$\pi = (p - c)\,Y - \bar{F} \qquad\Longrightarrow\qquad p = c:\ \ \pi = -\bar{F}$$

$$\text{no loss:}\quad p = c + \frac{\bar{F}}{Y}$$

- At a price $p$ of \$10, the profit $\pi$ is minus the cost of research, [−\$2.5 billion].
- With 470 million doses, it needs at least [\$15.32] a dose.

[Perfect competition pushes the price down to the cost of one more dose. Then nobody pays for the invention.]

The numbers are the book chapter's key numbers and Check 1.

An example with smaller sales: with 5.0 billion dollars, of which 2.5 are for research, the firm makes 250 million doses. At 10 dollars each they bring in 2.5 billion, so the loss is 2.5 billion.

Walk through the timing. After the drug exists, selling at marginal cost looks fine: each dose covers its own cost. But before the research is done, a firm that expects to sell at marginal cost will never spend the 2.5 billion. So the price has to exceed marginal cost at some point, or the research must be paid for some other way.

This is where Adam Smith's invisible hand runs into trouble. With increasing returns, the competitive price cannot cover all costs.

The wedge has a cost too: a price above marginal cost keeps out buyers who would pay more than the cost of making one more dose, but less than the price. One price cannot both reward invention and spread an existing idea as widely as possible.

## A price above marginal cost is not always profit

[A dose costs \$10 to make and sells for \$15.32. So the firm makes a profit of \$5.32 on every dose.]

[With 470 million doses, \$5.32 a dose gives \$2.5 billion. This is exactly the cost of research, so the profit is [zero].]

The numbers are those of the slide before: 5.32 times 470 million is 2.5 billion dollars.

A student can answer that many drug companies do earn large profits. That is a fair point: a patent lets a firm set a price above 15.32. The slide says only that the gap between the price and the cost of one more dose is no proof of it. We must count the cost of research first, and also the cost of the ideas that failed.

Ask: what happens to the price that covers the cost when the market is ten times smaller? (The research cost of each dose is ten times as large. Practice problem 1 uses this for antibiotics that doctors keep in reserve.)

## Software: a huge fixed cost, almost no cost per copy

[A word processor with perfect speech recognition costs \$100 million to write, and each copy costs \$1 to distribute. How many copies must the firm sell to break even at \$20 a copy? At \$2?]

This is a worked exercise in the textbook. Ask students to set up the break-even condition first: revenue p·Y must cover the fixed cost plus the cost of the copies, 100 + Y (in millions). So Y = 100/(p − 1).

Most students get the \$20 case quickly. The \$2 case is the point: at a low price, the firm needs a huge market.

## The production function curves up from the origin

[Model figure: a word processor with a development cost of \$100 million and \$1 a copy. Adapted from Fig. 6.7 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612), which illustrates a worked exercise.]

How to read it: spending X (millions of dollars) on the horizontal axis, copies Y (millions) on the vertical. The production function is flat at zero up to 100 million and then rises one for one. The dot marks the break-even point at the price set by the slider (2 to 100 dollars).

Do live:

1. At \$20: break-even at 5.26 million copies.
2. Slide to \$100: only 1.01 million. Slide to \$2: 100 million.
3. Point at the shape: spending 200 million gives 100 million copies, but spending half as much gives none. That is increasing returns in its starkest form.

## Low prices are possible only with huge markets

| Price per copy | \$2 | \$3 | \$5 | \$10 | \$20 | \$50 | \$100 |
|------------------------------|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Copies to break even (millions) | [100] | 50 | 25 | 11.11 | [5.26] | 2.04 | 1.01 |

$$\text{break even:}\quad pY = 100 + Y \quad\Longrightarrow\quad Y = \frac{100}{p-1}$$

[At the marginal cost of \$1 the firm loses its whole \$100 million. Scale matters: a bigger market lets a firm survive at a lower price.]

The numbers are the slider titles of Fig. 7 and the book chapter's key numbers (profit at a price of \$1: −100 million dollars).

Each halving of the markup roughly doubles the market the firm needs. This is why software, music, films and drugs are sold far above the cost of one more copy, and why the size of the market matters so much for the incentive to invent.

Ask: open-source software such as Linux is sold at a price of zero. Who pays for it? (Volunteers, companies that use it, people building a reputation. Profit is not the only motive for creating ideas.)

## Do large countries win?

[Notebook question 2 · 3 minutes]

[In a large country, many people can invent, and many buyers share the cost of research. India has 1.4 billion people.]

1. **Predict.** Across 150 countries, are the people of large countries richer, poorer, or is there no clear pattern?
2. **Test.** Run the cell. Find India, and then the richest countries of the graph.
3. **Explain.** Where do the ideas in your phone come from? What does this say about the size of a country?

[**Finished early?** Write **"Switzerland"** in the place of "India". How can so few people be so rich?]

The slides before give good reasons to expect that large countries are richer. Let students say this first. Both axes are ratio scales. The graph leaves out countries with fewer than one million people.

The next slides give the answer. Collect predictions first.

## Ideas cross borders, so large countries are not richer

| 2023 | People | GDP per person, dollars of 2021 |
|:-----------------------------|:---:|:---:|
| India | 1,438 million | \$8,948 |
| United States | 344 million | \$72,887 |
| Switzerland | 8.9 million | [\$89,957] |

- Across 150 countries, there is no clear pattern.
- Ideas travel with trade, firms, licenses, and people. A small country can use the ideas of the whole world.

[What counts is the number of people **anywhere** who create ideas, and not the population of one country.]

Compare with the predictions of the room. In the graph of the notebook, a population that is 1 percent larger goes with a GDP per person that is 0.1 percent lower, and the interval includes zero (Penn World Table 11.0, US dollars of 2021 at international prices). So the data show no clear slope. This is a pattern across countries, and no proof of a cause.

The reasons that the class gave before the question are not wrong. More inventors and more buyers are good for ideas. But ideas are nonrival across borders as well as across firms, as long as countries can access them.

Keep this slide in mind for the next act. The Romer model is best read as a model of the ideas of the whole world. Each country then sits somewhere below this frontier. Its place depends on its investment, its institutions, and its access to ideas.

## Paying for ideas: patents, public money or prizes?

[Somebody must pay for research, and a price at marginal cost does not. Who should?]

### Patents and copyrights
- A price above cost rewards the inventor.
- It also keeps out people who would pay the cost of one copy.
- Do they slow down later research? The studies disagree.

### Public money and prizes
- Public research leads to private patents.
- Prizes pay only for results.
- But someone must choose the goals, and taxpayers pay.

Left column. Patents give a temporary monopoly in exchange for publishing the idea. Williams (2013, Journal of Political Economy) finds that Celera's intellectual property on human genes was followed by less later research and fewer products on those genes. Sampat and Williams (2019, American Economic Review) find that gene patents themselves had no clear effect on follow-on innovation. Budish, Roin and Williams (2015, American Economic Review) show that fixed patent lengths tilt cancer research toward drugs that can be tested quickly. Moser (2005, American Economic Review) finds that countries without patent laws in the nineteenth century invented as much, but in industries where secrecy worked.

Right column. Azoulay, Graff Zivin, Li and Sampat (2019, Review of Economic Studies) use quirks in how the U.S. National Institutes of Health allocates grants and find that public biomedical funding produces substantial private-sector patenting. Kremer (1998, Quarterly Journal of Economics) proposes that governments buy out patents and put the ideas in the public domain. Kremer, Levin and Snyder (2020, AEA Papers and Proceedings) review advance market commitments, such as the one for pneumococcal vaccines in poor countries.

The trade-off from the model: any wedge between price and marginal cost rewards invention but limits use; public funding avoids the wedge but needs taxes and someone to choose the research. Ask the policy students: which mix would you choose for vaccines, for software, for basic science?

# The Romer model

[Act II]

## The Romer model: goods, ideas and people

| What the model assumes | Equation | Parameter |
|------------------------------|:---:|:---:|
| Workers make goods with all the ideas | $Y_t = A_t^{\gamma}L_{yt}$ | $\gamma$ |
| Researchers make new ideas | $\Delta A_{t+1} = \bar{z}L_{at}$ | $\bar{z}$ |
| Everybody makes goods or ideas | $L_{yt} + L_{at} = N_t$ | |
| The population grows | $\Delta N_{t+1}/N_t = \bar{n}$ | $\bar{n}$ |
| A fixed share does research | $L_{at} = \bar{\ell}N_t$ | $\bar{\ell}$ |

[There are no machines, so we see only what ideas do. $\gamma$ says how much ideas matter, and $\bar{z}$ how many ideas a researcher finds in a year.]

Five equations, five unknowns in every year: output Y, the stock of ideas A, goods workers L_y, researchers L_a and population N.

Capital comes back at the end of the act.

The parameters: γ is the degree of increasing returns, how much ideas matter in production (scaling ideas and workers by λ multiplies output by λ^(1+γ)). z̄ is research productivity, new ideas per researcher per year. n̄ is population growth, and ℓ̄ is the research share.

The stock of ideas is like a library that is never emptied: each year researchers add z̄ L_a new blueprints, and nothing is lost.

The research share is a rule of thumb, like the investment rate s̄ in the Solow model. In Romer's original paper, patents and monopoly profits decide how many people do research, and markets tend to choose too few.

## Income depends on all ideas, not on ideas per person

$$y_t = \frac{Y_t}{N_t} = A_t^{\gamma}\,(1-\bar{\ell})$$

- One new idea helps **every** worker at once.
- In the Solow model, $y = \bar{A}k^{1/3}$ depends on capital **per person**.

[A new machine helps one worker. A new idea helps everybody.]

How to get there. Step 1: L_a = ℓ̄N and L_y = (1 − ℓ̄)N. Step 2: divide output by N. What this means for growth comes after the next question.

The key contrast with Chapter 5: in the Solow model, adding people dilutes capital per person. In the Romer model, adding people adds researchers, and their ideas are shared by everyone.

## The population grows more slowly

[Notebook question 3 · 4 minutes]

[Islandia uses only its own ideas. Now its population growth falls from 5 to 2 percent a year. The share of researchers stays the same.]

1. **Predict.** In the long run, does income per person grow faster than before, at the same rate, or more slowly?
2. **Test.** Move the slider **n** from 0.05 to 0.02, and look at the slope of the path.
3. **Explain.** Fewer new mouths to feed, and fewer new minds: which one decides here, and why?

[**Finished early?** Move **n** back to 0.05, and **gamma** from 0.6 to 0.3. What do ideas do now?]

On a ratio scale the slope of the path is the growth rate. In the first year nothing changes, because the stock of ideas is still the old one, so compare the slopes at the end. Many students remember Chapter 5, where more people make capital per person smaller.

The next slides give the answer. Collect predictions first.

## Income per person grows at $\gamma\bar{n}$, in four steps

| Step | Reason |
|:----------------------------------------------|:------------------------------------------------------|
| $g_A = \dfrac{\bar{z}\bar{\ell}N_t}{A_t}$ | the new ideas of a year, divided by the old ideas |
| $g_A^* = \bar{n}$ | the star is the long run: ideas grow as fast as people |
| $g_y = \gamma\, g_A$ | from $y_t = A_t^{\gamma}(1-\bar{\ell})$, and $1-\bar{\ell}$ is constant |
| $g_y^* = \gamma\bar{n} = 0.6 \times 2\% = 1.2\%$ | before, it was $0.6 \times 5\% = 3\%$ |

[More people, more researchers, more ideas. Each idea helps everybody. This is the engine that the Solow model does not have.]

Answer to the question: growth becomes slower, from 3 to 1.2 percent a year. Write the first line on the board and let students do the second one. A star marks the **balanced growth path**, the path on which every growth rate is constant.

Line 2 in words: g_A is constant only if ideas grow as fast as people. If ideas grew more slowly than the number of researchers, the fraction in line 1 would rise, and growth would speed up. If ideas grew faster, it would fall. So it settles where both grow at the same rate, the rate of the population. Rearranging line 1 gives the stock of ideas on this path, A* = z̄ℓ̄N/n̄.

In the graph of the notebook the slope does not change at once. In year 0 the stock of ideas is still the old one, so growth is 3 percent and then slows down for decades. After 75 years output per person is 5.28, and not 12.26.

With yearly steps the growth rate is (1 + n̄)^γ − 1: 2.97 percent before and 1.2 percent after. The rule γn̄ is an approximation for small rates, and the text above the graph says so.

For fast students: with γ = 0.3 and n̄ = 5 percent, growth is 1.5 percent.

## Long-run growth equals the degree of increasing returns times population growth

$$g_y^* = \gamma\bar{n}$$

- $\gamma$ is the degree of increasing returns: how much ideas matter.
- $\bar{n}$ is the growth of the number of people, and so of researchers.
- With $\bar{n} = 0$ there is no growth in the long run.
- Ideas cross borders. So $N_t$ counts the people **anywhere** who create ideas, and $\gamma\bar{n}$ is the growth of the world frontier.

The growth rule for powers gives g_y = γ g_A, and g_A = n̄ on the balanced growth path.

Read with the population of one country, the model says that large countries should be richer, and they are not. That is why N is the population of the world that creates ideas.

Two textbook cases, from the book chapter: γ = 2 and n̄ = 1 percent give 2 percent growth; γ = 1/2 and n̄ = 4 percent also give 2 percent.

Why ideas grow with researchers rather than faster: Romer's original version let the growth rate of ideas rise with the number of researchers. Then growth itself would keep speeding up as population grows. U.S. growth has stayed close to 2 percent a year for more than a century, with no such acceleration, so the version here fixes that.

## Drawing the balanced growth path

[With $\gamma = 0.7$ and a population that grows by 5% a year, what does the path of output per person look like on a ratio scale? And on a linear scale?]

Remind students of the ratio scale from Chapter 3: equal distances mean equal percentage changes, so constant growth is a straight line. Ask them to sketch both versions on paper before the figure appears.

## On a ratio scale, the Romer economy grows along a straight line

[Model figure: the balanced growth path of the Romer model with $\bar{n} = 0.05$, output per person relative to 2025. Adapted from Fig. 6.2 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: output per person from 2025 to 2100, relative to its 2025 level. The slider sets γ from 0.2 to 1; the buttons switch between a ratio and a linear vertical scale. The title reports the simulated growth rate, γ·n̄, and output in 2100 relative to 2025.

Do live:

1. At γ = 0.7: growth of 3.47 percent a year (γn̄ = 3.50 percent; the small gap is the yearly step, 1.05^0.7). By 2100 output per person is 13.0 times its 2025 level.
2. Switch to the linear scale: the same path now curves upward, because constant percentage growth adds more dollars every year.
3. Move γ down to 0.4: about 2 percent a year, close to U.S. history.

## Small differences in $\gamma\bar{n}$ compound into large differences in income

| Importance of ideas $\gamma$ | 0.2 | 0.4 | 0.6 | 0.7 | 1.0 |
|------------------------------|:---:|:---:|:---:|:---:|:---:|
| Growth a year ($\bar{n} = 5\%$) | 0.98% | 1.97% | 2.97% | [3.47%] | 5.00% |
| Output in 2100, times 2025 | 2.1 | 4.3 | 9.0 | [13.0] | 38.8 |

[Growth is constant forever, as long as the number of researchers keeps growing.]

The numbers are the slider titles of Fig. 2.

Use the rule of 70 from Chapter 3 as a check: at 3.5 percent a year, income doubles every 20 years, so in 75 years it doubles almost four times, about 13 times its starting level.

Ask: the United States has grown at about 2 percent a year for more than 150 years. Which combinations of γ and n̄ give that? (Any with γ × n̄ ≈ 0.02, for example γ = 0.5 and n̄ = 4 percent.)

## More people do not make us poorer in the Romer model

[More people mean more mouths to feed, so there is less of everything for each person. Population growth must lower income per person.]

[This is true for objects, and in the Solow model. For ideas it is the opposite. More people mean more researchers, and everybody can use each new idea. So income per person grows *faster*, at $\gamma\bar{n}$.]

The myth is Malthusian: with fixed resources, each extra person leaves less for the others. That is true of rival goods, of objects. Ideas are nonrival, so an extra inventor's idea does not have to be shared out.

Be fair to the myth: in the Solow model of Chapter 5, faster population growth lowered steady-state income, because capital had to be spread over more workers. Both forces are real. The Romer force works through the world's stock of ideas, so it is about the number of people who can create ideas anywhere, not the population of one country.

Kremer (1993, Quarterly Journal of Economics) finds that over very long periods of history, regions and eras with larger populations had faster technological progress.

Romer's Nobel lecture puts it as a choice between "us versus them" and "us and them".

## Research becomes eight times as productive

[Notebook question 4 · 4 minutes]

[AI makes each researcher in Islandia eight times as productive. Until now, output per person grew by 3 percent a year.]

1. **Predict.** How fast does it grow in the first year, and in the long run? Choose twice: 3, 22, or 24 percent.
2. **Test.** Move the slider **z** from 1 to 8, and follow the growth rate.
3. **Explain.** The researchers stay as productive as in year 0. What happens to growth, and why?

[**Finished early?** Move **z** to 2. How fast is the first year now?]

Collect two numbers from each group. The scenario is not a forecast. A hint for a quiet room: compare the ideas of one year with the ideas that are already there.

The next slides give the answer. Collect predictions first.

## A jump in research productivity lifts the path, not its long-run slope

[Model figure: simulation of the Romer model with $\gamma = 0.6$ and $\bar{n} = 0.05$; $\bar{z}$ rises in 2050. Adapted from Fig. 6.3 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

The notebook showed the growth rate. This figure shows the path of output per person, so it adds the second half of the story: the level. In the notebook the change comes in year 0, and here in 2050.

How to read it: output per person relative to 2025, on a ratio scale. The straight lines are the old and the new balanced growth paths; the solid line is the economy. The slider sets the new research productivity from 0.5 to 10. The title reports the level effect and the growth rates in 2051 and 2100.

Do live:

1. At z̄′ = 8: the new path is 3.48 times the old. Growth is 22.4 percent in 2051, falls back to 3.2 percent by 2100, and the balanced growth rate is still 3.0 percent.
2. Point at the moment of the change: output does not jump, because the stock of ideas is what it was. It is the flow of new ideas that jumps.
3. Move the slider to 0.5: research becomes less productive, growth slows to 1.5 percent in 2051, and the economy settles on a path 0.66 times the old one.

## Growth jumps, and then it slows down to the old rate

| New $\bar{z}$ | First year | Long run | New path, times old |
|:---:|:---:|:---:|:---:|
| 0.5 | 1.5% | 3% | 0.66 |
| 2 | 5.9% | 3% | 1.52 |
| 8 | [22.4%] | [3%] | [3.48] |

$$g_{At} = \bar{n}\,\frac{A_t^*}{A_t}$$

$A_t^*$ is the stock of ideas on the new path. It is 8 times $A_t$, so ideas grow by $5\% \times 8 = 40\%$, and output per person by $1.40^{0.6} - 1 = 22\%$.

[The farther an economy is below its path, the faster it grows. When it arrives, growth is 3 percent again.]

Compare with the predictions of the room. The answer 24 percent is 8 times 3, and it forgets that a larger stock of ideas makes each new idea a smaller percentage. Other values: with z̄ = 4 the path is 2.30 times the old one and the first year has 11.6 percent, and with z̄ = 10 it is 3.98 times and 27.5 percent.

The numbers are the slider titles of Fig. 3 and the book chapter's Check 3 (22.37 percent simulated and from the formula; level effect 3.482 = 8^0.6).

The formula on the right holds in every year: ideas grow at n̄ times the ratio of the BGP stock to the actual stock. When the stock is below its BGP value, ideas grow faster than n̄, and the gap closes.

Why only a level effect? Long-run growth of ideas is pinned down by growth in the number of researchers. More productive researchers produce more ideas each year, a bigger stock, but the stock still grows at the rate of the research workforce in the long run.

## Half of the people go into research

[Notebook question 5 · 4 minutes]

[In Islandia, 3 percent of the people do research. The government raises this share to 50 percent.]

1. **Predict.** What happens to output per person in year 0: a rise, a fall of 5 percent, or a fall by almost a half? And after 75 years?
2. **Test.** Move the slider **l** from 0.03 to 0.50. Compare the paths in year 0 and at the end.
3. **Explain.** In year 0 the stock of ideas is the same. What is different, and what comes later?

[**Finished early?** Move **l** back to 0.35. Is more research always better?]

Ask for year 0 first. Most students expect that the gain comes at once. The letter l is the research share, and the graph has a ratio scale.

The next slides give the answer. Collect predictions first.

## More researchers cost output today and raise it later

[Model figure: simulation of the Romer model with $\gamma = 0.6$ and $\bar{n} = 0.05$; $\bar{\ell}$ rises from 0.03 in 2050. Adapted from Fig. 6.4 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: as in Fig. 3, with the old and new balanced growth paths and the economy's path, on a ratio scale. The slider sets the new research share from 0.05 to 0.75. The title reports the impact in 2050, the level effect and growth in 2051.

Do live:

1. At 0.35: output falls by 33.0 percent in 2050, grows 31.7 percent in 2051, and ends on a path 2.93 times the old one.
2. Point at the crossing: years pass before the economy is back above where it would have been. That is the cost of investing in ideas.
3. Move the slider to 0.65 and 0.75: the drop is deeper and the level effect smaller (2.28, then 1.78).

## The research share has a hump: the best share is $\gamma/(1+\gamma)$

| New share $\bar{\ell}$ | In the first year | New path, times old |
|:---:|:---:|:---:|
| 10% | −7.2% | 1.91 |
| 35% | −33.0% | 2.93 |
| 50% | [−48.5%] | [2.79] |
| 75% | −74.2% | 1.78 |

- **At once:** fewer people make goods. Output per person falls by $1 - 0.50/0.97$, almost a half.
- **Later:** more researchers make more ideas. The path is proportional to $(1-\bar{\ell})\,\bar{\ell}^{\gamma}$.
- It is highest at $\gamma/(1+\gamma) =$ [37.5%].

[Research is an investment: it costs output today and raises it later.]

The graph of the notebook gives 17.6 after 75 years, and not 6.41, so 2.75 times as much: almost all of the 2.79. With a share of 35 percent it gives 18.5, and the first year costs only a third. So a half is already too much, even when we look only at the long run. Two more rows: a share of 20 percent costs 17.5 percent and leads to 2.57 times the old path, and 65 percent costs 63.9 percent and leads to 2.28 times.

The numbers are the slider titles of Fig. 4 and the book chapter's key-numbers table (starting from ℓ̄ = 0.03 with γ = 0.6: 1.91 at 0.10, 2.93 at 0.35 and 0.40, 1.48 at 0.80).

The calculus: maximize ln(1 − ℓ̄) + γ ln ℓ̄. The derivative −1/(1 − ℓ̄) + γ/ℓ̄ is zero where ℓ̄/(1 − ℓ̄) = γ, so ℓ̄ = γ/(1 + γ) = 0.6/1.6 = 0.375. The book chapter finds the same maximum numerically.

The impact effect is simply 1 − (1 − ℓ̄′)/(1 − ℓ̄): it depends only on how many people leave goods production.

For the policy students: a policy that moves people into research is an investment. It lowers output now and raises it later; whether it is worth it depends on how much we value the future.

## More research is not always better

[If ideas drive growth, a country should put as many people as possible into research.]

[In the model, the path is highest at a research share of 37.5%. A share of 80% gives a path only [1.48] times the old one, far below the 2.93 at 35%, because too few people are left to use the ideas.]

The myth takes a true statement (ideas drive growth) one step too far. Ideas are only valuable if someone uses them to make goods.

Two cautions for the policy debate. First, real economies are far below the peak of the hump: researchers are a small share of the workforce, and in Romer's original model markets choose too little research, because inventors cannot capture all the benefits of their ideas. So the practical question is usually how to raise research, not how to cap it. Second, even a share below the peak lowers output for years, as Fig. 4 showed.

The number 1.48 is from the table of level effects in the book chapter.

## Some changes move the growth path up; only population growth tilts it

$$y_t^* = (1-\bar{\ell})\left(\frac{\bar{z}\bar{\ell}N_t}{\bar{n}}\right)^{\gamma} \qquad\qquad g_y^* = \gamma\bar{n}$$

| A permanent rise in ... | Growth in the long run | Level of the path | At once |
|--------------------------|:---------------:|:---------------------:|:-----------:|
| research productivity $\bar{z}$ | the same | rises | the same |
| research share $\bar{\ell}$ | the same | rises, below 37.5% | **falls** |
| population growth $\bar{n}$ | [rises] | | the same |

[A **level effect** shifts the path. A **growth effect** changes its slope. In this table only $\bar{n}$ has one.]

Compare with the slope of the path in question 3, where the population changed.

Take logs of the BGP level: ln y* = ln(1 − ℓ̄) + γ ln ℓ̄ + γ ln z̄ + γ ln N − γ ln n̄. Each coefficient is an elasticity. A 1 percent rise in z̄ raises the BGP by γ percent (the book chapter checks it: +0.599 percent with γ = 0.6).

The research share appears twice, once with a positive sign (more researchers, more ideas) and once with a negative one (fewer people making goods), so its elasticity γ − ℓ̄/(1 − ℓ̄) is positive only when ℓ̄ is small.

On impact the stock of ideas is what past research left, so output per person jumps only when the number of goods workers changes, that is, when ℓ̄ changes.

The two experiments before were the first two rows.

## Combining Solow and Romer: capital amplifies the growth of ideas

$$Y_t = A_t^{\gamma}K_t^{1/3}L_{yt}^{2/3} \qquad\qquad g_y^* = \gamma\bar{n} + \tfrac{1}{3}g_y^* \;\;\Longrightarrow\;\; g_y^* = \tfrac{3}{2}\gamma\bar{n}$$

- A new idea raises output. A part of it becomes new machines, and they raise output again.
- With $\gamma = 2/3$ and $\bar{n} = 3\%$, growth is [3%] a year. Without machines it is 2%.

[Machines cannot keep growth going alone. But they make the growth from ideas larger by one half.]

The rounds add up: 1 + 1/3 + 1/9 + ... = 3/2. Capital follows the rule of Chapter 5: the change of capital is s̄Y − d̄K.

The combined model has six equations: the five of the Romer model, with capital added to production, and the capital-accumulation equation of Chapter 5.

The derivation: output per person is y = A^γ k^(1/3)(1 − ℓ̄)^(2/3), so g_y = γ g_A + (1/3) g_k. Ideas still grow at n̄. On a balanced growth path, K/Y is constant (from the capital equation), so g_k = g_y. Substituting gives g_y = γn̄ + (1/3)g_y, and solving gives (3/2)γn̄.

The capital-output ratio: the Solow ratio s̄/d̄, with depreciation replaced by g_Y + d̄, because investment now must also keep capital growing with output. With s̄ = 0.05, d̄ = 0.02 and g_Y = 6.09 percent, it is 0.62. The book chapter's Check 5 simulates 300 years from very little capital and lands on 0.618.

Capital cannot drive growth on its own, but it multiplies whatever ideas do.

## Saving sets the level of the path; ideas set its slope

$$y_t^* = \left(\frac{\bar{s}}{g_Y^*+\bar{d}}\right)^{1/2}(A_t^*)^{3\gamma/2}\,(1-\bar{\ell})$$

| A permanent rise in ... | Long-run growth | Elasticity of the level |
|---|:---:|:---:|
| investment rate $\bar{s}$ | unchanged | +0.5 |
| research productivity $\bar{z}$ | unchanged | +1 |
| research share $\bar{\ell}$ | unchanged | +0.89 |
| population growth $\bar{n}$ | [rises] | |

The level comes from substituting K* = [s̄/(g_Y + d̄)] Y* into the production function and solving for Y*. The textbook prints the exponent on A* as 3/2, which is right only when γ = 1; for any γ it is 3γ/2. The book chapter flags this.

The elasticities use the values of Fig. 8 (γ = 2/3, n̄ = 3%, d̄ = 2%, ℓ̄ = 0.1). Every elasticity linked to ideas is 3/2 times its Romer value, for the same reason as the growth rate: capital amplifies ideas. Depreciation has an elasticity of −0.12.

The headline: every parameter except γ and n̄ has only a level effect. Saving behaves as it did in Solow; ideas set the long-run growth rate.

## Experiment: the investment rate jumps

[In the combined model, the investment rate jumps from 5% to 60% of output in 2050. Does output per person jump? Does long-run growth rise above 3% a year?]

This is a question for the room, without the notebook. It is like the Solow experiment of Chapter 5, now on top of growing ideas. Ask students to sketch the path on a ratio scale. Two things to predict: whether there is a jump on impact (no: capital takes time to build), and whether the long-run slope changes (no).

## Saving more lifts the path, not its long-run slope

[Model figure: simulation of the combined Solow–Romer model with $\gamma = 2/3$, $\bar{n} = 0.03$ and $\bar{d} = 0.02$; $\bar{s}$ rises from 0.05 in 2050. Adapted from Fig. 6.8 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: output per person on a ratio scale, with the old and new balanced growth paths. The slider sets the new investment rate from 0.05 to 0.8. The title reports the level effect and growth in 2051 and 2100.

Do live:

1. Before 2050, growth is 3 percent a year, the combined model's (3/2)γn̄.
2. At s̄′ = 0.6: no jump in 2050, growth of 26.2 percent in 2051, 3.2 percent by 2100, and a new path 3.46 times the old one.
3. Move the slider to 0.1: the path rises by 1.41 = √2, with growth of 5.6 percent in 2051.

## A twelvefold rise in saving lifts income only $\sqrt{12}$ times

| New investment rate $\bar{s}'$ | 0.1 | 0.2 | 0.3 | 0.4 | 0.6 | 0.8 |
|------------------------------|:---:|:---:|:---:|:---:|:---:|:---:|
| New path, times old | 1.41 | 2.00 | 2.45 | 2.83 | [3.46] | 4.00 |
| Growth in 2051 | 5.6% | 10.3% | 14.7% | 18.8% | [26.2%] | 32.8% |

[In the first year capital grows by 95% and output per person by 26%; then growth slows back to 3%. The level effect is $(0.6/0.05)^{1/2} \approx 3.46$.]

The numbers are the slider titles of Fig. 8 and the book chapter's Check 6 (capital grows 95.1 percent in the first year, simulated and from the transition formula; output per person 26.2 percent).

The transition formula: g_K = (g_Y + d̄)(K*/Y*)/(K/Y) − d̄. Raising s̄ from 0.05 to 0.6 multiplies the BGP capital-output ratio by 12 overnight, while the actual ratio has not moved: 0.0809 × 12 − 0.02 ≈ 0.95.

The comparison with ideas: the level elasticity of saving is only 1/2, as in Solow.

## Why growth rates differ across countries for decades

- **In the long run,** every country that can use the ideas of the world grows at the same rate, $\tfrac{3}{2}\gamma\bar{n}$.
- **For decades,** a country below its own path grows faster. A reform or a higher investment rate lifts this path, and the country has to catch up.
- **Then it slows down.** Japan and South Korea grew very fast, and later much more slowly.

[Each country is a Solow economy on top of the ideas of the world.]

In numbers, from the slides for home: when the investment rate rises from 5 to 20 percent, the path of income per person becomes 2 times as high, growth jumps to 10.3 percent in the first year, and in the long run it is 3 percent again. Saving has a level effect, as in the Solow model.

South Korea in the book chapter: 8.2 percent a year from 1980 to 1990, and 2.3 percent from 2013 to 2023.

This is the full theory of long-run growth that the textbook's three growth chapters build: the Romer model explains the trend of the frontier; Solow's transition dynamics explain why some countries grow much faster or slower than the frontier for decades.

South Korea, from Chapter 5: its investment rate rose steeply, and its access to technology improved, so its growth path moved up and it grew fast during the transition. Countries whose investment or access to ideas deteriorated fall behind instead.

What the model does not say is why some countries change their parameters and others do not. That is the question of institutions from Chapter 4.

# Ideas in the data

[Act III]

## A century of copper

[Notebook question 6 · 4 minutes]

[Between 1900 and 2000, the industry of the world used more and more copper. The copper in the ground is limited.]

1. **Predict.** Take out general inflation. What was the price of copper in 2000, compared with 1900: four times as high, the same, or a quarter?
2. **Test.** Run the cell. Point at 1900, and then at 2000.
3. **Explain.** Demand rose a lot. What must have happened to supply, and what made it possible?

[**Finished early?** Write **"oil"** in the place of "copper". Is it the same story?]

Ask for a show of hands for each of the three answers, and let one student from each group explain. The price is an index, with 100 in 1900.

The next slides give the answer. Collect predictions first.

## Real commodity prices fell for most of the century

[Data: Jacks (2019), *Cliometrica* 13(2), [real commodity prices 1850–2020](https://web.archive.org/web/20221007161341/http://www.sfu.ca/~djacks/data/boombust/), extended to 2025 with the [World Bank Pink Sheet](https://www.worldbank.org/en/research/commodity-markets) and deflated by the [U.S. CPI via FRED](https://fred.stlouisfed.org/series/CPIAUCSL); geometric mean of six industrial commodities, 1900 = 100. Chart inspired by Fig. 6.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: an index of the real prices (divided by U.S. consumer prices) of aluminum, coal, copper, lead, iron ore and zinc, combined with equal weights in logs and set to 100 in 1900. Hover over the line for the values.

Do live:

1. Hover over 1916: the World War I spike, 124.1.
2. Follow the line down to the trough in 2002: 30.1.
3. Point at the rise after 2002, to 84 in 2011, which the textbook links to the fast growth of China and India, and the fall since.

Data note: the textbook uses proprietary data and reports a fall of "almost five" times between 1900 and 2000. With open data the fall is a factor of about 3. The levels differ; the ups and downs are the same.

## Supply grew faster than demand, and new ideas can explain it

| Real price, with 1900 = 100 | |
|---|:---:|
| Copper alone, 2000 | [24.8] |
| Six commodities, 2000 | 34.5 |
| Six commodities, lowest value, 2002 | [30.1] |
| Six commodities, 2011 | 84 |
| Six commodities, 2025 | 58.9 |

[Demand rose a lot, so supply must have risen even more: new deposits, and new ways to find and extract them. New products also need less material.]

Say what is data and what is not: the falling price shows that supply grew faster than demand. That new ideas are the reason is the explanation of the model, and the graph alone does not prove it.

Compare with the predictions of the room: in 2000 copper cost a quarter of its price of 1900. The other numbers are the key numbers of Fig. 5 in the book chapter. From 1900 to 2000 the index fell by a factor of 2.9, and from 2000 to 2011 it rose by a factor of 2.43. Its highest value is 124.1, in 1916. Oil is a different story: in 2000 its real price was 2.6 times the one of 1900.

The supply-and-demand reasoning: if prices fell while demand grew, the supply curve must have shifted out by more. New ideas can do that: geological exploration, and new mining and refining techniques. New products also use less material for the same job, and this slows down demand.

Aluminum is the clearest example (in the figure with 40 commodities, for home): a new way to refine it and cheap electricity turned a precious metal into foil.

The index is a geometric mean, the average of the logs. A simple average would be dominated by one commodity whose price shoots up: in 2022 it would be 190.8 instead of 83.8, because of coal.

## Beyond the six of the textbook

[The index covers six industrial commodities. Across 40 commodities, metals, energy, grains, coffee and cotton, meat and minerals, which do you expect cost more in real terms today than in 1900?]

Let students make a short list. Common guesses: oil, gold, coffee, meat. Write them on the board and check them in the next figure.

## Most commodities got cheaper; energy and precious metals did not

[Data: Jacks (2019), *Cliometrica* 13(2), [40 real commodity prices 1850–2020](https://web.archive.org/web/20221007161341/http://www.sfu.ca/~djacks/data/boombust/); extended to 2025 with the [World Bank Pink Sheet](https://www.worldbank.org/en/research/commodity-markets) for 30 of them; deflated by the [U.S. CPI via FRED](https://fred.stlouisfed.org/series/CPIAUCSL); 1900 = 100. Chart inspired by Fig. 6.5 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: real prices on a ratio scale, each set to 100 in 1900. The textbook's six are shown; click a name in the legend to add a commodity, or double-click to show it alone. The buttons switch between the six and all lines.

Do live:

1. With the six: aluminum fell to 8 percent of its 1900 price; coal is the only one above 100, with a spike in 2022 during the energy crisis that followed Russia's invasion of Ukraine.
2. Add rubber (down to 5 percent of its 1900 price) and gold (more than four times its 1900 price).
3. Add petroleum and natural gas: energy is the main exception.

Data caveat: ten commodities have no World Bank match and stop in 2020, so check where each line ends before comparing latest values.

## 28 of 40 commodities cost less than in 1900

| Fell the most | Latest, 1900 = 100 |
|---|:---:|
| Rubber | 5 |
| Aluminum | [8] |

| Rose the most | Latest, 1900 = 100 |
|---|:---:|
| Gold | [421] |
| Petroleum | 297 |
| Beef | 232 |
| Coal | 227 |

### The Simon–Ehrlich bet
In 1980 the economist Julian Simon bet the biologist Paul Ehrlich that metal prices would fall over the next ten years. Four of the five metals are in the data, and all fell from 1980 to 1990:

chromium −12%, copper −23%, nickel −14%, tin [−77%].

The numbers are the book chapter's key numbers for the 40-commodity chart (real prices in the latest year, 1900 = 100, and the changes from 1980 to 1990).

The exceptions are mostly energy and precious metals, plus beef, lamb, tin, chromium, manganese and coffee. Ask: why might energy be different? (Demand for energy grew even faster than for materials, extraction faces depletion, and prices are affected by cartels and wars.) Why gold? (It is held as an asset, not used up.)

The bet: Simon let Ehrlich pick five metals and a ten-year window. Ehrlich, who had predicted mass shortages, paid up in 1990. The policy slide comes back to whether Simon was skillful or lucky.

## Finite resources do not have to mean rising prices

[The supply of raw materials on our planet is fixed, and demand keeps growing. So their prices must rise over time.]

[In the twentieth century, the real price of six industrial commodities fell by a factor of about 3. Today, 28 of 40 commodities are cheaper than in 1900. New ideas made the usable supply grow faster than demand.]

The myth applies a correct static argument (fixed supply plus rising demand) to a world where supply is not fixed. What is fixed is the number of atoms; what is not fixed is our knowledge of where to find them, how to extract them and how to use fewer of them.

Be careful not to overclaim. Prices rose steeply after 2002, and a few commodities, especially energy, are more expensive than in 1900. The point is that rising prices are not inevitable: whether ideas keep up with demand is an empirical question.

Ask: what would rising prices do to the incentive to find new ideas? (Raise it, which is part of why the long-run trend has been down.)

## Limits to growth: can ideas keep beating scarcity?

[Can new ideas keep growth going on a finite planet, or will resources and pollution set the limit?]

### Why ideas can win
- Most raw materials got cheaper as use soared.
- Higher energy prices brought more energy-saving inventions.
- Simon won his bet against scarcity.

### Why it is contested
- In many other decades, Simon would have lost.
- Market prices leave out pollution and carbon.
- Ideas must be steered toward clean technology.

The debate goes back to Meadows and others, The Limits to Growth (1972), which projected that resource depletion and pollution would end growth within a century.

Left column: the commodity figures above. Popp (2002, American Economic Review) shows that energy-saving patents in the United States rose with energy prices: scarcity directs research toward saving the scarce input. The Simon–Ehrlich bet, from the book chapter.

Right column: Kiel, Matheson and Golden (2010, Ecological Economics) repeat the bet for every ten-year window of the twentieth century and find that Ehrlich would often have won: the result depends on the window. Prices measure scarcity of the commodity to buyers, not the damage from burning it: carbon emissions are an externality. Acemoglu, Aghion, Bursztyn and Hémous (2012, American Economic Review) show that innovation follows profits, so without policy it keeps improving dirty technologies; a carbon price plus research subsidies can redirect it toward clean ones.

The 2018 Nobel Prize went jointly to Romer, for ideas and growth, and William Nordhaus, for climate economics: the two questions belong together. Ask the policy students: which policy would you use to steer ideas, a carbon tax, research subsidies, or both?

## Has U.S. growth slowed down?

[Since 1960, U.S. GDP per person has grown about 2% a year on average. Has the pace changed since the Great Recession of 2007–2009? Guess the 10-year average growth rate before and after.]

Ask students for two numbers. Explain why we average over ten years: a single year's growth jumps around with booms and recessions, and the trend is what the growth model is about.

## Growth was steady for half a century, then fell after the Great Recession

[Data: U.S. Bureau of Economic Analysis, [real GDP (`GDPCA`)](https://fred.stlouisfed.org/series/GDPCA) and [population (`B230RC0A052NBEA`)](https://fred.stlouisfed.org/series/B230RC0A052NBEA), via FRED; recessions from the [NBER based Recession Indicators (`USREC`)](https://fred.stlouisfed.org/series/USREC). Chart inspired by Fig. 6.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: in each year, the average growth of real GDP per person over the preceding ten years, 100 × (ln y_t − ln y_(t−10))/10. Shaded bands are recessions. The slider sets the window to 5, 10, 15 or 20 years. The title reports the means for 1960–2006 and since 2009.

Do live:

1. At 10 years: a mean of 2.2 percent from 1960 to 2006, and 1.2 percent since 2009.
2. Hover over 2016, the low point: 0.70 percent.
3. Hover over 1983 and 1985: 1.24 percent, then 2.43, the quick rebound after the 1980–82 recessions. Ask why this time was different.
4. Move the window to 5 and 20: shorter windows show more ups and downs.

## The 10-year average has recovered only partly

| 10-year average growth of U.S. GDP per person | |
|---|:---:|
| Mean, 1960–2006 (range 1.24 to 3.36) | [2.18%] |
| Mean, 2009–2018 | 0.87% |
| Lowest, 2016 | 0.70% |
| 2019 → 2025 | 1.64 → 1.82% |

[Even with seven more years of data than the textbook, growth is still below its pre-2007 mean. What is behind the slowdown?]

The numbers are the book chapter's key numbers for Fig. 6. The 10-year averages from 2019 to 2025 are 1.64, 1.2, 1.72, 1.75, 1.82, 1.86 and 1.82 percent.

The textbook's data end in 2018, at the bottom of the slump. With data to 2025, the average has risen back to about 1.8 percent, but not to 2.2.

Possible explanations come from both the short run and the long run: a legacy of the financial crisis on investment and research, or a slowdown in the arrival of new ideas. Growth accounting, next, tells us which part of growth slowed.

## Growth accounting: TFP is what is left over

$$\underset{\text{output per hour}}{g_Y - g_L} \;=\; \underset{\text{capital per hour}}{\tfrac{1}{3}(g_K - g_L)} \;+\; \underset{\text{skills of workers}}{\tfrac{2}{3}(g_{L_y} - g_L)} \;+\; \underset{\text{TFP}}{g_A}$$

- We can measure output, machines, hours, and skills. We cannot measure ideas.
- **TFP**, total factor productivity, is what is left over: the Solow residual.
- Example: output per hour +2.0%, machines give 0.8 points, and skills 0.2. So TFP is $2.0 - 0.8 - 0.2 =$ [1.0] point, half of all growth.

The derivation: take logs of Y = A K^(1/3) L_y^(2/3) and the change from one year to the next: g_Y = g_A + (1/3)g_K + (2/3)g_Ly. Subtract the growth of hours, g_L, from both sides, splitting it as (1/3)g_L + (2/3)g_L.

L is total hours worked; L_y is the effective labor input, which also rises when the workforce becomes more educated or experienced. That is the "labor composition" term.

The worked example is the book chapter's Check 7. Capital per hour contributes a third of its growth, 0.8 points; labor composition 0.2; the rest, 1.0 point, is TFP.

This splits growth into parts. It is not a causal model. Keep that in mind for the common mistake, a few slides later.

The next question uses the same split for total output, with the number of workers in the place of hours and skills.

## What slowed down in Japan?

[Notebook question 7 · 4 minutes]

[Output in Japan grew by more than 4 percent a year in the 1980s, and by only 1.5 percent a year in the 1990s.]

1. **Predict.** Growth has three sources: more machines, more workers, and productivity. Which one lost the most?
2. **Test.** Run the cell. Compare the bars of the 1980s and of the 1990s.
3. **Explain.** Nobody measures productivity directly. What can be hidden in this number, apart from new ideas?

[**Finished early?** Choose the United States under "Find a country". When was its best decade for productivity?]

The bars are the three terms of the equation on the slide before. Here labor is the number of workers, so the work of better educated people counts as productivity. The graph is about total output, and not output per person.

The next slides give the answer. Collect predictions first.

## In Japan, productivity growth fell from 2.4 points to zero

| Japan, average for one year | 1970s | 1980s | 1990s | 2000s | 2010s |
|----------------------------|:---------:|:---------:|:-----------:|:---------:|:---------:|
| Growth of output, percent | 4.7 | 4.3 | 1.5 | 0.5 | 1.2 |
| From machines, points | 2.9 | 1.6 | 1.3 | 0.4 | 0.2 |
| From workers, points | 0.5 | 0.4 | 0.2 | −0.2 | 0.4 |
| From productivity, points | 1.3 | [2.4] | [0.0] | 0.3 | 0.6 |

[Growth fell by 2.8 points in the 1990s, and 2.3 of them are productivity.]

[Data: Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015), computed with `pymacro102`. The share of capital is 0.33. The 1970s begin with 1971.]

Compare with the predictions of the room. Many students choose the number of workers, because they know that Japan is getting older. Workers explain less than 0.2 points of the change from the 1980s to the 1990s. Before rounding, productivity gave 2.37 points in the 1980s and 0.02 in the 1990s, so the loss is 2.3 and not 2.4.

Read the row of productivity. It is a residual: it holds new ideas, but also longer or shorter hours, better or worse skills, machines that stand still in a slump, and every error of the data. So the table says where growth was lost, and not why.

Machines still gave 1.3 points in the 1990s. In the model this cannot last, because without new ideas machines run into diminishing returns. In the data it did not last: 0.4 points in the 2000s, and 0.2 in the 2010s.

For fast students: in the United States the best decade for productivity was the 1990s, with 1.6 points.

## Both U.S. slowdowns were mostly slowdowns in TFP growth

| United States, % a year | 1948–73 | 1973–95 | 1995–2003 | 2003–21 | 2003–25 |
|----------------------------|:---------:|:---------:|:-----------:|:---------:|:---------:|
| Output per hour | 3.3 | 1.5 | 3.2 | 1.9 | 1.8 |
| Contribution of capital per hour | 1.0 | 0.8 | 1.4 | 0.8 | 0.7 |
| Skills of workers | 0.2 | 0.2 | 0.3 | 0.3 | 0.3 |
| TFP | [2.1] | [0.5] | 1.5 | 0.8 | 0.8 |

[TFP is the part of growth that the Romer model links to new ideas.]

Point first: the United States slowed down too, once after 1973 and once after 2003. Read the last row only.

The numbers are the book chapter's growth-accounting table, computed from the Bureau of Labor Statistics indexes. The last column extends the textbook's table to 2025. Our numbers match the textbook's to 0.1 point; three cells differ by 0.1 because the BLS has revised its data.

Read the TFP row: 2.1 percent a year before 1973, 0.5 from 1973 to 1995, a burst of 1.5 during the information-technology boom of 1995–2003, and 0.8 since. Capital per hour and labor composition change much less.

Ask: what happened in the mid-1990s? (Computers and the internet spread through the economy; the productivity gains came largely in the sectors that made or used information technology.)

Labor composition, the third row, is the part of better education and experience of the workers. These data count hours of work, so they are not the same as those of question 7.

## Growth accounting does not tell us what caused growth

[Machines account for about a third of U.S. growth. So investment in machines caused a third of growth.]

[Take the model with ideas and machines, and $\gamma = 1$. Ideas grow by 1.0%, and output per hour by 1.5%. Accounting gives [0.5] points to machines. But ideas cause all of it: without them, nobody would build these machines.]

The numbers are the book chapter's Check 7: on the balanced growth path with γ = 1, g_y = (3/2)g_A, and capital per hour grows as fast as output per hour, so equation (10) credits (1/3)(1.5) = 0.5 points to capital and the remaining 1.0 to TFP.

The lesson: accounting splits growth into proximate sources, not ultimate causes. Without TFP growth, capital would stop growing too, as in the Solow model. So the true contribution of ideas is larger than the TFP row of the table.

A second test from the model: on a balanced growth path, output per hour and capital per hour grow at the same rate. An economy whose capital per hour grows much faster is still in transition.

## Was the slowdown only American?

[Did other rich countries slow down after 2007 too? What about large, poorer economies such as China and India?]

Ask students to predict separately for the rich countries near the frontier and for countries far below it. Recall the combined model: frontier countries grow with world ideas; countries below their paths grow faster while they catch up.

## Growth slowed after 2007 in every G7 country, but rose in China and India

[Data: [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (`rgdpna` / `pop`; Feenstra, Inklaar and Timmer 2015), 185 countries; regions: [World Bank country groups](https://datahelpdesk.worldbank.org/knowledgebase/articles/906519-world-bank-country-and-lending-groups). Chart inspired by Fig. 6.6 in Jones (2024), [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612)]

How to read it: the same 10-year average growth of GDP per person, for any of 185 countries. The menu picks a region; clicking a country in the legend adds it. It starts with the United States, China and India.

Do live:

1. Point at China and India rising above the United States after 2009.
2. Pick East Asia & Pacific and add Japan: 8.6 percent a year in 1970, 1.0 in 2000. Japan's slowdown came decades earlier and was deeper.
3. Pick Europe & Central Asia and add Italy: its ten-year average is negative from 2010 to 2018, and again in 2020. From 2009 to 2023 as a whole, Italy grew by about 0.5 percent a year.

Data note: many series start in 1960, 1970 or 1990, so a country's 10-year average appears only ten years after its data begin. For the United States the PWT numbers differ from the BEA's by at most 0.2 points.

## The frontier slowed; countries catching up sped up

| GDP per person, average ten-year growth | 1960–2006 | 2009–2023 |
|------------------------------------|:------------:|:------------:|
| United States | 2.2% | [1.0%] |
| Japan | 4.5% | [0.6%] |
| Germany | 3.0% | 1.1% |
| Italy | 3.2% | −0.3% |
| China | 5.4% | [7.8%] |
| India | 2.3% | 4.9% |

[The **frontier** is where the best ideas are used. In the model, it slows down when ideas grow slowly. A country far below it grows fast while it catches up.]

Read the table with care. Each number is the average of the ten-year growth rates of all years in the period, as in the figure. So the column 2009–2023 looks back to 1999, and it includes the crisis of 2007–2009. From 2009 to 2023 alone, growth was higher: about 1.6 percent a year in the United States, 1.1 in Japan, and 0.5 in Italy.

The numbers are the book chapter's key numbers for the country chart (Penn World Table 11.0).

Every G7 country grew more slowly in 2009–2023 than in 1960–2006. Japan's growth fell earlier: its 1960–2006 average includes the fast catch-up of the 1960s.

China and India grew faster after 2009 than before: they are far below the frontier, and their reforms moved their growth paths up. In the combined model, they are in a long transition.

Ask: what will happen to China's growth as it gets closer to the frontier? (It should slow toward the frontier's rate, as Japan's did.)

## Is growth slowing down for good?

[Will productivity grow slowly for a long time? Can artificial intelligence change this?]

### The pessimists
- The greatest inventions are behind us.
- Ideas are getting harder to find.
- Free apps that GDP does not count cannot explain the slowdown.

### The optimists
- AI can change how we make goods.
- AI can also speed up research. In the model, a higher $\bar{z}$ gives decades of fast growth.

Left column. Gordon (2016, The Rise and Fall of American Growth) argues that electricity, sanitation, antibiotics and the internal combustion engine transformed life in a way that email and smartphones cannot repeat. Bloom, Jones, Van Reenen and Webb (2020, American Economic Review) show that the number of researchers has risen steeply while productivity growth has not, so each researcher produces less growth over time: research productivity is falling, in the economy and in specific fields such as computer chips and crop yields. Syverson (2017, Journal of Economic Perspectives) finds that the gains from free digital goods are too small to explain the missing growth.

Right column. Brynjolfsson and McAfee (2014, The Second Machine Age) argue that machine learning and robots will raise productivity sharply. Agrawal, McHale and Oettl (2019, in The Economics of Artificial Intelligence) model AI as a tool that helps researchers find useful combinations of existing ideas, which is a rise in z̄. Fig. 3 showed what that does: a level effect and decades of fast growth, though not a permanent rise in the growth rate.

For the policy students: what would you do to raise z̄ or ℓ̄? Research funding, education in science and engineering, immigration of researchers, competition policy. Each has costs and uncertain effects.

## "If growth needs a growing population, does growth end when population stops growing?"

[A skeptic says: "In the Romer model, growth is $\gamma\bar{n}$. World population growth is slowing, and it may become negative. So growth will stop."]

[Reply: this is what the model says, and economists take it seriously. But what counts is the number of people who create ideas. It can grow for a long time: with more education, a larger research share, and billions of people in poorer countries who join the frontier.]

Take the objection seriously: in the model, ideas grow with researchers, and researchers are a share of the population. If the population stops growing and the share is fixed, the stock of ideas grows ever more slowly in percentage terms, and so does income.

Jones (2022, American Economic Review, "The End of Economic Growth? Unintended Consequences of a Declining Population") makes exactly this point: if population declines, an economy can end up with living standards that stagnate, as the stock of ideas stops growing. He calls it the "empty planet" result.

The reply has three parts. First, the research share can rise: in the past century the number of researchers in rich countries grew far faster than population, because of mass education. Second, most of the world's people live in countries far from the frontier; as they become richer and better educated, many more become idea creators. Third, research productivity z̄ can rise too, for example with AI, though in the model that gives a level effect, not lasting growth.

Ask: which policies would you consider if the number of researchers stopped growing? (Education, immigration of researchers, research subsidies, family policy.) Each one is a choice about the parameters ℓ̄ and n̄.

## Two minutes about growth in one country

[Notebook question 8 · to present after class · 4 minutes]

[Tell the story of growth in one country since 1970, with one graph and one number.]

1. **Choose.** Take one country, and write what you expect: was its growth steady, or did it change? What gave more, machines, workers, or productivity?
2. **Look.** Write its name in the first line, and run the three cells one after another. If a cell has no data, go on with the next one.
3. **Prepare.** Keep one graph. Write the fact, the number, and what you do not know yet.

Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. The first graph has 185 countries. The other two need complete data since 1970, so they leave out many countries, and the cell says so. The second graph has no data for the states that became independent around 1990, such as Kazakhstan, Uzbekistan, Russia, and Ukraine. The third one has about 110 countries, and also leaves out Nepal, Laos, and Mongolia. These students use the first graph. Venezuela is left out of both, because hyperinflation broke its data.

This question has no answer in the slides. Every student brings a different one.

## Back to Japan: each part of this lecture explains a piece

- **Ideas are nonrival.** Japan could use the ideas of the whole world.
- **Catching up ends.** A country far below its path grows fast, 8.6% a year, and then slows down.
- **Productivity stopped.** It gave 2.4 points of growth in the 1980s, and nothing in the 1990s.

[From 2000 to 2023, Japan grew by 0.7% a year and the United States by 1.2%. The model does not say why Japan is slower.]

Return to the two numbers of the first slide, 8.6 and 1.0 percent, and to the explanations on the board. Ask one student to explain them now with the three acts, in three sentences.

Act I: the reason why catching up is possible at all. Before 1970, Japan did not have to invent everything again. A machine must be built again in each country, and a design does not.

Act II: the principle of transition dynamics. The model explains fast growth by the distance to the own path. It gives no date for the end of the fast growth.

Act III: growth accounting for total output, with 4.3 percent a year in the 1980s and 1.5 percent in the 1990s. The first slide has output per person, so its numbers are not the same.

What stays open: a slower frontier explains a part of the slowdown everywhere, but Japan grew more slowly than the United States also after 1990: 1.0 and 2.4 percent a year from 1990 to 2000 (both from the library, with the Penn World Table). The chapter does not answer why. A good idea of a student can become a presentation.

## What to remember from this chapter

- **Ideas are nonrival.** So machines, workers, and ideas together have increasing returns, and a price at marginal cost cannot pay for research.
- **Growth in the long run** comes from ideas, and ideas come from people: $g_y^* = \gamma\bar{n}$, and $\tfrac{3}{2}\gamma\bar{n}$ with machines.
- **Level effects:** research productivity, the research share, and saving lift the path. They do not change its slope.
- **In the data,** many raw materials became cheaper, and slowdowns are mostly slowdowns of productivity.

Ask each student to write one sentence that answers the question of the second act: can ideas keep income growing forever? A good answer: yes, as long as the number of people creating ideas keeps growing; saving and research policies change the level of the path, not its long-run slope.

This closes the part on long-run growth (Chapters 3 to 6). The open question is why some countries have the parameters, investment, research and access to ideas, that put them on high paths, and others do not.

##

Walk the three branches of the mind map in about a minute each: why ideas are different (cyan), the Romer model (lavender), ideas in the data (green). Click the image to zoom in.

## Growth that lasts comes from nonrival ideas; saving and research policies move the level of the path, not its slope

[Next: Chapter 7, The Labor Market, Wages and Unemployment]

The growth chapters end here. Chapter 4 explained income levels with a production function; Chapter 5 made capital endogenous and found its limits; this chapter made ideas endogenous and found the engine of growth.

Chapter 7 turns to the labor market: why wages rise with productivity, and why some people who want a job cannot find one.

## Sources

- **Figs. 1, 2, 3, 4, 7 and 8, the economics of ideas and the Romer and Solow–Romer models.** Model figures adapted from Figs. 6.1 to 6.4, 6.7 and 6.8 in Jones (2024).
- **Fig. 5, commodity prices.** Jacks, D. (2019), "From Boom to Bust: A Typology of Real Commodity Prices in the Long Run," *Cliometrica* 13(2), [doi:10.1007/s11698-018-0173-5](https://doi.org/10.1007/s11698-018-0173-5); [World Bank, Commodity Price Data (Pink Sheet)](https://www.worldbank.org/en/research/commodity-markets); [U.S. BLS, CPI (`CPIAUCSL`), via FRED](https://fred.stlouisfed.org/series/CPIAUCSL). Inspired by Fig. 6.5 in Jones (2024).
- **Fig. 6, U.S. and world growth.** U.S. BEA, [`GDPCA`](https://fred.stlouisfed.org/series/GDPCA) and [`B230RC0A052NBEA`](https://fred.stlouisfed.org/series/B230RC0A052NBEA), and NBER recessions ([`USREC`](https://fred.stlouisfed.org/series/USREC)), via FRED; [Penn World Table 11.0](https://www.rug.nl/ggdc/productivity/pwt/) (Feenstra, R., R. Inklaar and M. Timmer 2015, *American Economic Review* 105(10), [doi:10.34894/FABVLR](https://doi.org/10.34894/FABVLR)); regions: [World Bank country groups](https://datahelpdesk.worldbank.org/knowledgebase/articles/906519-world-bank-country-and-lending-groups). Growth accounting: U.S. Bureau of Labor Statistics, total factor productivity indexes. Inspired by Fig. 6.6 and Table 6.2 in Jones (2024).
- **Paying for ideas.** Williams, H. (2013), *Journal of Political Economy* 121(1); Sampat, B. and H. Williams (2019), *American Economic Review* 109(1); Budish, E., B. Roin and H. Williams (2015), *American Economic Review* 105(7); Moser, P. (2005), *American Economic Review* 95(4); Azoulay, P., J. Graff Zivin, D. Li and B. Sampat (2019), *Review of Economic Studies* 86(1); Kremer, M. (1998), *Quarterly Journal of Economics* 113(4); Kremer, M., J. Levin and C. Snyder (2020), *AEA Papers and Proceedings* 110.
- **Limits to growth.** Meadows, D. H., D. L. Meadows, J. Randers and W. Behrens (1972), *The Limits to Growth*, Universe Books; Popp, D. (2002), *American Economic Review* 92(1); Kiel, K., V. Matheson and K. Golden (2010), *Ecological Economics* 69(7); Acemoglu, D., P. Aghion, L. Bursztyn and D. Hémous (2012), *American Economic Review* 102(1).
- **The slowdown.** Gordon, R. (2016), *The Rise and Fall of American Growth*, Princeton University Press; Bloom, N., C. Jones, J. Van Reenen and M. Webb (2020), *American Economic Review* 110(4); Syverson, C. (2017), *Journal of Economic Perspectives* 31(2); Brynjolfsson, E. and A. McAfee (2014), *The Second Machine Age*, W. W. Norton; Agrawal, A., J. McHale and A. Oettl (2019), in *The Economics of Artificial Intelligence*, University of Chicago Press.
- **Population and ideas.** Kremer, M. (1993), *Quarterly Journal of Economics* 108(3); Jones, C. I. (2022), *American Economic Review* 112(11).
- **The model.** Romer, P. (1990), *Journal of Political Economy* 98(5).
- **Textbook.** Jones, C. I. (2024). [*Macroeconomics*, 6th ed.](https://wwnorton.com/books/9781324063612) W. W. Norton.
- **Book chapter, with the data, code and every figure.** [Intermediate Macroeconomics: An Interactive Python Approach, Chapter 6](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html).

## Three questions that the book answers

1. Doctors keep some antibiotics in reserve, so few doses are sold. Who can pay for the invention? (Practice problem 1)
2. In 2014 chips improved as fast as in 1971, but with 18 times as much research. Are ideas getting harder to find? (Practice problem 3)
3. A politician promises the gains from AI within ten years. Is that right? (Practice problem 10)

[Read and run Chapter 6 online](https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html). Each problem has a hint and a solution.

Do not answer the three questions. They show what the book adds to this class: practice problems with a hint and a solution. Give the first one as preparation for the next class if you want.
