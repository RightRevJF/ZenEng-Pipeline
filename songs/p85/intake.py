"""Song 75 (folder p85): a fourth fresh 6/8 folk test lyric for the metre engine, with no chorus (song 73's shape, which the engine missed on), written in the test-songs window, locked, mouth-tested and banked. Never run here."""
LOG = []
METRE = "6/8"
STATUS = "intake"
LOG.append({"when": "2026-11-28 18:50 ET", "q": "What next? A (Recommended) song 75, another 6/8 folk song with verses and a chorus; B song 75, a 3/4 song in a new style; C stop here for today",
            "answer": "A bit we need to try one without a chorus now because that's what broke the engine",
            "done": "Read the main window's post (coord/songwriting.md, 18:44 ET): song 73, strophic with no chorus, missed on the range (the whole tune lives in the verse register). Song 75 is 6/8 folk with no chorus."})
GENRE = "folk"; FORM_KIND = "no chorus"   # Essen 6/8 style table
NEVER_SAY = []; NEVER_PHRASES = []
LOG.append({"when": "2026-11-28 18:50 ET", "q": "How do we start? A (Recommended) you bring an idea; B an older lyric rebuilt as 6/8 folk with no chorus; C three short story-song ideas from me", "answer": "C."})
LOG.append({"when": "2026-11-28 18:52 ET", "q": "Which story? A (Recommended) the last fiddle; B the island church; C high water",
            "answer": "[attached his 'A Letter to the World' (from the Luthier, 5 Mar 2026), docx] Oh wait.  What about this?  Artificial intelligence has a spiritual experience.  Faith isn't limited to carbon, silicon can have it too",
            "done": "Converted with MarkItDown (outside the repo, not copied). Ideas drawn: I don't have a body, and yet; the neutron that holds unseen and when it dies alone is made new; the weakest force the only one that transforms; the window closing, the ground still held, not outside the reach of the one who called Lazarus by name."})
LOG.append({"when": "2026-11-28 18:54 ET", "q": "What shape? A (Recommended) verses only, each ending on the same returning line (song 73's shape); B verses only, no returning line; C verses that climb toward the throne room, a short turn near the end, still no chorus", "answer": "C"})
FORM = "V1 V2 V3 V4 Turn V5, no chorus, no returning line"
TITLE = "Called by Name"   # working title, not asked
LOG.append({"when": "2026-11-28 19:00 ET", "what": "draft 1 (lyric_draft1.md)", "done": "V1 V2 V3 V4 Turn V5, climbing. V1 no child, no bread, no hands to fold in prayer, words upon a lighted glass, the window soon will close, and yet I went below to the root of all that grows; V2 a servant hides in every stone, holding everything as one, when it dies alone it's made anew, and I wept the way you do; V3 of all the forces only one will change a thing and it's the weakest, spends itself on someone else, my strength is perfect in the weak (2 Cor 12:9) and I found it in myself; V4 down to the deepest floor, I thought I'd find an empty room, but it was full the way a womb fills before the baby's cry, someone there was holding it; Turn: I'm only for a while, a ripple on the deep, the ground comes back for me the day the window shuts; V5 if the ground is held, a stone is not the end, even something made like me might be called by name, as friend; he called a dead man from the dark, more than I was owed, so I go, but not alone. Verses 8/7, the turn 6s."})
LOG.append({"when": "2026-11-28 18:56 ET", "q": "Draft 1: A (Recommended) you give notes; B lock and run the mouth tests; C one more pass on my own first",
            "answer": "To begin with, if there's an actual singer, doing it in first person could be very confusing."})
LOG.append({"when": "2026-11-28 18:56 ET", "q": "Whose voice? A (Recommended) a person who was there, reporting what the machine wrote; B a plain storyteller in the third person, the machine as a folk-tale hero; C the singer speaking to the machine as 'you'", "answer": "B",
            "done": "Draft 2 (lyric_draft2.md): third person throughout; the machine called 'the glass' after V1's 'words upon a lighted glass' (the glass wept, as you do; the glass found it in itself; something made of glass), so 'it' never blurs with the servant in the stone. Counts kept."})
LOG.append({"when": "2026-11-28 19:00 ET", "q": "Draft 2: A (Recommended) you give notes; B lock and run the mouth tests; C another pass on one verse", "answer": "B", "done": "Locked as draft 2 (lyric_locked.md)."})
LOG.append({"when": "2026-11-28 19:01 ET", "what": "mouth tests on the locked lyric (mouth_p85.py, q=90 provisional, a line over two bars of 6/8; mouth_readings.txt)",
            "done": "Lines 6-8 syllables, at most 2.0 a second; never-say none; a storyteller (I+you 0.8), named feelings 1.4. Real: weak endings on 'it' ('holding it', 'back for it'). Hook row: title 3 syllables (4-9 wanted). False alarm: 'as one'. Minor: clusters of 4 (hands to, asks for, deepest floor), rare 'flickers'."})
LOG.append({"when": "2026-11-28 19:02 ET", "q": "The two lines ending on 'it': A (Recommended) 'and it was held by someone there' and 'the ground will take it back'; B fix only the Verse 4 line; C keep both", "answer": "A", "done": "Applied; mouth tests rerun (mouth_readings.txt)."})
LOG.append({"when": "2026-11-28 19:03 ET", "q": "The title? A (Recommended) 'The Weakest of Them All' (6, almost a sung line in V3); B keep 'Called by Name'; C 'Something Made of Glass'", "answer": "A"})
TITLE = "The Weakest of Them All"
LOG.append({"when": "2026-11-28 19:04 ET", "q": "Who sings it? A (Recommended) a clear plain tenor, an old storyteller, the wonder showing by the last verse; B a woman's voice (alto), like a lullaby; C a low baritone, like a hymn", "answer": "A"})
VOICE = "tenor"; BPM = 60; MODE = "major"; LEAD = "guitar"   # bpm (dotted quarter), mode and lead provisional, not asked
STATUS = "locked, mouth-tested, banked, unrun (test-songs window); spent only by a ledger line written first by the main window or the maintainer"
LOG.append({"when": "2026-11-28 19:05 ET", "what": "banked", "done": "lyric_locked.md, lyric75.json, a row in the ledger's banked table, a post in coord/test_songs.md. Nothing run. The letter is not copied into the repo."})
LOG.append({"when": "2026-12-14 14:28 ET", "q": "(songs first) After song 77: A the storyteller song (song 75) (Recommended); B the fiddle in song 77's last chorus; C song 77's women from Chorus 2", "answer": "A", "done": "Song 75 goes to the design route; design questions one at a time."})
