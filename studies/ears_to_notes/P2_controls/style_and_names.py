"""style_and_names.py: for each Open Hymnal file, the tune's names (every 'or' alternative), its year, its style mark by a fixed rule,
and its incipit in Hymnary's form (scale degrees of the soprano's first fifteen notes, repeated notes kept). Written before any printing
was fetched or read (P2_controls/PREDICTION.md)."""
import re, os, sys, glob, unicodedata
STYLES = ("chorale", "psalm tune", "American gospel", "English hymn")
GERMAN = set("""ich mich dich mir dir mein meine meinen dein deine sein seine gott gottes herr herre herz herzlich herzliebster jesu jesus nun wie wer
was wir uns und der die das des dem den ein eine einen vom von zu zum ist sei lobe lob lobet schön schmücke alle allein soll sollt komm kommt freu
freuet morgen morgenstern himmel liebster wach wachet auf aus in im an am gelobet seist danket werde licht stern christ christe christus kirchen
mit nicht valet will geben vater unser ach o ihr warum straf weg wunderbarer wohl erfreuen lasst lass meinem meinen hilf heilger singen""".split())
GERMAN_SRC = re.compile(r"Gesang|Choral|Kirchenges|Geistlich|German|Luther|Lutheran|Wittenberg|Erfurt|Leipzig|N[uü]rnberg|Strassburg|Strasbourg|K[oö]ln|Praxis Pietatis", re.I)
PSALM_SRC = re.compile(r"(?!Psalms and Hymns)(?:Psalter|Psalm)|(?:Genevan|Geneva|Bourgeois|Ravenscroft|\bEste\b|Daye|Scottish|Sternhold)", re.I)
GOSPEL_COMPOSER = re.compile(r"Sankey|Bliss|Doane|Lowry|Kirkpatrick|Sweney|Stebbins|Charles H(utchinson|\.)? Gabriel|Excell|Bradbury|George F\. Root|Fischer|Knapp|James Milton Black|Hudson|Towner|Ogden|McGranahan|Bilhorn|Hoffman|Showalter|Lillenas|Tullar|Converse|Hubert P\. Main|Ackley|Philip P\.", re.I)
GOSPEL_BOOK = re.compile(r"Gospel (Hymns|Songs)|Alexander's|Sacred Songs and Solos|Pentecostal", re.I)
MAJ = {0: "1", 1: "1", 2: "2", 3: "3", 4: "3", 5: "4", 6: "4", 7: "5", 8: "6", 9: "6", 10: "7", 11: "7"}
MIN = {0: "1", 1: "2", 2: "2", 3: "3", 4: "3", 5: "4", 6: "5", 7: "5", 8: "6", 9: "6", 10: "7", 11: "7"}
PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def fold(s):
    s = s.replace("�", "u")
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def names_year(txt):
    m = re.search(r"\nC:\s*Music:\s*([^\n]*)", txt)
    if not m: return [], None, ""
    line = m.group(1); names = [re.sub(r"\s*\(.*?\)", "", x).strip() for x in re.findall(r"'([^']+)'", line)]
    after = re.split(r"'[^']+'", line)[-1]; y = re.search(r"(1[0-9]{3})", after) or re.search(r"(1[0-9]{3})", line)
    return [fold(n).upper() for n in names if n], (int(y.group(1)) if y else None), line


def style(txt, names, year):
    meta = " ".join(re.findall(r"\n[CS]:[^\n]*", txt)); music = (re.search(r"\nC:\s*Music:\s*([^\n]*)", txt) or [None, ""])[1]
    words = set(re.findall(r"[a-zäöüß]+", " ".join(names).lower().replace("�", "u")))
    if (GOSPEL_COMPOSER.search(music) or GOSPEL_BOOK.search(meta)) and (year or 0) >= 1840: return "American gospel"
    if PSALM_SRC.search(music): return "psalm tune"
    if len(words & GERMAN) >= 1 and (GERMAN_SRC.search(meta) or (year or 9999) < 1800 or len(words & GERMAN) >= 2): return "chorale"
    if GERMAN_SRC.search(meta) and (year or 9999) < 1800: return "chorale"
    return "English hymn"


def tonic(key):
    m = re.match(r"\s*([A-G])([#b]?)\s*(m(?!aj)|min|minor|dor|aeo)?", key or "C", re.I)
    if not m: return 0, "major"
    return (PC[m.group(1).upper()] + (1 if m.group(2) == "#" else -1 if m.group(2) == "b" else 0)) % 12, ("minor" if m.group(3) else "major")


def incipit(h, n=15):
    """Hymnary's incipit, digits only: the soprano's first n notes (ties joined, repeats kept) as scale degrees 1 to 7 of the key in K:
    (chromatic notes take the degree below in major, the nearer in minor; Hymnary's sharps and flats are dropped on both sides)."""
    t, mode = tonic(h.get("key")); D = MIN if mode == "minor" else MAJ
    sop = [x for x in sorted(h["voices"].get("S1V1", []), key=lambda x: x["on"]) if x["p"] is not None and not x.get("tied")]
    return "".join(D[(x["p"] - t) % 12] for x in sop[:n])
