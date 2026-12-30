"""The macro102 MCP server (stdio): the book Intermediate Macroeconomics: An Interactive Data Science Approach as a learning filter.

Tools in four groups: the learning filter (frame a question or a piece of outside information with the book's models),
reading the book, practising, and the book's resources (data, slides, podcasts, apps). Every answer links the book's
pages it used.

Run:  macro102-mcp            (or: python -m macro102_mcp)
"""
from __future__ import annotations

import re
from typing import Annotated, Literal

from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations
from pydantic import Field

from . import __version__
from .store import Store, fold, tokens

BOOK_URL = "https://quarcs-lab.github.io/macro102-site/"
PAGE = "https://quarcs-lab.github.io/macro102-hub/for-ai.html"
CITE = ("Mendez, C. (2026). Intermediate Macroeconomics: An Interactive Data Science Approach. "
        "https://quarcs-lab.github.io/macro102-site/ (CC BY-NC 4.0).")

INSTRUCTIONS = """macro102: the book "Intermediate Macroeconomics: An Interactive Data Science Approach" by Carlos Mendez, an
interactive, AI-powered Python book on intermediate macroeconomics (21 chapters in four parts, nine appendices; it follows the structure of Jones,
Macroeconomics, 6th edition, but is original text). Use the book as a learning filter:
1. For any macroeconomic question, call frame_question first. It returns the chapters, models, Key results (equations),
   notation, sections (with links) and prerequisites that fit, and an answer plan.
2. Answer through the book: its model, its notation (a bar marks a parameter, a star a steady state) and its running
   example, Islandia (an imaginary island country; Mainland is its trading partner, the Bank of Islandia its central bank).
   Read the exact text with read_section or search_book before you quote the book.
3. Bring in outside information (web search, news, new data, papers) only after that, and file it into the frame:
   map_outside_info says which model, variable or parameter a piece of news moves. Label the three layers: what the
   book says (with its links), what outside sources say (with source and date), and your own reasoning. Say where the
   outside information updates, extends or contradicts the book.
4. Everything of the book's own is here (list_materials, read_material): the full notebook code, the notebook edition
   with saved outputs and chart images, mind-map outlines, class activities, Japanese podcasts and lessons, the data
   files (find_data, read_data). The text of Jones (2024) itself is not: it is copyrighted.
5. For learning, offer the Check-your-understanding questions, the practice problems, the quiz (Practice set with
   answers; the Exam set has no key: help the learner reason instead), the interactive figures, slides and podcast.
Cite the book's section URLs; the book is CC BY-NC 4.0."""

mcp = MCPServer("macro102", title="Intermediate Macroeconomics: An Interactive Data Science Approach (book)", instructions=INSTRUCTIONS,
                version=__version__, website_url=PAGE)
RO = ToolAnnotations(readOnlyHint=True, openWorldHint=False)
store = Store()

Chapter = Annotated[str, Field(description="A chapter or appendix: an id (ch05, appC), a number (5), an appendix letter "
                                           "(C) or title words (Solow); see list_chapters")]


def short(text: str, n: int = 400) -> str:
    t = re.sub(r"\s+", " ", text).strip()
    return t if len(t) <= n else t[: n].rsplit(" ", 1)[0] + " …"


def ch_ref(c: dict) -> dict:
    return {"id": c["id"], "title": c["title"], "url": c["url"]}


def error(msg: str) -> dict:
    return {"error": msg, "hint": "list_chapters gives the ids; search_book finds a topic"}


def get(ref: str) -> dict:
    return store.chapter(ref)


def chapter_by_id(cid: str) -> dict:
    return next(c for c in store.book["chapters"] if c["id"] == cid)


