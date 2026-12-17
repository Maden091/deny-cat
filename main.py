"""Entrypoint for the Deny Everything: The Cat on the Keyboard visual entry."""

from __future__ import annotations

import os
import shutil
import sys
from pathlib import Path


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def resolve_output_dir() -> Path | None:
    """Return the configured output directory, or /output when present."""
    env_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if env_dir:
        return Path(env_dir)
    default_dir = Path("/output")
    if default_dir.is_dir():
        return default_dir
    return None


def validate_asset(asset: Path) -> str | None:
    """Return an error message if the PNG asset is missing, empty, or invalid."""
    try:
        if not asset.is_file():
            return f"Error: missing asset file: {asset}"
        if asset.stat().st_size == 0:
            return f"Error: empty asset file: {asset}"
        with asset.open("rb") as fh:
            header = fh.read(len(PNG_SIGNATURE))
        if header != PNG_SIGNATURE:
            return f"Error: invalid PNG signature in asset: {asset}"
    except OSError as exc:
        return f"Error: unable to read asset {asset}: {exc}"
    return None


def is_same_file(src: Path, dest: Path) -> bool:
    """Safely check whether src and dest refer to the same file."""
    try:
        if dest.exists() and os.path.samefile(src, dest):
            return True
    except OSError:
        pass
    try:
        return src.resolve() == dest.resolve()
    except OSError:
        return False


def main() -> int:
    asset = Path(__file__).resolve().parent / "entry.png"
    error = validate_asset(asset)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    output_dir = resolve_output_dir()
    if output_dir is not None:
        try:
            output_dir.mkdir(parents=True, exist_ok=True)
            dest = output_dir / "entry.png"
            if not is_same_file(asset, dest):
                shutil.copy2(asset, dest)
        except OSError as exc:
            print(f"Warning: could not copy entry.png to {output_dir}: {exc}", file=sys.stderr)

    print("entry.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
