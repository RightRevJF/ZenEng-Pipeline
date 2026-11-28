"""Notes-only palette path: the neurochemical palette's state equations run on one score.

Equation numbers follow reports/neurochemical_palette/1_palette.md ("One listener model").
Every parameter below is tagged: LIT (literature value or bracket used as a prior), SEED (derived in
the palette report from measured figures), PH (placeholder: the report says "to fit"; we picked a
round value so the prototype runs). Changing PH values changes heights more than timings.
"""
import math
import numpy as np
import ppm as P_

DT = 0.25                       # grid step, s

PAR = dict(
    tau_A=12.5,      # LIT 10-15 s (Salimpoor 2011; Mas-Herrero 2021)
    g_b=1.0,         # PH
    rho_a=0.8,       # PH (report: 0.6-1, guess)
    beta=(-0.31, -0.14, -0.11, -0.09, -0.06),   # LIT priors, expectation surface (via report)
    a_T=0.5,         # PH
    kappa=0.5,       # PH; kappa=0 is the null "builds add nothing"
    N_hab=4.5,       # PH (report: 3-6 repeats, guess)
    L0=0.0, w_P=0.5, # PH hedonic gate
    tau_L=2.0,       # SEED 1.5-3 s
    a_S=0.5, a_G=0.3, a_X=0.5, lam_W=0.2,       # PH
    E_hab=8.0,       # PH consonance habituation, s
    tau_f=0.75,      # LIT 0.5-1 s
    beta_I=0.2, beta_P=0.3, beta_U=0.5, beta_N=0.0,  # PH (beta_I small: LIT eta2 ~ .04)
    tau_s=20.0,      # SEED 10-30 s (unmeasured)
    tau_h=60.0, kappa_h=0.3, a_s=0.5,           # SEED/PH
    beta_r=1.0, beta_K=0.5, beta_sig=0.5, beta_W=0.3,  # SEED ordering (Gomez & Danuser 2007)
    beta_c=0.2, beta_pi=0.5, beta_q=0.2,        # SEED
    rho0=2.0, pi0=0.1, q0=0.3,                  # SEED rho0; PH pi0, q0
    tau_S=45.0,      # LIT 30-60 s sympathetic
    f_star=110.0, s_T=0.6,                      # LIT/SEED groove tempo
    z_star=0.75, w_z=1.0,                       # SEED syncopation optimum
    chill_rate=0.6, tear_rate=0.3,              # SEED per-minute base rates (attentive first hearing)
    b_H=0.4, b_S=0.4, b_HS=0.2, b_T=0.4, b_A=0.6, b_R=0.4, b_U=0.8, b_REG=0.8, b_N=0.8,  # PH (> 0 LIT direction)
    g_A=1.0, g_M=0.3, g_V=0.3, g_T=0.3,         # PH (> 0, APP largest: LIT direction)
    d_line=0.16, d_section=0.18, d_song=1.28,   # LIT (poetry, Wassiliwizky 2017)
    tau_chill=5.0, tau_tear=15.0, rho_ref=3.0,  # SEED refractory; PH strength
    hazard_entropy='both',  # 'both' (LTM+STM, as the palette states) or 'ltm' (culture only)
    sd_listener=0.7, n_listeners=4000,          # PH
)


# ------------------------------------------------------------------ helpers
def hold(te, ve, t, before=np.nan):
    te = np.asarray(te); ve = np.asarray(ve, float)
    idx = np.searchsorted(te, t, side='right') - 1
    out = np.where(idx >= 0, ve[np.clip(idx, 0, len(ve) - 1)], before)
    return out


def ema(x, tau, dt=DT):
    y = np.zeros_like(x, dtype=float); a = dt / tau; acc = x[0]
    for i, v in enumerate(x):
        acc += a * (v - acc); y[i] = acc
    return y


def lowpass_kernel(x, tau, dt=DT):
    """first-order filter h(t) = exp(-t/tau)/tau convolved with x (causal), starting from rest (0)."""
    y = np.zeros_like(x, dtype=float); a = dt / tau; acc = 0.0
    for i, v in enumerate(x):
        acc += a * (v - acc); y[i] = acc
    return y