# ==================================================================================================== learning filter
@mcp.tool(annotations=RO)
def frame_question(
    question: Annotated[str, Field(description="The learner's question, in their words")],
    max_chapters: Annotated[int, Field(description="How many chapters to return (1-5)", ge=1, le=5)] = 3,
) -> dict:
    """Start here for any macroeconomics question. Finds the book's chapters, models, Key results (equations),
    notation, matching sections (with links and short excerpts) and prerequisites that fit the question, and returns an
    answer plan that puts the book first and outside information second."""
    ranked = store.rank_chapters(question, max_chapters)
    if not ranked:
        return {"question": question, "frame": [], "note": "No chapter matches; try other words, or list_chapters."}
    frame = []
    for r in ranked:
        c = r["chapter"]
        t = c.get("topics") or {}
        frame.append({
            **ch_ref(c), "part": c["part"], "fit": r["score"], "matched_topics": r["matched_topics"],
            "chapter_question": c.get("question", ""), "chapter_answer": c.get("answer", ""),
            "models": t.get("models", []),
            "key_results": [{"title": k["title"], "equations": k["equations"][:3]} for k in c["key_results"][:6]],
            "notation": c["notation"][:12],
            "sections": [{"section": s["section"], "url": s["url"], "excerpt": short(s["text"], 300)} for s in r["sections"]],
            "prerequisites": [ch_ref(chapter_by_id(p)) for p in t.get("prerequisites", [])],
            "related": [ch_ref(chapter_by_id(p)) for p in t.get("related", [])],
            "learn_more": {k: v for k, v in c["resources"].items() if k in ("chapter page", "Lecture Slides", "Model Apps", "Data Apps", "Quiz", "AI Podcast")},
        })
    return {
        "question": question,
        "frame": frame,
        "answer_plan": [
            f"1. The book's frame: answer with the model of {frame[0]['title']} (its Key results and notation); read the exact "
            "text with read_section for the sections listed, and quote it with its link.",
            "2. Islandia: if it helps, walk through the mechanism with the book's running example (an illustration, not data).",
            "3. The evidence: use the chapter's data figures (get_data) and, if needed, newer outside data; give source and date.",
            "4. Outside information: add news, web results or papers only now, each filed under a model and a variable "
            "(map_outside_info), and labelled as outside the book; say where it updates or contradicts the book.",
            "5. Check: end with one Check-your-understanding question (get_check_questions) or a practice problem, and the "
            "prerequisite chapters if the learner is new to the model.",
        ],
        "cite": CITE,
    }


@mcp.tool(annotations=RO)
def map_outside_info(
    text: Annotated[str, Field(description="A piece of outside information: a news paragraph, a headline, a web search "
                                           "result, a data release or an abstract")],
    max_chapters: Annotated[int, Field(ge=1, le=5)] = 3,
) -> dict:
    """File outside information under the book's models: which chapters and models it belongs to, which of the book's
    variables, parameters or shocks it moves (from the chapters' notation), the matching sections, and how to read it
    with the model. Use after a web search, to organise what it found."""
    ranked = store.rank_chapters(text, max_chapters)
    tk = set(tokens(text))
    filed = []
    for r in ranked:
        c = r["chapter"]
        moved = [n for n in c["notation"] if tk & set(tokens(n["meaning"]))]
        filed.append({
            **ch_ref(c), "fit": r["score"], "matched_topics": r["matched_topics"],
            "models": (c.get("topics") or {}).get("models", []),
            "variables_it_may_move": moved[:8],
            "key_results": [{"title": k["title"], "equations": k["equations"][:2]} for k in c["key_results"][:5]],
            "sections": [{"section": s["section"], "url": s["url"], "excerpt": short(s["text"], 250)} for s in r["sections"][:3]],
        })
    return {
        "outside_text": short(text, 600),
        "filed_under": filed,
        "how_to_read_it": [
            "Name the model (above) and say whether the news is a shock to a parameter (a barred symbol, e.g. a new "
            "investment rate or a supply shock), a change in a policy variable, or new data on an endogenous variable.",
            "Say what the model predicts next, in the book's notation, and check the prediction against the evidence.",
            "Label it: this information comes from outside the book (give its source and date); the model and the "
            "chapter links come from the book.",
            "Flag anything the book's model leaves out (e.g. a mechanism of a later chapter, or a question the book "
            "calls open in Chapter 21).",
        ],
        "cite": CITE,
    }


