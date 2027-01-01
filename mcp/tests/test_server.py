"""The server through a real stdio client against the local ai/ files."""
import pytest

pytestmark = pytest.mark.anyio


async def test_tools_listed(mcp_call):
    async with mcp_call.session() as s:
        tools = {t.name for t in (await s.list_tools()).tools}
        prompts = {p.name for p in (await s.list_prompts()).prompts}
    assert {"frame_question", "map_outside_info", "learning_path", "read_section", "search_book", "get_quiz"} <= tools
    assert len(tools) == 22
    assert prompts == {"explain_with_book", "filter_web_info", "study_session", "quiz_me"}


@pytest.mark.parametrize("question, expect", [
    ("Why did the Fed raise interest rates so fast in 2022, and how does that lower inflation?", {"ch12", "ch13"}),
    ("Can a poor country get rich just by saving and investing more?", {"ch05"}),
    ("Is the US government debt sustainable when interest rates are higher than growth?", {"ch18"}),
    ("Will tariffs reduce the trade deficit?", {"ch19"}),
    ("Why is the yen so weak against the dollar?", {"ch20"}),
    ("Could artificial intelligence raise long-run growth?", {"ch06"}),
    ("Why do some countries have hyperinflation?", {"ch08"}),
])
async def test_frame_question_finds_the_model(mcp_call, question, expect):
    r = await mcp_call("frame_question", question=question)
    ids = [f["id"] for f in r["frame"]]
    assert expect & set(ids[:2]), (question, ids)
    f = r["frame"][0]
    assert f["url"].startswith("https://quarcs-lab.github.io/macro102-site/notebooks/")
    assert f["key_results"] and f["sections"] and r["answer_plan"] and r["cite"]
    assert all(s["url"].startswith(f["url"]) for s in f["sections"])


async def test_frame_question_preface_words(mcp_call):
    """Words the preface matches best (it is in the index but is not a chapter) must not break the ranking."""
    r = await mcp_call("frame_question", question="How is this book organized: data, stylized facts, then models, "
                       "with AI-powered Python notebooks and a preface?", max_chapters=5)
    assert r["frame"] and all(f["id"] != "preface" for f in r["frame"])


async def test_map_outside_info(mcp_call):
    news = ("The European Central Bank cut its deposit rate by a quarter point on Thursday as euro-area inflation "
            "eased toward its 2 percent target, while growth stayed weak.")
    r = await mcp_call("map_outside_info", text=news)
    ids = [f["id"] for f in r["filed_under"]]
    assert {"ch12", "ch13"} & set(ids[:2]), ids
    assert r["how_to_read_it"]


async def test_chapter_lookup_and_sections(mcp_call):
    for ref in ("ch05", "5", "Chapter 5", "Solow"):
        r = await mcp_call("get_chapter", chapter=ref)
        assert r["id"] == "ch05", ref
    r = await mcp_call("get_chapter", chapter="C")
    assert r["id"] == "appC"
    r = await mcp_call("get_chapter", chapter="ch05")
    assert len(r["learning_goals"]) >= 5 and r["key_results"] and r["notation"] and r["figures"]
    s = await mcp_call("read_section", chapter="ch05", section="Model overview")
    assert "Islandia" in s["text"] and "steady state" in s["text"] and s["url"].endswith("#model-overview")
    s = await mcp_call("read_section", chapter="5", section="Fig. 4")
    assert s["section"].startswith("Fig. 4") and "#fig.-4-" in s["url"]
    bad = await mcp_call("get_chapter", chapter="zzz qqq")
    assert "error" in bad


async def test_search_concept_and_path(mcp_call):
    r = await mcp_call("search_book", query="Okun's law", limit=5)
    assert r["results"] and r["results"][0]["chapter"] == "ch09"
    r = await mcp_call("get_concept", term="steady state")
    assert any(w["chapter"] == "ch05" for c in r["defined_in"] for w in c["where"])
    r = await mcp_call("learning_path", goal="the AS/AD model")
    assert r["target"]["id"] == "ch13"
    assert [c["id"] for c in r["first_read"]][-1] == "ch12"


