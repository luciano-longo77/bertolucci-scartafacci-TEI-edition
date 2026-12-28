# 9. Stato della migrazione

## Edizione scientifica digitale degli «Scartafacci» di Attilio Bertolucci

*Resoconto della migrazione dal modello «Versioning Machine» (VM) al modello di progetto. Stato al commit `6ea8cbd` (2026-12-27).*

## 9.1 Esito della migrazione

Il livello principale della cartella `samples` di «Versioning Machine» conserva sessanta matrici, cinquantadue fra autografi (`AuIn*`) e dattiloscritti (`Ds*`) e otto testi anteriori a «Sirio» (`PreSirio_*`). Il modello di progetto presenta oggi sessanta specimen, uno per ciascun componimento, depositati in `specimen/` come file `*.public.xml`. Il confronto fra le due serie non registra matrici rimaste senza specimen corrispondente né specimen privi della matrice di partenza, e la migrazione del corpus è quindi conclusa. I sessanta componimenti si distribuiscono su quarantasei manoscritti, secondo il catalogo degli autografi [`08-catalogo-autografi.md`](08-catalogo-autografi.md), perché un singolo autografo può raccogliere più testi.

## 9.2 Il trasferimento da un modello all'altro

Il modello VM lasciava nel file una serie di elementi funzionali alla sua visualizzazione ed estranei alla descrizione del testo: il richiamo al foglio di stile `vmachine.xsl`, gli elementi `<facsimile>` e `<graphic>`, i `<pb>` d'immagine, i campi `extent`, `distributor` e `pubPlace`, i blocchi vuoti `projectDesc` e `refsDecl`, le note `type="render"`. Il trasferimento rimuove questi elementi e ricostruisce la descrizione del testimone (`msDesc`) secondo lo schema di progetto, con la segnatura d'archivio ricondotta al numero d'autografo corretto.

L'apparato è stato riportato al metodo del progetto, la parallel-segmentation senza elemento `<lem>`, con la lezione critica affidata a un `<rdg>` del testimone critico. L'identificatore di quel testimone è `txt-c` nei testi a redazione singola e `txtNN-c`, col numero dell'autografo, nelle nove collazioni a più testimoni, dove la sigla deve restare distinta da un autografo all'altro.

Gli attributi descrittivi sono stati ricondotti al vocabolario chiuso del progetto. Il mezzo scrittorio (`@medium`) ammette i soli quattro valori `inchiostro-nero`, `inchiostro-blu`, `matita-grigia` e `dattiloscritto`, mentre le mani (`#pen1`, `#pen2`, …) restano locali a ciascun file e non rinviano a un elenco di corpus. I puntatori `@wit`, `@hand` e `@target` sono stati prefissati con `#` e verificati uno per uno, e i refusi di marcatura delle matrici sono stati normalizzati, per esempio `substition` in `substitution` e `contexual` in `context`.

L'ultima operazione genera lo specimen pubblico. Lo strumento [`build/redact.py`](../build/redact.py) oscura il corpo del testo col carattere `▒` e lascia il testo integrale nello strato privato, fuori dal repository pubblico. Le divergenze delle matrici di partenza sono state registrate nel [`CHANGELOG.md`](../CHANGELOG.md) e lasciate invariate nel merito, perché la migrazione trasferisce la codifica esistente e non la rivede.

Il 2026-12-27 il trasferimento è stato reso più aderente alle matrici. Le mani (`handNote`) omesse in ventidue file sono state ripristinate, e da AuIn1 è stato tolto l'attributo `@varSeq`, che le matrici di partenza non recano.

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

La descrizione dei testimoni segue tre modelli, secondo il rapporto fra l'autografo e il testo. Un componimento a redazione singola occupa un `msDesc` con un solo `msItem`. Quando un autografo raccoglie più testi, come AuIn32_1, che porta «Luna e nuvole» insieme a «Monologo di Giovanna», un solo `msDesc` descrive l'autografo e un `msItem` distinto descrive ciascun testo. Nelle collazioni a più testimoni ogni autografo collazionato ha il proprio `msDesc`, e i file con più `msDesc` sono nove: AuIn21_1, AuIn24, AuIn26, AuIn32_2, AuIn42, AuIn44, AuIn47, AuIn50, Ds1.

Alcuni file richiedono una marcatura aggiuntiva. AuIn27 registra una trasposizione con `metamark` e `listTranspose`; Ds2, primo dattiloscritto del corpus, porta `medium="dattiloscritto"`; le matrici che citano altri autografi a scopo comparativo marcano quei richiami con `rend="riservato"`, che li oscura nello specimen pubblico, come accade in AuIn9_4, AuIn32_1 e AuIn47.

Il mezzo scrittorio distingue i testi vergati interamente a matita da quelli in cui la matita interviene su una base a inchiostro. Sette testi sono interamente a matita (`medium="matita-grigia"`), AuIn9_2, AuIn9_3, AuIn9_4, AuIn9_5, AuIn13_2, AuIn17 e AuIn59. In altri sei la matita compare solo per singoli interventi su una stesura a inchiostro nero, AuIn1, AuIn4, AuIn5, AuIn13_1, AuIn21_2 e Ds1.

## 9.5 Esito delle prove

Le prove sono state rieseguite in locale sul commit `6ea8cbd`. La CI «Validazione TEI» ha dato esito positivo sull'ultimo commit che ha modificato gli specimen (`382c119`, 2026-12-27), i cui specimen coincidono con quelli di `6ea8cbd`.

| Prova | Ambito | Esito |
|---|---|---|
| Buona formazione (XML/SCH/ODD) | 63 file di `schema/`, `header/`, `specimen/` | 0 mal formati |
| Grammatica RNG (jing) | header + 60 specimen | 61 conformi |
| Integrità Schematron ISO (Saxon-HE) | header + 60 specimen | 61 conformi |
| Redazione R1 (forma CI) | 60 specimen | 0 bloccati |
| CI «Validazione TEI» (commit `382c119`) | header + specimen | esito positivo |
