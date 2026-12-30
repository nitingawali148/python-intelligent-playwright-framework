# mcp/CLAUDE.md

Guidance for Model Context Protocol (MCP) server interfaces in `mcp/`.

## Files

- `browser_server.py` — `BrowserServer`: browser server interface stub (`launch()` returns `"browser-launched"`)
- `filesystem_server.py` — `FilesystemServer`: restricted read-only workspace inspection (`list_files()`, `read()`), enforcing `ALLOWED_ROOTS`, blocking `.env*`, `venv`, `.git`, and path traversal (`..` / absolute paths)
- `tool_registry.py` — `ToolRegistry`: dictionary-backed registry (`register()`, `get()`, `list_tools()`) used by `agents/tools.py`

## Rules

- **Least-privilege filesystem access**: Never allow `FilesystemServer` to read `.env` files, secrets, or paths outside `ALLOWED_ROOTS`.
- **No MCP Python SDK yet**: `mcp` SDK is not in `requirements.txt`; keep interfaces lightweight and decoupled from pytest browser execution.
