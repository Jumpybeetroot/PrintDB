"""Repository and overlay path resolution for PrintDB."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class PrintDBPaths:
    root: Path
    data_dir: Path
    local_dir: Path
    inbox_dir: Path
    build_dir: Path
    schemas_dir: Path

    @property
    def sqlite_path(self) -> Path:
        return self.build_dir / "printdb.sqlite"

    @property
    def catalog_path(self) -> Path:
        return self.build_dir / "catalog.json"

    @property
    def index_md_path(self) -> Path:
        return self.build_dir / "index.md"

    @property
    def manifest_path(self) -> Path:
        return self.build_dir / "manifest.json"


def discover_root(start: Path | str | None = None) -> Path:
    """Locate the PrintDB repository root.

    Resolution order:
    1. Explicit `start` argument.
    2. `PRINTDB_ROOT` environment variable.
    3. Walk upward from current working directory looking for `data/` or `pyproject.toml` + `AGENTS.md`.
    4. Editable install source tree (two levels above `src/printdb/paths.py`).
    """
    if start is not None:
        return Path(start).expanduser().resolve()

    env_root = os.environ.get("PRINTDB_ROOT")
    if env_root:
        return Path(env_root).expanduser().resolve()

    cwd = Path.cwd().resolve()
    for candidate in (cwd, *cwd.parents):
        if (candidate / "data").is_dir() and (candidate / "AGENTS.md").is_file():
            return candidate
        if (candidate / "pyproject.toml").is_file() and (candidate / "src" / "printdb").is_dir():
            return candidate

    pkg_root = Path(__file__).resolve().parents[2]
    if (pkg_root / "src" / "printdb").is_dir():
        return pkg_root

    return cwd


def resolve_paths(root: Path | str | None = None) -> PrintDBPaths:
    """Resolve all canonical PrintDB directories with optional env overrides."""
    repo_root = discover_root(root)
    local_override = os.environ.get("PRINTDB_LOCAL_DIR")
    build_override = os.environ.get("PRINTDB_BUILD_DIR")

    local_dir = Path(local_override).expanduser().resolve() if local_override else repo_root / "local"
    build_dir = Path(build_override).expanduser().resolve() if build_override else repo_root / "build"

    return PrintDBPaths(
        root=repo_root,
        data_dir=repo_root / "data",
        local_dir=local_dir,
        inbox_dir=local_dir / "inbox",
        build_dir=build_dir,
        schemas_dir=repo_root / "schemas",
    )
