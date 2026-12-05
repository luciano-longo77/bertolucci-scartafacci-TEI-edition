# `build/` - strumenti dell'edizione

Questa cartella raccoglie gli script che costruiscono il motore pubblico a partire dai dati non esposti per ragioni di copyright.
Nessuno di essi contiene testo protetto; essi operano sui testi integrali, che restano in un repository privato (usati per motivi esclusivi di ricerca e studio),
e ne derivano ciò che può stare nel repository pubblico.

```
build/
├── redact.py            redazione pubblica: dal master genera lo specimen col corpo OSCURATO
├── verifica_specimen.py modulo di controllo da eseguire PRIMA di committare uno specimen
├── migrate.py           migrazione: dal vecchio impianto Versioning Machine al nuovo modello
└── README.md            questo file
```

---

## `redact.py` - redazione pubblica (corpo oscurato)

### A che cosa serve

Il testo poetico di Attilio Bertolucci è protetto dal diritto d'autore (tutela fino al 2070), e perciò l'opera
non può essere pubblicata per intero. Il *metodo* dell'edizione, però, sì; e la citazione di brani a
fini di critica e di ricerca è a sua volta lecita, perché la tutela il diritto di citazione (art. 70
l. 633/1941). Su questa distinzione si fonda lo specimen pubblico.

`redact.py` prende un file dal master privato (`texts/`) e ne genera una copia pubblica
(`specimen/*.public.xml`) in cui è oscurato — sostituito da `▒` — il solo *testo-edizione*, cioè i versi
del corpo (`l`) e le letture dell'apparato (`rdg`/`lem`). Sono queste, infatti, le parti che, lette in
fila, ricostruirebbero il componimento per intero e in tutte le sue fasi: riprodurle equivarrebbe a
pubblicare l'opera. Tutto il resto resta leggibile.

### Il principio: opera contro citazione

Il confine non è fra parole lecite e parole vietate, ma fra la riproduzione dell'opera intera e il
discorso che la studia. Si oscura perciò ciò che *rifà il testo* — i versi e l'apparato — e si conserva
ciò che lo *identifica* o lo *commenta*, dove citarne frammenti è legittimo. In pratica:

| Oscurato (`▒`) | Conservato |
|---|---|
| il testo dei versi del corpo (`l`) | l'**identificazione**: titolo, `incipit`, `explicit` (come in ogni scheda di catalogo) |
| il testo delle letture d'apparato (`rdg`/`lem`) e degli interventi che vi stanno dentro (`del`, `add`, `retrace`, `supplied`, `hi`) | la **descrizione**: `summary` e tutta la `msDesc` |
| | il **commento** del curatore, cioè ogni `<note>` critica, fisica o biografica, comprese le citazioni di verso che vi compaiono |
| | tutti i **tag** e gli **attributi** (`@wit`, `@varSeq`, `@hand`, `@rend`…) e la **struttura** dell'apparato |

### Come funziona

Il criterio regge sulla struttura del documento anziché sul suo lessico; lo script
oscura il contenuto testuale degli elementi del corpo che trascrivono l'opera (`l`, `rdg`, `lem`,
`supplied`) e di quanto vi è annidato, mentre non tocca mai le `<note>`; titolo, `incipit`, `explicit`
e `summary` restano perché si trovano fuori da quelle zone. Infine, visto che l'oscuramento segue la marcatura e
non le singole parole, non può né lasciarsi sfuggire una lezione né mutilare la prosa del curatore.

### Esempio (v. 14)

Nel master privato il verso è trascritto con tutto il suo apparato e la relativa nota:

```xml
<l n="14"><app>
  <rdg wit="#txt-3" varSeq="3"><add hand="#pen2">Sempre smorta e</add> <del hand="#pen2">e</del> stanca</rdg>
</app>
  <note type="critical">… cassa "E stanca", lasciando il secondo "e stanca" (txt2=T1);
     infine aggiunge a matita "Sempre smorta e", cassando la "e" (T3).</note></l>
```

Nello specimen pubblico il verso e l'apparato spariscono, mentre la nota resta integra:

