"""For a note in RULE_own_words and RULE_own_words_2 (written before this runs): does each song part A54's sign from the
plain habit 'every other line opens like the last' (ledger A54 as mended 14:48)? Lines from the two draws' .out.txt.
Quote = the first three notes alike. Open = ends away from 0. Choice at line 8, after Q4: A4 (quotes Q4) or F4."""
import re
def load(path):
    L = {}
    for row in open(path):
        for name, notes in re.findall(r"([QAF]\d)\s+([0-9 ]+?)\s*\(", row): L[name] = [int(x) for x in notes.split()]
    return L
SONGS = {"usage": "Q1 A1 Q2 A2 Q3 A3 Q4", "contrary": "A1 Q1 A2 Q2 A3 Q3 Q4", "N1": "Q1 A1 A2 Q2 Q3 A3 Q4", "N2": "A1 Q1 Q2 A2 A3 Q3 Q4"}
quote = lambda a, b: a[:3] == b[:3]
for path in ("draw_own_words.out.txt", "draw_own_words_2.out.txt"):
    L = load(path); print(f"== {path}")
    for s, order in SONGS.items():
        ls = [L[n] for n in order.split()]
        q = [quote(ls[i - 1], ls[i]) for i in range(1, 7)]
        even_kept = all(q[i] for i in (0, 2, 4)); odd_kept = not any(q[i] for i in (1, 3, 5))
        habit = "A4" if even_kept and odd_kept else "unclear"
        after_open = [q[i - 1] for i in range(1, 7) if ls[i - 1][-1] != 0]; after_done = [q[i - 1] for i in range(1, 7) if ls[i - 1][-1] == 0]
        sign = f"quoted after open {sum(after_open)}/{len(after_open)}, after finished {sum(after_done)}/{len(after_done)}"
        a54 = "A4" if sum(after_open) == len(after_open) and sum(after_done) == 0 else "F4" if sum(after_open) == 0 and sum(after_done) == len(after_done) else "chance"
        print(f"{s:9s} lines 2,4,6 quote the line before: {even_kept}; lines 3,5,7 do not: {odd_kept} -> habit picks {habit}; A54's sign: {sign} -> {a54}")
    print("A4 quotes Q4:", quote(L["Q4"], L["A4"]), "; F4 quotes Q4:", quote(L["Q4"], L["F4"]))
