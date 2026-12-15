"""Writes studies/ears_to_notes/P1/PLACES_design_route.json (songwriting session, 15 Dec 2026, the maintainer's 08:55 ask).
Every place where a design-route build was set aside and another kept, songs 65 to 78. Only the writer's own choices count as his;
the session's are listed apart. Paths are repo-relative records the print chain reads."""
import json, os
R = 'songs'
os.chdir(os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')))
def rec(p): 
    assert os.path.exists(p), p
    return p
W = []   # the writer's
S = []   # the session's
W.append(dict(id='DR-W1', song=65, folder='songs/p75', p1_pair='24 (already in INDEX.md; listed here for completeness)',
  set_aside=rec(f'{R}/p75/lyric65.design4.song.json'), kept=rec(f'{R}/p75/lyric65.design5.song.json'),
  place=dict(sections=['Chorus 1','Chorus 2','Chorus 3','Bridge','Tag'], lines='the 17 lines the backing singers answer; the last stressed syllable of each'),
  why_place='the lead clipped short so the singers can answer (build 4) against the lead holding its last word under the answers (build 5); same onsets and pitches',
  chose='the writer', writer_words='"A" (12 Dec 11:31 ET), to "A she holds her last word and the singers answer over it (Recommended); B keep it as it is; C move on"',
  how_chosen='from the printed score and the plan, not by ear from a rendering; the session\'s recommendation taken',
  kind='a held line end against a clipped one', status='both records exist'))
W.append(dict(id='DR-W2', song=67, folder='songs/p77',
  set_aside=rec(f'{R}/p77/lyric67.design6.song.json'), kept=rec(f'{R}/p77/lyric67.design7.song.json'),
  also_set_aside=dict(record=rec(f'{R}/p77/lyric67.design4.song.json'), as_option='C "Keep answers, shorter ends: back to the earlier build"'),
  place=dict(sections=['Verse 2','Verse 3'], lines='the piano part only; the melody is identical (same fingerprint)'),
  why_place='the piano absent until Chorus 2 (build 6, option B) against soft piano chords on beats 1 and 3 under the held line ends (build 7, option A); option C was the clipped-ends build with the piano answering in the gaps',
  chose='the writer', writer_words='"A" (10 Dec 18:55 ET)',
  how_chosen='from a described choice, not by ear; the session\'s recommendation taken',
  kind='(texture) a part entering as written in the design against held line ends; and, through option C, held ends against clipped ends with answers', status='both records exist (build 4 too)'))
S += [
 dict(id='DR-S1', song=65, set_aside=rec(f'{R}/p75/lyric65.design1.song.json'), kept=rec(f'{R}/p75/lyric65.design2.song.json'),
  place=dict(sections=['Chorus 1','Chorus 2','Chorus 3'], lines='lines 1 to 4; every note at 69'),
  why_place='"hold" on 69 not alone: the chorus cap was the pin\'s own pitch, so "-er" of "together", "I\'m" and "before" reached 69 too; build 2 capped the chorus at 67',
  chose='the session (a fault in its own design file)', kind='a key word not alone at the top'),
 dict(id='DR-S2', song=65, set_aside=rec(f'{R}/p75/lyric65.design2.song.json'), kept=rec(f'{R}/p75/lyric65.design3.song.json'),
  place=dict(sections=['Chorus 1','Chorus 2','Chorus 3','Bridge','Tag'], lines='the backing singers\' answers'),
  why_place='the answers fired 1 of 17 (build 1) and were still short in build 2; rebuilt at the same design once the engine wrote them',
  chose='the session', kind='(texture) answers missing against answers present'),
 dict(id='DR-S3', song=65, set_aside=rec(f'{R}/p75/lyric65.design3.song.json'), kept=rec(f'{R}/p75/lyric65.design4.song.json'),
  place=dict(sections=['Chorus 1','Chorus 2','Chorus 3','Bridge','Tag'], lines='7 of the 34 answer notes'),
  why_place='the keep-out-of-the-voice step moved answer notes an octave or more down, some to B2, out of a backing group\'s voices; mended in the engine',
  chose='the session (found at the printing step)', kind='(texture) a part pushed out of its singers\' range'),
 dict(id='DR-S4', song=67, set_aside=rec(f'{R}/p77/lyric67.design.song.json'), kept=rec(f'{R}/p77/lyric67.design2.song.json'),
  place=dict(sections=['Bridge','Verse 1','all'], lines='the summit "o-" of "opened" (raised past the voice); Verse 1 line 7 ("I-85" sung as "I"); the verse guitar figure'),
  why_place='engine and design faults found in build 1 (READING_build1.md); several things change at once, so this is a weak pair',
  chose='the session', kind='mixed: summit raised past the voice; a word lost; verse density above the chorus'),
 dict(id='DR-S5', song=67, set_aside=rec(f'{R}/p77/lyric67.design3.song.json'), kept=rec(f'{R}/p77/lyric67.design4.song.json'),
  also_set_aside=rec(f'{R}/p77/lyric67.design2.song.json'),
  place=dict(sections=['Bridge'], lines='"because it opened me": the summit on "o-"'),
  why_place='builds 2 and 3 raised the pinned summit to 66 over a rival at its own pitch; build 4 (749.286b) holds it at 62, alone',
  chose='the session', kind='the design\'s peak missed against met'),
 dict(id='DR-S6', song=67, set_aside=rec(f'{R}/p77/lyric67.design4.song.json'), kept=rec(f'{R}/p77/lyric67.design6.song.json'),
  also_set_aside=rec(f'{R}/p77/lyric67.design5.song.json'),
  place=dict(sections=['all'], lines='every line end'),
  why_place='line ends clipped (LINE_END_HOLD 0.196) against held by the 4/4 rhythm bundle (build 6, at the rated songs\' floor); the melody is redrawn, so not note-for-note',
  chose='the session (recommended to the maintainer, who ruled the mend)', kind='a held line end against a clipped one'),
 dict(id='DR-S7', song=69, set_aside=rec(f'{R}/p79/lyric69.design1.song.json'), kept=rec(f'{R}/p79/lyric69.design2.song.json'),
  place=dict(sections=['the choruses'], lines='the harmonica\'s answers: 20 of 30 notes'),
  why_place='the answers started under his held note and were pushed below him; build 2 starts them after his line, as design 6 said',
  chose='the session (the design\'s own words named the kept side)', kind='(texture) an answer under the voice against after it'),
 dict(id='DR-S8', song=70, set_aside=rec(f'{R}/p80/lyric70.design1.song.json'), kept=rec(f'{R}/p80/lyric70.design2.song.json'),
  place=dict(sections=['the crowd\'s choruses'], lines='the crowd part (sing job): every note'),
  why_place='the crowd\'s octave-below copy of her line rewritten to the next chord tone (her "stran-" B4 sung as G3; range down to E2); build 2 exempts the sing job',
  chose='the session', kind='(texture) a doubling rewritten against kept'),
 dict(id='DR-S9', song=73, set_aside=rec(f'{R}/p83/lyric73.design1.song.json'), kept=rec(f'{R}/p83/lyric73.design2.song.json'),
  place=dict(sections=['Verse 1 to Verse 5'], lines='line 8, "remembers"'),
  why_place='every verse ended on D4 over A minor, a suspended fourth, hanging five times; build 2 pins "remembers" to come home on 60',
  chose='the session (design 1\'s own words, "falls away from it to rest", named the kept side)', kind='a line end that does not rest'),
 dict(id='DR-S10', song=74, set_aside=rec(f'{R}/p84/lyric74.design1.song.json'), kept=rec(f'{R}/p84/lyric74.design2.song.json'),
  place=dict(sections=['Bridge'], lines='every line\'s top; the last line "and never says a word"'),
  why_place='the bridge\'s line tops 62, 57, 59, 57, 66, 64 (no climb) against pins that climb a line at a time and let the last line fall soft',
  chose='the session (design 4\'s own words named the kept side)', kind='a section that goes nowhere against one that climbs'),
 dict(id='DR-S11', song=75, set_aside=rec(f'{R}/p85/lyric75.design1.song.json'), kept=rec(f'{R}/p85/lyric75.design2.song.json'),
  place=dict(sections=['all'], lines='every line end'),
  why_place='clipped line ends (LINE_END_HOLD 0.114) against held (line_ends "hold", 749.319: 0.977)',
  chose='the session', kind='a held line end against a clipped one'),
 dict(id='DR-S12', song=77, set_aside=rec(f'{R}/p87/lyric77.design1.song.json'), kept=rec(f'{R}/p87/lyric77.design2.song.json'),
  place=dict(sections=['all'], lines='the acoustic guitar\'s strum only; the tune is unchanged'),
  why_place='four strums of six eighths (3.8 attacks a bar) against a rolling six, as design 3 named',
  chose='the session (a fault in its own design file)', kind='(texture) bed density'),
 dict(id='DR-S13', song=78, set_aside=rec(f'{R}/p88/lyric78.design1.song.json'), kept=rec(f'{R}/p88/lyric78.design2.song.json'),
  place=dict(sections=['all'], lines='the acoustic guitar\'s strum only; the tune is unchanged'),
  why_place='as DR-S12: a jig strums every eighth',
  chose='the session (a fault in its own design file)', kind='(texture) bed density'),
]

# ---- bars (judging research's P1_ADMISSION.md, 10:17): each side at its own bars, read from the records ----
import sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'framework', 'order_harmony')); import oh_measures as O
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
def rec_(p):
    r = O.load(os.path.join(ROOT, p))
    return O.Rec(r, None if 'key' in r else 'A')  # only song 67's build 1 lacks a key (READING_build1.md fault 5); A major by design 5
