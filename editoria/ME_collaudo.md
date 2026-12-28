# ME — COLLAUDO PRE-CONSEGNA
Motore di scrittura scientifica — settore farmacia
Ultima modifica: 28/12/2026 (B15) · Dipendenze: MB, MD, MA · Rilievi R25, R30, R41, R42, R47

---

## PRINCIPIO

Un contenuto formativo difettoso non si annuncia: passa il controllo del
committente, viene erogato, e il problema emerge quando qualcuno lo verifica.
Per questo il collaudo si esegue sempre, anche quando il lavoro sembra pulito, e
soprattutto quando c'è fretta.

**Se un controllo bloccante fallisce, non si consegna.** Si segnala e si
corregge.

---

## CONTROLLI BLOCCANTI

Il fallimento di uno solo di questi impedisce la consegna.

**B1 — Tracciabilità**
Ogni affermazione tecnica porta un `[Fxxx]`.
*Come si verifica*: rilettura mirata alle frasi di raccordo e alle
introduzioni di sezione, dove le affermazioni non marcate si annidano. In un
caso reale il controllo ne ha trovate sette, di cui una priva di qualsiasi fonte.

*Registrazione della casistica* — **R16, aggiunto il 15/08/2026.** B1 non si
chiude con un sì o un no: si scrive nel verdetto **quante** affermazioni non
marcate sono state trovate, **dove** stavano e **quante di esse erano prive di
fonte** e non solo di marcatore. Le due cose sono diverse: un marcatore
dimenticato è un difetto di trascrizione, un'affermazione senza fonte è un
difetto di merito, e solo la seconda avrebbe reso il contenuto indifendibile.

Formula nel verdetto: `B1 — 7 non marcate (5 raccordi, 2 aperture di sezione),
di cui 1 priva di fonte`. Un `B1 superato` senza numeri non dice se il controllo
ha trovato zero o non è stato fatto.

Perché si registra: la casistica dice **dove** il motore perde i marcatori. Finché
sono raccordi e aperture, la correzione sta in MC PASSO 7.2, non qui.

**B2 — Fonti verificate**
Ogni fonte citata ha stato `verificata` o `abstract_verificato`. Nessuna
`da_verificare` o `da_reperire` compare nel deliverable.
*Controllo aggiuntivo sulle `abstract_verificato`*: da queste non deve essere
stato tratto alcun numero specifico, sottogruppo o dettaglio di metodo — solo la
conclusione generale.
*Controllo aggiuntivo sulle citazioni*: autori, rivista e anno di ogni voce di
bibliografia risultano controllati sulla fonte primaria o su PubMed, **mai su un
riferimento indiretto o su uno snippet di ricerca**. È già accaduto che una
review venisse attribuita agli autori sbagliati.

**B3 — Copertura degli obiettivi**
Ogni `OF` è coperto da almeno una sezione del testo scritto — non solo dallo
scheletro — e, per i moduli FAD, da almeno 3 domande del test.

**B4 — Giustificazione delle sezioni**
Ogni sezione è riconducibile a un `OF`. Nessuna sezione orfana.
*Eccezione ammessa nel formato articolo*: una chiusura narrativa non mappata su
alcun obiettivo è ammissibile, purché dichiarata come tale nel verdetto. Nel
formato FAD non lo è.

**B5 — Metodo non millantato**
La parola «GRADE» compare solo dove si riporta il grading di una fonte che lo
possiede, con la citazione. Non compare mai accanto a un giudizio prodotto
internamente.
Lo stesso per «revisione sistematica», «meta-analisi», «consenso di esperti».

**B6 — Dati numerici**
Ogni numero (prevalenza, consumo, percentuale, costo) risale a una fonte
primaria di livello 1 o 2. Nessun dato proveniente da rivista di settore, sito
divulgativo o **indagine commissionata da un'associazione di produttori**
(MB sezione 5.2). Un dato straniero dichiarato come straniero passa il
controllo; un dato italiano di provenienza interessata no.
Dove un numero compare sia in prosa sia in tabella della fonte, è stato preso
dalla tabella.

**B7 — Indipendenza**
Due verifiche distinte, che non vanno confuse:
1. *Verso il committente*: se ha interessi commerciali sul tema, la situazione è
   stata dichiarata e valutata. Nessun contenuto su un medicinale soggetto a
   prescrizione commissionato da chi lo produce o distribuisce.