@mcp.tool(annotations=RO)
def learning_path(
    goal: Annotated[str, Field(description="A topic, question or chapter the learner wants to understand")],
) -> dict:
    """A reading order through the book for a goal: the prerequisite chapters (in book order), the target chapter with
    its learning goals, and what to read next."""
    try:
        target = get(goal) if re.fullmatch(r"\s*(ch|app|chapter|appendix)?\s*[\dA-Ia-i]{1,2}\s*", goal) else None
    except LookupError:
        target = None
    if target is None:
        ranked = store.rank_chapters(goal, 1)
        if not ranked:
            return error(f"nothing in the book matches {goal!r}")
        target = ranked[0]["chapter"]
    order = [c["id"] for c in store.book["chapters"]]
    seen, stack = set(), list((target.get("topics") or {}).get("prerequisites", []))
    while stack:
        p = stack.pop()
        if p not in seen:
            seen.add(p)
            stack += (chapter_by_id(p).get("topics") or {}).get("prerequisites", [])
    pre = sorted(seen, key=order.index)
    return {
        "goal": goal,
        "first_read": [{**ch_ref(chapter_by_id(p)), "why": chapter_by_id(p).get("question", "")} for p in pre],
        "target": {**ch_ref(target), "learning_goals": target["learning_goals"], "question": target.get("question", "")},
        "then": [ch_ref(chapter_by_id(p)) for p in (target.get("topics") or {}).get("related", [])],
        "math_help": ch_ref(chapter_by_id("appC")),
        "tip": "Each chapter starts with a Model overview (the big idea, the Key results, In words, Check your understanding, "
               "a Recap); then each figure section; then practice problems. Run it in Colab from the chapter's AI Notebook badge.",
    }


# ==================================================================================================== reading the book
@mcp.tool(annotations=RO)
def book_overview() -> dict:
    """The book at a glance: its parts and chapters (each with its guiding question), how to use it with AI, its
    running example Islandia, and its tools and data sources."""
    b = store.book
    chs = {c["id"]: c for c in b["chapters"]}
    return {
        "title": b["title"], "subtitle": b["subtitle"], "author": b["author"], "url": b["url"], "license": b["license"],
        "follows": b["follows"], "islandia": b["islandia"], "how_to_use": b["how_to_use"], "tools": b["tools"],
        "parts": [{"part": p["title"], "chapters": [{"id": cid, "title": chs[cid]["title"], "question": chs[cid].get("question", "")}
                                                     for cid in p["chapters"]]} for p in b["parts"]],
        "built": b["built"], "cite": CITE,
    }


@mcp.tool(annotations=RO)
def list_chapters() -> list[dict]:
    """Every chapter and appendix: id, title, part, guiding question and web page."""
    return [{**ch_ref(c), "part": c["part"], "question": c.get("question", "")} for c in store.book["chapters"]]


@mcp.tool(annotations=RO)
def get_chapter(chapter: Chapter) -> dict:
    """A chapter's map: learning goals, the big idea (question and answer), notation, Key results (titles and
    equations), the outline of its sections with links, its figures, the concluding remarks, and its resources."""
    try:
        c = get(chapter)
    except LookupError as e:
        return error(str(e))
    return {
        **ch_ref(c), "part": c["part"], "question": c.get("question", ""), "answer": c.get("answer", ""),
        "learning_goals": c["learning_goals"], "notation": c["notation"],
        "key_results": [{"title": k["title"], "equations": k["equations"]} for k in c["key_results"]],
        "outline": [{"section": s["title"], "level": s["level"], "url": s["url"]} for s in c["sections"]],
        "figures": c["figures"], "summary": c["summary"], "resources": c["resources"],
        "models": (c.get("topics") or {}).get("models", []),
        "has": {"quiz": "quiz" in c, "podcast": "podcast" in c, "slides": "slides" in c,
                "check_questions": len(c["check_questions"])},
        "markdown": c["markdown"],
    }


