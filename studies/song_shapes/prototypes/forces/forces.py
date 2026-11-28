"""Melody-as-motion: Larson-style force features and motion trajectories from notes alone.

Rerun:  python3 /home/claude/shape_sims/forces/forces.py            (all steps, ~5 min)
        python3 /home/claude/shape_sims/forces/forces.py --quick    (fewer songs)
Outputs go to /home/claude/shape_sims/forces/out/.

Data: music21's bundled corpus only (no download). Essen subsets: altdeu10, erk10,
boehme10, kinder0 (German), han1 (Chinese, Han). Bach chorale sopranos for the trajectory demo.
Essen licence: unclear; music21's copy is for non-commercial research use (licence unconfirmed).

Everything computed here is OUR INFERENCE (our own definitions and counts), not a published figure.
"""
import sys, os, json, math, random
import numpy as np
from music21 import corpus, key as m21key

OUT = '/home/claude/shape_sims/forces/out'
os.makedirs(OUT, exist_ok=True)
SEC_PER_QUARTER = 0.6          # design: felt beat ~0.6 s (world-music SUMMARY finding 4); Essen has no tempo
QUICK = '--quick' in sys.argv
rng = random.Random(7)

# ---------------------------------------------------------------- melody extraction
def melody_from_score(sc, part_index=0):
    """Return list of dicts (midi, onset_q, dur_q, bar) for the top line of part `part_index`."""
    sc = sc.stripTies()
    part = sc.parts[part_index] if len(sc.parts) else sc
    notes = []
    for n in part.recurse().notes:
        if n.duration.quarterLength == 0:
            continue
        p = max(n.pitches, key=lambda x: x.midi) if n.isChord else n.pitch
        notes.append(dict(midi=p.midi, on=float(n.getOffsetInHierarchy(part)),
                          dur=float(n.duration.quarterLength), bar=n.measureNumber))
    notes.sort(key=lambda d: d['on'])
    return notes

# ---------------------------------------------------------------- stability
MAJOR = [0, 2, 4, 5, 7, 9, 11]
MINOR = [0, 2, 3, 5, 7, 8, 10, 11]   # natural minor + raised 7th counted as diatonic

def tonal_stability(notes):
    """Lerdahl anchoring strengths, tonic = final note: 4 tonic, 3 triad 3rd/5th, 2 scale, 1 chromatic."""
    tonic = notes[-1]['midi'] % 12
    dur = np.zeros(12)
    for d in notes:
        dur[d['midi'] % 12] += d['dur']
    mode = 'major' if dur[(tonic + 4) % 12] >= dur[(tonic + 3) % 12] else 'minor'
    scale = MAJOR if mode == 'major' else MINOR
    third = 4 if mode == 'major' else 3
    s = np.ones(12)
    for iv in scale:
        s[(tonic + iv) % 12] = 2
    s[(tonic + third) % 12] = 3
    s[(tonic + 7) % 12] = 3
    s[tonic] = 4
    return s, tonic, mode

def duration_stability(notes):
    """Culture-neutral variant: stability from time-on-tone (duration share), tonic = final, forced to 4."""
    tonic = notes[-1]['midi'] % 12
    dur = np.zeros(12)
    for d in notes:
        dur[d['midi'] % 12] += d['dur']
    share = dur / dur.max()
    s = 1 + 3 * share          # 1..4
    s[tonic] = 4
    return s, tonic, None

# ---------------------------------------------------------------- forces at one note
def nearest_goal(p, s, ok):
    """Nearest pitch above and below p (semitones away, any octave) whose stability passes ok(s_goal)."""
    up = dn = None
    for d in range(1, 13):
        if up is None and ok(s[(p + d) % 12]):
            up = d
        if dn is None and ok(s[(p - d) % 12]):
            dn = d
    return up, dn

