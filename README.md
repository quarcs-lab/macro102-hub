# Intermediate Macroeconomics

A public resource hub for Carlos Mendez’s *Intermediate Macroeconomics: An Interactive Python Approach*.

- Website: https://quarcs-lab.github.io/macro102-hub/
- Book: https://quarcs-lab.github.io/macro102-site/

Eleven static pages: Home, AI Videos, AI Podcasts, AI Gemini Notebook, For AI, Data Apps, Model Apps, Python Library, Snapshots, Macro Digest, and a separate Japanese AI Podcasts page. The English podcast page links to the Japanese collection beside its episode directory button. The Japanese page lists published Japanese audio and marks chapters still in production. The Book navigation item opens the existing book. The homepage presents all 21 chapters as question-led cards with expandable mind maps, resource buttons, and inline podcast players; nine appendix cards sit in a disclosure below them. Its three pillars follow the preface: From data to facts, From facts to models, and AI-powered learning.

The hub catalogs 21 chapter data-app collections, 17 model-app collections, 21 English podcasts, and each publicly verified Japanese podcast episode. Audio remains hosted by the book website; timed transcripts and reading pages are local. Japanese episodes use the same generated player as the English collection, with Japanese timed read-along text and an English Japanese study-transcript link.

## Preview and build

```sh
python3 scripts/build_site.py
python3 scripts/check_site.py
python3 -m http.server 8765
```

No JavaScript dependencies or backend are needed. GitHub Actions validates and deploys the public runtime files to GitHub Pages on pushes to `main`.

## Refresh from the public book checkout

```sh
python3 scripts/refresh_resources.py --book ../macro102-site
python3 scripts/build_charts.py --book ../macro102-site
python3 scripts/build_site.py
python3 scripts/check_site.py --remote
```

Resource refresh uses macOS `sips` for compact chapter preview images and requires the installed `created-audio-player` skill (`--player-skill PATH` overrides its location). Chart generation needs Matplotlib. Ordinary builds use committed charts and player assets and require only Python’s standard library.

`data/resources.json` is the shared resource manifest. `scripts/build_site.py` owns the generated HTML pages; edit its content/templates, then rebuild. `assets/site.css` owns the shared visual design; `assets/home.css` follows the sister site's hero and curriculum layout. `assets/site.js` owns navigation, filtering, the accessible mind-map dialog, and the six-topic carousel. `data/curriculum.json` contains book-grounded questions and introductions, retained when resource metadata is refreshed. Full-resolution WebP maps use verified public repository URLs because the book's Pages build omits some original images. `data/chart-sources.json` records chart inputs, transformations and model parameters. The checked-in CSVs come from the public companion repository. Chart previews are original vector renderings of its data and models, not textbook scans.

The AI Podcasts page follows the sister site’s featured-episode hero, chapter directory, and two-column mind-map/player layout. `assets/podcasts.css` and `assets/podcasts.js` own that page’s presentation and featured playback. `listening_player()` in the site generator adapts each widget to show its controls immediately, moves artwork into the episode context, and retains hidden disclosure hooks for the shared runtime. Listening topics come directly from the timed transcript sections; the existing chapter questions and introductions supply episode context.

The AI Videos page (`videos.html`, the tab before AI Podcasts) presents the narrated video lectures, one per chapter, with the AI Podcasts page's hero, chapter directory, guide, search and topic filter. Each card puts words (the question, an introduction, three key points, the lecture's parts with their times, links to the chapter, slides and mind map) beside the video's picture, and the sides alternate down the page; on phones the cards stack. The picture is the chapter's mind map, as in the YouTube thumbnail but without its "VIDEO LECTURE" band. A click on the picture or on a part plays the lecture on this page in full screen (`assets/videos.js`: the youtube-nocookie.com player loads only after the click; Esc, Close or the end of the lecture returns to the card; if the browser refuses full screen, the player fills the window and offers a Full screen button). The page never links to YouTube, and `check_site.py` enforces that. `scripts/build_videos.py` (run by `build_site.py`) writes the page from `data/videos.json` and `data/video-notes.json` (the key points, written by hand, three per lecture); `assets/videos.css` adds the layout and the player to `assets/podcasts.css`. The lectures are made in the private `macro102` repository by its `create-video-lectures` skill, whose `vl_hub.py` writes `data/videos.json` and the 1280×720 pictures in `assets/videos/`. Each chapter is `published` (an unlisted YouTube video), `ready` (made, not yet uploaded: "Coming soon") or absent (in production). To update the page:

