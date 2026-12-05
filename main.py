#!/usr/bin/env python3
"""Writes one petty line to /output/entry.txt for make.fun's
'The Pettiest Line a Program Ever Delivered' bounty."""

import os

LINE = "Autocorrect changed 'definitely' to 'defiantly' in my apology email to my boss. His reply: 'Noted.'"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
