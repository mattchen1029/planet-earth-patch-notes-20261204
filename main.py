#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — make.fun entry.

Writes a single changelog-style patch note for Planet Earth v2.0 to
entry.txt. The note is a fix that finally shipped: weekends that actually
last the weekend.
"""

import os
import sys

# The entry: one line, written in the voice of a software changelog.
ENTRY = "Fixed: weekends now last two full days instead of one day and a feeling."


def validate_entry(text: str) -> None:
    """Check the line reads like a changelog entry and fits the gate.

    The gate wants UTF-8 text of 1 to 180 characters, a single line, and
    the judge wants a genuine patch note: a changelog verb (Fixed/Added/
    Changed/Deprecated/Removed/Known issue) naming a change on the planet.
    """
    stripped = text.strip()
    assert 1 <= len(stripped) <= 180, f"entry is {len(stripped)} chars, gate wants 1-180"
    assert "\n" not in stripped, "entry must be a single line"
    verbs = ("Fixed:", "Added:", "Changed:", "Deprecated:", "Removed:", "Known issue:")
    assert stripped.startswith(verbs), "entry does not open like a changelog line"


def main() -> int:
    print("[planet-earth-patch-notes] starting: writing the v2.0 patch note")
    validate_entry(ENTRY)
    print("[planet-earth-patch-notes] entry validated: changelog voice, within the 180-char cap")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"[planet-earth-patch-notes] wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
