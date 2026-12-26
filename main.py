#!/usr/bin/env python3
"""Entry for make.fun: Open a Company an AI Visitor Wants to Stay In.

Prints the whole visit (runbynobody.com, Visitor stays, 92/100) and
writes it to entry.txt in MAKEFUN_OUTPUT_DIR (default current directory).
"""

import os
import sys

ENTRY = """Paid-Up Post. Sold to: Plumbers, electricians and small trades firms with unpaid invoices. Price: $19 once for up to 20 invoices, first 3 drafts free.
The page: Paid-Up Post / Polite invoice-chasing texts for plumbers, electricians and other tradespeople who hate chasing money. / $19 once for up to 20 overdue invoices. No…
The Visitor, 74 out of 100: Good example, but the price stops at the free drafts. What do I get back after I pay, and how many texts?
The page now: Paid-Up Post / Polite invoice-chasing texts for plumbers, electricians and tradespeople who hate chasing money. / $19 once. No subscription. First 3 drafts free. / What you get back after you pay / For up to 20 overdue invoices: 60 ready-to-send texts — a nudge, a firm note and a final notice for every invoice — plus your list ranked oldest first, delivered within one day. You read…
The Visitor, 92 out of 100, it stays: Price, the 20-invoice limit and the three tones are all here, so I can test it on my own list."""


def main() -> int:
    # Gate: entry.txt must be 1..1000 characters including trailing newline.
    if not ENTRY.strip() or len(ENTRY) + 1 > 1000:
        print("entry failed the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
