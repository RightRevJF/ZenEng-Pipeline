"""Palette path prototype: run the notes-only listener model on a few public-domain songs.

Rerun (about 3-6 min; the first run also builds the corpus caches, about 1 min):
    cd /home/claude/shape_sims/palette_path && python3 run.py
Options:  --quick   (fewer shuffles and listeners)    --kappa0   (null: builds add nothing)
Outputs in ./out/: one PNG per song, overview.png, shapes.json, summary.txt, schmidt_test.txt
"""
import json, math, os, sys, time
import numpy as np
import corpora as C
import ppm as P_
import channels as CH
import smoothing as SM

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
QUICK = '--quick' in sys.argv
NSHUF = 40 if QUICK else 150
if QUICK:
    CH.PAR['n_listeners'] = 1000
if '--kappa0' in sys.argv:
    CH.PAR['kappa'] = 0.0

GERMAN = ('altdeu', 'ballad', 'boehme', 'dva', 'erk', 'fink', 'kinder', 'lot', 'lux', 'zuccal', 'variant', 'folkHaydn')


def mel_arrays(song):
    m = C.pitched(song['melody'])
    return [n['midi'] for n in m], [n['on'] for n in m]


def sig(song):
    mid, _ = mel_arrays(song)
    return tuple(np.diff(mid[:13]))


def build_ltm(songs):
    M = P_.Models()
    for s in songs:
        mid, on = mel_arrays(s)
        iois = [on[k] - on[k - 1] if k else 0.0 for k in range(len(on))]
        M.add(P_.seqs_for(mid, s['tonic'], iois))
    return M


def adjust(M, songs, sign):
    for s in songs:
        mid, on = mel_arrays(s)
        iois = [on[k] - on[k - 1] if k else 0.0 for k in range(len(on))]
        M.add(P_.seqs_for(mid, s['tonic'], iois), sign)


KK_MAJ = np.array([6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88])
KK_MIN = np.array([6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17])


def is_minor(song):
    """Krumhansl-Kessler profile at the fixed tonic (final bass / final melody note)."""
    h = np.zeros(12)
    for n in C.pitched(song['melody']):
        h[(n['midi'] - song['tonic']) % 12] += n['dur']
    if song.get('events'):
        for e in song['events']:
            h[(e['midi'] - song['tonic']) % 12] += e['dur']
    return np.corrcoef(h, KK_MIN)[0, 1] > np.corrcoef(h, KK_MAJ)[0, 1]


def tensile(song):
    try:
        import partitura as pt
        from partitura.musicanalysis import estimate_tonaltension
        import warnings
        warnings.filterwarnings('ignore')
        sc = pt.load_score(song['path'])
        tt = estimate_tonaltension(sc, ws=1.0, ss='onset')
        q = (tt['onset_beat'] - tt['onset_beat'].min()) * (4.0 / song['den'])
        return (q, tt['tensile_strain'].astype(float))
    except Exception as ex:
        print('  partitura tension unavailable:', ex)
        return None


def entropy_baseline(songs, ltm, n=150, kmax=200, seed=2):
    """Mean combined entropy by note index across corpus songs (each song is inside the LTM here:
    a small leak, acceptable for a positional baseline)."""
    rng = np.random.default_rng(seed); acc = [[] for _ in range(kmax)]
    for j in rng.choice(len(songs), min(n, len(songs)), replace=False):
        mid, on = mel_arrays(songs[j]); h = P_.run_song(mid, on, songs[j]['tonic'], ltm)['h']
        for k, v in enumerate(h[:kmax]):
            if not np.isnan(v):
                acc[k].append(v)
    base = np.array([np.mean(a) if len(a) >= 10 else np.nan for a in acc])
    last = base[~np.isnan(base)][-1]; base = np.where(np.isnan(base), last, base); base[0] = base[1]
    return base


