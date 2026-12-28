#!/usr/bin/env python3
"""Confronto delle cifre dentro un testo e fra i testi di una serie (ME, B12).

Uso: python3 controlla_cifre.py testo1.md [testo2.md ...] [--max 40] [--soglia 0.4]
     python3 controlla_cifre.py testo1.md [testo2.md ...] --termini "macrogol,70 kg"

Con --termini elenca tutte le frasi con cifre che contengono una parola che comincia con
quel termine («aga» non trova «pentagastrina»), in tutti i testi: è il controllo da fare su farmaci, studi e grandezze chiave della serie.

Senza --termini cerca frasi che parlano della stessa cosa (parole in comune, pesate per rarità)
ma danno cifre diverse nella stessa unità, e le stampa a coppie, dalla più simile.
È un elenco da valutare, non un giudizio: due cifre diverse possono essere
entrambe giuste (studio, analisi o popolazione diversa). In quel caso il testo
deve dire perché. Non trova le cifre sbagliate allo stesso modo ovunque, né
quelle di due frasi scritte con parole del tutto diverse.
Esce 0 se non ci sono coppie, 1 se ce ne sono da valutare.
"""
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

PAROLE = {"un": 1, "una": 1, "due": 2, "tre": 3, "quattro": 4, "cinque": 5, "sei": 6,
          "sette": 7, "otto": 8, "nove": 9, "dieci": 10, "dodici": 12}
UNITA = {"%": "%", "g": "g", "mg": "mg", "µg": "µg", "kg": "kg", "kcal": "kcal", "ml": "ml",
         "cm": "cm", "litri": "l", "ng/ml": "ng/ml", "g/kg": "g/kg", "ui": "UI",
         "giorno": "giorni", "giorni": "giorni", "settimana": "giorni", "settimane": "giorni",
         "ore": "ore", "mesi": "mesi", "anni": "anni", "euro": "€", "€": "€"}
NUM = r"\d{1,3}(?:\.\d{3})+|\d+(?:,\d+)?"
CIFRA = re.compile(r"(?<![\w,.])(" + NUM + r"|" + "|".join(PAROLE) + r")(?:\s*[-–]\s*(" + NUM + r"|" + "|".join(PAROLE) + r"))?\s*"
                   r"(ng/ml|g/kg|g per kg|" + "|".join(sorted((u for u in UNITA if "/" not in u), key=len, reverse=True))
                   + r")(?![\w/])", re.I)
RICH = re.compile(r"\[[F\d][^\]]*\]")
VUOTE = set("della delle dello degli dalla dalle nella nelle sulla sulle anche come sono stato stata "
            "questo questa questi queste quando quindi oppure almeno circa dopo prima ogni con per non "
            "che del dei una uno gli alla alle allo agli dal nel sul fra tra più meno può possono".split())
SERVIZIO = re.compile(r"^\W*(?:\d+[.)]?\s*)?(?:bibliografia|riferimenti)\s*$", re.I)


FONTI = re.compile(r"(?:\d+[.)]?\s*)?(?:fonti|riferimenti bibliografici)\s*$", re.I)


def senza_fonti(t):
    """Toglie le sezioni «## Fonti» e «## Riferimenti bibliografici», fino al titolo successivo
    di pari livello o superiore: il testo che viene dopo si controlla."""
    fuori, livello = [], 0
    for r in t.split("\n"):
        m = re.match(r"(#+)\s*(.*)", r)
        if m and (not livello or len(m.group(1)) <= livello):
            livello = len(m.group(1)) if FONTI.match(m.group(2)) else 0
        if not livello:
            fuori.append(r)
    return "\n".join(fuori)


def pulisci(t):
    t = senza_fonti(t)
    t = t.replace("\u2010", "-").replace("\u00ad", "").replace("−", "-").replace("’", "'")
    righe = []
    for r in t.splitlines():
        if SERVIZIO.match(r):
            break
        righe.append(r)
    t = "\n".join(righe)
    t = re.sub(r"(?m)^#+\s*(.*)$", "\n\0\\1\0\n", t)   # un titolo chiude la frase che precede
    t = re.sub(r"(\d)-\n\s*(\d)", r"\1-\2", t)
    t = re.sub(r"([a-zà-ÿ])-\n\s*([a-zà-ÿ])", r"\1\2", t)
    return re.sub(r"\s+", " ", t)


def valore(s):
    s = s.lower()
    return float(PAROLE[s]) if s in PAROLE else float(re.sub(r"\.(?=\d{3})", "", s).replace(",", "."))


