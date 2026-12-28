# RILIEVI APERTI
Coda delle modifiche ai moduli in attesa di una sessione dedicata.
Studio Taglialatela · settore editoria · Ultima modifica: 28/12/2026 (aggiunti A20-A25 e B4-B7). 27/12/2026 (aggiunti A17, A18, A19). 18/12/2026 (A10, A12-A16 e C4 applicati e tolti; C1 corretto; A1, A2, A3, A7, A8, A9 applicati, A4 scartato; C2-C6 spostati nel progetto Mediserve) · Governato da MA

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

### A18 · MB — la riga `riscontro_verbatim` è staccata dalla sua tabella
**Modifica.** Togliere la riga vuota fra `conflitto_dichiarato` e
`riscontro_verbatim`, e lasciarne una dopo la tabella.

**Fatto (27/12/2026).** Rilettura del commit `cd4c727`: la riga vuota chiude la tabella
dei campi, quindi il campo nuovo ne resta fuori quando la pagina è impaginata.

**Dove.** MB sezione 3, tabella dei campi.

---

### A19 · controlla_tipografia.py — dichiara quattro controlli, sono cinque
**Modifica.** Nell'intestazione dello script scrivere «Cinque controlli» e aggiungere
la voce T5 (prima persona e parlato, elenco da valutare).

**Fatto (27/12/2026).** Rilettura del commit `cd4c727`: lo script stampa T1-T5, ma la
descrizione iniziale si ferma a T4.

**Dove.** `editoria/controlla_tipografia.py`, descrizione iniziale.

---

### A20-A25 · Ordine di lavoro del 28/12/2026
Testo integrale, con decisioni, prove richieste e compensazione dei byte: progetto
Claude del motore, `claude/modifiche-motore-editoria-20261228.md`. Qui il fatto e i
punti da sciogliere prima di applicare. **Non applicati.** Base: commit `2a38d36`.

**Fatto comune (28/12/2026).** Prova alla cieca su un testo ECM di terzi del 2021 (34
pagine, 293 frasi, nessuna con fonte): 11 rilievi clinici gravi, 8 dei quali omissioni;
uno solo trovato da uno strumento.

### A20 · carica.py — uscita a parti
**Modifica.** Salvare il testo in parti da massimo 25.000 byte in `/tmp/editoria_fase/`,
a schermo solo l'elenco; `--stampa` conserva il comportamento attuale. Aggiornare MA 4.

**Fatto (28/12/2026).** `carica.py C --formato 1` stampa 98.440 byte e lo schermo li
tronca. Misurate anche le altre fasi (formato 1): A 73.499, B 65.142, F 57.041, M 133.489.
Nella stessa sessione un'uscita di 29,9 KB è stata troncata: il difetto riguarda tutte
le fasi, non solo la C.

**Da sciogliere.** La prova «identico byte per byte» va fatta sul corpo: `--stampa`
aggiunge in coda la riga dei byte e delle sezioni omesse.

### A21 · ME — B15, omissioni di sicurezza
**Modifica.** Nuovo controllo bloccante dopo B14; esempio di verdetto a 15/15.

**Fatto.** Quello comune: nessuna regola cercava ciò che manca.

**Da sciogliere.** (1) Il fatto viene da un testo altrui: non è misurato se i testi
scritti con il motore hanno lo stesso difetto. (2) Gli RCP dal sito AIFA non si leggono
in automatico (MC PASSO 8): servono i PDF dall'autore. (3) Allineare «COSA IL COLLAUDO
NON FA». (4) Accettazione: testo nuovo con almeno 10 omissioni note in una chiave a
parte, tre esecuzioni in chat separate, soglia 9 su 10 e tutte le gravi; più un testo già
corretto per i falsi allarmi. I testi della prova del 28/12 non valgono.

### A22 · MC — B15 già in stesura
**Modifica.** Una riga in PASSO 7: la riga di B15 si compila prima di scrivere un consiglio.

**Fatto.** Quello comune. Dipende da A21.

**Da sciogliere.** Il comando `--sezione ME CONTROLLI BLOCCANTI` funziona, ma carica
14.007 byte in fase B (65.142) per una sola tabella: valutare le voci scritte nella riga.

### A23 · conta.py — B10 senza `--strumentale`
**Modifica.** Stampare «ripartizione non misurata: indicare le sezioni con --strumentale».

**Fatto (28/12/2026).** Eseguito senza l'opzione, stampa «sostanza 100% / strumentale 0%»,
che sembra una misura.

**Da sciogliere.** Un testo che davvero non ha sezioni strumentali non avrebbe modo di
dichiararlo e non passerebbe B10: serve un valore esplicito, per esempio «nessuna».

### A24 · controlla_tipografia.py — testo senza richiami
**Modifica.** T1 e T2 dicono «non applicabile: nessun richiamo nel testo», non `0`.

**Fatto (28/12/2026).** Su un testo senza richiami stampa T1 0 e T2 0, come se fosse pulito.

**Da sciogliere.** Su un testo senza richiami che cita un autore per nome, oggi T2 segnala
1 ed esce con codice 1. Con la modifica alla lettera direbbe «non applicabile» uscendo 1,
e l'autore senza nota sparirebbe dall'elenco. Proposta: «non applicabile» per T2 solo
quando non trova nulla. Da fare insieme ad A19, stesso file.

### A25 · Moduli — nome di un committente
**Modifica.** Sostituirlo con «una dispensa per un provider»; restano le testate nelle schede.

**Fatto (28/12/2026).** Cinque occorrenze nei moduli: MB riga 439, MC righe 269, 275 e
472, MD riga 475. Altre in questo file (intestazione e sezione C) e una nell'addendum
delle schede. La cronologia pubblica le conserva comunque.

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

C2, C3, C5, C6 (pendenti della dispensa Mediserve) spostati il 18/12/2026 nel progetto
Mediserve, file `PendenzeDispensaMediserve.md` (R46).
