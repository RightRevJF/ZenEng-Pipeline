"""J3's measures (PREDICTION.md, 41cfbb69). Notes only; no outcome.
voice: list of (onset beats, duration beats, MIDI pitch); acc: list of tracks, each a list of (onset, duration, pitch); drums never passed in."""
import math, statistics
import numpy as np

VOICE_WORDS = ("vocal", "voice", "vox", "melody", "sing", "lyric")


def _r12(x):
    return int(round(x * 12))


def all_measures(voice, acc, bpb):
    voice = sorted([n for n in voice if n[1] > 0]); acc = [sorted([n for n in t if n[1] > 0]) for t in acc]; acc = [t for t in acc if t]
    if len(voice) < 24 or not acc: return None
    v0, v1 = voice[0][0], voice[-1][0] + voice[-1][1]
    b0 = math.floor(v0 / bpb) * bpb; span = 8 * bpb
    accs = [[n for n in t if v0 <= n[0] < v1] for t in acc]
    a_on = set(_r12(n[0]) for t in accs for n in t); v_on = set(_r12(n[0]) for n in voice)
    out = dict(OFF_VOICE=(len(a_on - v_on) / len(a_on)) if a_on else np.nan)
    beats = max(v1 - v0, 1e-9); out["MOVE"] = len(a_on) / beats
    tex, areg, vreg = [], [], []
    w = b0
    while w < v1:
        vw = [n for n in voice if w <= n[0] < w + span]
        aw = [[n for n in t if w <= n[0] < w + span] for t in accs]
        a_cnt = len(set(_r12(n[0]) for t in aw for n in t))
        if len(vw) >= 12 or a_cnt >= 12:
            tex.append(sum(1 for t in aw if t))
            ap = [n[2] for t in aw for n in t]
            if ap: areg.append(statistics.median(ap))
        if len(vw) >= 12: vreg.append(statistics.median([n[2] for n in vw]))
        w += span
    out["TEXTURE_CHANGE"] = float(np.std(tex)) if len(tex) >= 2 else np.nan
    out["ACC_REGISTER_CHANGE"] = float(np.std(areg)) if len(areg) >= 2 else np.nan
    out["VOICE_REGISTER_CHANGE"] = float(np.std(vreg)) if len(vreg) >= 2 else np.nan
    out["n_windows"] = len(tex); out["n_acc_tracks"] = len(accs)
    return out


def pick_voice(tracks):
    """tracks: list of dict(name, program, is_drum, notes=[(on, dur, p)], mono=share of sounding 16ths with one pitch). Returns (index, how) or (None, None)."""
    cand = [i for i, t in enumerate(tracks) if not t["is_drum"] and len(t["notes"]) >= 100]
    named = [i for i in cand if any(w in (tracks[i]["name"] or "").lower() for w in VOICE_WORDS)]
    if named: return max(named, key=lambda i: len(tracks[i]["notes"])), "name"
    mono = [i for i in cand if tracks[i]["mono"] >= 0.9 and np.mean([n[2] for n in tracks[i]["notes"]]) >= 60 and not (32 <= tracks[i]["program"] <= 39)]
    if mono: return max(mono, key=lambda i: len(tracks[i]["notes"])), "monophonic"
    return None, None
