# M6 — ESTRAZIONE ALIMENTI

Modulo operativo. Si carica quando si amplia il database alimenti: un piano
richiede una voce che non esiste ancora, oppure va chiuso un gap dichiarato.
Dipende da **M1 (Motore di calcolo)**: schema CSV, gerarchia fonti, gap.csv,
verifica di derivazione USDA e chiave API stanno lì, non qui.

Rimandi:
- gerarchia fonti, schema congelato, gap.csv, controllo derivazione USDA → **M1**
- regole pesi e formati confezione → **M0** (ripetute per intero in **M2**)

Non si amplia il database durante la composizione di un piano senza dichiararlo:
ogni riga aggiunta cambia i checksum e obbliga a rieseguire collaudo e
regressione (passo 8).

In caso di divergenza tra questo modulo e il Protocollo_Estrazione_Alimenti.docx
su Drive, vale questo modulo (nucleo M0, principio 6).

---

## 1. I NOVE PASSI

**1. Spoglia il piano.** Elenca ogni ingrediente con grammatura. Distingui gli
ingredienti reali dei piatti dalle voci presenti solo nelle tabelle di
equivalenza: queste hanno priorità più bassa.

**2. Chiedi le specifiche ambigue PRIMA di cercare**, in un'unica domanda
multipla: ingredienti senza grammatura, categorie generiche ("frutta fresca",
"verdura a foglia", "pesce bianco"), varianti grasse (yogurt/latte magro o
intero), frutta secca generica. È il passo che fa risparmiare più tempo.

**3. Chiedi la regola crudo/cotto per quel piano.** Non darla per scontata
(→ M2, regole pesi).

**4. Cerca PRIMA nella cache locale.** La cache delle risposte API BDA-IEO
(`cache.zip`, 1.109 alimenti JSON con fonte citata per ogni valore) sta su
GitHub nella cartella `motore-calcolo`, insieme a `BDA_alimenti.xlsx`.
Scaricala accanto ai moduli e interrogala in blocco:

```
python3 cerca_cache.py ricerca "nome1" "nome2" "nome3"
python3 cerca_cache.py ricerca --file nomi.txt
python3 cerca_cache.py estrai <idFood>
```

Una sola ricerca su tutti i nomi: evita una ricerca web per alimento, che è
lenta e fragile. `estrai` applica già le regole del passo 6 su tracce e dati
assenti.

Cerca anche i **sinonimi**: "kefir" non dà risultati e "latte fermentato"
nemmeno, ma "cornetto" trova CORNETTO O BRIOCHE e "caffè" trova undici voci. Un
nome non trovato al primo tentativo non significa che l'alimento non ci sia.

**5. CREA dalla cache locale, non dal sito.** CREA è il livello 1 (kcal, macro, fibra,
minerali) e va consultata per OGNI alimento nuovo, in coppia con la cache BDA-IEO del passo
4. `crea_cache.zip` (832 schede, stessa cartella `motore-calcolo`) si interroga con
`python3 cerca_crea.py ricerca "nome"` e `python3 cerca_crea.py estrai <codice>`: riporta i
valori con il codice di origine, segnala campi assenti, tracce, valori imputati e parte
edibile. Il fetch delle pagine del sito non è più il percorso normale: passa da un
riassunto di modello, non da una copia, e il 01/10/2026 il confronto con la cache ha
trovato 7 kcal del database diverse dalla scheda. Resta solo per una scheda che manca dalla
cache (ricerca web per il link, poi fetch; i valori vanno riletti due volte).

**6. Estrai e gestisci i casi speciali.**

| Caso | Cosa scrivere |
|---|---|
| `tr` (traccia) | il valore di soglia (`vltraccia`, BDA-IEO), **non** zero. La cache CREA non porta la soglia: `estrai` segnala la traccia, il valore si decide |
| campo assente | scendi al livello successivo della gerarchia, fino a USDA compreso; solo se manca ovunque lascia 0 **e aggiungi una riga a gap.csv** con il motivo |
| zero biologico reale | 0 senza segnalazione (es. B12 in un vegetale) |

Non basta segnalare un dato mancante a voce: se non è in `gap.csv`, il motore
non lo sa e lo somma come zero reale.

La differenza tra dato mancante e zero reale è la più importante di tutto il
protocollo: confonderli produce falsi allarmi di carenza. È già successo due
volte — la vitamina D delle sardine (5,8% LARN apparente su una giornata che ne
conteneva sette volte tanto) e il magnesio del cornetto lasciato a zero
fermandosi a CREA, quando BDA-IEO lo pubblica a 73 mg/100 g: il 21% del LARN
giornaliero invisibile, nella direzione che fa inseguire un deficit inesistente.

Anche USDA può presentare uno zero che è un'assunzione e non una misura: la
verifica di derivazione (`foodNutrientDerivation`, codici Z / NC / dataPoints 0)
è obbligatoria ed è descritta in **M1**.

