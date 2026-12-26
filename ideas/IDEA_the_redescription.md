# IDEA_the_redescription: the moment a listener finds a shorter way to tell everything it has heard (research vectors, fourth field, 24 Dec 14:00 ET)

## The source, and how much of it I read
- **Grünwald, "A tutorial introduction to the minimum description length principle"** (2004; in *Advances in MDL*, MIT Press 2005; arXiv math/0406077). Known to me from my own reading of it; not opened today.
  - The principle: the best explanation of data is the one that compresses it most.
  - The **two-part code** measures it: the length of the description of a model, L(M), plus the length of the data described with that model's help, L(D | M).
  - A model earns its place only when what it saves on the data exceeds what it costs to state.
- **Mathy and Feldman (2012)** and **Chekaf, Cowan and Mathy (2016)** (see IDEA_span_after_compression): what is held is the description after compression, formed online in immediate memory.

## The idea in three plain sentences
A listener at every moment holds the shortest account it has found of everything heard so far, a rule plus the exceptions to it, and it keeps that account until a better one pays. Sometimes a single new note makes a richer account cheaper than the old one, and then the listener re-tells the whole past in the new terms at once: that moment of re-description is a saving of many bits in one instant, and it can come only after the notes that make it possible. A song's course is then a short list of such moments, each a place where what was heard is understood again, and once a shorter account has been found it cannot be unfound.

## One mathematical object
- After t notes, for each candidate model M, the two-part length of the prefix is **L_t(M) = L(M) + L(x₁…x_t | M)**, in bits.
  - The candidates are of the kinds already on these pages: literal notes; runs (IDEA_span_after_compression); a phrase and its repeats; a template with a slot (IDEA_the_template).
- **The listener's account** is M*_t = argmin_M L_t(M), and its length is L*_t.
- **A re-description** happens at note t when M*_t ≠ M*_{t−1}. Its **size** is the saving on the whole past: R_t = L_t(M*_{t−1}) − L_t(M*_t), in bits.
- **The song's list of re-descriptions** is {(t, R_t)}. Its total Σ R_t is how much of the song's brevity the listener had to discover, rather than being given it note by note.

## One made-up example, by hand
- **A song of sixteen notes,** the four-note phrase A heard four times. Scale degrees are 7 values, so a literal note costs log₂ 7 = 2.81 bits. A pointer "A again" is costed at 2 bits.
  - **Literal model:** L_t = 2.81·t. At t = 16 it is **44.9 bits.**
  - **Phrase-and-repeats model:** A stated once (4 × 2.81 = 11.2 bits), then 2 bits for each repeat begun.
- **Notes 1–4:** both models give 11.2 bits. The literal one is simpler to state, so the account is "literal".
- **Note 5,** the first note of the second A: literal 14.0 bits, phrase-and-repeats 11.2 + 2 = 13.2. **The account changes: a re-description, R₅ = 0.8 bits.**
- **Notes 6–8** confirm it (13.2 bits against 16.8, 19.6, 22.5): the saving grows with every note that fits.
- **At note 16** the account is 11.2 + 3 × 2 = **17.2 bits against 44.9:** the song told in two fifths of its literal length.
- **Its list of re-descriptions** is one moment, at note 5. A song with a template would have a second, at the first varied return, when "A with a slot" becomes cheaper than "A, and also A′".

## Why it must be so
A listener of finite memory must keep the shortest account it can, and it can judge an account only by the notes already heard. So a better account can be found only *after* the notes that justify it, and when it is found it changes the meaning of everything before. That is revision by what comes after, at the size of the whole song: my one cause again. **It is also irreversible:** an account once found shortens the past for good, and no later note can make the listener forget that A was repeated.

## What it says that our present equations cannot say
Our set scores a song by deviations and the listener's held matter, but it has no account of the song as a whole that can change its mind. Here the listener's understanding of the past changes at definite moments, by a definite number of bits, and those moments can be read from the notes. This joins three other pages without repeating them:
- test songs' learner's curve (L*_t is that curve, read as the length of the account);
- formulas' depth (a deep song is one whose large re-descriptions come late);
- formulas' ledger (R_t is "learned", paid back at once as foresight).
