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

## 2026-12-28

### Corretto
- **AuIn5** — ripristinata la mano a inchiostro nero (`pen1`, `inchiostro-nero`), omessa dalla
  migrazione: la matrice dichiara `medium="black_ink_pen+pencil"` e descrive l'autografo come vergato con
  inchiostro nero, tranne due interventi a matita ai vv. 6 e 15. La mano a matita conserva l'identificatore
  `matita` e i richiami `@hand` sono invariati. Si aggiunge alle mani ripristinate in 22 file il 2026-12-27.
- **Rettifica della voce del 2026-12-27** — «Fedeltà alle matrici» non registrava due punti.
  In AuIn21_2 il `@medium` della prima mano si scosta dall'etichetta della matrice, che marca a matita
  entrambe le mani operative (`black_pencil_1`, `black_pencil_2`): lo specimen dichiara `pen1`
  `inchiostro-nero`, perché la prosa della matrice dice il manoscritto «vergato con inchiostro nero» e il
  facsimile attesta la stesura a inchiostro. Le correzioni del v. 2 sono a matita secondo la matrice
  (etichetta e prosa) e `pen2` resta `matita-grigia`.
  Il secondo punto è il criterio seguito per il `handNote` descrittivo, privo di `xml:id`: le matrici che
  lo hanno, con un `@medium`, sono 44, e in tutte sta in un `msDesc` commentato. Questo `handNote` non fa
  fede: in nove matrici il suo `@medium` diverge dalle mani operative (AuIn9_3, AuIn13_2, AuIn16, AuIn17,
  AuIn28, AuIn32_1, AuIn34, AuIn59, Ds2). Valgono le mani operative e la prosa esterna a quel `msDesc`,
  riferita al singolo testo. Fa eccezione AuIn5, privo di mani operative: lì le fonti sono il `handNote`
  descrittivo e la prosa.

## 2026-12-27 — Fedeltà alle matrici

### Corretto
- **Mani ripristinate in 22 file**: le `handNotes` delle matrici, che la migrazione aveva omesso, tornano
  con lo stesso numero di mani e il `@medium` ricondotto al vocabolario controllato, senza richiami
  `@hand` aggiunti. `matita-grigia`: AuIn9_3 (due mani), AuIn9_4, AuIn9_5. `inchiostro-nero`: AuIn6 (due
  mani), AuIn7, AuIn8, AuIn10_1, AuIn10_2, AuIn11, AuIn14, AuIn15, AuIn16, AuIn28, AuIn29, AuIn30,
  AuIn32_1, AuIn33, AuIn37, AuIn39, AuIn45, AuIn48, AuIn56.

### Rimosso
- **`@varSeq`**: l'attributo non compare in nessuna delle 60 matrici ed era stato introdotto dalla
  migrazione nel solo AuIn1, da cui è tolto. L'ordine delle fasi è dato dai `<witness>` di `<listWit>`;
  allineati `README.md`, `build/README.md`, `header/corpus-header.xml`, le schede 00, 01, 02, 04 e 09 e
  l'indice della documentazione.

## 2026-12-27

### Aggiunto
- **`documentation/09-stato-migrazione.md`** — resoconto della migrazione dal modello «Versioning
  Machine» al modello di progetto: corpus per lotti, modelli di descrizione, esito delle prove.

### Cambiato
- `README.md` e `documentation/README.md`: la migrazione è indicata come conclusa, con rinvio alla
  scheda 09, aggiunta all'indice.

### Corretto
- **Rettifica della voce del 2026-12-21**: AuIn59 non è il primo autografo del corpus migrato vergato
  a matita; lo precedono AuIn9_2 (2026-12-12), AuIn13_2 e AuIn17 (2026-12-13). In AuIn1, AuIn4, AuIn5,
  AuIn13_1, AuIn21_2 e Ds1 la matita grigia è dichiarata per i soli interventi successivi alla stesura.
- **AuIn9_3, AuIn9_4, AuIn9_5** — rilevata un'omissione della migrazione: le matrici dichiaravano la
  mano a matita nelle `handNotes` (senza richiami `@hand`), gli specimen non la riportano. La
  descrizione del manoscritto conserva l'indicazione «vergato a matita». Gli specimen restano invariati.
