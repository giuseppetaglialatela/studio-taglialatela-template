#!/usr/bin/env python3
"""carica.py - prepara le sole sezioni dei moduli che servono a una fase.

Le salva in parti da massimo 25.000 byte in /tmp/editoria_fase/ (fase_C_1.md, ...):
a schermo un testo intero viene troncato e le regole possono non essere lette.

Uso (dalla cartella editoria/):
    python3 carica.py A --formato 2      fase A, articolo per rivista
    python3 carica.py C --formato 5      fase C, dispensa
    python3 carica.py M                  manutenzione: tutto
    python3 carica.py C --formato 5 --stampa     tutto a schermo, senza parti
    python3 carica.py C --cartella DIR   parti in un'altra cartella (prove)
    python3 carica.py --sezione MB 10    una sezione sola, quando un testo caricato
                                         rimanda a una sezione non caricata

Fasi (MA sezione 4):
    A  PASSI 0-5: delimitazione, obiettivi, ricerca, scheletro, saggio di prosa
    B  PASSI 6-7: buchi e stesura
    C  PASSI 8-9: verifica, pacchetto, collaudo; revisione di un testo esistente
    F  solo fonti: ricerca bibliografica, aggiornamento del registro
    M  manutenzione del motore: tutti i moduli interi

Si ferma (codice 1) se un modulo ha una sezione '## ' non elencata in MAPPA o se
una voce di MAPPA non trova la sua sezione: una sezione nuova non deve restare
fuori da tutte le fasi senza che nessuno se ne accorga.
"""
import re
import sys
from pathlib import Path

MODULI = {
    "MA": "MA_nucleo.md",
    "MB": "MB_bibliografia.md",
    "MC": "MC_workflow.md",
    "MD": "MD_formati.md",
    "ME": "ME_collaudo.md",
}
TUTTE = "ABCFM"

# chiave = inizio del titolo dopo '## '; valore = fasi che la caricano.
# 'FMT' = sezione di formato: si carica solo il formato scelto con --formato.
MAPPA = {
    "MA": {
        "1.": TUTTE, "2.": "M", "3.": TUTTE, "4.": TUTTE, "5.": TUTTE,
        "6.": "ACM", "7.": TUTTE, "8.": TUTTE,
    },
    "MB": {
        "1.": "AFM", "2.": "ACFM", "3.": "ABCFM", "4.": "AFM", "5.": TUTTE,
        "6.": TUTTE, "7.": TUTTE, "8.": TUTTE, "9.": "BCM", "10.": "CM",
        "11.": "AFM", "12.": "CM",
    },
    "MC": {
        "SEQUENZA": TUTTE, "PERCORSO": "ABCM",
        "PASSO 0": "AM", "PASSO 1": "AM", "PASSO 2": "AFM", "PASSO 3": "AFM",
        "PASSO 4": "AFM", "PASSO 5": "AM", "PASSO 6": "BM", "PASSO 7": "BM",
        "PASSO 8": "CM", "PASSO 9": "CM", "GESTIONE": TUTTE,
    },
    "MD": {
        "PRINCIPIO": "ABCM", "MISURA": "ABCM",
        "FORMATO 1": "FMT", "FORMATO 2": "FMT", "FORMATO 3": "FMT",
        "FORMATO 4": "FMT", "FORMATO 5": "FMT", "FORMATO 6": "FMT",
        "SCHEDE": "M", "ELEMENTI": "BCM",
    },
    "ME": {
        "PRINCIPIO": "CM", "CONTROLLI BLOCCANTI": "CM",
        "CONTROLLI DI QUALIT": "CM", "PROCEDURA": "CM", "COSA": "CM",
    },
}
FASI_CON_FORMATO = "ABC"
CARTELLA = "/tmp/editoria_fase"
LIMITE = 25000  # byte per parte
# sottosezioni che servono anche a fasi in cui il passo intero non si carica: vanno fino al
# titolo seguente o alla riga ---
EXTRA = {"A": [("MC", "### 8.1"), ("MC", "### 7.2"), ("ME", "**B15 — ")],
         "B": [("ME", "**B15 — ")],
         "C": [("MC", "### 1.1"), ("MC", "### 7.2")]}


def sezioni(testo):
    """Divide in (titolo, testo): il preambolo ha titolo ''."""
    parti = re.split(r"(?m)^(?=## )", testo)
    out = []
    for p in parti:
        titolo = p.splitlines()[0][3:] if p.startswith("## ") else ""
        out.append((titolo, p))
    return out


def chiave(mod, titolo):
    trovate = [k for k in MAPPA[mod] if titolo.startswith(k)]
    # la chiave piu' lunga vince ('PASSO 1' non deve prendere 'PASSO 10')
    trovate.sort(key=len, reverse=True)
    if mod == "MA" or mod == "MB":
        trovate = [k for k in trovate if re.match(re.escape(k) + r"(\s|$)", titolo)]
    return trovate[0] if trovate else None


def controlla(cartella):
    errori = []
    testi = {}
    for mod, nome in MODULI.items():
        f = cartella / nome
        if not f.exists():
            errori.append(f"{nome}: file assente")
            continue
        testi[mod] = sezioni(f.read_text(encoding="utf-8"))
        usate = set()
        for titolo, _ in testi[mod]:
            if not titolo:
                continue
            k = chiave(mod, titolo)
            if k is None:
                errori.append(f"{mod}: sezione non assegnata a nessuna fase: '## {titolo}'")
            elif k in usate:
                errori.append(f"{mod}: due sezioni per la stessa chiave '{k}'")
            else:
                usate.add(k)
        for k in MAPPA[mod]:
            if k not in usate:
                errori.append(f"{mod}: la voce '{k}' di MAPPA non trova la sua sezione")
    return testi, errori


