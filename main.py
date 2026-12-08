"""Christmas Day Bitcoin Call entry.

Writes the chosen one-paragraph forecast (option 4) to /output/entry.txt.
Stdlib only, deterministic, no network.
"""

import os

ENTRY = (
    "Base case is a range, because both stories are half true: the quantum "
    "scare showed how fast holders run, and the $40,800-to-$48,000 rebound "
    "showed how fast they return. Neither ETF-era demand nor macro has "
    "turned decisively, and Christmas week volume will be too thin to break "
    "the $45,000-$50,000 box with conviction. Christmas call: $48,500, "
    "range $43,000-$54,000, confidence 60% on the range, low on direction."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
