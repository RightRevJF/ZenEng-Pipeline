import sys, json, copy, random, re
sys.path.insert(0, '/home/claude/zeneng-pipeline/studies/equations_engine'); sys.path.insert(0, '/home/claude/zeneng-pipeline/studies/yardstick'); sys.path.insert(0, '/home/claude/wt_formulas/reports/formulas/code')
import adapter as A, path_test as PT, equations_join_nobar as EJ
NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
def tr(sym, k):
    m = re.match(r"^([A-G][#b]?)(.*)$", sym); pc = A._root_pc(sym); return NAMES[(pc + k) % 12] + m.group(2)
SH = {75: {'Verse 3': -2, 'Verse 4': -2, 'Turn': -2, 'Verse 5': -4, 'Outro': -4}, 70: {'Chorus 4': -2, 'Outro': -2}}
F = {75: 'p85/lyric75.design2', 70: 'p80/lyric70.design2'}
def S(s): t = copy.deepcopy(s); t['sections'] = t['sections'][::-1]; return t
for s in (75, 70):
    rec = json.load(open(f'/home/claude/zeneng-pipeline/songs/{F[s]}.song.json')); pk = json.load(open(f'/home/claude/work_cmp/picks/s{s}.json')); rec['melody']['notes'] = pk['notes']
    un = copy.deepcopy(rec)
    for n in un['melody']['notes']: n['midi'] += SH[s].get(n['sec'], 0)
    for k, v in un['chords'].items(): un['chords'][k] = [tr(c, SH[s].get(k, 0)) for c in v]
    for name, r in (('as written', rec), ('lifts undone', un)):
        song, info = A.song_of(r, eighths=True, mode=True); q = EJ.P(song)
        dm = sum(EJ.P(PT.damage(song, random.Random(500 + k))) < q for k in range(5))
        print(s, name, 'Q %.4f' % q, 'backwards %.3f' % (EJ.P(PT.backwards(song)) / q), 'sections reversed %.3f' % (EJ.P(S(song)) / q), 'damage lower on %d/5' % dm, 'roots off scale', info['chord_roots_off_the_major_scale'], flush=True)
