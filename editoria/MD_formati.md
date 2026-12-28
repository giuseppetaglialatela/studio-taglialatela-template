# MD — FORMATI DI CONSEGNA
Motore di scrittura scientifica — settore farmacia
Ultima modifica: 27/12/2026 (formato 6, controllo cifre fra testi, apertura libera). 18/12/2026 (regole coperte da conta.py tolte, rinvio allo script) · Dipendenze: nessuna (file di dati collegato: `schede_testata.md`) · Rilievi R26, R30, R38, R40, A2, A9, C4

---

## PRINCIPIO

Non si consegna mai solo il testo. Si consegna il pacchetto completo per il
formato di destinazione.

I provider ECM ricevono prosa e devono riconfezionarla nel formato che Agenas
richiede: obiettivi espliciti, target con competenze, metodologia didattica,
test di apprendimento, questionario di qualità. È il loro lavoro più costoso.
Consegnarlo già fatto è ciò che sposta il compenso da collaborazione occasionale
a prestazione professionale.

---

## MISURA DELLA LUNGHEZZA — vale per tutti i formati

*Sezione aggiunta il 14/08/2026. Le misure indicate nei formati qui sotto non
sono interpretabili senza queste tre regole.*

**1. La convenzione di conteggio si dichiara.** Un limite di battute senza
convenzione non è un limite. Convenzione predefinita di questo motore:

> corpo del testo, **spazi inclusi**; marcatori `[Fxxx]` **esclusi**; titolo,
> occhiello e sommario **esclusi**

Va confermata con la testata o il provider al PASSO 0. Se la loro è diversa, il
conteggio si **rifà**: non si converte a stima.

**Lo strumento è nel repository e non si riscrive** *(C4, 23/08/2026).* La
convenzione era dichiarata, lo strumento no: il contatore veniva riscritto da
capo a ogni sessione e ogni riscrittura produceva uno scarto proprio. Sullo
stesso corpo di testo si sono avute tre misure in una settimana — 10.791, 10.639
e 10.581 parole, quasi due punti percentuali — su un formato in cui il limite
operativo distava poco più di cento parole dal totale. Il contatore canonico è
`editoria/conta.py`. **Si scarica e si esegue; non si riscrive a memoria, non si
sostituisce con un conteggio a occhio o con lo strumento di un editor.** Senza
opzioni conta le parole; con `--battute` dà le misure di ME (B10, Q5, Q10). Se per
qualunque ragione si usa un contatore diverso, il numero si dichiara insieme allo
strumento che l'ha prodotto, e i due numeri non si confrontano fra loro.
Corollario già noto: il contatore **non si applica a file concatenati** — le
unità si contano separatamente e si sommano, ma al PASSO 8 il totale si rimisura
per intero.

**2. Il numero si misura sul testo reale**, con `conta.py` (MA principio 8).

**3. Margine minimo del 5% sotto il limite superiore.** La redazione interviene
aggiungendo: sigle sciolte, nomi commerciali fra parentesi, box, didascalie,
occhielli. Il limite di formato va quindi letto come **limite operativo**:

| Formato | Limite dichiarato | Limite operativo |
|---|---|---|
| Articolo per rivista | 12.000 battute | **11.400** |
| Abstract e scheda corso | 800 battute | **760** |
| Nota biografica | 300 battute | **285** |

Un testo consegnato a quattro battute dal limite è un testo che sforerà in
redazione, e il taglio lo farà qualcun altro.

**Su quale numero si calcola il 5%** *(R30, 17/08/2026 — chiude un'ambiguità che
ha prodotto due comportamenti diversi su due pezzi; precisato il 24/08/2026 dopo
un secondo caso in direzione opposta).*

La risposta dipende da **da dove viene il tetto**, e i due casi non si comportano
allo stesso modo.

**(a) Tetto imposto dalla destinazione** — la scheda della testata, il provider o
il committente collocano il massimo più in basso del formato astratto (regola 4).
Il margine si calcola **sul tetto imposto**:

> limite operativo = tetto imposto × 0,95

Esempio: formato 12.000, tetto 11.000 sulla scheda della testata → limite
operativo **10.450**, non 11.400.

