# IDEA: a musical reset phrase as a synchronizing word

**28 Dec 2026, 13:13 ET.** A possible exact solution to one narrow but important listener problem: how to recover the place after the listener has lost it, without retaining every old line or guessing a distance kernel. The connection is synchronizing automata. A distinctive note-pattern can be designed to collapse every possible current parse state to one known state.

## 1. Sources and how much I read

- **Volkov, “Synchronization of Finite Automata” (Russian Mathematical Surveys, 2022):** read the definition of a synchronizing automaton and reset word, the overview of reset thresholds and the applications to recovering control.
- **Szykuła, “Synchronizing Automata: Open Problems” (AFL 2026):** read the complete survey introduction and sections on reset words, compressing subsets, and reset thresholds. It states the Černý conjecture and distinguishes existence of a reset word from the hard problem of finding a shortest one.
- **Berlinkov and Szykuła (2016), “Algebraic Synchronization Criterion and Computing Reset Words”:** read the abstract and introduction for algorithmic and complexity context.
- **Project:** read the border theorem, the price-of-a-border page, the one-witness/two-witness result, and the four-process map.

## 2. The idea in three plain sentences

Model the listener's possible positions in a tune as states of a deterministic finite automaton, with note-events as its input alphabet. A note-pattern is a **synchronizing word** if hearing it sends every possible starting state to the same state, so the listener recovers its place regardless of where it thought it was. A composer can deliberately place such a pattern at a phrase boundary, creating a reset without asking the listener to remember every line.

## 3. The exact definition

Let A=(Q,Σ,δ) be a complete deterministic finite automaton. Q is the set of possible listener/parse states; Σ is the alphabet of note-events (pitch, duration and silence classes); δ(q,x) is the next state after note-event x.

Extend δ to a word w=x₁…x_k by applying the transitions in order. The word w is synchronizing if

    δ(q,w) = q*    for every q ∈ Q,

for one common state q*. Equivalently,

    | δ(Q,w) | = 1.

The listener may begin in any state, including a set of states representing uncertainty about its place. After hearing w, every possibility has collapsed to q*. The word is a reset phrase.

This is stronger than an ordinary marker. A marker says “this note is likely to be a boundary.” A synchronizing word says “whatever place you thought you were in, after this exact sequence you are in the same known state.”

## 4. Made-up example worked by hand

Let Q={0,1,2}, with two note-events a and b. Define the transitions:

| State | after a | after b |
|---|---:|---:|
| 0 | 0 | 2 |
| 1 | 0 | 2 |
| 2 | 1 | 0 |

Neither note alone resets the listener:
- a sends {0,1,2} to {0,1};
- b sends {0,1,2} to {0,2}.

But the two-note word **ab** does reset it:

| Starting state | after a | after b |
|---|---:|---:|
| 0 | 0 | 2 |
| 1 | 0 | 2 |
| 2 | 1 | 2 |

Every possible start reaches state 2. After hearing ab, the listener can resume from state 2 even if it had lost its place before the pattern began.

This is a made-up automaton, not a claim about any real melody. The point is that a reset can be a relation among several notes, not a single kept pitch. It can therefore be more subtle than a one-note sign.

## 5. What this offers the music engine—and what it cannot do

**A practical compositional use:** reserve a short note-pattern for the end of a line or section. Make it synchronizing for the listener's parse automaton. Then:
- the listener can lose its place during the line and recover at the reset phrase;
- the engine need not preserve every earlier line identity just to restore the current phase;
- the phrase can be tested mechanically: apply its transitions to every possible state and verify that only one state remains;
- a changed or varied version can be accepted only if it still synchronizes, or if the engine deliberately defines a different reset state.

**Connection to the border theorem.** A reset phrase is one way to put the border into the notes. It is also related to the two-witness principle: the pattern is not merely a sign at one point; its ordered sequence must distinguish and collapse the set of possible parse states. The price is paid by reserving note-patterns that otherwise could have been used elsewhere. The existing log₂k border price remains a separate lower bound; synchronizing automata do not yet give the exact code-space cost of a reset phrase.

**What it cannot do:**
1. Not every finite automaton is synchronizing. A deterministic cycle in which every note simply advances the phase may have no reset word at all.
2. Even when a reset word exists, it may be long. The Černý conjecture says the shortest reset word in an n-state synchronizing automaton should have length at most (n−1)²; this remains a conjecture in general. Known general upper bounds are cubic, not quadratic.
3. A reset phrase does not prove that a phrase has ended. It only returns the listener to a known parsing state. The same pattern used inside a line would reset the listener there too, so it must be reserved or its context must distinguish the intended use.
4. A deterministic automaton does not automatically represent the uncertainty of a probabilistic listener. If the listener's state is a distribution over parse states, a deterministic reset word may not collapse that distribution unless the automaton is genuinely unifilar and the word maps all possible states to one.
5. It does not establish beauty, emotion, or greatness. It solves the engineering problem of reorientation.

## 6. Why it must be so

A listener that has lost its place can be in any state in some uncertainty set S⊆Q. Each note applies the same state transformation to every member of S. A synchronizing word maps the entire set Q to one point, so it certainly maps every possible subset S to that point. The listener no longer needs to know which state it occupied before the word.

The automata literature calls this a reset word because it resets the internal state of a machine. In music, the same mathematical device could reset a listener's structural orientation. Its power comes from a sequence of notes that does the work, not from a memory of what came before.

**Strongest doubt.** The reset automaton has to be designed before the song, and the transition table may encode the very line structure we hoped the notes would reveal. A non-circular test would require the listener's automaton to be specified from general note-level rules, then the composer to choose a reset pattern that synchronizes it. We have not derived such an automaton from the existing one-state mathematics. The result is a useful design primitive, not yet a theory of phrase perception.

**No new musical constant.** The number of automaton states and the reset-word length are properties of the declared parser. No preferred reset length or musical alphabet is assumed.

## Sources

- Volkov, M. V. (2022), “Synchronization of Finite Automata,” *Russian Mathematical Surveys* 77(5), 819–891.
- Szykuła, M. (2026), “Synchronizing Automata: Open Problems,” EPTCS 451, 33–47.
- Berlinkov, M. V. and Szykuła, M. (2016), “Algebraic Synchronization Criterion and Computing Reset Words,” *Information Sciences* 369, 718–730.
