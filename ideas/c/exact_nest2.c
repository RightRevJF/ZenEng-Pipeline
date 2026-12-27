/* Research vectors, 27 Dec: exact_fast.py in C. The exact cheapest reading of the nest-joined instrument
   (one_listener_instrument_nest.cost, final) by branch and bound over whole lines and their figure cuts.
   Input (stdin): n K bound(-1 = off) ub ; then n classes ; then n pairs (long silence) of 0/1.
   Output: best bits, then the n gap labels (0 none, 1 figure end, 2 line end), then nodes.
   The price is THE_ONE_STATE's joined price exactly as one_listener_units.nest_step (same order of sums). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MX 96
typedef struct { int len; int v[MX]; } Fig;
typedef struct { int nf; int fl[MX]; int len; int v[MX]; } Line;
static int n, K; static double BOUND, LB1; static int cls[MX], sgl[MX], sgs[MX];
static Fig figs[4 * MX]; static int fcnt[4 * MX]; static int NF = 0, FT = 0;   /* figure store, total count */
static Line lns[2 * MX]; static int lcnt[2 * MX]; static int NL = 0, LT = 0;   /* line store, total count */
static int hst[MX], hln[MX], HN = 0;   /* figures heard in closed lines (open_bits looks at these) */
static double best = 1e300; static int bestg[MX], gaps[MX]; static long nodes = 0;
static int nstarts(const int *f, int len) { int pos = 0, lo = 0, hi = 0; for (int i = 1; i < len; i++) { pos += f[i] - f[i - 1]; if (pos < lo) lo = pos; if (pos > hi) hi = pos; }
  int c = 0; for (int x = 0; x < K; x++) if (0 <= x + lo && x + hi < K) c++; return c; }
static int stepseq(const int *a, const int *b, int len) { for (int i = 1; i < len; i++) if (a[i] - a[i - 1] != b[i] - b[i - 1]) return 0; return 1; }
static int inrange(const int *f, int len) { for (int i = 0; i < len; i++) if (f[i] < 0 || f[i] >= K) return 0; return 1; }
static int eq(const int *a, const int *b, int len) { for (int i = 0; i < len; i++) if (a[i] != b[i]) return 0; return 1; }
/* forms(s, True): as it was 1/2, backwards, turned over, both 1/8 */
static void form(const int *s, int len, int w, int *f) { for (int i = 0; i < len; i++) { int x = (w == 1 || w == 3) ? s[len - 1 - i] : s[i]; if (w >= 2) { int x0 = s[0]; int xi = (w == 3) ? s[len - 1 - i] : s[i]; x = 2 * x0 - xi; } f[i] = x; } }
static const double PW[4] = {0.5, 0.125, 0.125, 0.125};
static double given(const int *u, const int *s, int len) {
  if (len == 1) return u[0] == s[0] ? 1.0 : 0.0;
  double p = 0.0; int f[MX];
  for (int w = 0; w < 4; w++) { form(s, len, w, f);
    if (inrange(f, len) && eq(u, f, len)) p += 0.5 * PW[w];
    int ns = nstarts(f, len); if (ns && stepseq(u, f, len)) p += 0.5 * PW[w] / ns; }
  if (len >= 3) { int d = 0; for (int i = 0; i < len; i++) d += u[i] != s[i]; if (d == 1) p += 0.125 / (len * (K - 1)); }
  return p; }
static double figp(const int *u, int len, int *src) {   /* chance of figure u given the current figure store */
  double nw = pow((double)K, -len) * pow(0.5, len) / (FT + 1), p = nw, bp = 0.0; int b = -1;
  for (int i = 0; i < NF; i++) { if (figs[i].len != len) continue; double ps = (double)fcnt[i] / (FT + 1) * given(u, figs[i].v, len); p += ps; if (ps > bp) { bp = ps; b = i; } }
  /* Python iterates every stored figure; given is 0 for other lengths, and 0 never beats bp or adds: same sums. */
  *src = (bp > nw) ? b : -1; return p; }
