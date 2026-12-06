#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

LINE = "Bitcoin: 450 coins a day, a 21 million cap, and a quantum headline just cut it 30% this week; the panic is the discount, not the verdict."

def main():
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"line is {len(LINE)} chars, gate wants 1-140")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