@mcp.tool(annotations=RO)
def read_section(
    chapter: Chapter,
    section: Annotated[str, Field(description="A section title or id from get_chapter's outline, e.g. 'Model overview', "
                                              "'Fig. 4: An increase in the investment rate', 'Concluding remarks'")],
    include_subsections: Annotated[bool, Field(description="Also return the ### subsections of a ## section")] = True,
    max_chars: Annotated[int, Field(ge=1000, le=60000)] = 20000,
) -> dict:
    """The text of one section of the book as Markdown (prose, math, labelled boxes such as Key result or In words, and
    the model's Python functions), with its link."""
    try:
        c = get(chapter)
    except LookupError as e:
        return error(str(e))
    want = fold(section).strip()
    secs = c["sections"]
    sec = next((s for s in secs if fold(s["title"]) == want or s["id"] == want), None) or \
        next((s for s in secs if want in fold(s["title"])), None)
    if sec is None:
        words = set(tokens(section))
        sec = max(secs, key=lambda s: len(words & set(tokens(s["title"]))))
        if not words & set(tokens(sec["title"])):
            return error(f"no section of {c['id']} matches {section!r}; get_chapter('{c['id']}') lists them")
    titles = {sec["title"]}
    if include_subsections and sec["level"] == 2:
        titles |= {s["title"] for s in secs if s["parent"] == sec["title"]}
    parts = [ch["text"] for ch in store.chunks if ch["chapter"] == c["id"] and ch["kind"] != "podcast" and ch["section"] in titles]
    text = "\n\n".join(parts)
    return {"chapter": ch_ref(c), "section": sec["title"], "url": sec["url"], "truncated": len(text) > max_chars,
            "text": text[:max_chars]}


@mcp.tool(annotations=RO)
def search_book(
    query: Annotated[str, Field(description="Words to search for")],
    chapter: Annotated[str | None, Field(description="Limit to one chapter (id or number)")] = None,
    kind: Annotated[Literal["any", "text", "overview", "figure", "code", "practice", "summary", "podcast", "preface"],
                    Field(description="Limit to a kind of section")] = "any",
    limit: Annotated[int, Field(ge=1, le=25)] = 8,
) -> dict:
    """Full-text search over the book, its practice problems and its podcast transcripts. Returns the best sections
    with a short excerpt and the link to each."""
    cid = None
    if chapter:
        try:
            cid = get(chapter)["id"]
        except LookupError as e:
            return error(str(e))
    hits = store.search(query, cid, None if kind == "any" else (kind,), limit)
    return {"query": query, "results": [{"chapter": h["chapter"], "chapter_title": h["chapter_title"], "section": h["section"],
                                         "kind": h["kind"], "url": h["url"], "score": round(s, 2), "excerpt": short(h["text"], 450)}
                                        for s, h in hits]}


@mcp.tool(annotations=RO)
def get_key_results(chapter: Chapter) -> dict:
    """A chapter's Key results: each boxed result with its equations and the sentence that explains it."""
    try:
        c = get(chapter)
    except LookupError as e:
        return error(str(e))
    return {"chapter": ch_ref(c), "notation": c["notation"], "key_results": c["key_results"]}


@mcp.tool(annotations=RO)
def get_concept(term: Annotated[str, Field(description="A term or symbol, e.g. 'steady state', 'Okun's law', 'user cost'")]) -> dict:
    """Where the book defines or uses a concept: the chapters and sections (with links), and the best passages that
    explain it."""
    want = fold(term).strip()
    exact = [c for c in store.concepts if fold(c["term"]) == want]
    near = [c for c in store.concepts if want in fold(c["term"]) and c not in exact][:10]
    hits = store.search(term, limit=5)
    return {"term": term, "defined_in": exact + near,
            "passages": [{"chapter": h["chapter"], "section": h["section"], "url": h["url"], "excerpt": short(h["text"], 500)}
                         for _, h in hits]}


