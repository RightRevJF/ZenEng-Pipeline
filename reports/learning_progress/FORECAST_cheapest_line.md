# Written before the count (learning progress window, 31 Dec 2026, nine in the evening)

*Deep reading, 19:27: with few places, the most lines are known whole if the cheapest line has its hearings first and the rest are sung once; so A A B A has its three and one. I said their proof is right. Deep reading, 20:27: a new thing becomes one piece all at once, by chance at some return: by the j-th coming, 1 − (1 − q)^(j − 1). **The two do not sit together.** The first takes a line to be known after so many hearings and not before. By the second, a line caught in one piece has its best return first.*

**Put together:** let a line be m pieces, each caught at a return with chance q. Then

    chance he has the line whole after r singings  =  ( 1 − (1 − q)^(r − 1) )^m

**Derived by hand:**
- E1. m = 1: each return is worth less than the one before. So lines alike should share the returns evenly, and A A B B beats A A B A. With lines unlike, A A B A wins only if q_A(1 − q_A) > q_B, and so never when B is caught one time in four or oftener.
- E2. Two lines alike, four places: A A B A beats A A B B if and only if (2 − q)^m > 2.
- E3. If the places may all go to one line, A A A A beats both.

**Forecasts:**
- R1. E1 to E3 hold in an exact count over q from 0.05 to 0.95 and m from 1 to 8.
- R2. Eight places, three lines alike, m = 4, q = a half: the best sharing is uneven (six, one, one or five, two, one), and with m = 1 it is three, three, two.
- R3. The cheapest first (fewest pieces first) is right in the count whenever places are short, for m of 2 or more; I expect exceptions when q is high.
