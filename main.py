#!/usr/bin/env python3
"""Next week's horoscope for a crypto wallet.

Stdlib only, deterministic, no network. Writes one line to /output/entry.txt.
"""

import os

LINE = "Next week, gas fees eat your gains, your 3am chart-check finds only regret, and your dust stays dust."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
