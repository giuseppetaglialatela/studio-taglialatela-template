#!/usr/bin/env python3
"""Prepara l'elenco per verificatore_fonti.md (ME, B11).

Uso: python3 estrai_frasi.py testo.md [altro.docx ...] > elenco.md
     python3 estrai_frasi.py --prima vecchio.md testo.md    solo le frasi nuove o cambiate
Elenca TUTTE le frasi, saltando bibliografia e sezioni di servizio. La colonna
Motivo segnala cifre, quantita' in lettere e parole assolute; «da valutare» vuol
dire che chi prepara l'elenco cerca il passo; se la frase non dipende da una fonte la
riga resta, senza passo, e la classifica il revisore. Una frase che apre con un rimando («ne», «ciò»,
«questi pazienti», «l'altro») porta davanti la precedente tra parentesi quadre (A13).
La colonna Contesto riporta fino a due frasi precedenti dello stesso capoverso: non si
giudicano. I titoli hanno motivo «titolo»: sono le sole righe che si tolgono.
Con --prima il confronto tiene i marcatori di fonte: cambia anche la frase che passa da
[F001] a [F003]. I numeri di riga restano quelli del testo intero.
Non legge note a pie' di pagina, figure e caselle di testo dei .docx.
"""
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
ABBR = re.compile(
    r"(?:\b(?:es|cfr|pag|pagg|p|pp|n|nn|art|artt|al|vs|fig|figg|tab|tabb|cap|capp|"
    r"sez|par|lett|dott|prof|sig|ca|approx|vol|ed|min|max|[A-Z]))\.$", re.I)
FINE = re.compile(r"[.!?…][»”\")\]*_]*(?:\s*\[(?:F?\d+(?:\s*,\s*F?\d+)*)\]|[⁰¹²³⁴⁵⁶⁷⁸⁹])*\s+(?=[«“\"(\[*_]*[A-ZÀ-Ý0-9])")
NOTE = re.compile(r"\[\^?F?\d+(?:\s*[,;–-]\s*F?\d+)*\]|[⁰¹²³⁴⁵⁶⁷⁸⁹]+")
LETTERE = re.compile(
    r"\b(?:due|tre|quattro|cinque|sei(?=\s+(?:mesi|settimane|giorni|anni|ore|volte|su|pazienti|studi))|"
    r"sette|otto|nove|dieci|dodici|quindici|venti|trenta|cento|mille|metà|doppi[oa]|tripl[oa]|"
    r"raddoppi\w*|dimezz\w*|(?:un|due)\s+terz[oi]|(?:un|tre)\s+quart[oi]|un\s+quinto|"
    r"(?:una|la)\s+maggioranza|maggior\s+parte)\b", re.I)
SIGLA = re.compile(r"\b[A-Za-z]+\d\w*")   # H2, B12, CYP2C19: il numero fa parte del nome
ASSOLUTE = re.compile(
    r"\b(?:unic[oaie]|unicamente|nessun[oa]?|tutt[ie]|sempre|mai|soltanto|solo|sol[aie]|"
    r"esclusivamente|ogni|qualsiasi)\b", re.I)

# apertura che rimanda alla frase precedente (A13, 18/12/2026)
RIMANDO = re.compile(
    r"^[«“\"(]*(?:(?:in|per|su|tra|fra|da|di|a|con|nei|negli|nelle|nel|nella|dai|dagli|"
    r"dalle|ai|agli|alle|sui|sugli|sulle|oltre\s+a)\s+)?"
    r"(?:ciò|ne|quindi|pertanto|gli\s+stessi\s+autori|(?:quest[aeio]|quest['’]|tal[ei])|"
    r"(?:lo|la|gli|le)\s+stess[aeio]|l['’]altr[oa])\b", re.I)


# sezioni di servizio del pacchetto di consegna: non sono testo da verificare
SERVIZIO = re.compile(r"^(?:\d+[.)]\s*)?(?:titoli proposti|dichiarazioni$|pacchetto di consegna|fonti$|bibliografia|riferimenti|nota biografica|"
                      r"dichiarazione di conteggio|note redazionali|indice|sommario e indice)", re.I)