```sh
cd ../macro102 && .venv/bin/python -I .claude/skills/create-video-lectures/scripts/vl_hub.py
cd ../macro102-hub && python3 scripts/build_site.py && python3 scripts/check_site.py
```

Two names to keep apart, the same as in the book: "Open AI Notebook" opens a chapter's notebook in Colab, and "AI Gemini Notebook" (`tutors.html`) is the Gemini notebook that has read the book. The model figures are "Model Apps", as in the book; their page keeps its old address, `figure-apps.html`, so that links to it still work.

The buttons on each home-page card come in three rows: read the chapter or open its notebook in Colab ("Open AI Notebook"); watch the video or listen to the podcast (the two largest, with their length); and the study tools (Data Apps, Model Apps, Slides, Interactive Slides, Quiz) as small tiles. `card()` in `scripts/build_site.py` writes them, `ICONS` there holds their icons (one SVG sprite per page), and the `act-*` classes in `assets/home.css` give each its color and lay the rows out by the width of the card. The podcast button must stay inside the card's `.podcast-widget`, where `podcast-player.js` looks for it. On the Japanese home page the button plays the chapter's Japanese episode (`data/podcasts-ja.json`), and the player links to its study page (Japanese and English side by side) and to the English episode; a chapter without a Japanese episode on the website keeps the English one.

The home pages reuse this player for the Video Overview button on each chapter card:

- `build_site.py` adds the button to the chapters that `data/videos.json` marks `published`, so a new lecture gets its button at the next build. The appendices have no lectures and no button.
- A click plays the lecture on the home page in full screen and pauses a podcast that is playing. Esc, Close or the end of the lecture returns to the button.
- Without JavaScript, or in a new tab, the button opens the lecture's card on the AI Videos page.
- The button's label is `card.video` in `data/i18n/*.json`; the player's labels in Spanish and Japanese are `js.video_*`.

Data Apps and Model Apps use featured chapter mind-map heroes and two-column chapter grids, styled by `assets/apps.css`. Cards reuse the curriculum questions and introductions, link to full-resolution mind maps, and open each chapter’s existing app collection. Only chapters with available collections appear: 21 for data and 17 for figures. Shared search includes chapter titles, questions, and app topics; topic filters remain available. The grid stacks on phones.

The navy/coral audio player is generated by the user’s standard `created-audio-player` skill. Do not hand-edit generator-owned files in `audio-player/`; edit `player-config.json` or the skill and regenerate. Transcripts preserve the source timing and complete text.

## Macro Digest and Snapshots

The Macro Digest tab (`digest.html`) introduces and collects the weekly interactive macro digests: six short case studies (the world, the U.S., Japan, China, Bolivia and Chile, in that order: the biggest economies first, then the developing countries; Chile and China from 21 December 2026) that read the week's news through the book's models. `data/digests.json` lists them newest first and describes every field in its `schema` block. `scripts/build_digest.py` (run by `build_site.py`) writes the page; `assets/digest.css` and `assets/digest.js` own its design, the archive filters and the language switch of the case summaries.

Each week lives in its own folder:

