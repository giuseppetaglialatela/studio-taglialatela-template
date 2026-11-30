# M1 — MOTORE DI CALCOLO

Modulo operativo (principio 6). Dipendenze: nessuna. Ne dipendono M2 e M6.
Ultima modifica: 30/11/2026 (169 alimenti: cioccolato fondente 70-85% BDA 888042, sostituto per l'80%, M6 sezione 16). 25/11/2026 (avvio: se la sessione blocca l'esecuzione si chiede l'autorizzazione esplicita al nutrizionista, mai aggirare il blocco; righe del registro solo da fonte ufficiale letta sull'originale; profilo `over65` con R012 proteine ≥ 1 g/kg/die e R013-R014, profilo `obesita` con R080-R082 dalla SIO/ISS 2026; `peso_kg` e `altezza_cm` nei metadati: proteine per kg verificate, con BMI ≥ 30 sul peso aggiustato; controllo «proteine per kg (over65)» della regressione; caso 62 aggiornato). 22/11/2026 notte (scheda per chi cucina: campo `tabelle` del file delle esclusioni, tabelle scelte piano per piano, default tutte e quattro; controllo «scheda con tabelle scelte» della regressione). 22/11/2026 sera (168 alimenti: pomodori ciliegini CREA 006650, M6 sezione 15; scheda per chi cucina: alternative dei carboidrati solo pasta, riso, pane comune e patate, tabella girata con una riga per porzione, `_tabella_righe_html`, controllo «scheda con molte porzioni di pane» della regressione; cime di rapa tra le verdure cotte). 22/11/2026 (167 alimenti: zucchero CREA 201500 e caffè espresso BDA 9031, ruolo `bevanda`, M6 sezione 14; `tdee.py --piano surplus_moderato` (+15%); dichiarazione «nessuna interazione nota» in `interazioni.csv` e principio attivo a due orari citato una volta; profilo `sportivo_forza` con R070 approvato; autotest di `tdee.py` e `interazioni.py` nel controllo 10; casi 66-67). 11/11/2026 notte, impaginazione (`genera_scheda_cucina.py`: con tre pagine, Verdure e poi Carni e affettati passano in coda alla pagina 2 se le tabelle non entrano nella pagina 3; `componi(..., in_coda=)`, `SPOSTABILI`). 11/11/2026 notte (165 alimenti: coniglio coscia CREA 107030 + BDA 8668, fesa di vitello proxy fesa di vitellone CREA 101160 + BDA 8654, M6 sezione 13; `scambi_carni.csv` con vitellone magro, filetto e macinato di manzo, coniglio e fesa di vitello confermati; orata e salmone in `scambi_pesce.csv`). 11/11/2026 sera (tabella carni e affettati: `scambi_carni.csv`, `tabelle_conversione.tabella_carni`, nota sul sale degli affettati nella scheda; `--out-html` facoltativo in `genera_scheda_cucina.py`; `genera_zona_piano.py` si ferma se `obiettivo_intestazione` comincia con «Obiettivo»). 11/11/2026 (163 alimenti: primo sale, proxy dichiarato della mozzarella di vacca, M6 sezione 12; uova a pezzi in anteprima, PDF e scheda, M3). 10/11/2026 (pop corn 3009 corretto su CREA 501200 + USDA, M6 sezione 11; 162 alimenti: minestrone cotto, CREA 905010, micronutrienti USDA proxy, M6 sezione 10). 04/11/2026 (161 alimenti: piadina e cereali in formelle; scatolame a stato `familiare`; tabelle di conversione: `scambi_carboidrati.csv`, `scambi_pesce.csv`, `scambi_verdure.csv`, `tabelle_conversione.py`; `genera_scheda_cucina.py`; controllo 13 del collaudo). 31/10/2026 pomeriggio (file affiancato `lipidi.csv`: saturi, mono, poli,
EPA, DHA, colesterolo; saturi e colesterolo calcolati nei riferimenti; sezione LIPIDI del
report; controllo 12 del collaudo; casi 63-65). 31/10/2026 (riferimenti: si controllano solo
i parametri dei profili scelti).
30/10/2026 sera (registro dei riferimenti clinici per profilo: `riferimenti.csv`,
`riferimenti.py`, `RIFERIMENTI.md`, PASSO 7 della pipeline, controllo 11 del collaudo, casi 58-62).
30/10/2026 (tappa 2, disciplina nel codice: anteprima solo su un verdetto della
pipeline senza bloccanti e scritta su file; conferma dell'assenza di terapia nei metadati;
assunzioni e alimenti desiderati; `drive` solo riferimenti; `metadati_piano.py`,
`genera_spiegazione.py`, `pipeline.esegui()`, controllo 10 del collaudo, casi 53-57).
23/10/2026: anteprima del PASSO 6 e impronta dell'approvazione in `genera_zona_piano.py`; catalogo e libreria ai formati, condimenti a porzione libera;
Atwater solo sul piano e controllo 9 del collaudo; `--nessuna-terapia`; ripiego d'avvio;
casi golden 45-50). 22/10: distribuzione del calcio, avviso del livello rinforzato, fermi
sui segnaposto. Motivazioni, episodi e date in
`istruzioni/archivio/M1-motivazioni.md`, che non si carica.

Copre: avvio della sessione, moduli software, casi golden, database e fonti, schema CSV e
file affiancati, gap, recupero USDA, falsi positivi, stato di validazione.
NON copre: composizione del piano (M2), ampliamento del database (M6).

---

## 1. AVVIO E SALVATAGGIO

**Avvio, obbligatorio prima di qualsiasi calcolo.** UN comando scarica in una cartella
pulita l'intera cartella `motore-calcolo` (codice, dati, casi golden, cache) ed esegue
collaudo e regressione:
```
rm -rf /tmp/motore /tmp/repo-motore && mkdir /tmp/motore && cd /tmp/motore && { curl -sfL https://codeload.github.com/giuseppetaglialatela/studio-taglialatela-template/tar.gz/refs/heads/main | tar xz --strip-components=2 studio-taglialatela-template-main/motore-calcolo || { echo "codeload non disponibile: ripiego con git clone"; cd /tmp && rm -rf /tmp/motore && git clone --depth 1 -q https://github.com/giuseppetaglialatela/studio-taglialatela-template /tmp/repo-motore && cp -r /tmp/repo-motore/motore-calcolo /tmp/motore && rm -rf /tmp/repo-motore && cd /tmp/motore; }; } && python3 collaudo.py && python3 regressione.py
```
Il ripiego con `git clone` è DENTRO il comando: se `codeload.github.com` è bloccato dalla
sessione (errore 403, che `curl -sf` nasconde: compare come «gzip: stdin: unexpected end
of file»), scatta da solo e stampa «codeload non disponibile: ripiego con git clone». Stesso
risultato; provato in entrambi i rami il 23/10/2026.
Poi si lavora in `/tmp/motore`. Nessun calcolo su paziente prima dell'esito positivo
(principio 7). **Se la sessione blocca l'esecuzione** del codice scaricato (blocco di
sicurezza della piattaforma, non una regola di queste istruzioni: successo tre volte il
25/11/2026), ci si ferma e si chiede l'autorizzazione esplicita al nutrizionista in chat;
non si aggira il blocco (niente comandi alternativi, copie o esecuzioni indirette). Con
l'autorizzazione si riprova lo stesso comando. Il download è pubblico: non serve il repository collegato. Il motore si
esegue con `python3` normale dalla sua cartella, **mai con `python3 -I`** (modalità
isolata): i moduli non si importano e il collaudo fallisce senza motivo.
`cache.zip`, `BDA_alimenti.xlsx` e `crea_cache.zip` servono solo per ampliare il database
(M6), ma arrivano con lo stesso comando e il collaudo li verifica.

**Una sola copia di tutto.** Ogni file esiste una volta sola, in `motore-calcolo`. Non
reintrodurre zip né copie parallele.

**Salvare una modifica.** La salva Claude con un commit, dalle sessioni del progetto di
consolidamento con il repository collegato: `git clone`, poi SUBITO
`git config core.hooksPath .githooks` (controllo privacy, sotto), modifica, collaudo e
regressione, commit e push, poi comando d'avvio e nuovo collaudo. Il nutrizionista non carica niente a
mano. `git log` è il registro delle versioni; ogni modifica è annullabile.
Ripiego solo senza collegamento: caricamento manuale dalla pagina di upload della
cartella, poi verifica delle impronte.

**Nessun paziente nel repository, nemmeno per nome (obbligo di legge, GDPR).** Il
repository è PUBBLICO: un nome accanto a un piano o a una diagnosi è un dato sanitario
esposto. I pazienti si citano solo con il codice `P01`, `P02`… (`P00` = paziente fittizio);
la corrispondenza codice → nome sta SOLO su Drive
(`Studio Nutrizionale Taglialatela > codici_pazienti_repository.txt`); un paziente nuovo
prende lì il codice successivo, mai il nome nel repository. Il controllo è nel codice,
`strumenti/controllo_privacy.py`. Guarda il contenuto dei file (anche dentro zip, xlsx,
.gz, .bz2 e .xz, UTF-16 anche senza BOM, sequenze leggibili dei binari), i nomi dei file
(rinomine e cambi di tipo compresi) e i messaggi di commit (righe con `#` comprese). Prima
di cercare toglie i caratteri invisibili e riporta all'alfabeto latino le lettere
cirilliche, greche e armene identiche e quelle come «ø» e «ı». Due livelli:
- **elenco dei pazienti** (`--nomi FILE`), il livello che conta: ogni nome e cognome,
  riconosciuto anche attaccato, con trattini bassi, apostrofi tipografici, accenti o in
  maiuscolo; nome e cognome insieme in qualunque forma e ordine. Un nome di battesimo da
  solo non conta (non identifica e coincide con quello del titolare). Un cognome che è una
  parola comune si segna `~` nell'elenco (`P05 = ~Cognome Nome`): da solo conta allora con
  l'iniziale maiuscola o in un nome di file o in un dato, non in minuscolo nella prosa.
  L'elenco sta FUORI dal repository e si prepara a ogni sessione da Drive: le
  cartelle di `Andamento Dieta Pazienti` più la tabella dei codici, un paziente per riga
  (`P03 = Cognome Nome`); `!Nome Cognome` cerca solo il nome completo, per i cognomi
  uguali a quello dello studio;
- **dizionario** (nel repository, nomi italiani in ROT13): «Nome Cognome», «Cognome Nome»,
  «Nome C.», «paziente / piano / caso + Cognome», «CognomeNome» attaccati, nomi non ambigui
  da soli, parole tutte maiuscole. Non vale per `editoria/`, per i file dentro gli archivi
  e per i binari, che citano autori o contengono testo casuale: lì solo l'elenco.

Eccezioni in `strumenti/privacy_consentiti.txt`: solo nomi interi (titolare, autori delle
fonti), almeno due parole vere di due o più lettere, solo lettere, particelle come «di» e
«de» escluse; si tolgono solo come frase intera, a confini di parola, e valgono SOLO per il
dizionario, mai contro l'elenco: un'eccezione uguale al nome di un paziente non lo nasconde. Il blocco prima del
commit legge le eccezioni IN STAGE, GitHub quelle dell'ultimo commit caricato. `--autotest` verifica entrambi i livelli, con
esempi inventati scritti in ROT13.

**Dove gira.**
- **Prima di ogni commit**, nelle sessioni di Claude: dopo ogni `git clone`, una volta,
  `git config core.hooksPath .githooks`; poi `export PRIVACY_NOMI=/percorso/elenco.txt`
  (fuori dal repository). I blocchi `pre-commit` e `commit-msg` si fermano senza elenco e
  su ogni nome trovato. Un falso allarme si risolve riformulando o con un'eccezione
  motivata; `--no-verify` è vietato.
- **Su GitHub, a ogni caricamento**, anche fatto a mano dal sito: l'azione
  `controllo-privacy` controlla OGNI commit del caricamento, merge compresi; su un ramo
  nuovo o dopo un push forzato, l'intera cronologia. Il log è pubblico: stampa commit,
  tipo di oggetto e riga, mai il nome né il percorso del file. Se fallisce GitHub manda
  un'email al titolare: il nome va tolto subito, cronologia compresa. Senza il segreto
  `NOMI_PAZIENTI` (un nome per riga) su GitHub vale solo il dizionario: archivi, binari ed
  `editoria/` lì NON sono controllati, e l'azione lo segnala con un avviso.

