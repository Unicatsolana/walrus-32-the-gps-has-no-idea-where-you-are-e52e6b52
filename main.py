"""One joke line spoken by a GPS unit to a completely lost driver.

Writes the line to entry.txt in the output directory
($OUTPUT_DIR, default /output). Deterministic, standard library only.
"""

import os

ENTRY = (
    "In 500 feet, turn left onto a road I just invented. "
    "It should exist by the time we get there."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be exactly one line"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
