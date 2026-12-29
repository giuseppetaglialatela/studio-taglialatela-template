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


@caso("28/12/2026: su un testo senza richiami T1 e T2 stampavano 0, come se fosse pulito")
def tipo_senza_richiami():
    NA = "non applicabile: nessun richiamo nel testo"
    rc, out = esegui("controlla_tipografia.py", scrivi("n1.md",
                     "La dose vale 3 g al giorno. L'indice si esprime in kg/m².\n"))
    assert rc == 0 and out.count(NA) == 2, out
    assert "T3 cifre senza richiamo nella frase, da valutare: 1" in out, out
    # un autore citato senza nota resta segnalato e blocca, come prima
    rc, out = esegui("controlla_tipografia.py", scrivi("n2.md", "Secondo Rossi et al. il rischio aumenta.\n"))
    assert rc == 1 and out.count(NA) == 1 and "T2 autore senza nota propria: 1" in out, out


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


@caso("Articolo tirzepatide-semaglutide, 27/12/2026: 7.006 battute su un minimo di 8.000, e Q5 diceva «rientra»")
def conta_minimo():
    p = scrivi("c9.md", FRASE_IPP + " [F070].\n")
    _, out = esegui("conta.py", "--battute", "--minimo", "8000", "--tetto", "11000", p)
    assert "NON RAGGIUNTO" in out, out


@caso("Stessa bozza, 27/12/2026: «vengono spesso confuse», senza fonte né esperienza dell'autore")
def tipografia_frequenza():
    p = scrivi("t9.md", "Le due regole vengono spesso confuse dai pazienti.\n\nLa nausea compare spesso [F001].\n")
    _, out = esegui("controlla_tipografia.py", p)
    assert "senza richiamo, da valutare: 1\n    «spesso»" in out, out


@caso("Collaudo dell'articolo di prova, 27/12/2026: la sezione «Fonti» contata come testo e messa fra le frasi")
def fonti_escluse():
    p = scrivi("k1.md", "Una frase sola [F001].\n\n## Fonti\n\n- F001: EMA, scheda del prodotto\n")
    _, out = esegui("conta.py", p)
    assert out.split()[0] == "3", out
    _, out = esegui("estrai_frasi.py", p)
    assert "1 frasi elencate" in out, out


@caso("Stesso collaudo: «dolore intenso» giudicato errore perché la sede era due frasi prima")
def frasi_contesto():
    _, out = esegui("estrai_frasi.py", scrivi("k2.md", "Il primo è il dolore addominale. Se si sospetta una "
                    "pancreatite il farmaco si interrompe [F001]. Un paziente con un dolore intenso va dal medico.\n"))
    assert "| Il primo è il dolore addominale. Se si sospetta una pancreatite il farmaco si interrompe [F001]. | Un paziente" in out, out


@caso("Stesso collaudo: «non» di «non arteritica» nel titoletto preso per una negazione")
def passi_non_tecnico():
    base = "Neuropatia ottica ischemica anteriore non arteritica (NAION)\n"
    passo = "I dati di studi epidemiologici suggeriscono un aumento del rischio"
    reg = scrivi("k3.csv", "id|stato|esito_sintetico|riscontro_verbatim\nF002|verificata|x|" + passo + "\n")
    altro = " Testo di riempimento della scheda." * 10
    cod, out = esegui("controlla_passi.py", reg, "--id", "F002", scrivi("k3.txt", base + passo + "." + altro))
    assert cod == 0 and "tagliato 0" in out, out
    cod, out = esegui("controlla_passi.py", reg, "--id", "F002", scrivi("k4.txt", "Non è vero che " + passo + "." + altro))
    assert cod == 1 and "tagliato 1" in out, out


