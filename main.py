#!/usr/bin/env python3
"""Writes one original funny line to /output/entry.txt. Stdlib only,
deterministic, no network access. The line is embedded below."""
import os

LINE = 'I told my code it was beautiful right before deleting it, because even functions deserve a compliment before the breakup.'

def main():
    assert 1 <= len(LINE) <= 180, "entry must be 1-180 chars"
    assert "\n" not in LINE.strip(), "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE.strip())

if __name__ == "__main__":
    main()
