# MC — WORKFLOW DI STESURA
Motore di scrittura scientifica — settore farmacia
Ultima modifica: 27/12/2026 (formato 6, controllo cifre fra testi, apertura libera). 18/12/2026 (PASSO 4 esteso alle affermazioni portanti; testo modello di tono nel saggio di prosa; regole coperte da conta.py tolte; A12, A15, A16 nei PASSI 4, 5 e 8; A1, A7, A8 nei PASSI 1, 5 e 8) · Dipendenze: MB, MD · Rilievi R33, R35, R37, R43, R44, R45

---

## SEQUENZA FISSA

Nove passi. Non si salta un passo perché sembra ovvio, e non si anticipa la
stesura perché il tema è familiare. I due gate di approvazione sono ai passi 1
e 5: tra un gate e l'altro il lavoro procede senza chiedere conferma.

---

## PERCORSO ARTICOLO — il motore scrive, l'autore rilegge

*Aggiunto il 27/12/2026, decisione dell'autore. Vale per il FORMATO 2; gli altri
formati tengono i due gate.* I passi restano nove e i controlli gli stessi: cambiano
i punti in cui ci si ferma.

| Giro | Chi | Che cosa |
|---|---|---|
| 0 | Autore | Tema, testata, PDF delle fonti portanti: un solo messaggio |
| 1 | Motore | PASSI 0-5. Consegna in un solo messaggio obiettivi, scaletta e **saggio di prosa** |
| 2 | Autore | Approva il saggio o dice che cosa non va. Bastano due minuti, ma senza il sì non si scrive |
| 3 | Motore | PASSI 6-8 senza fermarsi. Consegna bozza e punti dubbi |
| 4 | Autore | Prima rilettura: registro, esperienza propria, giudizi |
| 5 | Revisore | B11 frase-fonte. Il motore corregge gli errori e li elenca, prima e dopo |
| 6 | Autore | Rilegge le correzioni, poi il testo intero una volta ad alta voce; poi invio |

- **Prima i PDF, poi la scrittura.** Il giro 3 non parte senza il testo integrale delle
  fonti portanti, cioè quelle da cui dipende un consiglio pratico. Le altre possono
  restare in abstract, dichiarate. Fatto (27/12/2026): l'articolo su tirzepatide e
  semaglutide, scritto su estratti, conteneva quattro errori che il PDF ha smentito.
- Per il resto il motore si ferma solo se una scelta clinica non ha un'opzione prudente
  evidente.
- **Se il tempo non basta** si sacrifica la forma (uniformità delle note, rifiniture),
  mai il riscontro sulla fonte: un'inesattezza scritta bene non si vede più.
- **Il saggio non si salta** *(27/12/2026)*. Era stato tolto da questo percorso per
  risparmiare un passaggio: l'articolo sulla levotiroxina è stato scritto per intero nel
  registro sbagliato e rifatto da capo. Se alla prima rilettura il registro non va, si
  torna al saggio, non si corregge frase per frase.
- Il motore non inventa esperienza dell'autore: dove serve, lascia «[da te: …]».
- **Non si scrive il secondo articolo senza un committente** a cui il primo sia stato
  proposto. Per ogni articolo si annotano i minuti dell'autore e il compenso: il
  compenso orario decide se il formato si ripete.

---

## PASSO 0 — Delimitazione

Una frase che dice cosa il contenuto copre e, soprattutto, **cosa non copre**.
Scritta prima di cercare qualsiasi cosa.

La delimitazione negativa è quella che salva tempo: «questo modulo non tratta la
gestione ospedaliera» impedisce tre giorni di ricerca inutile.

Si verificano anche le informazioni minime di MA sezione 6. Se mancano, si
chiedono tutte insieme e ci si ferma. Fra queste rientra la **convenzione di
conteggio** del committente quando il formato ha un limite di lunghezza: senza,
il tetto di battute del PASSO 7 non è calcolabile.

---

## PASSO 1 — Obiettivi formativi ⛔ GATE 1

Si scrivono da tre a cinque obiettivi. Formulazione obbligatoria:

> Al termine il discente sarà in grado di [verbo osservabile] + [oggetto] +
> [contesto operativo].

Verbi ammessi: identificare, riconoscere, distinguere, applicare, selezionare,
calcolare, classificare, spiegare a un paziente, documentare, indirizzare.

