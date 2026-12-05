#!/usr/bin/env python3
"""Write a one-call Solana price forecast to /output/entry.txt."""

import os

# Panggilan berikutnya disiapkan di sini.
CALL = (
    "SOL closes tomorrow at $61.25: Friday's $52 flush liquidated crowded "
    "longs, and weekend short-covering into thin books should reclaim the "
    "$57.61 breakdown level before sellers return. A close back below "
    "$54.70 invalidates the bounce."
)


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(CALL)
    except OSError:
        local_path = os.path.join(os.getcwd(), "entry.txt")
        with open(local_path, "w", encoding="utf-8") as handle:
            handle.write(CALL)


if __name__ == "__main__":
    main()