**(b) Bersaglio scelto internamente al GATE 2** — nessuno lo ha imposto: è la
somma dei tetti di sezione, scelta da chi compone per ragioni di equilibrio
interno. Il margine si calcola **sul massimo di formato**, non sul bersaglio:

> limite operativo = massimo di formato × 0,95

Esempio: FORMATO 5, massimo 18.000 parole, bersaglio scelto al GATE 2 di 17.000
→ limite operativo **17.100**, non 16.150.

**Perché la differenza.** Il margine non esiste per stare dentro un numero,
esiste perché **la redazione aggiunge**, e aggiunge sul pezzo consegnato
qualunque sia la sua lunghezza. Ciò che si sfora, però, ha conseguenze solo se
qualcuno lo respinge: sforare un tetto imposto è un pezzo fuori specifica,
sforare un bersaglio interno non è nulla. Trattare il bersaglio come un tetto
comprime il testo due volte — una sul bersaglio e una sul margine — e i tagli
che ne seguono cadono per primi sui giudizi a proprio nome e sui risultati
negativi, cioè esattamente le mosse della firma (MA §8). Il margine protegge
quelle: comprimerlo oltre il necessario le mette a rischio invece di difenderle.

**Regola pratica.** Al PASSO 5 si dichiara, accanto al bersaglio, **da dove viene
il tetto**: imposto o scelto. Senza quella riga il limite operativo non è
calcolabile e il GATE 2 non si chiude.

**4. L'intervallo ha anche un fondo.** *(R15, 15/08/2026.)* Il limite inferiore
di un formato non è un suggerimento: un pezzo consegnato molto sotto la media
della testata si presenta come contributo minore e verrà collocato di
conseguenza. Fissato l'intervallo, si dichiara un **bersaglio** — un numero, non
una forbice — e lo si sceglie sulla scheda della testata quando esiste, non
sull'intervallo astratto del formato. Il controllo di metà stesura è in MC PASSO
7.1b.

---

## FORMATO 1 — MODULO FAD / ECM

**Pacchetto di consegna — sette elementi**

| # | Elemento | Misura |
|---|---|---|
| 1 | Testo scientifico completo con riferimenti in linea | 3.000-5.000 parole per 2-4 ore formative |
| 2 | Obiettivi formativi `OF1`-`OF5` | 3-5, verbi osservabili |
| 3 | Set di slide | 40-60 per 2-4 ore |
| 4 | Note del relatore | per ogni slide, 3-6 righe |
| 5 | Test di apprendimento | 15-25 domande |
| 6 | Abstract e scheda corso | 500-800 battute |
| 7 | Bibliografia Vancouver | 20-30 voci |

**Struttura delle slide**
- 1 slide titolo
- 1 slide obiettivi formativi (testuale, gli stessi approvati al passo 1)
- 1 slide indice
- corpo: una slide per concetto, mai più di 6 righe di testo
- 1 slide per sezione con l'implicazione operativa al banco
- 1 slide messaggi chiave (3-5 punti)
- 2-3 slide bibliografia
- 1 slide conflitto di interessi

**Regole per le slide**
Le slide non sono il testo impaginato. Ogni slide ha un solo concetto e un
titolo che afferma qualcosa, non che nomina un argomento: «Le statine vanno
sospese con il pompelmo» e non «Statine e pompelmo».
Il contenuto esteso va nelle note del relatore, non sulla slide.

**Test di apprendimento**
- Scelta multipla, 4 opzioni, una sola corretta
- Ogni domanda mappata a un `OF`: si dichiara la mappatura
- Copertura: almeno 3 domande per obiettivo
- I distrattori devono essere plausibili. Un distrattore assurdo trasforma la
  domanda in un regalo e la rende inutile come verifica
- Nessuna domanda a trabocchetto, nessun doppio negativo
- Soglia di superamento tipica: 75%

**Scheda corso**
Contiene: titolo, abstract, obiettivi formativi, destinatari, durata dichiarata,
metodologia didattica, modalità di verifica, dichiarazione conflitti di
interesse, nome del responsabile scientifico (lo indica il provider).

---

## FORMATO 2 — ARTICOLO PER RIVISTA DI SETTORE

**Pacchetto di consegna — cinque elementi**