2. *Verso le fonti*: nessuna fonte con `conflitto_dichiarato = si_concorde`
   regge un'affermazione portante **senza** ancoraggio indipendente o nota nel
   testo (MB sezione 5.4). Il campo si legge sul registro, non a memoria.
   Una fonte `non_dichiarato` **non vale come ancoraggio indipendente**: il
   silenzio della fonte sul conflitto non è una smentita (MB sezione 3).

La seconda verifica sta qui e non fra i controlli di qualità perché è dello
stesso tipo della prima: entrambe riguardano se il lettore può fidarsi di chi
scrive.

**B8 — Completezza del pacchetto**
Tutti gli elementi previsti da MD per il formato di destinazione sono presenti.
Un elemento consegnato con segnaposto espliciti (tipicamente la nota biografica)
conta come presente, purché il segnaposto sia dichiarato nel verdetto.

**B9 — Fedeltà della traduzione**
Per ogni affermazione derivata da fonte in inglese, la forza dell'enunciato
italiano non supera quella dell'originale. Si controllano in particolare:
- i verbi modali (`may`, `might`, `could`) non resi con l'indicativo
- `is associated with` non reso con un nesso causale
- `significant` reso come «statisticamente significativo»
- i limiti dichiarati dagli autori riportati e non omessi

*Come si verifica*: si riapre la fonte per le affermazioni portanti — quelle su
cui poggia una raccomandazione operativa — e si confronta. Non per tutte: per
quelle che, se sbagliate, cambierebbero il comportamento del lettore al banco.

**B10 — Le misure sono state eseguite**
*Controllo aggiunto il 14/08/2026.*

Bloccante è **il fatto di aver misurato**, non il valore che ne esce. Tre
grandezze, tutte calcolate sul testo finito e nessuna stimata:
lunghezza del corpo e ripartizione sostanza/strumentale con `conta.py --battute
--strumentale "titolo"` («nessuna» se non ce ne sono; classificazione delle sezioni di MC PASSO 1.1, convenzione
di MD dichiarata accanto); posizione della prima informazione usabile come battute
dall'inizio ÷ totale.

Il controllo fallisce quando una di queste è dichiarata a stima, o non è stata
calcolata affatto. Un «rientra nel formato» senza numero **non passa B10**.

*Perché è bloccante la misura e non la soglia.* Le tre soglie — 65% di sostanza,
15% per la prima informazione usabile, 15 punti di scostamento dalla stima del
GATE 1 — nascono da un caso solo e non sono tarate su una serie. Stanno quindi in Q9,
e si valuterà se promuoverle dopo tre o quattro lavori.

**B11 — La fonte sostiene la frase** · *R41, aggiunto il 16/12/2026*
B1 verifica che la fonte ci sia, B9 che la traduzione non esageri. B11 verifica
che la frase dica ciò che dice la fonte. Si applica a ogni frase che dipende da
una fonte, anche senza numeri.

*Come si esegue*:
1. `estrai_frasi.py` elenca tutte le frasi del testo finito e segnala quelle con
   cifre, quantità o parole assolute; alle frasi che aprono con un rimando («ne»,
   «ciò», «questi pazienti») antepone la precedente tra parentesi quadre. Una riga si toglie solo se non afferma
   nulla che dipenda da una fonte (scene, giudizi dichiarati come propri,
   raccordi), e si dichiara quante se ne sono tolte;
2. si compilano fonte, pagina, studio e passo. Il passo si prende riaprendo la
   fonte, mai dal testo da controllare, e deve coprire **ogni** parte della
   frase, compresi dose, gruppo e grandezza misurata. Se la stesura ha seguito
   MC 7.2 i passi ci sono già: si controlla che siano completi;
   **Prima di passarli al revisore i passi si controllano sulla fonte** *(27/12/2026)*:
   `python3 controlla_passi.py fonti.csv --id F012 fonte.pdf`. DIVERSO, TAGLIATO e
   ASSENTE si risolvono aprendo la pagina. Senza il PDF il passo è «non controllato», e
   lo è anche la frase che regge. TROVATO dice che il passo esiste, non che è nel
   contesto giusto: quello lo guarda chi ha la fonte. Senza `--id` lo strumento elenca
   le fonti verificate che non hanno alcun passo;
