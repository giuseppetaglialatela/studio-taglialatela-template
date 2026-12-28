#!/usr/bin/env python3
"""Controlli tipografici meccanici sul corpo di un articolo (ME, B13).

Uso: python3 controlla_tipografia.py testo.md [--fonti fonti.csv]

Cinque controlli, nessun giudizio sul significato:
  T1  richiamo attaccato a una cifra: dopo l'impaginazione l'apice si legge come
      parte del numero («26²», «1:16»). Conta anche una cifra seguita solo da
      punteggiatura prima del richiamo.
  T2  autore citato per nome senza una nota sua: con --fonti, il richiamo della
      frase deve puntare a una voce il cui primo autore è quel cognome.
  T3  cifra senza richiamo nella stessa frase. È un elenco da valutare, non un
      errore: una cifra può venire dalla frase precedente o non essere un dato.
  T4  affermazione di frequenza («spesso», «di solito», «quasi sempre») senza
      richiamo: o ha una fonte, o si dichiara esperienza propria, o si toglie.
      Elenco da valutare.
  T5  prima persona e parlato («noi», «darei»). Elenco da valutare: conta solo se il
      registro approvato è impersonale (MC 7.2).
Se il testo non ha alcun richiamo T1 è «non applicabile», e lo è T2 se non trova autori.
Richiami riconosciuti: [F012], [F012, F014], [3], [3,4], apici ¹²³.
Salta titoli, sezioni di servizio e bibliografia. Esce 1 se trova T1 o T2,
2 se una riga del registro ha un numero di campi diverso dalla testata.
"""
import re
import sys

RICH = r"(?:\[(?:F?\d+)(?:\s*,\s*F?\d+)*\]|[¹²³⁴⁵⁶⁷⁸⁹⁰]+)"
T1 = re.compile(r"(\d[\d.,]*)\s*([.,;:]?)\s*(" + RICH + ")")
AUTORE = re.compile(r"\b([A-ZÀ-Ý][a-zà-ÿ'’-]+)(?:\s+(?:et al\.|e coll\.|e colleghi)|\s+\(?((?:19|20)\d{2})\b)")
# cifre che sono parte di nomi o codici: N01, H2, B12, CYP3A4, Note 1 e 48
CODICE = re.compile(r"(?<![\w])(?:[A-Za-z]+\d+[A-Za-z\d]*|Note?\s+\d+(?:\s*(?:e|,)\s*\d+)*|(?:sezione|paragrafo|n\.)\s+[\d.]+(?:/\d+)?)(?![\w])")
CIFRA = re.compile(r"(?<![\w/])\d+(?:[.,]\d+)?")
SERVIZIO = re.compile(r"^#+\s*(?:\d+[.)]\s*)?(?:bibliografia|riferimenti|fonti\s*$|nota biografica|note redazionali|"
                      r"titoli proposti|pacchetto|dichiarazion|scheda per la redazione)", re.I)
FRASE = re.compile(r"(?<=[.!?])(?:\s*" + RICH + r")*\s+(?=[«\"(]?[A-ZÀ-Ý])")
FREQ = re.compile(r"\b(?:spesso|quasi tutt[ie]|di frequente|(?:nella|la) (?:grande )?maggioranza de\w+|poch[ie] pazienti|abitualmente|"
                  r"(?:errore|problema|abitudine|dubbio) (?:molto |piuttosto )?(?:comune|diffus[oa]|frequente)|quasi sempre|quasi mai|di solito|raramente|frequentemente|in genere|"
                  r"(?:la )?maggior parte|molti|molte|sempre più)\b", re.I)
PARLATO = re.compile(r"\b(?:noi|(?:li|le|lo|la) consegniamo|correggiamo|diciamo|possiamo|consegniamo|"
                     r"[a-z]*(?:erei|irei|darei|farei|direi|starei|vorrei|potrei|dovrei|proporrei|saprei|andrei)|"
                     r"i nostri pazienti|dei nostri pazienti|non dubito|non mi aspetto|io)\b", re.I)
NONDATO = re.compile(r"^(?:19|20)\d{2}$")


