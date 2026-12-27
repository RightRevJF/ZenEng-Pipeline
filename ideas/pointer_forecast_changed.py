"""Research vectors, 26 Dec: my forecast for the ruling's condition 3 ("changed late gains more than changed early"
with the opening pointer), checked against THE_ONE_STATE's own prices before formulas is asked to count it. A pool line
of L = 7 notes, from V = 7 degrees and 2 length kinds (a note costs log2 7 + 1 bits, S = 7 x that = 26.65 bits as in
section 13), heard n = 2 times. It returns changed in its last c notes (late) or its first c notes (early), c = 1..4.
Prices, in bits, given the pool line known:
- as new: S plus log2(N + 1) for a new unit (N cancels in a gain, so only the parts are compared);
- by formulas' change ("one part changed", section 7: 3 bits, then which part, and to what), for c parts: 3 + c x
  (log2 L + log2 V + 1), plus the pointer to the source log2((N + 1) / n); allowed only if it keeps more than it changes
  (2c < L);
- by my opening pointer (only if the opening K = 3 notes are kept): log2((F + 1) / n) for the opening plus the other
  L - K notes as new;
- the cheapest is taken. The gain is S less that price (both with the unit's log2(N + 1), which cancels).
N = F = 4 units so far (a reading for the sketch; it shifts every form alike). Touches no gated file."""
import math
L, V, K, n, N = 7, 7, 3, 2, 4
note = math.log2(V) + 1; S = L * note
def price(c, late, pointer):
    opts = [S]
    if 2 * c < L: opts.append(3 + c * (math.log2(L) + math.log2(V) + 1) + math.log2((N + 1) / n))
    if pointer and late and c <= L - K: opts.append(math.log2((N + 1) / n) + (L - K) * note)
    return min(opts)
print(f"S = {S:.2f} bits. Gain (bits spared against a new line), without / with the opening pointer")
print("changed notes   late (without, with)     early (without, with)    late - early with the pointer")
for c in range(1, 5):
    gl0, gl1 = S - price(c, True, False), S - price(c, True, True); ge0, ge1 = S - price(c, False, False), S - price(c, False, True)
    print(f"   {c}            {gl0:6.2f}, {gl1:6.2f}          {ge0:6.2f}, {ge1:6.2f}           {gl1 - ge1:+.2f}")