3. l'elenco si giudica con `verificatore_fonti.md` in un ambiente isolato,
   descritto in quel file: una chat nuova dentro un progetto non lo è. Chi ha
   scritto la frase non la giudica;
4. per ogni frase **non coperta** si riapre la fonte. Se il punto c'è, si completa
   il passo e la frase si rigiudica; se non c'è, è un difetto del testo;
5. ogni difetto si corregge, oppure l'autore conferma la frase e scrive perché.
   Un **errore** si conferma solo dopo aver riletto la fonte;
6. le frasi corrette si rigiudicano, solo quelle, finché un giro non produce
   correzioni. Fatto (18/12/2026): la seconda passata ha trovato 2 errori nati
   dalle correzioni della prima.

Formula nel verdetto: `B11 — 34 frasi controllate (6 tolte), 3 da rivedere (1
errore), 2 non coperte: 1 passo completato, 1 difetto; tutte sanate`.
Se la fonte non è disponibile, la frase risulta **non controllata**, non superata.

*Il fatto che lo produce*: nei dossier tirzepatide, già impaginati per la
stampa, un totale di partecipanti era attribuito ai soli trattati e un andamento
era esteso a un parametro che non lo seguiva.
*Il fatto che produce i passi 1, 3 e 4* (17/12/2026): alla prima prova su un
testo reale 5 segnalazioni su 7 erano passi incompleti, non difetti del testo, e
la scelta delle frasi era discrezionale. Nella seconda prova dello stesso giorno
l'estrattore cercava solo cifre e parole assolute e ha mancato 5 frasi su 11, di
cui 3 delle 4 poi contestate: da qui l'elenco completo.
*Affidabilità misurata*: 17 difetti inseriti su 17 (16/12/2026) e 4 su 4
(17/12/2026, versione del 16/12, una esecuzione), con almeno 2 difetti reali
sfuggiti. Versione del 17/12, due esecuzioni su 29 frasi: trovati in entrambe
tutti i 14 errori reali presi dal registro, 1 inserito e 2 passi tagliati;
giudizio uguale in 27 frasi su 29; su 12 frasi corrette, 1 segnalata nella prima e
3 nella seconda. Limiti: frasi riscritte una per una a partire dal registro,
quindi più nette che in un capoverso; isolamento parziale. I ritocchi successivi
(gravità, studio nominato) non sono stati riprovati.
I risultati stanno qui e non nel file del verificatore, che non deve sapere
quanti difetti aspettarsi.
*Cosa non copre*: un passo trascritto male o scelto male. Le fonti portanti le
rilegge l'autore.

**B12 — Coerenza delle cifre** · *R42, aggiunto il 16/12/2026*
Le stesse grandezze coincidono in corpo, riquadri, figure, tabelle, scheda e
negli altri testi della serie. Dove differiscono, il testo dice perché: fonte,
analisi o popolazione diversa. Cifre di analisi diverse non stanno nella stessa
frase senza dichiararlo.

*Come si verifica*, in tre passaggi *(27/12/2026)*. B11 non vede queste differenze,
perché guarda una frase alla volta.
1. `python3 controlla_cifre.py testo1.md testo2.md …` su tutti i testi della serie:
   ogni coppia stampata si risolve (uguale, diversa e spiegata, da correggere).
2. `--termini "…"` sulle voci chiave: ogni farmaco, ogni studio e ogni grandezza
   della scheda operativa. È il passaggio che trova più errori.
3. A mano: le cifre introdotte da «unico», «solo», «nessuno».
Lo strumento propone, non giudica: un elenco vuoto non prova che le cifre siano
giuste.

*Il fatto che lo produce*: un dossier definiva «unica» una scala di apporto
proteico mentre due testi della stessa serie ne citavano una seconda; un altro
univa in una frase due percentuali di analisi diverse dello stesso studio.
Il 27/12/2026, su una serie di testi già collaudati, restavano tre differenze: 13,5% e
16,6% per lo stesso esito, 7 e 14 giorni per lo stesso lassativo, 95 e 97 g per la
stessa giornata. Il primo passaggio ne trova una, il secondo tutte e tre.

