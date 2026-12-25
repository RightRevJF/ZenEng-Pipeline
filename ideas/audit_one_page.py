"""Research vectors, 25 Dec: every number ONE_PAGE quotes, checked against the outputs run_all.sh writes. Run it last."""
import sys
out = {f: open(f + ".txt").read() for f in ["listen", "one_page_check", "the_ear_check", "the_frame_check", "pipeline", "online_signs", "found_lines"]}
checks = [("one_page_check", "spans [4.0, 4.0, 8.0, 4.0, 4.0]"), ("one_page_check", "unit = held note"), ("one_page_check", "would weigh 2.9"),
 ("one_page_check", "centres [1.0, 2.0]"), ("the_frame_check", "7 classes found"), ("one_page_check", "w+ = +2.42, w- = -1.14"),
 ("one_page_check", "chance of an end at a later long note 0.86"), ("one_page_check", "held 27.0 slot-s, mean 1.69, peak 2, uncertain-end time 1.0 s"),
 ("one_page_check", "stanzas [(0.0, 15.0), (16.0, 31.0)]"), ("the_ear_check", "rest r = 3 (kappa 0.24); last note 2"), ("the_frame_check", "4.54 bits"),
 ("one_page_check", "total 9 (literal 22"), ("one_page_check", "account: 45 bits against 66"), ("the_ear_check", "65.6 bits; literal by the ear 94.1"),
 ("one_page_check", "arrow: held backwards / forwards = 1.52"), ("online_signs", "chance it ends here 0.92"), ("online_signs", "chance it ends here 0.18"),
 ("pipeline", "held 18.0 slot-s"), ("pipeline", "uncertain-end time 0.7 s"), ("one_page_check", "account: 71 bits against 81"), ("one_page_check", "= 1.81"),
 ("one_page_check", "account: 57 bits against 126"), ("one_page_check", "total 11 (literal 42"), ("found_lines", "= 1.56")]
for t in ("held 27.0 slot-s, mean 1.69, peak 2, uncertain-end time 1.0 s", "total 9 (literal 22", "account: 45 bits against 66",
          "arrow: held backwards / forwards = 1.52", "rest r = 3 (kappa 0.24); last note 2", "unit = held note", "w+ = +2.42, w- = -1.14"):
    checks.append(("listen", t))                               # listen.py, from the tune string alone, gives the same
bad = [(f, t) for f, t in checks if t not in out[f]]
print(f"ONE_PAGE audit: {len(checks) - len(bad)} of {len(checks)} quoted numbers found in the outputs")
for f, t in bad: print("  MISSING:", f, t)
sys.exit(1 if bad else 0)
