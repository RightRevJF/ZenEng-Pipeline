#!/bin/sh
# THE ONE INSTRUMENT on research vectors' made-up songs, each rendered as sound only (cents and seconds).
cd "$(dirname "$0")" && for n in 1 2 4 5; do echo "================ song $n, as sound"; timeout 900 python3 one_instrument.py --song $n | sed -n '1,/^FULL READINGS: research/p' | grep -v "^FULL"; done
