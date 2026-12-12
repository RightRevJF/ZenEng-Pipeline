"""T1 (the theory track): the spectrum an arrangement's notes would radiate, and the arena's own sound measures read on it.
Research vectors, 12 Dec 2026. Derivation: reports/research_vectors/T1_from_the_page_to_the_sound.md. Nothing here is fitted to any song.

Usage:  python3 -I t1_arrangement_spectrum.py song.mid [--preview] [--flat]
        --preview  cut partials at 11.025 kHz (the arena's 22 kHz previews); default 16 kHz (whole recordings)
        --flat     the velocity-free variant: every note at one level (declared in advance as secondary)
Prints one JSON row: the six columns of the arena's concentrated_spectrum, the low band, events a second, and the counts.
Combine rows across songs with conc_scores(rows) to get the arena's rank-normal CONC within a set.

Every constant below is from acoustics or hearing, stated with its source; none is from a liked song.
  Frames: 2048 samples at 44.1 kHz, hop 1024 (Essentia's music extractor default for frame features).
  Bark bands: 27 bands on Zwicker's critical-band edges (Essentia BarkBands); mel bands: 40 triangular bands, 0 to 22050 Hz.
  Central moments over the band index (Essentia CentralMoments / DistributionShape on band energies).
  Spectral centroid: on power weighted by the inverse 40-phon equal-loudness contour (Essentia applies an equal-loudness
    filter to spectral_centroid); here the ISO 226:2003 40-phon contour, approximated by its standard closed form.
  MIDI velocity and CC7 to level: 40 log10(v/127) dB (the General MIDI / DLS default curve).
  Instrument source spectra: partial n at slope s dB per octave, a_n(dB) = s * log2(n), by General MIDI family (table FAMILY;
    slopes after Fletcher and Rossing, The Physics of Musical Instruments, 1998, and Meyer, Acoustics and the Performance of
    Music, 2009: bowed strings and organ about -6, plucked about -9, flute about -12, reeds about -8, clarinet's even
    partials 20 dB down, brass and piano brighter as they are played louder: s = -12 + 6 * v). To be checked line by line
    against those texts before the run of record; declared as stated values meanwhile.
  Envelopes: sustained families hold to the note's end plus 0.1 s; struck and plucked families decay exponentially
    (piano T60 = 15 * (f/55)^-0.6 s within 0.5 to 20 s; guitar 3 s; plucked bass 4 s; mallets 1.5 s), damped at note end + 0.2 s.
  Drums (GM channel 10): band-limited noise by drum, energy spread evenly over its bands' frequencies, decay per drum (DRUMS).
"""
import json
import math
import sys

import numpy as np

SR, N_FFT, HOP = 44100, 2048, 1024
FR = HOP / SR
BARK_EDGES = [0, 50, 100, 150, 200, 300, 400, 510, 630, 770, 920, 1080, 1270, 1480, 1720, 2000, 2320, 2700, 3150,
              3700, 4400, 5300, 6400, 7700, 9500, 12000, 15500, 20500, 27000]
N_MEL = 40


def _hz_to_mel(f):
    return 1127.0 * np.log1p(np.asarray(f, float) / 700.0)


_MEL_PTS = 700.0 * (np.exp(np.linspace(0, _hz_to_mel(22050.0), N_MEL + 2) / 1127.0) - 1)


def mel_weights(f):
    """Triangular mel filter weights of one frequency over the 40 bands."""
    w = np.zeros(N_MEL)
    for b in range(N_MEL):
        lo, c, hi = _MEL_PTS[b], _MEL_PTS[b + 1], _MEL_PTS[b + 2]
        if lo < f < hi:
            w[b] = (f - lo) / (c - lo) if f <= c else (hi - f) / (hi - c)
    return w


def bark_index(f):
    for b in range(27):
        if BARK_EDGES[b] <= f < BARK_EDGES[b + 1]:
            return b
    return None


def el_weight(f):
    """Inverse of the 40-phon equal-loudness contour, as a power weight (A-weighting's closed form, which tracks the
    40-phon contour; IEC 61672). Stated approximation."""
    f2 = f * f
    ra = (12194.0 ** 2 * f2 * f2) / ((f2 + 20.6 ** 2) * math.sqrt((f2 + 107.7 ** 2) * (f2 + 737.9 ** 2)) * (f2 + 12194.0 ** 2))
    return ra * ra * 10 ** (2.0 / 10)