- **`build/catalogo.py`** — quando l'autografo eponimo di una collazione raccoglie più testi, la scheda
  prendeva segnatura e dimensioni dal primo testimone collazionato: AuIn21_1 passa da 4,18 a 4,21
  (15×21 cm), AuIn32_2 da 4,31 a 4,32 (22×37 cm). I manoscritti si contano per `xml:id` del `msDesc` e
  non più per segnatura, che univa i due autografi PreSirio. Rigenerato
  `documentation/08-catalogo-autografi.md`; il totale resta di 46 manoscritti, perché i due difetti si
  compensavano.
- `documentation/09-stato-migrazione.md` §9.2: il testimone critico è `txt-c` nei testi singoli e
  `txtNN-c` nelle nove collazioni.

## 2026-12-22 — Allineamento documentale

### Corretto
- Allineata la documentazione al modello reale delle mani: le mani `#pen1`/`#pen2`/`#pen3` sono
  **locali a ciascun file**, mentre l'header di corpus dichiara solo il vocabolario dei `@medium`.
  Di conseguenza in `schema/bertolucci.isosch.sch` la variabile `$esterni` passa da `('pen1','pen2','LL')`
  a `('LL')` (col commento riscritto), e sono stati riallineati `schema/README.md` §4 e
  `documentation/03-mani-e-medium.md` §3.1.
- `documentation/02-teiHeader.md`: l'esempio di `titleStmt` ora porta il titolo senza numero romano e
  `<name xml:id="LL">`, come nell'header reale.
- `documentation/06-struttura-del-testo.md` §6.1: l'esempio usa `<div>` semplice (nessuno dei file usa
  `div type="poem"`).
- `documentation/README.md`: aggiunta all'indice la voce `08-catalogo-autografi.md`.

## 2026-12-22

### Aggiunto
- **Lotto 8 migrato**: Ds1 «Il passero», collazione dei tre testimoni AuIn22 → AuIn23 → Ds1 (un `msDesc`
  per testimone: `ms-AuIn22` e `ms-AuIn23` sono condivisi, identici, con AuIn24; `ms-Ds1` descrive il
  dattiloscritto numerato 25), e Ds2 «I due gatti», primo dattiloscritto del corpus migrato con la mano
  dichiarata `medium="dattiloscritto"`; `ms-Ds2` è un foglio condiviso con un secondo `msItem`, «È
  arrivato l’inverno», edito nella «Lucertola di Casarola» e non compreso in questa unità di edizione.
- **Lotto 9 migrato**: le otto poesie precedenti «Sirio» (Busta II, serie II, fascicolo 1), su due
  autografi descritti ciascuno da un `msDesc` condiviso: `ms-Au1-Spre` per PreSirio_1-4 («Caffè», «Come
  una rupe», «Te cerco, silenziosa acqua di Lete», «Nessuna grazia m’offusca») e `ms-Au2-Spre` per
  PreSirio_5-8 (quattro testi intitolati «Poema»).

### Corretto
- **Ds1** — completata la lettura di `#txt22-3` al v. 3, che riportava la sola aggiunta «il passero»;
  al v. 9 tolto il `#txt22-c` ripetuto nel `@wit` e aggiunto `#txt22-3`, che mancava dall’`<app>`;
  refuso «AuIn222 → AuIn232» → «AuIn22 → AuIn23» nella nota critica.
- **Ds2** — `idno` del `msDesc` riportato al numero del dattiloscritto («fascicolo 4,57», non «4,2»);
  altezza del foglio 20 → 20,5 cm, come nella descrizione; `lg/@type` «tertain» → «terzina»; il «6» di
  mano dell’autore, in alto al centro, non è più marcato `margin-topright` ma `top-centre`; tolto il `@medium` composito
  dal `handNote` del `msDesc`.