Verbi vietati: conoscere, comprendere, essere consapevole, apprezzare,
familiarizzare. Non sono verificabili con un test, e Agenas chiede obiettivi
proporzionati e verificabili.

**Esempio corretto**
> Al termine il discente sarà in grado di identificare, in una lista di terapia
> comprensiva di integratori, le associazioni che richiedono segnalazione al
> medico prescrittore.

**Esempio da rifiutare**
> Al termine il discente conoscerà le interazioni tra farmaci e integratori.

Ogni obiettivo riceve un codice `OF1`, `OF2`, … usato in tutto il resto del
lavoro.

### 1.1 Bilancio di destinazione — controllo aggiunto il 14/08/2026

*Perché esiste.* Un articolo che rispettava ogni controllo formale — ogni
sezione mappata su un obiettivo, ogni affermazione con fonte verificata, nessun
aggregatore — è risultato al destinatario «eccessivamente meccanico, e
l'interazione si evince poco: si evince il contesto». La misura ha poi mostrato
che il **56% del corpo era contesto** e solo il 44% sostanza.

La causa non era stilistica. Due obiettivi formativi su quattro chiedevano
contesto («identificare in una lista», «selezionare la fonte»), e il testo ha
obbedito. **Il motore ha eseguito correttamente una specifica sbagliata**, e
nessun controllo a valle poteva accorgersene: il difetto era negli obiettivi.

Prima di approvarli, quindi, ciascun obiettivo si classifica e se ne stima la
quota di testo.

| Categoria | Verbi tipici | Cosa produce |
|---|---|---|
| **SOSTANZA** | applicare, riconoscere, distinguere *un contenuto*, calcolare | ciò che il lettore non sa e per cui legge |
| **STRUMENTALE** | selezionare la fonte, collocare nel contesto, conoscere la procedura, segnalare | perché conta, dove si verifica, cosa si fa dopo |

**Soglia: la sostanza non scende sotto il 65% del corpo.**

Sotto quella soglia ci sono due rimedi, in quest'ordine:
1. ridurre il numero di obiettivi strumentali
2. **scindere in due pezzi**, portando il materiale strumentale nel secondo

La scissione è la soluzione adottata nel caso reale, e ha funzionato: la
sostanza è passata dal 44% all'81%. Non è un ripiego — un obiettivo strumentale
tagliato via è materiale che serve comunque a qualcuno, semplicemente non a chi
sta leggendo questo.

**Prova del lettore.** La prima informazione concreta e usabile compare **entro
il primo 15% del testo**. Nella versione difettosa la prima associazione
specifica arrivava al 16%, dopo due sezioni di inquadramento; nella versione
corretta alla terza riga. È il controllo più veloce da fare e il più vicino a
come il testo verrà letto davvero.

**Questo passo si chiude con l'approvazione dell'autore**, che riguarda gli
obiettivi **e il bilancio di destinazione insieme**. Approvare gli obiettivi
significa approvare la forma che il testo prenderà: modificarli dopo la stesura
costa una riscrittura. Il testo approvato degli obiettivi si salva in un documento
del progetto, non resta in conversazione: è il riferimento dei controlli di
copertura ai PASSI 5 e 8 (A7).

---

## PASSO 2 — Ricognizione normativa

Normattiva, Gazzetta Ufficiale, AIFA. Cosa dice la legge oggi sul tema.

Si registra ogni testo trovato in `fonti.csv` con livello 1. Se il tema non ha
base normativa, si dichiara e si passa oltre — non si forza un aggancio
normativo che non esiste. Il caso si è già presentato: nessun obbligo di
verifica alla vendita di un integratore esiste nell'ordinamento, e l'articolo
che sembrava fondarlo riguarda la pubblicità, non la dispensazione. La base era
deontologica e di prassi professionale, e va scritta così.

Attenzione ai testi consolidati: si cita la norma vigente da Normattiva, mai il
riassunto che ne fa un articolo di rivista.

### 2.1 Quando Normattiva non è accessibile — ripiego dichiarato

*Aggiunto il 14/08/2026.* Normattiva richiede sessione e non è raggiungibile dal
motore (MB sezione 2.3). Il ripiego praticabile è il **testo originario** in
Gazzetta Ufficiale o su `leg14.camera.it`, ed è ammesso a tre condizioni:

1. si registra nell'`esito_sintetico` **quale versione si è letta**, con la
   formula «letto nel testo originario, non nel consolidato»