# General MIDI family (program // 8) -> (slope dB/oct or 'brass', envelope, special)
FAMILY = {
    0: ("level", "piano", None), 1: (-12, "mallet", None), 2: (-6, "sustain", None), 3: (-9, "guitar", None),
    4: (-9, "bass", None), 5: (-6, "sustain", None), 6: (-6, "sustain", None), 7: ("level", "sustain", None),
    8: (-8, "sustain", None), 9: (-12, "sustain", None), 10: (-6, "sustain", None), 11: (-9, "sustain", None),
    12: (-9, "sustain", None), 13: (-9, "guitar", None), 14: (-12, "mallet", None), 15: (None, None, None),
}
SPECIAL = {71: "clarinet", 45: "pizz", 46: "harp", 47: "timpani", 52: "voice", 53: "voice", 54: "voice", 33: "bass",
           38: "synthbass", 39: "synthbass"}
# GM drum key -> (list of (lo_hz, hi_hz, relative dB)), decay T60 s
DRUMS = {
    "kick": ([(40, 120, 0), (2000, 4000, -20)], 0.3), "snare": ([(150, 250, 0), (1000, 8000, -3)], 0.25),
    "hat": ([(6000, 14000, 0)], 0.1), "openhat": ([(6000, 14000, 0)], 0.6), "cymbal": ([(3000, 16000, 0)], 2.0),
    "tom": ([(80, 300, 0)], 0.4), "perc": ([(500, 5000, 0)], 0.2),
}


def drum_kind(k):
    if k in (35, 36):
        return "kick"
    if k in (37, 38, 39, 40):
        return "snare"
    if k in (42, 44):
        return "hat"
    if k == 46:
        return "openhat"
    if k in (49, 51, 52, 53, 55, 57, 59):
        return "cymbal"
    if k in (41, 43, 45, 47, 48, 50):
        return "tom"
    return "perc"


def db_to_pow(db):
    return 10 ** (db / 10.0)


def vel_db(v):
    return 40.0 * math.log10(max(v, 1) / 127.0)


