"""Made-up record only: the adapter finds sections from the form, word starts from the text, onsets from the record."""
import sys, os
sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__))), os.path.dirname(os.path.abspath(__file__)),
                "/home/claude/lv8/studies/framework/order_harmony"]
import oh_measures as O
import measure as M
setup = [(60, 12), (62, 12), (64, 12), (65, 12), (67, 24), (65, 12), (64, 12)]       # 2 bars of 48
title = [(69, 12), (71, 12), (72, 24), (71, 12), (69, 12), (67, 24)]                   # 'the world is asking'
words_t = ["la", "la", "the", "world", "is", "asking"]
notes, t, line = [], 0, 0
def put(seq, words, sec_line):
    global t
    for (m, d), w in zip(seq, words):
        notes.append(dict(on=t, dur=d, midi=m, sec=t / 24, line=sec_line, text=w)); t += d
put([(50, 24), (52, 24)], ["la", "la"], line); line += 1    # a pickup line, so the first verse has context
for rep in range(2):
    put([(55, 48), (57, 48)], ["verse", "verse"], line); t += 0; line += 1     # a verse bar pair (melisma on 'verse')
    put(setup, ["oh", "oh", "the", "sky", "is", "wide", "wide"], line); line += 1
    t = ((t + 47) // 48) * 48
    put(title, words_t, line); line += 1
    t = ((t + 47) // 48) * 48
nb = t // 48
rec = dict(title="song49", metre="4/4", bar=48, key=dict(tonic_midi=0, mode="major"),
           form=[["Intro", "verse", 1], ["Verse 1", "verse", 2], ["Chorus 1", "chorus", nb // 2 - 3], ["Verse 2", "verse", 2], ["Chorus 2", "chorus", nb - nb // 2 - 2]],
           chords={}, melody=dict(notes=notes))
R = O.Rec(rec, "C", None)
ns, r, held = M.reading(R, set(range(nb)), "song49_kept_x.song.json")
print("title words", M.title_words("song49_kept_x.song.json"), "onsets", r["onsets"], "arrivals", r["arrivals"])
print("per", r["per"])
print("cost at every bar", M.cost(R, set(range(nb)), None, "song49_kept_x.song.json"), " at bar 0 only", M.cost(R, {0}, None, "song49_kept_x.song.json"))
# the second verse follows the chorus, the first the pickup: the 3-event context at the approach's first note differs,
# so the return is known from its second note (8 of 9 notes, 9 of 10 beats; the rest before the title line counted)
assert len(r["per"]) == 1 and r["per"][0]["lead"] == 8 and r["per"][0]["lead_beats"] == 9.0 and r["arrivals"] == r["onsets"]
assert M.cost(R, {0}, None, "song49_kept_x.song.json")["lead"] is None
print("measure selftest: 2 of 2 (made-up record)")