Quando due fonti indipendenti concordano su uno zero **esplicito** (non un
silenzio, non "tr"), trattalo come zero reale e non dichiararlo in gap.csv: due
fonti che tacciono insieme non è la stessa cosa di due fonti che misurano e
concordano.

**7. Scrivi le righe con la fonte tracciata.** Il campo `fonte` dice da dove
viene ciascun dato (es. `CREA+BDA-IEO`, `CREA+BDA-IEO(proxy)+USDA`). Se usi una
voce generica al posto di quella specifica, marcala come proxy e dichiarala.

- **`codice_fonte`:** codice CREA e id BDA-IEO separati da `+` (es. `135030+1604`), come
  nelle righe già presenti; per USDA si aggiunge l'`fdcId`; per l'eccezione INSA
  (M1 sezione 4) si aggiunge `INSA<cod>` (es. `122800+INSA882`).
- **Un alimento = una riga.** Prima di aggiungere, controlla che non esista già
  sotto un altro nome (sarda/sardina): due righe per lo stesso alimento non sono
  un duplicato di `food_id`, quindi nessun controllo automatico le vede, e chi
  compone un piano può prendere quella sbagliata.
- **Lipidi (dal 31/10/2026).** Ogni voce nuova di `alimenti.csv` ha la sua riga in
  `lipidi.csv` (saturi, mono, poli, EPA, DHA, colesterolo, con fonte, codice, origine e
  metodo; M1 sezione 5) dalla stessa scheda BDA-IEO usata per la voce; se la scheda ha
  grassi diversi da quelli di `alimenti.csv`, acidi grassi in proporzione ai grassi, metodo
  scritto nella riga. Un valore che la fonte non dà resta vuoto e va in `gap.csv` (EPA/DHA
  assenti: zero biologico solo per i vegetali). Prima di accettare una scheda controlla la
  quota dei saturi sui grassi contro quella degli alimenti della stessa categoria: la
  scheda BDA della mozzarella di bufala (4,9 g su 24,4) è incoerente e non è stata usata
  (acidi grassi in proporzione dalla mozzarella di vacca, decisione del 04/11/2026).
  Senza riga in `lipidi.csv` e senza gap il controllo 12 del collaudo si ferma.
- **Mai food_id inventati** (999xxx) né valori "di convenzione": ogni riga deve
  avere `codice_fonte` e `data_verifica` compilabili. Se non lo sono, l'alimento
  non entra — si usa un proxy dichiarato oppure si esclude.

**8. Chiudi il ciclo tecnico.** In quest'ordine:

```
python3 cerca_crea.py verifica   # kcal, macro e fibra delle righe CREA = cache
# aggiorna EXPECTED_ALIMENTI_COUNT in collaudo.py
python3 tabella_alimenti.py --genera-pagina
python3 collaudo.py --genera-checksums
python3 collaudo.py
python3 regressione.py
```

Se il numero di alimenti caricati non è quello atteso, è un errore di formato
nel CSV.

**9. Riporta quattro cose:** quanti alimenti aggiunti e quali; quali non trovati
e perché; quali flag e se sono reali o falsi positivi noti (un'anomalia Atwater nuova
ferma il collaudo, controllo 9, che guarda l'intero database: esclusa la trascrizione
errata, l'alimento va in `coerenza.ATWATER_FALSI_POSITIVI_NOTI` con il suo scarto, poi di
nuovo `--genera-checksums` e collaudo); quali righe sono
state aggiunte a gap.csv. Poi salva con un commit (M1, sezione 1, «Come si salva una
modifica»): `alimenti.csv`, `collaudo.py` (conteggio atteso), `nomi_paziente.csv`,
`ruoli_alimenti.csv`, `lipidi.csv` (e `gap.csv` se serve), `TABELLA_ALIMENTI.md`, `coerenza.py` se è cambiato
l'elenco dei falsi positivi, e
`SHA256SUMS` vanno nello STESSO commit, altrimenti il collaudo
fallisce alla sessione dopo.

---

## 2. COSA NON ENTRA NEL DATABASE

- **Prodotti di marca** — se esiste una voce generica equivalente si usa quella,
  altrimenti si esclude.
- **Integratori** (whey, proteine in polvere, formulazioni): non sono alimenti e
  nessuna delle tre fonti li censisce. Il loro apporto si dichiara a parte nel
  piano, non si trasforma in una riga del database.
