"""Build test songs' audit index from the rule files themselves (not from memory): for every RULE_*.md in fresh_tunes/,
its title line, the scripts and outputs beside it that share a word of its name, and any heading that declares it VOID
or not to be run. Writes AUDIT_INDEX.md."""
import os, re, glob
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fresh_tunes")
heads_of = {os.path.basename(f): "\n".join(open(f).read().splitlines()[:4]) for f in glob.glob(os.path.join(D, "RULE_*.md"))}
def said_by_others(stem):
    out = []
    for other, h in heads_of.items():
        if other == "RULE_" + stem + ".md": continue
        for m in re.finditer(r"RULE_" + re.escape(stem) + r"(?:\.md)?\b([^.]{0,80})", h):
            t = m.group(1)
            if "VOID" in t: out.append("VOID (by " + other + ")")
            elif "not to be run" in t: out.append("not to be run (by " + other + ")")
    return out
rows = []
for f in sorted(glob.glob(os.path.join(D, "RULE_*.md"))):
    name = os.path.basename(f); stem = name[5:-3]; text = open(f).read()
    title = text.splitlines()[0].lstrip("# ").strip()
    key = stem.rstrip("_23456789")
    side = sorted(os.path.basename(p) for p in glob.glob(os.path.join(D, "*" + key + "*")) if not os.path.basename(p).startswith("RULE_"))
    void = [h.strip("# ").split(",")[0] for h in re.findall(r"^## (?:VOID[^\n]*)", text, re.M)]
    others = said_by_others(stem)
    heads = len(re.findall(r"^## (?:Amendment|Note)", text, re.M))
    status = "VOID" if void else (others[0] if others else "standing")
    rows.append((name, status, heads, ", ".join(side) or "none", title[:140]))
with open(os.path.join(os.path.dirname(D), "AUDIT_INDEX.md"), "w") as o:
    o.write("# Test songs: index of rules, built by audit_index.py from the files\n\n")
    o.write("| rule | status (from its own headings) | amendments and notes | scripts and outputs beside it | title |\n|---|---|---|---|---|\n")
    for r in rows: o.write("| " + " | ".join(str(x).replace("|", "/") for x in r) + " |\n")
    o.write(f"\n{len(rows)} rules; {sum(r[1].startswith('VOID') for r in rows)} declared VOID (by their own heading or another rule's head); {sum(r[1].startswith('not to be run') for r in rows)} not to be run.\n")
    o.write("*Status reads only headings that declare the whole rule VOID. A rule with a VOID part, or one that says it is void 'if' something fails, is listed as standing; its file says which parts.*\n")
print(open(os.path.join(os.path.dirname(D), "AUDIT_INDEX.md")).read()[-900:])
