#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call to /output/entry.txt.
Deterministic: identical bytes on every run. No network, no clock.
"""

import hashlib
import os
from pathlib import Path

CALL = (
    "Tomorrow BTC breaks $50,000 and runs toward $52,000 as the Fed delivers "
    "its fully priced 25bp hike on December 9 at 2 p.m. ET with a dovish dot "
    "plot, forcing shorts to cover the bounce off the $40,900 washout. "
    "The call is dead on a daily close below $45,000."
)


EXPECTED_BYTES = 258
EXPECTED_SHA256 = "9e08e26195cf2e606e66c5f07b6fc30109578320c33bfed8db244739aa406b56"


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = CALL.encode("utf-8")
    if len(data) != EXPECTED_BYTES or hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise SystemExit("entry text changed: byte count or hash no longer matches the pinned call")
    (out_dir / "entry.txt").write_bytes(data)
    print(f"bytes={len(data)} sha256={hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
