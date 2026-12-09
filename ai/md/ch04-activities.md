# Class activities: 4. A Model of Production

The interactive layer of the chapter's AhaSlides deck (polls, quizzes, categorise, match pairs, ...): each activity with its answer and the instructor's notes.

## Learning goals of the session

- I can explain constant returns to scale and diminishing returns to one input
- I can solve the production model for output, the wage and the rental price
- I can explain why labor gets two-thirds of output and capital one-third
- I can split an income gap between countries into a capital part and a TFP part

## Activities

### R1 · qr · core

**Notes for the instructor:** Students join at ahaslides.com with the code on screen or by scanning the QR code. Names are required, so the leaderboard and the spinner wheels show real names. Keep this slide up while the room settles and watch the participant count rise.
*Source: routine*

### R2 · wordcloud · core

**Prompt:** why are some countries so much richer than others?
**Notes for the instructor:** Warm-up, no right answer. Expect words such as machines, technology, education, institutions, corruption, resources, geography. Do not correct anyone. The same prompt returns at the end of class: by then the room should be able to sort these words into capital and productivity.
*Source: routine*

### R3 · scale · core

**Prompt:** how confident are you before we start?
**Items:** I can explain constant returns to scale and diminishing returns to one input; I can solve the production model for output, the wage and the rental price; I can explain why labor gets two-thirds of output and capital one-third; I can split an income gap between countries into a capital part and a TFP part
**Notes for the instructor:** Baseline on four learning goals of the chapter, 1 to 5. The same statements return after the exit ticket. Read the averages aloud without comment.
*Source: learning goals*

### R4 · qa · core

**Prompt:** ask them here at any time during class
**Notes for the instructor:** Q&A is open on every slide. Questions can be anonymous; upvotes push a question to the top. Check the Q&A at each leaderboard.
*Source: routine*

### A01 · poll · core

**Prompt:** is the 82-fold income gap mostly about machines per worker, or about how well countries use machines and workers?
**Options:** Mostly machines per worker; Mostly how well countries use machines and workers; Both about equally
**Notes for the instructor:** An opinion poll, no right answer yet. The notes: a worker in the richest group produces in about four and a half days what a worker in the poorest group produces in a year. By the end of class we split the gap into a capital part and everything else (Act III: TFP explains about two-thirds of it in logs). The exit ticket asks the question again.
*Source: slides.qmd p2 (comment) and notes (ask the room)*

### A02 · categorise · core

**Prompt:** is each one a parameter or an endogenous variable of the model?
**Categories:** Parameter (given, set outside the model): Workers L̄, Machines K̄, Productivity Ā; Endogenous (solved by the model): Output Y, Wage w, Rental price r
**Notes for the instructor:** Answer: L̄, K̄ and Ā carry a bar, so they are parameters; Y, w and r (with K and L) are the five unknowns the model solves for. Notation from the notes: a bar marks a parameter, no bar an endogenous variable, an asterisk an equilibrium value.
*Source: slides.qmd p5 and notes (a bar marks a parameter)*

### A03 · number · core

**Prompt:** A plant has 64 workers and makes 16 tons a year with one machine. How many tons does it make with eight machines and the same 64 workers?
**Accepted range:** 4 to 160 tons
**Answer:** 32
**Notes for the instructor:** Answer: 32 tons, not 128. Output is K^(1/3) L^(2/3), so eight times the machines multiplies output by 8^(1/3) = 2. The notes: many students say 128 (eight times the machines); points fall with distance from 32, so a guess of 128 scores nothing. The next figure shows the curve flattening.
*Source: slides.qmd p7 (predict) and notes, p9: 8^(1/3) × 16 = 32*

### A04 · quiz · core

**Prompt:** With 64 workers, the second machine adds 4.16 tons. With 112 workers instead, the second machine adds:
**Options:** Less than 4.16 tons; Exactly 4.16 tons; More than 4.16 tons; Half as much, about 2.08 tons
**Answer:** C
**Notes for the instructor:** Answer C: 6.04 tons (move the slider to 112 workers). More workers shift the whole curve up: machines are more useful when more people run them. 112^(2/3) × (2^(1/3) − 1) = 23.2 × 0.26 = 6.04.
*Source: slides.qmd p8 (Fig. 1) and notes, step 3*

### A05 · tf · core

**Prompt:** If a firm doubles its machines but keeps the same workers, its output doubles.
**Answer:** False
**Notes for the instructor:** False. Capital alone multiplies output by 2^(1/3) ≈ 1.26: each new machine has fewer hands to run it. Output doubles only if the workers double too (constant returns to all inputs at once). The next slide states the myth and the fact.
*Source: slides.qmd p10 (myth and fact)*