**B13 — Controllo tipografico** · *R47, aggiunto il 17/12/2026*
`python3 controlla_tipografia.py testo.md --fonti fonti.csv` sul corpo, prima di
generare il file. Bloccano: un richiamo attaccato a una cifra (T1), che
nell'impaginato si legge come parte del numero; un autore citato per nome senza
una nota sua (T2). Gli elenchi T3, cifre senza richiamo nella frase, e T4,
affermazioni di frequenza («spesso», «quasi sempre») senza richiamo, si valutano:
non sono errori in sé. Fatto per T4 (27/12/2026): la prima bozza dell'articolo su
tirzepatide e semaglutide diceva «vengono spesso confuse» senza fonte né esperienza
dell'autore. Lo strumento non giudica il significato.

T5 elenca prima persona e parlato: contano solo se il registro approvato è impersonale.

*Il fatto che lo produce*: l'articolo sugli IPP, già approvato e passato dal
revisore, stampava «Note 1 e 48.3». Sui cinque articoli scritti fino al
17/12/2026 lo strumento ha trovato 5 richiami attaccati a una cifra; su un testo
con 5 difetti inseriti li ha trovati tutti, senza falsi allarmi.

**B14 — Ricalco** · *aggiunto il 27/12/2026, decisione dell'autore*
`python3 controlla_ricalco.py testo.md …`, in due passate:
1. contro le fonti in italiano (RCP, linee guida, note AIFA). Un brano identico si
   riscrive o si virgoletta con la fonte. Le fonti in inglese lo strumento non le vede;
2. contro i propri testi già offerti, ceduti o in valutazione, tesi e pubblicati compresi. Se il
   diritto è ceduto, i brani si riscrivono; se il testo è solo in valutazione, si dichiara.
*Il fatto che lo produce*: più testi dello stesso autore sullo stesso farmaco ripetono
gli stessi brani, e possono andare a committenti diversi.

**B15 — Omissioni di sicurezza** · *aggiunto il 28/12/2026*
Gli altri controlli giudicano ciò che è scritto. B15 cerca ciò che manca.

*Come si esegue*:
1. **a chi si rivolge il testo** (adulti, bambini, gravidanza)? È dichiarato? Se no, è
   un'omissione;
2. si elencano tutti i consigli: ogni farmaco, integratore, dispositivo o sintomo su cui
   il lettore è invitato a fare qualcosa. Si dichiara quanti sono. Un prodotto solo
   nominato non conta;
3. per ogni consiglio si compila una riga:

| Consiglio | Chi non può | Dose e durata massima | Se il lettore lo segue, che cosa può andare storto | Quando inviare al medico, e con quale urgenza | Autorizzato in Italia per quell'uso, regime di fornitura | Fonte |
|---|---|---|---|---|---|---|

   «Chi non può» comprende età, gravidanza e allattamento, malattie, interazioni. Dose e
   durata si compilano se il testo dà una posologia. «Che cosa può andare storto» guarda
   l'effetto del consiglio riuscito: correggere gli orari di assunzione, per esempio, può
   portare a una dose eccessiva. La colonna sull'autorizzazione vale per i farmaci;
4. le caselle si riempiono partendo dalla **fonte** (RCP, nota AIFA o EMA, linea guida),
   non dal testo né a memoria; poi si guarda se il testo lo dice. La scheda tecnica (RCP)
   in PDF la fornisce l'autore: se manca, la casella è «non controllata», mai «superata»;
5. una casella che la fonte riempie e il testo no è un'**omissione**. «Non pertinente» si
   scrive e si motiva in poche parole;
6. si integra ciò che cambia il comportamento del lettore: controindicazioni, limiti di
   età, dose massima, segni d'allarme. Il resto può rimandare all'RCP. Il testo non deve
   diventare un foglio illustrativo.

In stesura la riga la compila chi scrive (MC 7.2). Al collaudo la tabella si rifà da
capo, in una chat separata: la compila chi non ha scritto il testo.

*Gravità e fonte*: un rilievo **blocca** solo con una fonte primaria aperta. Con una
fonte debole, indiretta o non aperta si scrive «sospetto, da verificare»: la frase si
ferma finché non si apre la fonte, ma non si dichiara l'errore.