- **Preparazioni composte e ricette non censite** (hamburger confezionati, misti
  in busta, muesli): sono assemblaggi. Da non confondere con le preparazioni che
  CREA pubblica con un codice proprio (pane, cornetti, pasta all'uovo): quelle
  sono dati di livello 1 a pieno titolo.
- **Alimenti non censiti da nessuna delle tre fonti**: si segnala e si propone il
  proxy più vicino, ma non si inventa la riga.
- **Valori da etichetta commerciale**: non sono una fonte della gerarchia. Un
  cartellino nutrizionale UE dichiara solo energia, grassi, saturi, carboidrati,
  zuccheri, proteine e sale — 4 delle 13 colonne nutrizionali dello schema — e
  lascerebbe 9 campi a zero, tra cui il calcio su un latticino. L'uso legittimo
  della foto di una confezione (formato in grammi, variante del prodotto) è in
  **M2**. Su richiesta esplicita del nutrizionista una voce da etichetta può servire a
  un singolo piano, ma resta fuori dal database (M1, sezione 4).

---

## 3. CRITERIO DI AMPLIAMENTO

"Key Foods": un alimento si aggiunge solo quando un piano reale lo richiede e
non è già presente. Oltre le 150 voci solo su richiesta esplicita del
nutrizionista.

Per la libreria degli accoppiamenti (`moduli_pasto.csv`, `moduli_colazione.csv`)
il criterio è diverso, per decisione del 21/10/2026: si estraggono TUTTI i pasti
dei piani fatti, e un blocco entra se il suo nucleo (alimenti portanti, esclusi
verdura, frutta e condimenti) non c'è già. Il vecchio tetto di 20-30 blocchi è
superato. Dettaglio in M1, sezione 5.

---

## 4. PIANI GIÀ SPOGLIATI — non rifarli

P01 · P02 · P03 (piano + nuove alternative) ·
P04 · P05 · P06 · P07 ·
P08 (da cui le voci di pesce/molluschi del 27/07) · P09
(01/10/2026, prova di conversione di una dieta esterna: mais in scatola, burro d'arachidi,
farina d'avena, latte scremato, fette biscottate, fuso di pollo, filetto di manzo, yogurt
greco 0%).

Da questi piani sono già stati estratti anche i blocchi pasto riutilizzabili
confluiti in `moduli_pasto.csv`.

**21/10/2026** — P10 · P11 · P12, più di nuovo P03
(piano + nuove alternative) per la libreria degli accoppiamenti: tutte le voci dei
tre piani attivi erano già in database (nessun alimento aggiunto). Blocchi nuovi:
M25-M76 e C01-C22. Dai CSV su Drive, nello stesso giorno: P05 (piano v11),
P13 (piano v8), P14 (piano v2, approvato ad agosto): M77-M105 e
C23-C43. Escluso P15: il suo file di calcoli dichiara l'approvazione non
ancora registrata. Esclusi i modelli per patologia di `Modelli_Dieta`: non sono
piani approvati. Convenzioni usate per P03, che non dava sempre grammi
precisi: 1 uovo = 52 g, 1 albume = 35 g, limite inferiore degli intervalli, peso di
gruppo sulla prima verdura nominata, primo alimento nelle alternative «o»; esclusi
i blocchi con hamburger, primo sale e trippa.

**23/10/2026** — dal primo piano reale con il nuovo flusso (approvato il 23/10, solo
`food_id` e grammi): M130 panino con
prosciutto crudo, mozzarella e pomodoro · M131 sardine con peperoni e pane di segale.
Non entrati perché il nucleo c'è già: panino con pollo e verdure grigliate (= M86, pollo e
pane), spuntino yogurt greco 0% e banana (= C32) e panino con bresaola, pomodoro e
parmigiano (= M67, che differisce solo per il pane di segale: un pane diverso non fa un
blocco nuovo). Con il macinato magro (sezione 8) i
blocchi con hamburger di P03 esclusi sopra sarebbero ricostruibili, ma servono i
grammi dal piano originale.

**21/10/2026 sera** — dai PDF allegati: P01 (v2 salmone) · P06 (v5) · P07
(v2) · P04. Blocchi nuovi M106-M129 e C44-C56. P13 (PDF v8) era già tutto
in libreria. Aggiunti al database, su decisione del nutrizionista, gli ingredienti che
impedivano di inserire tre pasti: crema di nocciole e cacao (CREA 203500, usata anche per la
variante «fondente 70%+», proxy), pangrattato (CREA 000570, usato anche per il pangrattato
integrale, proxy con fibra sottostimata), semi di lino (BDA-IEO 9600_1 + magnesio USDA
169414, derivazione analitica). Restano esclusi, per la sezione 2: la minestra di cereali e
legumi in busta e i cereali precotti con condimento in vasetto di P04; esclusi
anche gli spuntini di sola frutta (nessun accoppiamento da registrare). Convenzioni nuove,
oltre a quelle di P03: per P01 valgono le scelte del calcolo approvato (caso golden
01-02: pomodoro 90 g di pomodori da insalata, frutta fresca = mele, frutta secca = mandorle,
yogurt bianco = parzialmente scremato, olive = verdi); frutto a unità = porzione di
`scambi_frutta.csv` (1 mela 150 g, 1 pera 160 g, 1 kiwi 140 g); 1 galletta di riso = 8 g;
1 cucchiaino di semi di lino = 2 g (porzione standard BDA-IEO); sgombro al naturale in
scatola = sgombro fresco (proxy, come in M78); nasello e pesce bianco = merluzzo; yogurt
greco magro = greco 0%; yogurt magro = bianco magro; latte scremato senza lattosio = latte
scremato; insalata generica = lattuga; aromi senza grammatura omessi.