@caso("Stesso collaudo: --termini spezzava «2,5 mg» in «2» e «5 mg»")
def cifre_termini_decimali():
    p = scrivi("k5.md", "La dose iniziale di tirzepatide è di 2,5 mg alla settimana [F001].\n")
    _, out = esegui("controlla_cifre.py", p, "--termini", "2,5 mg,tirzepatide")
    assert "2,5 mg: 1 frasi" in out and "tirzepatide: 1 frasi" in out, out


@caso("Prova sotto sforzo, 27/12/2026: «quasi tutti», «è un errore comune» sfuggivano; con la fonte non si segnalano")
def tipografia_frequenza_estesa():
    for f in ("Quasi tutti saltano una dose.", "Nella maggioranza dei casi basta bere.", "È un errore comune."):
        _, out = esegui("controlla_tipografia.py", scrivi("f1.md", f + "\n"))
        assert "senza richiamo, da valutare: 1" in out, f + out
    _, out = esegui("controlla_tipografia.py", scrivi("f2.md", "La nausea è un effetto molto comune. Quasi tutti la riferiscono [F001].\n"))
    assert "T4 affermazioni di frequenza senza richiamo, da valutare: 0" in out, out


@caso("Levotiroxina v1, 27/12/2026: bocciata per il registro, e nessuno strumento lo segnalava")
def tipografia_parlato():
    _, out = esegui("controlla_tipografia.py", scrivi("p1.md", "Al paziente darei una regola sola. Con risultati "
                    "così diversi non ci farei affidamento. Li consegniamo noi.\n"))
    assert "(MC 7.2): 3" in out, out
    _, out = esegui("controlla_tipografia.py", scrivi("p2.md", "Un unico intervallo risulta più semplice da spiegare. "
                    "A giudizio di chi scrive è prudente consigliarne almeno 4. I pazienti interi e i periodi sono diversi.\n"))
    assert "(MC 7.2): 0" in out, out


@caso("Stessa prova: file Word o vuoto fermava gli strumenti con un errore illeggibile")
def file_non_adatti():
    p = docx("w1.docx", [("Una frase.", False)])
    for s in (["conta.py", p], ["controlla_tipografia.py", p], ["controlla_cifre.py", p]):
        cod, out = esegui(*s)
        assert cod != 0 and "non Word o PDF" in out, str(s) + out
    cod, out = esegui("conta.py", "--battute", scrivi("w2.md", "# Solo titolo\n"))
    assert "Nessun testo di corpo" in out, out


@caso("Stesso collaudo: la fase C richiamava MC 1.1 e 7.2 senza caricarle")
def carica_sottosezioni():
    _, out = esegui("carica.py", "C", "--formato", "2", "--stampa")
    assert "### 1.1 " in out and "### 7.2 " in out, out[-400:]


@caso("29/12/2026, articolo su un integratore: le fasi A e B chiedevano B15 (e A il registro) senza caricarli")
def carica_b15():
    for fase, attesi in (("A", ("**B15 — ", "### 7.2 ")), ("B", ("**B15 — ", "### 7.2 ")), ("C", ("**B15 — ", "### 7.2 "))):
        _, out = esegui("carica.py", fase, "--formato", "2", "--stampa")
        for x in attesi:
            assert out.count("\n" + x) == 1, f"fase {fase}: {x!r} compare {out.count(chr(10) + x)} volte"
        assert "**È grave**" in out and "Punto cieco del revisore" in out, f"fase {fase}: B15 tagliato"