| # | Elemento | Misura |
|---|---|---|
| 1 | Testo | 8.000-12.000 battute spazi inclusi (**operativo: 11.400**) |
| 2 | Titolo — **due alternative** + occhiello + sommario | titolo max 70 caratteri |
| 3 | Bibliografia | 8-12 voci |
| 4 | Nota biografica autore | 300 battute (**operativo: 285**) |
| 5 | Dichiarazione di conteggio | convenzione usata + numero misurato |

Sul punto 2: **due alternative di titolo**, non una. La scelta del titolo è
della redazione, e proporne uno solo significa farsela riscrivere senza
controllo. Due titoli plausibili delimitano la direzione entro cui la redazione
sceglierà.

Sul punto 4: se i dati biografici non sono disponibili — ateneo, città, tipo di
esercizio — la nota si consegna con **segnaposto espliciti**, non omessa e non
riempita a verosimiglianza.

**Struttura**
Apertura libera: un dato, una domanda, un caso, il risultato di uno studio. Un solo
divieto, l'inquadramento normativo: il farmacista legge in pausa e, se il primo
paragrafo è normativo, non arriva al secondo.

- Attacco: a scelta, purché dica subito di che cosa si parla (1 paragrafo)
- Perché conta adesso: il dato o la norma nuova (1 paragrafo)
- Corpo: 3-4 sottotitoli
- Chiusura: cosa cambia in pratica

**La prima informazione usabile entro il primo 15%.** Nel formato articolo il
lettore non ha alcun obbligo di arrivare in fondo, a differenza del discente
ECM. Due sezioni di inquadramento prima della prima associazione concreta sono
due sezioni che non verranno lette. Vale il controllo di MC PASSO 1.1.

**Il contesto normativo chiude, non apre.** Se serve — e spesso serve — sta in
fondo, a spiegare *perché* quel problema sfugge. In apertura chiede pazienza
prima di aver dato qualcosa in cambio.

**Quando un articolo non ci sta in un articolo**
Se il bilancio di destinazione al GATE 1 non raggiunge il 65% di sostanza, la
scissione in **due articoli** è la soluzione preferita al taglio: il primo tiene
la sostanza, il secondo raccoglie il materiale strumentale — dove si verifica,
cosa si fa dopo, a chi si segnala — che come pezzo autonomo funziona bene.
Nel caso reale la scissione ha portato la sostanza dal 44% all'81%.

**Riferimenti**
In un articolo di settore i riferimenti in linea appesantiscono. Si usa la nota
numerata a fine testo, ma la tracciabilità interna resta: nel file di lavoro
ogni affermazione mantiene il suo `[Fxxx]`, che si converte in numero alla
consegna.

---

## FORMATO 3 — CAPITOLO DI MANUALE

**Pacchetto di consegna — cinque elementi**

| # | Elemento | Misura |
|---|---|---|
| 1 | Testo | 5.000-8.000 parole |
| 2 | Box operativi | 2-4 per capitolo |
| 3 | Tabelle e figure | con didascalie e fonte |
| 4 | Messaggi chiave | 5-7 punti, in apertura o chiusura |
| 5 | Bibliografia | 30-50 voci |

**Box operativi**: sono ciò che distingue un manuale da un trattato. Checklist,
algoritmi decisionali, tabelle di red flags, schemi di colloquio. È il materiale
che il lettore fotocopia e tiene al banco.

---

## FORMATO 4 — WHITE PAPER SU COMMESSA

**Pacchetto di consegna**

| # | Elemento | Misura |
|---|---|---|
| 1 | Executive summary | 1 pagina |
| 2 | Corpo | 3.000-6.000 parole |
| 3 | Dati e grafici | con fonte esplicita |
| 4 | Raccomandazioni operative | numerate |
| 5 | Bibliografia e metodologia | + dichiarazione di indipendenza |

**Attenzione particolare**: il white paper è il formato dove il rischio di
commistione con gli interessi del committente è massimo. Vale integralmente il
principio 6 di MA. La dichiarazione di indipendenza editoriale e la sezione
metodologica non sono formalità: sono ciò che rende il documento citabile invece
che promozionale.

---

## FORMATO 5 — DISPENSA PER INSEGNAMENTO UNIVERSITARIO