def note_profile(program, pitch, vel, fmax):
    """Band energies of one note at unit envelope: (bark[27], mel[40], low_energy, total_energy, centroid numerator, EL power)."""
    fam = FAMILY[program // 8]
    sp = SPECIAL.get(program)
    if fam[0] is None:
        return None
    f0 = 440.0 * 2 ** ((pitch - 69) / 12.0)
    v = vel / 127.0
    slope = -12 + 6 * v if fam[0] == "level" or program // 8 == 7 else fam[0]
    if sp == "voice":
        slope = -12
    bark, mel = np.zeros(27), np.zeros(N_MEL)
    low = tot = cnum = cden = 0.0
    n = 1
    while n * f0 < fmax and n <= 60:
        f = n * f0
        db = slope * math.log2(n)
        if sp == "clarinet" and n % 2 == 0:
            db -= 20
        p = db_to_pow(db)
        b = bark_index(f)
        if b is not None:
            bark[b] += p
        mel += p * mel_weights(f)
        tot += p
        if 20 <= f < 150:
            low += p
        w = el_weight(f)
        cnum += f * p * w
        cden += p * w
        n += 1
    return bark, mel, low, tot, cnum, cden


def drum_profile(key, fmax):
    bands, _ = DRUMS[drum_kind(key)]
    bark, mel = np.zeros(27), np.zeros(N_MEL)
    low = tot = cnum = cden = 0.0
    for lo, hi, rel in bands:
        hi = min(hi, fmax)
        if hi <= lo:
            continue
        fs = np.geomspace(lo, hi, 24)
        p = db_to_pow(rel) / len(fs)
        for f in fs:
            b = bark_index(f)
            if b is not None:
                bark[b] += p
            mel += p * mel_weights(f)
            tot += p
            if 20 <= f < 150:
                low += p
            w = el_weight(f)
            cnum += f * p * w
            cden += p * w
    return bark, mel, low, tot, cnum, cden


def envelope(kind, f0, dur, n_frames_after_on):
    t = np.arange(n_frames_after_on) * FR
    if kind in ("sustain", "voice", "synthbass", None):
        return (t <= dur + 0.1).astype(float)
    t60 = {"guitar": 3.0, "bass": 4.0, "mallet": 1.5, "pizz": 0.5, "harp": 3.0, "timpani": 2.0}.get(kind)
    if kind == "piano":
        t60 = min(20.0, max(0.5, 15.0 * (f0 / 55.0) ** -0.6))
    env = 10 ** (-3 * t / t60)  # power falls 60 dB in t60
    env[t > dur + 0.2] = 0.0
    return env


def analyse(path, preview=False, flat=False):
    import pretty_midi
    pm = pretty_midi.PrettyMIDI(path)
    fmax = 11025.0 if preview else 16000.0
    end = pm.get_end_time()
    nfr = int(end / FR) + 2
    BARK, MEL = np.zeros((nfr, 27)), np.zeros((nfr, N_MEL))
    LOW, TOT, CNUM, CDEN = (np.zeros(nfr) for _ in range(4))
    onsets = []
    cache = {}
    for inst in pm.instruments:
        cc7 = [c.value for c in inst.control_changes if c.number == 7]
        gain_db = 0.0 if flat or not cc7 else vel_db(cc7[0])
        for nt in inst.notes:
            dur = max(nt.end - nt.start, 0.02)
            onsets.append(nt.start)
            vel = 100 if flat else nt.velocity
            if inst.is_drum:
                key = ("d", nt.pitch, fmax)
                prof = cache.get(key) or cache.setdefault(key, drum_profile(nt.pitch, fmax))
                t60 = DRUMS[drum_kind(nt.pitch)][1]
                n_after = int((t60 + 0.05) / FR) + 1
                t = np.arange(n_after) * FR
                env = 10 ** (-3 * t / t60)
            else:
                key = (inst.program, nt.pitch, vel if inst.program // 8 in (0, 7) else 0, fmax)
                prof = cache.get(key) or cache.setdefault(key, note_profile(inst.program, nt.pitch, vel, fmax))
                if prof is None:
                    continue
                f0 = 440.0 * 2 ** ((nt.pitch - 69) / 12.0)
                fam = FAMILY[inst.program // 8]
                kind = SPECIAL.get(inst.program) if SPECIAL.get(inst.program) in ("pizz", "harp", "timpani", "voice", "synthbass", "bass") else fam[1]
                life = dur + (20.0 if kind == "piano" else 4.0)
                n_after = int(life / FR) + 1
                env = envelope(kind, f0, dur, n_after)
            level = db_to_pow((0.0 if flat else vel_db(nt.velocity)) + gain_db)
            i0 = int(nt.start / FR)
            i1 = min(nfr, i0 + len(env))
            e = env[: i1 - i0] * level
            if not e.any():
                continue
            bark, mel, low, tot, cnum, cden = prof
            BARK[i0:i1] += np.outer(e, bark)
            MEL[i0:i1] += np.outer(e, mel)
            LOW[i0:i1] += e * low
            TOT[i0:i1] += e * tot
            CNUM[i0:i1] += e * cnum
            CDEN[i0:i1] += e * cden
    live = TOT > TOT.max() * 1e-6 if TOT.max() > 0 else TOT > 0
    if live.sum() < 10:
        return None

    def moments(E):
        idx = np.arange(E.shape[1])
        w = E / E.sum(axis=1, keepdims=True)
        mu = (w * idx).sum(axis=1)
        d = idx[None, :] - mu[:, None]
        m2 = (w * d ** 2).sum(axis=1)
        m3 = (w * d ** 3).sum(axis=1)
        m4 = (w * d ** 4).sum(axis=1)
        return m2, m3 / np.maximum(m2, 1e-12) ** 1.5, m4 / np.maximum(m2, 1e-12) ** 2 - 3.0

    B, M = BARK[live], MEL[live]
    _, bsk, bku = moments(B)
    msp, _, _ = moments(M)
    Mf = np.maximum(M, 1e-12)
    flat_db = 10 * np.log10(np.exp(np.log(Mf).mean(axis=1)) / Mf.mean(axis=1))
    crest = M.max(axis=1) / np.maximum(M.mean(axis=1), 1e-12)
    cen = CNUM[live] / np.maximum(CDEN[live], 1e-12)
    ons = sorted(onsets)
    merged = [t for i, t in enumerate(ons) if i == 0 or t - ons[i - 1] > 0.03]
    span = max(ons[-1] - ons[0], 1.0) if ons else 1.0
    return {
        "melbands_flatness_db.mean": float(flat_db.mean()), "barkbands_kurtosis.mean": float(bku.mean()),
        "barkbands_skewness.mean": float(bsk.mean()), "melbands_crest.mean": float(crest.mean()),
        "melbands_spread.mean": float(msp.mean()), "spectral_centroid.mean": float(cen.mean()),
        "low_share.mean": float((LOW[live] / TOT[live]).mean()), "events_per_second": len(merged) / span,
        "frames": int(live.sum()), "notes": len(onsets), "preview": preview, "flat": flat,
    }


def conc_scores(rows):
    """The arena's concentrated_spectrum (studies/arena/candidates/sound.py, _conc) on computed rows of one set."""
    from scipy.stats import rankdata, norm
    pos = ['melbands_flatness_db.mean', 'barkbands_kurtosis.mean', 'barkbands_skewness.mean', 'melbands_crest.mean']
    neg = ['melbands_spread.mean', 'spectral_centroid.mean']

    def z(v):
        v = np.asarray(v, float)
        return norm.ppf((rankdata(v) - 0.5) / len(v))
    parts = [z([r[c] for r in rows]) for c in pos] + [-z([r[c] for r in rows]) for c in neg]
    return z(np.mean(parts, axis=0))


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    print(json.dumps(analyse(args[0], preview="--preview" in sys.argv, flat="--flat" in sys.argv)))