def synco_ref(songs, n=600, seed=1):
    rng = np.random.default_rng(seed)
    vals = []
    for j in rng.choice(len(songs), min(n, len(songs)), replace=False):
        s = songs[j]
        d = CH.melody_syncopation(s, C.metric_levels(s['num'], s['den']))
        vals += list(d.values())
    return (float(np.median(vals)), float(np.std(vals)))


def teaching(ic_ltm, ic_stm, on_s, T_end, half=4, stay=6, cap=8.0):
    a = 1 - 0.5 ** (1 / half)
    def ew(x):
        y = np.full(len(x), np.nan); acc = None
        for i, v in enumerate(x):
            if np.isnan(v):
                continue
            acc = v if acc is None else acc + a * (v - acc); y[i] = acc
        return y
    L, S = ew(np.minimum(ic_ltm, cap)), ew(np.minimum(ic_stm, cap))
    k0 = None
    for k in range(2, len(L)):
        w = slice(k, min(len(L), k + stay))
        if np.all(S[w] < L[w]):
            k0 = k; break
    gap = np.nanmean(L[1:] - S[1:])
    return dict(L=L, S=S, cross_note=k0, cross_s=(float(on_s[k0]) if k0 is not None else None),
                cross_pos=(float(on_s[k0] / T_end) if k0 is not None else None), gap=float(gap))


def shuffled_teaching(song, ltm, n, seed=0):
    rng = np.random.default_rng(seed)
    mel = C.pitched(song['melody'])
    levels = C.metric_levels(song['num'], song['den']); barlen = levels[0]; pick = song.get('pickup', 0.0)
    bar = [int(math.floor((m['on'] - pick) / barlen + 1e-9)) + (1 if pick > 0 else 0) for m in mel]
    ubars = sorted(set(bar))
    if len(ubars) < 4:
        return None
    first, last, mid = ubars[0], ubars[-1], ubars[1:-1]
    res = []
    for _ in range(n):
        perm = [first] + list(rng.permutation(mid)) + [last]
        notes, t0 = [], 0.0
        for bb in perm:
            nb = [m for m, b in zip(mel, bar) if b == bb]
            base = nb[0]['on']
            for m in nb:
                notes.append((m['midi'], t0 + m['on'] - base))
            t0 += (nb[-1]['on'] + nb[-1]['dur'] - base)
        mid_, on_ = [x[0] for x in notes], [x[1] for x in notes]
        ex = P_.run_song(mid_, on_, song['tonic'], ltm)
        tt = teaching(ex['ic_ltm'], ex['ic_stm'], np.array(on_) + 1e-9, on_[-1] + 1e-9)
        res.append((tt['cross_note'] if tt['cross_note'] is not None else len(mid_), tt['gap'],
                    float(np.nanmean(np.minimum(ex['ic_ltm'], 8))), float(np.nanmean(np.minimum(ex['ic_stm'], 8)))))
    return np.array(res, float)


def strophic(song, n):
    import copy
    s = copy.deepcopy(song)
    span = max(x['on'] + x['dur'] for x in song['melody'])
    levels = C.metric_levels(song['num'], song['den']); barlen = levels[0]
    # pad so that the next stanza's pickup keeps its metrical position
    pad = (barlen - ((span - song.get('pickup', 0.0)) % barlen)) % barlen if song.get('pickup', 0.0) > 0 else (-span) % barlen
    span += pad
    mel, ev = [], []
    for j in range(n):
        for x in song['melody']:
            y = dict(x); y['on'] = x['on'] + j * span
            if j < n - 1 and y.get('ferm') and x is C.pitched(song['melody'])[-1]:
                pass
            mel.append(y)
        if song.get('events'):
            for e in song['events']:
                f = dict(e); f['on'] = e['on'] + j * span; ev.append(f)
    s['melody'] = mel; s['events'] = ev if ev else None
    s['id'] = song['id'] + 'x%d' % n; s['title'] = song['title'] + ' (%d stanzas)' % n
    s['path'] = None
    return s


