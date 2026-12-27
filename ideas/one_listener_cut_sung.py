"""Research vectors, 27 Dec: the module one_listener_cut (open beat level) under a singer's error, beside the figures
of the_one_rule_robust (rigid beat): +-0..50 cents, 3 singings each, against the module's own clean ends."""
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import one_listener_cut as M
    from the_return_cents_noise import sing, flat, W
    from one_way_frame import song1, song2, song4, song5, song6, song7
print("singings keeping the module's clean ends, of 3 (open beat level)")
print("song   " + "  ".join(f"+-{w:>2}c" for w in W))
for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
    base = M.cut(flat(sing(s, 0, 1)))[0]
    print(f"{name:6s} " + "  ".join(f"  {sum(M.cut(flat(sing(s, w, k)))[0] == base for k in range(1, 4))}/3 " for w in W))
