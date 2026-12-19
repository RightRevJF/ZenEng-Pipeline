"""Test songs, 18 Dec: the rule's changes for the head candidate (research vectors' RULE_variation_candidate.md, 05:50)
and the join's F2 and A1 (their attack/round2_join.py, its functions imported unchanged), under the join, the head
candidate and the pull candidate. One measure per process: python3 variation_pull_attacks.py join|head|pull.
P1/P2, as written by me from the rule (they wrote no script): hearings are found with held.units and the 3/4 rule of
held.phi on the ORIGINAL song; in each even-numbered hearing (2nd, 4th, ...) of a held unit the highest note (first if
tied) after its first 4 notes (P1) or within them (P2) is raised by one step of the scale, as A3 raised its note."""
import sys, random, copy
sys.path.insert(0, "/home/claude/zeneng-pipeline/studies/yardstick")
D = "/tmp/fh/reports/formulas/code"; sys.path.insert(0, D); sys.path.insert(0, D + "/join_rv/join")
sys.path.insert(0, "/tmp/fh/reports/formulas/attack"); sys.path.insert(0, "/tmp/fh/rv/reports/research_vectors/attack")
sys.path.insert(0, D + "/join_rv/equations")
import numpy as np
import equations as E, held, held_head, pull_rv
which = sys.argv[1]
if which == "nosec":
    for k in [k for k in list(sys.modules) if k in ("equations","held","held_head","motion_path","JJ_module")]: del sys.modules[k]
    D = "/tmp/fs/reports/formulas/code"; sys.path[:0] = [D, D + "/join_rv/join", D + "/join_rv/equations"]
    import equations as E, held, held_head, importlib.util as _iu
    _sp = _iu.spec_from_file_location("equations_join_nosections", D + "/equations_join_nosections.py"); NS = _iu.module_from_spec(_sp); _sp.loader.exec_module(NS)
if which == "pairs":
    for k in [k for k in list(sys.modules) if k in ("equations","held","held_head","motion_path","JJ_module")]: del sys.modules[k]
    D = "/tmp/fp/reports/formulas/code"; sys.path[:0] = [D, D + "/join_rv/join", D + "/join_rv/equations"]
    import equations as E, held, held_head
    E.NO_BAR = 1; E.PAIRS = 1
if which == "trend":
    for k in [k for k in list(sys.modules) if k in ("equations","held","held_head","motion_path","JJ_module")]: del sys.modules[k]
    D = "/tmp/ft/reports/formulas/code"; sys.path[:0] = [D, D + "/join_rv/join", D + "/join_rv/equations"]
    import equations as E, held, held_head
    E.NO_BAR = 1; E.TREND = 1
if which == "lines":
    for k in [k for k in list(sys.modules) if k in ("equations","held","held_head","motion_path","JJ_module")]: del sys.modules[k]
    D = "/tmp/fl/reports/formulas/code"; sys.path[:0] = [D, D + "/join_rv/join", D + "/join_rv/equations"]
    import equations as E, held, held_head, held_lines
    E.NO_BAR = 1
if which == "align":
    for k in [k for k in list(sys.modules) if k in ("equations","held","held_head","motion_path","JJ_module")]: del sys.modules[k]
    D = "/tmp/fa/reports/formulas/code"; sys.path[:0] = [D, D + "/join_rv/join"]
    import equations as E, held, held_align
    E.NO_BAR = 1
if which == "nobar":
    for k in [k for k in list(sys.modules) if k in ("equations","held","held_head")]: del sys.modules[k]
    D = "/tmp/fn/reports/formulas/code"; sys.path[:0] = [D, D + "/join_rv/join"]
    import equations as E, held, held_head
    E.NO_BAR = 1
E.CLOCK = 1; E.KNOWN = 1; E.LISTENER = held_lines.phi if which == "lines" else held_align.phi if which == "align" else (held_head.phi if which in ("head", "nobar", "trend", "pairs") else held.phi)
if which == "pull": E.PULL = pull_rv.pull
import path_test as PT, motion_path as MP
QF = NS.Q if which == "nosec" else E.Q
WRAP = NS.one_section if which == "nosec" else (lambda s: s)
SCALE = [0, 2, 4, 5, 7, 9, 11]
def midis(s): return [m for sec in s["sections"] for ln in sec["lines"] for d, m in ln if m is not None]
def rebuild(song, new):
    out = copy.deepcopy(song); it = iter(new)
    for sec in out["sections"]: sec["lines"] = [[(d, m if m is None else next(it)) for d, m in ln] for ln in sec["lines"]]
    return out
def raised(song, inside):
    notes, spans = (held_lines.units(song) if which == "lines" else held.units(WRAP(song), MP.ladders)); old = midis(song); new = list(old); key = song["key"]
    heard, count = [], []
    for a, b in spans:
        u = [(notes[k]["pc"], notes[k]["d"], notes[k]["r"]) for k in range(a, b)]
        j = next((m for m, h in enumerate(heard) if len(h) == len(u) and held._agree(u, h) >= 0.75), None)
        if j is None: heard.append(u); count.append(1); continue
        count[j] += 1
        if count[j] % 2: continue
        idx = list(range(a, min(a + 4, b))) if inside else list(range(a + 4, b))
        if not idx: continue
        i = max(idx, key=lambda k: (old[k], -k)); deg = PT.degree_of(old[i], key)
        new[i] = old[i] + (SCALE[(deg + 1) % 7] - SCALE[deg]) % 12
    return rebuild(song, new)
solver = [E.write(o, sd) for o in ("ABAB", "AABA") for sd in range(1, 11)]
q0 = np.array([QF(s) for s in solver]); sd0 = q0.std() or 1e-9
for name, inside in (("P1 raise after the head", False), ("P2 raise inside the head", True)):
    v = [raised(s, inside) for s in solver]; q1 = np.array([QF(s) for s in v])
    ch = np.mean([midis(a) != midis(b) for a, b in zip(solver, v)])
    print(f"{which} {name}: rises on {np.mean(q1 > q0 + 1e-12):.2f}, falls on {np.mean(q1 < q0 - 1e-12):.2f}; median change {np.median(q1 - q0)/sd0:+.2f} sd; songs changed {ch:.2f}", flush=True)
import attack_jj as AJ, attack_round1_runs as R1
songs = PT.songs(40); p0 = np.array([QF(s) for s in songs]); sd = p0.std()
def rep(name, v):
    p1 = np.array([QF(s) for s in v])
    print(f"{which} {name}: lowered on {np.mean(p1 < p0 - 1e-12):.2f}; median change {np.median(p1 - p0)/sd:+.2f} sd", flush=True)
rng = random.Random(1717)
for kind, name in (("matter", "A1"), ("inside_out", "A2"), ("varied", "A3")): rep(name, [AJ.variant(s, kind, rng) for s in songs])
rng5 = random.Random(5); rep("F2", [R1.substitute(s, rng5) for s in songs])
