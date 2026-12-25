#!/bin/sh
# listen.py on song 1, written as formulas' read_lines.py writes it; its output must match ONE_PAGE (checked by the audit).
cd "$(dirname "$0")" && python3 listen.py "6 7 5:2 | 5 6 4:2 | 4 5 3:2 | 4 3 ~2 | 7 8 6:2 | 5 6 4:2 | 4 5 3:2 | 3 2 ~2"