- **PreSirio_6** — l’inquadratura di «Solenne» (v. 2), che non muta la lezione, esce dall’apparato e
  resta in linea con una nota fisica, come le rivergature (00 §4); **PreSirio_3** — tolto
  `<ab><date>Senza data</date></ab>`, che faceva passare per trascritta una dicitura del curatore;
  **PreSirio_7-8** — la nota fisica non sta più dentro `<supplied>`; sigle «A1-Sprae»/«Au2-Sprae»
  riportate ad «Au1-Spre»/«Au2-Spre».
- **AuIn50** — `<supplied>` della c. 1r con `resp="#LL"` (lo specimen del 21/12 ne era privo).
- **Refusi di dato chiusi nei nuovi file**: `@type` «substition» → «substitution»; `@place` «above» →
  «supralinear», «margin_left» → «margin-left»; `note type="contexual"` → «context»; `@type`
  « critical» con spazio iniziale → «critical»; `@medium` «black_ink_2», «datt_ink_1»,
  «grey_pencil_1» ricondotti al vocabolario controllato.
- **`build/redact.py`** — un commento XML dentro il documento faceva fallire la redazione, e rimuovendo i
  commenti se ne perdeva il testo che li seguiva; **`build/catalogo.py`** — nelle collazioni contava
  come stratigrafie i testi critici di ogni testimone (`txt46-c`…) e prendeva segnatura, data e
  dimensioni dal primo autografo collazionato invece che da quello eponimo; il catalogo dichiara ora la
  cartella da cui è generato.
- **Licenze** — `documentation/07-diritti-e-facsimili.md` allineata al README (codice MIT, documentazione e contenuti del curatore CC BY 4.0, testo e immagini esclusi); aggiunti `LICENSE` (MIT) e `LICENSE-CC-BY-4.0`, citati nel README.

### Rimosso
- Artefatti del modello «Versioning Machine» nei dieci file (`facsimile`/`graphic`, `pb ed/facs`,
  `extent`/`distributor`/`pubPlace`, `projectDesc`/`refsDecl` vuoti, `msDesc` e `facsimile` commentati,
  tabelle di composizione in `sourceDesc`), la nota `type="render"` (Ds1) e i crediti di supervisione e
  di sponsorizzazione dal `titleStmt`.

## 2026-12-21

### Aggiunto
- **Lotto migrato**: AuIn48 «Luna nel vento», AuIn56 «Soccorrimi mio Dio», AuIn59 «Non è più tempo
  di violette» e AuIn63 «Prendete la via dei campi».
- **Collazioni a più testimoni** (un `msDesc` per autografo in `sourceDesc`): AuIn47 «O anni lontani
  m’assale» (`ms-AuIn46` + `ms-AuIn47`) e AuIn50 «Ti ho sognata» (`ms-AuIn49` + `ms-AuIn50`);
  in AuIn50 `ms-AuIn50` è un manoscritto condiviso con un secondo `msItem`, «Leggendo i sonetti di
  Shakespeare», non compreso in questa unità di edizione.
- **AuIn47** cita i vv. 1-6 di AuIn13 in una matrice comparativa `rend="riservato"`, conservata nel
  master e oscurata nello specimen.
- **AuIn59** è il primo autografo del corpus migrato vergato a **matita**: la mano è dichiarata con
  `medium="matita-grigia"` (voce del vocabolario controllato).

### Corretto
- **AuIn50** — allineato all’edizione critica a stampa: il titolo-app era invertito e i `msItem`
  erano privi di titolo. AuIn49 reca il titolo «A Ninetta» (redazione-variante), AuIn50 «Ti ho
  sognata» (testo stabile); il verso critico resta «Ti ho sognata». «A Ninetta» non è dunque un
  refuso, bensì il titolo della redazione AuIn49, distinto dall’omonimo AuIn14 («Giorno d’estate…»).
- **AuIn59** — riparato l’apparato del v. 5: l’`<alt>` puntava a `#add1 #add2` inesistenti, ora i
  due `<add>` recano un `xml:id` e l’`<alt>` vi rimanda; il verso-citazione «Desio d’avventure»
  dentro una nota è stato marcato `rend="riservato"` (faceva trapelare il v. 5 nello specimen).