@caso("28/12/2026: carica.py C stampava 98.440 byte e lo schermo li troncava: uscita a parti")
def carica_parti():
    cart = os.path.join(TMP, "parti")
    os.makedirs(cart)
    vecchia = os.path.join(cart, "fase_X_9.md")
    open(vecchia, "w").close()
    for fase in "ABCFM":
        cod, intero = esegui("carica.py", fase, "--formato", "1", "--stampa")
        assert cod == 0, intero[-300:]
        corpo = intero[:intero.rindex("\n" + "=" * 70)]
        cod, out = esegui("carica.py", fase, "--formato", "1", "--cartella", cart)
        assert cod == 0 and "Leggi TUTTE le parti prima di cominciare e dichiara quante ne hai lette" in out, out
        assert len(out.encode()) < 5000, f"fase {fase}: uscita a schermo di {len(out.encode())} byte"
        assert not os.path.exists(vecchia), "parti di un caricamento precedente non tolte"
        nomi = sorted(os.listdir(cart), key=lambda n: int(n[:-3].rsplit("_", 1)[1]))
        assert all(n.startswith(f"fase_{fase}_") and n in out for n in nomi), nomi
        parti = [open(os.path.join(cart, n), "rb").read() for n in nomi]
        assert b"".join(parti) == corpo.encode(), f"fase {fase}: le parti non ricompongono il testo"
        assert max(map(len, parti)) <= 25000, f"fase {fase}: parte oltre 25.000 byte"


@caso("28/12/2026: il taglio di una sezione troppo lunga non cade dentro una tabella o un blocco di codice")
def carica_taglio():
    sys.path.insert(0, QUI)
    sys.dont_write_bytecode = True
    from carica import dividi
    tab = "| a | b |\n|---|---|\n" + "| x | y |\n" * 40
    cod = "```\nuno\n\ndue\n```\n"
    testo = "## S\n\n" + ("Capoverso di prova.\n\n" * 10 + tab + "\n" + cod + "\n") * 3
    parti = dividi([("S", testo)], 700)
    assert len(parti) > 1 and "".join(x for _, x in parti) == testo
    assert all(len(x.encode()) <= 700 and x.count("```") % 2 == 0 for _, x in parti)
    assert sum(tab in x for _, x in parti) == 3, "tabella spezzata"
    try:
        dividi([("S", tab)], 100)
    except ValueError:
        return
    raise AssertionError("una tabella più lunga del limite va segnalata, non spezzata")


@caso("28/12/2026: conta.py senza --strumentale stampava «sostanza 100%», che sembra una misura")
def conta_non_misurata():
    p = scrivi("b10.md", "# Uno\nPrimo capoverso di prova.\n\n# Due\nSecondo capoverso di prova.\n")
    _, out = esegui("conta.py", "--battute", p)
    assert "B10  ripartizione non misurata: indicare le sezioni con --strumentale" in out and "100%" not in out, out
    _, out = esegui("conta.py", "--battute", "--strumentale", "Due", p)
    assert "B10  sostanza 48% / strumentale 52%" in out, out
    cod, out = esegui("conta.py", "--battute", "--strumentale", "nessuna", p)
    assert cod == 0 and "B10  sostanza 100% / strumentale 0%" in out, out


@caso("Dossier 3, 27/12/2026: 18 parole identiche alla scheda di Mounjaro sull'aspirazione in anestesia")
def ricalco():
    brano = ("casi di aspirazione polmonare in pazienti trattati con agonisti del recettore GLP-1 sottoposti ad "
             "anestesia generale")
    a = scrivi("r1.md", f"L'RCP segnala {brano}, da riferire all'anestesista.\n")
    b = scrivi("r2.txt", f"Sono stati segnalati {brano} o sedazione profonda.\n")
    c = scrivi("r3.txt", "La nausea è più frequente durante l'aumento della dose e poi diminuisce nel tempo.\n")
    cod, out = esegui("controlla_ricalco.py", a, b)
    assert cod == 1 and "1 brani" in out, out
    cod, out = esegui("controlla_ricalco.py", a, c)
    assert cod == 0, out


# --------------------------------------------------------- controlla_passi.py

FONTE_RCP = ("La concentrazione massima di tirzepatide viene raggiunta da 8 a 72 ore dopo la somministrazione "
             "della dose.\nI pazienti che ricevono tirzepatide in associazione con insulina possono avere un "
             "rischio aumentato di ipoglicemia.\nNon è richiesto alcun aggiustamento della dose per i pazienti con "
             "compromissione renale.\nLa biodisponibilità assoluta di tirze-\npatide è dell’80 %.\n")


