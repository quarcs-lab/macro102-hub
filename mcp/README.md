# macro102 MCP server

A local [Model Context Protocol](https://modelcontextprotocol.io) server for the book
[*Intermediate Macroeconomics: An Interactive Data Science Approach*](https://quarcs-lab.github.io/macro102-site/)
by Carlos Mendez. It turns the book into a **learning filter** for AI assistants (Claude Code, Claude Desktop, Cursor,
VS Code and other MCP clients): ask a macroeconomics question, and the assistant first finds the chapters, models, Key
results, notation and sections that fit, answers through the book, and then files outside information (web search,
news, new data) under the book's models, labelled as outside the book.

The server runs on your computer. On first use it downloads the book's AI files from the hub website (about 6.5 MB:
`ai/book.json`, `ai/chunks.json`, `ai/concepts.json`, and each quiz, podcast transcript or slide text the first time a
tool reads it), checks every file against its SHA-256 in `ai/catalog.json`, and caches it in `~/.cache/macro102/`.
`read_data` downloads the data file it is asked for from the book's public GitHub repository. It sends nothing anywhere
else. Everything of the book's own is served; the text, scans, audio and translations of Jones (2024) are not (they are
not ours to share).

**Online:** <https://macro102-mcp.vercel.app/mcp> (add it as a custom connector in claude.ai or ChatGPT; Claude Code:
`claude mcp add --transport http macro102 https://macro102-mcp.vercel.app/mcp`). Deployed from `mcp/vercel/`.

**Changelog.** 1.2.2 (2026-12-30): the new title of the book, in the instructions and the citation.
1.2.1 (2026-12-10): `frame_question` no longer fails when a question matches the preface best.
1.2.0 (2026-12-10): an HTTP mode (`macro102-mcp-http`, extra `[http]`) for the hosted server on Vercel
(`mcp/vercel/`); a long-running server rereads the book every hour (`MACRO102_TTL`). 1.1.0 (2026-12-10): all the book's own materials (`list_materials`, `read_material`, `read_preface`) and
its data (`find_data`, `read_data`). 1.0.0 (2026-12-10): first release.

## Install

Needs [uv](https://docs.astral.sh/uv/). The wheel is served by the hub website.

**Claude Code**

```sh
claude mcp add macro102 -- uvx --from https://quarcs-lab.github.io/macro102-hub/mcp/macro102_mcp-1.2.2-py3-none-any.whl macro102-mcp
```

**Claude Desktop** (`claude_desktop_config.json`), **Cursor** (`.cursor/mcp.json`) and other clients:

```json
{
  "mcpServers": {
    "macro102": {
      "command": "uvx",
      "args": ["--from", "https://quarcs-lab.github.io/macro102-hub/mcp/macro102_mcp-1.2.2-py3-none-any.whl", "macro102-mcp"]
    }
  }
}
```

**VS Code** (`.vscode/mcp.json`): the same, under `"servers"` with `"type": "stdio"`.

**From a clone of the repository:** `uv run --directory mcp macro102-mcp`.

Chat apps that cannot start a local server (ChatGPT, Gemini, the Claude web app) can read
[`llms.txt`](https://quarcs-lab.github.io/macro102-hub/llms.txt) or take the
[knowledge pack](https://quarcs-lab.github.io/macro102-hub/ai/macro102-knowledge-pack.zip) instead.

## Tools

| group | tools |
|---|---|
| the learning filter | `frame_question`, `map_outside_info`, `learning_path` |
| reading the book | `book_overview`, `list_chapters`, `get_chapter`, `read_section`, `search_book`, `get_key_results`, `get_concept` |
| practice | `get_check_questions`, `get_practice_problems`, `get_quiz` (the Exam set without its key) |
| resources | `get_resources`, `get_data`, `read_podcast`, `read_slides` |
| all materials and data | `list_materials`, `read_material` (text, full code, notebook edition with outputs, mind map, class activities, quiz, podcasts in English and Japanese, Japanese lesson, slides), `read_preface`, `find_data`, `read_data` (the book's CSV files, from GitHub) |

Resources: `macro102://book`, `macro102://chapter/{chapter}`.
Prompts: `explain_with_book`, `filter_web_info`, `study_session`, `quiz_me`.

## Development

```sh
python3 ../scripts/build_ai.py --book ../../macro102-site   # rebuild ai/ from the book
uv run pytest                                               # tests against the local ai/ files
uv build --wheel -o ../mcp-dist && uv run python -m macro102_mcp.describe > ../mcp-dist/tools.json
```

`MACRO102_BASE` points the server at another copy of the website, `MACRO102_CACHE` at another cache folder.

Licence: CC BY-NC 4.0. The book follows the structure of Jones, *Macroeconomics*, 6th edition (2024); it is original
text, not affiliated with the textbook, and contains no textbook text.