### A06 · poll · core

**Prompt:** The economy doubles its machines; the workers stay the same. What happens to the rental price r and the wage w?
**Options:** r falls and w rises; r falls and w falls; r falls and w stays the same; Both rise
**Notes for the instructor:** A prediction poll: close it and do not reveal. The notes: most students get r right (more supply, lower price) and are split on w; some think the wage falls because machines replace workers. The figure answers it (A): r* falls from 0.333 to 0.210 and w* rises from 0.667 to 0.840.
*Source: slides.qmd p12 (predict) and notes*

### A07 · quiz · opt

**Prompt:** When the supply of machines doubles, why does the wage rise in the labor market panel?
**Options:** Labor supply shifts to the right; Labor demand (the MPL curve) shifts up; Labor demand shifts down; Nothing moves; the economy slides along the curve
**Answer:** B
**Notes for the instructor:** Answer B. Each worker now has more machines to work with, so the marginal product of labor rises at every L: the labor demand curve shifts up. In the capital market the economy moves down its demand curve instead. Capital and labor are complements in this model.
*Source: slides.qmd p13 (Fig. 2) notes, p14 takeaway*

### A08 · match · opt

**Prompt:** each equilibrium value with what it depends on
**Pairs:** K* → Equals the supply of machines K̄; Y* → Ā K̄^(1/3) L̄^(2/3); r* → Rises with workers per machine, L̄/K̄; w* → Rises with machines per worker, K̄/L̄
**Notes for the instructor:** Answer: K* = K̄ by market clearing; Y* comes from the production function; r* depends on L̄/K̄ and w* on K̄/L̄. Neither price depends on the size of the economy, only on the ratio: Act II returns to this.
*Source: slides.qmd p15 (the solution) and notes*

### A09 · number · core

**Prompt:** A plant with 8 machines and 64 workers makes 32 tons. How many tons go to the workers as wages?
**Accepted range:** 1 to 32 tons
**Answer:** 21.3
**Notes for the instructor:** Answer: about 21.3 tons. The wage is w* = (2/3)(32/64) = 1/3 ton, times 64 workers = 21.3 tons, two-thirds of output. The machine owners get r* = (1/3)(32/8) = 4/3 ton per machine, 10.7 tons. Wages plus rents add up to all 32 tons: nothing is left over (next slide).
*Source: CYU box 2, question 1; slides.qmd p16 (shares)*

### A10 · tf · core

**Prompt:** With zero economic profit, the owners of capital still receive one-third of output.
**Answer:** True
**Notes for the instructor:** True. Economic profit is what is left after paying all inputs, including capital. The payment to capital, r*K*, is one-third of output: accounting profit, the flow that shareholders own. The next slide turns this into the myth that zero profit means owners get nothing.
*Source: slides.qmd p17 (myth and fact) and notes*

### A11 · number · opt

**Prompt:** Adjusted for inflation, the S&P 500 today is how many times its 1920 value?
**Accepted range:** 1 to 200
**Answer:** 49.8
**Notes for the instructor:** Answer: about 50 (49.8 from 1920 to September 2026), or 3.7% a year. The notes ask for a factor: 2, 10 or 50? Then ask which crashes students can name; the figure shows 1929 to 1932, the late 1960s to 1982 and 2000 to 2009.
*Source: slides.qmd p18 (question) and notes, p20: factor 49.8*

### L1 · leaderboard · core

**Notes for the instructor:** End of Act I. Show the leaderboard, then check the Q&A.
*Source: routine*

### A12 · quiz · core

**Prompt:** In the model, w* = (2/3)y*. If extra schooling raises the wage by 10%, income per person rises by:
**Options:** 10%; About 6.7%, two-thirds of 10%; About 3.3%; 15%, which is 10% divided by 2/3
**Answer:** A
**Notes for the instructor:** Answer A. The wage is a fixed share of income per person, so both move by the same percentage. The two-thirds is a share of the level, not of the change. The notes: this lets us size the role of schooling in Act III.
*Source: slides.qmd p22 (w* = 2/3 y*) and notes*

### A13 · categorise · core

**Prompt:** the workforce L̄ grows, with the same machines and productivity. Does each outcome rise or fall?
**Categories:** Rises: Total output Y*, Rental price of capital r*; Falls: Income per person y*, Wage w*
**Notes for the instructor:** Answer: Y* rises (elasticity +2/3) and r* rises (+2/3): each machine has more hands. y* and w* fall (−1/3): each worker has fewer machines. With 10% more workers, the wage falls about 3.1% and the rental price rises about 6.6%. The next slide shows the whole table.
*Source: slides.qmd p23 (elasticities); CYU box 3*