def passi_esito(*passi):
    r = scrivi("reg.csv", "id|stato|esito_sintetico|riscontro_verbatim\nF012|verificata|x|" + " ~~ ".join(passi) + "\n")
    return esegui("controlla_passi.py", r, "--id", "F012", scrivi("fonte.txt", FONTE_RCP))


@caso("Rilievo dell'autore, 27/12/2026: anche le trascrizioni possono essere errate (cifra, attenuazione, assenza)")
def passi_errati():
    cod, out = passi_esito("viene raggiunta da 8 a 27 ore dopo la somministrazione [5.2]",
                           "in associazione con insulina hanno un rischio aumentato di ipoglicemia [4.4]",
                           "la nausea scompare in tutti i pazienti entro un mese [4.8]")
    assert cod == 1 and "diverso 2, assente 1" in out and "CIFRE DIVERSE" in out, out


@caso("Stesso rilievo: passo tagliato dopo «non», che ne rovescia il senso")
def passi_negazione():
    cod, out = passi_esito("richiesto alcun aggiustamento della dose per i pazienti [4.2]")
    assert cod == 1 and "tagliato 1" in out, out


@caso("Accenti resi con apostrofo e parole spezzate a fine riga (T023, 18/10/2026) non sono errori")
def passi_grafia():
    cod, out = passi_esito("La biodisponibilita' assoluta di tirzepatide e' dell'80% [5.2 ~~ letto: pdf]")
    assert cod == 0 and "trovato 1" in out, out


# --------------------------------------------------------- controlla_cifre.py

@caso("Dossier sospensione, 27/12/2026: stesso esito al 13,5% in una sezione e al 16,6% in un'altra")
def cifre_stesso_esito():
    p = scrivi("f1.md",
               "Alla settimana 88, il 93,4% di chi aveva proseguito tirzepatide conservava almeno l'80% del peso "
               "perso, contro il 13,5% di chi era passato al placebo [2].\n\n"
               "In media il peso raggiunto non si mantiene senza il farmaco. Chi è passato al placebo ha ripreso in "
               "un anno il 14,0% del peso, e solo il 16,6% ha conservato almeno l'80% del peso perso [1].\n\n"
               "La dose iniziale è di 2,5 mg per quattro settimane [2].\n")
    cod, out = esegui("controlla_cifre.py", p)
    assert cod == 1 and "13,5 %" in out and "16,6 %" in out, out


@caso("Monografia e dossier 3, 27/12/2026: macrogol 7 giorni in un testo, due settimane nell'altro")
def cifre_termini():
    a = scrivi("f2.md", "Poi macrogol o lattulosio per cicli brevi (non oltre 7 giorni senza prescrizione).\n")
    b = scrivi("f3.md", "Per il macrogol la scheda prevede cicli che di norma non superano le due settimane [13].\n")
    _, out = esegui("controlla_cifre.py", a, b, "--termini", "macrogol")
    assert "7 giorni" in out and "due settimane" in out and "2 frasi con cifre" in out, out


@caso("Dossier e monografia, 27/12/2026: «due-tre litri» e «2-3 litri» non sono una differenza")
def cifre_intervalli():
    a = scrivi("f4.md", "L'obiettivo per i liquidi è di oltre due-tre litri al giorno, salvo indicazione del medico.\n")
    b = scrivi("f5.md", "L'obiettivo per i liquidi è di oltre 2-3 litri al giorno, salvo indicazione del medico.\n")
    cod, out = esegui("controlla_cifre.py", a, b)
    assert cod == 0, out



# ------------------------------------- prova del 28/12/2026 (frasi inventate)

def _passo(nome, passo, fonte):
    reg = scrivi(nome + ".csv", "id|stato|esito_sintetico|riscontro_verbatim\nF001|verificata||" + passo + "\n")
    return esegui("controlla_passi.py", reg, "--id", "F001", scrivi(nome + ".txt", fonte + " Testo di riempimento." * 15))


