# 9. Stato della migrazione

## Edizione scientifica digitale degli «Scartafacci» di Attilio Bertolucci

*Resoconto della migrazione dal modello «Versioning Machine» (VM) al modello di progetto. Riferito al commit `bf9f6ce` (2026-12-22).*

## 9.1 Sintesi

La migrazione del corpus dal modello VM al modello di progetto è conclusa: tutte le matrici di partenza sono state trasferite.

- **60 componimenti** migrati, uno per `specimen/*.public.xml`;
- **46 manoscritti**, secondo il catalogo in [`08-catalogo-autografi.md`](08-catalogo-autografi.md);
- **60 matrici VM** di partenza (livello principale della cartella `samples` del progetto VM), tutte trasferite: 52 fra autografi (`AuIn*`) e dattiloscritti (`Ds*`) e 8 testi anteriori a «Sirio» (`PreSirio_*`);
- **0 matrici non trasferite**, **0 specimen senza matrice** di partenza.

## 9.2 Dal modello VM al modello di progetto

Per ogni file il trasferimento ha comportato:

- rimozione degli artefatti VM: foglio `vmachine.xsl`, `<facsimile>`/`<graphic>`, `<pb>` d'immagine, `extent`/`distributor`/`pubPlace`, blocchi `projectDesc`/`refsDecl` vuoti, note `type="render"`;
- `msDesc` ricostruito dallo schema di progetto (segnatura d'archivio al numero d'autografo corretto);
- apparato in *parallel-segmentation* **senza `<lem>`**, lezione critica come `<rdg>` del testimone critico, `txt-c` nei testi singoli e `txtNN-c` (con il numero dell'autografo) nelle nove collazioni;
- `@medium` ricondotto al vocabolario chiuso (`inchiostro-nero`, `inchiostro-blu`, `matita-grigia`, `dattiloscritto`); mani (`#pen1`, `#pen2`, …) locali al file;
- puntatori `@wit`/`@hand`/`@target` prefissati con `#` e risolti; refusi di marcatura normalizzati (per esempio `substition` → `substitution`, `contexual` → `context`);
- generazione dello *specimen* pubblico col corpo oscurato (`▒`) tramite [`build/redact.py`](../build/redact.py), con il testo integrale che resta nello strato privato.

Le divergenze dei file di partenza sono state **segnalate** nel [`CHANGELOG.md`](../CHANGELOG.md) e lasciate invariate nel merito.

Il 2026-12-27 sono state ripristinate le mani (`handNotes`) che il trasferimento aveva omesso in 22 file, ed è stato tolto da AuIn1 l'attributo `@varSeq`, assente nelle matrici.

## 9.3 Corpus migrato, per lotti

La data è quella del primo deposito dello specimen su `main`.

| Data | Lotto | Testi | N. |
|---|---|---|---:|
| 2026-12-04 / 05 | Lotto 1 (con pilota AuIn1) | AuIn1, AuIn2, AuIn2_2, AuIn3, AuIn4, AuIn5 | 6 |
| 2026-12-12 | Lotto 2 | AuIn6, AuIn7, AuIn8, AuIn9_2, AuIn9_3, AuIn9_4, AuIn9_5 | 7 |
| 2026-12-13 | Lotto 3 | AuIn10_1, AuIn10_2, AuIn11, AuIn12, AuIn13_1, AuIn13_2, AuIn14, AuIn15, AuIn16, AuIn17, AuIn18_1, AuIn21_1, AuIn21_2, AuIn24, AuIn26, AuIn27, AuIn28, AuIn29, AuIn30, AuIn32_1, AuIn32_2, AuIn33, AuIn34, AuIn35, AuIn37, AuIn38 | 26 |
| 2026-12-19 | Lotto 6 | AuIn39, AuIn40, AuIn42, AuIn44, AuIn45 | 5 |
| 2026-12-21 | Lotto 7 | AuIn47, AuIn48, AuIn50, AuIn56, AuIn59, AuIn63 | 6 |
| 2026-12-22 | Lotti 8–9 | Ds1, Ds2, PreSirio_1, PreSirio_2, PreSirio_3, PreSirio_4, PreSirio_5, PreSirio_6, PreSirio_7, PreSirio_8 | 10 |

Totale: **60 componimenti**. La numerazione dei lotti è quella dei messaggi di commit; il salto dal 3 al 6 è nella fonte e non indica lotti mancanti.

## 9.4 Modelli di descrizione adottati

- **Testo singolo**: un `msDesc`, un `msItem`.
- **Manoscritto condiviso**: un solo `msDesc` con più `msItem`, quando un autografo raccoglie più testi (per esempio AuIn32_1 «Luna e nuvole» con «Monologo di Giovanna»).
- **Collazione a più testimoni**: un `msDesc` per ciascun autografo collazionato. I file con più `msDesc` sono nove: AuIn21_1, AuIn24, AuIn26, AuIn32_2, AuIn42, AuIn44, AuIn47, AuIn50, Ds1.
- **Casi particolari**: AuIn27 (trasposizione con `metamark`/`listTranspose`); testi interamente a matita (`medium="matita-grigia"`): AuIn9_2, AuIn9_3, AuIn9_4, AuIn9_5, AuIn13_2, AuIn17, AuIn59; Ds2 (primo dattiloscritto del corpus migrato con la mano dichiarata `medium="dattiloscritto"`); matrici comparative che citano altri autografi marcate `rend="riservato"` e oscurate nello specimen (per esempio in AuIn9_4, AuIn32_1, AuIn47).

## 9.5 Esito delle prove (commit `bf9f6ce`)

Le prove sono state rieseguite in locale il 2026-12-27 sul commit indicato; per la CI è riportato l'esito registrato su GitHub. Sono state ripetute nello stesso giorno dopo il ripristino delle mani e la rimozione di `@varSeq` (§9.2), con gli stessi esiti.

| Prova | Ambito | Esito |
|---|---|---|
| Buona formazione (XML/SCH/ODD) | 63 file di `schema/`, `header/`, `specimen/` | 0 mal formati |
| Grammatica RNG (jing) | header + 60 specimen | 61 conformi |
| Integrità Schematron ISO (Saxon-HE) | header + 60 specimen | 61 conformi |
| Redazione R1 (forma CI) | 60 specimen | 0 bloccati |
| CI «Validazione TEI» del commit | `bf9f6ce` | esito positivo |
