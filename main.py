#!/usr/bin/env python3
"""Entrypoint for 'Deny Everything: The Cat on the Keyboard'.

Validates the bundled 1024x1024 PNG artwork (`entry.png`) and writes a
byte-identical copy into `$MAKEFUN_OUTPUT_DIR` (or the current working
directory when unset).
"""

from __future__ import annotations

import hashlib
import os
import struct
import sys
import tempfile
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
PNG_IEND_CHUNK = b"\x00\x00\x00\x00IEND\xaeB`\x82"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_FILE_BYTES = 1024 * 1024  # 1 MiB
ENTRY_FILENAME = "entry.png"


def validate_png_bytes(data: bytes) -> tuple[int, int]:
    """Validate PNG signature, IHDR dimensions, IEND trailer, and size limit."""
    if not data:
        raise ValueError("entry.png is empty")
    if len(data) > MAX_FILE_BYTES:
        raise ValueError(
            f"entry.png exceeds 1 MiB limit ({len(data)} > {MAX_FILE_BYTES} bytes)"
        )
    if len(data) < 45 or data[:8] != PNG_SIGNATURE:
        raise ValueError("entry.png does not have a valid PNG signature")
    chunk_len, chunk_type = struct.unpack(">I4s", data[8:16])
    if chunk_type != b"IHDR" or chunk_len != 13:
        raise ValueError("entry.png is missing a valid IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"Unexpected PNG dimensions: {width}x{height} "
            f"(expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT})"
        )
    if data[-12:] != PNG_IEND_CHUNK:
        raise ValueError("entry.png is truncated or missing a valid IEND chunk")
    return width, height


def resolve_output_dir() -> Path:
    """Return `$MAKEFUN_OUTPUT_DIR` if set and non-empty, otherwise cwd."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(env_dir) if env_dir else Path.cwd()
    if output_dir.exists() and not output_dir.is_dir():
        raise NotADirectoryError(
            f"Output path exists and is not a directory: {output_dir}"
        )
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir


def write_atomic_copy(destination_path: Path, raw_bytes: bytes) -> None:
    """Write `raw_bytes` atomically into `destination_path`'s parent directory."""
    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=destination_path.parent,
            prefix=".entry.",
            suffix=".tmp",
            delete=False,
        ) as tmp_file:
            tmp_path = Path(tmp_file.name)
            tmp_file.write(raw_bytes)
            tmp_file.flush()
        os.replace(tmp_path, destination_path)
    except Exception:
        if tmp_path is not None and tmp_path.exists():
            tmp_path.unlink(missing_ok=True)
        raise


def main() -> int:
    source_path = Path(__file__).resolve().parent / ENTRY_FILENAME
    if not source_path.is_file():
        raise FileNotFoundError(f"Bundled artwork not found: {source_path}")

    raw_bytes = source_path.read_bytes()
    width, height = validate_png_bytes(raw_bytes)
    expected_sha256 = hashlib.sha256(raw_bytes).hexdigest()

    output_dir = resolve_output_dir()
    destination_path = output_dir.resolve() / ENTRY_FILENAME

    if destination_path != source_path:
        write_atomic_copy(destination_path, raw_bytes)

    written_bytes = destination_path.read_bytes()
    actual_sha256 = hashlib.sha256(written_bytes).hexdigest()
    if actual_sha256 != expected_sha256:
        raise IOError(
            f"Output verification failed: expected sha256 {expected_sha256}, "
            f"got {actual_sha256}"
        )

    print(
        f"Verified {destination_path} "
        f"({width}x{height}, {len(written_bytes)} bytes, sha256={actual_sha256})"
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(1)