def zs(x):
    x = np.asarray(x, float); m = np.nanmean(x); s = np.nanstd(x)
    return (x - m) / s if s > 1e-9 else np.zeros_like(x)


def sethares(midis):
    """Sethares (1993) roughness between notes, 6 harmonics, amplitudes 0.88^k."""
    if len(midis) < 2:
        return 0.0
    fs, amps, owner = [], [], []
    for j, m in enumerate(midis):
        f0 = 440.0 * 2 ** ((m - 69) / 12)
        for k in range(1, 7):
            fs.append(f0 * k); amps.append(0.88 ** (k - 1)); owner.append(j)
    fs = np.array(fs); amps = np.array(amps); owner = np.array(owner)
    r = 0.0
    for i in range(len(fs)):
        for j in range(i + 1, len(fs)):
            if owner[i] == owner[j]:
                continue
            f1, f2 = sorted((fs[i], fs[j]))
            s = 0.24 / (0.0207 * f1 + 18.96)
            d = f2 - f1
            r += min(amps[i], amps[j]) * (math.exp(-3.51 * s * d) - math.exp(-5.75 * s * d))
    return r


def slope(y, dt=DT):
    n = len(y)
    if n < 2 or np.all(np.isnan(y)):
        return 0.0
    x = np.arange(n) * dt; ok = ~np.isnan(y)
    if ok.sum() < 2:
        return 0.0
    return float(np.polyfit(x[ok], y[ok], 1)[0])