@caso("Prova del 28/12/2026: un passo finiva prima dell'eccezione introdotta da «unless»")
def passo_eccezione_tagliata():
    for i, (p, f) in enumerate([
            ("Treatment A should be continued", "Treatment A should be continued unless symptoms worsen."),
            ("Treatment A should be continued unless", "Treatment A should be continued unless symptoms worsen."),
            ("Il prodotto A si prende la sera", "Il prodotto A si prende la sera, salvo diversa indicazione."),
            ("Il prodotto A è adatto agli adulti", "Il prodotto A è adatto agli adulti ad eccezione dei casi elencati.")]):
        cod, out = _passo(f"ecc{i}", p, f)
        assert cod == 1 and "tagliato 1" in out, out


@caso("Prova del 28/12/2026: un'eccezione riportata intera, o in un'altra frase, non è un taglio")
def passo_eccezione_intera():
    for i, (p, f) in enumerate([
            ("Treatment A should be continued unless symptoms worsen", "Treatment A should be continued unless symptoms worsen."),
            ("Il prodotto A si prende la sera", "Il prodotto A si prende la sera. Il prodotto B no, salvo eccezioni.")]):
        cod, out = _passo(f"int{i}", p, f)
        assert cod == 0, out


@caso("Prova del 28/12/2026: frasi cambiate nella riscrittura dello stile e non riscontrate")
def frasi_cambiate():
    v = scrivi("vecchio.md", "# Uno\n\nLa sostanza A può ridurre B [F001]. La sostanza C resta uguale [F002]. Il dato D è noto [F001].\n")
    n = scrivi("nuovo.md", "# Uno\n\nLa sostanza A riduce B [F001]. La sostanza C resta uguale [F002]. Il dato D è noto [F003].\n")
    cod, out = esegui("estrai_frasi.py", "--prima", v, n)
    assert cod == 0 and "2 frasi nuove o cambiate" in out, out
    assert "A riduce B" in out and "[F003]" in out and "| C resta uguale" not in out, out


TESTA_B15 = ("| Consiglio | Chi non può | Dose e durata massima | Che cosa può andare storto | Quando inviare al medico | "
             "Autorizzato in Italia | Fonte |\n|---|---|---|---|---|---|---|\n")
BUONA_B15 = ["Prendere A", "sotto i 12 anni, in gravidanza, malattia X", "2 al giorno per 5 giorni", "somma con un altro prodotto con A",
             "febbre oltre 3 giorni: entro 24 ore", "sì, senza ricetta", "F001, RCP 4.2, 4.3, 4.4"]


def _b15(nome, **cambi):
    c = list(BUONA_B15)
    for k, v in cambi.items():
        c[int(k[1:])] = v
    return esegui("controlla_b15.py", scrivi(nome, TESTA_B15 + "| " + " | ".join(c) + " |\n"))


@caso("Prova del 28/12/2026: la casella «se non tollerata o controindicata» nascondeva un'omissione grave")
def b15_generica():
    for i, t in enumerate(["se controindicato", "vedi scheda", "se non tollerata o controindicata", "controindicazioni",
                           "vedi RCP 4.3", "controindicazioni note", "sì", "nessuno", "", "…", "non pertinente"]):
        cod, out = _b15(f"g{i}.md", c1=t)
        assert cod == 1, f"{t!r}: {out}"
    cod, out = _b15("g_f.md", c6="F001")
    assert cod == 1 and "4.3" in out, out
    cod, out = esegui("controlla_b15.py", scrivi("g_v.md", "Nessuna tabella.\n"))
    assert cod == 1, out


@caso("Prova del 28/12/2026: una casella specifica che rimanda anche alla scheda è valida")
def b15_specifica():
    for i, c in enumerate([{}, {"c1": "malattia X, sotto i 12 anni; vedi scheda 4.3 per l'elenco"},
                           {"c2": "non pertinente: il testo non dà una posologia"},
                           {"c5": "non pertinente: è un alimento", "c6": "F002, p. 4"},
                           {"c1": "non controllata: manca la scheda"}]):
        cod, out = _b15(f"s{i}.md", **c)
        assert cod == 0, out
    assert "1 non controllate" in out, out