### A14 · tf · opt

**Prompt:** If a country doubles both its workers and its machines, its income per person rises.
**Answer:** False
**Notes for the instructor:** False. By constant returns, output doubles, but it is shared by twice the workers: y*, w* and r* do not change. Only the ratio K̄/L̄ and productivity matter per person. The notes: Luxembourg, Singapore and Ireland are among the richest countries.
*Source: slides.qmd p24 (myth and fact)*

### A15 · number · core

**Prompt:** With U.S. productivity, a country has 1/100 of U.S. capital per person. What percentage of U.S. income does the model predict?
**Accepted range:** 1 to 80 %
**Answer:** 22
**Notes for the instructor:** Answer: about 22%, roughly a fifth: (1/100)^(1/3) ≈ 0.22. A common guess is 1%, the same gap as in capital. Diminishing returns compress income gaps: in logs, the income gap is one-third of the capital gap.
*Source: slides.qmd p25 notes: (1/100)^(1/3) ≈ 0.22*

### A16 · draw · opt

**Prompt:** the curve y = k^(1/3), both relative to the U.S., and mark where China, India and Burundi would sit
**Notes for the instructor:** Give 60 seconds. Look for a curve that is steep near zero and flat near 1, with Burundi close to zero capital but well above zero income. Pick two or three drawings. The next figure places the countries on the curve: China at 35% of U.S. capital, India 9%, Burundi under 1%.
*Source: slides.qmd p26 (question) and notes*

### A17 · quiz · core

**Prompt:** Switzerland has more than twice the capital per person of the U.K. How much richer does the model predict Switzerland to be?
**Options:** About twice as rich; About as rich; About 30% richer; About 8 times richer
**Answer:** C
**Notes for the instructor:** Answer C. With a capital ratio of about 2.2, predicted income differs by 2.2^(1/3) ≈ 1.3. Read it off the figure too: Switzerland at about 1.17 and the U.K. at about 0.90 on the vertical axis.
*Source: slides.qmd p27 (Fig. 4) notes, step 2; p28*

### A18 · pin · opt

**Prompt:** where one more unit of capital per person would raise predicted income the most
**Labels:** steep: The steep part, near zero capital
**Notes for the instructor:** Answer: at the bottom left, near zero capital (Burundi), where the curve is steepest. The slope is the marginal product of capital, highest where capital is scarce. Keep this in mind for Act III: with equal productivity, a machine in Burundi would add far more than one in Switzerland.
*Source: slides.qmd p27 (Fig. 4), p28 notes (the steep part is where the MPK is highest)*

### A19 · poll · core

**Prompt:** Plot predicted income against actual income. Where do you expect the poor countries, relative to the 45-degree line?
**Options:** Above it: the model predicts more income than they have; On it; Below it: the model predicts less income than they have
**Notes for the instructor:** A prediction poll. Hint from the notes: the model put India at about 45% of U.S. income; does India actually have 45%? The figure answers it (A): 95% of countries lie above the line.
*Source: slides.qmd p29 (predict) and notes*

### A20 · pin · opt

**Prompt:** the countries the model fits best
**Labels:** fit: Rich countries, close to the line
**Notes for the instructor:** Answer: the top right, where the richest countries sit close to the 45-degree line. The miss shrinks as income rises. At the far left the model predicts Burundi at about 1/6 of U.S. income; it actually has about 1/74.
*Source: slides.qmd p30 (Fig. 5) and notes, step 3*

### A21 · quiz · core

**Prompt:** With an exponent of 1 instead of 1/3, the model would fit poor countries better. Why keep 1/3?
**Options:** A larger exponent makes the income gaps even smaller; The exponent cannot be larger than 1/2; Rich countries already fit too well; The exponent equals the share of income paid to capital, about 1/3
**Answer:** D
**Notes for the instructor:** Answer D. The model says the exponent is the share of income paid to capital (Act I), and that share is about one-third in the data. An exponent of 1 would also leave labor with nothing and push the rich countries below the line. So we drop the other assumption: equal productivity.
*Source: slides.qmd p32 (exponent table) and notes*

### A22 · spinner · opt

**Prompt:** why do huge gaps in capital per person predict only modest gaps in income?
**Notes for the instructor:** Spin; the wheel fills itself with the names of joined students. Target answer: diminishing returns. Income rises with the cube root of capital per person, so a capital gap of 100 becomes an income gap of less than 5. Follow-up: so what must make poor countries so poor?
*Source: slides.qmd p28 and p31 takeaways*

