# RILIEVI APERTI
Coda delle modifiche ai moduli in attesa di una sessione dedicata.
Studio Taglialatela · settore editoria · Ultima modifica: 28/12/2026 (audit esterno: A35 precisato, aggiunti B8-B13). 28/12/2026 (aggiunti A35-A37 dalla prova del 28/12; A26 precisato; A27-A34 della proposta applicati o scartati, mai entrati qui). 28/12/2026 (A18-A25 applicati e tolti; aggiunti A26 e B4-B7). 27/12/2026 (aggiunti A17, A18, A19). 18/12/2026 (A10, A12-A16 e C4 applicati e tolti; C1 corretto; A1, A2, A3, A7, A8, A9 applicati, A4 scartato; C2-C6 spostati nel progetto del committente) · Governato da MA

**Perché esiste.** MA §2.1 (R39) vieta di toccare i moduli durante una sessione di
stesura: i rilievi si accumulano e si applicano in una sessione dedicata. Fino a
oggi si accumulavano nei pacchetti di passaggio, che sono **effimeri**. Un
rilievo che sopravvive solo lì è un rilievo che si perde. È lo stesso motivo per
cui esiste `note_uso_fonti.md`.

**Due vincoli, e sono la condizione perché questo file non diventi apparato.**

1. **Non si legge durante una stesura.** Si apre solo nella sessione di
   manutenzione dei moduli, e in nessun altro momento. Non entra nel router dei
   compiti di scrittura.
2. **Si svuota.** Un rilievo applicato si **cancella** da qui, non si marca come
   fatto. Un file che solo cresce è un modulo in incognito.

**Regola di ammissione.** Per MA §2.1 un rilievo entra solo con **il fatto
osservato che lo produce**, con la data. Un rilievo senza fatto non si scrive
qui: si scarta.

---

## A. MODIFICHE AI MODULI — da applicare in sessione dedicata

### A5 · MA — l'editor «Create new file» committa file vuoti senza avvisare
**Modifica.** Aggiungere alle regole GitHub di MA: dopo aver creato un file
dall'editor, verificarne il contenuto sull'albero o sulla pagina blob, non solo
la presenza. La presenza del commit non dimostra la presenza del contenuto.

**Fatto (21/08/2026).** Il commit `Create rilievi_aperti.md for module
modification tracking` è stato registrato regolarmente alle 07:07, il file
compare nell'albero, ma il file è **vuoto**: il contenuto non era stato incollato
prima del commit e l'editor non ha segnalato nulla. L'endpoint raw rispondeva
404, che a prima lettura sembrava ritardo di CDN.

**Dove.** MA sezione 9 (regole GitHub, solo fase M), accanto alla regola che distingue
albero e endpoint raw.

---

### A6 · MA — l'albero di una cartella non prova l'appartenenza alla cartella
**Modifica.** Correggere la regola di lettura del repository. Oggi MA prescrive di
leggere l'albero (`/tree/main/...`) invece dell'endpoint raw per accertare
presenza o assenza di un file. Non basta: la pagina dell'albero di una cartella
elenca anche nomi che **non appartengono a quella cartella**. La verifica valida
è la **cronologia del percorso**, `commits/main/<percorso>.atom`, che restituisce
zero voci se il file a quel percorso non esiste.

Aggiungere inoltre: l'editor `/new/main/<cartella>` **non garantisce la
cartella**. Prima di digitare il nome va controllato che sopra il campo compaia
il percorso di destinazione.

**Fatto (21/08/2026).** `rilievi_aperti.md` è stato creato in **radice** anziché
in `editoria/`, pur essendo stato aperto l'editor su `/new/main/editoria`. La
pagina dell'albero di `editoria` lo elencava comunque, e su quella lettura errata
sono stati costruiti tre tentativi falliti di modifica e cancellazione. Il difetto
è stato smontato dalla cronologia del percorso: un commit su
`editoria/scheletro.md.atom`, zero su `editoria/rilievi_aperti.md.atom`.

**Dove.** MA sezione 9 (regole GitHub, solo fase M), a sostituzione della regola vigente
sull'albero.

---