**Limiti dichiarati.** Del solo dizionario: «N. Cognome», «Cognome N.», un cognome da solo
fuori contesto, nomi stranieri, nome e cognome tutti minuscoli. Per questo l'elenco è
obbligatorio nel blocco prima del commit. Dell'elenco: un nome di battesimo da solo; un
cognome segnato `~` in minuscolo nella prosa; un cognome che coincide con un nome di
battesimo del dizionario, da solo; il testo dentro PDF compressi, immagini e archivi `.7z`.

Il 24/10/2026 sono stati trovati nomi di 15 pazienti reali e del paziente fittizio, entrati
dal 30/07/2026 con le istruzioni caricate a mano e poi con commit di Claude (anche il 23/10):
la regola c'era, il controllo sul contenuto no. Tolti dai file e dall'intera cronologia,
riscritta due volte il 24/10 (la seconda per una forma attaccata sfuggita alla prima); i
codici dei commit precedenti non valgono più. Su GitHub restano consultabili per un tempo
non noto le pagine dei vecchi commit, solo per chi ne conosce il codice: il titolare ha
scelto di non chiederne la rimozione al supporto.

**Sessioni lunghe.** La copia estratta all'avvio invecchia in silenzio: oltre una giornata
di lavoro, riscarica e ricollauda prima di fidarti dei numeri.

---

## 2. MODULI SOFTWARE

### collaudo.py — certificato di inizio sessione
Dodici controlli:
1. presenza e integrità di tutti i CSV, incluso il numero di colonne per riga
   (`csv.DictReader` da solo NON lo segnala)
2. righe di `alimenti.csv` contro `EXPECTED_ALIMENTI_COUNT`
3. nessun `food_id` duplicato
4. giornata golden contro il riferimento congelato
5. integrità byte per byte contro `SHA256SUMS` (standard: verificabile anche con
   `sha256sum -c SHA256SUMS`)
6. ogni `food_id` di `alimenti.csv` ha un nome paziente in `nomi_paziente.csv`, senza
   duplicati né righe orfane
7. `formati_confezione.csv` e `scambi_frutta.csv`: ogni `food_id` esiste in
   `alimenti.csv`, unità e tolleranze valide; ogni alternativa del catalogo
   `colazioni_spuntini.csv` e ogni blocco della libreria (`moduli_pasto.csv`,
   `moduli_colazione.csv`) rispettano i formati di confezione
8. ogni `food_id` ha un ruolo ammesso in `ruoli_alimenti.csv`; le regole di
   `accoppiamenti_vietati.csv` usano voci valide (ruoli o `food_id`); nessun blocco della
   libreria (`moduli_pasto.csv`, `moduli_colazione.csv`) contiene un accoppiamento vietato
   o un tag calcolato scritto a mano (vitD, calcio, leggero)
9. cross-check Atwater sull'intero database: ogni anomalia deve essere un falso positivo
   verificato (`coerenza.ATWATER_FALSI_POSITIVI_NOTI`: aglio, carciofi, semi di lino) e
   ogni voce dell'elenco deve essere ancora anomala; la pipeline lo esegue solo sugli
   alimenti del piano (sezione 8)
10. controlli di disciplina: autotest di `metadati_piano.py` e di `genera_zona_piano.py`
   (verdetto, anteprima, impronta, segnaposto) e, se c'è il suo template, di
   `genera_spiegazione.py`; dal 22/11/2026 anche `tdee.py` (TDEE di P00 e fattori di ogni
   tipo di piano) e `interazioni.py` (copertura, dichiarazione, doppioni). Con i template accanto alla cartella del motore (repository
   clonato) gira intero, PDF compreso; con il solo motore del comando d'avvio gira senza
   `.py` e PDF, che si verificano con `--template` (chat B). Dura meno di un secondo
   senza template, circa 2 secondi con
11. registro dei riferimenti clinici (`riferimenti.csv`): ogni riga attiva con documento,
   posizione, frase e data di verifica; una sola riga attiva per profilo e parametro;
   profili, parametri e unità noti; `RIFERIMENTI.md` identica a quella generata dal
   registro; autotest della regola del più restrittivo e della valutazione settimanale
12. lipidi (`lipidi.csv`, 31/10/2026): ogni `food_id` di `alimenti.csv` ha i sei valori
   oppure, per ogni valore che manca, la riga in `gap.csv`; nessun valore con un gap
   dichiarato; ogni nutriente di `gap.csv` esiste nel motore; saturi + mono + poli non oltre
   i grassi totali; autotest di `lipidi.py`
14. ogni cella del database contro le schede in cache (`verifica_fonti.py`): si ferma su ogni
   differenza non elencata in `differenze_note.csv`
13. tabelle di conversione (04/11/2026): elenchi con `food_id` esistenti e ruolo ammesso
   (niente patate e legumi tra le verdure), `grammi_porzione` uguali al ricalcolo da
   `alimenti.csv`, scheda per chi cucina generata solo su piano approvato

Esce 0 (superato) o 1 (fallito). File opzionali (`cache.zip`, `BDA_alimenti.xlsx`,
`crea_cache.zip`): se presenti si verificano come gli altri, se assenti il collaudo lo
dichiara e prosegue.

`python3 collaudo.py --genera-checksums` riscrive `SHA256SUMS`, dopo aver aggiornato
`alimenti.csv` o un modulo, e **solo dopo aver capito perché** il file era cambiato: mai per
far tornare verde un collaudo rosso. Firma **tutto** ciò che sta nella cartella, tranne
`__pycache__` e i file paziente con nome standard nella radice (`piano.csv`, `target.csv`,
`farmaci_paziente.csv`...): un file appoggiato lì con un altro nome (es. `piano_vN.csv`)
finisce nei checksum e fa fallire il collaudo alla sessione dopo. Prima del commit
`git status` mostra solo i file modificati di proposito; `__pycache__` resta fuori
(`.gitignore`). `EXPECTED_ALIMENTI_COUNT` si aggiorna a mano quando il database cresce.

### pipeline.py — orchestratore, il modo raccomandato di valutare un piano
Un comando, passi sempre nello stesso ordine, un report unico:
0. collaudo (si ferma se fallisce)
1. calcolo per pasto e per giorno
2. giornate realmente componibili dei pasti a scelta (`combinazioni.py`), PRIMA di ogni
   riepilogo; poi verifica settimanale di kcal e macro sulle settimane reali
3. micronutrienti per giorno e media settimanale, con flag LARN e gap
4. coerenza dei dati e gap dichiarati; controlli E (formati) e F (accoppiamenti)
5. interazioni farmaco-alimento
6. livello unico di colazione, spuntino e, se presente, secondo spuntino su tutto il piano;
   poi, con `--metadati`, i metadati: assunzioni, alimenti desiderati, `drive`
7. con `"profili"` nei metadati: riferimenti clinici del registro (sezione
   `riferimenti.py`)

La sequenza sta in `pipeline.esegui()`, chiamata sia da `main()` sia dalla suite: un passo
nuovo non può mancare in una delle due (dal 30/10/2026; prima la suite la ricostruiva a
mano).

La pipeline usa SEMPRE il database ufficiale del motore, più le sole voci da etichetta
dichiarate con `--eccezione-etichetta` (sezione 4): non accetta un altro `alimenti.csv`.
Prima del PASSO 1 si ferma (bloccante) su un file di eccezione non valido, su un `food_id`
sconosciuto (compresa una voce da etichetta non dichiarata) o su un valore di pasto non
ammesso (`PASTO_NON_AMMESSO`, es. `spuntino 2` con lo spazio).
```
python3 pipeline.py --piano piano.csv --target target.csv
  [--farmaci f.csv --interazioni i.csv --orari o.csv]
  [--nessuna-terapia]
  [--deroga-struttura "motivo"] [--eccezione-etichetta voci.csv] [--salta-collaudo]
  [--metadati metadati_piano_vN.json] [--out-verdetto verdetto_vN.json]
```
Con `--metadati` l'abbinamento colazione → spuntino restringe le giornate componibili,
come nell'anteprima; senza, valgono tutte le combinazioni (prudente). `--out-verdetto`
scrive il verdetto che l'anteprima del PASSO 6 e il PDF richiedono (sezione
`genera_zona_piano.py`): serve `--metadati`, e la pipeline deve girare con il collaudo.

**Assenza di terapia (30/10/2026).** `--nessuna-terapia` non prende più un testo: la
conferma sta nel campo `terapia` dei metadati, con la formula fissa
`nessuna terapia, confermato dal nutrizionista il GG/MM/AAAA (fonte: colloquio | Form A |
fascicolo)` (un dettaglio facoltativo dopo una virgola dentro la parentesi). Data valida e
non futura. Senza `--metadati`, con un altro testo o con il vecchio uso
`--nessuna-terapia "fonte"`: `TERAPIA_NON_CONFERMATA`, bloccante. Il 28/10 una terapia
dedotta da una scheda era passata come verificata.
Esce 0 senza rilievi bloccanti, 1 altrimenti; il report si stampa per intero in entrambi i
casi.

