"""
agents/tools.py

Read-only LangChain tools backed by mcp.filesystem_server.FilesystemServer
and registered in mcp.tool_registry.ToolRegistry.
"""

from functools import lru_cache
from langchain_core.tools import tool
from mcp.filesystem_server import FilesystemServer
from mcp.tool_registry import ToolRegistry

_FILESYSTEM = FilesystemServer()
_REGISTRY = ToolRegistry()


@tool
def list_framework_files(directory: str = "pages") -> str:
    """List workspace files inside an allowed directory (pages, api, config, prompts, tests, utils, data, reports)."""
    try:
        files = _FILESYSTEM.list_files(directory)
    except (PermissionError, ValueError) as exc:
        return f"Access denied: {exc}"
    if not files:
        return f"No files found in '{directory}'."
    return "\n".join(files)


@tool
def read_framework_file(relative_path: str) -> str:
    """Read a workspace file under an allowed directory to inspect page objects, API clients, tests, or logs."""
    try:
        content = _FILESYSTEM.read(relative_path)
    except (PermissionError, ValueError) as exc:
        return f"Access denied: {exc}"
    if not content:
        return f"File not found or empty: '{relative_path}'."
    return content


@tool
def read_prompt_template(prompt_name: str) -> str:
    """Read a markdown prompt or template from the prompts/ directory."""
    clean_name = prompt_name.lstrip("/\\")
    path = clean_name if clean_name.startswith("prompts/") else f"prompts/{clean_name}"
    try:
        content = _FILESYSTEM.read(path)
    except (PermissionError, ValueError) as exc:
        return f"Access denied: {exc}"
    if not content:
        return f"Prompt template not found: '{prompt_name}'."
    return content


@lru_cache(maxsize=1)
def _register_default_tools() -> ToolRegistry:
    """Populate the shared ToolRegistry with safe read-only LangChain tools."""
    for lc_tool in (list_framework_files, read_framework_file, read_prompt_template):
        _REGISTRY.register(lc_tool.name, lc_tool)
    return _REGISTRY


def get_framework_tools(include_prompts: bool = False) -> list:
    """Return read-only LangChain tools for inspecting framework modules."""
    _register_default_tools()
    tools = [list_framework_files, read_framework_file]
    if include_prompts:
        tools.append(read_prompt_template)
    return tools


def get_tool_registry() -> ToolRegistry:
    """Return the shared ToolRegistry populated with agent tools."""
    return _register_default_tools()