```xml
<l n="14"><app>
  <rdg wit="#txt-3" varSeq="3"><add hand="#pen2">▒▒▒</add> <del hand="#pen2">▒▒▒</del> ▒▒▒</rdg>
</app>
  <note type="critical">… cassa "E stanca", lasciando il secondo "e stanca" (txt2=T1);
     infine aggiunge a matita "Sempre smorta e", cassando la "e" (T3).</note></l>
```

Restano così leggibili l'argomentazione, le mani, le fasi, le sigle (`txt2=T1`, `T3`) e le citazioni che
sostengono il ragionamento; sparisce soltanto il testo del verso.

### Come si usa

```bash
# un singolo file
python3 build/redact.py texts/AuIn1.xml --out specimen/AuIn1.public.xml
# un'intera cartella
python3 build/redact.py texts/ --out specimen/
```

Lo script legge dallo strato privato (`texts/`) e scrive nel motore pubblico (`specimen/`). Lo specimen
che produce è valido contro `schema/bertolucci.rng` — il carattere `▒` è testo come un altro — e porta
in testa le righe `<?xml-model?>` insieme a un avviso «SPECIMEN PUBBLICO». L'unica dipendenza è `lxml`.

---

## `verifica_specimen.py` - cancello di controllo (prima del commit)

Questo script rende operativa la regola di redazione descritta in
[`../documentation/07-diritti-e-facsimili.md`](../documentation/07-diritti-e-facsimili.md) (§7.4), e va
eseguito prima di committare qualunque specimen:

```bash
python3 build/verifica_specimen.py --master texts/AuIn1.xml specimen/AuIn1.public.xml
```

Controlla tre cose, due delle quali bloccanti:

| Regola | Che cosa verifica | Esito |
|---|---|---|
| **R1 — corpo oscurato** | che i versi `<l>` e l'apparato `<rdg>`/`<lem>` siano tutti `▒` | **blocca** se violata |
| **R2 — niente versi interi** | che nessuna parte leggibile **fuori dalle note** riproduca un verso per intero (salvo incipit ed explicit; le `<note>` sono esentate, perché la citazione in nota è lecita) | **blocca** se violata |
| **R3 — citazioni come frammenti** | quanta parte del lessico del verso è recuperabile dalle sole `<note>` | **avvisa**, lasciando il giudizio al curatore |

Quando R1 o R2 sono violate lo script esce con codice diverso da zero, e in tal caso lo specimen non va
committato finché l'esito non torna pulito. Se lo si invoca senza `--master` esegue il solo controllo
strutturale (R1): è la forma pensata per la CI del repository pubblico, dove il master non è presente.
Anche qui l'unica dipendenza è `lxml`.

---

## `migrate.py` - migrazione dal vecchio impianto

È il primo passaggio della Fase 3 e porta i file dal modello *Versioning Machine* a quello nuovo.
Applica da sé le correzioni sicure — rimuove `vmachine.xsl`, gli elementi `<facsimile>` e i `<pb>`
d'immagine, prefissa con `#` i valori di `@wit`, impone `ident="it"`, normalizza `@medium` sul
vocabolario controllato e aggiunge `resp="#LL"` ai `<supplied>` — e segnala invece, senza deciderle, le
questioni che richiedono giudizio filologico: la `msDesc` da commentare, il passaggio da `@change` a
`@hand`, le rivergature da portare in apparato, i supervisori e gli sponsor da togliere, le sigle non
dichiarate in `listWit`. Il risultato è un insieme di bozze accompagnato da un report.

```bash
python3 build/migrate.py originali/ --out bozze --report report-migrazione.md
```

Le bozze non sono ancora valide: sono il punto di partenza della revisione a lotti. Il dettaglio del
modello e delle regole è in [`../documentation/00-convenzioni.md`](../documentation/00-convenzioni.md).

---

## Il flusso, in sintesi

```
originali/ (VM)  ──migrate.py──▶  bozze/  ──revisione──▶  texts/ (master privato, valido)
                                                              │
                                                     redact.py ▼
                                                   specimen/ (pubblico, corpo ▒)
                                                              │
                                            verifica_specimen.py ▼  (R1/R2 bloccanti, R3 avviso)
                                                   commit  ──▶  motore pubblico
```
