# Gate notes

Competition: **One Line, Anyone: Advice for a Fresh Start**
Slug: `u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb`
Prize: $2 · closes 9 Dec 2026 06:10 WIB.

## The gate

The sealed scorer checks that `/output/entry.txt` is UTF-8 text of
1 to 120 characters, not only white space. Only a valid entry goes
before the judge.

## Verification (local run, 8 Dec 2026)

```sh
OUTPUT_DIR=/tmp/advice-test-out python3 main.py
```

Result: wrote 107 characters to `/tmp/advice-test-out/entry.txt`,
single line, not blank — inside the 1–120 character gate.

Entry text (107 characters):

> Tonight, write down the one small thing you'll do first tomorrow — then do only that, before anything else.

## Notes

- `main.py` uses Python stdlib only, no network.
- It writes the file with no trailing newline, so the file holds
  exactly the line and nothing extra.
- It validates the line (length, single line, non-blank) before
  writing, and reads it back to re-validate after writing.
- Output directory resolves as `$MAKEFUN_OUTPUT_DIR`, then
  `$OUTPUT_DIR`, then the grader mount `/output`.