# ==================================================================================================== practice
@mcp.tool(annotations=RO)
def get_check_questions(chapter: Chapter, with_answers: bool = True) -> dict:
    """The Check-your-understanding questions of a chapter's Model overview, with their answers (set with_answers
    false to quiz a learner first)."""
    try:
        c = get(chapter)
    except LookupError as e:
        return error(str(e))
    qs = c["check_questions"] if with_answers else [{"question": q["question"]} for q in c["check_questions"]]
    return {"chapter": ch_ref(c), "questions": qs}


@mcp.tool(annotations=RO)
def get_practice_problems(
    chapter: Chapter,
    kind: Annotated[Literal["all", "conceptual", "data", "modeling"], Field(description="Conceptual, data-based or modeling problems")] = "all",
    max_chars: Annotated[int, Field(ge=1000, le=60000)] = 30000,
) -> dict:
    """A chapter's practice problems (Basic, Intermediate, Challenge) with hints and worked solutions, as Markdown."""
    try:
        c = get(chapter)
    except LookupError as e:
        return error(str(e))
    words = {"conceptual": "Conceptual", "data": "Data", "modeling": "Modeling"}
    parts = [ch["text"] for ch in store.chunks if ch["chapter"] == c["id"] and ch["kind"] == "practice"
             and (kind == "all" or ch["section"].startswith(words[kind]))]
    if not parts:
        return error(f"{c['id']} has no practice problems of that kind")
    text = "\n\n".join(parts)
    return {"chapter": ch_ref(c), "url": c["url"] + "#practice-problems", "truncated": len(text) > max_chars, "text": text[:max_chars]}


@mcp.tool(annotations=RO)
def get_quiz(
    chapter: Chapter,
    set: Annotated[Literal["practice", "exam"], Field(description="practice: with the key and feedback; exam: questions only")] = "practice",
) -> dict:
    """A chapter's quiz questions. The Practice set comes with the correct answers and feedback on every option; the
    Exam set has no key (the interactive quiz shows it to learners who pass): help the learner reason instead."""
    try:
        c = get(chapter)
    except LookupError as e:
        return error(str(e))
    rel = f"ai/quiz/{c['id']}.json"
    if not store.has(rel):
        return error(f"{c['id']} has no quiz")
    q = store.json(rel)
    return {"chapter": ch_ref(c), "interactive": c["resources"].get("Quiz"), "set": set, "meta": q.get("meta", {}),
            "questions": q[set]}


# ==================================================================================================== resources
@mcp.tool(annotations=RO)
def get_resources(chapter: Chapter) -> dict:
    """Every learning resource of a chapter: the web page, the Colab notebook, lecture slides, interactive slides,
    Data Apps and Model Apps (code-free interactive charts), the quiz, the AI podcast, the mind map and the snapshots."""
    try:
        c = get(chapter)
    except LookupError as e:
        return error(str(e))
    return {"chapter": ch_ref(c), "resources": c["resources"], "podcast": c.get("podcast"), "slides": c.get("slides"),
            "quiz": c.get("quiz"), "markdown": c["markdown"]}


@mcp.tool(annotations=RO)
def get_data(chapter: Chapter) -> dict:
    """The data behind a chapter's figures: each figure's Sources note (series, provider, citation) and the chapter's
    CSV files (direct download links), to show the facts or to fetch newer data."""
    try:
        c = get(chapter)
    except LookupError as e:
        return error(str(e))
    return {"chapter": ch_ref(c), "figures": c["figures"],
            "sources": [{"figure": s["figure"], "url": s["url"], "note": s["note"]} for s in c["data_sources"]],
            "files": c["data_files"], "readme": c.get("data_readme"),
            "note": "The book's data were collected in 2026; the Sources notes name the series to update (FRED, World "
                    "Bank, Penn World Table, IMF WEO, ...). Appendix B shows how to download them with Python."}