# ------------------------------------------------------------------ main
def compute(song, ltm, spq, synco_ref, mode_minor=False, tension_ext=None, par=None, seed=0,
            fermata_beats=1.0):
    from corpora import metric_levels, metric_weight, beat_ql
    p = dict(PAR); p.update(par or {})
    num, den = song['num'], song['den']
    levels = metric_levels(num, den)
    barlen = levels[0]
    pick = song.get('pickup', 0.0)
    mel = [n for n in song['melody'] if not n['rest']]
    allmel = song['melody']
    bq = beat_ql(num, den)

    # ---- time warp (fermata = +fermata_beats beats, a performance-practice assumption)
    knots_q = [0.0]; knots_s = [0.0]
    ferm_notes = sorted([(n['on'], n['on'] + n['dur']) for n in mel if n.get('ferm')]) if song['source'] == 'chorale' else []
    qend = max(n['on'] + n['dur'] for n in allmel)
    cur_q, cur_s = 0.0, 0.0
    for on, off in ferm_notes:
        if on < cur_q - 1e-9:
            continue
        knots_q += [on, off]; s_on = cur_s + (on - cur_q) * spq
        knots_s += [s_on, s_on + (off - on) * spq + fermata_beats * bq * spq]
        cur_q, cur_s = off, knots_s[-1]
    knots_q.append(qend + 1000); knots_s.append(cur_s + (qend + 1000 - cur_q) * spq)
    kq = np.array(knots_q); ks = np.array(knots_s)
    order = np.argsort(kq, kind='stable'); kq, ks = kq[order], ks[order]
    q2s = lambda q: np.interp(q, kq, ks)

    on_q = np.array([n['on'] for n in mel]); off_q = on_q + np.array([n['dur'] for n in mel])
    on_s = q2s(on_q); off_s = q2s(off_q)
    midi = np.array([n['midi'] for n in mel])
    pend = np.array([bool(n.get('ferm')) for n in mel]); pend[-1] = True
    pos = (on_q - pick) % barlen if pick > 0 else on_q % barlen
    wgt = np.array([metric_weight(x, levels) for x in pos])
    bar_idx = np.floor((on_q - pick) / barlen + 1e-9).astype(int) + (1 if pick > 0 else 0)

    # felt beat: metrical level nearest 0.6 s
    lv = [L for L in levels if L * spq >= 0.2]
    beat_level = min(lv, key=lambda L: abs(L * spq - 0.6))
    ibi = beat_level * spq
    w_beat = 2.0 ** (-levels.index(beat_level))

    # ---- expectation
    ex = P_.run_song(list(midi), list(on_q), song['tonic'], ltm)
    IC, H = ex['ic'], ex['h']

    T_end = float(off_s[-1]); tail = 8.0
    t = np.arange(0, T_end + tail, DT); n = len(t)
    playing = t < T_end

    # ---- streams on the grid
    mp = hold(on_s, midi, t)                        # held melody pitch
    sounding = np.zeros(n, bool)
    for a, b in zip(on_s, off_s):
        sounding[(t >= a) & (t < b)] = True
    if song.get('events'):
        ev = song['events']
        e_on = q2s(np.array([e['on'] for e in ev])); e_off = q2s(np.array([e['on'] + e['dur'] for e in ev]))
        e_m = np.array([e['midi'] for e in ev]); e_p = np.array([e['part'] for e in ev])
        onset_times = np.unique(np.round(e_on, 4))
        rough, bassp = [], []
        for ot in onset_times:
            snd = (e_on <= ot + 1e-6) & (e_off > ot + 1e-6)
            rough.append(sethares(list(e_m[snd])))
            bb = e_m[snd & (e_p == 3)]
            bassp.append(bb.min() if len(bb) else np.nan)
        rough = np.array(rough); bassp = np.array(bassp)
        R_g = hold(onset_times, rough, t, 0.0)
        bass_g = hold(onset_times, np.where(np.isnan(bassp), np.nanmean(bassp), bassp), t)
        chord_at = lambda ts_: sorted(set(e_m[(e_on <= ts_ + 1e-6) & (e_off > ts_ + 1e-6)] % 12))
        poly = True
    else:
        onset_times = np.unique(np.round(on_s, 4))
        R_g = np.zeros(n); bass_g = None; poly = False
        chord_at = None
    # onset rate, all parts, distinct onset times
    def rate(win):
        c = np.searchsorted(onset_times, t, 'right') - np.searchsorted(onset_times, t - win, 'right')
        return c / win
    rho_e = rate(4.0); rho_2 = rate(2.0)

    # tonal tension (Herremans & Chew tensile strain) if supplied: (q, value)
    if tension_ext is not None:
        ts_g = hold(q2s(tension_ext[0]), tension_ext[1], t, 0.0)
    else:
        ts_g = None

    # ---- (T) Farbood-style tension composite: pitch 3, onset freq 2, harmony 1, bass 1
    comps = [(3.0, zs(mp)), (2.0, zs(rho_2))]
    if poly:
        harm = zs(R_g) if ts_g is None else 0.5 * (zs(R_g) + zs(ts_g))
        comps += [(1.0, harm), (1.0, zs(bass_g))]
    T_raw = sum(w * c for w, c in comps) / sum(w for w, _ in comps)
    T = ema(T_raw, 1.5)
    T = np.where(playing, T, T[playing][-1] * np.exp(-(t - T_end) / 2.0))

    # ---- (b) build drive over a 4 s window
    k4 = int(4.0 / DT)
    ps_, ds_, ri_ = np.zeros(n), np.zeros(n), np.zeros(n)
    for i in range(n):
        lo = max(0, i - k4)
        ps_[i] = max(0.0, slope(mp[lo:i + 1]))
    r2 = rho_2
    ds_ = np.maximum(0.0, (r2 - np.concatenate([np.full(int(2 / DT), r2[0]), r2[:-int(2 / DT)]])) / 2.0)
    # rhythmic intensification: mean IOI now (last 4 s) vs previous 4 s
    ioi_now = np.where(rho_e > 0, 1.0 / np.maximum(rho_e, 1e-3), 4.0)
    ioi_prev = np.concatenate([np.full(k4, ioi_now[0]), ioi_now[:-k4]])
    ri_ = np.maximum(0.0, np.log2(ioi_prev / ioi_now))
    hw = np.nan_to_num(ex['h_when'], nan=np.nanmean(ex['h_when']) if np.any(~np.isnan(ex['h_when'])) else 0.0)
    hw_g = hold(on_s, zs(hw), t, 0.0)
    def rect_scale(x):
        x = np.maximum(0.0, x); s = x[playing].std()
        return x / s if s > 1e-9 else x
    b = (rect_scale(ps_) + rect_scale(ds_) + rect_scale(T) + rect_scale(ri_) + rect_scale(hw_g)) / 5.0
    b = np.where(playing, b, 0.0)

    # ---- arrivals: phrase-final notes and the first global melodic peak
    gpeak = int(np.argmax(midi))
    arr = pend.copy(); arr[gpeak] = True
    arr_steps = {int(round(on_s[k] / DT)): k for k in np.where(arr)[0]}

    # ---- (1) anticipation
    A = np.zeros(n); A_pre = {}
    a = 0.0
    for i in range(n):
        a += DT * (-a / p['tau_A'] + p['g_b'] * b[i])
        if i in arr_steps:
            A_pre[arr_steps[i]] = a
            a -= p['rho_a'] * a
        A[i] = a
    A_max = max(A.max(), 1e-9)

    # ---- note events
    nn = len(mel)
    PICK = np.zeros(nn, bool); UNP = np.zeros(nn, bool); REG = np.zeros(nn, bool); APP = np.zeros(nn, bool)
    for k in range(nn - 1):
        if wgt[k] < w_beat and wgt[k + 1] >= w_beat and (on_q[k + 1] - on_q[k]) <= beat_level / 2 + 1e-6:
            PICK[k] = True
    first_phrase_end = int(np.where(pend)[0][0])
    hi = -1
    for k in range(nn):
        if k > first_phrase_end and midi[k] > hi and hi > 0:
            REG[k] = True
        hi = max(hi, midi[k])
    scale = {0, 2, 3, 5, 7, 8, 10} if mode_minor else {0, 2, 4, 5, 7, 9, 11}
    if mode_minor:
        scale |= {11, 9}          # raised 6/7 count as diatonic in minor
    tonic = song['tonic']
    diat_bars = 0; last_bar = -1; bar_ok = True
    for k in range(nn):
        pcs = chord_at(on_s[k]) if poly else [midi[k] % 12]
        chrom = any(((pc - tonic) % 12) not in scale for pc in pcs)
        if bar_idx[k] != last_bar:
            diat_bars = diat_bars + 1 if bar_ok else 0
            bar_ok = True; last_bar = bar_idx[k]
        if chrom:
            if diat_bars >= 4:
                UNP[k] = True
            bar_ok = False
    if poly:
        diss = {1, 2, 5, 6, 10, 11}
        for k in range(nn - 1):
            if wgt[k] < w_beat:
                continue
            pcs = chord_at(on_s[k] + 1e-3)
            low = [x for x in pcs if x != midi[k] % 12]
            bassn = int(bass_g[min(n - 1, int(on_s[k] / DT))]) % 12 if bass_g is not None else None
            dis = bassn is not None and ((midi[k] - bassn) % 12) in diss
            step = 1 <= abs(midi[k + 1] - midi[k]) <= 2
            if dis and step:
                bn2 = int(bass_g[min(n - 1, int(on_s[k + 1] / DT))]) % 12
                if ((midi[k + 1] - bn2) % 12) not in diss:
                    APP[k] = True

    # ---- (2) event value and (3)-(4) liking
    zIC = zs(np.nan_to_num(IC, nan=np.nanmean(IC))); zH = zs(np.nan_to_num(H, nan=np.nanmean(H)))
    b1, b2, b3, b4, b5 = p['beta']
    v = b1 * zIC + b2 * zH + b3 * zIC * zH + b4 * zIC ** 2 + b5 * zH ** 2
    v[0] = 0.0
    def T_at(s):
        return T[min(n - 1, max(0, int(round(s / DT))))]
    dT = np.array([max(0.0, T_at(on_s[k] - DT) - T_at(on_s[k] + beat_level * spq)) for k in range(nn)])
    dT = np.where(dT > 0.5, dT, 0.0)
    ints = np.diff(midi, prepend=midi[0])
    sig_seen = {}
    G = np.ones(nn)
    for k in np.where(arr)[0]:
        sig = (int(ints[k]), int(ints[k - 1]) if k else 0, int((midi[k] - tonic) % 12))
        G[k] = math.exp(-sig_seen.get(sig, 0) / p['N_hab'])
        sig_seen[sig] = sig_seen.get(sig, 0) + 1
    # consonance level S(t)
    if poly:
        C = -zs(R_g)
        Cbar = ema(C, 1.5)
        chg = np.r_[True, np.abs(np.diff(R_g)) > 1e-9]
        since = np.zeros(n); last = 0.0
        for i in range(n):
            if chg[i]:
                last = t[i]
            since[i] = t[i] - last
        S = 1 / (1 + np.exp(-(Cbar - 0.0))) * np.exp(-since / p['E_hab'])
        Xr = np.zeros(n); run = 0.0
        zr = zs(R_g)
        for i in range(n):
            run = run + DT if zr[i] > 1.5 else 0.0
            Xr[i] = max(0.0, run - ibi)
    else:
        S = np.zeros(n); Xr = np.zeros(n)
    # groove per bar
    bars = sorted(set(bar_idx))
    syn = melody_syncopation(song, levels)
    zS_bar = {bb: (syn.get(bb, 0.0) - synco_ref[0]) / max(synco_ref[1], 1e-6) for bb in bars}
    Tg = math.exp(-(math.log2((60.0 / ibi) / p['f_star'])) ** 2 / (2 * p['s_T'] ** 2))
    Gg_bar = {}
    for bb in bars:
        sel = bar_idx == bb
        # beat salience: share of felt-beat positions in the bar carrying a melody onset
        nb = max(1, int(round(barlen / beat_level)))
        hits = len(set(np.round(((pos[sel]) / beat_level)).astype(int)[np.isclose(pos[sel] % beat_level, 0)]))
        Bs = min(1.0, hits / nb)
        Gg_bar[bb] = Bs * Tg * math.exp(-(zS_bar[bb] - p['z_star']) ** 2 / (2 * p['w_z'] ** 2))
    bar_start_s = {bb: on_s[bar_idx == bb].min() for bb in bars}
    Gg = hold([bar_start_s[bb] for bb in bars], [Gg_bar[bb] for bb in bars], t, 0.0)
    Gg = np.where(playing, Gg, 0.0)

    kL = lambda u: np.where(u >= 0, (u / p['tau_L']) * np.exp(1 - u / p['tau_L']), 0.0)
    pulses = np.zeros(n); L = np.zeros(n); Rk = np.zeros(nn)
    note_step = {}
    for k in range(nn):
        note_step.setdefault(int(round(on_s[k] / DT)), []).append(k)
    k8 = int(8.0 / DT)
    W = A
    for i in range(n):
        base = p['a_S'] * S[i] + p['a_G'] * Gg[i] - p['a_X'] * Xr[i] + p['lam_W'] * W[i] / A_max
        for k in note_step.get(i, []):
            Lbar = L[max(0, i - k8):i].mean() if i > 0 else 0.0
            Pg = 1 / (1 + math.exp(-(Lbar - p['L0']) / p['w_P']))
            mult = 1 + p['kappa'] * (A_pre.get(k, 0.0) / A_max if arr[k] else 0.0)
            Rk[k] = G[k] * Pg * (v[k] + p['a_T'] * dT[k]) * mult
            pulses[i:] += Rk[k] * kL(t[i:] - t[i])
        L[i] = base + pulses[i]

    # ---- (5) arousal, (6) calm
    Xf = np.zeros(n); xf = 0.0
    imp = np.zeros(n)
    ICm = np.nanmean(IC)
    for k in range(nn):
        i = int(round(on_s[k] / DT))
        if i < n:
            ick = 0.0 if np.isnan(IC[k]) else IC[k] - ICm
            imp[i] += p['beta_I'] * ick + p['beta_P'] * PICK[k] + p['beta_U'] * UNP[k]
    for i in range(n):
        xf += imp[i]; xf -= DT * xf / p['tau_f']; Xf[i] = xf
    # window features
    k8 = int(8.0 / DT)
    dp = np.array([np.nanmax(mp[max(0, i - k8):i + 1]) - np.nanmin(mp[max(0, i - k8):i + 1]) for i in range(n)])
    stepm = np.diff(mp, prepend=mp[0])
    cplus = np.zeros(n); pi_ = np.zeros(n)
    held = np.zeros(n, bool)
    for k in np.where(pend)[0]:
        if (off_q[k] - on_q[k]) >= beat_level - 1e-6 or song['source'] == 'chorale':
            held[(t >= on_s[k]) & (t < off_s[k])] = True
    pausey = (~sounding) | held
    for i in range(n):
        lo = max(0, i - k4)
        seg = stepm[lo:i + 1]; up = seg[seg > 0].sum(); dn = -seg[seg < 0].sum()
        cplus[i] = max(0.0, (up - dn) / (up + dn)) if up + dn > 0 else 0.0
        pi_[i] = pausey[lo:i + 1].mean()
    # repetition per bar (rhythm full weight, pitch-interval half weight)
    rep_bar = {}; seen_r, seen_p = set(), set()
    for bb in bars:
        sel = np.where(bar_idx == bb)[0]
        rr = tuple(np.round(pos[sel], 3)) + tuple(np.round(off_q[sel] - on_q[sel], 3))
        pp_ = tuple(np.diff(midi[sel]))
        rep = (1.0 if rr in seen_r else 0.0) + (0.5 if (len(pp_) and pp_ in seen_p) else 0.0)
        rep_bar[bb] = min(1.0, rep); seen_r.add(rr); seen_p.add(pp_)
    q_g = hold([bar_start_s[bb] for bb in bars], [rep_bar[bb] for bb in bars], t, 0.0)
    q_g = ema(q_g, 4.0)
    strong = np.array([w >= w_beat for w in wgt])
    K = np.zeros(n)
    for i in range(n):
        sel = (on_s > t[i] - 4.0) & (on_s <= t[i])
        if sel.sum():
            K[i] = strong[sel].mean() - (~strong[sel]).mean()
    u = (p['beta_r'] * np.log(np.maximum(rho_e, 0.25) / p['rho0']) + p['beta_K'] * K
         + p['beta_W'] * (dp - 9) / 12 + p['beta_c'] * cplus - p['beta_pi'] * (pi_ - p['pi0'])
         - p['beta_q'] * (q_g - p['q0']))
    u = np.where(playing, u, -p['a_s'])
    Xs = np.zeros(n); hh = np.zeros(n); xs = 0.0; h_ = 0.0
    for i in range(n):
        xs += DT * (-xs + u[i] - p['kappa_h'] * h_) / p['tau_s']
        h_ += DT * (-h_ + xs) / p['tau_h']
        Xs[i] = xs; hh[i] = h_
    Symp = lowpass_kernel(u, p['tau_S'])
    calm = -Symp
    arousal = Xs + Xf

    # ---- (8) joinability per phrase
    phr = []; start = 0
    for k in range(nn):
        if pend[k]:
            phr.append((start, k)); start = k + 1
    song_range = midi.max() - midi.min()
    Bph = []
    for (s0, s1) in phr:
        idx = np.arange(s0, s1 + 1)
        ioi = np.diff(on_q[idx]) if len(idx) > 1 else np.array([1.0])
        ratios = ioi[1:] / ioi[:-1] if len(ioi) > 1 else np.array([1.0])
        okr = np.any([np.isclose(ratios, r, rtol=0.02) for r in (1, 2, 3, 0.5, 1 / 3)], axis=0).mean()
        cv = ioi.std() / ioi.mean() if ioi.mean() > 0 else 1.0
        span = on_q[idx[-1]] - on_q[idx[0]] + 1e-9
        nbeats = max(1, int(round(span / beat_level)))
        beat_hits = np.isclose(((on_q[idx] - pick) % beat_level), 0).sum()
        Aacc = min(1.0, beat_hits / nbeats)
        E = okr * (1 - min(cv, 1.0)) * Aacc
        TB = math.exp(-(math.log2(ibi / 0.55)) ** 2 / (2 * 0.4 ** 2))
        r_ = np.mean([rep_bar[bb] for bb in bars if bb <= bar_idx[idx[-1]]])
        Rp = 1 - math.exp(-3 * r_)
        prange = midi[idx].max() - midi[idx].min()
        V = math.exp(-max(0, song_range - 12) ** 2 / 8) * math.exp(-max(0, prange - 9) ** 2 / 8)
        iv = np.abs(np.diff(midi[idx])) if len(idx) > 1 else np.array([0])
        St = (iv <= 2).mean() * math.exp(-2 * (iv >= 5).mean())
        dur_s = off_s[idx[-1]] - on_s[idx[0]]
        Pb = math.exp(-max(0, dur_s - 5) ** 2 / 8)
        terms = np.array([E, TB, Rp, V, St, Pb])
        Bph.append(dict(B=float(np.exp(np.mean(np.log(np.maximum(terms, 1e-3))))), E=E, TB=TB, Rp=Rp,
                        V=V, St=St, Pb=Pb, t0=float(on_s[idx[0]]), t1=float(off_s[idx[-1]]), dur=float(dur_s)))
    Bg = hold([b_['t0'] for b_ in Bph], [b_['B'] for b_ in Bph], t, 0.0)
    Bg = np.where(playing, Bg, np.nan)

    # ---- (9) peak hazards by Monte Carlo listeners
    k12 = int(12.0 / DT)
    Hh = ex['h_ltm'] if p['hazard_entropy'] == 'ltm' else H
    if p['hazard_entropy'] == 'resid' and p.get('H_base') is not None:
        base = np.asarray(p['H_base']); idx = np.minimum(np.arange(nn), len(base) - 1)
        Hh = H - base[idx]                     # entropy above what an opening/position normally carries
    Hn = hold(on_s, np.nan_to_num(Hh, nan=np.nanmean(Hh)), t, np.nanmean(Hh))
    Hbar = np.array([Hn[max(0, i - k12):i + 1].mean() for i in range(n)]); zHbar = zs(Hbar)
    dIC = np.zeros(n); zR = np.zeros(n); evU = np.zeros(n); evR = np.zeros(n); evA = np.zeros(n)
    zRk = zs(Rk)
    spread = int(1.0 / DT)
    for k in range(nn):
        i = int(round(on_s[k] / DT))
        prior = zIC[(on_s >= on_s[k] - 12) & (on_s < on_s[k])]
        d = zIC[k] - (prior.mean() if len(prior) else 0.0)
        sl = slice(i, min(n, i + spread))
        dIC[sl] = np.maximum(dIC[sl], d); zR[sl] = np.maximum(zR[sl], zRk[k])
        if UNP[k]: evU[sl] = 1
        if REG[k]: evR[sl] = 1
        if APP[k]: evA[sl] = max(1.0, wgt[k] / w_beat)
    Tdot = np.array([slope(T[max(0, i - k12):i + 1]) for i in range(n)]); zTdot = zs(Tdot)
    F_line = np.zeros(n); F_song = np.zeros(n)
    for k in np.where(pend)[0]:
        F_line[(t >= min(on_s[k], off_s[k] - 1.0)) & (t <= off_s[k])] = 1   # closing note (at least its last 1 s)
    F_song[(t >= T_end - 2.0) & (t <= T_end)] = 1
    F_sect = np.zeros(n)
    slow = 1.0 if 60.0 / ibi < 80 else 0.0
    lg = lambda pr: math.log(pr / (1 - pr))
    ac = lg(p['chill_rate'] * DT / 60); at = lg(p['tear_rate'] * DT / 60)
    burn = np.minimum(1.0, t / 12.0)            # windowed terms need 12 s of music before they count fully
    lin_c = (ac + burn * (p['b_H'] * zHbar + p['b_S'] * dIC + p['b_HS'] * zHbar * dIC + p['b_T'] * zTdot)
             + p['b_A'] * A / A_max + p['b_R'] * zR + p['b_U'] * evU + p['b_REG'] * evR
             + p['d_line'] * F_line + p['d_section'] * F_sect + p['d_song'] * F_song)
    lin_t = (at + p['g_A'] * evA + p['g_M'] * float(mode_minor) + p['g_V'] * slow + p['g_T'] * zs(T)
             + p['d_line'] * F_line + p['d_section'] * F_sect + p['d_song'] * F_song)
    lin_c = np.where(playing, lin_c, -30); lin_t = np.where(playing, lin_t, -30)
    rng = np.random.default_rng(seed)
    NL = p['n_listeners']; ui = rng.normal(0, p['sd_listener'], NL)
    Rc = np.zeros(NL); Rt = np.zeros(NL)
    chill = np.zeros(n); tear = np.zeros(n)
    for i in range(n):
        pc = 1 / (1 + np.exp(-(lin_c[i] + ui - p['rho_ref'] * Rc)))
        pt = 1 / (1 + np.exp(-(lin_t[i] + ui - p['rho_ref'] * Rt)))
        ec = rng.random(NL) < pc; et = rng.random(NL) < pt
        chill[i] = ec.mean(); tear[i] = et.mean()
        Rc = Rc * math.exp(-DT / p['tau_chill']) + ec
        Rt = Rt * math.exp(-DT / p['tau_tear']) + et
    # per-minute population rates
    chill_rate = chill / DT * 60; tear_rate = tear / DT * 60

    return dict(t=t, playing=playing, T_end=T_end, ibi=ibi, beat_bpm=60 / ibi, spq=spq,
                W=W, A_max=A_max, b=b, L=L, arousal=arousal, Xs=Xs, Xf=Xf, calm=calm, u=u,
                B=Bg, Bph=Bph, chill=chill_rate, tear=tear_rate, T=T, Gg=Gg, S=S,
                notes=dict(on_s=on_s, off_s=off_s, midi=midi, pend=pend, wgt=wgt, IC=IC, H=H,
                           IC_ltm=ex['ic_ltm'], IC_stm=ex['ic_stm'], H_ltm=ex['h_ltm'], H_stm=ex['h_stm'],
                           h_when=ex['h_when'], v=v, R=Rk, PICK=PICK, UNP=UNP, REG=REG, APP=APP,
                           arr=arr, A_pre=A_pre, bar=bar_idx),
                flags=dict(poly=poly, minor=mode_minor, tensile=ts_g is not None))