### A11 · MA — istruzioni per i caricamenti a mano
**Modifica.** Archiviare la parte su rinomine, editor e caricamenti quando i file
li caricherà solo Claude. Il 18/12/2026 è passata da MA 4 alla nuova MA sezione 9,
che si carica solo in fase M: le chat di scrittura già non la leggono. **Non prima**: al
17/12/2026 139 commit su 143 in `editoria/` risultano fatti a mano dal sito.

---

### A17 · MD — il formato 6 cita le D&R AIFA 119-120 senza lettura sul PDF
**Modifica.** Rileggere le D&R 119-120 sul PDF originale dell'AIFA (Domande e
Risposte, 30/11/2026), poi confermare, correggere o togliere la riga. Fino ad allora
la riga non si usa per un contratto.

**Fatto (27/12/2026).** Applicando il formato 6 (commit `cd4c727`) è entrata la frase
«diventa materiale informativo da notificare all'AIFA (D&R 119-120)». Le due voci erano
state controllate solo su estratti dello strumento web, non sul testo intero.

**Dove.** MD, FORMATO 6, ultimo punto dell'elenco.

---

### A26 · ME — accettazione di B15
**Modifica.** Nessuna finché non c'è l'esito: poi l'affidabilità di B15 passa da «non
misurata» al valore trovato, o il controllo si corregge.

**Fatto (28/12/2026).** B15 è entrato dopo due prove fatte da chi ha scritto anche la
regola: un testo ECM di terzi del 2021 e un articolo del motore.

**Prova da fare.** Un testo nuovo, mai visto, con almeno 10 omissioni note scritte prima
in una chiave a parte; tre esecuzioni in chat separate; soglia 9 su 10 e tutte quelle
gravi. In più un testo già corretto, per contare i falsi allarmi. I due testi già usati
non valgono: la regola nasce da quegli errori.

**In più, sui lavori reali.** Dopo due articoli con il 5b eseguito sulle fonti si guarda
quante omissioni gravi su quanti consigli. Se ce n'è una: casella vuota o generica, ha
fallito l'applicazione; casella piena, ha fallito la regola. Un solo articolo non decide.

**Dove.** ME, B15, riga «Affidabilità».

---

### A35 · MC, carica.py — il giro 3 comprende il PASSO 8, la fase B non lo carica
**Modifica.** Decidere: o il giro 3 finisce al PASSO 7 e il PASSO 8 passa al 5c, o la fase
B carica anche il PASSO 8.

**Fatto (28/12/2026).** Visto rileggendo il motore dopo una prova: il percorso articolo dice
«PASSI 6-8», `carica.py` in fase B carica i PASSI 6 e 7.

**Decisione (28/12/2026), da applicare dopo il primo articolo proposto a una testata.** Il
giro 3 finisce al PASSO 7. La verifica di validità corrente diventa una sottosezione del
PASSO 8, caricata anche in fase A con `EXTRA`, e si fa prima del giro 3: al 5c i revisori
avrebbero già lavorato su una scheda superata. Gli altri controlli del PASSO 8 al 5c. Il
quinto, struttura del formato, resta per intero: B8 non lo copre (A8).

**Dove.** MC, PERCORSO ARTICOLO, giro 3; `carica.py`, tabella delle fasi.

---

### A36 · controlla_passi.py — parole che attenuano, perse nella frase
**Modifica.** Rinviata. Si riprende se il prossimo giro 5a trova almeno 3 attenuazioni perse
nonostante la riga di MB 9.

**Fatto (28/12/2026).** Un prototipo che confronta frase e passo su un elenco di coppie ha
trovato 1 difetto su 14 nell'elenco fisso e segnalato a torto 6 frasi corrette su 6.

**Dove.** `controlla_passi.py`; MB, sezione 9.

---

### A37 · controlla_tipografia.py — parole vaghe e formule ripetute
**Modifica.** Rinviata. Si riprende se una formula vaga («alcuni farmaci», senza nomi) torna
in un secondo testo.

**Fatto (28/12/2026).** In un solo testo l'autore ha contestato tre espressioni vaghe in una
frase. L'elenco provato mancava «alcuni medicinali» e segnalava «alcuni farmaci (A, B)».

**Dove.** `controlla_tipografia.py`.

---

## B. CANDIDATI — non sono rilievi finché non hanno un fatto

Stanno qui per non essere riscoperti da capo, **non** per essere applicati.
Nessuno diventa regola senza un difetto osservato su un lavoro reale.