def force_features(notes, s, variant, ref=None):
    P = np.array([d['midi'] for d in notes], float)
    ref = P[-1] if ref is None else ref                       # reference platform: the closing tonic, in its own register
    med = np.median(P)
    rows = []
    for k in range(1, len(P) - 1):
        p = int(P[k]); sk = s[p % 12]
        h = P[k] - ref
        G = -h / 12.0 if h > 0 else 0.0                 # gravity: pull down toward platform, grows with height
        SPR = -(P[k] - med) / 12.0                      # regression-to-the-mean spring (Huron/von Hippel); uses whole-song median (look-ahead)
        SPRc = -(P[k] - P[:k + 1].mean()) / 12.0        # causal spring: mean of the notes heard so far
        if variant == 'tonal':
            ok = (lambda sg: sg >= 3) if sk < 3 else None   # goals: triad tones; triad tones feel no magnetism
        else:
            ok = (lambda sg, sk=sk: sg > sk + 0.5) if sk < 3.5 else None
        if ok is None:
            M = ML = 0.0
        else:
            up, dn = nearest_goal(p, s, ok)
            # Larson: M = 1/d_to^2 - 1/d_from^2, signed toward the nearer goal; here + = upward
            M = (1.0 / up**2 if up else 0) - (1.0 / dn**2 if dn else 0)
            # Lerdahl attraction: (s_goal/s_cur) / d^2 for each neighbour goal, net upward
            aU = (s[(p + up) % 12] / sk) / up**2 if up else 0
            aD = (s[(p - dn) % 12] / sk) / dn**2 if dn else 0
            ML = aU - aD
        prev = P[k] - P[k - 1]
        I = float(np.sign(prev))                        # inertia: continue last direction
        PSR = -float(np.sign(prev)) if abs(prev) >= 5 else 0.0   # post-skip reversal after >= 5 semitones
        nxt = P[k + 1] - P[k]
        rows.append(dict(G=G, SPR=SPR, SPRc=SPRc, M=M, ML=ML, I=I, PSR=PSR, prev=prev, y=float(np.sign(nxt)),
                         h=h, med_dev=P[k] - med, s=sk))
    return rows

# ---------------------------------------------------------------- corpus
def load_essen(fname, maxn):
    op = corpus.parse('essenFolksong/' + fname)
    out = []
    for sc in op.scores[:maxn]:
        try:
            m = melody_from_score(sc)
        except Exception:
            continue
        if len(m) >= 12:
            out.append(m)
    return out

def surrogate_shuffle(notes):
    """Within-song interval shuffle (keeps interval multiset and durations; destroys order)."""
    P = [d['midi'] for d in notes]
    iv = [P[i + 1] - P[i] for i in range(len(P) - 1)]
    rng.shuffle(iv)
    Q = [P[0]]
    for x in iv:
        Q.append(Q[-1] + x)
    return [dict(d, midi=q) for d, q in zip(notes, Q)]

def surrogate_retro(notes):
    """Retrograde: same notes, time reversed (keeps stability set; final becomes the first note)."""
    r = list(reversed(notes))
    return [dict(d, midi=x['midi']) for d, x in zip(notes, r)]

# ---------------------------------------------------------------- model comparison
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold

MODELS = {
    'majority (always down)': [],
    'gravity G': ['G'],
    'spring to median SPR': ['SPR'],
    'magnetism M (Larson)': ['M'],
    'attraction ML (Lerdahl)': ['ML'],
    'inertia I': ['I'],
    'post-skip reversal PSR': ['PSR'],
    'Larson G+M+I': ['G', 'M', 'I'],
    'G+M+I+PSR': ['G', 'M', 'I', 'PSR'],
    'SPR+M+I+PSR': ['SPR', 'M', 'I', 'PSR'],
    'all six': ['G', 'SPR', 'M', 'ML', 'I', 'PSR'],
    'causal spring SPRc': ['SPRc'],
    'causal SPRc+M+I+PSR': ['SPRc', 'M', 'I', 'PSR'],
    'causal SPRc+I+PSR (no tonal term)': ['SPRc', 'I', 'PSR'],
}