*Formato aggiunto il 15/08/2026 (R26). Nato dal lavoro per un master telematico
di secondo livello, ma è specifica di motore e vale per qualunque committente
accademico.*

**Pacchetto di consegna — sei elementi**

| # | Elemento | Misura |
|---|---|---|
| 1 | Corpo della dispensa, solo testo | 15.000-18.000 parole |
| 2 | Obiettivi formativi `OF1`-`OF5` | 3-5, verbi osservabili |
| 3 | Articolazione in unità didattiche | dichiarata, con il monte ore di ciascuna |
| 4 | Messaggi chiave per unità | 3-5 punti |
| 5 | Test di autovalutazione | 4-6 domande per unità |
| 6 | Bibliografia Vancouver | 40-60 voci |

**Dimensionamento — perché quei numeri**
Il riferimento è il **CFU**: 1 CFU = 25 ore di impegno complessivo dello
studente. Un modulo da **2 CFU = 50 ore**. La cifra che regge il monte ore è
**circa 1.200 parole all'ora su testo tecnico di studio**, venti al minuto: a
quel ritmo 15.000-18.000 parole occupano fra le **12 e le 15 ore effettive**, e
le ore restanti vanno a esercitazioni, autovalutazione e rilettura.

*Perché non 250 parole al minuto (A9, 23/08/2026 — correzione).* Fino a questa
data il paragrafo dichiarava 250 parole al minuto e insieme 12-15 ore, due
grandezze che non stanno insieme: a 250 al minuto quelle stesse parole si leggono
in poco più di un'ora. Le 250 sono la velocità di **lettura corrente**; lo studio
di un testo tecnico da cui si deve essere esaminati non è lettura corrente —
comprende rilettura, annotazione e verifica sulle fonti, ed è un ordine di
grandezza più lento. **La cifra che fa fede è quella oraria**, perché è quella su
cui è costruito il monte ore che si dichiara al committente. Il difetto è emerso
producendo la conversione CFU per una commessa reale, dove il numero doveva
reggere davanti a terzi.

**Il numero si converte, non si trasporta.** Un committente accademico ragiona in
CFU e ore; il motore misura in parole o battute. La conversione si dichiara al
PASSO 0 insieme alla convenzione di conteggio (MA sezione 6): quante ore, quanti
CFU, e quale delle due unità fa fede in caso di scarto. Senza questa riga il
formato non ha limite.

**Solo testo — è un vincolo, non una semplificazione**
Dove il formato non ammette tabelle, figure o box, il materiale che altrove
andrebbe in box operativo deve entrare nella prosa **senza perdere la funzione
di checklist**. Si ottiene con elenchi numerati in linea e con la ripetizione
esplicita della sequenza operativa a chiusura di unità. Non si ottiene
riversando il contenuto del box in un periodo lungo: quello lo rende illeggibile
e non consultabile.

**Prova del lettore, adattata**
Il discente universitario ha l'obbligo di arrivare in fondo che il lettore di
rivista non ha, quindi la soglia del 15% non si applica come tale. Al suo posto:
**il primo esempio clinico applicabile compare entro le prime 900 parole**, e
ogni unità didattica ne contiene almeno uno. Una dispensa che inquadra per
tremila parole prima di mostrare un caso è formalmente conforme e non viene
studiata: viene sfogliata prima dell'esame.

**Bilancio di destinazione**: vale la soglia del 65% di sostanza (MC PASSO 1.1),
misurata per unità didattica e non solo sul totale. Una singola unità
interamente di inquadramento non si compensa con le altre.

**Diritti sul materiale preesistente**
Se la dispensa riusa testo già ceduto allo stesso committente o ad altri, si
verifica **prima della stesura** se la cessione era di diritti o di licenza
d'uso. È una verifica che costa una domanda e che, fatta dopo, costa la
riscrittura.

---

## FORMATO 6 — DOSSIER E MONOGRAFIA

*Aggiunto il 27/12/2026. Fatto: più dossier e una monografia della stessa serie scritti
a dicembre 2026 in un formato che questo modulo non descriveva. Le misure sono quelle
di quei testi, contate sul PDF intero, bibliografia compresa: vanno rifatte con
`conta.py` sul prossimo lavoro.*