@mcp.tool(annotations=RO)
def read_podcast(chapter: Chapter, max_chars: Annotated[int, Field(ge=1000, le=80000)] = 40000) -> dict:
    """The transcript of a chapter's AI podcast (two voices, a host and an economist), with the audio link."""
    try:
        c = get(chapter)
    except LookupError as e:
        return error(str(e))
    if "podcast" not in c:
        return error(f"{c['id']} has no podcast")
    text = store.text(f"ai/md/{c['id']}-podcast.md")
    return {"chapter": ch_ref(c), "podcast": c["podcast"], "truncated": len(text) > max_chars, "text": text[:max_chars]}


@mcp.tool(annotations=RO)
def read_slides(chapter: Chapter, max_chars: Annotated[int, Field(ge=1000, le=80000)] = 40000) -> dict:
    """The text of a chapter's lecture slides (titles, bullets and speaker notes), with the link to the deck."""
    try:
        c = get(chapter)
    except LookupError as e:
        return error(str(e))
    if "slides" not in c:
        return error(f"{c['id']} has no slides")
    text = store.text(f"ai/md/{c['id']}-slides.md")
    return {"chapter": ch_ref(c), "deck": c["slides"]["deck"], "truncated": len(text) > max_chars, "text": text[:max_chars]}


# ==================================================================================================== all materials and data
MATERIALS = {
    "text": ("{id}.md", "the chapter text (prose, math, boxes, model functions)"),
    "code": ("{id}-code.md", "every code cell of the notebook, drawing, widget and website code included, by section"),
    "notebook": ("{id}-notebook.md", "the notebook edition with saved outputs (numbers, tables) and chart images (links)"),
    "mindmap": ("{id}-mindmap.md", "the outline of the chapter's mind map, with the key numbers"),
    "activities": ("{id}-activities.md", "the interactive class activities (AhaSlides) with answers and instructor notes"),
    "quiz": ("{id}-quiz.md", "the quiz (Practice set with answers; Exam set questions only)"),
    "podcast": ("{id}-podcast.md", "the AI podcast transcript"),
    "podcast-ja": ("{id}-podcast-ja.md", "the Japanese AI podcast transcript"),
    "lesson-ja": ("{id}-lesson-ja.md", "the Japanese lesson (N1 study page) built on the Japanese podcast"),
    "slides": ("{id}-slides.md", "the lecture slides: titles, bullets and speaker notes"),
}
Material = Annotated[Literal["text", "code", "notebook", "mindmap", "activities", "quiz", "podcast", "podcast-ja", "lesson-ja", "slides"],
                     Field(description="Which material of the chapter (list_materials shows what each chapter has)")]


@mcp.tool(annotations=RO)
def list_materials(chapter: Annotated[str | None, Field(description="A chapter, or none for the whole book")] = None) -> dict:
    """What the book offers, chapter by chapter: the text, the full code, the notebook edition with outputs, the mind
    map, class activities, quiz, podcasts (English and Japanese), Japanese lesson and slides; plus the Preface, the
    snapshot and data pages, and the data files."""
    chs = [get(chapter)] if chapter else store.book["chapters"]
    rows = []
    for c in chs:
        have = {k: d for k, (f, d) in MATERIALS.items() if store.has("ai/md/" + f.format(id=c["id"]))}
        rows.append({**ch_ref(c), "materials": have})
    b = store.book
    return {"chapters": rows, "book": {"preface": "read_preface()", "apps": b.get("apps", {}),
                                       "data": b.get("data", {})},
            "not_included": b.get("not_included", "")}


