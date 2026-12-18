#!/usr/bin/env python3
"""Entrypoint for 'Deny Everything: The Cat on the Keyboard' (v3)."""

from __future__ import annotations

import hashlib
import os
import stat
import struct
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_PNG_BYTES = 1024 * 1024  # 1 MiB
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def validate_png(data: bytes) -> None:
    """Validate PNG signature, size limit, IHDR (1024x1024), and IEND chunk."""
    if len(data) > MAX_PNG_BYTES:
        raise ValueError(f"PNG exceeds 1 MiB limit: {len(data)} bytes")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("Invalid PNG signature")

    offset = len(PNG_SIGNATURE)
    ihdr_seen = False
    iend_seen = False

    while offset + 8 <= len(data):
        length, chunk_type = struct.unpack(">I4s", data[offset : offset + 8])
        chunk_data_start = offset + 8
        chunk_data_end = chunk_data_start + length
        crc_end = chunk_data_end + 4

        if crc_end > len(data):
            raise ValueError(f"Truncated PNG chunk: {chunk_type!r}")

        if chunk_type == b"IHDR":
            if length != 13:
                raise ValueError(f"Invalid IHDR length: {length}")
            width, height = struct.unpack(">II", data[chunk_data_start : chunk_data_start + 8])
            if width != EXPECTED_WIDTH or height != EXPECTED_HEIGHT:
                raise ValueError(f"Unexpected dimensions: {width}x{height}")
            ihdr_seen = True
        elif chunk_type == b"IEND":
            iend_seen = True
            if crc_end != len(data):
                raise ValueError("Trailing bytes after IEND chunk")
            break

        offset = crc_end

    if not ihdr_seen:
        raise ValueError("Missing IHDR chunk")
    if not iend_seen:
        raise ValueError("Missing IEND chunk")


def main() -> int:
    src_path = Path(__file__).resolve().parent / "entry.png"
    if not src_path.is_file():
        raise FileNotFoundError(f"Source image not found: {src_path}")

    data = src_path.read_bytes()
    validate_png(data)
    src_sha256 = hashlib.sha256(data).hexdigest()

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / "entry.png"

    # Write directly and explicitly set 0o644 so other users (grader) can read it.
    out_path.write_bytes(data)
    os.chmod(out_path, 0o644)

    out_data = out_path.read_bytes()
    out_sha256 = hashlib.sha256(out_data).hexdigest()
    if out_sha256 != src_sha256:
        raise RuntimeError(f"SHA-256 mismatch: {out_sha256} != {src_sha256}")

    mode = stat.S_IMODE(out_path.stat().st_mode)
    if mode != 0o644:
        raise PermissionError(f"Output file mode must be 0o644, got {oct(mode)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
