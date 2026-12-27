"""one_state_order.py: does the order in which things were heard enter the page's price?  (27 Dec)

ChatGPT's reading window identified the page's reuse rule (count/(N+1); new 1/(N+1)) with a known exchangeable prior, and
test songs (16:26) found it exact at one level and not exact with the changes, because the count goes to the best source
alone.  This counts a SECOND cause on made-up units: only the FIRST form heard is kept as a source.  A unit heard as a
change of a stored one adds to that one's count and is not itself stored.

A   = 0 4 1 6      the plain form
A1  = 0 4 1 9      A with its last note changed
A2  = 2 4 1 6      A with its first note changed       (A1 and A2 differ in two notes: neither is a change of the other)
Prices and kinds as one_state_changes2.py, K = 16.  `every` = a variant count in which every form heard is kept as a source
with a count of its own (not on the page; counted to see what it would mend).  No song is opened.
"""
import math, itertools
import one_state_changes2 as C2

C2.K = 16
U = {"A": (0, 4, 1, 6), "A1": (0, 4, 1, 9), "A2": (2, 4, 1, 6), "B": (3, 3, 9, 2)}


def page(names):
    return -math.log2(C2.chance_units([U[n] for n in names]))


def every(names):
    heard, p = [], 1.0
    for n in names:
        u, N = U[n], len(heard)
        new = (1.0 / (N + 1)) * C2.K ** -len(u) * 0.5 ** len(u)
        p *= new + sum((1.0 / (N + 1)) * C2.given(u, s) for s in heard)
        heard.append(u)
    return -math.log2(p)


if __name__ == "__main__":
    print("%-12s %8s %8s" % ("order", "page", "every"))
    for names in itertools.permutations(("A", "A1", "A2")):
        print("%-12s %8.2f %8.2f" % (" ".join(names), page(names), every(names)))
    print()
    for names in (("A", "A", "B", "B"), ("A", "B", "A", "B"), ("A", "B", "B", "A")):
        print("%-12s %8.2f %8.2f" % (" ".join(names), page(names), every(names)))