**Rilievi BLOCCANTI** (piano non presentabile): collaudo fallito o assente; `food_id`
sconosciuto; valore di pasto non ammesso; file di eccezione etichetta non valido; **media settimanale delle kcal** fuori tolleranza
(basta un estremo dell'intervallo); **media settimanale di un macro** fuori tolleranza in
ogni settimana componibile, dallo stesso lato; abbinamento dei metadati illeggibile o che
esclude ogni giornata (`COMBINAZIONI_NON_CALCOLABILI`, `METADATI_NON_LEGGIBILI`); **giorno o scenario oltre ±10% di kcal**; target incoerenti; file dei formati o
degli accoppiamenti illeggibili o accoppiamenti non verificati; interazione di gravità ALTA;
gravità, tipo o nutriente non riconosciuti nella tabella interazioni;
orario di un pasto mancante; terapia dichiarata solo in parte; assenza di terapia non
confermata (`TERAPIA_NON_CONFERMATA`); assenza di terapia, da opzione o dal campo `terapia`
dei metadati, insieme a file di terapia (`TERAPIA_CONTRADDITTORIA`); in entrambi i casi i
file si valutano comunque e i loro rilievi restano; struttura pasti non uniforme;
livelli colazione/spuntino misti o incoerenti tra pasti; catalogo disallineato;
assunzione di composizione da confermare (`ASSUNZIONE_NON_CONFERMATA`); campo `assunzioni`
o `alimenti_desiderati` scritto male (`ASSUNZIONI_NON_VALIDE`,
`ALIMENTI_DESIDERATI_NON_VALIDI`); testo libero in `drive` (`DRIVE_NON_VALIDO`); profili
scritti male o sconosciuti (`PROFILI_NON_VALIDI`); registro dei riferimenti non valido
(`REGISTRO_RIFERIMENTI_NON_VALIDO`); `peso_kg` senza `altezza_cm` o viceversa, o valori non
plausibili (`ANTROPOMETRIA_NON_VALIDA`).

**Rilievi DA DICHIARARE** (non bloccano): eccezione etichetta dichiarata
(`ALIMENTO_FUORI_DATABASE_SU_RICHIESTA`); giorno con kcal fuori ±5% (entro ±10%) o macro
fuori ±5 punti; scenario di scelta fuori tolleranza entro ±10%; giornata reale con un macro
fuori ±5 punti, nominata con le sue scelte; media settimanale di un macro fuori tolleranza
solo in una parte delle settimane componibili, con la settimana reale peggiore (avviso e
non blocco: decisione del 29/10/2026, quella settimana richiede la scelta più sbilanciata ogni
giorno e il blocco spingerebbe a togliere alternative al paziente); fibra sotto l'80% del target;
micronutrienti sotto l'80% LARN *in media settimanale* (con o senza gap); target privo di
LARN (micronutrienti non confrontati con niente); distribuzione concentrata; anomalia
Atwater di un alimento del piano che non è un falso positivo verificato (in pratica solo una
voce da etichetta); micronutrienti tutti a zero; quantità fuori formato; accoppiamenti vietati;
interazioni di gravità media o bassa (`INTERAZIONE_GRAVITA_MEDIA`, `_BASSA`); riga della
tabella interazioni su un `food_id` assente dal database;
principi attivi assenti dalla tabella; terapia non dichiarata (né file né
`--nessuna-terapia`); terapia dichiarata assente, con la conferma dei metadati
(`TERAPIA_DICHIARATA_ASSENTE`: è la traccia della verifica nel verdetto); alimenti
desiderati assenti dal database (`ALIMENTI_DESIDERATI_MANCANTI`, avviso per decisione del
30/10/2026: si aggiungono con M6 o si sostituiscono); riferimento di un profilo fuori
nella settimana reale peggiore (`RIFERIMENTO_FUORI`, con fonte e scelte), riferimenti che il
motore non calcola (`RIFERIMENTI_NON_VERIFICABILI`, da dichiarare come limite), soglie per
kg non verificate per mancanza di peso e altezza nei metadati (`RIFERIMENTI_SENZA_PESO`),
profilo senza righe nel registro (`PROFILO_SENZA_RIFERIMENTI`); pasto assente su tutto il
piano; livello parziale o fuori catalogo; catalogo assente (livello verificato solo come
uniforme); collaudo saltato; avviso del livello rinforzato (`VALUTARE_LIVELLO_RINFORZATO`,
PASSO 6). I totali sottostimati per gap si stampano nel report.

Ogni rilievo porta un CODICE stabile: la suite congela `(passo, codice)`, non la prosa.

**Micronutrienti — giudizio settimanale (principio 8).** I valori di micronutrienti del
singolo giorno restano stampati senza allarme; il PASSO 2 riporta gli estremi dei
micronutrienti per giorno come informazione, non come verdetto.
`DISTRIBUZIONE_CONCENTRATA` (PASSO 3) riguarda SOLO il calcio (`NUTRIENTI_DISTRIBUZIONE`):
presente in meno di 3 giorni, su un piano di almeno 6. «Presente» = almeno il 30% del LARN
nel giorno (`SOGLIA_PRESENZA_PCT`), nei giorni a scelta nello scenario MINIMO; confronto
arrotondato a 6 decimali. `MEDIA_SOTTO_LARN` guarda invece lo scenario MASSIMO.

**PASSO 6, tre verifiche distinte:**
- (a) colazione e spuntino identici su tutti i giorni strutturati;
- (b) a quale livello appartengono, confrontandoli con `colazioni_spuntini.csv`: intercetta
  una colazione standard con uno spuntino rinforzato, che la (a) lascia passare.
- (c) avviso `VALUTARE_LIVELLO_RINFORZATO`, mai bloccante: media settimanale del calcio
  sotto l'80% del LARN (`SOGLIA_MEDIA_RINFORZATO_PCT`, scenario minimo nei giorni a scelta)
  OPPURE calcio presente in meno di 3 giorni su almeno 6. Tace se colazione e spuntino
  presenti nel piano sono tutti `rinforzata_calcio`, anche parziale o con alternative su
  misura accanto alle rinforzate (caso già bloccato da `LIVELLO_MISTO`); il secondo
  spuntino non conta; un pasto interamente fuori catalogo non conta come rinforzato.
  Catalogo assente o disallineato: l'avviso compare con una nota. Limite: senza
  `larn_calcio_mg` nel target né l'avviso né `DISTRIBUZIONE_CONCENTRATA` girano, senza
  rilievo (`LARN_ASSENTI` scatta solo se mancano tutti i LARN).
Alternative costruite su misura: non è un errore, si segnalano come fuori catalogo e il
livello non è verificabile.
Il secondo spuntino (`spuntino2`) segue le regole dello spuntino, solo se il piano lo
contiene: presente in un giorno e assente in un altro blocca come struttura non uniforme; il
livello si confronta con gli spuntini del catalogo; un piano a 4 pasti non riceve rilievi
sul secondo spuntino. Il catalogo ha 2 spuntini per livello: spuntino e secondo spuntino
fissi (una sola alternativa ciascuno) danno `LIVELLO_PARZIALE`, attenzione e non blocco.
`--deroga-struttura "motivo"` declassa ad attenzione, per le deroghe legittime (spuntino
saltato, giorno libero), i blocchi di struttura non uniforme e di livello incoerente tra
pasti; il rilievo resta nel report con il motivo. Livello misto e catalogo disallineato
restano bloccanti anche con la deroga.

### regressione.py
Suite sui 62 casi golden in `golden/`: un comando, pass/fail per caso. Si riesegue **dopo
ogni modifica** al motore o al database, e comunque prima di qualsiasi uso clinico.
- Nei casi `pipeline` la suite chiama `pipeline.esegui()`, la stessa sequenza di
  `main()` (opzioni in `pipeline.json`, metadati in `metadati.json` del caso).
- Dopo i casi, esegue davvero la riga di comando: `pipeline.py --nessuna-terapia
  --metadati --out-verdetto` sul caso 45 (conferma nel verdetto, verdetto scritto) e il
  vecchio `--nessuna-terapia "testo"` (deve bloccare); `--metadati` sul caso 52; la catena
  del PASSO 6, pipeline con il collaudo → verdetto → anteprima su file → impronta
  verificata (circa 2 secondi in più); poi l'autotest del calcolo esatto dei pasti a scelta.
- `python3 regressione.py --genera` rigenera gli attesi SOLO quando una modifica cambia
  intenzionalmente i risultati e il nuovo output è già stato verificato a mano. Mai per far
  passare una suite rossa senza averne capito il motivo.
- Su un caso tarato su un confine (caso 04), se i dati cambiano si ricalibra il TARGET con
  gli stessi scarti, non solo l'atteso.
- Non è una validazione clinica: verifica che il motore dia gli stessi numeri su input
  fissi, non che quei numeri siano giusti per un paziente.

### calcolatore.py — il modulo principale
Totali per pasto e per giorno, confronto con i target, flag LARN. Legge `gap.csv` e marca
SOTTOSTIMATI i totali che pescano da voci con dati mancanti. È l'**unica fonte** di elenco
e ordine dei pasti (`PASTI_AMMESSI`, `ordine_pasti()`, `pasti_non_ammessi()`):
`pipeline.py` e `genera_zona_piano.py` li importano, non li riscrivono.

### interazioni.py
Incrocia la tabella interazioni, curata e validata dal nutrizionista, con gli orari di
pasti e farmaci. La tabella si legge senza distinzione tra maiuscole e minuscole:
- gravità ammesse `alta` (blocca), `media`, `bassa` (si dichiarano); ogni altro valore
  blocca, perché il motore non decide da solo quanto è grave un'interazione;
- `tipo_target` ammessi `nutriente` e `food_id`; un nutriente deve essere una colonna di
  `alimenti.csv` (es. `calcio_mg`); altri valori bloccano, perché farebbero sparire
  l'interazione in silenzio;
- un `food_id` assente dal database si dichiara: quell'interazione non può scattare.
Nessuna conoscenza farmacologica propria, nessuna interazione inventata:
segnala esplicitamente i principi attivi assenti dalla tabella, perché l'assenza di
allarme non sia scambiata per assenza di rischio (`PRINCIPIO_ATTIVO_NON_COPERTO`, un
principio attivo una volta sola anche se preso a più orari, 22/11/2026).

**Nessuna interazione nota (22/11/2026).** Un principio attivo senza interazioni
alimentari rilevanti si dichiara, dentro lo schema congelato, con UNA riga:
```
levetiracetam,nessuna_interazione_nota,,"Fonte: RCP Keppra (EMA), par. 4.5 e 5.2: «The extent of absorption of levetiracetam was not altered by food, but the rate of absorption was slightly reduced.»",0,nessuna
```
`tipo_target = nessuna_interazione_nota`, target vuoto, `separazione_ore = 0`, `gravita =
nessuna`, e la colonna `meccanismo` che inizia con «Fonte:» e cita documento, paragrafo e
frase (di solito il paragrafo 4.5 del RCP). Copre il principio attivo e la pipeline al
PASSO 5 la mostra con la fonte (`PRINCIPIO_ATTIVO_SENZA_INTERAZIONI_NOTE`, attenzione da
riportare nella tabella del PASSO 6). Blocca: senza fonte
(`INTERAZIONE_NESSUNA_SENZA_FONTE`), con target, separazione o gravità diversi
(`INTERAZIONE_NESSUNA_NON_VALIDA`), insieme a interazioni vere dello stesso principio
(`INTERAZIONE_NESSUNA_CONTRADDITTORIA`). La riga, come ogni riga della tabella, la valida
il nutrizionista.

### formati.py
Regola anti-spreco (nucleo, sezione 5). Legge `formati_confezione.csv` e
`scambi_frutta.csv`. Al PASSO 4, controllo E: per ogni alimento vincolato verifica che i
grammi siano una confezione intera o un multiplo (fino a 6) entro la tolleranza. Esito:
`FORMATO_CONFEZIONE_NON_RISPETTATO`, **non bloccante**. Funzioni: `carica_formati`,
`carica_scambi_frutta`, `controlla_piano(piano, formati)`, `quantita_valida`. Controllo
manuale fuori pipeline (la chat B non lo usa: l'impronta copre il piano approvato), stampa
`[]` se tutto è a formato:
`python3 -c "import csv,formati; print(formati.controlla_piano(list(csv.DictReader(open('piano_vN.csv'))), formati.carica_formati()))"`

### coerenza.py
Cross-check Atwater (doppio criterio, sezione 8), coerenza interna dei target, righe con
micronutrienti tutti a zero: intercetta errori nei DATI prima che entrino nei piani. Non ha
entry point standalone: si importa.

### scelte_multiple.py
Lettura di `piano.csv` con `gruppo_scelta`/`opzione` e intervalli min/max per nutriente:
ogni estremo è raggiungibile, non tutti nella stessa giornata. Vale per kcal e singoli
nutrienti (somme), NON per le percentuali dei macro (rapporti): quelle le dà
`combinazioni.py`.

### combinazioni.py (tappa 1, 29/10/2026)
Elenca per ogni giorno tutte le giornate realmente componibili (un'alternativa per gruppo:
colazione × spuntino × secondo spuntino…, con l'abbinamento dei metadati se c'è) e ne
legge kcal e percentuali dei macro: gli estremi sono giornate vere, con le scelte che le
producono. La media settimanale di un macro è un rapporto di somme: massimo e minimo esatti
con il metodo di Dinkelbach, che restituisce la settimana reale peggiore giorno per giorno.
Prima si dividevano estremi presi nutriente per nutriente e una giornata reale poteva uscire
dall'intervallo dichiarato (fino a 2,9 punti sui casi golden; piano reale v5: −9,3 reali
contro −7,65 dichiarati). `--autotest` confronta giorno e settimana con la forza bruta su
300 casi casuali a seme fisso (zero differenze; gira in `regressione.py`). Va guardato per
OGNI giorno subito dopo aver fissato pranzo e cena di quel giorno, mai a posteriori dopo una
tabella con una sola combinazione «esemplare». `pipeline.py` lo fa da solo al PASSO 2;
l'anteprima riporta, solo per i piani con pasti a scelta, gli estremi di ogni giorno e della
settimana (per i piani senza scelte l'anteprima, e l'impronta, sono quelle di prima).

### struttura_pasti.py
Legge `colazioni_spuntini.csv` e riconosce il livello di un piano. `python3
struttura_pasti.py` ristampa il catalogo con i valori RICALCOLATI da `alimenti.csv` e
segnala se le 4 colazioni di un livello hanno kcal troppo distanti tra loro.

### accoppiamenti.py — si segnala, non si blocca
Legge `ruoli_alimenti.csv` e `accoppiamenti_vietati.csv`. Al PASSO 4, controllo F:
attenzione `ACCOPPIAMENTO_VIETATO`, una per coppia, pasto e scenario, con i giorni. I pasti
con alternative si valutano scenario per scenario: due opzioni dello stesso
`gruppo_scelta` non si mangiano insieme e non formano un accoppiamento.
```
python3 accoppiamenti.py --piano piano_vN.csv   controlla un piano senza pipeline
python3 accoppiamenti.py --libreria             controlla la libreria dei blocchi
```
- Una coppia nuova è una riga nuova in `accoppiamenti_vietati.csv`, nessuna modifica al
  codice; le coppie crescono man mano che si presentano.
- Ogni lato nomina un RUOLO (pesce) o un `food_id` preciso (1313 merluzzo), per le coppie
  che non valgono per tutto il ruolo (pasta con merluzzo no, con alici sì).
- Stesso ruolo sui due lati (formaggio + formaggio) = due alimenti DIVERSI di quel ruolo.
- Una regola nuova che colpisce un blocco della libreria fa fallire il collaudo finché il
  blocco non viene tolto.
- *Falso allarme noto:* i piani scritti prima del 30/09/2026 con due spuntini li registrano
  entrambi come `spuntino`, e il controllo li legge come un pasto unico. Non è una
  violazione: il piano va riscritto con `spuntino2` prima di essere rivalutato.

### moduli_pasto.py
Legge la libreria (`moduli_pasto.csv` pranzo/cena, `moduli_colazione.csv`
colazioni/spuntini), ricalcolando i valori da `alimenti.csv`, marcando i nutrienti
sottostimati da `gap.csv` e aggiungendo i tag calcolati (vitD, calcio, leggero, sezione 5).
```
python3 moduli_pasto.py                     tutta la libreria
python3 moduli_pasto.py --categoria cena    solo le cene (anche colazione, spuntino, pranzo)
python3 moduli_pasto.py --tag pesce vitD    blocchi con TUTTI i tag
python3 moduli_pasto.py --scala M07 1.15    grammature riscalate del 15%
```
Il flag ⛔ sui gap evita di scartare un blocco per la ragione sbagliata (l'orata mostra
vitamina D 0.00 perché CREA non la pubblica, non perché non ne contenga).

### cerca_cache.py — cache BDA-IEO
```
python3 cerca_cache.py ricerca "sgombro" "farro" "kefir"
python3 cerca_cache.py ricerca --file nomi.txt
python3 cerca_cache.py estrai 1321_2
```
Si usa al PASSO 4 del protocollo di estrazione (M6). La ricerca interroga l'indice `_foods.json` in un solo passaggio e dice quali nomi mancano
davvero. L'estrazione riporta i nutrienti dello schema con la fonte di ciascuno: «tr»
diventa il valore di soglia (`vltraccia`), non zero; un campo assente è dichiarato DA
CERCARE SU USDA, non lasciato a zero. Energia e macronutrienti non vengono proposti (fonte
CREA). Non scrive in `alimenti.csv`: la trascrizione resta una scelta.

### cerca_crea.py — cache CREA
`crea_cache.zip`: copia locale delle 832 schede CREA 2019, con il codice di origine di ogni
valore. Si usa questa, non le pagine del sito.
```
python3 cerca_crea.py ricerca "yogurt greco" "ravanelli"
python3 cerca_crea.py estrai 150030
python3 cerca_crea.py verifica
python3 cerca_crea.py --autotest
```
`estrai` riporta i valori con l'origine (A analitico, C calcolato, ZL e S imputato, B
metodica non dichiarata) e segnala: campi ASSENTI (si scende a BDA-IEO, poi USDA); TRACCE
(la cache non porta la soglia: non scrivere zero); parte edibile diversa da 100% (es. fuso
di pollo 66%: il peso nel piano va convertito).
`verifica` confronta kcal, macro e fibra delle righe CREA di `alimenti.csv` con la cache:
esce 0 se coincidono, 1 se differiscono, non modifica nulla. Si esegue dopo ogni
ampliamento (M6, passo 8); non è nel collaudo perché richiede un file opzionale.