static int findfig(const int *u, int len) { for (int i = 0; i < NF; i++) if (figs[i].len == len && eq(figs[i].v, u, len)) return i; return -1; }
static double linegiven(const Line *ln, const Line *s) {
  double p = 0.0;
  if (ln->len == s->len && s->len < 2) { if (eq(ln->v, s->v, s->len) && ln->nf == s->nf && eq(ln->fl, s->fl, s->nf)) p += 1.0; }
  else if (ln->len == s->len) { int f[MX];
    for (int w = 0; w < 4; w++) {
      if (ln->nf != s->nf) continue; int ok = 1;
      for (int i = 0; i < s->nf; i++) { int want = (w == 1 || w == 3) ? s->fl[s->nf - 1 - i] : s->fl[i]; if (ln->fl[i] != want) { ok = 0; break; } }
      if (!ok) continue; form(s->v, s->len, w, f);
      if (inrange(f, s->len) && eq(ln->v, f, s->len)) p += 0.5 * PW[w];
      int ns = nstarts(f, s->len); if (ns && stepseq(ln->v, f, s->len)) p += 0.5 * PW[w] / ns; } }
  if (s->nf >= 3 && ln->nf == s->nf) { int d = 0, di = -1, ao = 0, bo = 0, oa[MX], ob[MX];
    for (int i = 0; i < s->nf; i++) { oa[i] = ao; ob[i] = bo; int same = ln->fl[i] == s->fl[i] && eq(ln->v + ao, s->v + bo, s->fl[i]); if (!same) { d++; di = i; } ao += ln->fl[i]; bo += s->fl[i]; }
    if (d == 1) { int src; p += 0.125 / s->nf * figp(ln->v + oa[di], ln->fl[di], &src); } }
  return p; }
static int lineeq(const Line *a, const Line *b) { return a->nf == b->nf && a->len == b->len && eq(a->fl, b->fl, a->nf) && eq(a->v, b->v, a->len); }
/* undo log */
typedef struct { int kind, idx; } Undo; static Undo ulog[1 << 16]; static int UL = 0;
static void addfig(const int *u, int len, int src) {
  int k = (src >= 0) ? src : findfig(u, len);
  if (k >= 0) { fcnt[k]++; ulog[UL++] = (Undo){0, k}; }
  else { figs[NF].len = len; memcpy(figs[NF].v, u, len * sizeof(int)); fcnt[NF] = 1; NF++; ulog[UL++] = (Undo){1, NF - 1}; }
  FT++; }
static void undo_to(int mark) { while (UL > mark) { Undo e = ulog[--UL]; if (e.kind == 0) { fcnt[e.idx]--; FT--; } else if (e.kind == 1) { NF--; FT--; } else if (e.kind == 2) { lcnt[e.idx]--; LT--; } else { NL--; LT--; } } }
static double nest_step(const Line *ln) {   /* mutates the stores (logged); returns the line's chance */
  double old = 0.0, bp = 0.0; int bl = -1;
  for (int i = 0; i < NL; i++) { double ps = (double)lcnt[i] / (LT + 1) * linegiven(ln, &lns[i]); old += ps; if (ps > bp) { bp = ps; bl = i; } }
  int mark = UL; double nw = 1.0 / (LT + 1); int off = 0;
  for (int i = 0; i < ln->nf; i++) { int src; double pf = figp(ln->v + off, ln->fl[i], &src); nw *= pf * 0.5; addfig(ln->v + off, ln->fl[i], src); off += ln->fl[i]; }
  if (bl >= 0 && bp > nw) { undo_to(mark); lcnt[bl]++; LT++; ulog[UL++] = (Undo){2, bl}; }
  else { int k = -1; for (int i = 0; i < NL; i++) if (lineeq(&lns[i], ln)) { k = i; break; }
    if (k >= 0) { lcnt[k]++; LT++; ulog[UL++] = (Undo){2, k}; } else { lns[NL] = *ln; lcnt[NL] = 1; NL++; LT++; ulog[UL++] = (Undo){3, NL - 1}; } }
  return old + nw; }
static double kt(int cnt[2][2], int e, int x) { double r = (cnt[e][0] + 0.5) / (cnt[e][1] + 1); cnt[e][0] += x; cnt[e][1]++; return -log2(x ? r : 1 - r); }
/* open_bits check for the open figure inside the line [a, a+ell) with figure cuts g */
static int prefix_known(const int *u, int len, int ninline, const int *ist, const int *ilen) {
  for (int i = 0; i < HN; i++) if (hln[i] >= len && eq(cls + hst[i], u, len)) return 1;
  for (int i = 0; i < ninline; i++) if (ilen[i] >= len && eq(cls + ist[i], u, len)) return 1;
  return 0; }
/* Within one line [a, a+ell): choose its figure cuts one figure at a time. nw is the new-line term so far (the store
   mutated as nest_step would, logged); oldmax bounds the old-line term from above: sum over stored lines of the same
   length of count/(L+1) x 1.125 (as it was 1/2 + steps 1/2 + one figure changed 1/8 at most; the other ways need other
   notes or figure lengths than as it was... we take the plain upper bound 1.25 = every term at once, safe). */