def cifre(frase):
    out = set()
    for a, b, u in CIFRA.findall(RICH.sub(" ", frase)):
        u = "g/kg" if u.lower() == "g per kg" else u
        k = UNITA[u.lower()]
        f = 7 if u.lower().startswith("settiman") else 1
        if a.lower() in ("un", "una"):
            continue
        out.add((k, valore(a) * f, valore(b) * f if b else None, (a + ("-" + b if b else "") + " " + u)))
    return out


def nuova(x, altre):
    """Vero se nessuna cifra della stessa unità nell'altra frase è compatibile."""
    a0, a1 = x[1], x[2] or x[1]
    for u, b, c, _ in altre:
        if u == x[0] and max(a0, b) <= min(a1, c or b):
            return False
    return True


def tratti(frase):
    f = RICH.sub(" ", frase).lower()
    t = {w[:6] for w in re.findall(r"[a-zà-ÿ]{4,}", f) if w not in VUOTE}
    return t


def main(argv):
    opz = {"--max": 40, "--soglia": 0.4}
    file, termini = [], []
    i = 0
    while i < len(argv):
        if argv[i] == "--termini":
            termini = [t.strip().lower() for t in re.split(r",(?!\d)|(?<!\d),", argv[i + 1]) if t.strip()]; i += 2
        elif argv[i] in opz:
            opz[argv[i]] = float(argv[i + 1]); i += 2
        else:
            file.append(argv[i]); i += 1
    if not file:
        print(__doc__)
        return 2
    if any(p.lower().endswith((".docx", ".pdf")) for p in file):
        raise SystemExit("Questo controllo legge il testo .md o .txt, non Word o PDF: si esegue sul sorgente.")
    frasi = []
    for p in file:
        testo = pulisci(Path(p).read_text(encoding="utf-8"))
        for f in (x for s in testo.split("\0") for x in re.split(r"(?<=[.!?;])(?:\s*\[[^\]]*\])*\s+(?=[«\"(]?[A-ZÀ-Ýa-z])", s)):
            c = cifre(f)
            if c and 25 < len(f) < 1500:
                frasi.append((Path(p).stem, f.strip(), c, tratti(f)))
    if termini:
        for t in termini:
            dove = re.compile(r"(?<!\w)(?<!\d[.,])" + re.escape(t))
            righe = [(q, f, c) for q, f, c, _ in frasi if dove.search(f.lower())]
            print(f"\n{t}: {len(righe)} frasi con cifre")
            for q, f, c in righe:
                p = max(0, dove.search(f.lower()).start() - 110)
                print(f"   [{q}] {', '.join(sorted(x[3] for x in c))}\n      {'…' if p else ''}{f[p:p + 260]}")
        return 0
    df = Counter(w for *_, t in frasi for w in t)
    n = len(frasi)
    idf = {w: 1 + math.log((n + 1) / d) for w, d in df.items()}
    norma = [math.sqrt(sum(idf[w] ** 2 for w in t)) or 1 for *_, t in frasi]
    indice = defaultdict(list)
    for k, (*_, t) in enumerate(frasi):
        for w in t:
            indice[w].append(k)
    coppie = []
    for a in range(n):
        punti = defaultdict(float)
        for w in frasi[a][3]:
            for b in indice[w]:
                if b > a:
                    punti[b] += idf[w] ** 2
        for b, s in punti.items():
            sim = s / (norma[a] * norma[b])
            if sim < opz["--soglia"]:
                continue
            ca, cb = frasi[a][2], frasi[b][2]
            div = []
            for u in {x[0] for x in ca} & {x[0] for x in cb}:
                sa = [x[3] for x in ca if x[0] == u and nuova(x, cb)]
                sb = [x[3] for x in cb if x[0] == u and nuova(x, ca)]
                if sa and sb:
                    div.append((" / ".join(sorted(sa)), " / ".join(sorted(sb))))
            if div:
                coppie.append((sim, a, b, div))
    coppie.sort(key=lambda x: -x[0])
    print(f"Frasi con cifre: {n}. Coppie da valutare: {len(coppie)}, mostrate {min(len(coppie), int(opz['--max']))}.")
    for k, (sim, a, b, div) in enumerate(coppie[:int(opz["--max"])], 1):
        print(f"\n{k}. somiglianza {sim:.2f}  " + "; ".join(f"{x} <> {y}" for x, y in div))
        for q in (a, b):
            f = frasi[q][1]
            print(f"   [{frasi[q][0]}] {f[:230]}{'…' if len(f) > 230 else ''}")
    return 1 if coppie else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
