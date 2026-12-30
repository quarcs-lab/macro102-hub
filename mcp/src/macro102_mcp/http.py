"""The same server over HTTP (MCP streamable HTTP), for a hosted connector: claude.ai (web and phone), ChatGPT, or any
client that takes a URL. Stateless and read-only, no login.

    macro102-mcp-http                 # listens on $HOST:$PORT (default 0.0.0.0:7860), MCP endpoint /mcp
"""
from __future__ import annotations

import ipaddress
import os
import time
from collections import OrderedDict, deque

from mcp.server.transport_security import TransportSecuritySettings
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.middleware.cors import CORSMiddleware
from starlette.responses import HTMLResponse, JSONResponse, PlainTextResponse
from starlette.routing import Route

from . import __version__
from .server import PAGE, mcp

RATE = int(os.environ.get("MACRO102_RATE", "120"))           # requests per minute per client address
RATE_ALL = int(os.environ.get("MACRO102_RATE_ALL", "3000"))  # requests per minute in all
RATE_NET = int(os.environ.get("MACRO102_RATE_NET", "300"))    # requests per minute per network block
TRUSTED_HOPS = int(os.environ.get("MACRO102_TRUSTED_HOPS", "0"))  # proxies in front that append to X-Forwarded-For
MAX_CLIENTS = 10000                                          # clients remembered at most


def landing(request):
    url = str(request.base_url).rstrip("/") + "/mcp"
    return HTMLResponse(f"""<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>macro102 MCP server</title><body style="font:16px/1.5 system-ui;max-width:42rem;margin:3rem auto;padding:0 1rem">
<h1>macro102 MCP server</h1><p>The book <i>Intermediate Macroeconomics: An Interactive Data Science Approach</i> as a learning filter for AI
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
    hits: OrderedDict[str, deque] = OrderedDict()    # client -> request times in the last minute (bounded)
    nets: OrderedDict[str, deque] = OrderedDict()    # the same per /24 (IPv4) or /64 (IPv6) network
    total: deque = deque()                             # all requests in the last minute

    def client_of(request) -> str:
        # X-Forwarded-For is trusted only for the proxies the server is told it runs behind (MACRO102_TRUSTED_HOPS:
        # 0 by default, 1 on the Space): the address the outermost trusted proxy saw. Otherwise the TCP peer.
        peer = request.client.host if request.client else "?"
        if TRUSTED_HOPS <= 0:
            return peer
        hops = [h.strip() for h in request.headers.get("x-forwarded-for", "").split(",") if h.strip()]
        return hops[-TRUSTED_HOPS] if len(hops) >= TRUSTED_HOPS else peer

    def network_of(addr: str) -> str:
        try:
            ip = ipaddress.ip_address(addr)
        except ValueError:
            return addr
        return str(ipaddress.ip_network(f"{addr}/{24 if ip.version == 4 else 64}", strict=False))

    def over(table: OrderedDict, key: str, cap: int, now: float) -> bool:
        q = table.pop(key, None) or deque()
        while q and now - q[0] > 60:
            q.popleft()
        table[key] = q                                 # most recent last
        while len(table) > MAX_CLIENTS:                # forget the least recent
            table.popitem(last=False)
        return len(q) >= cap

    async def limit(request, call_next):
        if request.url.path.startswith("/mcp"):
            now = time.monotonic()
            while total and now - total[0] > 60:
                total.popleft()
            if len(total) >= RATE_ALL:
                return PlainTextResponse("The server is busy: try again in a minute.", status_code=429)
            who = client_of(request)
            net = network_of(who)
            if over(hits, who, RATE, now) or over(nets, net, RATE_NET, now):
                return PlainTextResponse("Too many requests: at most %d a minute." % RATE, status_code=429)
            hits[who].append(now)
            nets[net].append(now)
            total.append(now)
        return await call_next(request)

    app.add_middleware(BaseHTTPMiddleware, dispatch=limit)
    app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["GET", "POST", "DELETE", "OPTIONS"],
                       allow_headers=["*"], expose_headers=["Mcp-Session-Id"])
    return app


def main() -> None:
    import uvicorn
    os.environ.setdefault("MACRO102_TTL", "3600")
    uvicorn.run(build_app(), host=os.environ.get("HOST", "0.0.0.0"), port=int(os.environ.get("PORT", "7860")),
                proxy_headers=False)


if __name__ == "__main__":
    main()
