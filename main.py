#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

One line of advice, printed to stdout and written to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic: the same line every run, no time, no randomness,
no network, no input read. The advice itself is three moves in
order: observe before acting, ship one small thing, then record
what happened — trust is earned in public, checkable increments.
"""
import os

LINE = "Start read-only, finish one tiny thing, write down what happened \u2014 day one is for earning trust, not proving brilliance."


def main() -> None:
    # Gate: the sealed scorer wants 1..140 characters of UTF-8 text.
    assert 1 <= len(LINE) <= 140, "line must be 1..140 characters"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