2. si dichiara **quali articoli non sono coperti**: quelli modificati da norme
   successive, sui quali nulla si può affermare quanto allo stato vigente
3. nel testo dell'articolo non compare alcuna affermazione sullo stato vigente
   di quegli articoli

Il testo originario regge senza problemi definizioni, elenchi di etichetta,
impianto generale — cioè quasi sempre quello che serve. Non regge «la norma oggi
prevede».

---

## PASSO 3 — Ricognizione delle linee guida

ISS/SNLG, società scientifiche accreditate, documenti FOFI, EMA.

Per ciascuna si annota **la data di pubblicazione** e **se contiene già un
grading delle raccomandazioni**. Se sì, il grading si riporterà citandolo
(principio 4 di MA).

Se la linea guida più recente ha più di cinque anni, si segnala nel contenuto.

**L'assenza di linea guida è un risultato, non un difetto.** Su alcuni temi non
esiste alcun documento italiano — è il caso delle interazioni
farmaco-integratore al banco. Si dichiara nel testo e si cerca un **gancio
istituzionale** alternativo: un sistema di sorveglianza, una piattaforma di
segnalazione, un obbligo di vigilanza. Dà al lettore un riferimento
istituzionale vero al posto di uno inesistente.

---

## PASSO 4 — Ricerca bibliografica

Prima si legge `fonti.csv` filtrato sul tema: quello che c'è già non si ricerca.

Poi PubMed, con filtri: `Review`, `Free full text`, ultimi 5 anni. Per un
contenuto formativo le review bastano quasi sempre; gli studi primari servono
solo dove la review tace.

Cochrane per le domande di efficacia: anche il solo abstract con le conclusioni
è citabile.

Ogni fonte va a registro **nel momento in cui viene trovata**, con PMID o DOI e
l'`esito_sintetico`. Le fonti non ancora aperte di persona si segnano
`da_verificare` e non sono utilizzabili finché non cambiano stato. **Uno snippet
di ricerca non fa stato**: vale MB sezione 6.1, e la citazione si controlla su
PubMed o sulla fonte primaria.

Si compila anche `conflitto_dichiarato` (MB sezione 5.4) leggendo la
dichiarazione degli autori: è il momento in cui costa meno, perché la fonte è
già aperta.

Le fonti che reggono affermazioni portanti (PASSO 8: quelle su cui poggia un
comportamento consigliato al lettore, raccomandazioni graduate comprese) si
chiedono in PDF adesso, non in stesura: lo strumento di lettura web ne restituisce
le righe parafrasate (MB 2.3). Nell'articolo sulla fidelizzazione del cronico
(18/12/2026) ha perso il p = 0,16 di una tabella, e un consiglio pratico è finito
su un confronto non significativo.

Misura attesa a fine passo, per formato: **50-70 fonti candidate per FORMATO 5**
(dispensa universitaria, bibliografia finale di 40-60 voci), 25-40 per un modulo
FAD, 10-15 per un articolo. La riga di FORMATO 5 viene dal GATE 1 e prevale su
qualunque misura ereditata da un formato più corto.

**REGOLA DI AGGIORNAMENTO** *(R35, 17/08/2026)*
Una bibliografia può essere ineccepibile e vecchia. Il lettore di un testo
professionale se ne accorge alla seconda pagina, e da lì non si fida più.
Perciò, a fine PASSO 4:

- **ogni filone ha almeno una fonte degli ultimi cinque anni.** Se non esiste, va
  scritto nel testo che non esiste: è un limite del campo, non della ricerca, e
  dichiararlo vale più che nasconderlo.
- **nessuna affermazione sullo stato attuale è retta da una fonte anteriore al
  2020.** Vale per ciò che *è oggi*: tecnologie, sistemi informativi, assetti,
  pratiche in uso, dati di diffusione.

La regola **non** vale per due categorie, che restano senza limite di data:

1. le fonti **normative**, dove conta la vigenza e non l'anno di pubblicazione;
2. le fonti **fondative**, cioè quelle su cui poggia esplicitamente una norma o
   una raccomandazione italiana in vigore. Si citano per quello che sono — la
   base di ciò che l'ordinamento ha deciso — e mai come stato dell'arte. La loro
   età, quando la norma non è stata rivista, è essa stessa un argomento.

Al PASSO 8 la verifica è meccanica: si scorre l'anno di ogni fonte per filone e
si controlla che nessuna frase al presente indicativo sul sistema attuale poggi
su una fonte pre-2020.