Formula nel verdetto: `B15 — adulti, dichiarato; 14 consigli, 14 righe compilate, 3
omissioni gravi sanate, 2 non pertinenti, 1 sospetto da verificare, 0 non controllate`.
Senza numeri il controllo risulta non eseguito. Se il testo non dà consigli:
`B15 — non applicabile, 0 consigli`.

*Il fatto che lo produce*: in un testo ECM di terzi del 2021, 8 rilievi gravi su 11 erano
omissioni e nessuna regola le cercava. In un articolo del motore, 28/12/2026: 14
consigli, 5 omissioni, 2 gravi; le frasi presenti corrispondevano alla scheda. Le
domande su popolazione e su che cosa può andare storto nascono da lì.
*Affidabilità*: non misurata. Chi ha fatto la prova ha scritto anche la regola.

**Punto cieco del revisore** *(27/12/2026)*. Una frase vera può reggere una conclusione
che la fonte non trae: frase per frase risulta tutto sostenuto. Lo controlla l'autore
nella seconda rilettura, solo sui consigli pratici: la fonte arriva fin qui, o ci
arrivo io? Se ci arriva l'autore, lo si scrive in prima persona.

**Nei confronti** si cerca il passo in **tutte** le fonti confrontate. «La scheda di A
segnala X» fa credere che B non lo segnali: se anche B lo dice, si scrive. *Il fatto che
lo produce*: nell'articolo su tirzepatide e semaglutide due frasi vere, su retinopatia e
rene, attribuivano a un solo farmaco un'avvertenza presente in entrambe le schede. Il
revisore le aveva giudicate sostenute; le ha viste la rilettura sui PDF.

---

## CONTROLLI DI QUALITÀ

Il fallimento non blocca la consegna ma va segnalato all'autore.

**Q1 — Verbi degli obiettivi**
Nessun obiettivo usa «conoscere», «comprendere», «essere consapevole».

**Q2 — Attualità dichiarata**
La data di aggiornamento riflette la fonte più recente utilizzata, non la data
di consegna. Se una linea guida o un RCP di riferimento ha più di 5 anni, è
segnalato nel testo.

**Q3 — Applicabilità**
Ogni sezione tecnica si chiude con l'implicazione operativa al banco.

**Q4 — Qualità dei distrattori**
Nel test, nessuna domanda ha distrattori implausibili. Nessun doppio negativo,
nessun trabocchetto.

**Q5 — Misura**
I numeri prodotti da B10 rientrano negli intervalli di MD, **limite operativo
incluso** (MD regola 3). Il limite lo calcola `conta.py --battute --minimo M --tetto N`, con M il minimo di formato e N
il tetto imposto dalla destinazione oppure, se il bersaglio è scelto al GATE 2, il
massimo di formato (R30). Numero di slide e voci
bibliografiche negli intervalli previsti: cinquanta voci su un modulo di due ore
segnalano accumulo, non rigore.
Quando la bibliografia sta **sotto** l'intervallo perché la ricerca era esclusa a
monte, il rilievo si scrive comunque, con il motivo accanto (MB sezione 10). Non
si colma il numero con voci non usate nel testo.

**Q6 — Registro linguistico**
Il lettore è un farmacista laureato: nessuna spiegazione di nozioni di base.

**Q7 — Slide non testuali**
Nessuna slide supera le 6 righe. I titoli affermano, non nominano.

**Q8 — Bibliografia formalmente corretta**
Stile Vancouver, numerazione secondo ordine di prima comparsa nel testo, non
secondo l'ordine degli `id` di registro.

**Q9 — Bilancio di destinazione**
*Controllo aggiunto il 14/08/2026.* Si valutano i numeri prodotti da B10 contro
tre soglie:

| Soglia | Rilievo se |
|---|---|
| Sostanza ≥ 65% del corpo | la quota misurata scende sotto |
| Prima informazione usabile entro il 15% | arriva più tardi |
| Scostamento dalla stima del GATE 1 | supera i 15 punti percentuali |

Il terzo è il più informativo dei tre, e non riguarda solo il testo: uno
scostamento ampio dice che la **classificazione degli obiettivi** al GATE 1 era
sbagliata, e quella diagnosi vale per il lavoro successivo più che per questo.
Va scritta nel verdetto, non solo rilevata.

