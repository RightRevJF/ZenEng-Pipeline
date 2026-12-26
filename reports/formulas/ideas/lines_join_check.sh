#!/bin/sh
# Counts for JOIN_lines_and_lengths.md: research vectors' three made-up songs (their own data, copied as notes with
# lengths and silences; made-up tunes, no song opened), read by read_lines.py with their line ends given.
cd "$(dirname "$0")"
S1="6 7 5:2 | 5 6 4:2 | 4 5 3:2 | 4 3 ~2 | 7 8 6:2 | 5 6 4:2 | 4 5 3:2 | 3 2 ~2"
S2="3:.5 4:.5 5:.5 4 2:2 | 4:.5 5:.5 6:.5 5 3:2 | 5 6 7 | 8:.5 7:.5 5 4:.5 3:.5 1:2 ~1 | 3:.5 5:.5 4:.5 4 2:2 | 3 2 1:2 ~1"
S4="3 4 5 4 5 6 5:2 | 7 6 5 6 5 4 3:2 | 3 4 5 4 5 6 5:2 ~2 | 3 4 5 4 5 6 1:2 | 7 6 5 6 5 4 3:2 | 3 4 5 4 5 6 5:2 ~2"
for n in 1 2 4; do eval T=\$S$n
  for sw in "" "--moves" "--moves --part --family"; do echo "== research vectors' song $n  [$sw]"; python3 read_lines.py "$T" --range 8 $sw; done
done