def capoversi(testo):
    fuori = False
    for riga in testo.split("\n"):
        s = riga.strip()
        if s.startswith("#"):
            fuori = bool(SERVIZIO.match(s))
            continue
        if fuori or not s or s.startswith(("---", "|", ">", "*(", "**A —", "**B —", "**Occhiello", "**Sommario", "Tema ")):
            continue
        yield s


def frasi(cap):
    pos = 0
    for m in FRASE.finditer(cap):
        yield cap[pos:m.end()].strip()
        pos = m.end()
    if cap[pos:].strip():
        yield cap[pos:].strip()


def primi_autori(percorso):
    out, campi = {}, None
    for n, riga in enumerate(open(percorso, encoding="utf-8-sig"), 1):
        if not riga.strip():
            continue
        c = riga.split("|")
        campi = campi or len(c)
        if len(c) != campi:
            print(f"Registro, riga {n} ({c[0][:20].strip()}): {len(c)} campi invece di {campi}. "
                  "Una barra «|» di troppo o di meno sposta i campi: controllo NON eseguito.")
            sys.exit(2)
        if len(c) > 3 and re.match(r"F\d+$", c[0]):
            out[c[0]] = c[3].split()[0].strip(",.").lower() if c[3].split() else ""
    return out


def main(argv):
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return 2
    autori = primi_autori(argv[argv.index("--fonti") + 1]) if "--fonti" in argv else None
    if argv[0].lower().endswith((".docx", ".pdf")):
        print("Questo controllo legge il testo .md o .txt, non Word o PDF: si esegue sul sorgente.")
        return 2
    testo = open(argv[0], encoding="utf-8").read()
    t1, t2, t3, t4, t5 = [], [], [], [], []
    for cap in capoversi(testo):
        for m in T1.finditer(cap):
            t1.append(f"«…{cap[max(0, m.start() - 35):m.end()]}»")
        for f in frasi(cap):
            pulita = CODICE.sub(" ", re.sub(RICH, " ", f))
            cifre = [c for c in CIFRA.findall(pulita) if not NONDATO.match(c)]
            rich = re.findall(r"F\d+", " ".join(re.findall(RICH, f)))
            if cifre and not re.search(RICH, f):
                t3.append(f"{', '.join(cifre[:4])} — «{f[:110]}{'…' if len(f) > 110 else ''}»")
            q = FREQ.search(f)
            if q and not re.search(RICH, f):
                t4.append(f"«{q.group(0)}» — «{f[:130]}{'…' if len(f) > 130 else ''}»")
            if PARLATO.search(f):
                t5.append(f"«{PARLATO.search(f).group(0)}» — «{f[:110]}{'…' if len(f) > 110 else ''}»")
            for m in AUTORE.finditer(f):
                nome = m.group(1)
                if nome in ("Nota", "Note", "Regolamento", "Decreto", "Legge", "Tabella", "Figura"):
                    continue
                if not re.search(RICH, f):
                    t2.append(f"{nome}: nessun richiamo nella frase — «{f[:90]}…»")
                elif autori is not None and rich and not any(autori.get(r, "") == nome.lower() for r in rich):
                    t2.append(f"{nome}: il richiamo punta a {', '.join(rich)}, primo autore diverso — «{f[:90]}…»")
    # l'esponente di un'unità (m², cm³) non è un richiamo
    con_richiami = any(re.search(RICH, re.sub(r"(?<=m)[²³]", "", c)) for c in capoversi(testo))
    na = "non applicabile: nessun richiamo nel testo"
    print(f"T1 richiamo attaccato a una cifra: {len(t1) if con_richiami or t1 else na}")
    for x in t1:
        print("   ", x)
    print(f"T2 autore senza nota propria: {len(t2) if con_richiami or t2 else na}" + ("" if autori is not None else " (senza --fonti: solo frasi senza richiamo)"))
    for x in t2:
        print("   ", x)
    print(f"T3 cifre senza richiamo nella frase, da valutare: {len(t3)}")
    for x in t3:
        print("   ", x)
    print(f"T4 affermazioni di frequenza senza richiamo, da valutare: {len(t4)}")
    for x in t4:
        print("   ", x)
    print(f"T5 prima persona e parlato, da togliere se il registro è impersonale (MC 7.2): {len(t5)}")
    for x in t5:
        print("   ", x)
    return 1 if t1 or t2 else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
