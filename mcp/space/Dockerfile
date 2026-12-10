# The macro102 MCP server over HTTP, for a Hugging Face Space (Docker SDK). The package comes from the book hub.
FROM python:3.12-slim
RUN useradd -m -u 1000 user
USER user
ENV HOME=/home/user PATH=/home/user/.local/bin:$PATH PYTHONUNBUFFERED=1 \
    MACRO102_CACHE=/home/user/cache MACRO102_TTL=3600 MACRO102_TRUSTED_HOPS=1 PORT=7860
ARG WHEEL=https://quarcs-lab.github.io/macro102-hub/mcp/macro102_mcp-1.2.0-py3-none-any.whl
RUN pip install --no-cache-dir --user "macro102-mcp[http] @ ${WHEEL}"
EXPOSE 7860
CMD ["macro102-mcp-http"]
