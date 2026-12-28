# GUIDA GITHUB
Uso a mano del repository dal sito. Non si carica: si apre solo se un file va creato,
rinominato o controllato dal browser. Era MA sezione 9, spostata il 28/12/2026: dal
17/12/2026 i salvataggi li fa il motore. Comprende i rilievi A5, A6 e A11, chiusi così.

**Perché l'underscore nei nomi** *(14/08/2026)* — Con lo spazio nel nome tutti e cinque
i `curl` di apertura di una sessione hanno risposto 404: in un URL raw lo spazio va
codificato `%20`.

**Come si rinomina** *(R14, 15/08/2026)*
Dall'**editor di GitHub**: si apre il file, si preme la matita, si modifica il
nome nel campo in alto e si preme «Commit changes». URL diretto della schermata
di modifica:
`github.com/<utente>/<repo>/edit/main/<percorso/file>`
**Non si rinomina ricaricando** il file con il nome nuovo: quel gesto non
sostituisce il vecchio, lo affianca. Restano online due copie dello stesso
modulo, il router ne carica una e l'altra invecchia in silenzio — è lo stesso
difetto delle copie sciolte dei `.py`. La convenzione vale anche per i file di
DATI della cartella (`schede_testata.md`), non solo per i moduli.

**L'albero si legge dal motore, non a schermo** *(R27, 17/08/2026)*
La **traduzione automatica del browser altera i nomi dei file** nella pagina di
GitHub: `MC workflow.md` è comparso come «Flusso di lavoro MC.md», mentre i nomi con
l'underscore restavano intatti.
Su una convenzione case-sensitive **una verifica visiva non fa stato**. Se una
schermata va comunque letta a occhio, prima si disattiva la traduzione («Mostra
originale»).

**Che cosa prova che cosa** *(A6, 21-23/08/2026 — sostituisce la regola
precedente sull'albero, che era sbagliata).* Le tre verifiche non sono
intercambiabili e ciascuna prova una cosa sola:

| Domanda | Strumento | Che cosa prova |
|---|---|---|
| Il file **non** è mai esistito a questo percorso? | `commits/main/<percorso>.atom` | **Zero voci** lo prova. Voci ≠ 0 **non** provano che ci sia adesso |
| Il file **c'è** adesso? | codice HTTP sull'endpoint raw | 200 sì, 404 no |
| Il file è **quello giusto**? | `md5sum` sul raw contro l'atteso | l'unica prova di contenuto |
| Il file sta **in questa cartella**? | nessuna delle tre a schermo | l'albero della cartella elenca anche nomi che non le appartengono |

**L'albero della cartella non prova nulla in nessuna direzione.** Fatto
(21/08/2026): `rilievi_aperti.md` è stato creato in **radice** anziché in
`editoria/`, pur essendo stato aperto l'editor su `/new/main/editoria`. La pagina
dell'albero di `editoria` lo elencava comunque.

**L'atom conserva la storia di rinomine e spostamenti**, e per questo le voci non
provano la presenza. Misura del 23/08/2026: cinque voci su
`editoria/rilievi_aperti.md` e quattro su `editoria/rilievi aperti.md`, **entrambi
404 sul raw**, mentre il file vivo è in radice con tre voci soltanto.

**L'editor `/new/main/<cartella>` non garantisce la cartella**: prima di digitare
il nome va controllato che sopra il campo compaia il percorso di destinazione.

**`api.github.com` non è una via di verifica.** Senza autenticazione esaurisce il
rate limit e risponde 403; per elencare una cartella funziona finché dura, per
leggere un file si usa il raw.

**Un commit non prova un contenuto — l'editor committa file vuoti senza avvisare**
*(A5, 21/08/2026).* Il commit `Create rilievi_aperti.md for module modification
tracking` è stato registrato regolarmente alle 07:07 e il file compariva
nell'albero, ma **il file era vuoto**: il contenuto non era stato incollato prima
del commit e l'editor non ha segnalato nulla. Su un blob vuoto il raw risponde
**404**, non 200 con zero byte, e sembra un ritardo di CDN. Dopo
ogni creazione o modifica da editor si verifica quindi il **contenuto** —
dimensione e md5 sul raw — non la presenza del commit.

**Un passaggio alla volta** *(R28, 17/08/2026)*
**Un link di cancellazione e una rinomina che puntano allo stesso percorso non
si consegnano insieme.** Dopo la rinomina il link di cancellazione colpisce il
file nuovo: è successo, `MC_workflow.md` è stato cancellato due volte e la
revisione è stata ricaricata da capo. Si consegna prima una delle due
operazioni, si verifica l'albero, poi si consegna l'altra.

**Il nome non deve passare dalla scheda del file** *(R29, 17/08/2026)*
La scheda del file allegato in conversazione **trasforma il nome in un titolo
leggibile**: `MA_nucleo.md` compare come «MA nucleo» e il download lo salva così.
Chi carica su GitHub riproduce lo spazio e il router va in 404. Non si corregge
dichiarando il nome, si corregge **non facendolo passare di lì**.

Due vie, in quest'ordine:

1. **Consegna in archivio.** Più file insieme si consegnano in uno `.zip`: i nomi
   dentro un archivio non passano dal livello che li altera ed escono
   dall'estrazione con l'underscore intatto. Si trascinano sulla pagina di
   upload senza toccarli.
2. **Modifica sul posto.** Un file solo si aggiorna dall'editor di GitHub, il cui
   URL contiene già il percorso corretto: `.../edit/main/<percorso/file>`, si
   seleziona tutto, si incolla il contenuto nuovo, «Commit changes». Il nome non
   entra nell'operazione e quindi non si può sbagliare.

Il nome esatto da digitare si dichiara comunque accanto alla consegna, come
controllo di ultima istanza — ma non è più il rimedio, è la verifica.
