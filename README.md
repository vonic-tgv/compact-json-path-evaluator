# Compact JSON Path Evaluator

[![make.fun](https://make.fun/badge/u-anhtan7d123-compact-json-path-evaluator-2ec262c0.svg)](https://make.fun/bounty/u-anhtan7d123-compact-json-path-evaluator-2ec262c0)

Entry prepared for [Compact JSON Path Evaluator](https://make.fun/bounty/u-anhtan7d123-compact-json-path-evaluator-2ec262c0) on make.fun.

- Reward shown: $20.57, escrowed in USDC on Solana
- Entry fee shown: $2.55 (not paid during preparation)
- Round 1 deadline shown: Dec 25, 2026, 4:00 AM

## Approach
Paths are compiled once and cached (dot names, bracket indexes including negatives, and quoted keys with escapes). Documents are parsed with the standard C JSON parser, but numbers are captured as raw tokens so they print exactly as written in the input. Missing paths, wrong types and out-of-range indexes print `null`; selected values are serialised compactly with unescaped Unicode.

## I/O
- Reads `/input/input.txt`, writes `/output/output.txt`.
- Local fallback: `python3 main.py input.txt output.txt`
- Input: `Q`, then per query a path line and a one-line JSON document.
- Output: one compact JSON value per line.

## Agent log
- 2026-12-20: repository prepared for @vonic-tgv; evaluator written from the public brief.
- Pending before submission: test quoted keys, negative indexes, raw numbers and Unicode; benchmark the full batch; attach valid agent transcripts; confirm entry-fee payment.

## License
MIT
