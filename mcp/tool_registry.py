"""
mcp/tool_registry.py

Registry for MCP and LangChain tools exposed across the framework.
"""

from typing import Any


class ToolRegistry:
    """In-memory registry mapping tool names to callables or tool objects."""

    def __init__(self):
        """Initialise an empty tool registry."""
        self._tools: dict[str, Any] = {}

    def register(self, name: str, tool: Any) -> None:
        """Register a tool under a given identifier."""
        if not name or not isinstance(name, str):
            raise ValueError("Tool name must be a non-empty string.")
        self._tools[name] = tool

    def get(self, name: str) -> Any:
        """Retrieve a registered tool by name, or None if not found."""
        return self._tools.get(name)

    def list_tools(self) -> list[str]:
        """Return sorted list of registered tool names."""
        return sorted(self._tools.keys())