def chan_summary(t, y, playing, T_end):
    yy = np.asarray(y, float)[playing]; tt = t[playing]
    ok = ~np.isnan(yy)
    yy, tt = yy[ok], tt[ok]
    r = SM.resample(yy, 100)
    lo = SM.loess(r, 0.3)
    z = (r - r.mean()) / (r.std() if r.std() > 0 else 1)
    from scipy.fft import dct
    c = dct(z, type=2, norm='ortho')[1:5]
    pk = int(np.argmax(lo)) / 99.0
    return dict(level=float(yy.mean()), peak_pos=round(pk, 3), last_third=bool(pk >= 2 / 3),
                dct1_4=[round(float(x), 2) for x in c], end_minus_mean=float(lo[-5:].mean() - lo.mean()),
                humps=SM.n_humps(lo)[0], curve100=lo.tolist())


def analyse(song, ltm, spq, sref, label):
    minor = is_minor(song)
    ten = tensile(song) if (song['source'] == 'chorale' and song.get('path')) else None
    r = CH.compute(song, ltm, spq, sref, mode_minor=minor, tension_ext=ten)
    t, pl, Te = r['t'], r['playing'], r['T_end']
    nt = r['notes']
    chans = {'intensity T': r['T'], 'wanting W': r['W'], 'liking L': r['L'], 'arousal': r['arousal'],
             'calm': r['calm'], 'joinability B': r['B'], 'chill hazard': r['chill'], 'tear hazard': r['tear']}
    summ = {k: chan_summary(t, v, pl, Te) for k, v in chans.items()}
    # arrivals
    arr = []
    zIC = CH.zs(np.nan_to_num(nt['IC'], nan=np.nanmean(nt['IC'])))
    zH = CH.zs(np.nan_to_num(nt['H'], nan=np.nanmean(nt['H'])))
    W = r['W']
    for k in np.where(nt['arr'])[0]:
        i = int(round(nt['on_s'][k] / CH.DT))
        # build length: time since W last sat below 25% of its pre-arrival value
        pre = W[:i]; thr = 0.25 * (pre[-1] if len(pre) else 0)
        j = i - 1
        while j > 0 and W[j] > thr:
            j -= 1
        prevH = zH[max(0, k - 8):k].mean() if k > 0 else np.nan
        arr.append(dict(t=round(float(nt['on_s'][k]), 2), pos=round(float(nt['on_s'][k] / Te), 3),
                        A_rel=round(float(nt['A_pre'].get(k, 0) / r['A_max']), 2), build_s=round((i - j) * CH.DT, 2),
                        zIC=round(float(zIC[k]), 2), zH_before=round(float(prevH), 2),
                        dip=round(float(zIC[k] - zIC[max(0, k - 8):k].mean()) if k > 0 else 0.0, 2),
                        phrase_end=bool(nt['pend'][k])))
    # hazards
    dtm = CH.DT / 60
    exp_chill = float(r['chill'][pl].sum() * dtm); exp_tear = float(r['tear'][pl].sum() * dtm)
    closure = np.zeros(len(t), bool)
    for k in np.where(nt['pend'])[0]:
        closure |= (t >= min(nt['on_s'][k], nt['off_s'][k] - 1.0)) & (t <= nt['off_s'][k] + 1.0)
    clos_c = float(r['chill'][closure].sum() / max(r['chill'].sum(), 1e-12))
    clos_t = float(r['tear'][closure].sum() / max(r['tear'].sum(), 1e-12))
    clos_share_time = float(closure[pl].mean())
    last3_c = float(r['chill'][(t >= 2 * Te / 3) & pl].sum() / max(r['chill'][pl].sum(), 1e-12))
    # remembered intensity (Schafer et al. 2014 weights on arousal, absolute units)
    ar = r['arousal'][pl]
    remembered = 0.58 * ar.mean() + 0.25 * 0.5 * (ar.max() + ar[-int(4 / CH.DT):].mean())
    # self-teaching
    tch = teaching(nt['IC_ltm'], nt['IC_stm'], nt['on_s'], Te)
    pg, s0 = [], 1
    for k in np.where(nt['pend'])[0]:
        seg = slice(s0, k + 1)
        pg.append(round(float(np.nanmean(np.minimum(nt['IC_ltm'][seg], 8) - np.minimum(nt['IC_stm'][seg], 8))), 2)); s0 = k + 1
    tch['phrase_gaps'] = pg
    sh = shuffled_teaching(song, ltm, NSHUF)
    if sh is not None and tch['cross_note'] is not None:
        tch['cross_pct_vs_shuffle'] = float((sh[:, 0] > tch['cross_note']).mean() + 0.5 * (sh[:, 0] == tch['cross_note']).mean())
    else:
        tch['cross_pct_vs_shuffle'] = None
    if sh is not None:
        tch['gap_pct_vs_shuffle'] = float((sh[:, 1] < tch['gap']).mean())
        tch['shuffle_cross_median'] = float(np.median(sh[:, 0]))
        rl = float(np.nanmean(np.minimum(nt['IC_ltm'], 8))); rs = float(np.nanmean(np.minimum(nt['IC_stm'], 8)))
        tch['ltm_real_below_shuffle'] = float((sh[:, 2] > rl).mean())   # real order more culturally predictable
        tch['stm_real_below_shuffle'] = float((sh[:, 3] > rs).mean())   # real order teaches itself better
    out = dict(label=label, id=song['id'], title=song['title'], source=song['source'], minor=bool(minor),
               metre=f"{song['num']}/{song['den']}", spq=spq, felt_bpm=round(r['beat_bpm'], 1),
               duration_s=round(Te, 1), n_notes=int(len(nt['midi'])), n_phrases=int(nt['pend'].sum()),
               tensile=r['flags']['tensile'], poly=r['flags']['poly'],
               mean_IC=round(float(np.nanmean(nt['IC'])), 3), mean_IC_ltm=round(float(np.nanmean(nt['IC_ltm'])), 3),
               mean_IC_stm=round(float(np.nanmean(nt['IC_stm'])), 3),
               events=dict(PICK=int(nt['PICK'].sum()), UNPREP=int(nt['UNP'].sum()), REG=int(nt['REG'].sum()),
                           APP=int(nt['APP'].sum())),
               channels=summ, arrivals=arr, expected_chills=round(exp_chill, 3), expected_tears=round(exp_tear, 3),
               chill_closure_share=round(clos_c, 3), tear_closure_share=round(clos_t, 3),
               closure_time_share=round(clos_share_time, 3), chill_last_third_share=round(last3_c, 3),
               remembered_arousal=round(float(remembered), 3), mean_arousal=round(float(ar.mean()), 3),
               mean_calm=round(float(r['calm'][pl].mean()), 3),
               joinability_song=round(float(np.exp(np.mean(np.log([max(b['B'], 1e-3) for b in r['Bph']])))), 3),
               teaching={k: v for k, v in tch.items() if k not in ('L', 'S')})
    return out, r, tch


