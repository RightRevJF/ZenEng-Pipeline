# IDEA: Information-gap curiosity

## 1. Source, and how much I read

Loewenstein, “The Psychology of Curiosity: A Review and Reinterpretation” (1994), and later expositions of information-gap theory. I read the core claim that curiosity is the feeling that arises when attention focuses on a gap between what one knows and what one wants to know, the non-monotonic relation between gap size and curiosity intensity, and modern empirical confirmations that moderate gaps maximise the drive to close them.

## 2. The idea in three plain sentences

Curiosity is not a general appetite for novelty; it is the specific tension created by a recognised gap between current knowledge and a desired piece of missing knowledge. The intensity of that tension is highest when the gap is moderate — large enough to be noticed, small enough that closing it feels attainable. A song can be scored by the sequence of information gaps it opens and closes for a listener who is trying to predict its formal or emotional destination.

## 3. Mathematical object

Let K_t be the listener’s current knowledge state about the song’s destination (a probability distribution or a set of still-open possibilities). Let K* be the knowledge state that would count as “knowing where this is going.” Define the gap size

g_t = d(K_t , K*)

for a suitable distance d. Curiosity intensity is a non-monotonic function of gap size, classically an inverted U:

C(g) = g · (G − g)_+    or any smooth unimodal function peaking at intermediate g.

The song’s value includes the integral of C(g_t) while the gap is open, plus a positive term when a gap is cleanly closed. Opening a gap that is too large (total unpredictability) or too small (already obvious) contributes little; the high-value path keeps g_t near the peak of C for as long as possible before closing it.

## 4. Made-up example worked by hand

Two twelve-bar phrases that both end on the same confirmed tonic.

Phrase Flat: bars 1–2 already make the final tonic 95 % certain; the remaining bars only confirm. Gap size starts near zero and stays near zero. Curiosity intensity is negligible throughout.

Phrase Gapped: bars 1–4 open two or three plausible destinations with roughly equal weight (moderate gap); bars 5–8 gradually eliminate alternatives while keeping residual uncertainty near the peak of C; bars 9–12 close the gap. Curiosity intensity stays high for most of the phrase and is rewarded at closure.

Under any positive weight on the integral of C, Phrase Gapped outscores Phrase Flat even though both deliver the identical final chord. A residual or plain-expectation model that only measures final surprise or average distance-to-home treats them as similar; the information-gap term distinguishes the trajectory of recognised, closable uncertainty.

## 5. What this says about a song that residual and plain expectation cannot say

Residual and expectation care about the size of the error that is finally corrected. Information-gap curiosity cares about the *felt* gap — whether the listener is aware of a specific missing piece and finds that missing piece attainable. Two songs with identical total uncertainty reduction can therefore rank differently according to whether they kept the listener in the moderate-gap regime. The arrow of time is native: a gap is defined with respect to knowledge already acquired and knowledge still desired; reversing the song turns every open gap into a closed memory and every closed gap into an opening that the listener never experienced as a gap.
