"""The conformance check every wrapper must pass before read_join.py will take it (the maintainer's word of 25 Dec 10:26).
Judging research, 25 Dec 2026. WRITTEN 25 DEC; SELF-TESTED ON TOYS ONLY.

    python3 conform.py <name> <wrapper.py>      # writes ../P_proof_instruments/CONFORMS_<name>.txt only if every check passes
    python3 conform.py --selftest

It runs the wrapper on twelve songs of its own (made up here by stated rule and seed, and not on any instrument), so
passing it reads nothing that the 27th will read. Only pass or fail is printed: no value the wrapper gives is shown.
Checks:
  C1 form     V is callable; ROUTES keys are among R1..R6; CONSTANTS entries are [value, source] or [value, source,
              shared_as]; ../P_proof_instruments/CONSTANTS_<name>.json exists and equals CONSTANTS
  C2 the door the record is read only by ../P_join_interface/adapters.py: a song handed over is a trap that records any
              access to it from outside adapters.py (such an access is a failure)
  C3 nothing else changes the verdict: copies whose key, metre, chords, section kinds, id and meta are altered (the
              sound unchanged) give bit-identical outputs; and the wrapper does not change the song it is handed
  C4 outputs  V and R1..R4 finite numbers; R5 an integer 0..11; R6 a sorted list of distinct note indices in range
  C5 repeat   two runs in fresh processes give the same fingerprint
"""
import sys, os, json, math, hashlib, subprocess, importlib.util, copy, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
PI = os.path.join(HERE, "..", "P_proof_instruments"); JI = os.path.join(HERE, "..", "P_join_interface")
sys.path.insert(0, JI); sys.path.insert(0, HERE)
import adapters as AD
import build_parting as BP
ADAPTERS = os.path.abspath(AD.__file__).replace(".pyc", ".py")

def conformance_songs():
    out = []
    for k in range(2):
        a = BP.walks(100 + k, "conform", [5, 2, 6, 1, 3, 5, 2, 1])
        out.append(BP.song(f"C_even_{k}", [BP.dress(l, BP.EVEN) for l in a], tempo=[84, 112][k]))
        out.append(BP.song(f"C_head_{k}", [BP.dress(l, BP.HEAD) for l in a]))
        out.append(BP.song(f"C_ret_{k}", [BP.dress(a[j], BP.EVEN) for j in [0, 1, 0, 2, 0, 1, 0, 3]]))
        out.append(BP.song(f"C_sil_{k}", [BP.dress(l, [1] * 7) + [[1.0, None]] for l in a]))
        out.append(BP.song(f"C_none_{k}", [BP.dress(BP.walk_to(BP.rng_for("cn", k, i), 2, e - 1, n=8), [1] * 8)
                                           for i, e in enumerate([5, 2, 6, 1, 3, 5, 2, 1])]))
        out.append(BP.song(f"C_mid_{k}", [BP.dress(l, BP.MID) for l in a], tempo=70))
    return out

LOG = []
class Trap(dict):
    """a song that records any read of it not made from adapters.py"""
    def _who(self, what):
        f = sys._getframe(2)
        if os.path.abspath(f.f_code.co_filename) != ADAPTERS: LOG.append(f"{what} from {os.path.basename(f.f_code.co_filename)}:{f.f_lineno}")
    def __getitem__(self, k): self._who(f"[{k!r}]"); return dict.__getitem__(self, k)
    def get(self, k, d=None): self._who(f"get({k!r})"); return dict.get(self, k, d)
    def keys(self): self._who("keys()"); return dict.keys(self)
    def items(self): self._who("items()"); return dict.items(self)
    def values(self): self._who("values()"); return dict.values(self)
    def __iter__(self): self._who("iter"); return dict.__iter__(self)
    def __contains__(self, k): self._who(f"in {k!r}"); return dict.__contains__(self, k)
def trapped(s):
    t = Trap({k: v for k, v in s.items() if k != "sections"})
    dict.__setitem__(t, "sections", [Trap(sec) for sec in s["sections"]]); return t

def altered(s):
    a = copy.deepcopy(s); a.update(id="X", key=7, beats=3, meta={"family": "X", "level": "X"})
    for sec in a["sections"]: sec["kind"] = "C"; sec["chords"] = [[[8.0, 4]] for _ in sec["lines"]]
    return a

def outputs(m, s):
    o = {"V": m.V(s) if hasattr(m, "V") else None}
    for r in sorted(getattr(m, "ROUTES", {})): o[r] = m.ROUTES[r](s)
    return o

def fingerprint(m):
    return hashlib.sha256(repr([outputs(m, s) for s in conformance_songs()]).encode()).hexdigest()