@caso("29/12/2026, articolo su un integratore: «NC» dentro la casella non contato, 1 su 3")
def b15_nc_interno():
    cod, out = _b15("nc1.md", c1="NC: manca una fonte", c2="2 g al giorno; NC sui limiti del Ministero",
                    c3="Nessuna dose sicura. Non controllati i limiti del Ministero")
    assert cod == 0 and "3 non controllate" in out, out
    cod, out = _b15("nc2.md", c1="ipertensione non controllata, asma non controllato, gravidanza")
    assert cod == 0 and "0 non controllate" in out, out


@caso("Prova del 28/12/2026: la fase A non carica le colonne di B15, le stampa lo strumento")
def b15_modello():
    cod, out = esegui("controlla_b15.py", "--modello")
    assert cod == 0 and "| Consiglio | Chi non può |" in out, out


# ------------------------------------- audit esterno, 28/12/2026 (frasi inventate)

def _registro(nome, *righe):
    return scrivi(nome, "id|stato|esito_sintetico|riscontro_verbatim\n" + "\n".join(righe) + "\n")


FONTE_A = "La sostanza A si prende la sera dopo il pasto." + " Testo di riempimento." * 15


@caso("Audit 28/12/2026: una barra di troppo sposta i campi e lo strumento usciva come superato")
def passi_barra():
    f = scrivi("fa.txt", FONTE_A)
    buona = "F002|verificata|nota|La sostanza A si prende la sera"
    for i, r in enumerate(["F001|verificata|nota | con barra|passo che nella fonte non esiste",
                           "F001|verificata|nota|La sostanza A si prende la sera ~~ altro | passo che non esiste",
                           "F001|verificata|La sostanza A si prende la sera"]):
        p = _registro(f"barra{i}.csv", buona, r)
        for arg in (["--id", "F001", f], ["--id", "F002", f], []):
            cod, out = esegui("controlla_passi.py", p, *arg)
            assert cod == 2 and "riga 3 (F001)" in out, out
    cod, out = esegui("controlla_passi.py", _registro("barra_ok.csv", buona, ""), "--id", "F002", f)
    assert cod == 0 and "trovato 1" in out, out


@caso("Audit 28/12/2026: zero passi confrontati non è un controllo superato")
def passi_zero():
    cod, out = esegui("controlla_passi.py", _registro("zero.csv", "F001|verificata|nota|"), "--id", "F001", scrivi("fa.txt", FONTE_A))
    assert cod == 2 and "NON eseguito" in out, out


@caso("Audit 28/12/2026: i pezzi sotto 15 caratteri erano scartati senza avviso")
def passi_corti():
    cod, out = esegui("controlla_passi.py", _registro("corti.csv", "F001|verificata|nota|La sostanza A si prende la sera ~~ massimo 9 [p. 2]"),
                      "--id", "F001", scrivi("fa.txt", FONTE_A))
    assert cod == 1 and "«massimo 9»" in out and "trovato 1" in out and "non controllati 1" in out, out


@caso("Audit 28/12/2026: la stessa barra di troppo nel registro letto da controlla_tipografia.py")
def tipo_barra():
    t = scrivi("tb.md", "# Uno\n\nSecondo Rossi et al. il valore cala [F001].\n")
    testa = "id|livello|tipo|citazione|stato\n"
    cod, out = esegui("controlla_tipografia.py", t, "--fonti", scrivi("tb1.csv", testa + "F001|3|review|Rossi M. Titolo.|verificata\n"))
    assert cod == 0, out
    cod, out = esegui("controlla_tipografia.py", t, "--fonti", scrivi("tb2.csv", testa + "F001|3|re|view|Rossi M. Titolo.|verificata\n"))
    assert cod == 2 and "riga 2 (F001)" in out, out