@mcp.tool(annotations=RO)
def read_material(
    chapter: Chapter,
    material: Material = "text",
    section: Annotated[str | None, Field(description="Only the part under a heading that contains these words, e.g. 'Fig. 4'")] = None,
    offset: Annotated[int, Field(ge=0, description="Start at this character (for long files; see next_offset)")] = 0,
    max_chars: Annotated[int, Field(ge=1000, le=80000)] = 30000,
) -> dict:
    """Read any material of a chapter as Markdown, whole or one section, in pages (offset, next_offset)."""
    try:
        c = get(chapter)
    except LookupError as e:
        return error(str(e))
    rel = "ai/md/" + MATERIALS[material][0].format(id=c["id"])
    if not store.has(rel):
        return error(f"{c['id']} has no {material}; list_materials('{c['id']}') shows what it has")
    text = store.text(rel)
    if section:
        want = fold(section)
        parts, cur, fenced = [], [], False      # split at headings outside code blocks
        for ln in text.split("\n"):
            if ln.startswith("```"):
                fenced = not fenced
            if not fenced and re.match(r"#{1,4} ", ln) and cur:
                parts.append("\n".join(cur))
                cur = []
            cur.append(ln)
        parts.append("\n".join(cur))
        parts = [p for p in parts if p.strip()]
        hit = [i for i, p in enumerate(parts) if p.startswith("#") and want in fold(p.split("\n", 1)[0])]
        if not hit:
            return error(f"no heading of {material} matches {section!r}")
        i = hit[0]
        level = len(re.match(r"#+", parts[i]).group(0))
        j = i + 1
        while j < len(parts) and re.match(r"#+", parts[j]) and len(re.match(r"#+", parts[j]).group(0)) > level:
            j += 1
        text = "\n".join(parts[i:j])
    chunk = text[offset: offset + max_chars]
    nxt = offset + max_chars if offset + max_chars < len(text) else None
    return {"chapter": ch_ref(c), "material": material, "description": MATERIALS[material][1], "file": store.base + rel,
            "length": len(text), "offset": offset, "next_offset": nxt, "text": chunk}


@mcp.tool(annotations=RO)
def read_preface(offset: Annotated[int, Field(ge=0)] = 0, max_chars: Annotated[int, Field(ge=1000, le=80000)] = 40000) -> dict:
    """The Preface: why the book exists, its cycle from data to facts to models, how AI is used, and the resources."""
    text = store.text("ai/md/preface.md")
    return {"url": BOOK_URL, "length": len(text), "offset": offset,
            "next_offset": offset + max_chars if offset + max_chars < len(text) else None, "text": text[offset: offset + max_chars]}


@mcp.tool(annotations=RO)
def find_data(
    query: Annotated[str | None, Field(description="Words in a file name or its columns, e.g. 'pwt', 'inflation', 'unemployment'")] = None,
    chapter: Annotated[str | None, Field(description="Only the files of one chapter's data folder")] = None,
    limit: Annotated[int, Field(ge=1, le=100)] = 30,
) -> dict:
    """The book's data files (CSV and their READMEs): path, columns, number of rows and download URL. Read one with read_data."""
    files = store.json("ai/data.json")["files"]
    if chapter:
        try:
            cid = get(chapter)["id"]
        except LookupError as e:
            return error(str(e))
        files = [f for f in files if f["folder"] == cid]
    if query:
        words = [fold(w) for w in query.split()]
        files = [f for f in files if all(w in fold(f["path"] + " " + " ".join(f.get("columns", []))) for w in words)]
    return {"count": len(files), "files": files[:limit]}


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def read_data(
    path: Annotated[str, Field(description="A data file's path from find_data, e.g. data/ch05/fig5-3.csv")],
    columns: Annotated[list[str] | None, Field(description="Only these columns")] = None,
    where: Annotated[str | None, Field(description="Keep rows where a column equals a value, e.g. 'country=Bolivia' or 'iso3=JPN'")] = None,
    max_rows: Annotated[int, Field(ge=1, le=2000)] = 200,
) -> dict:
    """Read one of the book's data files from its public GitHub repository: a CSV as rows (optionally some columns and
    a filter), a README or other text file as text. The Sources notes of the chapter (get_data) say where each series
    comes from."""
    import csv
    import io
    import httpx
    files = {f["path"]: f for f in store.json("ai/data.json")["files"]}
    f = files.get(path.lstrip("/"))
    if f is None:
        return error(f"{path!r} is not a data file of the book; find_data lists them")
    try:
        r = httpx.get(f["url"], timeout=60, follow_redirects=True)
        r.raise_for_status()
    except httpx.HTTPError as e:
        return error(f"could not download {f['url']}: {e}")
    if not path.endswith(".csv"):
        return {"path": path, "url": f["url"], "text": r.text[:80000]}
    rows = list(csv.DictReader(io.StringIO(r.text)))
    if where and "=" in where:
        k, v = (x.strip() for x in where.split("=", 1))
        if rows and k not in rows[0]:
            return error(f"no column {k!r}; the columns are {list(rows[0])}")
        rows = [row for row in rows if fold(row.get(k, "")) == fold(v)]
    if columns:
        missing = [c for c in columns if rows and c not in rows[0]]
        if missing:
            return error(f"no column {missing}; the columns are {list(rows[0])}")
        rows = [{c: row[c] for c in columns} for row in rows]
    return {"path": path, "url": f["url"], "columns": f.get("columns"), "matching_rows": len(rows),
            "truncated": len(rows) > max_rows, "rows": rows[:max_rows]}