def check(name, m, path=None, fresh=True):
    fails = []
    # C1
    if not callable(getattr(m, "V", None)): fails.append("C1: V is not callable")
    bad = set(getattr(m, "ROUTES", {})) - {"R1", "R2", "R3", "R4", "R5", "R6"}
    if bad: fails.append(f"C1: unknown routes {sorted(bad)}")
    C = getattr(m, "CONSTANTS", None)
    if not isinstance(C, dict) or not all(isinstance(v, (list, tuple)) and len(v) in (2, 3) for v in C.values()):
        fails.append("C1: CONSTANTS is not {name: [value, source(, shared_as)]}")
    cf = os.path.join(PI, f"CONSTANTS_{name}.json")
    if not os.path.exists(cf): fails.append(f"C1: {os.path.basename(cf)} does not exist")
    elif json.load(open(cf)) != json.loads(json.dumps(C)): fails.append("C1: CONSTANTS differs from the committed file")
    songs = conformance_songs()
    for s in songs:
        # C2
        LOG.clear(); before = json.dumps(s, sort_keys=True)
        try: o = outputs(m, trapped(s))
        except Exception as e: fails.append(f"C2: raised {type(e).__name__} on a handed song"); continue
        if LOG: fails.append(f"C2: the record was read outside adapters.py ({LOG[0]})"); LOG.clear()
        # C3
        if json.dumps(s, sort_keys=True) != before: fails.append("C3: the wrapper changed the song it was handed")
        if repr(outputs(m, altered(s))) != repr(outputs(m, s)): fails.append("C3: an output moved when only key, metre, chords, kinds, id or meta changed")
        # C4
        n = len(AD.stream(s))
        for k, v in o.items():
            if k in ("V", "R1", "R2", "R3", "R4") and v is not None and not (isinstance(v, (int, float)) and math.isfinite(v)):
                fails.append(f"C4: {k} is not a finite number")
            if k == "R5" and not (isinstance(v, int) and 0 <= v <= 11): fails.append("C4: R5 is not an integer 0..11")
            if k == "R6" and not (isinstance(v, list) and v == sorted(set(v)) and all(isinstance(i, int) and 0 <= i < n for i in v)):
                fails.append("C4: R6 is not a sorted list of distinct note indices in range")
    # C5
    if fresh and path:
        fp = [subprocess.run([sys.executable, os.path.abspath(__file__), "--fingerprint", name, path], capture_output=True, text=True).stdout.strip()
              for _ in range(2)]
        if not fp[0] or fp[0] != fp[1]: fails.append("C5: two fresh runs differ (or failed)")
    return sorted(set(fails))

def load(path, nm):
    sys.path.insert(0, os.path.dirname(os.path.abspath(path)))
    spec = importlib.util.spec_from_file_location(nm, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def selftest():
    import tempfile
    toys = {
        "good": "import adapters as AD\nCONSTANTS={'slots':[4,'toy']}\nV=lambda s: float(len({c for n,_ in AD.sound(s) for _,c in n}))\nROUTES={'R5': lambda s: int(AD.stream(s)[-1][2]//100)%12, 'R6': lambda s: [i for i,(_,d,_) in enumerate(AD.stream(s)) if d>0.9]}\n",
        "reads_key": "import adapters as AD\nCONSTANTS={'slots':[4,'toy']}\nV=lambda s: float(s['key'] + len(AD.stream(s)))\n",
        "reads_meta_quietly": "import adapters as AD, json\nCONSTANTS={'slots':[4,'toy']}\nV=lambda s: float(len(json.dumps(s)))\n",
        "unseeded": "import adapters as AD, random\nCONSTANTS={'slots':[4,'toy']}\nV=lambda s: random.random()\n",
        "bad_r6": "import adapters as AD\nCONSTANTS={'slots':[4,'toy']}\nV=lambda s: 1.0\nROUTES={'R6': lambda s: [3, 1, 1]}\n",
    }
    d = tempfile.mkdtemp(dir=os.environ.get("TMPDIR"))
    res = {}
    for nm, src in toys.items():
        p = os.path.join(d, f"toy_{nm}.py"); open(p, "w").write(src.replace("import adapters as AD", "import sys; sys.path.insert(0, %r); import adapters as AD" % JI))
        json.dump({"slots": [4, "toy"]}, open(os.path.join(PI, f"CONSTANTS_toy_{nm}.json"), "w"))
        try: res[nm] = check(f"toy_{nm}", load(p, f"toy_{nm}"), p)
        finally: os.remove(os.path.join(PI, f"CONSTANTS_toy_{nm}.json"))
    assert res["good"] == [], res["good"]
    assert any(f.startswith("C2") for f in res["reads_key"]), res["reads_key"]
    assert any(f.startswith("C3") for f in res["reads_meta_quietly"]), res["reads_meta_quietly"]
    assert any(f.startswith("C5") for f in res["unseeded"]), res["unseeded"]
    assert any(f.startswith("C4") for f in res["bad_r6"]), res["bad_r6"]
    print("selftest passed (toy wrappers only; no window's wrapper or system read)")
    for k, v in res.items(): print(f"  {k}: {'conforms' if not v else v}")

if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]: selftest(); sys.exit()
    if sys.argv[1] == "--fingerprint": print(fingerprint(load(sys.argv[3], sys.argv[2]))); sys.exit()
    name, path = sys.argv[1], sys.argv[2]
    fails = check(name, load(path, name), path)
    if fails:
        print(f"{name}: does not conform"); [print("  " + f) for f in fails]; sys.exit(1)
    sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
    open(os.path.join(PI, f"CONFORMS_{name}.txt"), "w").write(
        f"{sha} conforms {datetime.datetime.now().isoformat(timespec='minutes')} (conform.py C1 to C5; commit this file)\n")
    print(f"{name}: conforms; wrote CONFORMS_{name}.txt for sha256 {sha[:12]}")