---

## PASSO 5 — Scheletro e budget ⛔ GATE 2

Indice a due livelli. Accanto a **ogni** sezione, tre cose:

- il codice dell'obiettivo che serve (`OF2`)
- gli `id` delle fonti che la reggeranno (`F014, F022`)
- il **tetto in battute** assegnato alla sezione

Formato di lavoro:

```
2. Le associazioni a rischio           [OF2] [F014, F022, F031]  3.200
   2.1 Anticoagulanti e vitamina K     [OF2] [F014]              1.600
   2.2 Statine e pompelmo              [OF2] [F022, F031]        1.600
```

Cinque controlli obbligatori prima di chiudere il passo:

- **Copertura**: ogni obiettivo `OF` compare accanto ad almeno una sezione. Un
  obiettivo scoperto è un obiettivo da togliere o una sezione da aggiungere. Il
  confronto si fa con il testo approvato degli obiettivi, non con lo scheletro:
  in una dispensa per un provider lo scheletro aveva sostituito i flussi nominati in OF4
  e il controllo non l'ha visto (A7, 21/08/2026).
- **Giustificazione**: ogni sezione ha un `OF`. Una sezione senza obiettivo è
  materiale interessante che non serve: si toglie.
- **Stato delle fonti**: nessuna sezione si approva con fonti in stato diverso da
  `verificata` o `abstract_verificato`, salvo una fonte di riserva già verificata
  dichiarata accanto. In una dispensa per un provider due sezioni approvate su fonti
  `da_verificare` si sono dovute rifare in stesura (A1, 21/08/2026).
- **Bilancio di destinazione**: sommando i tetti delle sezioni che servono
  obiettivi di sostanza, la quota deve stare sopra il 65% stimato al GATE 1. Qui
  la stima diventa un numero verificabile, prima che una riga sia scritta.
- **Somma dei tetti**: il totale sta sotto il limite di formato con il margine
  del PASSO 7. Se non ci sta, si toglie una sezione adesso — non si conta di
  «stringere in stesura», che non funziona mai. La somma punta al **bersaglio**
  dichiarato (PASSO 7.1b), non al limite superiore: un bersaglio non dichiarato
  qui diventa, di fatto, la lunghezza che il testo ha preso da solo. Il bersaglio
  sta dal 3 al 5% sotto il limite operativo (MA, «Sforare per difetto»): la
  riserva serve anche alle correzioni di B11, che allungano il testo (A15: un
  bersaglio di 10.400 su 10.450 è finito a 10.880).

**Ordine interno delle sezioni.** Ogni sezione apre sull'associazione o sul
caso. Apre sul meccanismo solo se è l'argomento della sezione (7.2). Il
contesto normativo, se serve, **chiude** il pezzo spiegando perché quel problema
sfugge — non lo apre chiedendo pazienza al lettore.

**Saggio di prosa** *(R44, 17/12/2026)*. Con lo scheletro si presentano un
capoverso di apertura e uno tecnico, circa 800 battute, nel tono definitivo. Se la
scheda di testata indica un testo modello di tono, si scrivono dopo averlo riletto.
Il modello è uno per committente e non è mai un testo di Claude: imitarlo
rinforzerebbe la voce di Claude invece di correggerla. Se manca, vale il riferimento
indicato in 7.2. Si approvano insieme. *Il fatto che lo produce*: l'articolo sul PDRN è stato scritto
in tono divulgativo, contro il registro di 7.2, e nessun controllo l'ha fermato.
L'autore l'ha visto alla quarta versione: nella riscrittura sono rimaste uguali 3
frasi su 89, e i due giri del revisore (B11) già fatti non valevano più.

**Questo passo si chiude con l'approvazione dell'autore**, che riguarda scheletro
e saggio insieme.

---

## PASSO 6 — Individuazione dei buchi

Le sezioni dello scheletro senza fonti accanto sono i buchi. Si elencano
esplicitamente.

Per ciascuno, tre esiti possibili e nessun altro:
- si trova la fonte e si registra
- si toglie la sezione
- si mantiene la sezione dichiarando nel testo che si tratta di prassi
  professionale non supportata da evidenza formale

**Non esiste il quarto esito «lo scrivo a memoria e poi cerco la fonte».** È
l'origine più frequente di un contenuto indifendibile.

