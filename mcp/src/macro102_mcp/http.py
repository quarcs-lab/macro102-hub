"""The same server over HTTP (MCP streamable HTTP), for a hosted connector: claude.ai (web and phone), ChatGPT, or any
client that takes a URL. Stateless and read-only, no login.

    macro102-mcp-http                 # listens on $HOST:$PORT (default 0.0.0.0:7860), MCP endpoint /mcp
"""
from __future__ import annotations

import os
import time
from collections import defaultdict, deque

from mcp.server.transport_security import TransportSecuritySettings
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.middleware.cors import CORSMiddleware
from starlette.responses import HTMLResponse, JSONResponse, PlainTextResponse
from starlette.routing import Route

from . import __version__
from .server import PAGE, mcp

RATE = int(os.environ.get("MACRO102_RATE", "120"))      # requests per minute per client address


def landing(request):
    url = str(request.base_url).rstrip("/") + "/mcp"
    return HTMLResponse(f"""<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>macro102 MCP server</title><body style="font:16px/1.5 system-ui;max-width:42rem;margin:3rem auto;padding:0 1rem">
<h1>macro102 MCP server</h1><p>The book <i>Data Science and Macroeconomic Models</i> as a learning filter for AI
assistants. This is a remote MCP server (version {__version__}); its address is</p>
<pre style="background:#eee;padding:.6rem;overflow:auto">{url}</pre>
<p>Add it as a custom connector in claude.ai (Settings → Connectors), ChatGPT, or any MCP client. How to use it:
<a href="{PAGE}">{PAGE}</a></p></body>""")


def health(request):
    return JSONResponse({"ok": True, "version": __version__})


def build_app():
    app = mcp.streamable_http_app(stateless_http=True, json_response=True, host="0.0.0.0",
                                  transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=False))
    app.router.routes += [Route("/", landing), Route("/health", health)]
    hits: dict[str, deque] = defaultdict(deque)

    async def limit(request, call_next):
        if request.url.path.startswith("/mcp"):
            who = (request.headers.get("x-forwarded-for") or (request.client.host if request.client else "?")).split(",")[0].strip()
            q, now = hits[who], time.monotonic()
            while q and now - q[0] > 60:
                q.popleft()
            if len(q) >= RATE:
                return PlainTextResponse("Too many requests: at most %d a minute." % RATE, status_code=429)
            q.append(now)
        return await call_next(request)

    app.add_middleware(BaseHTTPMiddleware, dispatch=limit)
    app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["GET", "POST", "DELETE", "OPTIONS"],
                       allow_headers=["*"], expose_headers=["Mcp-Session-Id"])
    return app


def main() -> None:
    import uvicorn
    os.environ.setdefault("MACRO102_TTL", "3600")
    uvicorn.run(build_app(), host=os.environ.get("HOST", "0.0.0.0"), port=int(os.environ.get("PORT", "7860")),
                proxy_headers=True, forwarded_allow_ips="*")


if __name__ == "__main__":
    main()
