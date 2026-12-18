# RILIEVI APERTI
Coda delle modifiche ai moduli in attesa di una sessione dedicata.
Studio Taglialatela · settore editoria · Ultima modifica: 18/12/2026 (A10, A12-A16 e C4 applicati e tolti; C1 corretto; A1, A2, A3, A7, A8, A9 applicati, A4 scartato) · Governato da MA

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

**Dove.** MA, sezione sulle regole GitHub, accanto alla regola che distingue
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

**Dove.** MA, sezione sulle regole GitHub, a sostituzione della regola vigente
sull'albero.

---

### A11 · MA — istruzioni per i caricamenti a mano
**Modifica.** Archiviare la parte di MA 4 su rinomine, editor e caricamenti (circa
5.400 caratteri) quando i file li caricherà solo Claude. **Non prima**: al
17/12/2026 139 commit su 143 in `editoria/` risultano fatti a mano dal sito.

---

## B. CANDIDATI — non sono rilievi finché non hanno un fatto

Stanno qui per non essere riscoperti da capo, **non** per essere applicati.
Nessuno dei due diventa regola senza un difetto osservato su un lavoro reale.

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

### C2 · Identificatori non letti alla fonte (MB 6.1)
Da dichiarare come non confermati finché non letti sulla pagina della fonte:
PMID di F059, F063, F064, F066 · PMCID di F058 e F061 · data di revisione ISS
di F062.

### C3 · Consegne manuali ancora aperte
F025 (DM 20 maggio 2022, GU SG n. 160 dell'11/07/2022) · F002 (L. 2 dicembre
2025, n. 182) · F003 (D.lgs. 24 aprile 2006, n. 219) · Accordo Stato-Regioni
17/12/2020 rep. 215/CSR · F029 art. 5.

Nota: F025 e F002 non sono più bloccanti per la stesura — le sezioni 4.2 e 4.6
sono state scritte su fonti verificate. Restano necessarie per sciogliere il
rinvio dell'art. 1 c. 2 lett. e-sexies) del D.lgs. 153/2009.

### C5 · Approvazione del titolo dell'elaborato
Aperta.

### C6 · Da dichiarare nel testo finale
Conflitto sponsor Pfizer per F001. Modalità di accesso non editoriali per F040,
F050, F061 (`note_uso_fonti.md` §9).