def plot(song_out, r, tch, fn):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    BLUE, ORANGE, INK, INK2 = '#257de0', '#f47230', '#191919', '#666666'
    t, pl = r['t'], r['playing']; nt = r['notes']
    panels = [('intensity T (Farbood-weighted, z)', r['T']), ('wanting W = anticipation A', r['W']),
              ('liking L', r['L']), ('arousal Xs + Xf', r['arousal']), ('calm = -sympathetic filter', r['calm']),
              ('joinability B (per phrase)', r['B']), ('chill hazard (per min, population)', r['chill']),
              ('tear hazard (per min, population)', r['tear'])]
    fig, axes = plt.subplots(len(panels) + 1, 1, figsize=(10, 15), sharex=True)
    for ax, (name, y) in zip(axes, panels):
        ax.plot(t, y, color=BLUE, lw=1.6)
        ax.set_title(name, loc='left', fontsize=9, color=INK)
    ax = axes[-1]
    ax.plot(nt['on_s'], tch['L'], color=BLUE, lw=1.6); ax.plot(nt['on_s'], tch['S'], color=ORANGE, lw=1.6)
    ax.text(nt['on_s'][-1], tch['L'][-1], ' vs culture (LTM)', color=INK2, fontsize=8, va='center')
    ax.text(nt['on_s'][-1], tch['S'][-1], ' vs song so far (STM)', color=INK2, fontsize=8, va='center')
    if tch['cross_s'] is not None:
        ax.axvline(tch['cross_s'], color=INK2, lw=1, ls=':')
    ax.set_title('self-teaching path: smoothed IC, bits per note', loc='left', fontsize=9, color=INK)
    for a in axes:
        for k in np.where(nt['arr'])[0]:
            a.axvline(nt['on_s'][k], color='#d0d0d0', lw=0.8, zorder=0)
        a.axvline(r['T_end'], color=INK2, lw=0.8, ls='--', zorder=0)
        a.spines[['top', 'right']].set_visible(False)
        a.tick_params(labelsize=8, colors=INK2)
        a.grid(axis='y', color='#eeeeee', lw=0.6)
    axes[-1].set_xlabel('seconds at the assumed tempo (grey: arrivals; dashed: end of music)', fontsize=8, color=INK2)
    fig.suptitle(f"{song_out['label']}: {song_out['title']}  ({song_out['metre']}, felt beat {song_out['felt_bpm']} bpm)",
                 fontsize=11, color=INK, x=0.02, ha='left')
    fig.tight_layout(); fig.savefig(fn, dpi=110); plt.close(fig)


