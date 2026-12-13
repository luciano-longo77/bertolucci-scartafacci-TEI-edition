# Changelog

Tutte le modifiche significative all'edizione critica digitale degli «Scartafacci» di
Attilio Bertolucci (motore pubblico e metodo). Il formato segue
[Keep a Changelog](https://keepachangelog.com/it/1.1.0/); le date sono in formato ISO
(AAAA-MM-GG) e le voci vanno dalla più recente alla più antica. Le categorie sono
**Aggiunto**, **Cambiato**, **Corretto**, **Rimosso**.

> Nota. Le voci fino al 2026-11 sono ricostruite dalla cronologia Git (molti commit
> recano il messaggio generico «Add files via upload»): le date sono quelle dei commit,
> la descrizione è desunta dal contenuto. Dal 2026-12 la cronologia è di prima mano.
> Il **testo poetico** di Bertolucci non è versionato qui: vive nello strato privato.
> Questo changelog riguarda il motore pubblico (schema, strumenti, documentazione,
> specimen redatti) e le decisioni di metodo.

## 2026-12-13

### Aggiunto
- **Lotto 3 migrato**: l'autografo AuIn10, che raccoglie due testi sotto un `msDesc` condiviso
  (`ms-AuIn10`) — AuIn10_1 «Riflessioni su una cartolina illustrata» e AuIn10_2 «Notte» —,
  AuIn11 «Questo è il caro autunno…» e AuIn12 «Umana vite».
- **AuIn10_2** — i tre versi di «Autunno» (AuIn9_4) citati nella nota critica sono marcati
  `rend="riservato"` e oscurati nello specimen. «Notte» corrisponde ad Au10(2), il testo citato
  in AuIn9_5.
- **AuIn12** — apparato genetico a cinque testimoni (`tb0`, `T1`, `T2`, `T3`, `Tc`): i 20 versi
  originari sono ridotti a 11 per sottrazione in tre campagne correttorie. Le tre cromie di
  inchiostro nero sono rese come tre mani locali (`#pen1`, `#pen2`, `#pen3`, tutte
  `medium="inchiostro-nero"`), con la gradazione descritta nelle `handNote`; `#pen3` reca le
  cassature a tratteggio ondulato della revisione finale.

### Cambiato
- **`build/verifica_specimen.py`** (R1) — come R2, non considera il contenuto delle `<note>`;
  una `<rdg>` di solo commento (il titolo assente di AuIn12) non è più segnalata come
  testo-edizione leggibile.

### Corretto
- **AuIn10_1** — il francesismo «lorette» è reso con `textLang mainLang="it" otherLangs="fr"`
  (nell'originale erano due `textLang`, non validi).
- **AuIn12** — `@type` «substition» → «substitution»; `@wit` resi tutti `#`-prefissati (senza il
  cancelletto il puntatore non risolve al testimone); `@place` «above» → «supralinear».

### Rimosso
- Artefatti del modello «Versioning Machine» nei file del lotto 3 (`facsimile`/`graphic`,
  `pb ed/facs`, `extent`/`distributor`/`pubPlace`, `projectDesc`/`refsDecl` vuoti). In **AuIn12**,
  inoltre, la nota `type="render"` (legenda del font).

## 2026-12-12

### Aggiunto
- **Lotto 2 migrato**: AuIn6 «Novembre», AuIn7 «Arrivammo a fresche acque correnti»,
  AuIn8 «Rovaio» e l'autografo AuIn9, che raccoglie più testi (AuIn9_2 «Vento invernale»,
  AuIn9_3 «Madrigale», AuIn9_4 «Autunno», AuIn9_5 «Endimione»; «Alla luce»/AuIn9_1 in
  lavorazione). AuIn9 adotta il modello a `msDesc` condiviso (`ms-AuIn9`), che descrive l'intero
  manoscritto con tutti i suoi testi, come già AuIn2/AuIn2_2.
- **`build/redact.py`** — marcatore `@rend="riservato"`: un elemento del commento che riproduce
  l'opera per esteso (per esempio una tavola comparativa) resta nel master ma viene oscurato nello
  specimen, e il marcatore vale anche dentro le `<note>`. Applicato alle comparazioni di
  AuIn8/AuIn9_2/AuIn9_4 e ai versi di «Notte» citati in AuIn9_5.
- **`build/redact.py`** — eccezione inversa `supplied[@resp="#LL"]` fuori da zona-opera: la
  datazione editoriale congetturale (AuIn9_3, AuIn9_4) non è opera e resta leggibile; un
  `<supplied>` che ricostruisce un verso, stando dentro `<l>`/`<rdg>`, viene comunque oscurato.
- **AuIn5** — marcati i due interventi a matita (v. 6 «Corri», v. 15 «con») con `@hand` verso una
  `handNote` locale `medium="matita-grigia"`.

### Cambiato
- **Convenzione delle mani**: l'invariante di corpus è il vocabolario controllato di `@medium`
  (dichiarato nelle `handNotes` dell'header di corpus); gli identificatori delle mani
  (`#pen1`, `#pen2`, `#matita`…) sono **locali al singolo file** e puntano a un `@medium`.
  Scelta applicata **senza rigenerare** i file del lotto 1.
- **`header/corpus-header.xml`** — `<availability>` riformulata: il testo integrale non è
  distribuito; i versi sono oscurati negli specimen (cfr. `build/redact.py`); il testo completo
  resta nello strato privato.
- **`build/verifica_specimen.py`** (R2) — non si scandaglia più il testo di un nodo che è un
  identificatore ammesso (incipit o explicit); si evita così il falso positivo su un verso
  contenuto per intero nell'explicit (AuIn9_4, dove il v. 2 è compreso nell'explicit del v. 6).

### Corretto
- **AuIn8** (v. 7) e **AuIn9_2** (v. 3) — `choice` normalizzato, con `sic «quà»` / `corr «qua»` e
  `resp="#LL"` (in AuIn9_2 `corr`/`sic` erano invertiti e `resp` puntava a `#txt-c`).
- **AuIn9_2** (v. 2) — `@type` dell'`<add>` corretto da «substition» a «substitution».
- **AuIn9_5** — etichetta dell'attestazione corretta da «AuIn8; Notte» a «Au10(2); Notte»,
  coerente con la prosa della nota.
- **AuIn9** (`msDesc`) — il `msItem` di «Endimione» recava per errore il titolo «Autunno»;
  corretto in «Endimione».
- **AuIn5** — refuso di trascrizione al v. 15: «co» → «con».

### Rimosso
- Artefatti del modello «Versioning Machine» nei file del lotto 2 (`facsimile`/`graphic`,
  `extent`, `distributor`, `projectDesc`/`refsDecl` vuoti). In **AuIn8**, inoltre, la nota
  `type="render"` (legenda del font) e il paragrafo `gap`/`supplied` in `editorialDecl`, copiato
  da un altro file e non pertinente a «Rovaio».

## 2026-12-11

### Corretto
- **AuIn4** — nella nota critica al v. 2 il riferimento ai «primi due interventi a
  inchiostro» citava `#txt-1 e #txt-3`; corretto in `#txt-1 e #txt-2` (i primi due a
  inchiostro sono `tb0` = `txt-1` e `tb1` = `txt-2`; il precedente «(T1; #txt-3)» era ed è
  corretto, perché `T1` = `txt-3`). Chiuso così l'ultimo refuso di dato del lotto 1 (task G26).

## 2026-12-05

### Aggiunto
- **Migrazione del lotto 1** dal modello *Versioning Machine* al modello di progetto —
  sei componimenti, cinque manoscritti, tutti con master valido (RNG + Schematron) e
  specimen pubblico conforme alla regola di redazione:
  - **AuIn1** «Un triste canto, un dolce e triste canto»;
  - **AuIn2** «Amore» e **AuIn2_2** «Questo triste crepuscolo» (stesso autografo, le due carte);
  - **AuIn3** «A una ballerina di tango»; **AuIn4** «Il ritorno»; **AuIn5** «A una nuvola».
- **Cancello pre-commit** `build/verifica_specimen.py`, che rende operativa la regola di
  redazione R1/R2/R3 (vedi §7.4 di `documentation/07-diritti-e-facsimili.md`): R1 (corpo
  oscurato) e R2 (niente versi interi fuori dalle note) bloccanti, R3 (copertura del
  lessico-verso da parte delle note) d'avviso.
- **Catalogo degli autografi** `build/catalogo.py` → `documentation/08-catalogo-autografi.md`:
  tavola d'insieme con sigla del testimone, componimento, anno, segnatura, dimensioni,
  versi, **stratigrafie** (fasi redazionali) e link alla risorsa TEI.
- **Lista casi** di migrazione (classificazione dei problemi ricorrenti con conteggio delle
  carte toccate), usata come base della revisione a lotti.

### Cambiato
- **Policy di redazione «opera vs citazione»**. Lo specimen oscura il solo *testo-edizione*
  (versi `<l>` e apparato `<rdg>`/`<lem>`, che insieme ricostruirebbero l'opera); restano
  leggibili l'**identificazione** (titolo, `incipit`, `explicit`) e il **commento** del
  curatore. La citazione di brani in sede di critica è legittima (diritto di citazione,
  art. 70 l. 633/1941). Di conseguenza `redact.py` passa da un oscuramento «a virgolette»
  (fragile) a uno **strutturale**, che segue la marcatura e non il lessico.
- **R2 esenta le `<note>`**: in nota la citazione di un verso è lecita; la regola resta dura
  per il resto della prosa leggibile e la somma delle citazioni è sorvegliata da R3.
  Allineati cancello, §7.4 e `build/README.md`.
- `verifica_specimen.py` — `versi_master` raccoglie **tutti** gli incipit/explicit (un
  manoscritto a più testi, come AuIn2, ne ha più d'uno).
- **Convenzioni fissate per l'intero corpus**:
  - unità di analisi = il **testo**, non l'unità paleografica (un manoscritto con più
    componimenti dà più file con `msDesc` condivisa: AuIn2 + AuIn2_2);
  - titolo senza numero romano e senza `<author>` nel `titleStmt`;
  - **sigle**: bozze `tb`+numero minuscolo (`tb0`, `tb1`…), fasi stabilizzate `T` maiuscolo
    (`T1`, `T2`…), edizione critica `Tc`;
  - `@type` con `integration` e `substitution` **distinti** (corretto il refuso `substition`);
  - `@place="above"` → `supralinear`;
  - **mani** trattate file per file (testi non omogenei, periodi diversi);
  - **rivergature** mantenute dentro `<app>`, per coerenza con AuIn1.
- **AuIn1**, per coerenza col modello: titolo senza «I.»; sigle `Tb0`/`Tb1` → `tb0`/`tb1`.

### Corretto
- **AuIn2** — `extent` ricondotto a 15×20 (refuso «155»); nella summary «la c. 1r non reca
  alcuna numerazione» → «la c. 1v…» (la carta è numerata sul recto); `corr`/`supplied` del
  v. 17 con `resp="#LL"`.
- **AuIn3** — `layout ruledLines` 18 → 20; nel corpo il titolo «Una ballerina di tango» →
  «A una ballerina di tango»; «del vv.» → «dei vv.».
- **AuIn4** — `msDesc xml:id` «AuIn1» → «AuIn4»; rimosso dall'`editorialDecl` il paragrafo
  `gap`/`supplied` «dopo il v. 18» (copiato da AuIn1, non pertinente); `condition` corretta;
  datazione precisata al 18 ottobre 1931.
- **AuIn2_2** — seconda fase siglata `T1` (corrette le note che dicevano «T2»); in Tc «Tanta
  pena fanno»; «Scolorite → Scoloriti» e «vanno → fanno» codificati secondo le note; i due
  versi `l n=""` numerati «15»; la nota critica di testata, copiata da «Amore», ridotta alla
  sola identificazione del manoscritto.
- **AuIn5** — `msDesc` ricostruita dai dati reali dell'autografo (era interamente copiata da
  AuIn1); «(AuIn1)» → «(AuIn5)» nella nota critica; datazione **1932** (il «1935» del colophon
  era un refuso); 5ª fase siglata `T5`; `div1/div2` → `div`/`lg`, `closer` → `ab`, immagini
  (`note type="image"`) rimosse; il verso cassato prima del v. 23 («Il biondo crine…»), già
  commento XML, conservato come `<note>`.

## 2026-12-04

### Aggiunto
- **Strato pubblico della redazione**: `build/redact.py`, che dal master privato genera lo
  specimen con il testo-edizione oscurato (`▒`); primo specimen pubblico (**AuIn1**) in
  `specimen/`; `build/README.md` (descrizione degli strumenti) e README di progetto alla radice.

### Cambiato
- Assetto a **due strati** (motore pubblico / dati privati) e organizzazione di `build/`.

## 2026-11-16

### Aggiunto
- **`build/migrate.py`** — primo passaggio di migrazione dal modello *Versioning Machine*:
  correzioni automatiche sicure (rimozione di `vmachine.xsl`, `<facsimile>`, `<pb>`
  d'immagine; `@wit` con `#`; `ident="it"`; `@medium` su vocabolario controllato) e
  segnalazione di ciò che richiede giudizio filologico.
- **`.gitignore`** che esclude lo strato privato (testi integrali, immagini).

### Cambiato
- Revisione delle convenzioni (`xml:id`, `@medium`) e reengineering della documentazione.

## 2026-09-27

### Aggiunto
- **Schema e validazione (Fase 1)**: ODD di progetto e RNG derivato (`schema/bertolucci.rng`),
  Schematron ISO (`schema/bertolucci.isosch.sch`), header di corpus condiviso
  (`header/corpus-header.xml`, `teiCorpus`); **CI** (`.github/workflows/ci.yml`) con buona
  formazione + RNG + Schematron (XSLT2, Saxon-HE); `documentation/00-convenzioni.md` e
  `schema/README.md`.

### Cambiato
- Pipeline di validazione: **Saxon-HE 10.9** al posto della 12.x (che in CI mancava di
  `xmlresolver`), con il relativo *skeleton* ISO Schematron.

## 2026-08-22

### Aggiunto
- **Documentazione tecnica**: schede `01`–`07` — modello editoriale, `teiHeader`, mani e
  `@medium`, apparato genetico, fenomeni materiali, struttura del testo, diritti e facsimili.

### Cambiato
- Riorganizzazione della cartella `documentation/` e del README.

## 2026-03-26

### Aggiunto
- Avvio del repository e primo README del progetto.
