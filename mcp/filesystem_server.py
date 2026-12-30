"""
mcp/filesystem_server.py

Restricted read-only filesystem interface for MCP and AI agent tools.

Purpose:
- Provide safe, least-privilege workspace file listing and reading.
- Block access to secrets (.env), virtual environments, and paths
  outside the project root.
"""

from pathlib import Path
from typing import Iterable


class FilesystemServer:
    """
    Restricted read-only MCP server interface for workspace inspection.
    """

    ALLOWED_ROOTS = ("pages", "api", "config", "prompts", "tests", "utils", "data", "reports")
    BLOCKED_FILENAMES = {".env", ".env.local"}
    BLOCKED_DIRS = {".git", "venv", ".venv", "__pycache__", ".pytest_cache", "node_modules"}

    def __init__(self, workspace_root: Path | str | None = None):
        """Initialise the FilesystemServer anchored to the repository root."""
        default_root = Path(__file__).resolve().parent.parent
        self.workspace_root = Path(workspace_root or default_root).resolve()

    def _resolve_safe_path(self, relative_path: str) -> Path:
        """Resolve a workspace-relative path and enforce access restrictions."""
        if not relative_path or not isinstance(relative_path, str):
            raise ValueError("Path must be a non-empty relative string.")

        candidate = Path(relative_path)
        if candidate.is_absolute():
            raise PermissionError("Absolute paths are not permitted.")

        resolved = (self.workspace_root / candidate).resolve()
        try:
            rel_parts = resolved.relative_to(self.workspace_root).parts
        except ValueError as exc:
            raise PermissionError("Path traversal outside workspace is forbidden.") from exc

        if not rel_parts:
            raise PermissionError("Reading the workspace root directly is not permitted.")

        top_dir = rel_parts[0]
        if any(part in self.BLOCKED_DIRS for part in rel_parts):
            raise PermissionError(f"Access to directory '{top_dir}' is restricted.")

        if resolved.name in self.BLOCKED_FILENAMES or resolved.name.startswith(".env"):
            raise PermissionError("Access to environment secret files is forbidden.")

        if top_dir not in self.ALLOWED_ROOTS:
            raise PermissionError(
                f"Access limited to {self.ALLOWED_ROOTS}; got '{top_dir}'."
            )
        return resolved

    def list_files(self, directory: str = "pages") -> list[str]:
        """List readable workspace files under an allowed directory."""
        target = self._resolve_safe_path(directory)
        if not target.exists() or not target.is_dir():
            return []

        files: Iterable[Path] = sorted(
            p for p in target.rglob("*")
            if p.is_file()
            and not any(part in self.BLOCKED_DIRS for part in p.parts)
            and not p.name.startswith(".env")
        )
        return [str(p.relative_to(self.workspace_root)).replace("\\", "/") for p in files]

    def read(self, path: str, max_chars: int = 12000) -> str:
        """
        Safely read a restricted workspace file.

        Args:
            path: Workspace-relative file path under an allowed directory.
            max_chars: Maximum characters returned to avoid prompt overflow.

        Returns:
            str: File content (truncated if exceeding max_chars), or empty
                 string if the file does not exist.
        """
        target = self._resolve_safe_path(path)
        if not target.exists() or not target.is_file():
            return ""
        content = target.read_text(encoding="utf-8", errors="replace")
        if len(content) > max_chars:
            return content[:max_chars] + "\n... [truncated]"
        return content
