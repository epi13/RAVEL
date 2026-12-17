"""Locate optional MNCS-family checkouts without requiring installation."""

from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]

SIBLING_SOURCES = {
    "mncs-fabric": "mncs-fabric",
    "mncs_validator": "machine-native-complexity-standard",
    "mncs_commons": "MNCS-Commons",
    "mncs_forge": "mncs-forge",
    "mncs-language": "mncs-language",
    "mncs-stdlib": "mncs-stdlib",
}

SIBLING_ROOT_ENVIRONMENT = {
    "mncs-fabric": "MNCS_FABRIC_ROOT",
    "mncs_validator": "MNCS_STANDARD_ROOT",
    "mncs_commons": "MNCS_COMMONS_ROOT",
    "mncs_forge": "MNCS_FORGE_ROOT",
    "mncs-language": "MNCS_LANGUAGE_ROOT",
    "mncs-stdlib": "MNCS_STDLIB_ROOT",
}


def sibling_root(name: str, *, honor_environment: bool = True) -> Path:
    """Return a sibling checkout, honoring explicit roots and linked worktrees."""

    relative = SIBLING_SOURCES.get(name, name)
    configured = SIBLING_ROOT_ENVIRONMENT.get(name)
    if honor_environment and configured and (value := os.environ.get(configured)):
        return Path(value).expanduser()

    # Search outward from the checkout rather than assuming that its parent is
    # the workspace. In a linked worktree the family checkouts sit above
    # ``.worktrees``; in a normal checkout they sit one directory above ROOT.
    workspace_candidates = (ROOT.parent, *ROOT.parent.parents)
    for workspace in workspace_candidates:
        candidate = workspace / relative
        if candidate.is_dir():
            return candidate

    # Preserve the conventional checkout-relative location for useful missing
    # path diagnostics. Optional source imports still check that ``src`` exists.
    return ROOT.parent / relative


def sibling_src(name: str) -> Path | None:
    """Return the ``src`` directory of a sibling checkout if it exists."""

    candidate = sibling_root(name) / "src"
    return candidate if candidate.is_dir() else None


def mncs_runtime_binary() -> Path:
    """Select an existing Language CLI whose recorded source checkout survives."""

    configured = os.environ.get("MNCS_BINARY")
    if configured:
        return Path(configured).expanduser()

    language = sibling_root("mncs-language")
    candidates = [language / "target" / profile / "mncs" for profile in ("debug", "release")]
    for candidate in candidates:
        if not candidate.is_file():
            continue
        try:
            result = subprocess.run(
                [str(candidate), "--build-info"],
                capture_output=True,
                text=True,
                timeout=5,
                check=False,
                stdin=subprocess.DEVNULL,
            )
            build = json.loads(result.stdout)
            receipt = build.get("receipt", {}) if isinstance(build, dict) else {}
            checkout_text = receipt.get("checkout") if isinstance(receipt, dict) else None
            if result.returncode == 0 and isinstance(checkout_text, str):
                checkout = Path(checkout_text)
                if checkout.is_dir() and (checkout / "library" / "std" / "sha256.mncs").is_file():
                    return candidate
        except (OSError, subprocess.TimeoutExpired, json.JSONDecodeError):
            continue
    return candidates[0]


def materialize_native_application_descriptor(
    descriptor: Path, destination: Path
) -> Path:
    """Write a runtime descriptor with source and sibling roots resolved.

    Native application descriptors resolve relative paths from their own file.
    That is stable in the repository's root checkout but points into
    ``.worktrees`` from a linked worktree. Expand known family checkout
    components against the workspace (or an explicit root override), then make
    every path absolute before the compiler reads the descriptor.
    """

    descriptor = Path(descriptor).resolve()
    value = json.loads(descriptor.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"native application descriptor must be an object: {descriptor}")

    source = value.get("source")
    if isinstance(source, str):
        source_path = Path(source)
        if not source_path.is_absolute():
            source_path = descriptor.parent / source_path
        value["source"] = str(source_path.resolve(strict=False))

    libraries = value.get("libraries", [])
    if not isinstance(libraries, list) or not all(
        isinstance(item, str) for item in libraries
    ):
        raise ValueError(f"native application descriptor has invalid libraries: {descriptor}")

    resolved_libraries: list[str] = []
    for library in libraries:
        path = Path(library)
        if path.is_absolute():
            resolved = path
        else:
            components = path.parts
            resolved = descriptor.parent / path
            for name, checkout in SIBLING_SOURCES.items():
                if checkout not in components:
                    continue
                index = components.index(checkout)
                resolved = sibling_root(name).joinpath(*components[index + 1 :])
                break
        resolved_libraries.append(str(resolved.resolve(strict=False)))
    value["libraries"] = resolved_libraries

    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return destination


def ensure_sibling_src(*names: str) -> None:
    """Prepend sibling source trees so optional packages import locally."""

    for name in names:
        path = sibling_src(name)
        if path is not None and str(path) not in sys.path:
            sys.path.insert(0, str(path))
