"""IDEA_what_comes_back on sixteen lines and up to eight kinds (section 4a). Formulas window, 26 Dec 2026.
MADE-UP tunes only; no song, no instrument. It only calls three_parts.py.
Run: python3 what_comes_back_16.py
"""
import random, statistics as st
import three_parts as T
if __name__ == "__main__":
    md = st.median
    plans = ("ABCDEFGHIJKLMNOP", "ABABABABABABABAB", "ABCDABCDABCDABCD", "ABACABADABACABAD", "ABCDABCDEFGHEFGH", "ABCDEFGHABCDEFGH", "AABBCCDDEEFFGGHH", "ABABCDCDEFEFGHGH", "ABCDEFABCDEFGHGH", "ABCABCDEFDEFGHGH")
    print("plan             | kinds that come back, returns, kinds that never do | understood, spared, left | understood for each kind that comes back")
    for plan in plans:
        k1 = sum(1 for k in set(plan) if plan.count(k) > 1); r = len(plan) - len(set(plan)); k0 = sum(1 for k in set(plan) if plan.count(k) == 1)
        W = [T.split(T.parts(T.song(random.Random(900 + s), plan))) for s in range(12)]
        new, sp, un, le = (md([w[i] for w in W]) for i in range(4))
        print("%-16s | %d, %2d, %2d | %6.1f %6.1f %6.1f | %s" % (plan, k1, r, k0, un, sp, le, ("%.1f" % (un / k1)) if k1 else "-"))