- **Refusi di dato chiusi nei nuovi file**: `idno` del `msDesc` al numero d’autografo corretto;
  `@type` «substition» → «substitution» (AuIn50); `note type="contexual"` → «context» (AuIn48, 56,
  59, 63); `fw/@place` «margin_right» → «margin-topright».

### Rimosso
- Artefatti del modello «Versioning Machine» nei sei file (`facsimile`/`graphic`, `pb ed/facs`,
  `extent`/`distributor`/`pubPlace`, `projectDesc`/`refsDecl` vuoti), la nota `type="render"`
  (AuIn47, AuIn50) e l’`<author>` dal `titleStmt` di AuIn50.

## 2026-12-19

### Aggiunto
- **Lotto migrato**: AuIn39 «Per tutto un pomeriggio», AuIn40 «Primi appunti per il figliol
  prodigo» (con il titolo riscritto: `del` «Il figliuol prodigo» / `add` «Primi appunti…», `#pen2`)
  e AuIn45 «Alla mia giovinezza» (testo in pulito).
- **Collazioni a più testimoni** (un `msDesc` per autografo in `sourceDesc`):
  AuIn42 «La tua dolce pazienza si animava» (`ms-AuIn41` + `ms-AuIn42`), con le lacune materiali
  dell’autografo 41 rese con `<gap reason="punched">`, e AuIn44 «Come lucciola allor ch’estate volge»
  (`ms-AuIn43` + `ms-AuIn44`), con le varianti adiafore a latere di AuIn43 codificate come
  `<add type="alternation">` collegate da `<alt>`.

### Corretto
- **Refusi di dato chiusi nei nuovi file**: `idno` del `msDesc` riportato al numero d’autografo
  corretto («Busta II, fascicolo 4,N»), là dove il modello commentato dell’originale recava un
  numero errato; `@type` «substition» → «substitution» (AuIn40, AuIn44); `@place` «above» →
  «supralinear» (AuIn40, AuIn44); `note type="contexual"` → «context» (AuIn39, AuIn45);
  `fw/@place` «margin_right» → «margin-topright».
- **AuIn44** — riparati i puntatori che non risolvevano: `hand="black_ink_1"` → `#pen1`,
  `@wit="#txt4-1"` → `#txt43-1`, aggiunto il `#` mancante a più `@wit` del gruppo txt44, e
  normalizzato `@place` con underscore (`margin_left`/`margin_right` → `margin-left`/`margin-right`,
  `inline_margin` → `inline`). Rimosso `<author>` dal `titleStmt` (il solo file che lo recava).
- **AuIn39** — corretto il verso doppiato «Per tutto un **un** pomeriggio» → «Per tutto un
  pomeriggio» (coerente con incipit e titolo).

### Rimosso
- Artefatti del modello «Versioning Machine» nei cinque file (`facsimile`/`graphic`, `pb ed/facs`,
  `extent`/`distributor`/`pubPlace`, `projectDesc`/`refsDecl` vuoti) e la nota `type="render"`
  (AuIn42, AuIn44). In **AuIn39**, una `<correction>` di `editorialDecl` ereditata da un altro
  autografo (descriveva un intervento `supplied`/`gap` assente in questo testo) e un `msItem`
  «francese» con incipit ed explicit copiati da AuIn33: AuIn39 è un solo testo di 3 versi.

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
- **Completato il lotto 3** con gli autografi a testo singolo: AuIn13_1 «O anni lontani…»,
  AuIn13_2 «Epigramma», AuIn14 «A Ninetta», AuIn15 «La gaggìa ingiallì»,
  AuIn16 «Tentenna graziosamente il tuo capo», AuIn17 «Canovaccio», AuIn18_1 «Come al mattino»,
  AuIn21_2 «Luna in autunno», AuIn28 «Il rosmarino profuma l’estate», AuIn29 «Al Ponte Dattaro»,
  AuIn30 «Già l’uccellino del freddo», AuIn35 «Avevo dormito a lungo, senza sogni»,
  AuIn37 «O verde e tetra primavera», AuIn38 «Fine stagione».
