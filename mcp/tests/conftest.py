"""Fixtures: the hub folder (with its ai/ files) served over HTTP, and a real MCP client that starts the server over
stdio against it, with an empty cache."""
import functools
import http.server
import json
import os
import sys
import threading
from contextlib import asynccontextmanager
from pathlib import Path

import pytest
from mcp import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client

HUB = Path(os.environ.get("MACRO102_HUB") or Path(__file__).resolve().parents[2]).resolve()


@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"


@pytest.fixture(scope="session")
def site(tmp_path_factory):
    if not (HUB / "ai" / "catalog.json").exists():
        pytest.skip("no ai/ files: python3 scripts/build_ai.py --book ../macro102-site")
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(HUB))
    h.log_message = lambda *a, **k: None
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield {"base": f"http://127.0.0.1:{srv.server_address[1]}/", "cache": str(tmp_path_factory.mktemp("cache"))}
    srv.shutdown()


@pytest.fixture
def mcp_call(site):
    @asynccontextmanager
    async def session():
        env = {**os.environ, "MACRO102_BASE": site["base"], "MACRO102_CACHE": site["cache"]}
        params = StdioServerParameters(command=sys.executable, args=["-m", "macro102_mcp"], env=env)
        async with stdio_client(params) as (r, w), ClientSession(r, w) as s:
            await s.initialize()
            yield s

    async def call(name, **args):
        async with session() as s:
            res = await s.call_tool(name, args)
            text = "".join(c.text for c in res.content if getattr(c, "type", "") == "text")
            return json.loads(text)
    call.session = session
    return call