Rimedi, in ordine: ridurre gli obiettivi strumentali, riscrivere le aperture di
sezione perché aprano sul caso e non sul meccanismo, scindere in due pezzi.

**Q10 — Indice di dispersione**
*Controllo aggiunto il 15/08/2026 (R25). Mai bloccante, per costruzione.*

Misura la piattezza del ritmo. Su un campione di quattro pezzi umani della stessa
testata, il coefficiente di variazione della lunghezza dei capoversi sta fra
**0,52 e 0,72**: la regolarità eccessiva è la firma più riconoscibile di un testo
generato, e nessun altro controllo la intercetta.

I quattro rilievi (CV sotto 0,45, nessun capoverso corto, nessuna frase corta,
escursione stretta fra le frasi) li stampa `conta.py --battute` nella riga Q10; le
soglie stanno nello script.

**Perché non diventerà mai bloccante.** Un indice di dispersione non produce una
voce: intercetta un testo piatto. Un testo che insegue il CV inserendo frasi
brevi a comando è peggiore di un testo regolare e sincero, e renderlo bloccante
produrrebbe esattamente quello. L'irregolarità non si fabbrica, si controlla
(MA sezione 8.3).

Quattro rilievi su quattro significano una cosa sola, e va scritta nel verdetto:
**il testo va riletto ad alta voce da una persona**, che è il controllo che
questo collaudo dichiara di non poter sostituire.

---

## PROCEDURA

1. Si eseguono i controlli in ordine, B prima di Q
2. Si produce un **verdetto sintetico**: quali controlli passano, quali no
3. Per ogni fallimento: cosa manca e dove
4. Se tutti i bloccanti passano, si dichiara la consegna possibile
5. I fallimenti di qualità si elencano come rilievi, lasciando all'autore la
   decisione

**Formato del verdetto**

```
COLLAUDO — [nome del lavoro]
Bloccanti: 15/15 superati
Misure (B10): corpo 11.240 battute (corpo, spazi inclusi, marcatori esclusi)
              sostanza 81% / strumentale 19%
              prima informazione usabile al 2%
Bloccanti (dettaglio): B1 — 7 non marcate (5 raccordi, 2 aperture),
                            di cui 1 priva di fonte, tutte sanate
                       B11 — 34 frasi controllate, 3 da rivedere, 2 non coperte, sanate
                       B12 — 18 cifre ripetute confrontate, 1 corretta
                       B15 — adulti, dichiarato; 14 consigli, 14 righe, 3 omissioni
                            gravi sanate, 0 non controllate
Qualità: 7/10 — rilievi su Q3 (sezione 2.2 senza implicazione operativa),
                Q5 (margine di formato nullo),
                Q9 (scostamento +19 punti dalla stima del GATE 1)
Q10: CV capoversi 0,58 — nessun rilievo
ESITO: consegnabile con rilievi
```

Le misure di B10 si riportano **sempre nel verdetto**, anche quando tutto passa:
rendono confrontabili i lavori fra loro.

Non si scrive un verdetto positivo per controlli non eseguiti. Se un controllo
non è stato possibile, si dichiara come non eseguito, non come superato.

---

## COSA IL COLLAUDO NON FA

Non verifica la correttezza scientifica dei contenuti: quella dipende dalla
qualità delle fonti e dal giudizio dell'autore, e nessuna lista di controllo la
sostituisce. B15 copre una parte sola: ciò che manca, rispetto alla scheda tecnica, nei
consigli che il testo dà. Non dice se il consiglio è quello giusto, e non vede ciò che
manca anche nella fonte o nella casella «non controllata».

Il collaudo verifica che il contenuto sia **tracciabile, coerente con gli
obiettivi e formalmente conforme**. Un contenuto che passa il collaudo può
comunque essere scientificamente debole se le fonti scelte lo sono.

**E non verifica che si legga** (MA principio 8). B10 e Q9 riducono quel divario, ma
non lo chiudono. La lettura di una persona resta il controllo che nessun collaudo
sostituisce.

Questa distinzione va tenuta presente: il collaudo protegge dall'errore
procedurale e, con B15, da alcune omissioni; non dall'errore di merito.
