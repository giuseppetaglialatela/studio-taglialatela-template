#!/usr/bin/env python3
"""Controlla che i passi trascritti nel registro esistano davvero nella fonte (ME, B11).

Uso: python3 controlla_passi.py registro.csv                      stato dei passi, senza fonti
     python3 controlla_passi.py registro.csv --id F012 fonte.pdf  confronto con la fonte
                                                (.pdf con pdftotext, oppure .txt)

Il campo riscontro_verbatim contiene passi separati da «~~»; le note tra parentesi
quadre in coda (paragrafo, uso) e «- capX-notaY» non fanno parte del passo; «[...]»
segna un taglio. Esiti:
  TROVATO   il passo è nella fonte, a meno di spazi, accenti, virgolette e trattini
  DIVERSO   c'è un passo molto simile ma non uguale: si stampa quello della fonte
  SIMBOLO   parole e cifre uguali, cambia un segno (≥, <, =) che il PDF può rendere male:
            si guarda la pagina
  TAGLIATO  il passo è nella fonte, ma subito prima c'è una negazione rimasta fuori,
            oppure in fondo o subito dopo c'è un'eccezione («unless», «salvo»)
  ASSENTE   nessun passo simile: trascrizione sbagliata, traduzione o altra versione
Non vede l'eccezione che sta più avanti o nella frase dopo.
Non giudica il significato: un passo TROVATO può essere fuori contesto. Le tabelle e le
colonne del PDF possono dare un DIVERSO o un ASSENTE falso: si guarda la pagina.
I pezzi sotto 15 caratteri non si confrontano: si elencano come «non controllati».
Esce 1 se c'è un esito diverso da TROVATO o un pezzo non controllato; 2 se il controllo non
è stato eseguito: fonte illeggibile, nessun passo, riga del registro con una barra «|» di
troppo o di meno, che sposta i campi.
"""
import difflib
import re
import subprocess
import sys
import unicodedata

WEB = re.compile(r"strumento (?:di lettura )?web|estrazion\w+ web|modello intermedio|da ricontrollare", re.I)


def norma(t):
    t = t.replace("\u00ad", "")
    t = re.sub(r"[-\u2010\u2011]\s*\n\s*", "-", t)
    t = unicodedata.normalize("NFKD", t)
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"[‐‑‒–—−]", "-", t)
    t = re.sub(r"['’‘`´\"“”«»]", "", t)
    t = re.sub(r"\s+", " ", t).lower()
    t = re.sub(r"\s*-\s*", "-", t)
    t = re.sub(r"(?<=[a-z])-(?=[a-z])", "", t)   # sillabazione a fine riga e parole composte
    t = re.sub(r"(\d)\s+%", r"\1%", t)
    t = re.sub(r"\s*/\s*", "/", t)
    return t.strip()


def spoglia(t):
    """Solo parole e cifre; il separatore decimale resta, perché 1.5 non è 15."""
    t = re.sub(r"(?<=\d)([.,])(?=\d)", lambda m: "_p_" if m.group(1) == "." else "_v_", t)
    return " " + " ".join(re.findall(r"\w+", t)) + " "


def passi(campo, corti=None):
    """I passi del campo; in «corti», se dato, finiscono i pezzi troppo brevi."""
    campo = campo.strip()
    if campo.startswith('"') and campo.endswith('"'):
        campo = campo[1:-1]
    # il «~~» separa anche i pezzi di una nota tra quadre: si tolgono prima le note
    campo = re.sub(r"\[\s*(?:\.\.\.|…)\s*\]", "\0", campo)
    campo = re.sub(r"\[[^\[\]]*\]", " ", campo)
    out = []
    for p in campo.split("~~"):
        q = re.findall(r'""(.+?)""', p)
        for x in (q or [p]):
            x = re.sub(r"\s-\s*cap\d.*$", "", x).strip(' "')
            x = re.sub(r"\((?:par|sez|tab|abstract|results|methods|p)\b[^)]*\)\s*$", "", x, flags=re.I).strip(' "')
            pezzi = [s.strip(" .;,") for s in x.split("\0")]
            if corti is not None:
                corti.extend(s for s in pezzi if len(s) < 15 and re.search(r"\w", s))
            pezzi = [s for s in pezzi if len(s) >= 15]
            if pezzi:
                out.append(pezzi)
    return out


def testo_fonte(p):
    if p.lower().endswith(".pdf"):
        return subprocess.run(["pdftotext", p, "-"], capture_output=True, text=True, check=True).stdout
    return open(p, encoding="utf-8").read()


def simile(passo, fonte):
    """Finestra della fonte più vicina al passo (parole), con il suo punteggio."""
    pp, ff = passo.split(), fonte.split()
    n, insieme = len(pp), set(pp)
    dentro = [w in insieme for w in ff]
    if len(ff) <= n:
        cand = [0]
    else:
        s = sum(dentro[:n])
        punti = [(s, 0)]
        for i in range(1, len(ff) - n + 1):
            s += dentro[i + n - 1] - dentro[i - 1]
            punti.append((s, i))
        cand = [i for _, i in sorted(punti, reverse=True)[:12]]
    migliore = (0, "")
    for i in cand:
        f = " ".join(ff[max(0, i - 2):i + n + 1]) if len(ff) > n else " ".join(ff)
        r = difflib.SequenceMatcher(None, passo, f, autojunk=False).ratio()
        if r > migliore[0]:
            migliore = (r, f)
    return migliore


