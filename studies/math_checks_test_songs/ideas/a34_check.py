"""Test songs, 29 Dec: deep reading's ask (10:27) to check A34 (i) and (iii) and try to break (ii) "two hints of one
kind are one hint: what is left is the smaller of the two". CLAIMS, written before running (made-up lines only):
(i) with two hints that know nothing of each other, the lines left besides the true one average about
    (n1 - 1)(n2 - 1)/(N - 1), so about n1 n2 / N; one line is named on average when n1 n2 is under N.
(iii) with k such hints each leaving n, about N (n/N)^k are left, so n may be as large as N^((k-1)/k).
(ii) BREAKS as worded: 'of one kind' is not what decides it; overlap is. Two hints of one kind (both of pitch:
    the first note, and the last note, of a made-up line of 7 notes on 7 pitches) are near strangers, and leave
    about N/49, not N/7. What is left is the smaller of the two only when one hint follows from the other.
"""
import random
rng = random.Random(20261229)
N = 4000
lines = [tuple(rng.randrange(7) for _ in range(7)) for _ in range(N)]
true = lines[0]
first = [l for l in lines if l[0] == true[0]]
last = [l for l in lines if l[-1] == true[-1]]
both = [l for l in lines if l[0] == true[0] and l[-1] == true[-1]]
firsttwo = [l for l in lines if l[:2] == true[:2]]
print(f"N = {N}: first note leaves {len(first)}, last note {len(last)}, both {len(both)} (n1 n2 / N = {len(first) * len(last) / N:.0f}); smaller of two = {min(len(first), len(last))}")
print(f"nested hints (first note; first two notes): {len(first)} and {len(firsttwo)}, both {len([l for l in first if l[:2] == true[:2]])} = the smaller")
# (i) and (iii): random hint sets of size n containing the true line, averaged
def trial(Nn, ns, reps=4000):
    tot = 0
    for _ in range(reps):
        keep = set(range(Nn))
        for n in ns:
            s = set(rng.sample(range(1, Nn), n - 1)) | {0}
            keep &= s
        tot += len(keep) - 1
    return tot / reps
for Nn, ns in [(1000, (30, 30)), (1000, (32, 32)), (1000, (100, 100, 100)), (10000, (1000, 1000, 1000, 1000))]:
    k = len(ns); n = ns[0]
    print(f"N = {Nn}, {k} hints of {n}: others left on average {trial(Nn, ns):.2f}; forecast {(Nn - 1) * ((n - 1) / (Nn - 1)) ** k:.2f}; N^((k-1)/k) = {Nn ** ((k - 1) / k):.0f}")
