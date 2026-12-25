#!/bin/sh
# Research vectors, 25 Dec: formulas' instrument (read_a_tune.py), copied READ-ONLY from origin/formulas to /tmp, run on
# my made-up songs' pitches (it reads equal notes; lengths and rests are not given to it). A join, not a judgement.
D=/tmp/rv_fm_instrument; rm -rf $D; mkdir -p $D; R=$(cd "$(dirname "$0")" && git rev-parse --show-toplevel)
for f in $(git -C $R ls-tree -r --name-only origin/formulas reports/formulas/ideas/ | grep '\.py$'); do git -C $R show origin/formulas:$f > $D/$(basename $f); done
cd $D
for t in "675 564 453 43 786 564 453 32" "34542 45653 567 875431 35442 321" "3454565 7656543 3454565 3454561 7656543 3454565"; do
  echo "== $t"; timeout 300 python3 read_a_tune.py "$t" --range 8 | grep -E "THE BAR|THE LEDGER|THE REST|NOT RESTED"; done