- `digests/<date>/index.html`: the interactive page built with Claude, in the site's look: `scripts/style_digest_page.py` adds the bar (the logo and Home at every width, All digests, Macro Tracker, the book, and a light and dark theme button), links `assets/digest-page.css` and `assets/digest-page.js`, and adds the illustrations from `assets/art/` (one behind the headline, one as the banner of each case). The look lives in those two shared files, so a change there reaches every digest.
- `digests/<date>/notebook.ipynb`: its Python notebook. The site opens it in Colab straight from GitHub (`https://colab.research.google.com/github/quarcs-lab/macro102-hub/blob/main/digests/<date>/notebook.ipynb`), so the link keeps working and every week is versioned. The 21 December 2026 notebook also has an older copy in Google Drive (`colab_drive`), which the site no longer links.

To add a week:

1. Copy its page and notebook to `digests/<date>/`, then run `python3 scripts/style_digest_page.py digests/<date>/index.html` (running it twice changes nothing).
2. Put a new entry at the top of `data/digests.json`: date id, week label, title, summary, `page`, `notebook`, `colab`, and the six cases (World, U.S., Japan, China, Bolivia, Chile, in this order; Chile and China from 21 Dec 2026). Each case has its chapters and model, `model_says`, `takeaway`, `prediction` (what the model predicts next, so a later digest can check it), `sources_checked` (the day its sources were last checked), and `i18n.es` and `i18n.ja` with the headline, `model_says` and `takeaway` in Spanish and Japanese.
3. When a digest revisits an earlier case, add it to that digest's `followups`: the earlier digest's id and economy, the prediction as written then, what happened, a verdict (held, partly held, did not hold, too early to tell), the lesson, sources and the day they were checked. Follow-ups show in the "What happened next" section and under their digest.
4. Write the international economy section (required from 4 January 2027), after the Macro Tracker data were refreshed:
   - Run `python3 scripts/international.py --tables` to see this week's exchange rates and the latest current accounts.
   - Add the field `international` to the digest's entry in `data/digests.json`. Its `schema` block explains each field: `headline`, `exchange_rates` (what moved this week and why), `balance_of_payments` (the newest release, with its date; if nothing new came out, say so and name the latest one), `model_says` (Chapters 19 and 20), `watch` (the next release or decision, and what the model predicts), `chapters`, `sources` (at least one for each half), `sources_checked`, and `i18n.es` and `i18n.ja` with the first four texts in Spanish and Japanese.
   - Run `python3 scripts/international.py digests/<date>/index.html`. It writes the section after the Chile case, with the two tables and a menu link. The numbers stay as they were that week. Run it again after a change in the text or the data.
   - A currency that rises "per dollar" loses value. Name the direction in words ("the yen weakened to 161.8 per dollar") so that no reader has to guess. Compare quarters of the current account with the same quarter a year earlier when the numbers are not seasonally adjusted.
5. Run `scripts/build_site.py`, `scripts/check_site.py` and `scripts/check_digests.py`, then open a pull request.