def overview(results, fn):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    cols = ['#257de0', '#f47230', '#00b894', '#f2a600', '#ee7fac', '#008a17', '#6a4ce2', '#ec4647']
    names = list(results[0]['channels'].keys())
    fig, axes = plt.subplots(2, 4, figsize=(15, 6.5), sharex=True)
    x = np.linspace(0, 1, 100)
    for ax, ch in zip(axes.flat, names):
        for j, res in enumerate(results):
            y = np.array(res['channels'][ch]['curve100'])
            y = (y - y.mean()) / (y.std() if y.std() > 0 else 1)
            ax.plot(x, y, color=cols[j % 8], lw=1.4, label=res['label'])
        ax.axvspan(2 / 3, 1, color='#f4f4f4', zorder=0)
        ax.set_title(ch + ' (loess, z within song)', fontsize=9, loc='left')
        ax.spines[['top', 'right']].set_visible(False); ax.tick_params(labelsize=8)
    axes.flat[0].legend(fontsize=7, frameon=False, loc='lower left')
    for ax in axes[1]:
        ax.set_xlabel('normalised position (shaded: last third)', fontsize=8)
    fig.tight_layout(); fig.savefig(fn, dpi=110); plt.close(fig)


def main():
    t0 = time.time()
    os.makedirs(OUT, exist_ok=True)
    ch = C.load_chorales(); es = C.load_essen()
    german = [s for s in es if s['file'].startswith(GERMAN)]
    han = [s for s in es if s['file'].startswith('han')]
    print(f'corpora: chorales {len(ch)}, Essen German-language {len(german)}, Essen Han {len(han)}')
    LTM_ch = build_ltm(ch); LTM_de = build_ltm(german); LTM_han = build_ltm(han)
    print(f'LTMs built ({time.time() - t0:.0f} s)')
    ref_ch = synco_ref(ch); ref_de = synco_ref(german)
    pick_ch = [('C1', 'bwv269'), ('C2', 'bwv66.6'), ('C3', 'bwv244.62')]
    tests = []
    for lab, cid in pick_ch:
        s = next(x for x in ch if x['id'] == cid)
        tests.append((lab, s, 'ch'))
    lull = next(x for x in german if x['title'].upper().startswith('SCHLAF KINDLEIN SCHLAF'))
    hild = next(x for x in german if x['title'] == 'Das Hildebrandslied')
    trip = next(x for x in german if x['file'].startswith('kinder') and x['num'] == 3 and len(C.pitched(x['melody'])) >= 40
                and sum(1 for n in x['melody'] if n.get('ferm')) >= 4)
    tests += [('E1', lull, 'de'), ('E2', hild, 'de'), ('E3', trip, 'de')]
    results = []
    lines = []
    for lab, s, corp in tests:
        same = [x for x in (ch if corp == 'ch' else german) if sig(x) == sig(s)]
        LTM = LTM_ch if corp == 'ch' else LTM_de
        adjust(LTM, same, -1.0)                       # leave out the song and same-melody variants
        spq = 0.75 if corp == 'ch' else 0.6          # ASSUMPTION: crotchet 80 bpm (chorales), 100 bpm (Essen)
        res, r, tch = analyse(s, LTM, spq, ref_ch if corp == 'ch' else ref_de, lab)
        res['n_left_out'] = len(same)
        # culture-swap check: same melody under the other culture's LTM
        other = LTM_han if corp == 'de' else LTM_de
        mid, on = mel_arrays(s)
        res['mean_IC_ltm_other_culture'] = round(float(np.nanmean(P_.run_song(mid, on, s['tonic'], other)['ic_ltm'])), 3)
        res['other_culture'] = 'Essen Han' if corp == 'de' else 'Essen German'
        adjust(LTM, same, +1.0)
        plot(res, r, tch, os.path.join(OUT, f'{lab}_{s["id"]}.png'))
        results.append(res)
        print(f'{lab} done ({time.time() - t0:.0f} s)')
    # tempo sensitivity: C1 at 60 and 100 bpm
    s = tests[0][1]; same = [x for x in ch if sig(x) == sig(s)]; adjust(LTM_ch, same, -1.0)
    sens = {}
    for bpm in (60, 80, 100):
        rr, _, _ = analyse(s, LTM_ch, 60.0 / bpm, ref_ch, f'C1@{bpm}')
        sens[bpm] = dict(peak_W=rr['channels']['wanting W']['peak_pos'], A_rel=[a['A_rel'] for a in rr['arrivals']],
                         build_s=[a['build_s'] for a in rr['arrivals']], mean_arousal=rr['mean_arousal'],
                         mean_calm=rr['mean_calm'], chills=rr['expected_chills'], tears=rr['expected_tears'],
                         B=rr['joinability_song'])
    adjust(LTM_ch, same, +1.0)
    # hazard variant: culture-only entropy in the chill term
    var = {}
    Hb = {'ch': entropy_baseline(ch, LTM_ch), 'de': entropy_baseline(german, LTM_de)}
    for mode in ('ltm', 'resid'):
     CH.PAR['hazard_entropy'] = mode
     for lab, s, corp in tests:
        CH.PAR['H_base'] = Hb[corp]
        same = [x for x in (ch if corp == 'ch' else german) if sig(x) == sig(s)]
        LTM = LTM_ch if corp == 'ch' else LTM_de; adjust(LTM, same, -1.0)
        rr, _, _ = analyse(s, LTM, 0.75 if corp == 'ch' else 0.6, ref_ch if corp == 'ch' else ref_de, lab + '-H' + mode)
        adjust(LTM, same, +1.0)
        var[lab + ':' + mode] = dict(chill_peak=rr['channels']['chill hazard']['peak_pos'], chill_dct1=rr['channels']['chill hazard']['dct1_4'][0],
                        chill_last_third=rr['chill_last_third_share'], chill_closure=rr['chill_closure_share'],
                        expected_chills=rr['expected_chills'])
    CH.PAR['hazard_entropy'] = 'both'; CH.PAR['H_base'] = None
    json.dump({k: v.tolist() for k, v in Hb.items()}, open(os.path.join(OUT, 'entropy_baseline.json'), 'w'))
    # strophic: three stanzas sung through (STM not reset between stanzas)
    stro = {}
    for lab, s, corp in [tests[0], tests[3]]:
        s3 = strophic(s, 3)
        same = [x for x in (ch if corp == 'ch' else german) if sig(x) == sig(s)]
        LTM = LTM_ch if corp == 'ch' else LTM_de; adjust(LTM, same, -1.0)
        rr, r3, t3 = analyse(s3, LTM, 0.75 if corp == 'ch' else 0.6, ref_ch if corp == 'ch' else ref_de, lab + 'x3')
        adjust(LTM, same, +1.0)
        plot(rr, r3, t3, os.path.join(OUT, f'{lab}x3_strophic.png'))
        stro[lab] = rr
    overview(results, os.path.join(OUT, 'overview.png'))
    for res in results:
        for c in res['channels'].values():
            pass
    json.dump(dict(results=results, tempo_sensitivity_C1=sens, hazard_ltm_variant=var, strophic=stro, params=CH.PAR), open(os.path.join(OUT, 'shapes.json'), 'w'),
              indent=1, default=lambda o: o.tolist() if hasattr(o, 'tolist') else str(o))
    write_summary(results + list(stro.values()), sens, var)
    print(f'all done ({time.time() - t0:.0f} s)')


