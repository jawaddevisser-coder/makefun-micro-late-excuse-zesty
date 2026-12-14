# Check

- Gate: `entry.txt` is UTF-8, one line, 131 characters plus a trailing
  newline — inside the 1-160 character limit, not only whitespace.
- Output order: `$MAKEFUN_OUTPUT_DIR/entry.txt`, then
  `/output/entry.txt`, then `entry.txt` beside `main.py`; each attempt
  is wrapped in `try/except OSError` and `/output` is never removed.
- Standard library only (`os`); no network, no input files.
- Grader-style test: copy to a read-only `/tmp` directory, run twice
  as `nobody` with `cwd=/` and `MAKEFUN_OUTPUT_DIR=/tmp/out-test-zesty`,
  both runs exit 0 with byte-identical output.
- README carries the competition, rank, and reward badges.
- LICENSE is MIT with an SPDX identifier on the first line.
