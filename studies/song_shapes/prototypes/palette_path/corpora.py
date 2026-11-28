"""Corpus loaders for the palette-path prototype.

Two sources, both shipped inside the music21 package (no download):
  * Bach chorales (music21 corpus, .mxl). Bach's music is public domain; music21 is BSD-3.
    The music21 corpus encodings carry no separate licence statement here (licence unconfirmed
    for the encodings themselves; used for internal research only).
  * Essen Folksong Collection (music21 ABC copy). Licence file: legal status unclear,
    permission for non-commercial distribution and use in music21. Internal, non-commercial use only.

Every melody is returned as a dict with quarter-length onsets, so that time in seconds is set
later by an explicit tempo assumption (scores here carry no tempo marks).
"""
import json, os, re, glob
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, 'cache')
M21 = None


def _m21():
    global M21
    if M21 is None:
        import music21
        M21 = music21
    return M21


# ---------------------------------------------------------------- metre
def metric_levels(num, den):
    """Durations (quarter lengths) of the metrical levels, bar first."""
    q = 4.0 / den
    bar = num * q
    if den == 8 and num in (6, 9, 12):          # compound: beat = dotted quarter
        levels = [bar, 1.5, 0.5, 0.25, 0.125]
        if num == 12:
            levels = [bar, 3.0, 1.5, 0.5, 0.25, 0.125]
    elif num == 3:
        levels = [bar, q, q / 2, q / 4, q / 8]
    elif num == 6 and den == 4:
        levels = [bar, 3.0, 1.0, 0.5, 0.25]
    elif num == 4:
        levels = [bar, bar / 2, q, q / 2, q / 4, q / 8]
    elif num == 2:
        levels = [bar, q, q / 2, q / 4, q / 8]
    else:
        levels = [bar, q, q / 2, q / 4, q / 8]
    return levels


def beat_ql(num, den):
    """Notated beat in quarter lengths (dotted quarter for compound metres)."""
    if den == 8 and num in (6, 9, 12):
        return 1.5
    return 4.0 / den


def metric_weight(pos, levels):
    """1 at the downbeat, halving at each finer level that first contains the position."""
    for i, L in enumerate(levels):
        r = pos % L
        if r < 1e-6 or abs(r - L) < 1e-6:
            return 2.0 ** (-i)
    return 2.0 ** (-len(levels))


# ---------------------------------------------------------------- chorales
def _parse_chorale(path):
    m21 = _m21()
    s = m21.converter.parse(path)
    parts = list(s.parts)
    if len(parts) < 4:
        return None
    ts = s.recurse().getElementsByClass('TimeSignature')
    ts = ts[0] if len(ts) else None
    num, den = (ts.numerator, ts.denominator) if ts else (4, 4)
    # pickup: offset of first full bar
    meas = list(parts[0].getElementsByClass('Measure'))
    pickup = 0.0
    if meas and meas[0].duration.quarterLength < num * 4.0 / den - 1e-6:
        pickup = meas[0].duration.quarterLength
    events = []           # all parts: (on, dur, midi, part)
    melody = []
    for pi, p in enumerate(parts[:4]):
        cur = None
        for n in p.flatten().notesAndRests:
            on = float(n.offset)
            dur = float(n.duration.quarterLength)
            if n.isRest:
                if pi == 0:
                    melody.append(dict(on=on, dur=dur, rest=True))
                cur = None
                continue
            midi = max(pp.midi for pp in n.pitches)
            tie = n.tie.type if n.tie is not None else None
            if tie in ('stop', 'continue') and cur is not None:
                cur['dur'] = on + dur - cur['on']
                if pi == 0 and any(isinstance(e, m21.expressions.Fermata) for e in n.expressions):
                    cur['ferm'] = True
                continue
            fer = any(isinstance(e, m21.expressions.Fermata) for e in n.expressions)
            ev = dict(on=on, dur=dur, midi=int(midi), part=pi)
            events.append(ev)
            if pi == 0:
                cur = dict(on=on, dur=dur, midi=int(midi), ferm=fer, rest=False)
                melody.append(cur)
            else:
                cur = ev
    bass = [e for e in events if e['part'] == 3]
    tonic = bass[-1]['midi'] % 12 if bass else melody[-1]['midi'] % 12
    title = s.metadata.title if s.metadata and s.metadata.title else os.path.basename(path)
    return dict(id=os.path.basename(path).replace('.mxl', ''), title=title, num=num, den=den,
                pickup=pickup, tonic=int(tonic), melody=melody, events=events, path=str(path),
                source='chorale')


def load_chorales(force=False):
    fn = os.path.join(CACHE, 'chorales.json')
    if os.path.exists(fn) and not force:
        return json.load(open(fn))
    m21 = _m21()
    paths = sorted(m21.corpus.getComposer('bach'))
    out = []
    for p in paths:
        if not str(p).endswith('.mxl'):
            continue
        try:
            c = _parse_chorale(p)
        except Exception as ex:  # noqa
            c = None
        if c and sum(1 for n in c['melody'] if not n['rest']) >= 20:
            out.append(c)
    json.dump(out, open(fn, 'w'))
    return out


# ---------------------------------------------------------------- Essen ABC (own parser)
_KEYSIG = {'C': 0, 'G': 1, 'D': 2, 'A': 3, 'E': 4, 'B': 5, 'H': 5, 'F#': 6,
           'F': -1, 'Bb': -2, 'Eb': -3, 'Es': -3, 'Ab': -4, 'Db': -5,
           'Am': 0, 'Em': 1, 'Dm': -1, 'Gm': -2, 'Cm': -3}
