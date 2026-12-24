# IDEA_the_shape_of_fortune: under every song there is one slow line of how things are going, and it has a story's shape

Maintainer, 23 Dec 2026, for ORDER_the_reading. Field: story and suspense.

## 1. The source, and how much I read
Reagan, Mitchell, Kiley, Danforth and Dodds, "The emotional arcs of stories are dominated by six basic shapes", EPJ Data Science 5:31, 2016 (open access). Read: the abstract and the opening of the methods by eye; not the results in full. What I rely on: they slid a wide window through each of about 1,300 to 1,700 novels, scored the happiness of the words in it, and found by three separate methods that the resulting slow curves are built from a few basic shapes (rise; fall; fall then rise; rise then fall; rise, fall, rise; fall, rise, fall), and that some shapes go with more downloads. Which shapes those were I have not read and do not say. Their starting point was Kurt Vonnegut's lecture on the shapes of stories, which I know only by repute.

## 2. The idea in three plain sentences
A story has, beneath all its events, one slow line: the hero's fortune, up or down. A song has one too, read from the notes: at each moment, how bright, high, full and consonant things stand, taken over a wide window so that single notes vanish and only the drift of whole lines remains. What makes a song feel like it tells something is that this slow line has a simple, large shape (one or two great turns across the whole song) and not a flat line, a zigzag, or the same bump repeated.

## 3. The object
**Fortune f(t):** for each line of the song, one number: the mean of the things that are heard as "well" (how high the tune sits in its own range; how consonant it stands with the bass; how full the bar is), each as a z-score within the song, added with equal weight. No constant.

**Its slow shapes:** the first three cosine shapes across the whole song, c_k = Σ_t (f(t) − mean) · cos(π k (t + ½)/n), k = 1, 2, 3: one long slope; one bend (fall-rise or rise-fall); two bends.

**Story share: S = (c_1² + c_2² + c_3²) / Σ_t (f(t) − mean)².** The share of all the song's change in fortune that is carried by a story's shape. And **which story**: the signs of c_1, c_2, c_3 name the shape (a negative c_2 with a rising end is "into the hole and out").

It cannot be undone: a fall then a rise, played backwards, is still a fall then a rise, but a rise, fall, rise ending higher than it began is not, and c_1 changes sign under reversal. The slope across the whole song is the part that knows which way time runs.

## 4. A made-up example by hand
Eight lines, fortune by line.

| the song | fortune by line | share in one slope / one bend / two bends | story share S |
|---|---|---|---|
| into the hole and out | 2 1 0 −1 −2 −1 1 3 | 0.00 / 0.92 / 0.07 | 0.99 |
| rise, fall, rise higher | 0 2 3 1 −1 −2 1 4 | 0.00 / 0.18 / 0.81 | 0.99 |
| flat with a leap at the end | 0 0 0 0 0 0 0 3 | 0.27 / 0.24 / 0.20 | 0.71 |
| verse, chorus, verse, chorus | 0 0 2 2 0 0 2 2 | 0.14 / 0.00 / 0.59 | 0.73 |
| zigzag | 1 −1 1 −1 1 −1 1 −1 | 0.03 / 0.00 / 0.05 | 0.08 |

A plain verse-chorus song has a middling share: the same bump twice. To raise it the second chorus must stand higher than the first, or the second verse lower, which is exactly what arrangers do (the lift, the breakdown before the last chorus) and what our engine has no reason to do.

## 5. What it says that our present equations cannot
- It looks at **the whole song as one gesture**, at a width where notes and bars have vanished. Everything of ours is built up from notes; this is read down from the whole.
- It says **the second chorus should not equal the first**, and by how much and in which direction, without a rule about choruses: the story's shape needs it.
- It gives the engine a **plan to write to before any note exists**: choose the story (into the hole and out; rise, fall, rise), draw its fortune line across the form, and ask every section to sit at its height.
- It offers a plain account of why a song can be well made in every bar and still go nowhere: its story share is low.

## 6. Why it must be so (added 23 Dec, rule 10)
Here I must be plain: as written this is **an observation of what is done, not yet a cause.** That stories fall into a few slow shapes is a fact about stories. The cause I would look for: a mind keeps a running account at more than one width at once, and at the widest width it can only hold a very simple shape, so a long piece is graspable as one thing only if its slowest line is simple. If that is right the idea is about the limits of a listener, and joins IDEA_the_budget (the widest question a song asks is "where is this going", and the slow line is its answer unfolding). Until that is shown, this page is a lead.