### tdee.py
Stima il TDEE (Mifflin-St Jeor + PAL) e propone un `target.csv` di partenza da peso,
altezza, età, sesso e livello di attività. La copia su Drive è archivio e non si usa.
Testato solo contro il paziente fittizio P00 (2040 kcal, coincidente):
`python3 tdee.py --autotest` rifà il confronto e fallisce con `assert` se la formula cambia.
Il valore è SEMPRE da confermare dal nutrizionista: il modulo propone, non decide.
```
python3 tdee.py --peso 80 --altezza 175 --eta 39 --sesso M --attivita leggero
python3 tdee.py ... --piano deficit_lieve --proteine 25 --carboidrati 45 --grassi 30
    --fibra 30 [--condizione menopausa] [--tdee-confermato 2300] [--out target_proposto.csv]
```
`--attivita` usa le chiavi di `PAL`, le stesse di `livello_attivita_dichiarato` del Form A.
`--piano`: `mantenimento`, `deficit_lieve` (-15%), `deficit_moderato` (-25%), `surplus_lieve`
(+10%), `surplus_moderato` (+15%, deciso dal nutrizionista il 22/11/2026); i fattori stanno in
`FATTORI_PIANO` e l'autotest (controllo 10 del collaudo) li verifica tutti sul TDEE di P00.
Senza uno dei cinque dati si ferma e li elenca (mai default); senza argomenti non esegue
più la demo (fino al 23/10/2026 `--help` stampava il caso del paziente fittizio P00). Con `--piano` servono
le tre percentuali (somma 100) e la fibra; `--tdee-confermato` calcola il target sul TDEE
già confermato invece che sulla stima; `--condizione` (LARN) vale solo con `--piano` e si
controlla prima di stampare. Si ferma su peso fuori 30-300 kg, altezza fuori 120-220 cm,
età fuori 18-100 anni (Mifflin-St Jeor è validata sugli adulti) e TDEE confermato fuori
800-6.000 kcal; una stima fuori campo dà un avviso, e con `--piano` serve `--tdee-confermato`. `--out` scrive un `target.csv` leggibile da `carica_target` e non
sovrascrive un file esistente: è una proposta, si usa dopo la conferma.
`proponi_target_csv` legge i LARN da `larn.csv` tramite `larn.py` e **si ferma con errore
se sesso ed età non sono passati** (nucleo, sezione 6). Il parametro `larn={...}`
sovrascrive singoli valori solo con motivazione clinica.

### genera_zona_piano.py — dal piano approvato al PDF
Compila la zona dati del template piano v5 (M3) e genera il PDF. Legge `piano.csv`,
`alimenti.csv`, `nomi_paziente.csv`, `target.csv`, `metadati_piano_vN.json`, il verdetto
della pipeline e, se passato, `orari_pasti.csv`.
```
python3 genera_zona_piano.py --piano piano_vN.csv --target target.csv
    --metadati metadati_piano_vN.json --verdetto verdetto_vN.json
    --template TEMPLATE_..._v5.py
    --out-py CognomeNome_piano_vN.py --out-pdf CognomeNome_piano_vN.pdf
    [--orari orari_pasti.csv] [--mese "Settembre 2026"]
    [--eccezione-etichetta voci.csv --nomi-eccezione nomi.csv]
python3 genera_zona_piano.py --anteprima --piano piano_vN.csv --target target.csv
    --metadati metadati_piano_vN.json --verdetto verdetto_vN.json [--orari ...]
    [--out-anteprima anteprima.md]
python3 genera_zona_piano.py --verifica-impronta --piano ... --target ... --metadati ...
    --verdetto ...
python3 genera_zona_piano.py --autotest [--template TEMPLATE_..._v5.py]
```
- **Verdetto obbligatorio (30/10/2026).** Anteprima, verifica e PDF richiedono `--verdetto`,
  scritto da `pipeline.py --metadati ... --out-verdetto` sugli STESSI piano, target e
  metadati (confronto sul contenuto, non sui byte: il passaggio da Drive non lo rompe;
  fuori dal confronto solo `drive` e `impronta_approvata`). Si fermano se il verdetto
  manca, se ha un bloccante (principio 1: prima si poteva approvare un piano che la
  pipeline dichiarava non presentabile, verificato sul caso 52), se è stato prodotto con
  `--salta-collaudo` o senza `--metadati`, o se piano, target o metadati sono cambiati dopo
  la pipeline: si riesegue la pipeline, che dura meno di un secondo. Le attenzioni del
  verdetto entrano nell'anteprima, quindi nell'impronta: si approvano insieme al piano. Il
  verdetto è un file del piano: va in `drive.altri_file` e la chat B lo chiede allegato.
- **Campi richiesti dal 30/10/2026** (`metadati_piano.py`): `assunzioni` (lista, anche
  vuota; si ferma su una «da_confermare»), `alimenti_desiderati` (lista, anche vuota),
  `drive` con soli riferimenti a file (chiavi `cartella_id`, `piano_csv`, `fascicolo`,
  `metadati`, `verdetto`, `altri_file`; valori nomi di file con estensione o ID di Drive):
  `drive` resta fuori dall'impronta, quindi non può contenere testo; `profili` (lista dei
  profili clinici del registro, `[]` = solo generale).
- **`--anteprima` (PASSO 6, M2):** sempre su FILE, `anteprima_<versione>_<impronta>.md` o
  `--out-anteprima`; in chat stampa solo nome del file e impronta (il 28/10 si era
  approvato un estratto riportato in chat). Senza template e senza PDF, scrive i testi del PDF parola
  per parola, i campi del documento di spiegazione (anche vuoti), assunzioni e alimenti
  desiderati, gli altri campi di primo
  livello dei metadati salvo `drive` e `impronta_approvata` (con il TDEE confermato in
  chiaro), il piano per esteso e, in fondo, il verdetto della pipeline con le attenzioni: giorni, pasti, alternative con titolo, grammatura, nota
  di peso e kcal; le alternative di un pasto a scelta in tutti i giorni strutturati, sempre
  uguali, si scrivono una volta in testa. In fondo l'impronta (SHA-256 dell'anteprima, 12
  caratteri; JSON annidato con chiavi ordinate, quindi indipendente dal loro ordine).
  Sottochiavi non usate dentro `giorni` o `intestazione` si mostrano; quelle che il PDF
  non legge non lo cambiano. La generazione del PDF ricalcola l'impronta e si ferma se
  `impronta_approvata` manca o non coincide: piano, testi o valori cambiati dopo
  l'approvazione. L'impronta comprende le kcal (una voce del database corretta dopo
  l'approvazione ferma il PDF) e gli orari (`--orari` va passato come all'anteprima).
- **Impronte e versioni dello script:** l'impronta dipende dal testo dell'anteprima, quindi
  una modifica alla sua forma la cambia per tutti i metadati (23/10/2026 sera: aggiunta la
  riga `terapia`). Un'impronta approvata con una versione precedente ferma il PDF:
  si rigenera l'anteprima e la si fa riapprovare. Il commit che cambia l'anteprima lo
  dichiara.
- **`--verifica-impronta`:** solo il controllo, senza PDF (non si combina con `--anteprima`
  né con le opzioni del PDF: errore); si lancia in chat B prima del
  documento di spiegazione (M3), che non passa dallo script.
- Kcal da `calcola_riga`, arrotondate alle 10 con la tilde. Totale del giorno = intervallo
  min–max sulle combinazioni colazione×spuntino ammesse dall'abbinamento; ogni altro pasto a
  scelta (es. secondo spuntino) entra con la sua alternativa minima e massima, come scelta
  indipendente.
- **Pasti:** al massimo 5; un pasto senza righe non compare. Con `spuntino2` l'ordine è
  colazione, SPUNTINO (metà mattina), pranzo, SECONDO SPUNTINO, cena; a 4 pasti resta
  colazione, pranzo, spuntino, cena. Se tutti i pasti di un giorno hanno un orario in
  `orari_pasti.csv`, vale l'orario (uno spuntino alle 22:30 va dopo la cena). Il secondo
  spuntino usa la chiave emoji `"spuntino"`: il template non si tocca. «N pasti»
  nell'intestazione è contato dai dati. Un valore di pasto non ammesso ferma lo script.
- Dettaglio dei pasti con nome e nota di peso di `nomi_paziente.csv`; lettere A, B, C...
  nell'ordine della colonna `opzione`.
- Motore grafico copiato byte per byte dal template: si sostituisce solo la zona dati.
- Box target: `kcal_target` da `target.csv`; deficit = `tdee_confermato_kcal` dei metadati
  − target; perdita attesa = deficit × 7 / 7.700 kg/settimana.
