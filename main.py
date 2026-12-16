"""Write the one-line 2030 prediction to /output/entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief: wit through specificity, believable ordinary life, warm.
# Face-scan gates are the plausible 2030 slice; the laugh is Dad still
# patting every pocket for a boarding pass he never printed.
ENTRY = (
    "By 2030, airports will scan your face at every gate, and Dad will "
    "still pat every pocket for the boarding pass he never printed."
)


def main():
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
