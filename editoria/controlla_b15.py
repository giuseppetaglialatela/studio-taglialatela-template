#!/usr/bin/env python3
"""Ferma una tabella B15 incompleta o generica (ME, B15; MC, giro 1).

Uso: python3 controlla_b15.py tabella.md     controlla la tabella
     python3 controlla_b15.py tabella.md --collaudo   sul testo finito: ogni casella deve dire
                                             «nel testo» o «omesso», e le omissioni si contano
     python3 controlla_b15.py --modello      stampa la tabella vuota da compilare

Ferma: tabella assente o senza righe, casella vuota, «non pertinente» senza motivo,
casella fatta SOLO di formule generiche («se controindicato», «vedi scheda»), medicinale
la cui fonte non cita i paragrafi 4.3 e 4.4. Accetta NP e NC per «non pertinente» e «non
controllata», e il rimando a un'altra riga («Come 6»). Conta le caselle «non
controllata», anche con NC a metà casella: non fermano ma impediscono di dichiarare B15 superato.
NON vede: una casella specifica ma incompleta o sbagliata, un consiglio che manca dalla
tabella, una tabella scritta dopo il testo. Un esito pulito non è un B15 superato.
Esce 1 se qualcosa è da completare.
"""
import re
import sys

COLONNE = ["Consiglio", "Chi non può", "Dose e durata massima",
           "Se il lettore lo segue, che cosa può andare storto",
           "Quando inviare al medico, e con quale urgenza",
           "Autorizzato in Italia per quell'uso, regime di fornitura", "Fonte"]

# parole che da sole non dicono nulla: se nella casella resta solo questo, è generica
VUOTE = re.compile(
    r"\b(?:non|se|o|e|ed|a|ad|al|alla|ai|di|del|della|delle|dei|da|dal|in|il|la|lo|le|i|gli|l|per|con|su|"
    r"caso|salvo|sempre|necessario|serve|occorre|dubbio|problemi|eventuali|"
    r"controindicat[oaie]|controindicazion[ei]|tollerat[oaie]|intolleranz[ae]|indicat[oaie]|"
    r"nessun[oa]?|nulla|niente|not[oaie]|sì|si|no|"
    r"vedi|vedere|si|veda|come|da|scheda|tecnica|rcp|foglio|foglietto|illustrativo|fonte|paragraf[oi]|par|sezion[ei]|"
    r"sentire|consultare|chiedere|rivolgersi|parere|medico|farmacista)\b|[\d.,;:()§«»\"'’…\s-]", re.I)


NP = r"(?:non pertinente|NP)\b"
NC = r"(?:non controllat[aeio]|NC)\b"
# dentro una casella vale solo la sigla, o la formula a inizio frase: «ipertensione non
# controllata» è una malattia, non una verifica mancante
NC_DENTRO = re.compile(r"\bNC\b|(?:^|[.;:]\s+)[Nn]on controllat[aeio]\b")
STATO = re.compile(r"\bnel testo\b|\bomess[oaie]\b", re.I)


def righe_tabella(testo):
    """Le righe della prima tabella la cui testata comincia con «Consiglio»."""
    dentro, fuori = False, []
    for r in testo.split("\n"):
        s = r.strip()
        if not s.startswith("|"):
            if dentro:
                break
            continue
        c = [x.strip() for x in s.strip("|").split("|")]
        if s.endswith("||"):
            c.append("")
        if not dentro:
            dentro = c[0].strip("*").lower().startswith("consiglio")
        elif not re.fullmatch(r"[|\s:-]+", s):
            fuori.append(c)
    return fuori


def difetto(casella):
    c = re.sub(r"[*_`]", "", casella).strip()
    if not re.search(r"\w", c):
        return "vuota"
    m = re.match(NP + r"(.*)", c, re.I)
    if m:
        return "" if re.search(r"\w{3,}", m.group(1)) else "«non pertinente» senza motivo"
    if re.match(NC, c, re.I) or re.match(r"come (?:il |la )?(?:riga |consiglio )?\d+\b", c, re.I):
        return ""
    return "" if VUOTE.sub("", c) else f"solo una formula generica: «{c}»"


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    if argv[0] == "--modello":
        print("| " + " | ".join(COLONNE) + " |")
        print("|" + "---|" * len(COLONNE))
        return 0
    righe = righe_tabella(open(argv[0], encoding="utf-8").read())
    if not righe:
        print("Nessuna tabella B15 con almeno una riga: da compilare.")
        return 1
    collaudo = "--collaudo" in argv
    guai, sospese, omesse = [], 0, 0
    for i, c in enumerate(righe, 1):
        if len(c) != len(COLONNE):
            guai.append(f"riga {i}: {len(c)} caselle invece di {len(COLONNE)}")
            continue
        for nome, x in zip(COLONNE[1:-1], c[1:-1]):
            d = difetto(x)
            if d:
                guai.append(f"riga {i}, {nome}: {d}")
            elif collaudo and not re.match(f"{NP}|{NC}", x, re.I) and not STATO.search(x):
                guai.append(f"riga {i}, {nome}: manca «nel testo» o «omesso»")
            omesse += bool(re.search(r"\bomess[oaie]\b", x, re.I))
        sospese += sum(bool(re.match(NC, x, re.I) or NC_DENTRO.search(x)) for x in c[1:])
        fonte = c[-1]
        if not c[0]:
            guai.append(f"riga {i}: manca il consiglio")
        if not re.search(r"\w", fonte):
            guai.append(f"riga {i}, Fonte: vuota")
        elif not re.match(f"{NP}|{NC}", c[-2], re.I) and not re.match(NC, fonte, re.I):
            manca = [p for p in ("4.3", "4.4") if not re.search(rf"(?<![\d.]){re.escape(p)}(?!\d)", fonte)]
            if manca:
                guai.append(f"riga {i}, Fonte: è un medicinale e manca {' e '.join(manca)} della scheda")
    for g in guai:
        print(g)
    print(f"B15: {len(righe)} consigli, {len(guai)} punti da completare, {sospese} non controllate"
          + (f", {omesse} caselle con omissioni" if collaudo else ""))
    return 1 if guai else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