| # | Elemento | Dossier | Monografia |
|---|---|---|---|
| 1 | Testo | 6.500-9.000 parole, 15-18 pagine | circa 19.000 parole, 45 pagine |
| 2 | Struttura | 5-9 sezioni | 11 capitoli, indice, glossario |
| 3 | Sintesi per la pratica | un riquadro per sezione | punti chiave per capitolo |
| 4 | Figure e tabelle | 2-5 figure, con fonte in didascalia | come il dossier |
| 5 | Limiti | sezione «Che cosa non sappiamo ancora» | nei capitoli |
| 6 | Bibliografia | 12-23 voci, con finanziamenti e conflitti | circa 60 voci, conflitti in fondo |
| 7 | Scheda operativa | una pagina, in chiusura | una pagina, più schede di lavoro |

- Nota per il lettore in apertura: destinatari, data delle prove, che cosa resta al
  medico, conflitto di interessi dell'autore.
- Ciò che non viene da una fonte è segnalato come **proposta del testo**, anche nella
  scheda operativa.
- Test di verifica facoltativo; obbligatorio se il testo può diventare un corso
  (regole del FORMATO 1).
- **Serie di testi sullo stesso tema**: prima della consegna B12 si esegue su tutti i
  testi insieme, scheda operativa compresa. Una correzione si riporta in ogni testo che
  contiene quel dato.
- Se il testo nasce da una tesi non ancora discussa, l'ok del relatore si chiede prima
  di offrirlo.
- Se un'azienda farmaceutica acquista il testo per darlo ai medici, diventa materiale
  informativo da notificare all'AIFA (D&R 119-120): lo si chiarisce nel contratto.

---

## SCHEDE DI TESTATA — regole di compilazione

*Sezione aggiunta il 15/08/2026 (R19, R21, R23). Il file di dati è
`schede_testata.md` e sta a questo modulo come `fonti.csv` sta a MB: qui le
regole, là le testate misurate.*

**A che serve.** Un formato dice quanto è lungo un articolo di rivista in
generale. Una scheda di testata dice come scrive **quella** rivista: dove si
colloca la media reale, quale apparato di riferimenti è d'uso, se c'è un tetto
redazionale o soltanto un'abitudine. Senza scheda, il bersaglio del PASSO 5 si
sceglie sull'intervallo astratto del formato, che è il modo più rapido per
consegnare un pezzo fuori misura in entrambi i sensi.

I pezzi letti per compilare una scheda sono **modelli di forma, non fonti**: non
ricevono `id`, non entrano in `fonti.csv`, non entrano in bibliografia
(MB sezione 11).

### Campione minimo — R21

**Otto pezzi**, e la ripartizione per firma si dichiara **accanto a ogni media**,
mai la media da sola.

**Quando si compila una scheda piena — R40, 19/08/2026.** È l'unica parte del
motore che costa ore e si ripete per ogni testata. Si compila per intero solo
dove il lavoro è ricorrente e l'investimento si ammortizza su più consegne.
Per una testata che si sta **sondando** — un pitch, un primo pezzo di prova —
basta una stima operativa su due o tre pezzi, **dichiarata come stima** nella
scheda e nel pacchetto. Una stima dichiarata è utilizzabile; una stima presentata
come misura no.

Il fatto che ha prodotto la regola: su un campione precedente, l'apparato di
riferimenti numerati, il capoverso breve e la frase corta erano stati letti come
convenzione di testata. Esteso il campione a otto pezzi e cinque firme, sono
risultati **la firma di un singolo autore**: zero riferimenti numerati in tutte e
cinque le altre firme. Una media su un campione a firma unica descrive un autore
e viene scambiata per una politica redazionale — e su quella lettura si sarebbe
imitato un collaboratore invece di posizionarsi sulla testata.

Una scheda riporta quindi sempre: **media, mediana, minimo, massimo, deviazione
standard e numero di firme distinte.** Una media senza dispersione non dice se
esiste un tetto redazionale o soltanto un'abitudine.

Se la testata ha rubriche eterogenee, la scheda dichiara **quali rubriche copre**
e le altre restano scoperte: il campione non si estende per analogia.

