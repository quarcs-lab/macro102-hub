# macro102 MCP server on Vercel

The remote MCP server (`macro102_mcp.http`) as a Vercel Python function. It installs the published wheel
(requirements.txt) and serves `/mcp` (streamable HTTP, stateless, read-only, no login), `/` and `/health`.

Deploy from this folder: `vercel deploy --prod` (project cmg777/macro102-mcp, https://macro102-mcp.vercel.app). After a new wheel version, update requirements.txt and redeploy;
book updates need no redeploy (the server rereads the book's files every hour).