---

## 5. CERCATI E NON TROVATI — non riprovare

primo sale (dal 11/11/2026 proxy dichiarato, sezione 12) · pomodori piccadilly (22/11/2026, sezione 15) · muesli · misto cereali e legumi precotti in busta · condimento
verdure Saclà · hamburger di tacchino confezionato.

**Kefir** — cercato su tutte e tre le fonti il 28/07/2026, anche come "latte
fermentato". CREA e BDA-IEO non lo hanno; USDA ha solo prodotti di marca
(LIFEWAY, lowfat), fortificati con vitamina D per l'arricchimento obbligatorio
statunitense e quindi non trasferibili. SmartFood-IEO dichiara la composizione
del kefir paragonabile a quella dello yogurt: usare come **proxy dichiarato** lo
yogurt di latte intero (kefir intero) o parzialmente scremato (kefir magro), già
in database, senza creare una riga nuova.

**Cercati su USDA e non risolti** (non riprovare senza una fonte nuova) —
vitamina D di: orata (USDA non ha *Sparus aurata*, solo generici commerciali) ·
latte parzialmente scremato (né CREA né BDA-IEO la pubblicano; il dato USDA viene
da fortificazione — vedi M1). La sardina fresca è stata risolta il 01/10/2026 con
la tabella portoghese INSA (eccezione dichiarata, M1 sezione 4): la stessa tabella
ha anche orata cruda e latte parzialmente scremato, candidati per chiudere i
rispettivi gap, sempre su decisione del nutrizionista.

**Polvere proteica (whey)** — cercata il 04/10/2026, non inserita. Assente da CREA
e da BDA-IEO. La voce USDA 173180 «Beverages, Protein powder whey based» ha tutti e
tredici i valori con derivazione LC (etichetta) o FLC (formulazione stimata) e
dataPoints 0: nessun dato analitico. Gli integratori sono comunque esclusi (sezione 2).
Non riprovare. Conseguenza: un piano che contiene il food_id 173180 non è calcolabile.
Alternativa già calcolata per uno spuntino proteico senza integratore: yogurt greco 0%
250 g + banana 110 g + mandorle 5 g = 234,8 kcal, 24,9 g proteine, 297 mg calcio.

**Esclusi per scelta del nutrizionista** (non riproporre): trippa.

---

## 6. PROXY DICHIARATI — 28/07/2026

Restano scritti qui perché siano verificabili in seguito.

**Da cache BDA-IEO**
- Vitello filetto crudo (`folati_ug`, `vitamina_b12_ug`): la cache non ha il
  taglio "filetto", usato "vitello 4 mesi, carne magra" generico. Fonte marcata
  `CREA+BDA-IEO(proxy)+USDA`.