def blocchi_docx(percorso):
    with zipfile.ZipFile(percorso) as z:
        corpo = ET.fromstring(z.read("word/document.xml")).find(W + "body")

    def testo(p):
        pezzi = []
        for r in p.iter(W + "r"):
            va = r.find(f"{W}rPr/{W}vertAlign")
            t = "".join((x.text or "") if x.tag == W + "t" else " "
                        for x in r if x.tag in (W + "t", W + "tab", W + "br"))
            # richiami di nota numerici in apice
            if va is not None and va.get(W + "val") == "superscript" and re.fullmatch(r"[\d,\s–-]+", t or ""):
                continue
            pezzi.append(t)
        return "".join(pezzi).strip()

    for el in corpo:
        if el.tag == W + "tbl":
            for riga in el.iter(W + "tr"):
                yield "tabella", " / ".join(
                    " ".join(testo(p) for p in c.iter(W + "p")).strip() for c in riga.iter(W + "tc"))
        else:
            for p in ([el] if el.tag == W + "p" else el.iter(W + "p")):
                s = p.find(f"{W}pPr/{W}pStyle")
                nome = (s.get(W + "val") if s is not None else "").lower()
                if nome.startswith(("toc", "sommario")):
                    continue
                yield ("titolo" if nome.startswith(("heading", "titolo", "title")) else "testo"), testo(p)


def blocchi_md(percorso):
    buf = []
    for riga in open(percorso, encoding="utf-8").read().split("\n") + [""]:
        s = riga.strip()
        nuovo = re.match(r"(?:[-*+•]|\d{1,2}[.)])\s+", s)
        speciale = s.startswith(("#", "|")) or re.fullmatch(r"[-*_]{3,}", s)
        if (not s or speciale or nuovo) and buf:
            yield "testo", " ".join(buf)
            buf = []
        if s.startswith("#"):
            yield "titolo", s.lstrip("# ")
        elif s.startswith("|"):
            if not re.fullmatch(r"[|\s:-]+", s):
                yield "tabella", " / ".join(c.strip() for c in s.strip("|").split("|"))
        elif s and not speciale:
            buf.append((s[nuovo.end():] if nuovo else s).lstrip("> "))


def frasi(t):
    inizio = 0
    for m in FINE.finditer(t):
        if ABBR.search(t[inizio:m.start() + 1]):
            continue
        yield t[inizio:m.end()].strip()
        inizio = m.end()
    if t[inizio:].strip():
        yield t[inizio:].strip()


def motivo(f):
    pulita = NOTE.sub(" ", f)
    if re.search(r"\d", SIGLA.sub(" ", pulita)):
        return "cifra"
    if LETTERE.search(pulita):
        return "quantità"
    if ASSOLUTE.search(pulita):
        return "assoluta"
    return "da valutare"


def frasi_di(percorso):
    """Le frasi di un testo, marcatori compresi, a meno degli spazi."""
    fuori = set()
    for tipo, t in (blocchi_docx(percorso) if percorso.lower().endswith(".docx") else blocchi_md(percorso)):
        fuori.update(" ".join(f.split()) for f in ([t] if tipo != "testo" else frasi(t)))
    return fuori


def main(percorsi):
    vecchie = None
    if "--prima" in percorsi:
        i = percorsi.index("--prima")
        if len(percorsi) < i + 3:
            sys.exit(__doc__)
        vecchie = frasi_di(percorsi[i + 1])
        percorsi = percorsi[:i] + percorsi[i + 2:]
    n, conti, righe, saltate = 0, {}, [], []
    for p in percorsi:
        sezione, prec = "-", None
        for tipo, t in (blocchi_docx(p) if p.lower().endswith(".docx") else blocchi_md(p)):
            if not t:
                continue
            if tipo == "titolo":
                prec = None
                sezione = re.sub(r"[*_]", "", t)
                if SERVIZIO.match(sezione):
                    saltate.append(sezione)
            if SERVIZIO.match(sezione):
                continue
            capoverso = []
            for f in ([t] if tipo != "testo" else frasi(t)):
                if not re.search(r"[A-Za-zÀ-ÿ]", f):
                    continue
                m = "titolo" if tipo == "titolo" else motivo(f)
                n += 1
                conti[m] = conti.get(m, 0) + 1
                testo_riga = f
                if tipo == "testo" and prec and RIMANDO.match(f):
                    testo_riga = f"[{prec}] {f}"
                    conti["con rimando"] = conti.get("con rimando", 0) + 1
                contesto = " ".join(capoverso[-2:]).replace("|", "/")
                if tipo == "testo":
                    prec = f
                    capoverso.append(f)
                if vecchie is not None and " ".join(f.split()) in vecchie:
                    continue
                righe.append(f"| {n} | {m} | {sezione.replace('|', '/')} | {contesto} | {testo_riga.replace('|', '/')} | | | | |")
    print("| N. | Motivo | Sezione | Contesto | Frase del testo | Fonte | Pagina o sezione | Studio | Passo della fonte |")
    print("|---|---|---|---|---|---|---|---|---|")
    print("\n".join(righe))
    print(f"{n} frasi elencate: " + ", ".join(f"{k} {v}" for k, v in sorted(conti.items())),
          file=sys.stderr)
    if vecchie is not None:
        print(f"{len(righe)} frasi nuove o cambiate", file=sys.stderr)
    if saltate:
        print("Sezioni saltate: " + "; ".join(saltate), file=sys.stderr)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