def blocchi(testo):
    """Capoversi con le righe vuote che li seguono; un blocco ``` resta intero."""
    out, corrente, codice, vuota = [], "", False, False
    for riga in testo.splitlines(keepends=True):
        if vuota and riga.strip() and not codice:
            out.append(corrente)
            corrente = ""
        if riga.lstrip().startswith("```"):
            codice = not codice
        corrente += riga
        vuota = not riga.strip()
    return out + [corrente] if corrente else out


def dividi(pezzi, limite=LIMITE):
    """[(etichetta, testo)] -> [([etichette], testo)] entro il limite di byte.

    Taglia fra una sezione e l'altra; solo una sezione oltre il limite si taglia fra
    capoversi. Una tabella non ha righe vuote, quindi non si spezza mai."""
    unita = []
    for nome, testo in pezzi:
        if len(testo.encode("utf-8")) <= limite:
            unita.append((nome, testo))
        else:
            unita += [(nome, b) for b in blocchi(testo)]
    parti = []
    for nome, testo in unita:
        n = len(testo.encode("utf-8"))
        if n > limite:
            raise ValueError(f"{nome}: un blocco di {n} byte supera il limite di {limite}")
        if not parti or len(parti[-1][1].encode("utf-8")) + n > limite:
            parti.append(([], ""))
        nomi, corpo = parti[-1]
        if nome not in nomi:
            nomi.append(nome)
        parti[-1] = (nomi, corpo + testo)
    return parti


def main(argv):
    cartella = Path(__file__).resolve().parent
    uscita = Path(argv[argv.index("--cartella") + 1] if "--cartella" in argv else CARTELLA)
    if argv and argv[0].upper() in TUTTE and "--stampa" not in argv:
        # prima di ogni controllo: se il caricamento si ferma, non restano parti vecchie
        for f in uscita.glob("fase_*.md"):
            f.unlink()
    testi, errori = controlla(cartella)
    if errori:
        print("CARICAMENTO FERMATO: la mappa delle fasi non corrisponde ai moduli.")
        for e in errori:
            print("  -", e)
        print("Si corregge MAPPA in carica.py nello stesso commit del modulo.")
        return 1

    if len(argv) >= 3 and argv[0] == "--sezione":
        mod, k = argv[1].upper(), " ".join(argv[2:]).upper()
        if k.isdigit():
            k += "."
        for titolo, testo in testi.get(mod, []):
            if titolo and chiave(mod, titolo) == k:
                print(testo)
                return 0
        print(f"Sezione '{k}' di {mod} non trovata.")
        return 1

    if not argv or argv[0].upper() not in TUTTE:
        print(__doc__)
        return 1
    fase = argv[0].upper()
    formato = None
    if "--formato" in argv:
        formato = argv[argv.index("--formato") + 1]
        if formato not in "123456" or len(formato) != 1:
            print("--formato vale da 1 a 6 (MD).")
            return 1
    elif fase in FASI_CON_FORMATO:
        print("AVVISO: formato non indicato, si caricano tutti i formati di MD.")

    stampato, omesse = [], []
    for mod in MODULI:
        for titolo, testo in testi[mod]:
            if not titolo:
                stampato.append((f"{mod} intestazione", testo))
                continue
            k = chiave(mod, titolo)
            fasi = MAPPA[mod][k]
            if fasi == "FMT":
                dentro = fase == "M" or (fase in FASI_CON_FORMATO and
                                         (formato is None or k == f"FORMATO {formato}"))
            else:
                dentro = fase in fasi
            if dentro:
                stampato.append((f"{mod} {k}", testo))
            else:
                omesse.append(f"{mod} {k}")
    for mod, inizio in EXTRA.get(fase, []):
        intero = "".join(t for _, t in testi[mod])
        m = re.search(r"(?ms)^" + re.escape(inizio) + r".*?(?=^#{2,3} |^---$|\Z)", intero)
        if m is None:
            print(f"CARICAMENTO FERMATO: {mod} non ha la sottosezione '{inizio}'.")
            return 1
        stampato.append((f"{mod} {inizio.strip('#* —')}", m.group(0)))
    corpo = "".join(testo for _, testo in stampato)
    riepilogo = (f"Fase {fase}" + (f", formato {formato}" if formato else "")
                 + f": {len(corpo.encode('utf-8'))} byte caricati")
    if "--stampa" in argv:
        print(corpo)
        print("=" * 70)
        print(riepilogo + ".")
    else:
        try:
            parti = dividi(stampato)
        except ValueError as e:
            print(f"CARICAMENTO FERMATO: {e}.")
            return 1
        uscita.mkdir(parents=True, exist_ok=True)
        file = [uscita / f"fase_{fase}_{i}.md" for i in range(1, len(parti) + 1)]
        for f, (_, testo) in zip(file, parti):
            f.write_bytes(testo.encode("utf-8"))
        print(f"{riepilogo} in {len(parti)} parti.")
        for f, (nomi, testo) in zip(file, parti):
            print(f"{f}  {len(testo.encode('utf-8'))} byte: " + ", ".join(nomi))
    if omesse:
        print("Sezioni non caricate: " + ", ".join(omesse) + ".")
        print("Se un testo caricato rimanda a una di queste: "
              "python3 carica.py --sezione <modulo> <chiave>, es. --sezione MB 10.")
    if fase == "M":
        print("In manutenzione si leggono anche, in radice: rilievi_aperti.md, storia_regole.md, guida_github.md.")
    if "--stampa" not in argv:
        print(f"Leggi TUTTE le parti prima di cominciare e dichiara quante ne hai lette ({len(parti)}).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
