import sys, json, copy, re
sys.path.insert(0, '/home/claude/zeneng-pipeline/studies/equations_engine'); sys.path.insert(0, '/home/claude/wt_formulas/reports/formulas/code')
import adapter as A
from equations_explain import explain
NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
def tr(sym, k): m = re.match(r"^([A-G][#b]?)(.*)$", sym); return NAMES[(A._root_pc(sym) + k) % 12] + m.group(2)
F = {75: 'p85/lyric75.design2', 76: 'p86/lyric76.design2', 79: 'p89/lyric79.design3'}
def S(s): t = copy.deepcopy(s); t['sections'] = t['sections'][::-1]; return t
def L(s):
    t = copy.deepcopy(s)
    for x in t['sections']: x['lines'] = x['lines'][::-1]; x['chords'] = x['chords'][::-1]
    return t
def load(s, unlift=False):
    rec = json.load(open(f'/home/claude/zeneng-pipeline/songs/{F[s]}.song.json')); rec['melody']['notes'] = json.load(open(f'/home/claude/work_cmp/picks/s{s}.json'))['notes']
    if unlift:
        sh = {'Verse 3': -2, 'Verse 4': -2, 'Turn': -2, 'Verse 5': -4, 'Outro': -4}
        for n in rec['melody']['notes']: n['midi'] += sh.get(n['sec'], 0)
        for k, v in rec['chords'].items(): rec['chords'][k] = [tr(c, sh.get(k, 0)) for c in v]
    return A.song_of(rec, eighths=True, mode=True)[0]
for title, song in (('75 as written (one key passed; it lifts twice)', load(75)), ('75 sections reversed', S(load(75))), ('75 key lifts undone', load(75, True)), ('75 key lifts undone, sections reversed', S(load(75, True))), ('75 key lifts undone, lines reversed inside sections', L(load(75, True))),
                    ('76 as written', load(76)), ('76 lines reversed inside sections', L(load(76))), ('79 as written', load(79)), ('79 lines reversed inside sections', L(load(79)))):
    print('=====', title); print(explain(song), flush=True)
