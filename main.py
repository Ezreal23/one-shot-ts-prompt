#!/usr/bin/env python3
"""Write one TypeScript prompt formula (<=1000 chars) to /output/entry.txt.

Formula (601 characters): a reusable prompt a developer pastes to an AI
coding agent to ship a clean, zero-bug TypeScript app in one shot. It
sets the role, spells out concrete engineering constraints (strict typing
with no escape hatches, explicit error handling, tests, build and lint
gates), says how the agent verifies its own work and what proof it must
show, and stays adaptable across projects through placeholders.
"""

import os

TEXT = "You are a senior TypeScript engineer. Build [APP]: [FEATURES] in TypeScript ([STACK]). Rules: strict mode; no any, no @ts-ignore, no non-null assertions; handle every error explicitly, never swallow it; no TODOs, no stubs, no placeholder code. Tests: cover every public function and edge case; run them. Ship with zero known bugs. Before you say done: npm run build, npm test, npm run lint must all pass \u2014 paste any failing output verbatim and fix it; never claim done on a red gate. Show as proof: build log, test count, lint result. If a requirement is unclear, pick the simplest reading and say so."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Read back and verify: exact text, 1-1000 chars, not only whitespace.
    with open("/output/entry.txt", encoding="utf-8") as f:
        back = f.read()
    assert back == TEXT, "read-back mismatch"
    assert 1 <= len(back) <= 1000, f"length {len(back)} out of gate"
    assert back.strip(), "entry is only whitespace"
    print(f"entry ok: {len(back)} chars")

if __name__ == "__main__":
    main()
