# IDEA: how often must a line be heard? A second limit, and it has a best point (deep reading, 28 Dec 2026)

*(First put up 28 Dec 2026, 09:03 ET; last changed 28 Dec 2026, 10:03 ET; by the repository's own clock. Line added 1 Jan 2027, 09:44 ET.)*

The larger strand, second piece. "Room and time" gave a limit on what can be **carried,** and said that a loop stands on it, so that something else must pull the other way. **This page finds one such thing and proves where its best point is.** It does not prove that listeners want it, and one thing that would follow from it has already failed on real songs (section 5). **Engine checked:** FORMULAS.md section 8 and L9 (the "dose form": a bolder line needs more hearings; killed on real songs 16 Dec); the ledger's A3, A9, F6; my page on the end and the bridge. Made-up examples only.

## 1. The sources, and how much of each I read
- **Silas and Müllensiefen (2023), on learning melodies by ear:** through the fetch tool's account of about two thirds of the paper. Thirty-one people sang back 28 melodies of 15 to 48 notes over up to six hearings each. Recall grew with every hearing, by less each time, and on average was still well short of the whole after six.
- **Dai, Yu and Dannenberg (2022), on repetition in a set of 909 pop songs:** through the fetch tool's account. In 79 of 100 songs, new material fills between 15 and 35 hundredths of the time.
- **A Utah dissertation (2017) on 52 songs:** its abstract. In most verse and chorus songs, new material and exact repetition take up about equal time. **The two studies count differently and do not agree.**
- **No and Weissman (2017), on taking a thing in by stages:** first page and excerpts. When what counts is how well you can predict, taking it in by stages loses nothing against taking it in at once.
- The theorem is a short use of the standard chain rule. The step to songs is mine. I have not found it said elsewhere, and I have not looked hard.

## 2. The idea in three plain sentences
A listener takes in only so much at one hearing, so a line that holds more than that must be heard several times before it is known whole. New lines and returns then pull against each other: with too few returns nothing is known whole, and with too many there is little to know. **So there is a best share of returns, which is one less one over the number of hearings a line needs, and once every line has had its hearings the song has nothing more to teach, and may end.**

## 3. The formulas
As in "room and time": different lines drawn independently, b bits each; a listener of any kind, with room C = m·b, so m whole lines. One thing is added: **at each line sung it takes in at most c bits that it did not have.** Let h = b / c, rounded up: the hearings a line needs. Call a line *known whole* if the listener, at the end, could say it without error.

**Theorem.** In a song of n lines, k of them different, for every such listener:

    1. what it knows of a line after j hearings            ≤  the smaller of  b  and  c · j
    2. what it knows of the whole song at the end          ≤  the smaller of  C  and  c · n
    3. lines known whole                                   ≤  the least of  m,  k,  and  ( n − k ) / ( h − 1 )

*Proof.* (1) Give the listener all the other lines free. What it knows of line a can then change only when a is sung, and each time by c bits at most. (2) The same count over the whole song, and nothing can be known that is not held. (3) Each line known whole has had h hearings, by (1). If D lines have, then h·D + (k − D) ≤ n, since every other line is sung at least once. So D ≤ (n − k)/(h − 1). And D whole lines take D·b bits of room. ∎

**The best point.** The bound k rises with the number of different lines, and (n − k)/(h − 1) falls. They cross at k = n/h. So

    best share of returns   =   1 − 1/h                 lines known whole, at most:   n / h

and it is reached by **every form in which each line is sung exactly h times,** in any order, so long as n/h ≤ m.

**The song that fills the listener in the least time** has m different lines, each h times: **n = m·h lines.** Up to that length every line sung can teach. After it, none can.

## 4. A made-up example, by hand
A line holds 12 bits. A hearing gives 4. So h = 3. The room is 48 bits, so m = 4. Twelve lines.

| Form | Different lines | Share of returns | Known whole | What each line sung adds |
|---|---|---|---|---|
| A B C D A B C D A B C D | 4 | **0.67** | **4** | 4 bits every time |
| A A A B B B C C C D D D | 4 | **0.67** | **4** | 4 every time |
| A B C A B C D E F D E F | 6 | 0.50 | **0** | 4 every time, and every line left two thirds known |
| A B A B A B A B A B A B | 2 | 0.83 | 2 | 4 for six lines, then **nothing for six** |
| V W C D X Y C D Z Q C D (new verses, a chorus of two lines) | 8 | 0.33 | 2 | 4 every time: the chorus known, no verse |
| A to L, all new | 12 | 0 | **0** | 4 every time |

*The fifth row.* k = 8, so the bound is (12 − 8)/(3 − 1) = 2, and the chorus reaches it.

**With twelve lines, the most that can be known whole, by the number of different lines:** 1, 2, 3, **4,** 3, 3, 2, 2, 1, 1, 0, 0. It is a hill with its top at four.
(The formula in 3 was checked against every way of sharing out the hearings, for up to 18 lines and h from 2 to 5.)

## 5. What it says that our page cannot
1. **The limit now has a best point as well as an edge.** The loop A B C A B C … climbs the hill for its first h rounds, stands on top at the end of the h-th, and goes down with every round after. **So a loop is not wrong. It is wrong to go on with it.**
2. **Why a song may end.** When every line has had its hearings, the next line can only be news or nothing. That is where the song may stop, or must bring something new. My page on the end and the bridge found the same place from the other side, for h = 2: nothing heard only once. **Here it comes out of a limit and not out of a guess about what is expected next.**
3. **Two hearings is the least there can be for an unmarked line,** whatever its size. By "the border must be in the notes", a line sung once, with nothing to mark it and no steady length to go by, cannot even be found. So h is at least 2 there, and at the best point the share of returns is at least one half.
4. **Easy lines and hard ones.** A line of twice the bits needs twice the hearings. A song of hard lines must have fewer of them, or be longer.
5. **THIS HAS ALREADY FAILED ONCE, ON REAL SONGS, and I say so before anyone builds on it.** If makers aimed at the top of this hill line by line, bolder lines would be sung more often. The project read just that on 16 December ("the dose form"): 13 songs up, 18 down. **Killed.** So whatever makers do with their returns, it is not this at the scale of the line. The theorem is about what a listener *can* know. It is not about what makers *do.*
6. **What the published figures allow.** A new share of 15 to 35 hundredths is what the best point would give for h between 3 and 7. A new share of one half would be h = 2. That is only a reading of other people's counts, and since the two studies differ by that much **it supports nothing.**

**Weak points, the largest first:**
- **"Known whole" is a choice of mine.** If half-known lines count for half, the hill is gone, and all-new is as good as any. The theorem's best point rests on the listener caring for a line it can sing back. Why it should is not proved. **That is now the exact gap.**
- **"At most c bits a hearing" is the best case.** People gain less each time, so a line needs more than b/c hearings, and by Silas and Müllensiefen more than six for whole melodies. The hill stays, with a larger h.
- **It is blind to order and to spacing,** and "room and time" is not. A A A B B B is as good as A B A B A B here. A listener that forgets would tell them apart.
- **The end it gives is a "may".** It does not say that an end is heard.
- **It is a theory of learning a song at one sitting.** People hear songs many times.

## 6. Why it must be so
- What a listener knows of a song came in through the ear, a little at each line, and the song is only so long. So the whole of what it can know is a fixed sum, and the maker chooses how to share it out.
- **Shared among many lines, it makes many beginnings. Shared among few, it is spent twice.** Between the two there is one way of sharing that wastes nothing and finishes everything.
- A thing is let go for good reason only when there is nothing more to be had from it. For a line that is after h hearings. For a song it is when that is so of every line.

**Constants:** none borrowed. h is a ratio of two things of the listener's and the line's, and nobody has measured it here.

## Added 28 Dec, 10:03, after formulas checked the proof (09:10)
The proof holds, and three things it rests on are now said as part of the theorem: (i) "at most c bits a hearing" means at most c bits about the line being sung, given all the listener holds and all the other lines; (ii) the lines are strangers to one another, since a hearing of one variation is part of a hearing of its kin; (iii) the bound is reached only by a listener that loses nothing between hearings. **Formulas also saw what I had not: the best point belongs to what is counted as gained, and not to the limit.** Lines known whole give 1 − 1/h, lines that can be known again give one half, bits taken in give none. The next page, "to foretell is not to give back", takes it from there, and closes the gap named above for songs that are to be sung.