def raw(p): return json.load(open(os.path.join(ROOT, p)))
def lines_of(R):
    d = collections.OrderedDict()
    for n in R.notes: d.setdefault((n['sec'], n['line'] + 1), []).append(n)
    return d
def spans(R, L):
    ks = list(L); out = {}
    for i, k in enumerate(ks):
        a = L[k][0]['on']; b = L[ks[i+1]][0]['on'] if i + 1 < len(ks) else 10**9
        out[k] = (a, b)
    return out
def mel(ns): return [(n['on'], n['dur'], n['midi']) for n in ns]
def ev(part, a, b): return sorted((e['on'], e['dur'], tuple(e['p'])) for e in part if a <= e['on'] < b)
def bar1(R, t): return R.bar_of(t) + 1
TEMPO = {65: 116, 67: 70, 69: 90, 70: 150, 73: 75, 74: None, 75: None, 77: 99, 78: 108}
VOICE = {65: 'alto', 67: 'baritone', 69: 'baritone', 70: 'alto', 73: 'alto', 74: 'tenor', 75: 'tenor', 77: 'alto', 78: 'baritone'}
PART = {'DR-W2': 'piano', 'DR-S2': 'backing singers', 'DR-S3': 'backing singers', 'DR-S7': 'harmonica', 'DR-S8': 'crowd singers', 'DR-S12': 'acoustic guitar', 'DR-S13': 'acoustic guitar'}
SECS = {'DR-W2': ('Verse 2', 'Verse 3'), 'DR-S1': ('Chorus',), 'DR-S5': ('Bridge',), 'DR-S9': ('Verse',), 'DR-S10': ('Bridge',)}
def keep_line(eid, k, nsA, nsB):
    ns = (nsA or []) + (nsB or [])
    if eid == 'DR-S1': return any(n['midi'] == 69 for n in ns)
    if eid == 'DR-S4': return (k[0] == 'Verse 1' and k[1] == 7) or (k[0] == 'Bridge' and any('o' == n['text'][:1].lower() and 'open' in ' '.join(m['text'] for m in ns) for n in ns))
    if eid == 'DR-S5': return 'open' in ' '.join(n['text'] for n in ns).lower()
    if eid == 'DR-S9': return k[1] == 8
    return True