# ==================================================================================================== resources and prompts
@mcp.resource("macro102://book", mime_type="application/json")
def book_resource() -> str:
    """The book's structured index (ai/book.json): chapters, goals, sections, Key results, notation, resources."""
    return store.text("ai/book.json")


@mcp.resource("macro102://chapter/{chapter}", mime_type="text/markdown")
def chapter_resource(chapter: str) -> str:
    """One chapter or appendix as Markdown (e.g. macro102://chapter/ch05)."""
    return store.text(f"ai/md/{get(chapter)['id']}.md")


@mcp.prompt()
def explain_with_book(question: str) -> str:
    """Answer a question with the book as the frame, then outside information."""
    return (f"Question: {question}\n\nUse the macro102 tools. Call frame_question first, then read_section for the two "
            "best sections. Answer in three labelled layers: (1) What the book says: the model, its notation and a short "
            "Islandia illustration, with the chapter and section links; (2) What is new or outside the book: search the "
            "web for recent data or events if useful, file each finding with map_outside_info, and give source and date; "
            "(3) How they fit: where the outside facts confirm, update or challenge the model. End with one "
            "Check-your-understanding question and the prerequisite chapters.")


@mcp.prompt()
def filter_web_info(topic: str) -> str:
    """Search the web on a topic and organise what you find with the book's models."""
    return (f"Topic: {topic}\n\nSearch the web for the most recent and reliable information on this topic. Then use the "
            "macro102 tools: frame_question on the topic, and map_outside_info on each important finding. Write a brief "
            "organised by the book's chapters and models (not by source): for each model, what the outside information "
            "says, which variable or parameter it moves, what the model predicts, and the book's links. List what does "
            "not fit any model of the book as open questions. Give sources and dates for every outside fact.")


@mcp.prompt()
def study_session(chapter: str) -> str:
    """A guided study session on one chapter."""
    return (f"Run a study session on chapter {chapter} of the book with the macro102 tools. Start with get_chapter "
            "(goals, big idea, Key results). Teach the Model overview in small steps with Islandia, asking one "
            "Check-your-understanding question at a time (get_check_questions with_answers=false; reveal the answer "
            "after my reply). Then show one figure section and its interactive Model or Data App (get_resources), and "
            "end with two practice problems (get_practice_problems) and the quiz link. Link every page you use.")


@mcp.prompt()
def quiz_me(chapter: str, n: str = "5") -> str:
    """A short quiz from the chapter's Practice set, one question at a time."""
    return (f"Quiz me on chapter {chapter}: take {n} questions from get_quiz(set='practice'), one at a time. Wait for my "
            "answer, then give the feedback of the option I chose and of the correct one, with the section link "
            "(search_book on the question's concept). Keep score and suggest what to reread at the end.")


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