### Convenzione di misura — R23

La scheda **dichiara** come tratta, e non lo lascia desumere:

| Elemento | Va dichiarato |
|---|---|
| Titoli di sezione | dentro o fuori il conteggio primario |
| Capoverso d'apertura in posizione di sommario | dentro o fuori |
| Titolo, occhiello, firma, bibliografia | dentro o fuori |
| Fedeltà della trascrizione | scarto stimato per pezzo |

Perché è obbligatorio: su un campione reale l'ambiguità su questi due soli punti
valeva fino a **245 battute** (titoli di sezione) e **830 battute** (capoverso
d'apertura) su pezzi da 7.000-14.000. Un numero misurato con una convenzione non
scritta **non è recuperabile a posteriori**: la trascrizione di lavoro non si
conserva, e rifare la misura costa quanto la prima volta.

Se una parte del campione è stata misurata prima che la convenzione fosse
fissata, lo si dichiara con l'errore massimo che ne deriva, invece di uniformare
i numeri all'apparenza.

### Cosa NON sta in una scheda

La **firma dello Studio** non sta qui: è la stessa per ogni testata e sta in MA
sezione 8. Nella scheda resta soltanto la riga che dice **come quella firma si
adatta a quella testata** — quanto spazio c'è, che cosa nessuno degli autori
campionati fa. Finché una regola sta in due posti, diverge in silenzio.

### Metodo di misura, da replicare identico

Si trascrive il corpo in un file di lavoro con marcatori di struttura
(`§ATTACCO`, `§SEZn|titolo`, `§SOMM`, `§BOX`, `§ELENCO`) e si conta in Python,
mai a occhio (MA principio 8). Il file di lavoro **non si consegna e non si
presenta**: è materiale altrui, e serve solo alla misura.

---

## ELEMENTI COMUNI A TUTTI I FORMATI

**Dichiarazione conflitti di interesse**
Sempre presente, anche quando è «nessun conflitto da dichiarare».
Distinta dal conflitto degli autori delle **fonti** citate, che si tratta
secondo MB sezione 5.4 e, quando serve, si dichiara in nota nel testo.

**Data di aggiornamento del contenuto**
La data della fonte più recente utilizzata, non la data di consegna. Se le linee
guida di riferimento sono del 2022, il contenuto è aggiornato al 2022.
Una fonte di livello 1 più vecchia di cinque anni si segnala nel testo, anche
quando è l'unica disponibile.

**Dichiarazione di conteggio**
Insieme al testo si consegna il numero misurato e la convenzione usata. Costa
una riga e previene la contestazione più frequente in redazione.

**Riservatezza del metodo — R38, 19/08/2026**
Il pacchetto che esce dallo Studio non nomina mai i moduli, le regole numerate
né i controlli interni. Vale in particolare per le **note redazionali**, che sono
l'elemento del pacchetto scritto per essere letto dal committente e che è quindi
il punto in cui il metodo esce senza che ce ne si accorga: una nota che cita
«R23» o «§5 della scheda» dice al committente come lavora il motore e non gli
dice nulla di utile.

Si riscrive per contenuto, non per etichetta: non «convenzione R23», ma la
convenzione esplicitata in una riga; non «rilievo Q5», ma il rilievo detto per
quello che è. Ciò che va comunicato è sempre comunicabile senza il nome interno.

Quando serve nominare il metodo in blocco — nelle premesse di un preventivo o
in una nota metodologica — si usa una formula unica: **protocollo di validazione
scientifica dello Studio**.

*Il fatto che ha prodotto la regola*: l'articolo 2 di T2 è arrivato al v4 con
tre riferimenti interni nelle note redazionali destinate alla redazione della
testata. Il difetto è stato trovato prima dell'invio, ma era già a pacchetto.

**Nome file**
`[Tema]_[Formato]_[Committente]_v[N].docx`
Esempio: `Interazioni_FAD_Committente_v1.docx`
Il versionamento è nel nome, non nella data di modifica.

**Formato di consegna**
Word per testi e schede, PowerPoint per le slide, salvo diversa richiesta del
committente. Se il committente ha un template proprio, il suo template prevale
su qualsiasi scelta di formato qui descritta.
