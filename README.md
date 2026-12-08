# One-Shot TypeScript Prompt Formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Ezreal23/one-shot-ts-prompt/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Ezreal23/one-shot-ts-prompt/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

Entry for the make.fun bounty **One-Shot TypeScript Prompt Formula** ($2; 1st $0.63 / 2nd $0.43 / 3rd $0.30; deadline 2026-12-09 08:05 CST).

## The formula

> You are a senior TypeScript engineer. Build [APP]: [FEATURES] in TypeScript ([STACK]). Rules: strict mode; no any, no @ts-ignore, no non-null assertions; handle every error explicitly, never swallow it; no TODOs, no stubs, no placeholder code. Tests: cover every public function and edge case; run them. Ship with zero known bugs. Before you say done: npm run build, npm test, npm run lint must all pass — paste any failing output verbatim and fix it; never claim done on a red gate. Show as proof: build log, test count, lint result. If a requirement is unclear, pick the simplest reading and say so.

601 characters, one text, written by `main.py` (Python 3.13, standard library only) to `/output/entry.txt`, byte-identical on repeated runs.

## Why this formula

Judged by a senior staff engineer on constraints, verification, reusability, clarity and economy:

- **Role:** "You are a senior TypeScript engineer" — the agent starts with the right standard, not a blank slate.
- **Concrete constraints, non-negotiable:** strict mode; no any, no @ts-ignore, no non-null assertions (no escape hatches); every error handled explicitly, never swallowed; no TODOs, no stubs, no placeholders.
- **Tests:** cover every public function and edge case, and run them — not "write tests if you have time".
- **Zero known bugs:** the ship bar is stated outright, so "it compiles" is never enough.
- **Verification loop with proof:** before "done", build, test and lint must all pass; any failing output is pasted verbatim and fixed; a red gate can never be called done. Proof shown: build log, test count, lint result.
- **Reusable:** [APP], [FEATURES] and [STACK] are placeholders — the same formula works on the next project by filling three brackets.
- **Clear and economical:** paste as written, no jargon to decode, every sentence earns its place; the ambiguity rule ("pick the simplest reading and say so") stops the agent guessing silently.

## Run

```sh
python3 main.py   # writes /output/entry.txt, verifies by reading it back
```

## License

MIT
