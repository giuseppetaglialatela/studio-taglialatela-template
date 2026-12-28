#!/usr/bin/env python3
"""Cerca le sequenze di parole identiche fra un testo e altri testi (ME, B14).

Uso: python3 controlla_ricalco.py testo.md confronto1 [confronto2 ...] [--parole 10]
     I file possono essere .md, .txt o .pdf (con pdftotext).

Serve a due controlli diversi:
  - contro le fonti in italiano: una parafrasi troppo vicina va riscritta o virgolettata;
  - contro i propri testi già offerti, ceduti o in valutazione (tesi e pubblicati compresi).
Stampa i brani in comune di almeno N parole, dal più lungo, e la quota del testo coperta.
Non vede le traduzioni né le parafrasi con parole cambiate. Un brano in comune può
essere lecito (nome di uno studio, formula di legge): l'elenco si valuta.
Esce 1 se trova almeno un brano.
"""
import re
import subprocess
import sys
from pathlib import Path


def leggi(p):
    if p.lower().endswith(".pdf"):
        return subprocess.run(["pdftotext", p, "-"], capture_output=True, text=True, check=True).stdout
    return Path(p).read_text(encoding="utf-8")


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


def parole(t):
    t = senza_fonti(t)
    t = re.sub(r"[-\u2010\u00ad]\s*\n\s*", "", t)
    t = re.split(r"(?im)^\W*(?:\d+[.)]?\s*)?(?:bibliografia|riferimenti)\s*$", t)[0] if len(t) < 400000 else t
    t = re.sub(r"\[[^\]]*\]", " ", t)
    return re.findall(r"[0-9]+(?:[.,][0-9]+)*|[a-zà-ÿ]{2,}", t.lower())


def main(argv):
    n = 10
    if "--parole" in argv:
        i = argv.index("--parole")
        n = int(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    if len(argv) < 2:
        print(__doc__)
        return 2
    a = parole(leggi(argv[0]))
    trovati = 0
    for f in argv[1:]:
        b = parole(leggi(f))
        dove = {}
        for i in range(len(b) - n + 1):
            dove.setdefault(tuple(b[i:i + n]), []).append(i)
        i, brani, coperte = 0, [], 0
        while i <= len(a) - n:
            best = 0
            for j in dove.get(tuple(a[i:i + n]), []):
                k = n
                while i + k < len(a) and j + k < len(b) and a[i + k] == b[j + k]:
                    k += 1
                best = max(best, k)
            if best:
                brani.append((best, " ".join(a[i:i + best])))
                coperte += best
                i += best
            else:
                i += 1
        trovati += len(brani)
        print(f"{Path(argv[0]).name} / {Path(f).name}: {len(brani)} brani di almeno {n} parole, "
              f"{100 * coperte / max(1, len(a)):.1f}% del testo")
        for k, x in sorted(brani, reverse=True)[:15]:
            print(f"   {k} parole: «{x[:200]}{'…' if len(x) > 200 else ''}»")
    return 1 if trovati else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
