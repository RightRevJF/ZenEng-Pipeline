"""Writes songbook.md for 'The Luthier Who Could Not Hear' (song 76), full production, from out/song_record.pkl: every bar number, pitch
and chord read from the record. A musicians' document: no engine terms. Then the Word copy (pandoc, the songbook reference doc).
Built on song 52's songbook_p62.py."""
import pickle, collections, subprocess, bisect, os
H = os.path.dirname(os.path.abspath(__file__))
R = pickle.load(open(f"{H}/out/song_record.pkl", "rb"))
PN = ["C", "C♯", "D", "E♭", "E", "F", "F♯", "G", "G♯", "A", "B♭", "B"]
def nm(p): return f"{PN[p % 12]}{p // 12 - 1}"
def cn(c): return c.replace("#", "♯").replace("Bb", "B♭")
BARS = R["bars"]; BST = [b["start"] for b in BARS]
def barno(t): return bisect.bisect_right(BST, t)
def bchord(b): x = BARS[b]; return cn(x["chord"]) if x["chord"] == x["chord2"] else f"{cn(x['chord'])} {cn(x['chord2'])}"
by = collections.OrderedDict()
for n in R["lead"]: by.setdefault((n["sec"], n["line"]), []).append(n)
B0 = R["B0"]; NBS = dict(R["form"])
LOCK = {}; sec = None
for l in open(f"{H}/../lyric_locked.md"):
    l = l.rstrip("\n")
    if l.startswith("## "): sec = l[3:]; LOCK[sec] = []; continue
    if sec and l.strip(): LOCK[sec].append(l.strip())
def span(s): return f"{B0[s] + 1}–{B0[s] + NBS[s]}"
def line_bars(s, i): b0 = B0[s] + 2 * i; return b0, b0 + 2
def table(s):
    rows = ["| Bars | Chords | Line |", "|---|---|---|"]
    for i, w in enumerate(LOCK[s]):
        b0, b1 = line_bars(s, i); rows.append(f"| {b0 + 1}–{b1} | {' · '.join(bchord(b) for b in range(b0, b1))} | {w} |")
    return "\n".join(rows)
def sec_notes(s): return [n["midi"] for (s_, i), v in by.items() if s_ == s for n in v]
def rng(s): ps = sec_notes(s); return f"{nm(min(ps))}–{nm(max(ps))}"
def top_word(s):
    ns = [n for (s_, i), v in by.items() if s_ == s for n in v]; hi = max(n["midi"] for n in ns); n = next(n for n in ns if n["midi"] == hi)
    w = LOCK[s][n["line"]].split()
    return hi, n, n["line"]
def word_at(n):
    """the display word a note belongs to"""
    ns = by[(n["sec"], n["line"])]; disp = LOCK[n["sec"]][n["line"]].split(); k = -1
    for m in ns:
        if m["first"] and not m["hyph"] or m is n: pass
    # walk syllables: a word ends where hyph is False on a first note
    wi = 0
    for m in ns:
        if m is n: return disp[wi].strip(",.;:?!")
        if m["first"] and not m["hyph"]: wi += 1
    return disp[-1]
