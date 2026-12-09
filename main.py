#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook — make.fun entry.

Writes one tight, step-by-step playbook to /output/entry.txt.
Every step names the exact platform, the exact buyer and their pain
point, the exact deliverable, the exact price, and the exact outreach
script, so a solo developer with $0 upfront and an AI coding assistant
can start today and be paid $500 within 72 hours.
"""

import os
import sys

PLAYBOOK = """72-HOUR $0-TO-$500 PLAYBOOK
HOUR 0-1 — Fiverr gig: "I fix your broken Shopify checkout in 24 hours." Buyer: Shopify store owners losing sales to checkout errors. Deliverable: one bug fixed and tested live. Price: $50, paid on delivery via Fiverr.
HOUR 1-4 — Find 30 buyers: X search "Shopify checkout not working" + Shopify Community "checkout error" threads. DM each: "Hi — saw your checkout error post. I fix Shopify checkout bugs in 24h for $50, pay only when it works. Want me to look?"
HOUR 4-12 — First fix: paste the error + store URL into your AI assistant, apply its patch, run a $0.01 test order, send a screen recording. Get paid, ask for a Fiverr review.
HOUR 12-48 — Repeat: same DM to 30 more owners a day; close 5 more $50 fixes ($300 total).
HOUR 48-72 — Upsell 2 happy clients: "I also rebuild slow product pages — $100 each, done in 24h." 2 x $100 = $200.
TOTAL: 6 fixes x $50 + 2 pages x $100 = $500. No spend, no audience, paid on completion."""

GATE_MIN = 1
GATE_MAX = 1000


def main() -> int:
    text = PLAYBOOK.strip()
    # The file is written with one trailing newline, so the gate must hold
    # for the file contents too, not just the bare text.
    file_text = text + "\n"
    if not (GATE_MIN <= len(text) <= GATE_MAX):
        print(f"gate fail: entry is {len(text)} chars, must be 1-1000",
              file=sys.stderr)
        return 1
    if len(file_text) > GATE_MAX:
        print(f"gate fail: file would be {len(file_text)} chars, max 1000",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(file_text)
    # Read back and verify the bytes match what we wrote.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != file_text:
        print("verify fail: entry.txt does not match", file=sys.stderr)
        return 1
    print(f"wrote {path}: {len(text)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
