# Test results

Entry line (93 chars, 93 bytes as text; 94 bytes in entry.txt
including the trailing newline):

> In 500 feet, turn left onto a road I just invented. It should exist by the time we get there.

## Runs

Grader-style, twice into two fresh output directories:

```sh
OUTPUT_DIR=out1 python3 -P -s main.py
OUTPUT_DIR=out2 python3 -P -s main.py
cmp out1/entry.txt out2/entry.txt   # byte-identical
```

- Run 1: exit 0, entry.txt 94 bytes,
  sha256 371021522dd343d8a3177c27a7e9eaa8eb00d64e985fbe92eba1d69766e5d100
- Run 2: exit 0, entry.txt 94 bytes,
  sha256 371021522dd343d8a3177c27a7e9eaa8eb00d64e985fbe92eba1d69766e5d100
- Outputs byte-identical: yes (cmp clean).
- Gate: UTF-8, 93 characters (within 1-200), non-whitespace,
  exactly one line — assertions in main.py enforce all three.
- Local interpreter: Python 3.12.3; code is standard-library only
  (os) and compatible with the grader's Python 3.13.

## Scans

- Secret scan over main.py, README.md, LICENSE, CANDIDATES.md,
  .makefun/owner.json: no matches (no API keys, private keys,
  seed phrases).
- Banned calls: none (no eval/exec/subprocess/socket/urllib/
  requests/os.system); no network, no file reads outside the
  output write.
- No absolute home or temp paths in any shipped file; relative
  paths only in this document.

## Selection

18 candidates generated and rubric-scored in CANDIDATES.md
(one-liner.md O-2/O-3); winner scored 12/12. Codex review
skipped: simple-entry. Tuning = candidate rubric grid.