def fill(e):
    A, B = rec_(e['set_aside']), rec_(e['kept']); ra, rb = raw(e['set_aside']), raw(e['kept'])
    LA, LB = lines_of(A), lines_of(B); SA, SB = spans(A, LA), spans(B, LB)
    part = PART.get(e['id']); secs = SECS.get(e['id'])
    out = []; outside = []
    for k in list(dict.fromkeys(list(LA) + list(LB))):
        nA, nB = LA.get(k), LB.get(k)
        if part:
            dA = ev(ra['parts'].get(part, []), *SA[k]) if k in SA else None
            dB = ev(rb['parts'].get(part, []), *SB[k]) if k in SB else None
            diff = dA != dB
        else:
            diff = (mel(nA) if nA else None) != (mel(nB) if nB else None)
        inplace = (secs is None or any(k[0].startswith(s) for s in secs)) and keep_line(e['id'], k, nA, nB)
        if diff and inplace:
            out.append(dict(section=k[0], line=k[1], bars_set_aside=[bar1(A, nA[0]['on']), bar1(A, nA[-1]['on'])] if nA else None,
                            bars_kept=[bar1(B, nB[0]['on']), bar1(B, nB[-1]['on'])] if nB else None,
                            words=' '.join(dict.fromkeys(n['text'] for n in (nB or nA)))))
        elif diff: outside.append(f'{k[0]} {k[1]}')
    # part events outside any sung line (intros, breaks, outros)
    if part:
        def loose(R, r, S):
            return sorted((e2['on'], e2['dur'], tuple(e2['p'])) for e2 in r['parts'].get(part, []) if not any(a <= e2['on'] < b for a, b in S.values()) or e2['on'] < min(a for a, b in S.values()))
        lA, lB = loose(A, ra, SA), loose(B, rb, SB)
        if lA != lB:
            bs = [x[0] for x in (set(lA) ^ set(lB))]
            out.append(dict(section='(no sung line)', line=None, bars_set_aside=[bar1(A, min(bs)), bar1(A, max(bs))], bars_kept=[bar1(B, min(bs)), bar1(B, max(bs))], words='', note='the part differs where nobody sings'))
    mel_other = [f'{k[0]} {k[1]}' for k in dict.fromkeys(list(LA) + list(LB)) if (mel(LA[k]) if k in LA else None) != (mel(LB[k]) if k in LB else None)] if part else []
    other_parts = sorted(p for p in set(ra['parts']) | set(rb['parts']) if p != part and ra['parts'].get(p) != rb['parts'].get(p))
    e['lines'] = out
    e['part'] = part or 'the sung melody'
    e['differs_outside_place'] = dict(lines=outside, melody_lines_if_part_place=mel_other, other_parts=other_parts)
    e['tempo_quarter'] = TEMPO.get(e['song']) or (ra.get('tempo') or [{}])[0].get('quarter')
    e['voice'] = VOICE[e['song']]
for e in W + S: fill(e)

out = dict(
  about='Design-route songs 65 to 78 (ten songs: 65, 67, 69, 70, 72, 73, 74, 75, 77, 78): every place a build was set aside and another kept. Song 72 had one build and adds nothing. The design answers themselves (A, B or C before any notes) are choices among descriptions, not between two sets of notes, and are not listed.',
  counting_rule='Only "writer" entries count as the writer\'s ear. Both writer entries took the session\'s recommendation and were chosen from a description or a score, not by ear. Session entries are the session\'s reading of its own builds against the writer\'s design.',
  written_by='songwriting session, 15 Dec 2026 (maintainer 08:55)',
  writer=W, session=S)
json.dump(out, open(os.path.join(HERE, 'PLACES_design_route.json'),'w'), indent=1)
for e in W + S: print(e['id'], e['song'], e['part'], len(e['lines']), 'lines;', 'outside:', len(e['differs_outside_place']['lines']), e['differs_outside_place']['other_parts'][:4], '| mel', len(e['differs_outside_place']['melody_lines_if_part_place']))
print(len(W), len(S))