- **Collazioni a più testimoni**, rese con un `msDesc` per ciascun autografo collazionato in
  `sourceDesc`: AuIn21_1 «Dodici Maggio» (`ms-AuIn18`/`19`/`20`/`21`),
  AuIn24 «Al pomeriggio radioso» (`ms-AuIn22`/`23`/`24`),
  AuIn26 «Felici, rondini portate dal vento» (`ms-AuIn22`/`26`) e
  AuIn32_2 «Monologo di Giovanna» (`ms-AuIn31` + `ms-AuIn32`).
- **Manoscritti condivisi**, resi con un solo `msDesc` e più `msItem`: AuIn32_1 «Luna e nuvole»
  (`ms-AuIn32`, due testi insieme a «Monologo di Giovanna») e AuIn33 «Primavera e morte»
  (`ms-AuIn33`, la poesia e un appunto di lettera in francese sul verso).
- **AuIn27** «Epicedio per il gatto di N.» — apparato con trasposizione
  (`metamark`/`listTranspose`/`transpose`); i tre versi della stabilizzazione alternativa
  (vv. 9-11) sono marcati `rend="riservato"` e oscurati nello specimen. Le `handNote`
  distinguono l’inchiostro blu della stesura base (`#pen1`) dal nero degli interventi tardivi
  (`#pen2`).
- **AuIn34** «Con ritmo uguale, sempre le stesse parole» — apparato genetico a quattro testimoni,
  con correzioni immediate (`#pen1`) e integrazioni tardive nell’interlinea (`#pen2`).
- **AuIn32_1 / AuIn33** citano «Autunno» (AuIn9_4) e «Luna in autunno» (AuIn21_2) in una matrice
  comparativa `rend="riservato"`, conservata nel master e oscurata nello specimen.

### Cambiato
- **`build/verifica_specimen.py`** (R1) — come R2, non considera il contenuto delle `<note>`;
  una `<rdg>` di solo commento (il titolo assente di AuIn12) non è più segnalata come
  testo-edizione leggibile.
- **`build/verifica_specimen.py`** (R2) — tra gli identificatori ammessi è incluso anche il
  titolo di `titleStmt`, così un verso che coincide con il titolo-incipit non è più un falso
  positivo.

### Corretto
- **AuIn10_1** — il francesismo «lorette» è reso con `textLang mainLang="it" otherLangs="fr"`
  (nell'originale erano due `textLang`, non validi).
- **AuIn12** — `@type` «substition» → «substitution»; `@wit` resi tutti `#`-prefissati (senza il
  cancelletto il puntatore non risolve al testimone); `@place` «above» → «supralinear».
- **Refusi di dato chiusi nei nuovi file**: `idno` del `msDesc` riportato al numero d’autografo
  corretto («Busta II, fascicolo 4,N»), là dove il modello commentato dell’originale recava un
  numero errato; `@type` «substition» → «substitution» e `@place` «above» → «supralinear»
  (AuIn34); `@type` «ovestrike» → «overstrike» (AuIn35); `note type="contexual"` → «context»
  (AuIn33, 35, 37, 38); `fw/@place` «margin_right» → «margin-topright».
- **AuIn27 / AuIn32** — le `handNote` sono state allineate all’uso descritto nelle note critiche,
  invertito nelle dichiarazioni dell’originale (in AuIn27 `#pen1` = inchiostro blu della stesura
  base e `#pen2` = nero tardivo; in AuIn32 entrambe inchiostro nero).
- **AuIn35** — corretta la nota metrica, «quattro» → «tre» strofe di quartine (il testo ha 12 vv.).

### Rimosso
- Artefatti del modello «Versioning Machine» nei file del lotto 3 (`facsimile`/`graphic`,
  `pb ed/facs`, `extent`/`distributor`/`pubPlace`, `projectDesc`/`refsDecl` vuoti). In **AuIn12**,
  inoltre, la nota `type="render"` (legenda del font).
- Gli stessi artefatti VM negli autografi migrati nel resto della giornata (AuIn13-38), e la nota
  `type="render"` in **AuIn34**. In **AuIn33**, una `<correction>` di `editorialDecl` ereditata da
  un altro autografo, che descriveva un intervento `supplied`/`gap` assente in questo testo.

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
