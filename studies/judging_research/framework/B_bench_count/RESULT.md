# B bench count: result (one run, under COUNT_RULE.md at 99c2d55a)

*Judging research, 17 Dec 2026. A count, not a test: no notes measure read, no pair drawn, nothing sealed or built. Output: `count_out.json`.*

## The number
**Clean pairs found with the album maps this machine can reach: 21** (like with like, on albums that are not compilations, one artist; 22 with MSD-I's one extra). That is **about a twentieth of the 400** that THE PROBLEM's two sets of 200 need.

| Album map | Pairs (each album once) | Disjoint pairs | Like with like (same Hot 100 flag) | Wide gap (3 or more foreign sets) |
|---|---|---|---|---|
| MuMu, all albums | 27 | 29 | 28 | 17 |
| **MuMu, compilations out** | 21 | 21 | **20** | 11 |
| MSD-I (no titles; compilations not checked) | 1 | 1 | 1 | 0 |
| MuMu clean, or MSD-I | 22 | 22 | **21** | 11 |

Each pair comes from a different artist (20 to 27 artists).

## Why so few: the album, not the songs
- Of the 5,901 within-artist Lakh songs (2,343 covered, 3,514 never), **only 770 sit on any MuMu album and 216 on any MSD-I album.** About 87 in 100 songs have no album this machine can name.
- MSD's own release field (the album each Lakh track was matched from) is in MSD's AdditionalFiles. The host that serves it is not on this session's allowlist. So the count above is a floor set by the album maps, not by the songs.

## How many there could be (an addendum, computed after the rule's count; descriptive only, not in the rule)
- **One artist, any album:** 714 of the 1,678 artists have at least one covered and one never song. That gives at most **1,048 disjoint pairs**. This is an upper bound: it ignores the album, the like-with-like rule and compilations.
- **One artist, one year** (the MSD year standing in for the album; 3,551 songs have a year): **211 disjoint pairs** from 196 artist-years.
- So with true albums, the clean like-with-like count is likely **a hundred to a few hundred**. Two sets of 200 from Lakh alone look unlikely. One set of 200 is possible only at the top of that range.

## What the count cannot say
- **"Never" includes failed matches.** A song lands on the never side whenever run 07's title-and-artist rule found no Discogs-VI clique. A misspelt or retitled covered song is counted as never covered.
- **"Like with like" is only the Hot 100 flag.** The flag stands in for single against album track. Most album tracks and many non-charting singles look alike to it.
- **Every song here is seen.** Each has been joined to its cover outcome before (runs 07, 12, 15 to 18). A formula written today has not seen them; the windows have seen aggregates over them. "Unseen" in THE PROBLEM's strict sense cannot be met from these records. New pairs would need new songs, with the notes of all their parts.
- **The compilation filter** is a list of title words, fixed before the count; it will miss some compilations and catch a few real albums ("Gold", "Story").

## Where more pairs could come from (named, not started: "build nothing more until asked")
1. **MSD's release field** for the Lakh tracks. It needs the host added to the allowlist, or the file (track_metadata.db, about 700 MB) attached. The count could then be rerun under this rule, unchanged.
2. **Discogs-VI's release records** (Zenodo 13983028; the host is allowed). They would give the album of each covered song's first release. Its tracklists might also give the never-covered album-mates. That is a larger reduction, and it touches the clique link (an outcome).
3. **New songs with all their parts** (for truly unseen pairs). None are held.

Credit: Lakh MIDI Dataset and LPD (CC BY 4.0); Discogs-VI (CC BY-SA 4.0); MuMu (Oramas et al. 2017, MTG-UPF, Zenodo 7399400) and MSD-I (Oramas et al. 2018, Zenodo 1240485), read outside the repository; Million Song Dataset metadata via Gold-Caps (CC BY 4.0).
