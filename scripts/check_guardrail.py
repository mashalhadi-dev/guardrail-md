#!/usr/bin/env python3
"""Score a GUARDRAIL.md / AGENTS.md style boundary file out of 100.

Usage: python3 scripts/check_guardrail.py path/to/GUARDRAIL.md
Exit code 0 when the score is 70+, 1 below that, 2 on usage errors.
Zero dependencies. Keyword checks only: a high score means the sections
exist, not that the rules inside them are wise.
"""
import re, sys

CHECKS = [
    ("owner", 15, [r"\bowner\b", r"accountable"]),
    ("allowed", 10, [r"allowed without asking", r"\ballowed\b"]),
    ("ask_first", 20, [r"ask first", r"approval", r"before (sending|pushing|deleting)"]),
    ("never", 20, [r"^#+\s*never", r"\bnever\b", r"do not", r"must not"]),
    ("secrets", 15, [r"secret", r"credential", r"\.env"]),
    ("evidence", 10, [r"evidence", r"verify|verified", r"\blog\b"]),
    ("kill_switch", 5, [r"kill switch", r"\bstop\b", r"halt"]),
    ("revocation", 5, [r"revok", r"offboard", r"remove access"]),
]

def score(text):
    low = text.lower()
    results = []
    for name, weight, patterns in CHECKS:
        hit = any(re.search(p, low, re.M) for p in patterns)
        results.append((name, weight if hit else 0, weight))
    return sum(got for _, got, _ in results), results

def main(argv):
    if len(argv) != 2:
        print(__doc__.strip()); return 2
    try:
        text = open(argv[1], encoding="utf-8").read()
    except OSError as exc:
        print(f"cannot read {argv[1]}: {exc}"); return 2
    total, results = score(text)
    for name, got, weight in results:
        mark = "ok  " if got else "MISS"
        print(f"{mark} {name:<12} {got:>3}/{weight}")
    print(f"score: {total}/100")
    if total < 70:
        missing = ", ".join(n for n, g, _ in results if not g)
        print(f"missing boundaries: {missing}")
    return 0 if total >= 70 else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv))
