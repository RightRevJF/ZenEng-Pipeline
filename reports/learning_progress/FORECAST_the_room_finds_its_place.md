# FORECAST: a room must be able to tell where it is

*1 Jan 2027, 13:17 ET. Written and pushed before the count.* First turn of the maintainer's rhythm (13:05): how a crowd sings. Made-up letters only; no song opened.

**The idea.** A room that knows a song goes by what it has just sung. Where the same lines have come before and went on differently, it does not know which way to go. *Look-back* = how many of the lines just sung a singer must have in mind to know what comes next, or that nothing does.

**By hand, so no forecast.**
- look-back = 1 + the longest run of lines that comes twice.
- With k different lines and a look-back of m, a song that ends has at most k^m + m − 1 lines (de Bruijn's count, KNOWN).
- One line h times over: look-back h. A round of p lines: h − p + 1. All new lines: look-back 1, but h lines to learn.
- Four lines of two kinds with look-back 2: A A B A, A B A A, A A B B, A B B A, and no others.
- If each of N singers is wrongly sure at a place with chance q: in the middle of a song the room goes right the more surely the more they are (q under a half, A45). **At the end all must stop, and that has chance (1 − q)^N: the more they are, the less surely.**

**Forecasts for the count.**
- **F1.** The first line above, by brute force over every plan of up to eight lines: no exception.
- **F2.** Of the 4,140 plans of eight lines, those a room can find its way through with at most three different lines and a look-back of two: fewer than 5 in 100. No loop and no round among them.
- **F3.** A room of forty made-up singers, each going by the last one, two or three lines (by lot), each picking by lot among the places that look alike to him, the room following most of its voices; at the end anybody who sings on spoils it. Four-line plans: A A A B ends together oftenest of those with a returning line; then the plans with look-back 2; A A A A and A B A B nearly never.
- **F4.** For every plan whose last place looks like an earlier one to somebody, forty end together less often than one singer ends rightly; and in the middle forty do better than one wherever the right way has most of the places.