@caso("Audit 28/12/2026: cifre e ricalco leggevano la bibliografia sotto «Fonti»")
def fonti_non_lette():
    voce = "Rossi M, Bianchi L, Verdi G. Effect of the substance on body weight in obese adults: a randomized trial over 9 kg."
    for i, titolo in enumerate(["## Fonti", "## Riferimenti bibliografici", "## 7. Fonti", "## Bibliografia"]):
        corpo = "# T\n\nLa sostanza A riduce il peso di 5 kg negli adulti obesi trattati.\n\n" + titolo + "\n\n"
        c = scrivi(f"fc{i}.md", corpo + "Prima voce. La sostanza A riduce il peso di 9 kg negli adulti obesi trattati.\n")
        cod, out = esegui("controlla_cifre.py", c)
        assert cod == 0 and "Coppie da valutare: 0" in out, titolo + out
        a = scrivi(f"ra{i}.md", "# T\n\nPrimo testo.\n\n" + titolo + "\n\n" + voce + "\n")
        b = scrivi(f"rb{i}.md", "# T\n\nAltro articolo.\n\n" + titolo + "\n\n" + voce + "\n")
        cod, out = esegui("controlla_ricalco.py", a, b)
        assert cod == 0, titolo + out


@caso("Audit 28/12/2026: dopo «Fonti» il testo riprende e si controlla ancora; «Fonti di calcio» è corpo")
def fonti_poi_testo():
    for i, mezzo in enumerate(["## Fonti\n\n### Studi\n\nVoce.\n\n## Seconda parte", "## Fonti di calcio"]):
        p = scrivi(f"fp{i}.md", "# T\n\nLa sostanza A riduce il peso di 5 kg negli adulti obesi trattati.\n\n" + mezzo +
                   "\n\nPrima frase. La sostanza A riduce il peso di 9 kg negli adulti obesi trattati.\n")
        cod, out = esegui("controlla_cifre.py", p)
        assert cod == 1 and "Coppie da valutare: 1" in out, out
        cod, out = esegui("controlla_ricalco.py", p, scrivi(f"fq{i}.txt", "La sostanza A riduce il peso di 9 kg negli adulti obesi trattati."))
        assert cod == 1, out


# ------------------------- prova su un articolo reale, 28/12/2026 (frasi inventate)

@caso("Prova 28/12/2026: l'ultima frase di una sezione si fondeva con la prima della successiva")
def cifre_titolo():
    p = scrivi("ct.md", "# T\n\nLa dose abituale della sostanza A negli adulti è di 10 mg\n\n## Seconda parte\n\n"
               "La dose abituale della sostanza A negli adulti è di 20 mg.\n")
    cod, out = esegui("controlla_cifre.py", p)
    assert cod == 1 and "Frasi con cifre: 2. Coppie da valutare: 1" in out, out


@caso("Prova 28/12/2026: --termini trovava una sigla dentro un'altra parola")
def cifre_termini_parola():
    p = scrivi("cp.md", "La pentagastrina è stata usata in 9 pazienti per 5 giorni.\n\nL'AGA indica 8 settimane di terapia per tutti.\n\n"
               "Con l'esomeprazolo la durata era di 4 settimane.\n\nCon 12,5 mg al giorno il valore cala molto.\n\nIl macrogol 3350 si prende per 7 giorni.\n")
    _, out = esegui("controlla_cifre.py", p, "--termini", "aga,omeprazolo,2,5 mg,macrogol")
    for atteso in ("aga: 1 frasi", "omeprazolo: 0 frasi", "2,5 mg: 0 frasi", "macrogol: 1 frasi"):
        assert atteso in out, atteso + out


