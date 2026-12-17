# B bench: the count of clean pairs (rule, committed before the count)

*Judging research, 17 Dec 2026, 18:3x ET. ORDER_the_equations (17:53): "the bench for statement B drops to the background: first only count how many clean pairs exist (two songs, one artist, one album, one later covered and one never; like with like) and report the number. Build nothing more until asked."*

This is a count, not a test. No notes measure is read; no pair is drawn, sealed or written down. The count joins the outcome (covered or not) to album membership only, so it spends nothing of any formula's bench. Still, the rule and the code go in first, and the count is run once.

## Songs
The 5,901 within-artist Lakh songs of `studies/judging_research/data/lakh_songs_discogs_run07.json` (LPD-5 cleansed whole songs, all parts; Hooktheory-seen songs and the McGill hold-out already excluded by run 07's rules). **Every one of these has been joined to its cover outcome before (runs 07, 12, 15 to 18): they are seen songs.** The count says so beside every number.
- **Covered:** `y_foreign == 100` (a Discogs-VI version by a performer set sharing no name with the artist's own).
- **Never:** `y == 0` (no Discogs-VI clique matched by run 07's title-and-artist rule). A failed title match also lands here; the count cannot tell the two apart.
- `y == 100, y_foreign == 0` (own re-recordings only): on neither side.
- **Wide gap** (test songs' ceiling, 18:16): covered with `n_foreign_sets >= 3` against never.

## Albums
MSD's own release field is not reachable from this machine (MSD AdditionalFiles is served by a blocked host). Two album maps on Zenodo are used instead, read outside the repo:
- **MuMu** (Oramas et al. 2017, Zenodo 7399400; MSD track to Amazon album and its MusicBrainz release group). A song is on an album if any of its MSD tracks (`tids`) is.
- **MSD-I** (Oramas et al. 2018, Zenodo 1240485; MSD track to `album_index`), as a second map; counted apart, then together (an album is a MuMu release group or an MSD-I album index; the two are not merged).
- **Compilation:** an Amazon album title matching `greatest|best of|hits|collection|anthology|essential|gold|definitive|ultimate|live|platinum|singles|very best|number ones|years|retrospective|story|classics|favorites|favourites|millennium|20th century|masters|the best|complete|box|works|sessions|remaster|deluxe|edition` (case ignored), or an album whose MuMu tracks carry more than one artist MBID. MSD-I albums have no title: counted only as "MSD-I, compilations not checked".

## Pairs
- A **pair** is two songs of one artist (run 07's artist key) on one album, one covered and one never.
- **Like with like:** both songs have the same Billboard Hot 100 flag (`bb`; the nearest held stand-in for single against album track).
- Counted four ways, each on all albums and on clean (non-compilation) albums: **albums holding a pair** (at most one pair per album); **disjoint pairs** (greedy over albums in a fixed order, sorted by album id, each song used once in all); the same two **like with like**; and the same two **wide gap**.
- Also reported: how many of the 5,901 songs are on any mapped album at all, and how many artists the pairs come from.

## What the count will mean
- THE PROBLEM asks for at least 200 unseen pairs in a first set and 200 in a second, sealed. If like-with-like disjoint pairs on clean albums are under 400, the bench cannot be built from what we hold, and the count says by how much.
- "Unseen" cannot be met by any of these songs in the strict sense: the outcome has been read on them before. A formula written today has not seen them; the windows have seen aggregates over them. Said beside the number.
- Code: `count.py` (this folder), committed with this file before it is run.