# «non» dentro un termine tecnico non nega la frase (NAION, steatosi non alcolica…)
TERMINI_NON = re.compile(r"\bnon[- ]?(?=(?:arterit|alcol|invasiv|inferior|oral|prolifer|hodgkin|steroid|insulin|ospedal)\w*)")


def negazione(passo, fonte):
    """Le parole prima del passo, se contengono una negazione nella stessa frase."""
    prima = re.split(r"[.;:]\s", fonte[max(0, fonte.index(passo) - 400):fonte.index(passo)])[-1]
    prima = TERMINI_NON.sub("", prima).split()[-4:]
    return " ".join(prima) if set(prima) & {"non", "not", "no", "nessun", "nessuna", "never", "without", "senza"} else ""


ECCEZIONE = (r"(?:unless|except(?: for| in| when)?|salvo|tranne|eccetto|a meno che|a meno di|fatta eccezione|"
             r"ad eccezione d\w+|ad esclusione d\w+|con l ?eccezione d\w+)")


def eccezione(passo, fonte):
    """L'eccezione con cui il passo finisce, o che lo segue subito, rimasta fuori."""
    m = re.search(r"\b" + ECCEZIONE + r"$", passo)
    if m:
        return m.group(0)
    dopo = fonte[fonte.index(passo) + len(passo):][:120]
    m = re.match(r"[\s,;(]*(" + ECCEZIONE + r"\b[^.;]*)", dopo)
    return " ".join(m.group(1).split()[:8]) if m else ""


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    righe = open(argv[0], encoding="utf-8-sig").read().splitlines()
    testa = righe[0].split("|")
    if "riscontro_verbatim" not in testa:
        print("Il registro non ha il campo riscontro_verbatim: nessun passo da controllare.")
        return 2
    storte = [(n, r) for n, r in enumerate(righe[1:], 2) if r.strip() and len(r.split("|")) != len(testa)]
    if storte:
        for n, r in storte:
            print(f"riga {n} ({r.split('|')[0][:20]}): {len(r.split('|'))} campi invece di {len(testa)}")
        print("Una barra «|» di troppo o di meno sposta i campi: controllo NON eseguito.")
        return 2
    reg = [dict(zip(testa, r.split("|"))) for r in righe[1:] if r.strip()]
    if "--id" not in argv:
        verif = [r for r in reg if r["stato"].startswith("verificata")]
        senza = [r["id"] for r in verif if not passi(r["riscontro_verbatim"])]
        web = [r["id"] for r in verif if passi(r["riscontro_verbatim"])
               and WEB.search(r["riscontro_verbatim"] + r["esito_sintetico"])]
        tot = sum(len(passi(r["riscontro_verbatim"])) for r in verif)
        print(f"Fonti verificate: {len(verif)}. Passi trascritti: {tot}.")
        print(f"Verificate senza alcun passo: {len(senza)}" + (" — " + ", ".join(senza) if senza else ""))
        print(f"Con passi e una lettura web o da ricontrollare nella storia: {len(web)}" + (" — " + ", ".join(web) if web else ""))
        return 1 if senza or web else 0
    i = argv.index("--id")
    chi, file = argv[i + 1], argv[i + 2]
    riga = next((r for r in reg if r["id"] == chi), None)
    if riga is None:
        print(f"{chi} non è nel registro.")
        return 2
    fonte = norma(testo_fonte(file))
    if len(fonte) < 200:
        print("La fonte non contiene testo leggibile (scansione?): controllo NON eseguito.")
        return 2
    conti = {"TROVATO": 0, "TAGLIATO": 0, "SIMBOLO": 0, "DIVERSO": 0, "ASSENTE": 0}
    nuda = spoglia(fonte)
    corti = []
    elenco = passi(riga["riscontro_verbatim"], corti)
    for s in corti:
        print(f"NON CONTROLLATO  troppo breve: «{s}»")
    if not elenco:
        print(f"{chi}: nessun passo confrontato, controllo NON eseguito.")
        return 2
    for pezzi in elenco:
        for p in pezzi:
            n = norma(p)
            if n in fonte:
                neg = negazione(n, fonte)
                ecc = eccezione(n, fonte)
                conti["TAGLIATO" if neg or ecc else "TROVATO"] += 1
                if ecc:
                    print(f"TAGLIATO  registro: «{n}»\n         eccezione, nella fonte: «{ecc}»")
                if neg:
                    print(f"TAGLIATO  registro: «{n}»\n         prima, nella fonte: «{neg}»")
                continue
            r, f = simile(n, fonte)
            esito = "SIMBOLO" if spoglia(n) in nuda else "DIVERSO" if r >= 0.75 else "ASSENTE"
            conti[esito] += 1
            print(f"{esito}  registro: «{n}»")
            if esito != "ASSENTE":
                print(f"         fonte:    «{f}»")
                a, b = re.findall(r"\d+(?:[.,]\d+)?", n), re.findall(r"\d+(?:[.,]\d+)?", f)
                if a != b:
                    print(f"         CIFRE DIVERSE: {a} contro {b}")
    print(f"{chi}: " + ", ".join(f"{k.lower()} {v}" for k, v in conti.items())
          + (f", non controllati {len(corti)}" if corti else ""))
    return 1 if corti or sum(conti.values()) > conti["TROVATO"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