### L2 · leaderboard · core

**Notes for the instructor:** End of Act II. Show the leaderboard, then check the Q&A.
*Source: routine*

### A23 · quiz · core

**Prompt:** A country has 1/27 of U.S. capital per person and 1/9 of U.S. income. What is its implied TFP (U.S. = 1)?
**Options:** 1/3; 1/9; 1/27; 3
**Answer:** A
**Notes for the instructor:** Answer A. With U.S. TFP the model predicts (1/27)^(1/3) = 1/3 of U.S. income; the country has 1/9, so TFP = (1/9)/(1/3) = 1/3. The gap of 9 splits into 3 from capital times 3 from TFP: in logs, capital explains half of it.
*Source: slides.qmd p34 (Ā = y*/k̄^(1/3)); CYU box 4*

### A24 · number · opt

**Prompt:** With U.S. productivity, China would have 71% of U.S. income per person. What percentage does it actually have?
**Accepted range:** 2 to 100 %
**Answer:** 30
**Notes for the instructor:** Answer: about 30% (2023). So the implied TFP of China is 0.30/0.71 ≈ 0.42. The notes: most students remember about a quarter to a third from Chapter 3. The next figure shows both points.
*Source: slides.qmd p35 (question) and notes, p36 (Fig. 6 title)*

### A25 · poll · opt

**Prompt:** Plot implied TFP against income per person for 110 countries. What pattern do you expect?
**Options:** Low TFP only in a few poor countries; A clear upward pattern: poorer countries, lower TFP; No relation between TFP and income
**Notes for the instructor:** A prediction poll. The notes: if TFP explained most of the income gaps, a tight upward cloud; if capital explained most of them, a flat cloud near TFP = 1. The figure answers it (B).
*Source: slides.qmd p38 (question) and notes*

### A26 · pin · opt

**Prompt:** where the dots would sit if capital alone explained every income gap
**Labels:** flat: A flat band at TFP = 1
**Notes for the instructor:** Answer: along a flat band at TFP = 1, at every income level, because then every country would have U.S. productivity. The actual cloud slopes up steeply: in the poorest countries TFP is below 1/10 of the U.S. level. The screenshot shows 1980; press play to show 2023.
*Source: slides.qmd p38 notes (a flat cloud near TFP = 1), p39 (Fig. 7)*

### A27 · number · core

**Prompt:** The five richest countries are 82 times as rich as the five poorest, and capital explains a factor of 5.2. What factor does TFP explain?
**Accepted range:** 1 to 82
**Answer:** 15.9
**Notes for the instructor:** Answer: 82/5.2 ≈ 15.8; the slide shows 15.9 from the unrounded numbers (both score full points). The split is a product, so the parts add up only in logs: ln 5.2/ln 82 ≈ 0.37, so capital explains about one-third of the log gap and TFP about two-thirds.
*Source: slides.qmd p40: 82 = 15.9 × 5.2*

### A28 · tf · opt

**Prompt:** Errors in measuring the capital stock of a country end up in its measured TFP.
**Answer:** True
**Notes for the instructor:** True. TFP is a residual: income divided by k̄^(1/3). If capital is overstated, measured TFP is too low, and the reverse. The next slide: TFP collects everything except physical capital, not only technology.
*Source: slides.qmd p41 (fact) and notes; CYU box 5*

### A29 · quiz · core

**Prompt:** Per person, MPK = (1/3)Ā k̄^(−2/3). A country with 1/8 of U.S. capital per person and 1/4 of U.S. TFP has an MPK that is:
**Options:** 4 times the U.S. MPK; The same as the U.S. MPK; 1/4 of the U.S. MPK; 16 times the U.S. MPK
**Answer:** B
**Notes for the instructor:** Answer B. Less capital raises the MPK by 8^(2/3) = 4; lower TFP cuts it by 4: the two cancel. That is one answer to the question of Lucas (1990) on the next slide: why capital does not flow from rich to poor countries.
*Source: slides.qmd p42 (left column) and notes: MPK = (1/3)Ā k̄^(−2/3)*

### A30 · open · opt

**Prompt:** Name one institution you would change first in a poor country, and how you would know it worked.
**Notes for the instructor:** Read a few answers aloud. Points from the notes: Korea and Germany as natural experiments (Olson 1996); settler mortality (Acemoglu, Johnson and Robinson 2001); but schooling and income may improve institutions, not only the reverse (Glaeser et al. 2004).
*Source: slides.qmd p43 (policy) and notes*

### A31 · quiz · opt

