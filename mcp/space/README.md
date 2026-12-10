---
title: macro102 MCP
emoji: 📈
colorFrom: blue
colorTo: indigo
sdk: docker
app_port: 7860
pinned: false
license: cc-by-nc-4.0
short_description: The book Data Science and Macroeconomic Models as an MCP server
---

# macro102 MCP server

A remote, read-only [Model Context Protocol](https://modelcontextprotocol.io) server for the open book
*Data Science and Macroeconomic Models* (Carlos Mendez). It lets AI assistants use the book as a learning filter:
questions and outside information are framed by the book's chapters, models, notation and key results.

- MCP endpoint: `https://<this-space>.hf.space/mcp` (streamable HTTP, no login)
- How to use it: <https://quarcs-lab.github.io/macro102-hub/for-ai.html>
- Source: <https://github.com/quarcs-lab/macro102-hub/tree/main/mcp>

The Space only runs the server; its content comes from the book's public files and refreshes every hour.
