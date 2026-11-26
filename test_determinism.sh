#!/bin/sh
# test_determinism.sh — Fortune in a Pot
# Runs main.py twice into two fresh output dirs and requires:
#   1. both runs succeed,
#   2. the two outputs are byte-identical,
#   3. the output matches the committed bot/entry.txt byte for byte,
#   4. the gate holds: 1-120 chars, one line, not only white space,
#      no trailing newline, mode 0644.
set -eu

cd "$(dirname "$0")"

TMP1=$(mktemp -d)
TMP2=$(mktemp -d)
trap 'rm -rf "$TMP1" "$TMP2"' EXIT

MAKEFUN_OUTPUT_DIR="$TMP1" python3 main.py
MAKEFUN_OUTPUT_DIR="$TMP2" python3 main.py

cmp "$TMP1/entry.txt" "$TMP2/entry.txt"
cmp "$TMP1/entry.txt" entry.txt

python3 - <<'PYEOF'
import os, stat, sys
data = open('entry.txt', 'rb').read()
text = data.decode('utf-8')
assert 1 <= len(text) <= 120, 'chars %d outside 1-120' % len(text)
assert '\n' not in text and '\r' not in text, 'entry is not one line'
assert text.strip(), 'entry is only white space'
assert not data.endswith(b'\n'), 'entry has a trailing newline'
mode = stat.S_IMODE(os.stat('entry.txt').st_mode)
assert mode == 0o644, 'entry.txt mode %o, want 0644' % mode
print('gate OK: %d chars, %d bytes, one line, no trailing newline, mode 0644'
      % (len(text), len(data)))
PYEOF

echo 'determinism OK: two runs byte-identical and matching entry.txt'