The case summaries show in English, Spanish or Japanese on `digest.html`. They open in the language the reader last picked on the site (the same saved choice as the home pages' language switcher), and a pick there is saved the same way; without JavaScript all three show.

### Macro Tracker

`tracker.html` follows the series the digests keep using: the Fed, ECB and Bank of Japan policy rates, inflation in the U.S., the euro area and Japan, the yen per dollar, China's growth, lending rate, inflation, trade, saving and investment, current account and yuan, Bolivia's reserves, inflation and exchange rate, and Chile's policy rate, inflation, peso and the copper price. Two groups cover the international economy for classes on Chapters 19 and 20 (`tracker.html#international` and `tracker.html#balance-of-payments`): exchange rates (the euro and the yen, four currencies against the dollar, real effective exchange rates, interest rate gaps) and the balance of payments (current accounts, goods trade by month, the parts of the current account of the U.S. and Japan, financial accounts, net foreign assets). It is linked from the Macro Digest page and from each digest's site bar (not from the main navigation).

- `data/tracker/series.json` describes each series (source, code, frequency, last observation, the day it was last checked) and each chart; one CSV per series sits next to it.
- The international series refresh by themselves; none is typed in by hand. FRED has the euro, the real effective exchange rates of the Bank for International Settlements and the U.S. balance of payments (BEA). The OECD's API has the quarterly balance of payments of Japan, China and Chile, Eurostat's API that of the euro area, and the World Bank Bolivia's (annual). Interest rate gaps and the dollar values of the currencies are computed from other series (`method` `derived`). FRED's own copies of the OECD current accounts stopped at the end of 2024, so do not use those.
- `data/tracker/fx_daily.json` keeps 13 months of daily exchange rates (euro, yen, yuan), for "what moved this week". The Chilean peso has only a monthly average there, and the boliviano is the reference rate typed in by hand (`BOL_FX_REF`).
- `scripts/international.py` makes the two tables of the page ("What moved" and "Latest release") and the same section of each digest.
- Signs follow the current manual of the IMF (BPM6): a positive financial account is net lending. Exchange rates are units of currency per dollar, as in Chapter 20, so up is a weaker currency; in the indexes, up is a stronger one. Each chart says which.
- `scripts/refresh_tracker.py` downloads every series again that is not typed in by hand. The World Bank, the OECD and Eurostat need no key. For FRED, set `FRED_API_KEY` (a free key from FRED; in GitHub Actions, a repository secret of that name) to use FRED's official API; without it the script tries FRED's CSV download, which FRED has at times refused from GitHub's machines (HTTP 403; it answered on 24 December 2026); a series that is refused keeps its old file. Series marked `manual` are typed in from official figures reported in the press (Japan's monthly core CPI, Bolivia's 2026 inflation and its reference exchange rate after the float) or from the statistics office itself (China's quarterly growth, loan prime rate and monthly inflation from May 2025, when FRED's series stops). The latest ECB and Bank of Japan decisions (`ECB_DEC`, `BOJ_DEC`) and Bolivia's reserves other than gold (`BOL_RES_NG`) are manual too. Dates are `YYYY`, `YYYY-Qn` or `YYYY-MM`; update their CSV and `last_checked` by hand. `corrections` in `series.json` replaces a single value that a source has wrong: the World Bank's 2025 total for Bolivia's reserves leaves out gold, so the central bank's total takes its place until the World Bank publishes another value.
- `scripts/build_tracker.py` (run by `build_site.py`) draws each chart as a static SVG, which `assets/tracker.js` replaces with an interactive Plotly chart in the book's style: hover values, drag to zoom, time-range buttons and slider, legend toggles, an economy selector, and downloads as a picture (PNG) or as data (CSV). Without JavaScript the SVG stays. `assets/tracker.css` styles the page.

### Illustrations

`assets/art/` holds six illustrations made with OpenAI image generation through the Codex CLI (issue #10): `digest-hero.jpg` and `tracker-hero.jpg` (1600 px wide) and one picture per economy, `world.jpg`, `us.jpg`, `japan.jpg` and `bolivia.jpg` (1200×800), each under 350 KB and without text. `chile.jpg` (Santiago and the Andes at dusk, 1200×800, issue #16) was made with Canva's AI image generator in the same style, and so was `china.jpg` (a container port at dusk, 1200×800, issue #19). The Macro Digest, the Macro Tracker and the digest pages use them only when the files exist.
- The workflow "Refresh the Macro Tracker" (`.github/workflows/tracker-refresh.yml`) runs the download every Monday at 00:00 UTC and on demand, rebuilds and checks the site, and pushes the result to the `tracker-refresh` branch, opening a pull request if GitHub Actions may do so in this repository.

### Checks on pull requests

`.github/workflows/checks.yml` runs on every pull request:

- It rebuilds the pages and fails if they differ from the committed ones.
- `check_site.py` validates the whole site.
- `check_digests.py --remote` checks the fields of `data/digests.json` (including the translations, notebooks, Colab links and follow-ups) and every local link on the hosted digest pages (errors), requests every outside link on those pages (a link that does not answer is a warning, since some news sites turn away automated checks), and warns when tracker data look stale.
- A second job downloads the tracker series in a dry run, to show that the sources still answer; the files are kept as an artifact of the run.

The deploy workflow also runs `check_digests.py` (without the outside links) before publishing.

The Snapshots tab (`snapshots.html`) gathers the book's PWT, WEO and GMD Snapshots and its Bolivia data guide in one navigation item, plus a China box and a Chile box that open each Snapshot with China, the U.S., Japan, South Korea and India (`#c=CHN,USA,JPN,KOR,IND`) or with Chile and its neighbours (`#c=CHL,PER,ARG,BOL,BRA`) drawn (they were three tabs before; built by the same script, styled in `assets/apps.css`).

## For AI: the MCP server, llms.txt and the knowledge pack

The For AI page (`for-ai.html`) makes the book usable by AI assistants, with the book as a **learning filter**: an
assistant first frames a question with the book's chapters, models, Key results and notation, and then files outside
information (web search, news, new data) under those models, labelled as outside the book.

- `scripts/build_ai.py --book ../macro102-site` reads the public book (`src/*.qmd`, `podcasts/`, `slides/`) and the
  quiz banks of the private macro102 repo (`--banks`; our own questions, the Exam key withheld), and writes `ai/`
  (one Markdown file per chapter, quiz, podcast and deck; `book.json`, `chunks.json`, `concepts.json`, `catalog.json`
  with SHA-256; the knowledge pack zip), `llms.txt` and `llms-full.txt`. `data/ai-topics.json` is the curated topic
  map (models, real-world keywords, prerequisites, related chapters) and the rules for AI. Never Jones (2024) text.
- `mcp/` is the local MCP server `macro102-mcp` (17 read-only tools, 4 prompts; see `mcp/README.md`). Build its wheel
  and `tools.json` into `mcp-dist/` (committed); `package_site.py` serves them at `mcp/`, with `ai/`, `llms*.txt` and
  `robots.txt`. `uv run pytest` in `mcp/` tests it through a real MCP client against the local `ai/` files.
- `scripts/build_for_ai.py` (run by `build_site.py`) writes the page from `ai/book.json` and `mcp-dist/tools.json`;
  `check_site.py` checks the catalogue hashes, the wheel, the tool list and the For AI link on the home pages.

After the book changes: `python3 scripts/build_ai.py`, then rebuild the site (and the wheel only if the server changed).

## AI Gemini Notebook

The AI Gemini Notebook page (`tutors.html`, `es/tutors.html`, `ja/tutors.html`) explains how to study with the book's shared
Gemini Notebook (`TUTORS` in `scripts/build_site.py`; its sources are the 21 chapters): getting started, prompts with
Copy buttons, Studio and copies, the rest of the site, ideas for instructors, and its limits. The navigation's AI
Notebook tab opens this page; the page's buttons open the notebook with `?hl=` set to the page's language (Google may keep the
reader's account language instead).

- `scripts/build_tutors.py` (run by `build_site.py`) writes the three versions from `data/tutors/en.json`, `es.json`
  and `ja.json` (same keys; the Japanese one links the Japanese podcasts). It reuses the For AI page's styles and
  Copy buttons (`assets/ai.css`, `assets/ai.js`), plus `assets/tutors.css`.
- `assets/tutors/hero.webp` is a Codex illustration; `assets/tutors/shots/` holds screenshots of the notebook's
  English interface (December 2026), cropped to the notebook's own panels. Retake them if Google's interface changes.
- `check_site.py` checks that each version's nav tab stays on the page, its hreflang links, images and alt text.

## The notebook of the opening chart

`notebooks/why-are-some-countries-richer.ipynb` is a beginner's notebook, in English only, and a very short version of the book's Appendix A. Part 1 rebuilds the home page chart in eight steps with pandas and Plotly Express. Part 2 extends it with 15 example prompts for Gemini in Colab, or any AI assistant, in any language: explore the data, change the dataset, and interpret with the Solow and Romer models. Each prompt with a number to find has it in "Check the answer", so if the data change, check those answers again.

- The home pages open it in Colab from `main`. It is kept without outputs.
- `data/income/` holds its data: Maddison Project, Penn World Table and World Development Indicators, with the same columns and country names, so one line changes the dataset (see `data/income/README.md`). `scripts/refresh_income_data.py` writes them again. The Global Macro Database is read from its own source, because its terms ask not to re-host it.
- `check_site.py` checks the buttons, the data files and their columns.

## Python Library: pymacro102

In the menu, "Python Library" (next to Book) opens the website of the library, https://quarcs-lab.github.io/pymacro102/. The hub's own Python Library page (`pymacro102.html`, "Python Library Guide" in the menu group "Explore data") introduces [pymacro102](https://github.com/quarcs-lab/pymacro102), the Python library of the book: open it in Colab, draw the first graph, use the two forms of a model, trace a change (four in the Solow model, one in the IS/MP diagram, one in the AS/AD framework, and one that ends a fixed exchange rate), put a real country into a model, draw the data figures of the book, find the model for a question, and choose a lesson. It is in English only, like the library; the menu label is translated.

- `data/pymacro102/page.json` holds the words and the code examples, written by hand. A word in braces, such as `{investment}`, is a number of the library.
- `scripts/refresh_pymacro102.py` runs every example with a clone of the library. It writes the numbers to `data/pymacro102/library.json` and the live graphs to `assets/pymacro102/`, exactly as `pm.save()` writes them. It stops when an example does not run, when the two forms disagree, or when a model or a graph of the library has no description in `page.json`. The section on real data shows a model beside the data of three countries. What the data do in each model comes from the library (`tools/true_data/glance.py`), and `real` in `page.json` holds the example with a country. The section on data figures (`figures` in `page.json`) has three live graphs, the ways to choose countries and years, and a search over all functions of `pm.facts`. Their titles, questions, and chapters come from the library (`tools/facts_pages` and `tools/figures`), so a new function follows by itself. Some of these functions read their numbers from the internet, so the script needs a connection. When GitHub answers "too many requests", set `PYMACRO102_DATA=file:///path/to/macro102-site/data/` to read a clone of the book. It also reads the list of lessons from the library (`tools/lessons.py`), so the section of lessons and the lessons in each model follow by themselves.
- `scripts/build_pymacro102.py` (run by `build_site.py`) writes the page. `assets/pymacro102.css` and `assets/pymacro102.js` add the live graphs, their height, and their dark version to the styles of the For AI page.
- `check_site.py` checks that the page shows the version in `library.json`, that every graph and every lesson is there, and that every `pm.` name on the page exists in the library.

When a new version of the library comes out:

```sh
git -C ../pymacro102 pull      # or: git clone https://github.com/quarcs-lab/pymacro102 ../pymacro102
python3 scripts/refresh_pymacro102.py --library ../pymacro102
python3 scripts/build_site.py && python3 scripts/check_site.py
```

A new model needs one entry in `models` of `page.json`, in the order of the book. The script names what is missing. An entry holds:

- `chapter`, `notebook`, and `title`: its chapter (such as `ch13` or `appD`), its chapter notebook, and its name.
- `question` and `idea`: the question that it answers, and one or two sentences.
- `change` and `ask`: a change to try, and a question to predict first. The script runs the change.
- `words`: more words for the search of the page.
- `graphs`: a line for each graph.

The facts at the top of the page, the search, and the links to the notebooks, the live graphs, and the chapter follow by themselves.

## The look of the site

The design of issue #32 is ten ideas, each in a file of its own in `assets/look/`. `build_site.py` joins them into `assets/look.css` (generated, do not edit) and loads it last on every page:

- `01-night-sky.css`: the page and card colors, the soft glows and the fixed stars behind the page.
- `02-opening-chart.css`: the chart that opens the home page, with the six big questions in a panel below it. `hero_chart()` in `build_site.py` draws it from `data/hero-income.csv` (six countries, 1950 to 2022, taken from the book's `data/ch03/maddison_world.csv`); its words are `hero_chart` in `data/i18n/*.json`. `assets/hero-chart.js` shows the incomes of any year (pointer, touch, or the year slider with the keyboard), keeps the takeaway line on that year, adds Bolivia and Chile, and switches to the ratio scale of Chapter 3 (each step up doubles income, so constant growth is a straight line). Without the script the chart stays complete, with its 2022 values. The "Open AI Notebook" button below it (`HERO_NOTEBOOK`) opens the notebook of the next section.
- `03-part-colors.css`: a color and a banner for each part of the book. `PARTS` in `build_site.py` names them; the words are `parts` in `data/i18n/*.json`.
- `04-pillar-cards.css`: the pictures on the three pillars, from `assets/art/inside/`, and their links as small buttons.
- `05-page-pictures.css`: the opening pictures of the videos, podcasts, app and Snapshots pages, from `assets/heroes/`.
- `06-titles.css`: Source Serif 4 for titles. Japanese pages load Noto Serif JP with only the characters of their own titles (`page_fonts()`), so it stays small. The smallest label is 13 px, except on the chapter buttons and the language switch.
- `07-gold.css`: gold for small labels.
- `08-mind-map-frames.css`: the frames of the mind maps.
- `09-motion.css` and `assets/motion.js`: cards fade in and the opening chart draws itself. Nothing moves for visitors who turn motion off.
- `10-menu.css`: the menu's three groups. Their names are `chrome.nav_groups` in `data/i18n/*.json`; `assets/site.js` opens and closes them. When the menu does not fit on one row, `site.js` first closes the gaps (`.nav-tight`), then uses the phone menu (`.nav-compact`).

To drop an idea, revert its commit, then run `scripts/check_site.py --stamp-i18n` and `scripts/build_site.py`. Ideas 2 and 5 share a few long lines with later ideas, so Git asks for a small merge there; the other eight revert on their own. The digest pages in `digests/` keep their own style (`assets/digest-page.css`).

The pictures in `assets/heroes/` were made with Canva's image generator (December 2026).

## Home page in English, Spanish and Japanese

The home page is available in English, Spanish and Japanese: `index.html`, `es/index.html` and `ja/index.html` come from one template in `scripts/build_site.py`, with their strings in `data/i18n/en.json`, `es.json` and `ja.json` (the chapter questions and introductions of the English page stay in `data/curriculum.json`). `assets/i18n.js` sends Spanish (`es*`) and Japanese (`ja*`) browsers from the English home page to `es/` or `ja/`, remembers the language picked in the switcher under the hero (shared with the book's home pages, which use the same key), and translates the English podcast player's runtime labels. The standalone `podcasts-ja.html` page presents the Japanese podcast collection. `scripts/build_charts.py` draws each carousel chart in all three languages (`name.svg`, `name-es.svg`, `name-ja.svg`).

`scripts/check_site.py` fails when `en.json` or `curriculum.json` changed after the translations were made. Update `es.json` and `ja.json`, then run `python3 scripts/check_site.py --stamp-i18n`.

## Credits and licensing

© 2026 Carlos Mendez. Original site content is licensed under CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/. Third-party datasets retain their source terms. Book mind maps, chapter metadata, podcast transcripts and audio come from the public macro102-site companion. Sources and educational context are linked through each chapter. The hero artwork and six topic-specific carousel backgrounds were generated specifically for this site with OpenAI image generation. They are conceptual illustrations, not documentary photographs. The carousel layers transparent SVG charts over each scene with navy gradients to keep the evidence readable. The design takes its visual direction from https://cmg777.github.io/intro2causal/.

The companion follows Charles I. Jones, *Macroeconomics*, 6th edition (2024), and is not affiliated with or endorsed by its author or publisher. No private scans, textbook crops, or transcription material are included.