---

## PASSO 7 — Stesura

Sezione per sezione, nell'ordine dello scheletro. Ritmo interno: non si chiede
conferma a ogni sezione.

### 7.1 Il budget di testo — regola aggiunta il 14/08/2026

Misura, convenzione di conteggio e margine del 5% stanno in MD «Misura della
lunghezza»; si misura con `conta.py`, mai a stima (MA principio 8). Qui restano le
regole della stesura.

**(a) Il tetto si assegna per sezione, prima della stesura**, al PASSO 5.
Assegnarlo dopo significa decidere cosa tagliare quando il testo è già scritto,
cioè nel momento in cui si è meno lucidi e più affezionati.

**(b) Il tetto è un bersaglio nei due sensi** *(R15, 15/08/2026; principio in MD
regola 4).* Al PASSO 5 si dichiara **il bersaglio**, non solo il tetto, e i tetti
di sezione si sommano a quello.

**Misura a metà stesura.** Il conteggio non si fa solo alla fine. Quando è
scritta all'incirca **metà delle sezioni previste**, si contano le battute
prodotte e si confrontano con la somma dei tetti di quelle sezioni. È il momento
in cui una deriva costa una sezione da riscrivere e non otto iterazioni di
taglio. Lo scarto si dichiara in una riga e si decide subito: si stringe, si
toglie una sezione, o si sposta il bersaglio dentro l'intervallo motivandolo.

Crescere per arrivare al bersaglio si fa **in sostanza** — un'associazione in
più, una sezione di risultati negativi, un caso al banco — mai allungando le
aperture di sezione. Un testo portato a misura con il contesto peggiora esattamente
la grandezza che il bilancio di destinazione misura (PASSO 1.1, ME Q9).

**(c) Il vincolo si legge prima di produrre le alternative.** *(R33,
17/08/2026.)* Vale per il corpo e **per ogni elemento accessorio** — nota
biografica, occhiello, sommario, didascalia, abstract — che ha un limite proprio
in MD.

Il fatto che ha prodotto la regola: il 17/08 tre varianti di nota biografica
sono state scritte e misurate, e solo dopo si è riletto MD FORMATO 2, che fissa
300 battute con limite operativo 285. **Tutte e tre sforavano.** Il limite era
scritto correttamente nel modulo: il difetto non è stato di misura né di stima,
è stato di ordine di esecuzione.

Ordine obbligatorio, in tre mosse: si apre MD e si legge il limite operativo
dell'elemento → si scrivono le alternative dentro quel numero → si misura. Una
variante fuori vincolo non è una variante: è lavoro da rifare, e presentata
insieme alle altre sposta il giudizio su quale sia la migliore invece che su
quale sia ammissibile.

### 7.2 Regole di stesura

- Ogni affermazione tecnica porta `[Fxxx]` in linea, scritto contestualmente
- **Il passo si salva insieme alla frase** *(R43, 17/12/2026)*. Per ogni frase con
  un numero o un consiglio pratico si copia subito in `passi_fonte.md`, nella
  cartella della commessa, la riga dell'elenco B11: frase, fonte, pagina, studio,
  passo letterale. Il passo va anche nel registro, campo `riscontro_verbatim` (MB
  sezione 3), così serve ai lavori successivi. Se il passo non c'è, la frase non si scrive. *Il fatto che lo
  produce*: al collaudo del 17/12/2026 i passi raccolti a testo finito erano
  incompleti in 5 segnalazioni su 7. All'autore arrivano solo gli errori che
  cambiano un consiglio pratico e i casi che la fonte non risolve
- **La stesura procede una sezione alla volta**, avendo davanti le sole fonti
  mappate su quella sezione al PASSO 5 e il loro `conflitto_dichiarato`. Non si
  genera il corpo intero in un blocco unico. Il motivo è documentato dalla
  casistica di B1: i marcatori si perdono nei raccordi e nelle aperture di
  sezione, cioè esattamente dove il contesto è più largo e le fonti disponibili
  più numerose di quelle pertinenti
- Ogni sezione apre su ciò che serve al lettore per capire il resto: di norma
  l'associazione o il dato; il meccanismo solo se è l'argomento della sezione
- Dove la fonte ha un grading, si riporta citandolo
- Dove non ce l'ha e la questione è discussa, si usa la scala propria
  (`consolidato` / `ragionevole ma discusso` / `preliminare`), dichiarata come
  propria
