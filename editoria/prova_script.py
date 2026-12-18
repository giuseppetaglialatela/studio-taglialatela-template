#!/usr/bin/env python3
"""Prova fissa degli script del motore editoriale (rotta, regola 3).

Uso: python3 prova_script.py          dalla cartella editoria/
Esce 0 se tutti i casi passano. I casi «in attesa» descrivono un rilievo aperto:
si stampano ma non fanno fallire la prova; quando il rilievo è applicato, il caso
deve passare e si toglie la marcatura.

Ogni caso viene da un difetto reale o da un testo reale, con la data. Un caso
nuovo entra solo così, come una regola nei moduli (MA 2.1). Se uno script
sbaglia, si aggiunge qui il caso che lo dimostra prima di correggerlo.
"""
import os
import subprocess
import sys
import tempfile
import zipfile

QUI = os.path.dirname(os.path.abspath(__file__))
TMP = tempfile.mkdtemp()


def scrivi(nome, testo):
    p = os.path.join(TMP, nome)
    with open(p, "w", encoding="utf-8") as f:
        f.write(testo)
    return p


def esegui(script, *arg):
    r = subprocess.run([sys.executable, os.path.join(QUI, script), *arg],
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def docx(nome, pezzi):
    """Un .docx minimo: pezzi = [(testo, apice)] in un solo paragrafo."""
    W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
    run = ""
    for t, apice in pezzi:
        rpr = '<w:rPr><w:vertAlign w:val="superscript"/></w:rPr>' if apice else ""
        run += f'<w:r>{rpr}<w:t xml:space="preserve">{t}</w:t></w:r>'
    p = os.path.join(TMP, nome)
    with zipfile.ZipFile(p, "w") as z:
        z.writestr("word/document.xml", f'<w:document {W}><w:body><w:p>{run}</w:p></w:body></w:document>')
    return p


CASI = []


def caso(origine, attesa=None):
    def reg(f):
        CASI.append((f.__name__, origine, attesa, f))
        return f
    return reg


# ---------------------------------------------------------------- conta.py

FRASE_IPP = "Un trial su 48 volontari sani ha rilevato dispepsia nel 44% dei soggetti"


@caso("PDRN, 17/12/2026: i marcatori multipli [F070, F071] restavano nel conteggio")
def conta_marcatori_multipli():
    p = scrivi("c1.md", FRASE_IPP + " [F070, F071].\n")
    _, out = esegui("conta.py", p)
    assert out.split()[0] == "13", out
    _, out = esegui("conta.py", "--battute", p)
    assert f"{len(FRASE_IPP) + 1:>7}  CORPO" in out, out


@caso("C4, 21-23/08/2026: tre contatori, tre totali; convenzione: titoli, separatori e marcatura esclusi")
def conta_convenzione():
    p = scrivi("c2.md", "# Titolo che non conta\n\n---\n\n"
               "Volontari `Helicobacter pylori`-negativi e **sani** [F071].\n")
    _, out = esegui("conta.py", p)
    assert out.split()[0] == "5", out
    _, out = esegui("conta.py", "--battute", p)
    assert f"{len('Volontari Helicobacter pylori-negativi e sani.'):>7}  CORPO" in out, out


@caso("A15, 18/12/2026: corpo a 10.880 battute su limite operativo 10.450 (tetto 11.000)")
def conta_limite_operativo():
    cap = ("La secrezione acida stimolata è risultata aumentata a quattordici giorni "
           "dall'interruzione del trattamento con omeprazolo [F071]. ")
    testo = ""
    while len(testo.replace(" [F071]", "")) < 10880:
        testo += cap
    _, out = esegui("conta.py", "--battute", "--tetto", "11000", scrivi("c3.md", testo.strip() + "\n"))
    assert "limite operativo 10450: SUPERATO" in out, out
    _, out = esegui("conta.py", "--battute", "--tetto", "12000", scrivi("c3b.md", testo.strip() + "\n"))
    assert "limite operativo 11400: rientra" in out, out


# ------------------------------------------------------ controlla_tipografia.py

@caso("IPP v5 approvata, 17/12/2026: «Note 1 e 48 [F068]» impaginato come «48.3», visto solo dallo script")
def tipo_t1_ipp():
    rc, out = esegui("controlla_tipografia.py", scrivi("t1.md",
                     "La Nota AIFA N01 ha abrogato e sostituito le precedenti Note 1 e 48 [F068].\n"))
    assert rc == 1 and "T1 richiamo attaccato a una cifra: 1" in out, out


@caso("Stesso difetto nella notazione dell'impaginato: richiamo in apice dopo la cifra")
def tipo_t1_apice():
    rc, out = esegui("controlla_tipografia.py", scrivi("t1b.md",
                     "La Nota AIFA N01 ha sostituito le precedenti Note 1 e 48³.\n"))
    assert rc == 1 and "T1 richiamo attaccato a una cifra: 1" in out, out


@caso("IPP v6: frasi con cifre e richiamo separati da parentesi o parole, nessun falso allarme")
def tipo_nessun_falso_t1():
    rc, out = esegui("controlla_tipografia.py", scrivi("t1c.md",
                     "La differenza era di 29 punti percentuali (IC 95% 15,2-47,4; p < 0,001) [F070]. "
                     "La Nota N01 prevede un trattamento di 4-8 settimane con rivalutazione clinica al termine [F067].\n"))
    assert rc == 0 and "T1 richiamo attaccato a una cifra: 0" in out, out
    assert "T3 cifre senza richiamo nella frase, da valutare: 0" in out, out


@caso("IPP v6: «cicli di 4-8 settimane» in una frase senza richiamo va nell'elenco T3")
def tipo_t3():
    rc, out = esegui("controlla_tipografia.py", scrivi("t3.md",
                     "L'ipotesi ha due limiti: il criterio della Nota si applica dopo cicli di 4-8 settimane.\n"))
    assert rc == 0 and "T3 cifre senza richiamo nella frase, da valutare: 1" in out and "4, 8" in out, out


@caso("B13, R47: autore nominato con un richiamo che punta alla fonte di un altro autore")
def tipo_t2_fonti():
    f = scrivi("fonti.csv", "id|livello|tipo|citazione\n"
               "F069|2|linea_guida|Targownik LE, Fisher DA, Saini SD. AGA clinical practice update\n"
               "F072|2|linea_guida|Farrell B, Pottie K, Thompson W. Deprescribing proton pump inhibitors\n")
    rc, out = esegui("controlla_tipografia.py", scrivi("t2.md",
                     "Secondo Farrell et al. il controllo va fatto a quattro settimane [F069].\n"), "--fonti", f)
    assert rc == 1 and "T2 autore senza nota propria: 1" in out, out
    rc, out = esegui("controlla_tipografia.py", scrivi("t2b.md",
                     "Secondo Farrell et al. il controllo va fatto a quattro settimane [F072].\n"), "--fonti", f)
    assert rc == 0 and "T2 autore senza nota propria: 0" in out, out


# ------------------------------------------------------------ estrai_frasi.py

@caso("IPP in .docx: l'apice dopo «48» non deve fondersi con la cifra né spezzare la frase")
def frasi_docx_apice():
    p = docx("e1.docx", [("Sono state sostituite le Note 1 e 48.", False), ("3", True),
                         (" La definizione non menziona la RAHS.", False)])
    _, out = esegui("estrai_frasi.py", p)
    assert "| Sono state sostituite le Note 1 e 48. |" in out and "483" not in out, out
    assert "2 frasi elencate" in out, out


@caso("Pacchetto di consegna: bibliografia e nota biografica non sono testo da verificare")
def frasi_servizio():
    _, out = esegui("estrai_frasi.py", scrivi("e2.md",
                    "Il primo elemento è la latenza [F070].\n\n## Bibliografia\n\n1. Targownik LE. AGA 2022.\n\n"
                    "## Nota biografica\n\nFarmacista a Napoli.\n"))
    assert "1 frasi elencate" in out and "Sezioni saltate: Bibliografia; Nota biografica" in out, out


@caso("A13, 18/12/2026: 6 frasi non coperte su 28 perché mancava la frase precedente")
def frasi_rimando():
    _, out = esegui("estrai_frasi.py", scrivi("e4.md",
                    "La Nota non menziona la RAHS [F067, F068]. "
                    "Ne deriva, a giudizio di chi scrive, un rischio di errata classificazione. "
                    "Un trial su 48 volontari sani ha rilevato dispepsia nel 44% dei soggetti [F070, F071]. "
                    "L'altro non ha osservato dispepsia di rimbalzo [F071].\n\n"
                    "Lo studio di riferimento è un trial randomizzato su 120 volontari sani [F070].\n"))
    assert "| [La Nota non menziona la RAHS [F067, F068].] Ne deriva" in out, out
    assert "dei soggetti [F070, F071].] L'altro non ha" in out, out
    assert "| Lo studio di riferimento" in out, out
    assert "con rimando 2" in out, out


def main():
    falliti, attesi = 0, 0
    for nome, origine, attesa, f in CASI:
        try:
            f()
            esito = "ok" if not attesa else f"ok, ma è marcato in attesa di {attesa}: togliere la marcatura"
        except AssertionError as e:
            if attesa:
                attesi += 1
                esito = f"in attesa di {attesa}"
            else:
                falliti += 1
                esito = "FALLITO\n      " + str(e).strip().replace("\n", "\n      ")[:600]
        print(f"{nome:<28} {esito}\n      ({origine})")
    print(f"\n{len(CASI)} casi: {len(CASI) - falliti - attesi} passati, {falliti} falliti, {attesi} in attesa")
    return 1 if falliti else 0


if __name__ == "__main__":
    sys.exit(main())