- Giorno libero: colazione, spuntino e secondo spuntino come nei giorni strutturati, pranzo
  e cena liberi con le indicazioni dei metadati, totale da `range_kcal_libero`.
- **Si ferma, nominando il problema**, se manca un campo obbligatorio dei metadati (elenco
  in M2, PASSO 6; `versione_piano` e `abbinamento_spuntino` invece non lo fermano) o un
  titolo di piatto,
  se un `food_id` non ha nome paziente, se i giorni di `piano.csv` non coincidono con quelli
  dichiarati, o se un pasto mescola alimenti fissi e alternative.
- **Si ferma sui segnaposto nei testi del paziente** (`_testo_paziente`): obiettivo,
  criterio di rivalutazione, avvertenze, intestazione (nome, età, condizione), indicazioni
  del giorno libero, titoli dei piatti. Fermo se il valore non è testo, se è vuoto o fatto
  solo di spazi e simboli, se il campo INTERO è un segnaposto («non concordato» e varianti,
  «da concordare/definire», «N/D», «N/A», «n.d.» minuscolo, «TBD»…) o un testo d'esempio
  del template v5 o dello schema di M2 («Nome Cognome», «XX kg», «XX anni», «Da rivalutare
  dopo N settimane», «Indicare qui allergie…», «titolo approvato»). Passano frasi vere con
  le stesse parole, sigle e nomi brevi («NA», «Nan», «N.D.», «Gravidanza alla XX
  settimana», «46,XX», «Non note»). `abbinamento_spuntino` = «non concordato» resta ammesso
  (scritto esattamente così): non finisce nel PDF. «Non concordato» ferma invece anche
  `versione_piano`. Elenco dei testi d'esempio CHIUSO: i titoli d'esempio della zona dati
  del template v5 («Nome piatto pranzo», «Colazione dolce 1», «Spuntino 1», «Pasto libero o
  indicazioni»…) passano.
- Fermo, invece di un errore Python, se `giorni`, `intestazione`,
  `indicazioni_giorno_libero` o `titoli_piatti` non sono oggetti; `versione_piano`, se
  c'è, deve essere un numero con o senza «v»/«versione» davanti, anche con lettera finale
  («v3», «3», «versione 3», «2b»), altrimenti fermo («vN», «3 bis», «v1,0»). Se manca, la
  nota del PDF esce «versione » vuota.
- `--autotest` (111 controlli con il template, 106 senza) usa il caso golden 03 con due
  grammature cambiate e target sulle sue giornate (`_piano_di_collaudo`: il caso 03 ha
  bloccanti propri e non arriverebbe all'anteprima), metadati fittizi e verdetti veri della
  pipeline; verifica:
  kcal uguali al calcolatore, motore grafico identico al template, PDF senza segnaposto,
  abbinamento risolto in lettere, fermo su metadato mancante, su ogni segnaposto e testo
  d'esempio, su tipi e versione non validi; passaggio di nomi, sigle e frasi legittime;
  anteprima ripetibile e completa; fermo senza impronta e su titolo, regola operativa,
  giorno libero o grammatura cambiati dopo l'approvazione; impronta invariata se cambia
  solo `drive` o l'ordine delle chiavi del JSON; `--verifica-impronta` che passa e che
  ferma; campi del documento di spiegazione vuoti mostrati; dal 30/10/2026 fermo senza
  verdetto, con un bloccante, con collaudo saltato fuori dall'autotest, su dati cambiati
  dopo la pipeline, su un'attenzione tolta dopo l'approvazione, su assunzioni aperte o
  scritte male, su campi assenti, su testo in `drive`, e le prove al contrario sugli stessi
  campi scritti bene. Gira nel collaudo (controllo 10): con il template v5 accanto alla
  cartella del motore anche `.py` e PDF (serve `pdftotext`), senza solo il resto. Scrive in
  una cartella temporanea e la cancella; restano in /tmp le cartelle che il template v5
  crea a ogni PDF (riga 218, motore grafico congelato: non si tocca).

### riferimenti.py + riferimenti.csv — registro dei riferimenti clinici (30/10/2026)
Le soglie cliniche per profilo stanno in `riferimenti.csv`, non nelle istruzioni né nella
memoria della chat: una riga per profilo e parametro con `valore_min` e/o `valore_max`,
unità, documento, posizione, frase originale, evidenza, popolazione, data di verifica e
stato (`attivo`, `superato` con `sostituito_da`, `da_verificare`); `parametro =
indicazione` per le raccomandazioni senza numero, che si mostrano e non si controllano.
Le righe vengono dalla scheda «Estrazione linee guida» del documento di progetto o dal
documento originale letto in sessione, mai da memoria. **Solo fonti ufficiali** (25/11/2026):
il PDF dell'editore o della società scientifica, letto per intero sul file (non un riassunto
dello strumento web, non una copia di terzi); ogni frase tra «» si controlla parola per
parola sul PDF, e la pagina è quella stampata sul PDF. Se il sito non si apre dalla sessione,
il PDF si chiede allegato al nutrizionista.
- Profili: `generale` (LARN: termine di confronto, da solo non dà avvisi), `over65`, `ipercolesterolemia`,
  `ipertrigliceridemia`, `ipertensione`, `masld`, `diabete_t2`, `sportivo_forza` (R070,
  proteine ≥ 1,6 g/kg/die da Morton 2018, nessun massimo, approvato dal nutrizionista il
  22/11/2026), `obesita` (R080-R082, solo indicazioni senza numero: la linea guida SIO/ISS
  2026, letta per intero il 25/11/2026, non ha valori sui nutrienti). `over65` ha anche
  R012, proteine ≥ 1 g/kg/die (ESPEN 2022 R2, grado B; PROT-AGE concordante; approvato il
  25/11/2026), e R013-R014 sul calo di peso nell'anziano (ESPEN 2022 R79-R82). Li sceglie
  il nutrizionista, nei metadati.
- Proteine per kg (`proteine_g_kg`, 25/11/2026): si verificano solo se i metadati hanno
  `peso_kg` e `altezza_cm` (entrambi; uno solo, o valori non plausibili, bloccano con
  `ANTROPOMETRIA_NON_VALIDA`). Peso di riferimento, decisione del nutrizionista: con BMI ≥ 30
  il peso aggiustato = peso a BMI 25 + 25% dell'eccesso (SOGLI 2026, Clin Nutr
  2026;61:106645, Statement 11: fonte senza grado, dichiarata nella nota di R012); sotto 30
  il peso attuale. Il report del PASSO 7 scrive quale peso ha usato. Senza i due campi la
  soglia si mostra e non si controlla, con l'attenzione `RIFERIMENTI_SENZA_PESO`. Over65 e
  sportivo_forza insieme: vale la soglia più alta.
- Si controllano SOLO i parametri dei profili scelti (nutrizionista, 31/10/2026: «i
  controlli devono scattare solo nelle apposite diete»): un piano con `"profili": []` non ha
  avvisi del PASSO 7, e un parametro che sta solo nel generale (es. sodio, EPA+DHA) non si
  controlla in un piano per ipercolesterolemia. Per i parametri del profilo il generale è il
  termine di confronto: il profilo lo sostituisce solo se più restrittivo (24/10/2026), a
  parità si cita il profilo; tra più profili vale il più restrittivo; le righe con `regola =
  sostituisce` (popolazioni, es. `over65`) sostituiscono comunque.