static double OLDMAX; static int LA, LELL, LMARK0; static double LBITS, LSB; static int (*LL2)[2], (*LS2)[2];
static void rec(int a, double bits, int cl[2][2], int cs[2][2]);
static int fst[MX], fln[MX], NFL;   /* this line's figures so far (start, len) */
static void inline_rec(int pos, double nw) {
  int a = LA, end = LA + LELL;
  for (int e = pos + 1; e <= end; e++) {       /* the next figure is [pos, e) */
    int len = e - pos;
    /* open_bits: at each note t in (pos, e) the open figure [pos, t) must be explained or small */
    if (BOUND >= 0) { int ok = 1;
      for (int t = pos + 1; t <= e; t++) { if (t == e) break; int l = t - pos; if (l * LB1 > BOUND && !prefix_known(cls + pos, l, NFL, fst, fln)) { ok = 0; break; } }
      if (!ok) break;   /* a longer figure has the same open prefix at this t: also refused */
    }
    int src; int mark = UL; double pf = figp(cls + pos, len, &src); double nw2 = nw * pf * 0.5;
    double ub = nw2 + OLDMAX; if (ub <= 0 || LBITS + LSB - log2(ub) >= best - 1e-12) continue;
    addfig(cls + pos, len, src); fst[NFL] = pos; fln[NFL] = len; NFL++;
    if (e < end) inline_rec(e, nw2);
    else {
      for (int i = a; i < end; i++) gaps[i] = 0; for (int k = 0; k < NFL - 1; k++) gaps[fst[k] + fln[k] - 1] = 1; gaps[end - 1] = 2;
      Line ln; ln.nf = NFL; ln.len = LELL; memcpy(ln.v, cls + a, LELL * sizeof(int)); for (int k = 0; k < NFL; k++) ln.fl[k] = fln[k];
      int m2 = UL; undo_to(LMARK0);                    /* price the line properly, from the store before the line */
      double pl = nest_step(&ln);
      if (pl > 0) { double b2 = LBITS + LSB - log2(pl);
        if (b2 < best - 1e-12) {
          if (end == n) { best = b2; memcpy(bestg, gaps, n * sizeof(int)); }
          else { int h0 = HN; for (int k = 0; k < NFL; k++) { hst[HN] = fst[k]; hln[HN] = fln[k]; HN++; }
            int sa = LA, se = LELL, sm = LMARK0, snfl = NFL, sfst[MX], sfln[MX]; double sbits = LBITS, ssb = LSB, som = OLDMAX; int (*sp1)[2] = LL2, (*sp2)[2] = LS2;
            memcpy(sfst, fst, sizeof fst); memcpy(sfln, fln, sizeof fln); int sl2[2][2], ss2[2][2]; memcpy(sl2, LL2, sizeof sl2); memcpy(ss2, LS2, sizeof ss2);
            rec(end, b2, sl2, ss2);
            LA = sa; LELL = se; LMARK0 = sm; NFL = snfl; LBITS = sbits; LSB = ssb; OLDMAX = som; LL2 = sp1; LS2 = sp2; memcpy(fst, sfst, sizeof fst); memcpy(fln, sfln, sizeof fln); HN = h0; } } }
      undo_to(LMARK0);
      /* re-make the partial new-line store for the siblings: replay this line's figures but the last */
      for (int k = 0; k < NFL - 1; k++) { int sr; figp(cls + fst[k], fln[k], &sr); addfig(cls + fst[k], fln[k], sr); }
      (void)m2; NFL--; continue;
    }
    NFL--; undo_to(mark);
  } }
static void rec(int a, double bits, int cl[2][2], int cs[2][2]) {
  nodes++;
  for (int ell = 1; ell <= n - a; ell++) {
    int l2[2][2], s2[2][2]; memcpy(l2, cl, sizeof l2); memcpy(s2, cs, sizeof s2); double sb = 0.0;
    for (int i = a; i < a + ell; i++) { int e = (i == a + ell - 1); sb += kt(l2, e, sgl[i]); sb += kt(s2, e, sgs[i]); }
    if (bits + sb >= best - 1e-12) continue;
    double om = 0.0; for (int i = 0; i < NL; i++) om += (double)lcnt[i] / (LT + 1) * (lns[i].len == ell ? 1.25 : 0.125);
    LA = a; LELL = ell; LMARK0 = UL; LBITS = bits; LSB = sb; OLDMAX = om; LL2 = l2; LS2 = s2; NFL = 0;
    inline_rec(a, 1.0 / (LT + 1));
    undo_to(LMARK0); } }
int main(void) {
  double ub; if (scanf("%d %d %lf %lf", &n, &K, &BOUND, &ub) != 4) return 1;
  for (int i = 0; i < n; i++) if (scanf("%d", &cls[i]) != 1) return 1;
  for (int i = 0; i < n; i++) if (scanf("%d %d", &sgl[i], &sgs[i]) != 2) return 1;
  LB1 = log2((double)K) + 1; best = ub > 0 ? ub + 1e-9 : 1e300;
  int cl[2][2] = {{0, 0}, {0, 0}}, cs[2][2] = {{0, 0}, {0, 0}}; rec(0, 0.0, cl, cs);
  printf("%.10f\n", best); for (int i = 0; i < n; i++) printf("%d ", bestg[i]); printf("\n%ld\n", nodes); return 0; }