**Da USDA, blocco magnesio** — sei valori da match non univoco:
- cipolline (proxy su cipolla generica cruda)
- lattuga (media generica, non iceberg né romana)
- olive nere (voce USDA "ripe canned" stile californiano, composizione diversa
  dall'oliva nera mediterranea)
- peperoni dolci (varietà rossa come rappresentativa)
- pomodori pelati (proxy su "crushed canned")
- zucca gialla (proxy su butternut)

**Audit ancora da fare**: i 35 valori di magnesio scritti il 28/07/2026 sono
stati presi prima che la verifica di derivazione diventasse regola. Essendo
tutti non-zero, la trappola dello "zero assunto" non li riguarda, ma alcuni
potrebbero essere imputati anziché analitici: una passata di controllo sui loro
`fdcId` resta da fare.

**Fave secche cotte** — caso a parte: minerali e folati presi dalla voce BDA
delle fave *crude* (proxy), quindi probabilmente **sovrastimati**, non
sottostimati. Non usarle come fonte portante di ferro o folati.

---

## 7. PROXY E DATI DEBOLI — 01/10/2026

Dal piano P09. Restano scritti qui perché siano verificabili in seguito.

- **Filetto di manzo (101170):** la dieta originale diceva «Scottona»; usata la scheda CREA
  «Bovino adulto o vitellone, filetto, crudo» come proxy (fonte marcata `proxy scottona`).
- **Burro d'arachidi (009010):** CREA riporta magnesio 18 mg, BDA-IEO 180 mg. Entrambe
  citano McCance & Widdowson (BDA riporta il nome originale «Peanuts butter, smooth»).
  Il 180 è confermato da CREA arachidi tostate (175, analitico), USDA (168 su 18 campioni,
  193 su 8) e INSA arachidi (160-180): il 18 di CREA è un errore di trascrizione della sua
  stessa fonte. Scritto 180 da BDA-IEO, confermato il 01/10/2026.
- **Sardine (122800):** micronutrienti passati a INSA 882 «Sardinha gorda crua» il
  01/10/2026 (decisione del nutrizionista; motivazione e valori in M1 sezione 8).
  Metodo che l'ha fatto emergere: confronto della stessa voce tra fonti diverse con
  segnalazione degli scarti di almeno 3 volte. Limite: CREA e BDA-IEO non sono
  indipendenti per molti alimenti italiani (valori identici), quindi il loro accordo
  prova meno dell'accordo con USDA o INSA.
- **Fuso di pollo senza pelle (106410):** parte edibile 66%: il peso nel piano va espresso
  senza osso. La variante con pelle (106400, 125 kcal) esiste in cache ma non è nel
  database: nessun piano la richiede.
- **Yogurt greco 0% (150030):** macro da CREA; CREA non pubblica i minerali. Calcio, ferro,
  zinco, magnesio e B12 da USDA Foundation 330137 (analitici, 18 campioni; B12 9). Vitamina D
  0 da USDA (analitica, 1 campione: debole). Folati 7 µg da USDA SR Legacy 170894
  (derivazione DA, 0 campioni) e vitamina C 0 (label claim, 1 campione): **dati deboli**.
  Formato confezione confermato a vasetto da 150 g (prima 125|150|170 copiato da 8053).
- **Mais dolce in scatola (000070):** nessun formato di confezione registrato in
  `formati_confezione.csv` (da confermare prima dell'uso nei piani).
- **Ravanelli (005670) e fuso con pelle (106400):** presenti in cache CREA, non aggiunti
  (criterio Key Foods: nessun piano li richiede).

## 8. MACINATO DI MANZO — 23/10/2026

Dal primo piano reale (decisione 3: ingredienti mancanti si aggiungono). Né CREA né
BDA-IEO hanno macinato o hamburger crudi (CREA ha solo hamburger da fast food cotti, es.
119050: inutilizzabili con la regola dei pesi a crudo); USDA sì (per quota di grasso), ma la gerarchia
esclude le kcal USDA. Decisione del nutrizionista: **una sola voce magra**, e nei piani si
specifica il macinato magro.

- **Macinato di manzo magro (101120):** kcal, macro e minerali da CREA «Bovino adulto o
  vitellone, tagli anteriori, crudo» (145 kcal, 7,0 g di grassi), da cui in macelleria si
  fa di solito il macinato (fonte marcata `proxy macinato`). Vitamina D, folati e B12 da
  BDA-IEO 8522 «vitellone, tagli di carne semigrassa», calcolata da un insieme di tagli
  che comprende gli anteriori (`proxy semigrassa`); scartate 8661 e 8664 (folati 50 µg,
  fuori linea con le altre voci bovine) e 8520 (magro senza grasso visibile).
- **Hamburger:** si compone con questa voce, con il nome del piatto che dice «di macinato
  magro». Un hamburger da banco ha il 15-20% di grassi e non c'è una voce che lo
  rappresenti: con la voce magra un hamburger qualsiasi è sottostimato di circa 70-110 kcal
  ogni 100 g (USDA 85/15 e 80/20 crudi: 215 e 254 kcal, contro 145). Per questo il piano deve dire
  «magro», e il paziente comprarlo magro.
- **Con la pasta:** ammesso (decisione del 23/10/2026). 101120 resta FUORI dalla regola
  A05 di `accoppiamenti_vietati.csv` («carne rossa o maiale con la pasta»), che vieta
  invece vitellone, filetto, vitello e maiale: non è una svista da correggere per
  coerenza.

## 9. VERDURE DI STAGIONE — 28/10/2026

Ampliamento su richiesta esplicita del nutrizionista (oltre le 150 voci): 15 verdure
autunno-invernali, pesi a crudo e netti della parte edibile (nota «pulite» in
`nomi_paziente.csv`). CREA per kcal, macro, fibra e i minerali che pubblica; BDA-IEO per
folati e zinco mancanti; magnesio da USDA (derivazione controllata, nessuno zero presunto).
Catalogna (100171_1) e songino (19072_1) non sono in CREA: tutto da BDA-IEO, magnesio USDA.

Decisioni del nutrizionista:
- **Zinco del cavolo broccolo verde ramoso (005180):** 0,6 mg da BDA 314_1 invece di 2,35 di
  CREA (origine B, metodica non dichiarata), fuori linea di 4-6 volte con BDA e con USDA
  170379 (0,41 su 33 campioni).
- **Folati della cicoria di campo (005240) e da taglio (005230):** 110 µg da USDA 169992
  «chicory greens» (proxy, dato debole: 0 campioni). BDA 319_1 e 320_1 (16 e 12 µg) citano
  Holland 1991, dove «chicory» è la cicoria belga (witloof, 14 µg): specie sbagliata.
- **Esclusi:** cavolo nero (assente da CREA e BDA, USDA non può dare le kcal), puntarelle
  (assenti ovunque), topinambur (CREA solo bollito), pinoli e pesto (il pesto è un sugo
  pronto: eventuali valori da etichetta solo con l'eccezione per singolo piano, M1 sez. 4,
  mai in `alimenti.csv`). Verza non necessaria.

Dati deboli: magnesio di cicorie, catalogna e cardi da un solo campione USDA (le tre cicorie
usano la stessa voce 169992); magnesio del songino senza campioni. Zinco delle cime di rapa
0,2 mg da BDA per gerarchia, contro 0,77 misurato da USDA 170381. Nuovo falso positivo
Atwater: cavoli di Bruxelles (M1 sez. 8).

## 10. MINESTRONE COTTO — 10/11/2026

Su richiesta del nutrizionista. **Minestrone cotto (905010):** kcal e fibra da CREA 905010
(kcal calcolate, fibra analitica); proteine, carboidrati e grassi da CREA ma IMPUTATI (origine
S, metodo non noto), dichiarato nella `fonte`. Ricetta CREA solo vegetale: patate, carote,
pomodori, zucchine, sedano, bieta, fagioli, verza, piselli, zucca, fagiolini, porro, cipolla.
- **Micronutrienti:** CREA non ne pubblica nessuno; BDA-IEO non ha minestrone (né in cache né
  in `BDA_alimenti.xlsx`). Calcio, ferro, folati, zinco, magnesio e vitamina C da USDA SR
  Legacy 171550 «Soup, minestrone, canned, chunky, ready-to-serve» (proxy: ricetta americana
  in scatola, con pasta arricchita e qualche ingrediente animale). Scelta tra le sei voci
  USDA perché è la sola con dati analitici (calcio, ferro, vitamina C, 11 campioni) e macro
  vicini a CREA. Dati deboli: magnesio 6 e zinco 0,6 (0 campioni); folati 13 µg = «Folate,
  food», senza l'acido folico della pasta arricchita USA (9 µg, non trasferibile); il ferro
  può contenere una piccola quota da arricchimento. Scartate: FNDDS 2710114 (nessuna
  derivazione verificabile), SMART SOUP 171578 (marca, dati del produttore), 171153 e
  172913 (condensata e diluita).
- **Vitamina D e B12 = 0:** zero biologico (ricetta CREA solo vegetale), non lo zero USDA,
  che per la vitamina D è «Assumed zero».
- **Lipidi:** colesterolo 0 da CREA (imputato) ed EPA/DHA 0 (vegetale); saturi, mono e poli
  in `gap.csv`: nessuna scheda BDA, CREA non li pubblica, USDA 171550 non rappresentativa
  (saturi al 53% dei grassi, colesterolo 2 mg). Effetto trascurabile: grassi 0,4 g/100 g.
- **Peso:** il minestrone si pesa COTTO (`nomi_paziente.csv`: «cotto»). Non rientra nelle
  due eccezioni della regola pesi (M0 sezione 5): usarlo in un piano richiede la decisione
  del nutrizionista.

## 11. POP CORN AL NATURALE — 10/11/2026

Richiesto per uno spuntino (piano P04) come voce nuova da USDA; non serviva: CREA 501200
«Pop corn» («senza sale», grassi 4,2 g misurati) è il mais scoppiato ad aria, e proteine,
grassi, carboidrati, fibra, calcio e zinco coincidono con USDA 170246 «air-popped
(Unsalted)». La voce c'era già come `3009` con i valori CREA, ma con fonte dichiarata
BDA-IEO 3009_2 (prodotto Esselunga con olio di cocco, 28,5 g di grassi: non corrisponde).
Corretta la riga, stesso `food_id` (usato da C56 e dai piani salvati), su decisione del
nutrizionista; nessun valore nutrizionale cambiato.
- **Fonte:** CREA 501200 per kcal, macro, fibra, calcio, ferro, zinco, vitamina C;
  magnesio 144 e folati 31 da USDA 167959 «air-popped» (analitici, 4 campioni; sodio 8 mg:
  non salato). Vitamina D e B12 = 0, zero biologico (cereale).
- **Lipidi:** da USDA 170246 (grassi 4,2 g come CREA, nessuna proporzione): saturi 0,57,
  mono 1,1, poli 1,9 g (prima 0,59 / 0,88 / 2,14 da BDA 3009_2); colesterolo, EPA, DHA 0.
- **Nome paziente:** «Popcorn al naturale (senza olio né sale)». Formato: porzione libera.

## 12. PRIMO SALE — PROXY DICHIARATO, 11/11/2026

Per il piano P04. Assente da CREA e da BDA-IEO (sezione 5). Proxy approvato dal nutrizionista
il 10/11/2026: **`1718_primosale`** «Primo sale (proxy mozzarella di vacca)», stessi valori
della mozzarella di vacca BDA-IEO 1718 in `alimenti.csv` e in `lipidi.csv`, fonte
`BDA-IEO(proxy mozzarella di vacca 1718)`, codice `1718`. Motivo: il primo sale commerciale
sta tra 195 e 272 kcal e tra 13,5 e 21,5 g di grassi per 100 g, e la mozzarella (253 kcal,
19,5 g) è la voce del database più vicina. I valori del primo sale reale possono essere
più bassi di energia e grassi: è una stima per eccesso. Nome per il paziente «Primo sale»,
ruolo formaggio, a peso al banco (assente da `formati_confezione.csv`: qualsiasi grammatura).
Il controllo 14 del collaudo lo verifica contro la scheda BDA 1718.

## 13. TABELLA CARNI E AFFETTATI — CONIGLIO E FESA DI VITELLO, 11/11/2026

Richiesti per la tabella di scambio delle carni (M3 sezione 3 bis), su decisione del
nutrizionista. Non scritti in `gap.csv` finché mancavano: quel file dichiara solo nutrienti
mancanti di voci GIÀ presenti (il collaudo rifiuta un `food_id` che non è in `alimenti.csv`).
- **Coniglio coscia cruda (107030):** kcal, proteine e grassi da CREA 107030 «Coniglio,
  coscio, crudo»; carboidrati, fibra e vitamina C a 0 imputati da CREA (zero biologico nella
  carne). Micronutrienti da BDA-IEO 8668 «CONIGLIO, COSCIO»: calcio, ferro, zinco, magnesio da
  Carnovale 2000; folati 5 e B12 10 µg da McCance (Chan 1995); vitamina D 0 dalla tabella
  finlandese (Rastas 1993), una sola fonte: dato debole. Parte edibile 83%: il peso si scrive
  senza osso (nome per il paziente «Coscia di coniglio», «crudo, senza osso»), come il fuso di
  pollo. Lipidi da BDA 8668 (grassi coincidenti, 5,9 g): acidi grassi e colesterolo del
  coniglio intero CREA 107010 riportati da BDA ai grassi del coscio.
- **Fesa di vitello (`101160_vitello`), proxy dichiarato:** CREA e BDA-IEO non hanno la fesa
  di vitello, e kcal e macro non si prendono da USDA (sezione 6, cavolo nero). Decisione del
  nutrizionista dell'11/11/2026: proxy sulla fesa di vitellone, stesso taglio, CREA 101160
  (103 kcal, proteine 21,8, grassi 1,8) con i micronutrienti e i lipidi di BDA-IEO 8654
  «VITELLONE, fesa» (grassi coincidenti, 1,8 g). Riscontro: USDA 175269 «Veal, leg (top
  round), separable lean only, raw» ha 107 kcal, proteine 21,3, grassi 1,76: con il proxy
  100 g di petto di pollo valgono 105 g di fesa, con il dato USDA 110 g. Scartato il filetto
  di vitello CREA 101520 come proxy (grassi 2,7 g, 115 g). Nome per il paziente «Fesa di
  vitello».

## 14. ZUCCHERO E CAFFÈ ESPRESSO — 22/11/2026

Lacune emerse componendo il piano di un paziente nuovo (codice su Drive). Nessuna riga in
`gap.csv`: tutti i nutrienti dello schema sono coperti.
- **Zucchero, saccarosio (201500):** kcal, carboidrati, calcio, ferro e folati da CREA 201500
  (proteine, grassi, fibra e vitamina C imputati a 0 da CREA: zero biologico nel saccarosio);
  vitamina D, B12, zinco e magnesio da BDA-IEO 2021_2. La B12 della scheda BDA è segnata
  traccia ma con fonte «Zero Logici» e valore 0: scritto 0 (zero logico, non la soglia 0,05).
  Lipidi da BDA 2021_2, tutti 0 (zero logico). Ruolo `dolce`, categoria `altro`, porzione
  libera (non deperibile, assente da `formati_confezione.csv`). Atwater: 392 kcal contro 418
  con 4 kcal/g, scarto 6,2%, sotto la soglia (CREA usa 3,75 kcal/g per i monosaccaridi).
- **Caffè espresso senza zucchero (9031), valutato e aggiunto invece di dichiararlo
  trascurabile:** l'energia lo è (2 kcal/100 g), il magnesio no: 80 mg/100 g, circa 24 mg a
  tazzina, 70 mg con tre caffè al giorno (20% del LARN). Serve anche come `food_id` per le
  interazioni con la caffeina (es. levotiroxina). CREA non ha l'espresso (solo il caffè
  tostato in polvere): tutto da BDA-IEO 9031_2 «CAFFE' BAR, in tazza», che riporta i dati USDA
  171891 «Coffee, brewed, espresso, restaurant-prepared». Derivazione USDA controllata:
  calcio, ferro, zinco, magnesio e folati analitici (2 campioni, dato debole); vitamina D e B12
  0 zero biologico (vegetale; USDA «Assumed zero», BDA 0 da McCance). Energia 2 kcal ricalcolata
  da BDA (USDA 9 kcal per i carboidrati «by difference», che BDA non riconosce come
  disponibili: scarto di 2 kcal a tazzina). Lipidi da BDA (grassi 0,18 g coincidenti);
  saturi e polinsaturi USDA derivazione BFFN (da forma simile), monoinsaturi in traccia
  scritti alla soglia BDA 0,005 g. Peso: bevanda pronta, 1 tazzina = 30 g (porzione BDA).
  Ruolo nuovo `bevanda` in `accoppiamenti.RUOLI_AMMESSI`, categoria `altro`. Lo zucchero
  nel caffè si scrive a parte (201500).

## 15. POMODORI CILIEGINI — 22/11/2026

Dalla chat B di un piano in corso. **Pomodori ciliegini crudi (006650):** tutto da CREA 006650
«Pomodorini ciliegino, freschi» (kcal, macro, fibra, calcio, ferro, folati, zinco, magnesio,
vitamina C, analitici; kcal calcolate). Non c'è in BDA-IEO; vitamina D e B12 a 0, zero
biologico (vegetale, come i pomodori da insalata 391). Lipidi: colesterolo 0 da CREA (zero
logico), EPA/DHA 0 (vegetale); saturi, mono e poli in `gap.csv`: CREA non pubblica gli acidi
grassi, BDA-IEO non ha la voce, USDA 321360 «Tomatoes, grape, raw» non li riporta. Effetto
trascurabile: grassi 0,4 g/100 g. Nome per il paziente «Pomodorini ciliegini», crudi; ruolo
verdura; gruppo crude in `scambi_verdure.csv`; porzione libera. Nota: 37 kcal/100 g, il doppio
del pomodoro da insalata (19), per gli zuccheri (carboidrati 7,2 g contro 2,8).

**Pomodori piccadilly:** cercati in CREA (cache e sito), BDA-IEO (cache e `BDA_alimenti.xlsx`)
e USDA (solo «grape» e «cherry» generici): nessuna voce propria. Il nutrizionista ha deciso di
rinunciare (22/11/2026): niente proxy. Non riprovare senza una fonte nuova.

## 16. CIOCCOLATO FONDENTE 80% — SOSTITUTO 70-85%, 30/11/2026

Per uno spuntino serale di un piano in corso (latte parzialmente scremato e fondente 80%). La
voce 203020 «Cioccolato fondente» (CREA, carboidrati 49,7 g) è un fondente comune e non
rappresenta l'80%. CREA non ha fondenti per percentuale di cacao. **Cioccolato fondente 70-85%
(888042), sostituto dichiarato:** tutte le colonne da BDA-IEO 888042_2 «CIOCCOLATO "FONDENTE"
70%», che riporta i dati USDA SR Legacy 170273 «Chocolate, dark, 70-85% cacao solids»
(intervallo, non l'80% esatto: dichiarato nel nome e nella `fonte`). Stesso schema del caffè
espresso (sezione 14): kcal 568 ricalcolate da BDA con i carboidrati disponibili (35 g = 45,9
«by difference» USDA meno 10,9 di fibra), non le 598 USDA (derivazione NC). Derivazione USDA
controllata: proteine, grassi, fibra, calcio, ferro, zinco, magnesio analitici (2-4 campioni,
dato debole); folati 13 µg e vitamina C 0 da FSANZ tramite BDA. Atwater 554,6 contro 568, 2,4%.
- **Discordanze, gerarchia applicata (BDA):** B12 0 e colesterolo 0 «zero logici» BDA, contro
  USDA 0,28 µg e 3 mg analitici (2 campioni, probabile latte in alcuni campioni). Effetto
  trascurabile (20 g: 0,06 µg e 0,6 mg).
- **Lipidi:** da BDA 888042_2 (grassi coincidenti, 42,6 g), acidi grassi USDA calcolati (NC);
  EPA/DHA 0. Nessuna riga in `gap.csv`.
- Nome per il paziente «Cioccolato fondente 80%», ruolo `dolce`, categoria `altro`, porzione
  libera (non deperibile, assente da `formati_confezione.csv`).
