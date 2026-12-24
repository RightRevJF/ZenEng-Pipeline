# IDEA: sung before it is heard (test songs, 24 Dec; sixth field)

## Source, and how much was read
- Roediger and Karpicke, "Test-enhanced learning: taking memory tests improves long-term retention" (Psychological Science 17, 2006): the abstract and the opening of the paper.
- Slamecka and Graf, "The generation effect" (1978): the opening pages and later summaries, including the 2020 meta-analysis abstract (Psychonomic Bulletin & Review).
- The idea of a word's "uniqueness point", the note at which only one stored word still fits, is Marslen-Wilson's cohort model, from what I already knew, not read again here.
- The example is worked by `retrieval_check.py`.

## The idea in three plain sentences
Students who recalled a passage, without being shown it, kept more of it a week later than students who read it again. The re-readers did better only on a test five minutes later, and were more confident. Things people produce themselves are remembered better than things they are given. So a return in a song counts for more when the listener can already sing it before it arrives, and how early it can do so is fixed by where in the line the line becomes the only one it could be.

## The mathematical object
For a line that comes back, let its **uniqueness point** u be the first note at which, of all the whole lines already heard, only this one still fits what has sounded. Of its n notes, the last n − u can be retrieved before they are heard, the listener supplying them itself. The **retrieval share** of the return is

  r = (n − u) / n,

and the song's retrieval share is the mean of r over its returns. With the trace gain of a heard note set to 1 and of a retrieved note to g > 1 (the testing effect, larger over longer spans), a return is worth u + g·(n − u) units of trace.

## A made-up example, worked by the script
Two songs made of exactly the same notes, line for line. In the second, each line's differing note is moved from the end to the front.

| Song | Lines | Returns and u | Retrieval share |
|---|---|---|---|
| Stems first (the JOB_B song) | abcd abce fgfg fgfh abcd abci fgfg fgfd | abcd at line 5: u = 4 (it cannot be told from abce until its last note); fgfg at line 7: u = 4 | **0.00** |
| Difference first | dabc eabc gfgf hfgf dabc iabc gfgf dfgf | dabc at line 5: u = 1; gfgf at line 7: u = 1 | **0.75** |

Both songs have the same compositional share and the same events. In the first, the listener recognises a returning line only as it ends, so it hears every return and retrieves none of it. In the second, the first note names the line and the listener can supply the other three.

## What it says that our present equations cannot
Two songs with the same parts and the same returns can differ in whether the returns are heard or recalled. Recalled returns are worth more for keeping. This says where in a line its distinguishing part should sit for the listener to take part. It also sets two goods against each other that the other pages hold apart: lines built like words (IDEA_lines_built_like_words) share stems, and a stem that comes first delays the uniqueness point.

## Why it must be so
A memory that is drawn on is strengthened more than one that is merely re-shown, and drawing on it is possible only when a cue singles it out. A listener can draw on a line only once the notes heard so far fit that line alone. These are properties of retrieval in any memory that stores many similar items, found with words and prose, not music, and they hold for music not yet written.

## The one cause (rule 11)
The same listener: a learner with finite memory whose knowledge only grows. Here it is shown to take part in its own learning: it supplies what it already knows before it hears it, and what it supplies is kept better than what it is given.