async def test_practice_and_quiz(mcp_call):
    r = await mcp_call("get_check_questions", chapter="ch05", with_answers=False)
    assert r["questions"] and "answer" not in r["questions"][0]
    r = await mcp_call("get_practice_problems", chapter="ch05", kind="modeling")
    assert "Problem" in r["text"]
    r = await mcp_call("get_quiz", chapter="ch05", set="practice")
    assert any(o.get("correct") for o in r["questions"][0]["options"])
    r = await mcp_call("get_quiz", chapter="ch05", set="exam")
    assert all("correct" not in o and "feedback" not in o for q in r["questions"] for o in q["options"])


async def test_resources(mcp_call):
    r = await mcp_call("get_resources", chapter="ch12")
    assert "Lecture Slides" in r["resources"] and r["podcast"]
    r = await mcp_call("get_data", chapter="ch05")
    assert r["files"] and r["files"][0]["csv"].startswith("https://raw.githubusercontent.com/")
    r = await mcp_call("read_podcast", chapter="ch05")
    assert "HOST:" in r["text"]
    r = await mcp_call("read_slides", chapter="ch05")
    assert r["deck"].endswith("/slides/ch05/")


async def test_all_materials(mcp_call):
    r = await mcp_call("list_materials", chapter="ch05")
    assert {"text", "code", "notebook", "mindmap", "activities", "quiz", "podcast", "podcast-ja", "lesson-ja", "slides"} <= set(r["chapters"][0]["materials"])
    assert "Jones" in r["not_included"]
    r = await mcp_call("read_material", chapter="ch05", material="code", section="Fig. 1")
    assert "pm.solow(k0=2.7).plot()" in r["text"] and "def " not in r["text"]      # the chapter calls the library
    r = await mcp_call("read_material", chapter="ch05", material="notebook", max_chars=5000)
    assert r["next_offset"] == 5000 and r["length"] > 5000
    r = await mcp_call("read_material", chapter="ch12", material="podcast-ja")
    assert "HOST" in r["text"]
    r = await mcp_call("read_preface")
    assert "Key resources" in r["text"]
    r = await mcp_call("find_data", query="pwt", chapter="ch05")
    assert any(f["path"] == "data/ch05/pwt_panel.csv" for f in r["files"])


async def test_read_data_from_github(mcp_call):
    r = await mcp_call("read_data", path="data/ch05/fig5-3.csv", max_rows=5)
    assert r["rows"] and r["matching_rows"] > 50
    bad = await mcp_call("read_data", path="data/nope.csv")
    assert "error" in bad


def test_http_app():
    from starlette.testclient import TestClient
    from macro102_mcp.http import build_app
    with TestClient(build_app()) as c:
        assert c.get("/health").json()["ok"]
        assert "/mcp" in c.get("/").text
        r = c.post("/mcp", headers={"accept": "application/json, text/event-stream"},
                   json={"jsonrpc": "2.0", "id": 1, "method": "tools/list"})
        assert r.status_code == 200 and len(r.json()["result"]["tools"]) == 22


def test_http_rate_limit_not_forgeable(monkeypatch):
    from starlette.testclient import TestClient
    import macro102_mcp.http as h
    monkeypatch.setattr(h, "RATE", 3)
    monkeypatch.setattr(h, "TRUSTED_HOPS", 1)
    with TestClient(h.build_app()) as c:
        body = {"jsonrpc": "2.0", "id": 1, "method": "tools/list"}
        hd = {"accept": "application/json, text/event-stream"}
        codes = [c.post("/mcp", json=body, headers={**hd, "x-forwarded-for": f"10.0.0.{i}, 1.2.3.4"}).status_code
                 for i in range(5)]
        assert codes == [200, 200, 200, 429, 429]      # a forged first hop does not reset the limit



def test_http_rate_limit_ignores_xff_without_proxy(monkeypatch):
    from starlette.testclient import TestClient
    import macro102_mcp.http as h
    monkeypatch.setattr(h, "RATE", 2)
    monkeypatch.setattr(h, "TRUSTED_HOPS", 0)
    with TestClient(h.build_app()) as c:
        body = {"jsonrpc": "2.0", "id": 1, "method": "tools/list"}
        hd = {"accept": "application/json, text/event-stream"}
        codes = [c.post("/mcp", json=body, headers={**hd, "x-forwarded-for": f"9.9.9.{i}"}).status_code for i in range(3)]
        assert codes == [200, 200, 429]                # fake addresses are ignored with no trusted proxy
