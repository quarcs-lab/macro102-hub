"""The macro102 MCP server on Vercel (Python serverless, ASGI). Endpoint: /mcp; info page: /"""
import os

os.environ.setdefault("MACRO102_CACHE", "/tmp/macro102")   # the only writable folder of a function
os.environ.setdefault("MACRO102_TTL", "3600")
os.environ.setdefault("MACRO102_TRUSTED_HOPS", "1")       # Vercel's edge sets X-Forwarded-For to the client address

from macro102_mcp.http import build_app  # noqa: E402

app = build_app()
