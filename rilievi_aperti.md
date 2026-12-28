# RILIEVI APERTI
Coda delle modifiche ai moduli in attesa di una sessione dedicata.
Studio Taglialatela · settore editoria · Ultima modifica: 28/12/2026 (applicati e tolti A5, A6, A11, A35, B8-B13; A26 e A36 aggiornati; aggiunti A38, A39) · Governato da MA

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

**Prova parziale (28/12/2026).** Un articolo già approvato, 17-19 consigli, fonti allegate:
35 omissioni distinte, 5 gravi. Il revisore separato ne ha viste 33, chi lavorava sul testo
24. Non chiude il rilievo: mancava una chiave scritta prima, e il ricontrollo l'ha fatto la
stessa chat di una delle due tabelle.

**In più, sui lavori reali.** Dopo due articoli con il 5b eseguito sulle fonti si guarda
quante omissioni gravi su quanti consigli. Se ce n'è una: casella vuota o generica, ha
fallito l'applicazione; casella piena, ha fallito la regola. Un solo articolo non decide.

**Dove.** ME, B15, riga «Affidabilità».

---

### A36 · controlla_passi.py — parole che attenuano, perse nella frase
**Modifica.** Rinviata. Si riprende se il prossimo giro 5a trova almeno 3 attenuazioni perse
nonostante la riga di MB 9.

**Fatto (28/12/2026).** Un prototipo che confronta frase e passo su un elenco di coppie ha
trovato 1 difetto su 14 nell'elenco fisso. Su 13 frasi inventate, a parte, ha segnalato a
torto 6 frasi corrette su 6.

**Dove.** `controlla_passi.py`; MB, sezione 9.

---

### A37 · controlla_tipografia.py — parole vaghe e formule ripetute
**Modifica.** Rinviata. Si riprende se una formula vaga («alcuni farmaci», senza nomi) torna
in un secondo testo.

**Fatto (28/12/2026).** In un solo testo l'autore ha contestato tre espressioni vaghe in una
frase. L'elenco provato mancava «alcuni medicinali» e segnalava «alcuni farmaci (A, B)».

**Dove.** `controlla_tipografia.py`.

---

### A38 · controlla_passi.py — un passo a cavallo di due pagine risulta DIVERSO
**Modifica.** Togliere dal testo della fonte numeri di pagina e intestazioni ripetute, se il
caso torna.

**Fatto (28/12/2026).** Su 85 passi, 5 falsi DIVERSO: 3 per un simbolo e 1 per una barra a fine
riga, corretti lo stesso giorno; 1 per il cambio di pagina, aperto.

**Dove.** `controlla_passi.py`, `testo_fonte`.

---

### A39 · ME B1 — una frase su un'urgenza senza codice di fonte
**Modifica.** Nessuna finché non torna in un secondo testo.

**Fatto (28/12/2026).** In un articolo già approvato la frase su due sintomi da valutare con
urgenza non aveva fonte. Né il revisore frase-fonte né gli strumenti l'avevano segnalata:
l'ha vista il 5b.

**Dove.** ME, B1 e B11.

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

C2, C3, C5, C6 (pendenti di una dispensa per un provider) spostati il 18/12/2026 nel
progetto del committente (R46).
