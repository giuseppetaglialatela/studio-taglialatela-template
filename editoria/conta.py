#!/usr/bin/env python3
"""Conteggi sul corpo di un testo con marcatori [Fxxx].

Uso: python3 conta.py testo.md [altro.md ...]              parole di corpo
     python3 conta.py --battute [--minimo 8000] [--tetto 11000]
                      [--strumentale "titolo sezione"] testo.md   misure per ME (B10, Q5, Q9, Q10)
     --strumentale nessuna    se il testo non ha sezioni strumentali

Esclusi: titoli, linee separatrici, marcatori anche multipli [F001, F002],
marcatura Markdown, sezioni «Fonti», «Bibliografia», «Riferimenti». Le battute comprendono gli spazi e non gli a capo.
"""
import argparse
import re
import statistics as st

MARCATORI = re.compile(r"\s*\[F\d+(?:\s*,\s*F?\d+)*\]")


SERVIZIO = re.compile(r"^(?:\d+[.)]\s*)?(?:fonti|bibliografia|riferimenti(?: bibliografici)?)\s*$", re.I)


def pulisci(testo):
    return re.sub(r"[*_`>]", "", MARCATORI.sub("", testo))


def sezioni(testo):
    """[(titolo, [capoversi])]; il testo prima del primo titolo e' l'attacco."""
    fuori = [("(attacco)", [])]
    for r in testo.split("\n"):
        s = r.strip()
        if not s or s.startswith("---"):
            continue
        if s.startswith("#"):
            fuori.append((s.lstrip("# ").strip(), []))
        else:
            fuori[-1][1].append(pulisci(s))
    return [x for x in fuori if x[1] and not SERVIZIO.match(x[0])]


def conta(testo):
    return sum(1 for _, cc in sezioni(testo) for c in cc
               for p in c.split() if re.search(r"[0-9A-Za-zÀ-ÿ]", p))


def misure(testo, tetto, strumentali, minimo=None):
    misurata = bool(strumentali)
    if strumentali == ["nessuna"]:
        strumentali = []
    sez = sezioni(testo)
    cap = [c for _, cc in sez for c in cc]
    lung = [len(c) for c in cap]
    tot = sum(lung)
    if not tot:
        raise SystemExit("Nessun testo di corpo da contare.")
    frasi = [len(f.split()) for c in cap for f in re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Ý«])", c)]
    for t, cc in sez:
        segno = " [strumentale]" if t in strumentali else ""
        print(f"{sum(map(len, cc)):>7}  {t}{segno}")
    ignote = [s for s in strumentali if s not in [t for t, _ in sez]]
    if ignote:
        raise SystemExit(f"Sezione strumentale non trovata: {ignote}")
    strum = sum(len(c) for t, cc in sez if t in strumentali for c in cc)
    print(f"{tot:>7}  CORPO, battute spazi inclusi")
    if misurata:
        print(f"B10  sostanza {100 * (tot - strum) / tot:.0f}% / strumentale {100 * strum / tot:.0f}%")
    else:
        print("B10  ripartizione non misurata: indicare le sezioni con --strumentale")
    if minimo:
        print(f"Q5   minimo di formato {minimo}: {'raggiunto' if tot >= minimo else 'NON RAGGIUNTO'}")
    if tetto:
        lim = tetto * 0.95
        print(f"Q5   limite operativo {lim:.0f}: {'rientra' if tot <= lim else 'SUPERATO'}")
    cv = st.pstdev(lung) / st.mean(lung)
    rilievi = [n for n, vero in [
        (f"CV capoversi {cv:.2f} sotto 0,45", cv < 0.45),
        ("nessun capoverso sotto 120 battute", min(lung) >= 120),
        ("nessuna frase sotto 8 parole", min(frasi) >= 8),
        ("escursione fra frasi sotto 5 volte", max(frasi) / min(frasi) < 5)] if vero]
    print(f"Q10  CV {cv:.2f}; " + ("; ".join(rilievi) if rilievi else "nessun rilievo"))


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--battute", action="store_true")
    a.add_argument("--tetto", type=int)
    a.add_argument("--minimo", type=int)
    a.add_argument("--strumentale", action="append", default=[])
    a.add_argument("file", nargs="+")
    o = a.parse_args()
    if any(p.lower().endswith((".docx", ".pdf")) for p in o.file):
        raise SystemExit("Questo controllo legge il testo .md o .txt, non Word o PDF: si esegue sul sorgente.")
    for p in o.file:
        testo = open(p, encoding="utf-8").read()
        if o.battute:
            misure(testo, o.tetto, o.strumentale, o.minimo)
        else:
            print(f"{conta(testo):>6}  {p}")
