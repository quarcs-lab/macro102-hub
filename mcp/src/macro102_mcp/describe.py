"""The server's tools, resources and prompts as JSON, for the hub's For AI page (so the page cannot drift from the
server). Usage: python -m macro102_mcp.describe > ../mcp-dist/tools.json"""
import asyncio
import json
import sys

from . import __version__
from .server import mcp

GROUPS = {
    "the learning filter": ["frame_question", "map_outside_info", "learning_path"],
    "reading the book": ["book_overview", "list_chapters", "get_chapter", "read_section", "search_book", "get_key_results", "get_concept"],
    "practice": ["get_check_questions", "get_practice_problems", "get_quiz"],
    "resources": ["get_resources", "get_data", "read_podcast", "read_slides"],
    "all materials and data": ["list_materials", "read_material", "read_preface", "find_data", "read_data"],
}


async def describe() -> dict:
    tools = {t.name: t for t in await mcp.list_tools()}
    grouped = [n for names in GROUPS.values() for n in names]
    if set(tools) - set(grouped):
        raise SystemExit(f"describe: tools without a group: {sorted(set(tools) - set(grouped))}")
    res = await mcp.list_resources()
    tpl = await mcp.list_resource_templates()
    prompts = await mcp.list_prompts()
    first = lambda d: " ".join((d or "").split())
    return {
        "server": "macro102", "package": "macro102-mcp", "version": __version__,
        "groups": [{"group": g, "tools": [{"name": n, "description": first(tools[n].description),
                                           "parameters": list(tools[n].input_schema.get("properties", {})),
                                           "required": tools[n].input_schema.get("required", [])} for n in names]}
                   for g, names in GROUPS.items()],
        "resources": [{"uri": str(r.uri), "description": r.description} for r in res] +
                     [{"uri": t.uri_template, "description": t.description} for t in tpl],
        "prompts": [{"name": p.name, "description": p.description, "arguments": [a.name for a in (p.arguments or [])]} for p in prompts],
    }


if __name__ == "__main__":
    json.dump(asyncio.run(describe()), sys.stdout, indent=1, ensure_ascii=False)
    sys.stdout.write("\n")