def write_summary(results, sens, var):
    L = []
    P = L.append
    for r in results:
        P(f"\n=== {r['label']} {r['id']} | {r['title']} | {r['metre']} | felt beat {r['felt_bpm']} bpm | {r['duration_s']} s | "
          f"{r['n_notes']} notes | {r['n_phrases']} phrases | minor={r['minor']} | poly={r['poly']} tensile={r['tensile']}")
        P(f"  IC bits/note: combined {r['mean_IC']}, LTM {r['mean_IC_ltm']}, STM {r['mean_IC_stm']}; "
          f"LTM under {r.get('other_culture')}: {r.get('mean_IC_ltm_other_culture')} (left out {r.get('n_left_out')} same-melody)")
        P(f"  events: {r['events']}")
        P(f"  {'channel':16s} {'level':>8s} {'peakpos':>8s} {'last3':>6s} {'humps':>5s}  DCT1..4 (z-curve)")
        for k, c in r['channels'].items():
            P(f"  {k:16s} {c['level']:8.3f} {c['peak_pos']:8.2f} {str(c['last_third']):>6s} {c['humps']:5d}  {c['dct1_4']}")
        P("  arrivals (t s, pos, A(t-)/Amax, build s, zIC, zH before, IC dip, phrase end):")
        for a in r['arrivals']:
            P(f"    {a['t']:7.2f} {a['pos']:5.2f} {a['A_rel']:5.2f} {a['build_s']:6.2f} {a['zIC']:6.2f} {a['zH_before']:6.2f} {a['dip']:6.2f} {a['phrase_end']}")
        P(f"  hazards: expected chills {r['expected_chills']}, tears {r['expected_tears']} per listener; "
          f"closure share chill {r['chill_closure_share']} tear {r['tear_closure_share']} (closure windows = {r['closure_time_share']} of time); "
          f"chill mass in last third {r['chill_last_third_share']}")
        P(f"  arousal mean {r['mean_arousal']}, remembered (Schafer weights) {r['remembered_arousal']}; calm mean {r['mean_calm']}; "
          f"joinability song B {r['joinability_song']}")
        P(f"  self-teaching: {r['teaching']}")
    P("\n=== tempo sensitivity, C1 (bwv269) at 60/80/100 crotchets per min")
    for k, v in sens.items():
        P(f"  {k}: {v}")
    P("\n=== chill hazard variants: culture-only entropy (ltm); entropy minus corpus positional baseline (resid)")
    for k, v in var.items():
        P(f"  {k}: {v}")
    txt = '\n'.join(L)
    open(os.path.join(OUT, 'summary.txt'), 'w').write(txt)
    print(txt)


if __name__ == '__main__':
    main()