- Valutazione: sulla media settimanale della settimana reale peggiore (fibra e colesterolo
  come somma, macro e saturi in % dell'energia con Dinkelbach). Calcolati: fibra totale,
  proteine, carboidrati, grassi e, dal 31/10/2026 (`lipidi.csv`), saturi (9 kcal/g) e
  colesterolo; gli altri (zuccheri, sodio, potassio, EPA+DHA, alcol, fibra solubile) escono
  come non verificabili finché il dato non entra nel motore (EPA+DHA è in `lipidi.csv` ma
  sta solo nel profilo generale, che non dà avvisi: resta da rendere calcolabile quando un
  profilo lo chiederà). Avviso, mai blocco (decisione del 30/10/2026).
- Evidenze nuove: riga nuova `attivo`, la vecchia `superato` con `sostituito_da`; niente
  si cancella; poi `python3 riferimenti.py --genera-pagina` (riscrive `RIFERIMENTI.md`,
  la pagina leggibile su GitHub), firme e commit. Il verdetto porta l'impronta del
  registro: un registro cambiato dopo la pipeline ferma anteprima e PDF.
```
python3 riferimenti.py --profili ipercolesterolemia     (apertura della chat A)
python3 riferimenti.py --genera-pagina
python3 riferimenti.py --autotest
```

### metadati_piano.py — controlli sui metadati e verdetto (30/10/2026)
Usato da `pipeline.py` e `genera_zona_piano.py`: formula della conferma «nessuna terapia»
(`valida_nessuna_terapia`), assunzioni, alimenti desiderati, campo `drive`, impronta dei
dati e verdetto (`scrivi_verdetto`, `controlla_verdetto`). Da riga di comando, all'apertura
della chat A:
```
python3 metadati_piano.py --desiderati "petto di pollo" zucchine hamburger
python3 metadati_piano.py --metadati metadati_piano_vN.json
```
Per ogni alimento: presente (con i `food_id`) o ASSENTE dal database. Confronto a parola
intera, singolare e plurale («zucchina» trova «Zucchine», «pasta» NON trova «pastorizzato»):
nel dubbio un falso «assente», che si vede, piuttosto che un falso «presente», che nasconde
un alimento mancante. Un nome generico trova più voci: si sceglie in composizione.
`autotest()` (45 prove) gira nel collaudo.

### verifica_fonti.py — ogni valore contro la sua scheda (04/11/2026)
Confronta le celle del database con le schede CREA e BDA-IEO in cache. Le differenze note stanno
in `differenze_note.csv` con il loro stato (`legittima`, `da_esaminare`); il controllo 14 del
collaudo si ferma su ogni differenza non elencata. Le celle da USDA non sono in cache: non sono
coperte. Nessun valore si scrive a mano: si estrae dalla scheda, e la scheda deve essere stata
letta sull'originale.

### tabella_alimenti.py — tabella di tutti gli alimenti (04/11/2026)
`python3 tabella_alimenti.py --genera-pagina` riscrive `TABELLA_ALIMENTI.md` da `alimenti.csv`,
`lipidi.csv` e `gap.csv`: valori, fonte e dati mancanti di ogni alimento. Si legge lì e non nel
nucleo, che tiene solo le regole. Il controllo 12 si ferma se la pagina non coincide con i CSV.

### genera_scheda_cucina.py — scheda per chi cucina (04/11/2026)
Settimana e tabelle di conversione, in due o tre pagine, tutte calcolate da piano, metadati e
`alimenti.csv` (M3, sezione 3). Richiede lo stesso verdetto e la stessa impronta del PDF.
`python3 genera_scheda_cucina.py --piano ... --target ... --metadati ... --verdetto ...
[--orari ...] [--eccezione-etichetta voci.csv --nomi-eccezione nomi.csv] [--esclusioni
esclusioni.json] --out-pdf scheda.pdf [--out-html scheda.html]`. Senza `--out-html` la pagina
misurata sta in una cartella temporanea (11/11/2026: prima TypeError); senza nessuna delle due
uscite si ferma. Tabelle: carboidrati (girata dal 22/11/2026: una riga per porzione del
piano, una colonna per alternativa, M3), pesce, carni e affettati (11/11/2026; gli affettati, ruolo
salume, con «*» e la nota sul sale), verdure. `--esclusioni` (04/11/2026,
facoltativa): file fuori dal repository e dai metadati, con `escludi_food_id`,
`massimo_g_a_pasto`, `verdure_crude_ammesse` e, dal 22/11/2026, `tabelle` (quali tabelle
includere tra carboidrati, pesce, carni, verdure; senza il campo tutte e quattro; valore non
previsto, elenco vuoto o ripetizioni fermano; `tabelle_conversione.TABELLE_SCHEDA`,
`tabelle_scelte`; M3 sezione 3 bis); campo non previsto, `food_id` sconosciuto o voce
vietata presente nel piano fermano la scheda. Le voci da etichetta passano con gli stessi controlli di
`genera_zona_piano.py`: compaiono nella settimana con nome e nota di peso, mai nelle tabelle di
scambio; non dichiarate, la scheda si ferma. Stampa righe, scarti in kcal e
verdure del piano fuori elenco. Filtro di sicurezza (`tabelle_conversione.Filtro`, 04/11/2026):
uno scambio compare solo con scarto entro il 2,5% delle kcal del target e se, nei giorni reali
della voce, con un secondo scambio al limite nessuno scenario supera il ±10% con due scambi uguali. Le verdure si dividono in fasce di
energia per gruppo: una verdura del piano non sparisce, al massimo risulta «senza scambio». Il PDF richiede Chromium con Playwright. `adatta` prova su ogni
pagina i `LIVELLI` (spazi, poi scrittura fino a 9 punti per gli ingredienti), sempre sulla stessa griglia;
con tre pagine, se le tabelle non entrano nella terza, `tre_pagine` riprova con i blocchi finali
(`SPOSTABILI`: Verdure, poi Carni e affettati) in coda alla pagina 2 (`in_coda`), dal meno al più
spostato, prima di fermarsi (11/11/2026);
se due pagine non bastano prova tre, dividendo la settimana dove la scrittura resta più
pari; se non basta si ferma. Si ferma anche se una quantità o un testo escono dal riquadro. La misura
è alla larghezza di stampa (180 mm) e il PDF si controlla: ogni pagina deve avere il suo «n/N». Riporta pagine, livello e punti. L'HTML senza `--out-pdf` non
è misurato.

### genera_spiegazione.py — documento di spiegazione (30/10/2026)
Genera il PDF del documento di spiegazione solo dopo i controlli: impronta approvata (come
`--verifica-impronta`), motore grafico e intestazione dello studio identici al template,
6 sezioni numerate 1-6 con almeno un paragrafo, nessun segnaposto o testo d'esempio
(«testo placeholder», «XX», «N settimane», «Nome Cognome»…), nessuna parentesi quadra
(etichette `[dedotto]`/`[piano]`/`[fascicolo]` o alternative del modello), nome del paziente
assente dal corpo. Legge la zona dati senza eseguirla (`ast`).
```
python3 genera_spiegazione.py --py CognomeNome_spiegazione_vN.py
    --template TEMPLATE_SpiegazioneDieta_StudioTaglialatela_v1.py
    --piano piano_vN.csv --target target.csv --metadati metadati_piano_vN.json
    --verdetto verdetto_vN.json [--orari ...] --out-pdf CognomeNome_spiegazione_vN.pdf
python3 genera_spiegazione.py --autotest --template TEMPLATE_SpiegazioneDieta_..._v1.py
```
Limiti dichiarati: non giudica i contenuti né il registro oltre al nome (seconda persona e
deduzioni cliniche restano all'approvazione del testo intero, M3).

### larn.py + larn.csv — riferimenti per sesso, età e condizione
`larn.csv`: `gruppo, sesso, eta_min, eta_max, condizione, larn_* (8 colonne), nota`.
Fonte: **LARN V revisione, SINU 2024** (tabelle riassuntive di sinu.it/larn/, trascritte il
19/09/2026); si usa la V revisione, non la IV. Copre 11-14, 15-17, 18-64, 65-74 e ≥75 anni
per entrambi i sessi, più `menopausa`, `gravidanza`, `allattamento`. Sotto gli 11 anni il
modulo si ferma: i LARN pediatrici non sono caricati.
`python3 larn.py` stampa cinque casi tipici; `riferimenti(sesso, eta, condizione)` dà i
valori e la nota della riga usata.
Valori da tenere presenti nell'adulto: B12 **4,0 µg** (non 2,4: un piano adeguato con 2,4
può non esserlo), folati **330 µg**, calcio **950 mg** (1100 dai 65 anni e in
post-menopausa). Donna in età fertile: ferro **18 mg**, zinco 9 mg, vitamina C 85 mg.

---

## 3. CASI GOLDEN

In `motore-calcolo/golden/`, una sottocartella per caso con `piano.csv`, `target.csv`,
`atteso.json` (valori attesi più `descrizione`, cosa copre, e `riferimento`, come è stato
validato).

- **01_base** — giornata reale validata (P01, lunedì), riprodotta al decimale su tutti i
  pasti: legumi lessati a peso cotto, pesce a peso crudo.
- **02_legumi_inscatolati** — legumi e pesce in scatola e olive a peso netto nella stessa
  giornata; esercita anche il percorso «macro fuori tolleranza».
- **03_scelta_colazione_spuntino** — colazione e spuntino a 2 alternative, pranzo e cena
  fissi: verifica minimo/massimo per nutriente di `scelte_multiple.py`.
- **04_limite_tolleranza** — target tarati sul confine ±5 punti (scarti +4.999/+5.001), non
  un piano realistico. Limite dichiarato: non distingue un confine incluso da uno escluso
  scritto male esattamente a scarto 5.000.
- **05_livelli_colazione_misti** — 2 giorni con colazioni diverse, entrambi dentro
  tolleranza su kcal e macro: fermato solo dalla regola strutturale del PASSO 6.
- **06_livelli_incoerenti_tra_pasti** — colazioni standard con spuntini rinforzati, giorni
  identici: solo il riconoscimento del livello vede l'incoerenza. Dal 29/10 anche la
  giornata reale S2 + SPrA a −6,26 punti di carboidrati (prima dichiarata −4,69).
- **07_micro_basso_giorno_ok_settimana** — calcio al 65% LARN il giorno 1, all'85% in
  media: nessun rilievo sul calcio (né giornaliero né settimanale), exit 0. Protegge il
  giudizio settimanale dei micronutrienti.
- **08_giorno_fuori_settimana_ok** — giorno a -6,96% kcal, media dentro: attenzione
  `KCAL_FUORI_TOLLERANZA`, non bloccante, exit 0.
- **09_settimana_fuori_tolleranza** — media a -6,96%: bloccanti
  `SETTIMANA_KCAL_FUORI_TOLLERANZA` e `SETTIMANA_MACRO_FUORI_TOLLERANZA`, exit 1. Senza
  questo caso un motore che non blocca più nulla passerebbe la suite.
- **10_giorno_oltre_limite_sicurezza** — giorno a -11,98% con media dentro: bloccante
  `GIORNO_KCAL_OLTRE_LIMITE_SICUREZZA`, exit 1.
- **11_formati_confezione_violati** — fiocchi di latte 100 g (vaschette 200/400):
  attenzione `FORMATO_CONFEZIONE_NON_RISPETTATO`, non bloccante. Altri casi la contengono
  anch'essi, perché i loro input di test non seguono i formati commerciali. Dal 23/10/2026
  i casi 06, 13, 36, 39, 42, 43 usano il catalogo ai formati (grammi aggiornati nei loro
  piani; caso 42 con LARN calcio 1100 per tenere la media minima sotto l'80%); i casi 12 e
  14 hanno ancora i grammi vecchi, irrilevanti per ciò che proteggono (12 confronta solo i
  totali, 14 si ferma al PASSO 1). Limite: i casi «nessun avviso perché…» (36, 42, 44)
  proteggono la regola solo se la media minima del calcio resta sotto l'80%, e la suite
  non lo verifica.
- **12_cinque_pasti** — un giorno a 5 pasti; totali congelati pasto per pasto, secondo
  spuntino compreso (verificati a mano da `alimenti.csv`).
- **13_secondo_spuntino_non_uniforme** — secondo spuntino solo nel giorno 1: unico
  bloccante `STRUTTURA_NON_UNIFORME`.
- **14_pasto_non_ammesso** — `spuntino 2` con lo spazio: unico bloccante
  `PASTO_NON_AMMESSO`.
- **15_accoppiamenti_vietati** — latte + yogurt in colazione (solo scenario A), pollo +
  merluzzo a cena: due attenzioni. Controllo negativo: yogurt e latte alternative dello
  stesso spuntino non scattano.
- **16_accoppiamenti_alimento_preciso** — pasta + merluzzo (A04) e parmigiano + mozzarella
  (A03): due attenzioni. Negativo: pasta integrale + alici con un solo formaggio.
- **17_carne_pasta_frutta_secca** — pasta + vitellone (A05), noci + nocciole nello stesso
  spuntino (A06): due attenzioni. Negativi: pasta integrale + pollo; mandorle a colazione e
  noci allo spuntino.
- **18_eccezione_etichetta_dichiarata** — voce da etichetta fittizia passata con
  `--eccezione-etichetta`: attenzione `ALIMENTO_FUORI_DATABASE_SU_RICHIESTA`, exit 0.
- **19_alimento_fuori_database** — la stessa voce non dichiarata: unico bloccante
  `FOOD_ID_SCONOSCIUTO`.
- **20_gravita_interazioni** — «Alta» con la maiuscola blocca come gravità alta; «bassa» e
  «media» (con «Nutriente» e «Zinco_mg» maiuscoli) si dichiarano; «grave», il nutriente «calcio» e
  il tipo «alimento» bloccano; un `food_id` inesistente si dichiara.
- **21_eccezione_riusa_voce_ufficiale** — eccezione con il `food_id` dei pomodori: unico
  bloccante `ECCEZIONE_ETICHETTA_NON_VALIDA`.
- **22_eccezione_valore_non_valido**, **23_eccezione_riga_corta**,
  **24_eccezione_valore_negativo**, **25_eccezione_macro_non_plausibili** — eccezione con
  calcio «nan», con una riga corta, con kcal negative, con macro a 90 g ciascuno: unico
  bloccante `ECCEZIONE_ETICHETTA_NON_VALIDA`.
- **26_eccezione_somma_esattamente_100** — etichetta con somma esattamente 100 g: passa
  (confine della soglia di plausibilità).
- **27-32, distribuzione del calcio** (`DISTRIBUZIONE_CONCENTRATA`, piani da 5-6 giorni):
  27 calcio al 29,8% in 4 giorni su 6, rilievo (soglia del 30%); 28 presente in esattamente
  3 giorni (30,65%), nessun rilievo; 29 spuntino a scelta, presente solo nello scenario
  massimo, rilievo (conta il minimo); 30 media adeguata (87%) ma concentrata, rilievo senza
  `MEDIA_SOTTO_LARN`; 31 giorno esattamente al 30,0% del LARN 950, presente; 32 piano di 5
  giorni, nessun rilievo (minimo 6 giorni).
- **33-44, avviso del livello rinforzato** (`VALUTARE_LIVELLO_RINFORZATO`): 33 media al
  79,9%, avviso; 34 all'80,03%, nessun avviso; 35 media sotto l'80% solo nello scenario
  minimo, avviso (e nessun `MEDIA_SOTTO_LARN`, che guarda il massimo); 36 livello
  rinforzato già scelto, nessun avviso; 37 presente in esattamente 3 giorni con media
  adeguata, nessun avviso; 38 piano di 5 giorni, nessun avviso; 39 solo la colazione
  rinforzata, avviso (più il blocco `LIVELLO_INCOERENTE_TRA_PASTI`); 40 piano senza
  spuntino con colazione rinforzata, nessun avviso; 41 media esattamente all'80,0%, nessun
  avviso; 42 secondo spuntino standard, nessun avviso (non conta), resta il blocco; 43
  colazione fuori catalogo, avviso; 44 rinforzato parziale, nessun avviso.
  Limite dichiarato (31 e 41): l'arrotondamento a 6 decimali dei confronti non è protetto da
  nessun caso.
- **45_nessuna_terapia_dichiarata** — il piano del 36 con `nessuna_terapia` (la fonte):
  `TERAPIA_NON_DICHIARATA` diventa `TERAPIA_DICHIARATA_ASSENTE`, il resto uguale al 36.
- **46_nessuna_terapia_con_farmaci** — il piano del 20 con i suoi file di terapia e
  `nessuna_terapia`: i verdetti del 20 più il bloccante `TERAPIA_CONTRADDITTORIA`.
- **47_atwater_falso_positivo_noto_nel_piano** — il 36 con aglio 5 g a cena: nessun
  `ATWATER_SEGNALATO`.
- **48_atwater_etichetta_incoerente** — il 18 con la voce da etichetta a grassi 0,2 g (kcal
  invariate, scarto -25,5%): `ATWATER_SEGNALATO`, il resto uguale al 18.
- **49_nessuna_terapia_senza_fonte**, **50_nessuna_terapia_senza_fonte_con_farmaci** —
  `nessuna_terapia` vuota (o solo spazi): bloccante `TERAPIA_CONTRADDITTORIA`; nel 50 i file
  di terapia del caso 20 si valutano comunque e tutti i suoi verdetti restano.
- **51_macro_scelte_giornate_reali** — 6 giorni diversi con colazione, spuntino e secondo
  spuntino a scelta: il calcolo vecchio dichiara la media dei carboidrati in tolleranza
  (−4,25), la settimana reale peggiore è a −5,74 (`SETTIMANA_MACRO_ESTREMO_FUORI`). Fallisce
  con il motore precedente al 29/10/2026.
- **52_abbinamento_restringe_giornate** — il caso 06 con l'abbinamento dei metadati (S2 solo
  con SPrB): 7 giornate su 8, le attenzioni sui macro spariscono. `regressione.py` verifica
  a parte che `--metadati` arrivi dalla riga di comando.
- **58, 60** (aggiornati il 31/10/2026) — con `lipidi.csv` i saturi diventano calcolati:
  un RIFERIMENTO_FUORI in più (58: 11,5% contro 7%; 60: 10,7% contro 10%).
- **63_saturi_oltre_7_ipercolesterolemia**, **64_saturi_sotto_7_prova_al_contrario** —
  stesso piano di 2 giorni, parmigiano 24 g o 18 g: saturi 7,3% (avviso) o 6,6% (nessun
  avviso), valori ricalcolati a parte sui CSV.
- **65_saturi_alti_senza_profilo** — il piano del 63 con `"profili": []`: nessun avviso del
  PASSO 7 (regola del 31/10/2026).
- **66_nessuna_interazione_nota** — levetiracetam a due orari dichiarato senza interazioni
  con la fonte (attenzione con la fonte, nessun «non coperto») e un principio non coperto a
  due orari (un solo rilievo).
- **67_nessuna_interazione_non_valida** — dichiarazione senza fonte, con target, separazione
  e gravità sbagliati, o insieme a un'interazione vera: blocca.

**Tipi di caso.** `fisso` e `scelta_multipla` si deducono dal piano (presenza di
`gruppo_scelta`). `pipeline` è l'unico DICHIARATO, da un `pipeline.json` nella cartella del
caso, che porta anche le opzioni di esecuzione (`deroga_struttura`, `farmaci`,
`interazioni`, `orari`, `eccezione_etichetta`, `nessuna_terapia`). I casi `pipeline`
congelano i VERDETTI (passo, codice del rilievo, codice di uscita), non i numeri.

**Limite di copertura.** I casi toccano solo gli alimenti dei rispettivi piani: una
modifica ai valori di carni e pesci non presenti passa la suite. La intercetta il controllo
5 del collaudo, non la regressione.

Una regola nuova si verifica anche al contrario: togliendola, la suite deve diventare rossa
sul caso che la sorveglia. Un errore di un caso reale che il motore non ha intercettato
diventa un nuovo caso golden.

---

## 4. DATABASE ALIMENTI E GERARCHIA FONTI

**Stato:** 169 alimenti verificati e tracciati alla fonte; il numero vincolante è
`EXPECTED_ALIMENTI_COUNT` in `collaudo.py`. Conformità kcal/macro/fibra a CREA:
`python3 cerca_crea.py verifica`.

**Criterio «Key Foods»:** un alimento si aggiunge solo quando un piano reale lo richiede e
non è già presente. Oltre le 150 voci solo su richiesta esplicita del nutrizionista.

**Gerarchia fonti — congelata, non riaprire:**
1. **CREA eTCA 2019** (alimentinutrizione.it) — kcal, macronutrienti, fibra, minerali. Le
   kcal si LEGGONO da CREA, mai ricalcolate con 4/4/9 (CREA usa il metodo Southgate, scarto
   fisiologico noto del 4-8% rispetto ad Atwater).
2. **BDA-IEO** — vitamina D, folati, B12 e minerali non coperti da CREA.
3. **USDA FoodData Central** — residuale, quando le prime due tacciono. Mai per le kcal.

**Eccezione INSA** (tabella nazionale portoghese, Base de Dados da Composição de Alimentos,
INSA, v 7.1 – 2026; citazione della fonte obbligatoria per licenza). SOLO per decisione del
nutrizionista, voce per voce, quando le tre fonti sono incoerenti tra loro e INSA ha la
stessa specie e lo stesso stato (crudo/cotto). Mai per kcal e macro, che restano CREA; dal
31/10/2026 (decisione del nutrizionista) vale anche per acidi grassi e colesterolo di
`lipidi.csv`, in proporzione ai grassi CREA della voce. In `fonte` si scrive `INSA(...)`,
in `codice_fonte` `INSA<cod>`. Righe in eccezione: 122800 sardine (micronutrienti; acidi grassi e colesterolo in attesa della tabella INSA, oggi in
`gap.csv`; candidato alternativo, solo se letto sull'originale: Bandarra et al., J Food Sci
1997;62(1)). Un valore letto da un riassunto non entra nel database.

**Eccezione etichetta — solo su richiesta esplicita del nutrizionista, mai nel database.**
I valori di un'etichetta non entrano in `alimenti.csv`. Quando il nutrizionista lo chiede
per un piano, le voci da etichetta (TUTTE le colonne di `alimenti.csv`, `food_id` nuovo,
fonte compilata) vanno in un file a parte, fuori dalla cartella del motore, passato con
`--eccezione-etichetta` alla pipeline e, con il nome paziente in `--nomi-eccezione` (solo
per quelle voci), a `genera_zona_piano.py`. Il motore:
- tratta una voce da etichetta non dichiarata come `food_id` sconosciuto: blocca;
- blocca il file (`ECCEZIONE_ETICHETTA_NON_VALIDA`) se mancano colonne, se una riga ha
  campi in più o in meno, se `food_id`, nome o fonte sono vuoti, se un valore non è un
  numero finito e non negativo, se un `food_id` è duplicato o riusa una voce ufficiale (un'eccezione
  non sovrascrive un dato verificato), se proteine + carboidrati + grassi + fibra superano
  100 g per 100 g (soglia del nutrizionista, SOLO per le etichette: CREA esprime i
  carboidrati in equivalenti di monosaccaridi e voci verificate superano 100, es. pop corn
  109,2 g; non estenderla al database);
- dichiara l'eccezione al PASSO 1 (`ALIMENTO_FUORI_DATABASE_SU_RICHIESTA`), tratta come
  gap i micronutrienti a zero (totali sottostimati) e avvisa che gli accoppiamenti non
  controllano quelle voci.
Il file vale per quel piano: non si salva nel repository. Va dichiarato nella tabella di
approvazione (M2, PASSO 6).

**Il terzo livello va usato davvero.** CREA non pubblica calcio, ferro, vitamina D, folati
e B12 per pesci e carni. Quando una fonte tace su un campo si scende di livello, sempre.
Prima di dichiarare un gap si interroga la cache con `cerca_cache.py`.

**Tolleranze:** ±5% sulle kcal totali · ±5 punti percentuali sui macronutrienti.

---

## 5. SCHEMA CSV — CONGELATO, non modificare le colonne

**alimenti.csv** (valori per 100 g di parte edibile)
`food_id, nome, categoria, fonte, codice_fonte, data_verifica, kcal_100g, proteine_g,
carboidrati_g, grassi_g, fibra_g, calcio_mg, ferro_mg, vitamina_d_ug, folati_ug,
vitamina_b12_ug, zinco_mg, magnesio_mg, vitamina_c_mg`

**piano.csv** — `giorno, pasto, food_id, grammi` [+ `gruppo_scelta, opzione`, opzionali].
Pasti ammessi: `colazione | spuntino | pranzo | spuntino2 | cena`, al massimo 5.
`spuntino2` = secondo spuntino: minuscolo, tutto attaccato, senza spazi (altrimenti
`PASTO_NON_AMMESSO`).

**target.csv** — `parametro, valore`
**farmaci_paziente.csv** — `principio_attivo, nome_commerciale, orario_assunzione, note`
**interazioni.csv** — `principio_attivo, tipo_target, target, meccanismo, separazione_ore, gravita`
**orari_pasti.csv** — `giorno, pasto, orario (HH:MM)`

### File affiancati — fuori dallo schema congelato
Un dato nuovo va in un file affiancato, mai in una colonna nuova. Nessuno contiene valori
nutrizionali precalcolati (principio 2): chi dichiara alimenti dichiara solo ingredienti,
e i valori si ricalcolano da `alimenti.csv`.

**gap.csv** — `food_id, nome, nutriente, motivo` (sezione 6).

**lipidi.csv** (31/10/2026, decisioni del nutrizionista dello stesso giorno) — `food_id,
saturi_g, monoinsaturi_g, polinsaturi_g, epa_g, dha_g, colesterolo_mg, fonte, codice_fonte,
origine_dato, metodo, data_verifica`, per 100 g di parte edibile. Letto da `lipidi.py` e
aggiunto a ogni voce del database da `calcolatore.carica_alimenti()`; entra nelle giornate
componibili (`scelte_multiple.NUTRIENTI`).
- Cella vuota = dato mancante, e solo così: ha la sua riga in `gap.csv` (nutriente = nome
  della colonna) e il totale esce sottostimato. Zero = zero vero (tracce, zero biologico,
  decisione). Voce senza riga = tutte e sei le colonne in `gap.csv` (controllo 12).
- Fonti e metodi (scritti voce per voce nella colonna `metodo`): scheda BDA-IEO dichiarata
  in `codice_fonte` o con lo stesso alimento (30 voci accettate in blocco); se i grassi della
  scheda differiscono da `alimenti.csv`, acidi grassi in proporzione ai grassi di
  `alimenti.csv`, colesterolo invariato (legumi cotti e in scatola dalla scheda del secco o
  dello scatolame, aglio, macinato, fave, scarola); vitello da USDA 173826 (lombata magra:
  USDA non ha il filetto); pere e pesche a zero, yogurt greco 0% acidi grassi a zero e
  colesterolo USDA 170894, albume dalla scheda BDA 1801_2 (tracce). `origine_dato` dice se
  i saturi della BDA sono analitici o calcolati da un alimento simile (accettati, con
  l'origine registrata). EPA/DHA assenti dalla scheda: zero biologico per i vegetali, gap per
  gli alimenti di origine animale.
- Aperti (in `gap.csv`): sardine 122800, in attesa di INSA 882; EPA/DHA di tacchino petto,
  tacchino fesa e bufala. Mozzarella di bufala
  11796: acidi grassi della scheda BDA incoerenti, dal 04/11/2026 in proporzione dalla
  mozzarella di vacca BDA 1718_2 (decisione del nutrizionista).
- Report: la pipeline mostra in TUTTI i piani saturi (g e % dell'energia), colesterolo ed
  EPA+DHA per giorno e come media settimanale (sezione LIPIDI, dopo il PASSO 3); gli avvisi
  solo al PASSO 7 per i profili che li chiedono (saturi: ipercolesterolemia R020 < 7%,
  diabete_t2 R052 < 10%; colesterolo: ipercolesterolemia R021 < 300 mg).
- Voce da etichetta: i lipidi non ci sono, valgono 0 e diventano gap.

**larn.csv** — vedi `larn.py`.

**formati_confezione.csv** — `food_id, nome_riferimento, unita_g, tolleranza_g, fonte, stato`.
`unita_g` è una lista separata da `|` (es. `125|150|170`). Alimento PRESENTE = vincolato a
confezione intera o multiplo; ASSENTE = porzione libera. `stato`: `confermato`,
`da_confermare` o `familiare` (scatolame, 04/11/2026: il formato converte le scatole in
grammi ma non vincola né segnala, perché una scatola si divide in famiglia).

**scambi_frutta.csv** — `food_id, nome_riferimento, grammi_porzione, stato`. Porzioni di
frutta equivalenti in energia (riferimento banana 100 g), per la tabella di scambio del
documento di spiegazione.

**scambi_carboidrati.csv, scambi_pesce.csv, scambi_carni.csv** — stesso schema. `grammi_porzione` = grammi
equivalenti a 80 g di pasta cruda (parità di carboidrati), a 100 g di merluzzo o a 100 g di
petto di pollo (parità di proteine; carni dall'11/11/2026, ruoli ammessi carne e salume),
arrotondati a 5 g. Riferimenti e nutriente in `tabelle_conversione.TABELLE_GRAMMI`. Non si scrivono a mano: `python3 tabelle_conversione.py
--rigenera` li ricalcola da `alimenti.csv`; se il database cambia, il controllo 13 si ferma
finché non lo si esegue. `da_confermare` = compare come riga se è nel piano, non come
alternativa; `solo_piano` = lo stesso, per decisione del nutrizionista (quinoa e piadina;
dal 22/11/2026 tutti i carboidrati tranne pasta, riso, pane comune e patate).

**scambi_verdure.csv** — `food_id, nome_riferimento, uso, stato`. `uso`: `crude`, `cotte`,
`entrambe`. Scambio a parità di peso. Si segnalano da sole le voci da almeno 5 g/100 g di
carboidrati o di fibre (costanti in `tabelle_conversione.py`).

**nomi_paziente.csv** — `food_id, nome_paziente, nota_peso`. Nome leggibile dell'alimento
nel PDF e nota di peso (`crudo`, `sgocciolato e sciacquato`, `cotto`, `peso netto di
confezione`, `crude, peso sgusciato`...). Solo testo. **Un alimento nuovo fa fallire il
collaudo finché non ha la sua riga qui** (controllo 6): passo finale di ogni ampliamento
(M6).

**colazioni_spuntini.csv** — `alternativa_id, livello, tipo, ingredienti_food_id_grammi, nota`.
Catalogo di 4 colazioni + 2 spuntini per livello: `standard` (S1/S2/D1/D2 + SPA/SPB) e
`rinforzata_calcio` (Sr1/Sr2/Dr1/Dr2 + SPrA/SPrB). Si legge con `python3
struttura_pasti.py`. La scelta tra standard e rinforzato è UNA SOLA DECISIONE PER L'INTERO
PIANO SETTIMANALE, mai giorno per giorno (dettaglio in M2). Non si riempie di alternative:
quelle stanno nella libreria. Grammi nei formati di confezione (controllo 7 del collaudo;
dal 23/10/2026: S1 uova 104 g, S2 fiocchi 200 g + pane 45 g, D2 e SPA yogurt 125 g, SPrB
yogurt 250 g + nocciole 5 g). Il riconoscimento del livello confronta i grammi esatti: un
piano composto con il catalogo precedente risulta fuori catalogo.

**Libreria degli accoppiamenti** — `moduli_pasto.csv` (129 blocchi pranzo/cena) e
`moduli_colazione.csv` (55 blocchi colazione | spuntino), schema
`modulo_id, nome, categoria, tag, ingredienti_food_id_grammi`.
- **Tag scritti nel file**, pranzo/cena: halal_ok · mensa_ok · vegetariano · legumi ·
  pesce · carne · pratico. *pratico* = piatto unico freddo o da portar via (insalata,
  insalatona, bowl, cereali freddi, panino) o con la proteina già pronta (scatolame,
  affettati, latticini freschi, uova sode, legumi in scatola). *mensa_ok* = primo semplice
  (pasta o riso con legumi, pomodoro, verdure o tonno) o secondo semplice di pollo,
  tacchino, pesce bianco o uova con contorno. Colazioni/spuntini: dolce · salata ·
  halal_ok · vegetariano · carne.
- **Tag calcolati**, solo pranzo e cena, ricavati a ogni esecuzione dai valori ricalcolati
  (soglie decise dal nutrizionista il 21/10/2026): **vitD** ≥ 5 µg, **calcio** ≥ 300 mg,
  **leggero** ≤ 450 kcal. Non si scrivono nel file: scritti a mano fanno fallire il
  collaudo (controllo 8).
Si legge con `python3 moduli_pasto.py`.
- Raccoglie gli ACCOPPIAMENTI VALIDI di tutti i piani fatti, per non ricomporre ogni volta
  pasti mal accoppiati; nessun tetto al numero di blocchi.
- Un blocco entra solo se il suo NUCLEO non c'è già: alimenti portanti (proteine, cereali,
  patate, latticini, legumi, frutta secca, dolci); verdura, frutta e condimenti si
  scambiano e non contano.
- È una BASE DI PARTENZA da scalare, non un sostituto del calcolo caso per caso.
- Un blocco che viola una regola di accoppiamento si toglie.

**ruoli_alimenti.csv** — `food_id, ruolo`. Un ruolo per voce: carne, salume, pesce,
molluschi_crostacei, uova, legumi, latte, yogurt, formaggio, cereale, patate, verdura,
frutta, frutta_secca, condimento, dolce, bevanda (22/11/2026, caffè espresso). Più fine della `categoria` di `alimenti.csv`.
Patate e patata dolce hanno un ruolo proprio (portano carboidrato, non contorno); i piselli
sono legumi; il mais dolce è cereale. Ogni voce nuova del database richiede la sua riga
qui (controllo 8).

**accoppiamenti_vietati.csv** — `regola_id, ruoli_a, ruoli_b, motivo, data_decisione, pasti`.
Più voci separate da `|`, ciascuna un ruolo o un `food_id`. `pasti` (vuota = tutti) limita
la regola a certi pasti; nella libreria un blocco `spuntino` vale per spuntino e spuntino2.
Regole attuali:
- A01 latte + yogurt
- A02 carne o salume + pesce o molluschi/crostacei
- A03 due formaggi diversi
- A04 merluzzo + pasta (semola o integrale)
- A05 carne rossa o maiale + pasta (vitellone, manzo, vitello, maiale, trippa); pollo e
  tacchino ammessi; i salumi NON sono inclusi
- A06 due tipi di frutta secca nello stesso pasto (in pasti diversi ammessi; i semi di lino
  hanno ruolo frutta_secca e contano)
Nuove coppie: si aggiungono man mano, durante la stesura delle diete.

---

## 6. GAP DICHIARATI

Lo schema non sa rappresentare «dato non disponibile»: un nutriente che la fonte non
pubblica finisce a 0 e viene sommato come assenza reale. `gap.csv` elenca le celle il cui
zero è un dato mancante; `calcolatore.py` marca il totale con ⛔ TOTALE SOTTOSTIMATO ed
elenca le voci responsabili.

Un valore sotto l'80% LARN con quel flag NON è una carenza accertata: prima di intervenire
clinicamente, verifica se dipende dal gap.

**Stato (verificato sul file il 10/11/2026):** 21 righe. Micronutrienti, 8 su 4 alimenti —
latte parzialmente scremato (vitamina D, B12), orata (vitamina D), salmone affumicato
(vitamina D), trippa (vitamina D, B12, folati, zinco). Lipidi, 13 (vedi `lipidi.csv`,
sezione 5; dal 10/11/2026 anche saturi, mono e poli del minestrone cotto).

**Fave secche cotte — caso a parte:** minerali e folati presi dalla voce BDA delle fave
CRUDE (proxy), quindi probabilmente SOVRASTIMATI. Non usarle come fonte portante di ferro o
folati.

Obiettivo: non «zero gap», ma **zero gap taciuti**.

---

## 7. RECUPERO USDA

**Chiave API:** non è qui (repository pubblico): sta nel nucleo M0. La `DEMO_KEY` (10
richieste/ora, quasi sempre esaurita) non si usa per un blocco di gap.

Ogni valore recuperato si scrive in `alimenti.csv` con fonte tracciata (es.
`CREA+BDA-IEO+USDA`), si toglie la riga da `gap.csv`, si rieseguono collaudo e
regressione. Ciò che nemmeno USDA copre resta in `gap.csv`.

**Verifica della derivazione — obbligatoria.** Un valore non si accetta dal solo
`/foods/search`: va controllato su `/v1/food/{fdcId}`, campo `foodNutrientDerivation`.
- **codice Z «Assumed zero»** → assunzione, non dato: non chiude il gap.
- **codice NC «Calculated»** → ricalcolato, non misurato: mai per le kcal.
- **dataPoints: 0** → senza campioni analitici: utilizzabile (livello 3 residuale), ma
  dichiarato come debole.

**Valori USA non trasferibili.** Il latte USDA porta vitamina D per la fortificazione
obbligatoria statunitense, assente nel latte italiano standard: non importarla, maschera la
carenza strutturale che il piano deve dichiarare. Stessa cautela per ogni alimento
arricchito per obbligo negli USA (cereali da colazione, farine, bevande vegetali, latti
fermentati). Nella cache BDA-IEO usare i FIOCCHI DI MAIS (CORNFLAKES) «non fortificati» per
i prodotti italiani standard.

**Audit da fare:** i 35 valori di magnesio scritti il 28/07/2026, presi prima della regola
sulla derivazione: controllare i loro `fdcId` (alcuni potrebbero essere imputati anziché
analitici).

---

## 8. CASI RISOLTI — non riaprire

**Atwater, doppio criterio.** `coerenza.py` segnala solo se lo scarto supera **sia** il
12% relativo **sia** 8 kcal/100 g in assoluto. Falsi positivi noti, attesi (quattro):
- **AGLIO** (`005000`) — atteso -15,5%, scarto 8,20 kcal: appena sopra soglia;
- **CARCIOFI** (`005120`) — atteso -31,5%, scarto 10,4 kcal: Southgate conta la fibra; kcal
  e macro coincidono con la scheda CREA;
- **SEMI DI LINO** (`9600_1`) — atteso -15,7%, scarto 70 kcal: BDA-IEO calcola l'energia
  «con fibra».
- **CAVOLI DI BRUXELLES** (`005170`) — atteso -18,9%, scarto 8,9 kcal: Southgate conta i 5 g
  di fibra; kcal e macro coincidono con la scheda CREA (28/10/2026).
Dal 23/10/2026 l'elenco sta nel codice (`coerenza.ATWATER_FALSI_POSITIVI_NOTI`), con lo
scarto atteso di ciascuno: la pipeline guarda solo gli alimenti del piano e non segnala
questi tre; il collaudo (controllo 9) controlla l'intero database e si ferma su
un'anomalia fuori elenco, su una voce dell'elenco non più anomala o su una voce con scarto
lontano più di 1 punto da quello atteso. Uno di questi con scarto diverso da quello atteso
non è più il falso positivo noto: va verificato come un segnalato nuovo. Un NUOVO segnalato dopo un ampliamento ferma il collaudo:
si esclude l'errore di trascrizione, poi si aggiunge all'elenco nello stesso commit. Non
si alza la soglia per farlo sparire, non si corregge il dato della fonte.

**Sardine, riga unica 122800.** «Sarda fresca» (BDA 1319) NON esiste più come voce
separata. Kcal e macro CREA; TUTTI i micronutrienti da INSA 882 «Sardinha gorda crua»
(decisione del nutrizionista). Limite dichiarato: sardina atlantica (Portogallo); la
vitamina D dei pesci varia per stagione e zona.

---

## 9. STATO DI VALIDAZIONE

Il motore è validato contro un piano reale già consegnato (P01, lunedì: -4,56% dopo la
correzione della regola sui legumi), oggi `caso_01_base`: la validazione è ripetibile. È
utilizzabile su pazienti reali alle condizioni del principio 7.

**Validazione sul campo ancora aperta (FASE 5):** l'orchestratore è passato da casi reali
(il primo ha fatto emergere due errori di processo); il protocollo struttura pasti e
`tdee.py` solo dal paziente fittizio: nessun paziente reale ha ancora attraversato per
intero il protocollo. Il flusso del 21-22/10/2026 (motore sciolto, salvataggio con commit,
accoppiamenti, distribuzione del calcio, avviso del livello rinforzato, fermi sui
segnaposto) non è ancora passato da un caso reale. Criterio di chiusura: tre
pazienti reali consecutivi senza errori di processo. Ogni caso reale è
anche un collaudo: cosa il motore ha intercettato da solo, cosa ha richiesto un intervento
manuale, cosa è sfuggito. Quello che sfugge diventa un caso golden.