def evaluate(songs, stab_fn, variant, label, stab_songs=None):
    X, y, g = [], [], []
    for si, m in enumerate(songs):
        s, _, _ = stab_fn(stab_songs[si] if stab_songs else m)   # surrogates keep the original song's stability
        for r in force_features(m, s, variant, ref=(stab_songs[si][-1]['midi'] if stab_songs else None)):
            if r['y'] == 0:
                continue                     # repeats excluded: binary up/down prediction
            X.append(r); y.append(1 if r['y'] > 0 else 0); g.append(si)
    y = np.array(y); g = np.array(g)
    res = {'label': label, 'n_moves': int(len(y)), 'n_songs': len(songs), 'p_down': float(1 - y.mean())}
    gkf = GroupKFold(n_splits=5)
    for name, feats in MODELS.items():
        if not feats:
            res[name] = {'acc': float(max(y.mean(), 1 - y.mean()))}
            continue
        A = np.array([[r[f] for f in feats] for r in X])
        accs, lls = [], []
        for tr, te in gkf.split(A, y, g):
            clf = LogisticRegression(max_iter=1000).fit(A[tr], y[tr])
            pr = clf.predict_proba(A[te])[:, 1]
            accs.append(((pr > 0.5) == y[te]).mean())
            lls.append(-np.mean(y[te] * np.log(pr + 1e-12) + (1 - y[te]) * np.log(1 - pr + 1e-12)))
        clf = LogisticRegression(max_iter=1000).fit((A - A.mean(0)) / (A.std(0) + 1e-12), y)
        res[name] = {'acc': float(np.mean(accs)), 'logloss': float(np.mean(lls)),
                     'std_coef': dict(zip(feats, [round(float(c), 3) for c in clf.coef_[0]]))}
    return res

def vonhippel(songs):
    """Leaps >= 3 semitones classified by the song median (von Hippel & Huron 2000 logic)."""
    cnt = {}
    for m in songs:
        P = np.array([d['midi'] for d in m], float); med = np.median(P)
        for k in range(1, len(P) - 1):
            a, b, c = P[k - 1], P[k], P[k + 1]
            if abs(b - a) < 3 or c == b:
                continue
            up = b > a
            if (a - med) * (b - med) < 0:
                cls = 'crossing'
            elif b == med:
                cls = 'landing'
            elif abs(b - med) > abs(a - med):
                cls = 'departing'
            else:
                cls = 'approaching'
            rev = (c < b) if up else (c > b)
            d = cnt.setdefault(cls, [0, 0]); d[0] += 1; d[1] += int(rev)
    return {k: {'n': v[0], 'reversal_rate': round(v[1] / v[0], 3)} for k, v in cnt.items()}

# ---------------------------------------------------------------- trajectory (the "shape")
def trajectory(notes, s, tau=4.0, a=1.0, b=1.0):
    """Per-note and per-bar motion quantities. Time in seconds at SEC_PER_QUARTER."""
    P = np.array([d['midi'] for d in notes], float)
    t = np.array([d['on'] for d in notes]) * SEC_PER_QUARTER
    dur = np.array([d['dur'] for d in notes]) * SEC_PER_QUARTER
    ref = P[-1]
    h = (P - ref) / 12.0                                        # height in octaves above the closing tonic
    UM = np.array([(4 - s[int(p) % 12]) / 3.0 for p in P])      # tonal (magnetic) potential: 0 tonic .. 1 chromatic
    U = a * np.maximum(h, 0) + b * UM                           # total potential (design weights a=b=1)
    v = np.zeros_like(P)
    v[:-1] = np.diff(P) / np.maximum(np.diff(t), 1e-6)          # semitones/s of the outgoing move
    KE = 0.5 * (v / 12.0) ** 2                                  # kinetic term in (octaves/s)^2 / 2, unit mass
    # stored tension: leaky integral of potential over time (tau seconds), sampled at note ends
    S = np.zeros_like(P); acc = U[0] * tau          # start at the first note's potential (no start-up ramp)
    for k in range(len(P)):
        dt = dur[k]
        acc = acc * math.exp(-dt / tau) + U[k] * tau * (1 - math.exp(-dt / tau))
        S[k] = acc / tau
    bars = {}
    for k, d in enumerate(notes):
        bars.setdefault(d['bar'], []).append(k)
    rows = []
    for bno in sorted(bars, key=lambda x: (x is None, x)):
        ks = bars[bno]; w = dur[ks]
        up_work = sum(max(P[k + 1] - P[k], 0) for k in ks if k + 1 < len(P))
        down_rel = sum(max(P[k] - P[k + 1], 0) for k in ks if k + 1 < len(P))
        rows.append(dict(bar=bno,
                         height=float(np.average(h[ks], weights=w)),
                         U_M=float(np.average(UM[ks], weights=w)),
                         U=float(np.average(U[ks], weights=w)),
                         speed=float(np.mean(np.abs(v[ks]))),
                         KE=float(np.mean(KE[ks])),
                         work_up=float(up_work), release_down=float(down_rel),
                         stored=float(S[ks[-1]])))
    return rows