- **B1 · Accessibilità dichiarata all'ingresso a registro.** Annotare, quando una
  fonte entra, se sia ad accesso libero o dietro barriera. *Contro:*
  l'informazione spesso non è conoscibile prima di aprire la fonte — F066 è
  risultata ad accesso libero solo dopo la consegna del PDF.
- **B2 · Profondità di verifica proporzionata all'uso.** Portare a testo
  integrale solo le fonti già assegnate a una sezione dallo scheletro,
  fermandosi prima a `abstract_verificato`. *Contro:* MB 6.3 limita fortemente
  ciò che si può usare da un abstract, e una fonte non aperta non si può
  assegnare (vedi A1). I due vincoli tirano in direzioni opposte e la cosa va
  risolta prima, non dopo.
- **B3 · Scheda per ogni studio portante.** Disegno, esito nei due bracci, che cosa
  dichiarano gli autori, che cosa mostrano le figure, chi firma. *Da provare sul
  prossimo articolo:* nel PDRN era stato omesso un risultato favorevole dichiarato
  dagli autori, e il revisore che legge solo l'elenco non può vederlo. *Contro:*
  è lavoro in più, e non è dimostrato che l'avrebbe evitato.
- **B4 · Revisione di un testo altrui senza registro** (fase C). Solo se arriva un incarico.
- **B5 · Residui di copia** («(…)», sigle inglesi rimaste): possibile controllo in
  `controlla_tipografia.py`.
- **B6 · Parole che rassicurano o attenuano** (favorevole, ben tollerato, lieve,
  transitorio, innocuo): possibile elenco di segnalazione, se il difetto compare in un
  lavoro reale.
- **B7 · Formato 1.** I provider usano anche webcast, caso clinico a bivi e rassegna in
  PDF. Si aggiungono solo su richiesta.

*B8-B13: tagli decisi il 28/12/2026 dopo un audit esterno. Si applicano insieme, dopo il
primo articolo proposto a una testata, mai con un articolo in stesura.*

- **B8 · Racconti fuori dai moduli**, in `storia_regole.md`: in radice (R46) e letto in
  fase M, altrimenti chi fa manutenzione vede regole senza il loro fatto (MA 2.1).
- **B9 · MA 9 in `guida_github.md`**, in radice. Con lo stesso commit: i due rimandi in MA,
  la voce «9.» di `carica.py`, A5, A6 e A11.
- **B10 · Togliere Q10** con MA 8.3, i rimandi in MC, MD e scheda di testata, la riga di
  `conta.py`; nel modello di verdetto di ME la riga Q10 e «7/10», che diventa su 9.
- **B11 · B9 di ME più corto.** Via i verbi modali e il nesso causale, già nel revisore.
  Restano «significant», che nel revisore non c'è, e i limiti degli autori.
- **B12 · Caricare meno.** MA 2 solo in M, spostando in MA 1 «i moduli non si toccano durante
  una stesura». MA 6 esce da B e F, non da C, che serve anche a rivedere testi esistenti.
- **B13 · Un solo file per revisore.** Provato per il 5a. Per il 5b il revisore dichiara
  l'ultima pagina letta di ogni fonte; se non arriva in fondo, righe «non controllate».

---

## C. PENDENTI OPERATIVI — non sono modifiche ai moduli

### C1 · `schede testata addendum.md` — NON è un duplicato
**Verifica del 18/12/2026.** È l'unico esemplare delle schede 2, 3 e 4 (iFarma,
Tema Farmacia News, Edra): `schede_testata.md` contiene solo la scheda 1 (Utifar).
Il file stesso dice «da innestare in `schede_testata.md` dopo la sezione 8 della
scheda 1», e l'innesto non è mai stato fatto. Le versioni precedenti di questo
rilievo lo davano per cancellabile: era sbagliato.

**Decisione dell'autore (18/12/2026):** il file resta com'è, come promemoria dei
possibili acquirenti; nessun progetto in corso con queste testate. Si innesta in
`schede_testata.md` solo quando ne parte uno. Non si cancella.

I cinque `F0xx estratti.md` e `moduli editoria 20260817.zip` citati prima qui sono
usciti con R46 (commit `d91709c`, archiviati dall'autore) e restano nella cronologia.

C2, C3, C5, C6 (pendenti di una dispensa per un provider) spostati il 18/12/2026 nel
progetto del committente (R46).
