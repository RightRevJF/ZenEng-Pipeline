"""Experiments for speech_coupling.md.  Run:  python3 run_all.py  (about 8 min)
Writes results_q1.json and results_q2.json and prints tables to stdout."""
import json, numpy as np
from aligner import run

KINDS = ['dactylic', 'trochaic', 'iambic', 'anapestic', 'mixed']
# w = 111 ms = half a 4.5 Hz syllable cycle (Assaneo & Poeppel 2018): first-principles width
BASE = dict(gamma=0.5, alpha=0.5, w=111.0, lam_D=0.5, T=0.3)
NL = 300
r3 = lambda x: [round(v, 3) for v in x]


def q1():
    rows = []
    for metre, rhos, bpm in [('3/4', [2.33, 2.75], 100), ('6/8', [3.0, 3.6], 70)]:
        for kind in KINDS:
            for rho in rhos:
                rows.append(run(metre, kind, rho, bpm, nlines=NL, **BASE))
    sweeps = dict(gamma=[0.0, 1.0], alpha=[0.0, 1.0], lam_D=[0.25, 1.0], T=[None, 0.6],
                  f_short=[0.3], fw=[0.3, 0.6])
    for metre, rho, bpm in [('3/4', 2.33, 100), ('3/4', 2.75, 100), ('6/8', 3.3, 70)]:
        for k, vals in sweeps.items():
            for v in vals:
                kw = dict(BASE); kw[k] = v
                r = run(metre, 'mixed', rho, bpm, nlines=NL, **kw); r['sweep'] = k
                rows.append(r)
    return rows


def q2():
    rows = []
    for metre, bpms in [('3/4', [60, 90, 120, 150, 180, 210]), ('6/8', [45, 60, 75, 90, 110, 130]),
                        ('4/4', [70, 90, 110, 130, 150, 170])]:
        rho = {'3/4': 2.33, '6/8': 3.3, '4/4': 3.2}[metre]
        for w in [60.0, 111.0, 160.0]:
            for bpm in bpms:
                for kind in ['trochaic', 'mixed']:
                    kw = dict(BASE); kw.update(w=w)
                    rows.append(run(metre, kind, rho, bpm, nlines=200, **kw))
    for metre, bpm in [('3/4', 100), ('6/8', 70), ('4/4', 110)]:
        for fs in [0.0, 0.3, 0.6]:
            kw = dict(BASE); kw.update(f_short=fs)
            r = run(metre, 'mixed', {'3/4': 2.33, '6/8': 3.3, '4/4': 3.2}[metre], bpm, nlines=400, **kw)
            r['sweep'] = 'f_short'; rows.append(r)
    return rows


if __name__ == '__main__':
    a = q1(); json.dump(a, open('results_q1.json', 'w'), indent=1)
    print('Q1 main grid (BASE)')
    for r in a:
        if 'sweep' not in r:
            print(f"{r['metre']} {r['kind']:9s} rho={r['rho']:<4} p={r['p_stress']:.2f} S/bar={r['stresses_per_sung_bar']:.2f} "
                  f"ceil={r['ceiling']:.2f} slots={r3(r['share_by_slot'])} mid={r3(r['midline_by_slot'])} "
                  f"early1={r['early_entry_given_initial_stress']} ant={r['anticipation_share']} late={r['delay_share']}")
    print('Q1 sweeps (mixed English)')
    for r in a:
        if 'sweep' in r:
            print(f"{r['metre']} rho={r['rho']} {r['sweep']}={r.get(r['sweep'])} slots={r3(r['share_by_slot'])} "
                  f"mid={r3(r['midline_by_slot'])} early1={r['early_entry_given_initial_stress']} ant={r['anticipation_share']}")
    b = q2(); json.dump(b, open('results_q2.json', 'w'), indent=1)
    print('Q2')
    for r in b:
        print(f"{r['metre']} {r['kind']:8s} w={r['w']:<5} bpm={r['bpm']:<4} fshort={r.get('f_short',0)} "
              f"early1={r['early_entry_given_initial_stress']} early8={r['early_by_eighth_given_initial_stress']} "
              f"ant={r['anticipation_share']} late={r['delay_share']} E/(E+L)={r['early_over_early_plus_late']} "
              f"snap={r['snap_share']} snap|short={r['snap_share_short_stressed']} beat1={r['beat1']}")