SPARK = ' .:-=+*#%@'
def spark(vals):
    lo, hi = min(vals), max(vals)
    return ''.join(SPARK[int((x - lo) / (hi - lo + 1e-12) * (len(SPARK) - 1))] for x in vals)

# ---------------------------------------------------------------- main
def main():
    nmax = 60 if QUICK else 250
    german_files = ['altdeu10.abc', 'erk10.abc', 'boehme10.abc', 'kinder0.abc']
    german = []
    for f in german_files:
        german += load_essen(f, nmax)
    chinese = load_essen('han1.abc', nmax * 2)
    print('songs: German', len(german), 'Chinese', len(chinese), flush=True)

    results = []
    for label, songs in [('Essen German', german), ('Essen Chinese (han1)', chinese)]:
        for variant, fn in [('tonal', tonal_stability), ('duration', duration_stability)]:
            r = evaluate(songs, fn, variant, f'{label} | stability={variant}')
            results.append(r); print(json.dumps(r)[:400], flush=True)
        for sname, sfn in [('interval-shuffle', surrogate_shuffle), ('retrograde', surrogate_retro)]:
            sur = [sfn(m) for m in songs]
            r = evaluate(sur, tonal_stability, 'tonal', f'{label} | SURROGATE {sname} | stability=tonal', stab_songs=songs)
            results.append(r); print(json.dumps(r)[:400], flush=True)
    vh = {'German': vonhippel(german), 'Chinese': vonhippel(chinese),
          'German interval-shuffle': vonhippel([surrogate_shuffle(m) for m in german])}
    json.dump({'models': results, 'vonhippel': vh}, open(f'{OUT}/model_comparison.json', 'w'), indent=1)
    print(json.dumps(vh, indent=1))

    # mode check: share of songs whose final pitch class equals music21's Krumhansl key tonic is skipped
    # (tonic = final note is our convention for folk melodies).

    # trajectories for a few melodies
    demos = []
    for path in ['bach/bwv66.6', 'bach/bwv269', 'bach/bwv347']:
        sc = corpus.parse(path)
        demos.append((path + ' (soprano)', melody_from_score(sc, 0)))
    demos.append((german[0][0] and 'Essen altdeu10 #1', german[0]))
    demos.append(('Essen han1 #1', chinese[0]))
    lines = []
    for name, m in demos:
        s, tonic, mode = tonal_stability(m)
        tr = trajectory(m, s)
        lines.append(f'## {name}  (tonic pc {tonic}, {mode}; {len(m)} notes, {len(tr)} bars)')
        for q in ['height', 'U_M', 'U', 'speed', 'stored']:
            lines.append(f'{q:>8} |{spark([r[q] for r in tr])}|  min {min(r[q] for r in tr):.2f} max {max(r[q] for r in tr):.2f}')
        pk = max(range(len(tr)), key=lambda i: tr[i]['stored'])
        lines.append(f'  peak stored tension at bar index {pk + 1} of {len(tr)} (relative position {(pk + 0.5) / len(tr):.2f})')
        lines.append(f'  total work up {sum(r["work_up"] for r in tr):.0f} st, total release down {sum(r["release_down"] for r in tr):.0f} st')
        with open(f'{OUT}/traj_{name.split()[0].replace("/", "_")}_{len(m)}.csv', 'w') as fh:
            keys = list(tr[0].keys()); fh.write(','.join(keys) + '\n')
            for r in tr:
                fh.write(','.join(f'{r[k2]:.4f}' if isinstance(r[k2], float) else str(r[k2]) for k2 in keys) + '\n')
        lines.append('')
    # where is the stored-tension peak, across corpora (relative position), versus interval-shuffle surrogate
    def shape_stats(songs, origs):
        pk_S, pk_U, pk_h, dU, corr_hv = [], [], [], [], []
        for m, o in zip(songs, origs):
            s, _, _ = tonal_stability(o)
            tr = trajectory(m, s)
            if len(tr) < 4:
                continue
            n = len(tr)
            pk_S.append((max(range(n), key=lambda i: tr[i]['stored']) + 0.5) / n)
            pk_U.append((max(range(n), key=lambda i: tr[i]['U']) + 0.5) / n)
            pk_h.append((max(range(n), key=lambda i: tr[i]['height']) + 0.5) / n)
            dU.append(np.mean([r['U'] for r in tr[-2:]]) - np.mean([r['U'] for r in tr[:-2]]))
            hs = np.array([r['height'] for r in tr]); sp = np.array([r['speed'] for r in tr])
            if hs.std() > 0 and sp.std() > 0:
                corr_hv.append(np.corrcoef(hs, sp)[0, 1])
        f = lambda a: f'median {np.median(a):.2f} (IQR {np.percentile(a,25):.2f}-{np.percentile(a,75):.2f}), final third {np.mean(np.array(a) > 2/3):.2f}'
        return [f'  peak of stored tension S: {f(pk_S)}', f'  peak of bar potential U: {f(pk_U)}', f'  peak of bar height: {f(pk_h)}',
                f'  last-two-bars potential minus rest: mean {np.mean(dU):+.3f}, share negative {np.mean(np.array(dU) < 0):.2f}',
                f'  per-song corr(bar height, bar speed): median {np.median(corr_hv):+.2f}, share > 0 {np.mean(np.array(corr_hv) > 0):.2f}', f'  n songs {len(pk_S)}']
    for label, songs in [('German', german), ('Chinese', chinese)]:
        lines.append(f'### {label}: real'); lines += shape_stats(songs, songs)
        lines.append(f'### {label}: interval-shuffle surrogate (same first and last pitch, same intervals, same rhythm)')
        lines += shape_stats([surrogate_shuffle(m) for m in songs], songs)
        lines.append(f'### {label}: retrograde surrogate (pitches reversed, rhythm kept)')
        lines += shape_stats([surrogate_retro(m) for m in songs], songs)
        # direction by interval size (Larson gravity / step declination)
        st = {'step 1-2': [0, 0], 'leap 3-4': [0, 0], 'leap 5+': [0, 0]}
        for m in songs:
            P = [d['midi'] for d in m]
            for a, b in zip(P, P[1:]):
                iv = b - a
                if iv == 0: continue
                kk = 'step 1-2' if abs(iv) <= 2 else ('leap 3-4' if abs(iv) <= 4 else 'leap 5+')
                st[kk][0] += 1; st[kk][1] += int(iv < 0)
        lines.append('  share descending by size: ' + ', '.join(f'{k} {v[1]/v[0]:.3f} (n {v[0]})' for k, v in st.items()))
    open(f'{OUT}/trajectories.txt', 'w').write('\n'.join(lines))
    print('\n'.join(lines))

if __name__ == '__main__':
    main()