def melody_syncopation(song, levels):
    """LHL-style melody syncopation per bar: a note sustained (or followed by a rest) across a
    stronger metrical position than its own onset adds (w_strong - w_onset)."""
    from corpora import metric_weight
    barlen = levels[0]; pick = song.get('pickup', 0.0); step = levels[-1]
    out = {}
    mel = song['melody']
    for j, nt in enumerate(mel):
        if nt['rest']:
            continue
        on = nt['on']; end = mel[j + 1]['on'] if j + 1 < len(mel) else on + nt['dur']
        # extend through following rests
        jj = j + 1
        while jj < len(mel) and mel[jj]['rest']:
            end = mel[jj]['on'] + mel[jj]['dur']; jj += 1
        pos = (on - pick) % barlen if pick > 0 else on % barlen
        w0 = metric_weight(pos, levels)
        wmax = 0.0; x = on + step
        while x < end - 1e-6:
            px = (x - pick) % barlen if pick > 0 else x % barlen
            wmax = max(wmax, metric_weight(px, levels)); x += step
        bb = int(math.floor((on - pick) / barlen + 1e-9)) + (1 if pick > 0 else 0)
        if wmax > w0:
            out[bb] = out.get(bb, 0.0) + (wmax - w0)
        else:
            out.setdefault(bb, 0.0)
    return out