**Prompt:** Two firms with the same technology have different marginal products of capital. Moving a machine to the firm with the higher MPK:
**Options:** Leaves output unchanged: the inputs are the same; Lowers total output; Raises output only if workers move too; Raises total output with the same inputs
**Answer:** D
**Notes for the instructor:** Answer D. The machine adds more where its marginal product is higher, so total output rises with no new inputs: measured TFP rises. Efficient allocation equalizes marginal products (the hiring rule MPK = r). Cheap credit or favors for some firms break it (Hsieh and Klenow 2009).
*Source: slides.qmd p44 (misallocation) and notes*

### A32 · poll · core

**Prompt:** After 1990 Russia reformed fast and China step by step. Which raised income per person more over the next three decades?
**Options:** Russia, the fast reformer; China, the gradual reformer; About the same
**Notes for the instructor:** A prediction poll. The notes: many expect the fast reformer to do better, as many economists did at the time. The figure answers it (B): Russia lost 49% of its income per person by 1999; China grew about 8% a year to 2019.
*Source: slides.qmd p45 (question) and notes*

### A33 · poll · opt

**Prompt:** should a country leaving central planning reform everything at once, or step by step?
**Options:** All at once (big bang); Step by step (gradualism); It depends on the starting point
**Notes for the instructor:** An opinion poll for the policy students. Points from the notes: the dual track of China (Lau, Qian and Roland 2000); its rural starting point (Sachs and Woo 1994); much Soviet output had little value (Shleifer and Treisman 2005); Poland reformed fast and did much better than Russia.
*Source: slides.qmd p48 (policy) and notes*

### A34 · spinner · opt

**Prompt:** is TFP only a measure of our ignorance? Reply to the skeptic in one sentence
**Notes for the instructor:** Spin before revealing the reply on the slide. Good replies from the notes: the size of the residual is the finding (more machines alone cannot close the gap); it can be broken down into skills, misallocation and institutions; and it is a target for theory, the ideas of Chapter 6.
*Source: slides.qmd p49 (objection and reply) and notes*

### A35 · race · opt

**Prompt:** the first to 5 correct answers wins
**Questions:**
- Doubling both machines and workers multiplies output by: → 2 → 1.26 → 4 → A
- Doubling machines alone multiplies output by about: → 2 → 1.26 → 1.59 → B
- Firms rent machines until the MPK equals: → The wage → Output per machine → The rental price r → C
- The share of output paid to labor is: → Two-thirds → One-third → One-half → A
- More machines, same workers: the wage: → Falls → Rises → Does not change → B
- Economic profit in the model is: → One-third of output → Two-thirds of output → Zero → C
- Equal TFP and 1/8 of U.S. capital predict what share of U.S. income? → 1/2 → 1/8 → 1/4 → A
- Implied TFP equals: → y times k^(1/3) → y divided by k^(1/3) → k divided by y → B
- Overstated capital makes measured TFP: → Too high → Correct → Too low → C
- Most of the log income gap between rich and poor is: → TFP → Capital → Population → A
**Notes for the instructor:** A self-paced race on the phones: each player answers questions in random order; the first to 5 correct answers wins, and a wrong answer pauses the player for 3 seconds. Run it for about two minutes, then show the final standings.
*Source: slides.qmd p50 (what to remember) and the whole deck*

### C1 · wordcloud · core

**Prompt:** why are some countries so much richer than others?
**Notes for the instructor:** The opening prompt again. Compare with the first cloud: expect productivity, TFP, institutions and misallocation to grow, and machines to shrink. Ask what changed.
*Source: routine*

### C2 · scale · core

**Prompt:** how confident are you after class?
**Items:** I can explain constant returns to scale and diminishing returns to one input; I can solve the production model for output, the wage and the rental price; I can explain why labor gets two-thirds of output and capital one-third; I can split an income gap between countries into a capital part and a TFP part
**Notes for the instructor:** The same four statements as at the start. Compare the averages with the opening scale.
*Source: learning goals*

### C3 · open · core

**Prompt:** are poor countries poor because they have fewer machines, or because they use machines and workers less productively? Answer in one or two sentences.
**Notes for the instructor:** The opening question, now with the model. A good answer: mostly productivity; capital per person explains only about a third of the log income gap, and TFP the rest, so equal capital would leave poor countries far behind. Responses stay in the report for review.
*Source: slides.qmd p50 notes (one-sentence answer to the opening question)*

### C4 · leaderboard · core

**Notes for the instructor:** Final leaderboard of the chapter.
*Source: routine*

### C5 · duck · core

**Notes for the instructor:** Duck race: a random prize draw among everyone who joined. Press Start.
*Source: routine*