_SHARP_ORDER = 'FCGDAEB'
_STEP = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
_TOK = re.compile(r"(\(\d)|(\|+:?|:\|+|\|)|([_^=]*)([A-Ga-gz])([,']*)(\d*)(/*)(\d*)(-?)|(\S)")


def _keysig_alter(k):
    n = _KEYSIG.get(k.strip(), 0)
    alt = {}
    if n > 0:
        for L in _SHARP_ORDER[:n]:
            alt[L] = 1
    elif n < 0:
        for L in _SHARP_ORDER[::-1][:(-n)]:
            alt[L] = -1
    return alt


def _parse_essen_tune(hdr, lines):
    m = hdr.get('M', '4/4').strip()
    if m == 'none':
        num, den = 4, 4
        free = True
    else:
        num, den = [int(x) for x in m.split('/')]
        free = False
    L = hdr.get('L', '1/8').strip()
    ln, ld = [int(x) for x in L.split('/')]
    unit = 4.0 * ln / ld
    ks = _keysig_alter(hdr.get('K', 'C'))
    t = 0.0
    notes = []
    bar_acc = {}
    barlines = []
    trip = 0
    for li, line in enumerate(lines):
        for mt in _TOK.finditer(line):
            if mt.group(1):
                trip = int(mt.group(1)[1])
                continue
            if mt.group(2):
                barlines.append(t)
                bar_acc = {}
                continue
            if mt.group(4) is None:
                continue
            acc, letter, octv, n1, slashes, n2, tie = (mt.group(3), mt.group(4), mt.group(5),
                                                        mt.group(6), mt.group(7), mt.group(8), mt.group(9))
            d = float(n1) if n1 else 1.0
            if slashes:
                d = d / (float(n2) if n2 else 2.0 ** len(slashes))
            dur = d * unit
            if trip:
                dur *= 2.0 / 3.0
                trip -= 1
            if letter == 'z':
                notes.append(dict(on=t, dur=dur, rest=True, line=li))
                t += dur
                continue
            up = letter.upper()
            octave = 4 if letter.isupper() else 5
            octave += octv.count("'") - octv.count(',')
            key = (up, octave)
            if acc:
                a = acc.count('^') - acc.count('_')
                bar_acc[key] = a
            a = bar_acc.get(key, ks.get(up, 0))
            midi = 12 * (octave + 1) + _STEP[up] + a
            if notes and notes[-1].get('tie') and not notes[-1]['rest'] and notes[-1]['midi'] == midi:
                notes[-1]['dur'] += dur
                notes[-1]['tie'] = bool(tie)
            else:
                notes.append(dict(on=t, dur=dur, midi=int(midi), rest=False, line=li, tie=bool(tie)))
            t += dur
    if not notes:
        return None
    # phrase ends: last sounding note of each text line (EsAC phrase = ABC line)
    lastidx = {}
    for i, n in enumerate(notes):
        if not n['rest']:
            lastidx[n['line']] = i
    for i, n in enumerate(notes):
        n['ferm'] = (not n['rest']) and lastidx.get(n['line']) == i
        n.pop('tie', None)
    barlen = num * 4.0 / den
    pickup = 0.0
    if barlines and not free:
        first = barlines[0]
        if 1e-6 < first < barlen - 1e-6:
            pickup = first
    mel_tonic = [n for n in notes if not n['rest']][-1]['midi'] % 12
    return dict(id=hdr.get('N', '?').strip(), title=hdr.get('T', '?').strip(), num=num, den=den,
                pickup=pickup, tonic=int(mel_tonic), melody=notes, events=None, free=free,
                barlines=barlines, source='essen', origin=hdr.get('O', '').strip())


def load_essen(files=None, force=False):
    fn = os.path.join(CACHE, 'essen.json')
    if os.path.exists(fn) and not force and files is None:
        return json.load(open(fn))
    m21 = _m21()
    d = os.path.join(os.path.dirname(m21.__file__), 'corpus', 'essenFolksong')
    paths = sorted(glob.glob(os.path.join(d, '*.abc')))
    paths = [p for p in paths if not os.path.basename(p).startswith('test')]
    out = []
    for p in paths:
        txt = open(p, encoding='latin-1').read()
        for block in re.split(r'\n\s*\n', txt):
            hdr, body = {}, []
            for line in block.splitlines():
                mm = re.match(r'^([A-Z]):\s*(.*)$', line)
                if mm and not body:
                    hdr[mm.group(1)] = mm.group(2)
                elif line.strip() and 'X' in hdr:
                    body.append(line.strip())
            if 'X' in hdr and body:
                try:
                    tune = _parse_essen_tune(hdr, body)
                except Exception:
                    tune = None
                if tune and sum(1 for n in tune['melody'] if not n['rest']) >= 20:
                    tune['file'] = os.path.basename(p)
                    out.append(tune)
    if files is None:
        json.dump(out, open(fn, 'w'))
    return out


def pitched(mel):
    return [n for n in mel if not n['rest']]


if __name__ == '__main__':
    import time
    t0 = time.time(); ch = load_chorales(); print('chorales', len(ch), round(time.time() - t0, 1), 's')
    t0 = time.time(); es = load_essen(); print('essen', len(es), round(time.time() - t0, 1), 's')