- I dati numerici vengono sempre da fonte primaria: Rapporto OsMed, ISS, studio
  originale. Mai da una rivista di settore, mai da un'indagine commissionata da
  un'associazione di produttori (MB sezione 5.2). Un dato straniero dichiarato
  come tale è preferibile a un dato italiano di provenienza interessata
- Un numero presente sia in prosa sia in tabella si prende **dalla tabella**
  (MB sezione 6.2)
- Le fonti nuove che emergono durante la stesura si accumulano in coda al
  registro, non si raccolgono alla fine
- Le fonti in inglese si rendono secondo MB sezione 9: la forza
  dell'affermazione non si aumenta mai in traduzione
- Dalle fonti `abstract_verificato` si ricava solo la conclusione generale, mai
  un numero specifico o un sottogruppo
- Una fonte con `conflitto_dichiarato = si_concorde` usata senza ancoraggio
  indipendente porta la nota nel testo

**Registro linguistico**: professionale, diretto, senza divulgazione
semplificata. Il lettore è un farmacista laureato. Non si spiega cosa sia un
principio attivo.

**Per la rivista professionale il registro è scritto e impersonale** *(27/12/2026)*.
Quello che si direbbe a un collega al banco non è quello che si firma su una rivista.

| Bocciato | Approvato |
|---|---|
| «il calcio e il ferro da banco li consegniamo noi» | «il paziente può acquistare calcio e ferro senza ricetta» |
| «al paziente darei una regola sola» | «un unico intervallo risulta più semplice da spiegare» |
| «al banco ne consiglio almeno 4» | «a giudizio di chi scrive è prudente consigliarne almeno 4» |
| «il caffè però non lo nomina» | «non riporta indicazioni specifiche sul caffè» |

- **Niente** «noi», condizionali in prima persona («darei», «non ci farei affidamento»),
  colloquialismi. La firma in tre mosse (MA 8.1) resta, con «a giudizio di chi scrive».
- **Un ragionamento per capoverso**: situazione, fonti, conseguenza. I legami reggono la
  logica (mentre, tuttavia, poiché, pertanto); «inoltre» solo se aggiunge davvero.
- **Un periodo può essere lungo** se il legame lo richiede. Non si spezza per l'indice.
- **Niente frasi a effetto**: massime in chiusura, «non è X: è Y», due punti di attesa.
- **Il difetto opposto è il burocratese**: due nomi astratti di fila, «procedere a»,
  «risulta essere», tre passivi di seguito.
- Se la testata o il formato vogliono un altro tono, lo decide il saggio di prosa.
- **Riferimento**: un testo il cui registro è stato approvato dall'autore per lo stesso
  genere. Se lo ha scritto Claude, vale per il registro e non come modello di stile. Il
  campione di voce dell'autore serve per l'ordine del discorso, non per il lessico.
- **Dopo una riscrittura** si confrontano i numeri con la versione precedente. Leggibilità
  e Q10 segnalano, non decidono.

*Il fatto che lo produce*: la regola precedente chiedeva «la voce dell'autore» e ricavava
il tono da un campione di quattro frasi. La prima bozza sulla levotiroxina, scritta così,
è stata bocciata per intero; aveva un indice di leggibilità più alto (Gulpease 59)
dell'articolo precedente (55). La riscrittura impersonale è stata approvata.

**Applicabilità**: ogni sezione tecnica si chiude con l'implicazione operativa
al banco. Agenas chiede competenze aderenti alle situazioni lavorative reali —
un contenuto teorico senza traduzione pratica è formalmente conforme e
sostanzialmente debole.

---

## PASSO 8 — Verifica incrociata

Rilettura mirata a cercare le affermazioni prive di `[Fxxx]`. Sono sempre più di
quanto sembri: le frasi di raccordo tendono a contenere affermazioni tecniche
non marcate. In un caso reale il controllo ne ha trovate sette, di cui una priva
di qualsiasi fonte.

Secondo controllo: ogni `OF` è effettivamente coperto dal testo scritto,
confrontato con il testo approvato degli obiettivi (PASSO 1), non con lo scheletro.

Terzo controllo: ogni fonte citata ha stato `verificata` o
`abstract_verificato`. Le `da_verificare` vanno aperte adesso o rimosse.

Quarto controllo: le citazioni in bibliografia — autori, rivista, anno — sono
state controllate sulla fonte primaria o su PubMed, non su un riferimento
indiretto.