def first_note(s, i): return by[(s, i)][0]
def last_note(s, i): return by[(s, i)][-1]
def rng_(k): ps = [p for e in R["parts"][k] for p in e["p"]]; return f"{nm(min(ps))}–{nm(max(ps))}"
ps = [n["midi"] for n in R["lead"]]; vlo, vhi = nm(min(ps)), nm(max(ps))
mm, ss = int(R["seconds"] // 60), int(round(R["seconds"] % 60))
def mean(s): v = sec_notes(s); return sum(v) / len(v)
kept = R["colours"]["kept"]
def kept_in(s, c): return sum(v for k, v in kept.items() if k.startswith(s + "|") and k.endswith("|" + c))
def bars_with(s, c): return [b + 1 for b in range(B0[s], B0[s] + NBS[s]) if c in (BARS[b]["chord"], BARS[b]["chord2"])]
o = []; A = o.append
A('---\ntitle: "The Luthier Who Could Not Hear"\nsubtitle: "Songbook and production notes, full production"\nauthor: "Words and music: Jason Bryant"\n---\n')
A("*Words and music: Jason Bryant*\n")
A("# At a glance\n")
A("**What it's about.** A luthier born deaf makes violins he will never hear. He reads the wood's grain like print and watches the faces of the people who play his work: an arch brings stillness, a curve brings a tear. So he breaks the ratios on purpose and watches the faces come undone. Late one night he holds his best instrument to the lamp and sees that the old plans were found, not designed: the shape was in the sound. A girl stands in the cold under his window; he sets her hands on a fiddle and mimes the bow, and when she draws it he sees what faces do. On the last page of his notebook he writes one line, that the voice is real and the ratios hold true, and goes back to the bench at dawn, because the Singer needed hands to carry the song on. A parable, sung as if passed down.\n")
A(f"**How it goes.** A folk story ballad in 6/8 at a dotted quarter of 60: count it in two, flowing. Six verses and no chorus, like a story told at a fireside, so the build is in the band. One fingerpicked steel-string guitar to begin; a double bass at verse 2, a cello at verse 3. Verse 4 is a hush, piano and cello alone. Then the fiddle, the instrument he makes, takes the tune in an interlude. Verse 5 is the girl and the fiddle; a short turn lifts the song a whole step, and verse 6 is the fullest, with harmony on every line.\n")
A(f"**Form ({R['nbars']} bars, about {mm}:{ss:02d}).** Every sung line takes two bars of 6/8, twelve eighth notes.\n")
A("| Section | Bars | Chords | Who plays |\n|---|---|---|---|")
WHO = {"Intro": "guitar alone", "Verse 1": "guitar, voice", "Verse 2": "+ double bass", "Verse 3": "+ cello", "Verse 4": "hush: piano, cello", "Interlude": "fiddle with guitar, bass; piano",
       "Verse 5": "guitar, bass, piano; fiddle answers", "Turn": "everyone, strummed", "Verse 6": "everyone; harmony on every line", "Outro": "guitar, fiddle; the last chord"}
for s, nb in R["form"]:
    ch = " ".join(bchord(b) for b in range(B0[s], B0[s] + nb)) if s in ("Intro", "Turn", "Outro", "Interlude") else ("8-bar pattern twice" + ("" if s == "Verse 1" else ", coloured (see below)"))
    A(f"| {s} | {span(s)} | {ch} | {WHO[s]} |")
v6 = sec_notes("Verse 6"); v15 = [p for s in ("Verse 1", "Verse 2", "Verse 3", "Verse 4", "Verse 5") for p in sec_notes(s)]
A(f"\n**The singer.** An alto, {vlo} to {vhi}. Verses 1 to 5 sit {nm(min(v15))} to {nm(max(v15))}; verse 6, a whole step up, {nm(min(v6))} to {nm(max(v6))}. Every verse has its own rhythm, set to its own words: no two verses are sung alike, so learn each one.\n")
A("# Section by section\n")
A("Pitches are where the voice sounds. Bar numbers count from the first bar of the intro. Verse 1's chords (C major): two bars of C, then Em, Dm, Dm to G, C, F, Am to F; the same eight bars again.\n")
A(f"## Intro (bars {span('Intro')})\n\nThe steel-string guitar alone, fingerpicked in six: the bass note on each beat, the chord's upper notes between. {' · '.join(bchord(b) for b in range(B0['Intro'], B0['Intro'] + NBS['Intro']))}: the F over C and the Am to G give the voice its doorway.\n")
def verse_text(s, extra):
    hi, n, li = top_word(s); f0 = first_note(s, 0)
    if s not in ("Verse 1", "Verse 6"):
        return (f"\nVerse 1's tune, set again to these words, so the rhythm is this verse's own: it starts on {nm(f0['midi'])} in bar {barno(f0['on'])} and reaches {nm(hi)} on \"{word_at(n)}\" (bar {barno(n['on'])}). {extra}\n")
    return (f"\nRange {rng(s)}. \"{LOCK[s][0].split()[0]}\" starts on {nm(f0['midi'])} in bar {barno(f0['on'])}. The verse's highest note is {nm(hi)}, on \"{word_at(n)}\" (bar {barno(n['on'])}). "
            f"It ends on {nm(last_note(s, 7)['midi'])} over {cn(BARS[last_note(s, 7)['on'] // 36]['chord2'])}. {extra}\n")
A(f"## Verse 1 (bars {span('Verse 1')})\n"); A(table("Verse 1"))
A(verse_text("Verse 1", "Guitar and voice only, close and plain."))
A(f"## Verse 2 (bars {span('Verse 2')})\n"); A(table("Verse 2"))
A(verse_text("Verse 2", f"The double bass comes in: the root on the first beat, a step toward the next chord on the second. The guitar's picking now climbs and turns. Colour: C over E in bars {', '.join(map(str, bars_with('Verse 2', 'C/E')))}, the bass walking up through it."))
A(f"## Verse 3 (bars {span('Verse 3')})\n"); A(table("Verse 3"))
A(verse_text("Verse 3", f"\"So he broke the ratios\": the cello comes in on long notes, every other bar. The chords break their pattern too: E7 in place of Em in bars {', '.join(map(str, bars_with('Verse 3', 'E7')))}, the G sharp the first note outside the key; Dm7 and G7 where the tune allows."))
A(f"## Verse 4 (bars {span('Verse 4')})\n"); A(table("Verse 4"))
A(verse_text("Verse 4", f"The hush: the guitar and bass stop. Soft held piano chords and the cello, growing a little every four bars. Major sevenths (Cmaj7 in bars {', '.join(map(str, bars_with('Verse 4', 'Cmaj7')))}; Fmaj7) for the lamp-lit night. \"the shape was in the sound\" closes it."))
src4 = [n for n in R["lead"] if n["sec"] == "Verse 4" and n["line"] >= 4]
fid = [e for e in R["parts"]["fiddle"] if B0["Interlude"] * 36 <= e["on"] < B0["Verse 5"] * 36]
A(f"## Interlude (bars {span('Interlude')})\n\nThe fiddle, the instrument he makes, plays the tune of verse 4's last four lines an octave up ({nm(min(p for e in fid for p in e['p']))} to {nm(max(p for e in fid for p in e['p']))}), the sound he will never hear. Guitar and bass come back under it; the piano holds high chords from bar {B0['Interlude'] + 5}.\n")
A(f"## Verse 5 (bars {span('Verse 5')})\n"); A(table("Verse 5"))
ans = [e for e in R["parts"]["fiddle"] if B0["Verse 5"] * 36 <= e["on"] < B0["Turn"] * 36]
A(verse_text("Verse 5", f"Guitar, bass and soft piano on the beats. The fiddle answers at the end of each line ({len(ans)} notes in all), the line's last two notes an octave up: the girl's fiddle answering the story. The low harmony comes in on \"ooh\" for the last four lines."))
A(f"## Turn (bars {span('Turn')})\n\nTwo bars, strummed: A7sus4, then A7. The doorway into D major.\n")
A(f"## Verse 6 (bars {span('Verse 6')}, D major)\n"); A(table("Verse 6"))
lst = by[("Verse 6", 7)]
A(verse_text("Verse 6", f"Up a whole step, and the fullest the song gets: strummed guitar, piano on the beats, the bass, the cello's own line under the voice and the fiddle's long notes above it. The high harmony sings every word with the lead; the low harmony sings \"ooh\" under the last four lines. \"to carry the song on\" ends on {nm(lst[-1]['midi'])} and holds into the outro."))
A(f"## Outro (bars {span('Outro')}, D major)\n\nThe fiddle sings verse 6's last line once more, an octave up; the guitar picks on, softer each bar; the cello holds and falls away; the last bar a D chord, let ring.\n")
A("# For each player\n")
hh = R["harm_hi"]; hl = R["harm_lo"]
A(f"**Voice.** An alto, {vlo} to {vhi}. Tell it like a parable passed down: plain, unhurried, every word heard. The 6/8 should rock under the words; the stressed words fall on the two beats of the bar. Each verse has its own rhythm for its own words, so learn all six. Hold back in verse 4. Lift with the band in verse 6, and let the last \"on\" ring.\n")
A(f"**Harmony vocals.** Two parts. The high part ({nm(min(n['midi'] for n in hh))}–{nm(max(n['midi'] for n in hh))}) sings every word of verse 6 with the lead, a third to a sixth above, as a line of its own: it holds while the lead moves and moves against it. The low part ({nm(min(n['midi'] for n in hl))}–{nm(max(n['midi'] for n in hl))}) sings \"ooh\" in long notes under the last four lines of verses 5 and 6.\n")
A(f"**Acoustic guitar** ({rng_('guitar')}). Steel-string. Fingerpicked in six: in the intro and verse 1 the bass note on each beat with the chord between; from verse 2 the upper notes climb and turn. Out in verse 4. Back for the interlude. Strummed in verse 6, accents on the two beats. Softer each bar in the outro, then the last D.\n")
A(f"**Piano** ({rng_('piano')}). Held chords, very soft, in verse 4 (the hush); high held chords in the second half of the interlude; on the two beats, soft, in verse 5 and fuller in verse 6; the last chord.\n")
A(f"**Fiddle** ({rng_('fiddle')}). The instrument in the story. The interlude is the fiddle's: verse 4's last four lines, an octave up, sung on the strings. In verse 5, short answers at each line's end. In verse 6, long notes above the voice. In the outro, the last line's tune, then a held high note.\n")
A(f"**Cello** ({rng_('cello')}). In at verse 3, long notes every other bar. With the piano in verse 4. In verse 6 a line of its own under the voice, the chord's third or fifth, moving by small steps. The low D at the end.\n")
A(f"**Double bass** ({rng_('bass')}). In at verse 2: the root on the first beat, a step toward the next chord (or the second chord) on the second. Out in verse 4; back for the interlude.\n")
A("**Drums.** None. The guitar and the bass keep time.\n")
A("# Arrangement\n")
A("There is no chorus to come back to, so the arrangement is the chorus: each verse adds or takes away one thing, and the listener feels the story move. Verses 1 to 3 build one instrument at a time (guitar, then bass, then cello), and the chords start to bend in verse 3 when he breaks the ratios. Verse 4 takes the floor away, as he sits alone at the lamp. The fiddle's interlude is the turn of the song: the sound he cannot hear, played. Verse 5 brings the band back with the fiddle answering the girl, and the lift into D gives verse 6, the notebook's line and the return to the bench, the most light. The outro gives the last line to the fiddle.\n")
A("# Production notes\n")
A("## Lyric sheet with bar numbers\n")
A("| Bar | Line |\n|---|---|")
for (s, i), ns in by.items():
    b_ = line_bars(s, i)[0] + 1; f_ = barno(ns[0]["on"])
    A(f"| {b_}{f' (pickup in {f_})' if f_ < b_ else ''} | {LOCK[s][i]} |")
A('\n```{=openxml}\n<w:p><w:pPr><w:pStyle w:val="Heading2"/><w:pageBreakBefore/></w:pPr><w:r><w:t>Producer one-sheet</w:t></w:r></w:p>\n```\n')
A("**The emotional target.** Wonder that has made its peace with loss. A craftsman who cannot hear his own work, finding the music in what it does to people: told plainly, warm, never sentimental.\n")
A("**The three references.**\n")
A("- **Gordon Lightfoot, \"The Wreck of the Edmund Fitzgerald\"** (*Summertime Dream*, 1976): a story told verse after verse with no chorus. Take how the band, not a hook, carries a long narrative.\n- **Kate Rusby, \"The Blind Harper\"** (*Underneath the Stars*, 2003): a traditional tale sung in a plain, close English folk voice. Take the storyteller's voice.\n- **Jay Ungar, \"Ashokan Farewell\"** (Fiddle Fever, *Waltz of the Wind*): a fiddle lament in triple time. Take the fiddle's tone for the interlude.\n")
A("**The dynamic arc.**\n")
A("| Section | Bars | Level | What changes |\n|---|---|---|---|")
for lab, s1, lv, wh in (("Intro, verse 1", "Verse 1", "pp", "one guitar and the voice"), ("Verse 2", "Verse 2", "p", "double bass in"), ("Verse 3", "Verse 3", "mp", "cello in; E7 and the colours"),
                        ("Verse 4", "Verse 4", "pp", "hush: guitar and bass out; piano and cello"), ("Interlude", "Interlude", "mp", "the fiddle takes the tune"),
                        ("Verse 5", "Verse 5", "mp", "band back; fiddle answers; ooh"), ("Turn", "Turn", "mf", "A7sus4, A7: the lift"), ("Verse 6", "Verse 6", "mf+", "D major; everyone; harmony on every line"),
                        ("Outro", "Outro", "p to pp", "fiddle and guitar; the last D rings")):
    sp_ = f"1–{B0['Verse 1'] + NBS['Verse 1']}" if s1 == "Verse 1" else span(s1)
    A(f"| {lab} | {sp_} | {lv} | {wh} |")
A(f"\n**The non-negotiables.** The 6/8 felt in two, flowing. No drums. Each verse sung to its own rhythm. Verse 4 without guitar or bass. The fiddle's interlude. The lift to D at bar {B0['Verse 6'] + 1}. Harmony only in verses 5 and 6. Nothing louder than verse 6.\n")
A("**The mix priorities.** The voice in front, dry enough to hear every word. Guitar centre-left, fiddle right, cello left under it, bass low and round, piano soft behind. Room sound on piano and cello in verse 4. The fiddle's answers in verse 5 live in the gaps: never over a word.\n")
A('\n```{=openxml}\n<w:p><w:pPr><w:pStyle w:val="Heading2"/><w:pageBreakBefore/></w:pPr><w:r><w:t>Production brief</w:t></w:r></w:p>\n```\n')
A("*The song.* A deaf luthier learns from his players' faces what his instruments do, finds that the shape was in the sound, and keeps working for the Singer who needs hands.\n")
A("*References* (checked by search):\n")
A("- **Gordon Lightfoot, \"The Wreck of the Edmund Fitzgerald.\"** Released in August 1976 on *Summertime Dream*; it reached number 1 in Canada and number 2 on the Billboard Hot 100. It has no chorus: it tells the story verse after verse, with instrumental breaks between.\n- **Kate Rusby, \"The Blind Harper.\"** On *Underneath the Stars*, her fourth studio album (Pure Records, 11 August 2003, produced by John McCusker); credited Nic Jones/Traditional. Rusby has called it her favourite traditional song.\n- **Jay Ungar, \"Ashokan Farewell.\"** A waltz composed in 1982 in the style of a Scottish lament, first recorded by Fiddle Fever on *Waltz of the Wind*, and the theme of Ken Burns's *The Civil War* (1990).\n")
A("*Non-negotiables.* As on the one-sheet.\n")
A("## Session notes\n")
A(f"- **Tempo and click.** Dotted quarter = 60 (quarter = 90), 6/8 throughout; click on the dotted quarters, two a bar. The last bar rings free.\n- **Keys.** C major to bar {B0['Verse 6'] - 2}; the turn (bars {span('Turn')}) on A7sus4 and A7; D major from bar {B0['Verse 6'] + 1} to the end.\n- **Chords per bar.** One or two chords a bar (two split it a beat each), as in the section tables and the number chart.\n- **Range.** Voice {vlo}–{vhi}; harmony high {nm(min(n['midi'] for n in hh))}–{nm(max(n['midi'] for n in hh))}, low {nm(min(n['midi'] for n in hl))}–{nm(max(n['midi'] for n in hl))}.\n- **Tracking.** Guitar and voice together first, for the feel of the telling; then bass, cello, piano, fiddle; harmonies last. The fiddle's interlude and verse 5 answers as one pass.\n- **Blend and panning.** As in the mix priorities. Keep the room on the strings; the voice dry.\n")
A("## Score and parts\n")
A("- Lead sheet: voice, words and chord symbols (PDF).\n- Full score: every part on one set of systems (PDF).\n- Parts: harmony vocals (high, low), acoustic guitar, piano, fiddle, cello and double bass (PDF).\n- Number chart (PDF).\n")
open(f"{H}/songbook.md", "w").write("\n".join(o) + "\n")
subprocess.run(["pandoc", f"{H}/songbook.md", "--reference-doc=/home/claude/carol/songbook/ref.docx", "-o", f"{H}/out/The Luthier Who Could Not Hear (full production) - songbook.docx"], check=True)
print("ok", len(o), "blocks,", len("\n".join(o)), "chars,", sum(1 for _ in "\n".join(o).split("\n")), "lines")
