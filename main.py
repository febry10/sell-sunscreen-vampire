"""Sell Sunscreen to a Vampire — entry program (program/v1, Python 3.13).

Writes a single selling line to <OUTPUT_DIR>/entry.txt.
The line was chosen by a mock-judge pass over three fresh candidates
(see README.md): it sells SPF 5000 to a vampire by reframing daylight
not as a threat but as the half of eternity the vampire is missing —
sunrise as a brunch reservation.
"""

import os

ENTRY = (
    "SPF 5000: immortality is wasted if you can only enjoy it after dark. "
    "One bottle, and sunrise becomes your brunch reservation."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Gate self-check (competition gate: UTF-8, 1-199 chars, not blank):
    # fail loudly instead of silently submitting an invalid entry.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if not 1 <= len(written) <= 199 or not written.strip():
        raise SystemExit(f"gate failed: entry is {len(written)} chars")
    print(f"Wrote {path} ({len(written)} characters)")


if __name__ == "__main__":
    main()