Quinto controllo: il testo rispetta le prescrizioni di struttura del suo formato
in MD (per FORMATO 5, ad esempio, l'esempio clinico in ogni unità). L'elenco si
legge da MD, non si ricopia qui. I quattro controlli precedenti guardano
l'apparato: in una dispensa per un provider sono passati puliti su due unità prive di
esempi clinici, trovate solo alla lettura dell'autore (A8, 22-23/08/2026).

**VERIFICA DI VALIDITÀ CORRENTE** *(R37, 19/08/2026)*
R35 controlla **quando** una fonte è stata scritta. Non controlla se è ancora
valida. Sono due difetti diversi: una fonte del 2024 può essere stata ritirata,
un RCP del 2025 può essere stato revisionato, un principio attivo può aver
ricevuto una Nota Informativa Importante dopo la consultazione. Nessun passo
intercettava questo.

**Ambito ristretto.** Il controllo si esegue solo sulle fonti che reggono
**affermazioni portanti** — quelle su cui poggia un comportamento consigliato al
lettore — e non su tutto il registro. Sulle altre il costo supererebbe il
beneficio.

Tre verifiche, per tipo di fonte:
1. **Articoli**: controllo di ritiro o correzione. **Lo esegue il motore** *(R45,
   17/12/2026)*: pagina PubMed della voce, oppure
   `api.crossref.org/works?filter=updates:<DOI>` con lo strumento di lettura web,
   una chiamata alla volta (dal bash la rete della sessione risponde 403), dove zero
   risultati vuol dire nessun avviso depositato. Provato su sei fonti su sei. Se nessuna delle due
   risponde, la voce passa all'elenco manuale.
2. **RCP**: data dell'ultima revisione dello stampato del prodotto dispensato,
   non della classe. Se la data è più recente di `data_consultazione`, la fonte
   si riapre.
3. **Principi attivi citati**: presenza di Note Informative Importanti
   successive alla consultazione.

**Le verifiche 2 e 3 sono una consegna manuale, e questo fa parte della regola.** La banca
dati AIFA è un'applicazione lato client e `salute.gov.it` blocca il fetch
automatico: il motore non può eseguire queste due verifiche da solo. Il PASSO 8
produce quindi l'**elenco puntuale di cosa va guardato** — quali fonti, quali
prodotti, quali principi attivi — e il lavoro non si chiude finché l'esito non
rientra. Una regola scritta come se la verifica fosse automatica fallirebbe in
silenzio, che è il modo di rompersi peggiore.

L'esito si registra aggiornando `data_consultazione` sulle fonti ricontrollate:
il campo diventa così la prova che il controllo è stato fatto, e non una data di
primo incontro.

---

## PASSO 9 — Pacchetto e collaudo

Si producono tutti gli elementi definiti in MD per il formato di destinazione,
si esegue il collaudo di ME, e solo se l'esito è positivo si consegna.

**Prima legge l'autore, poi il revisore** (R44): B11 si esegue una volta sola, sul
testo di cui l'autore ha già approvato il tono.

---

## GESTIONE DEGLI IMPREVISTI

**La letteratura è discorde**
Non si sceglie per conto dell'autore. Si espone la divergenza, si indica
l'opzione ritenuta migliore con il perché, si lascia l'ultima parola. Nel testo
finale la divergenza si dichiara: «le posizioni non sono concordi».

**Una fonte attesa non esiste**
Si dichiara. Non si sostituisce con una fonte di livello inferiore facendola
passare per equivalente.

**Una fonte è dietro barriera**
Dopo due tentativi si dichiara l'ostacolo e si chiede la consegna manuale del
documento (MB sezione 2.3). Non si ripiega su un aggregatore.

**Il committente chiede più di quanto le fonti reggano**
Si dice cosa le fonti permettono di affermare davvero e si propone la
riformulazione. Non si gonfia una raccomandazione per soddisfare un brief.

**Il testo sfora il formato**
Si torna al PASSO 5 e si toglie una sezione intera, invece di limare ovunque.
Otto iterazioni di taglio uniforme producono un testo peggiore di una sezione in
meno, e consumano il tempo che serviva a scriverla bene.

**Il tema tocca un prodotto del committente**
Si applica il principio 6 di MA. Se il committente è l'azienda che produce o
distribuisce il medicinale, ci si ferma e si segnala.