@caso("Prova 28/12/2026: le sigle H2 e B12 erano contate come cifre")
def estrai_sigle():
    p = scrivi("si.md", "Gli antagonisti dei recettori H2 agiscono in modo diverso. La vitamina B12 si controlla.\n\n"
               "La dose di 5 mg si prende con la vitamina B12.\n")
    _, out = esegui("estrai_frasi.py", p)
    assert "cifra 1" in out and "da valutare 2" in out, out


@caso("Prova 28/12/2026: un segno reso male dal PDF dava DIVERSO; ora è SIMBOLO e si guarda la pagina")
def passi_simbolo():
    riemp = " Testo di riempimento." * 15
    r = _registro("simb.csv", "F001|verificata|nota|pazienti con indice \u2265 30 e almeno una complicanza")
    cod, out = esegui("controlla_passi.py", r, "--id", "F001", scrivi("s1.txt", "Pazienti con indice $ 30 e almeno una complicanza." + riemp))
    assert cod == 1 and "simbolo 1" in out and "diverso 0" in out, out
    cod, out = esegui("controlla_passi.py", r, "--id", "F001", scrivi("s2.txt", "Pazienti con indice \u2265 35 e almeno una complicanza." + riemp))
    assert cod == 1 and "simbolo 0" in out and "CIFRE DIVERSE" in out, out
    v = _registro("simv.csv", "F001|verificata|nota|la variazione media del peso era di 1.5 punti")
    cod, out = esegui("controlla_passi.py", v, "--id", "F001", scrivi("s3.txt", "La variazione media del peso era di 15 punti." + riemp))
    assert cod == 1 and "simbolo 0" in out, out


@caso("Prova 28/12/2026: una barra a fine riga dava DIVERSO")
def passi_barra_riga():
    r = _registro("br.csv", "F001|verificata|nota|la dose massima è di 40 mg/die per otto settimane")
    cod, out = esegui("controlla_passi.py", r, "--id", "F001", scrivi("b1.txt", "La dose massima è di 40 mg/\ndie per otto settimane." + " Testo di riempimento." * 15))
    assert cod == 0 and "trovato 1" in out, out


_B15 = ("| Consiglio | Chi non può | Dose e durata massima | Che cosa può andare storto | Quando inviare | Autorizzato | Fonte |\n"
        "|---|---|---|---|---|---|---|\n")


@caso("Prova 28/12/2026: sei omissioni scritte in una casella e mai riportate nell'elenco")
def b15_collaudo():
    riga = "| Prendere A | Gravidanza: {} | 4 settimane: nel testo | Capogiri: omesso | Febbre, subito: nel testo | Non pertinente: non è un farmaco | linea guida p. 3 |\n"
    cod, out = esegui("controlla_b15.py", scrivi("bc1.md", _B15 + riga.format("omesso")), "--collaudo")
    assert cod == 0 and "2 caselle con omissioni" in out, out
    cod, out = esegui("controlla_b15.py", scrivi("bc2.md", _B15 + riga.format("da valutare")), "--collaudo")
    assert cod == 1 and "«nel testo» o «omesso»" in out, out
    cod, out = esegui("controlla_b15.py", scrivi("bc2.md", _B15 + riga.format("da valutare")))
    assert cod == 0, out


@caso("Prova 28/12/2026: sulla tabella del revisore separato dava 20 allarmi inutili")
def b15_revisore():
    r = ("| Prendere A | NP: vale per tutti | NP: nessuna posologia | Capogiri (O2) | Subito (O3) | NP: non è un farmaco | linea guida p. 3 |\n"
         "| Ridurre A | Come 1 | NC | Capogiri (O2) | Subito | NP: non è un farmaco | linea guida p. 4 |\n")
    cod, out = esegui("controlla_b15.py", scrivi("br1.md", _B15 + r))
    assert cod == 0 and "1 non controllate" in out, out
    cod, out = esegui("controlla_b15.py", scrivi("br2.md", _B15 + r.replace("NP: vale per tutti", "NP")))
    assert cod == 1 and "senza motivo" in out, out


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
