# 3. Mani e mezzi scrittori
## Edizione scientifica digitale degli «Scartafacci» di Attilio Bertolucci

*Edizione critico-genetica in TEI P5 degli autografi inediti di Attilio Bertolucci
(1930–1940) conservati presso l'Archivio di Stato di Parma.*

![TEI P5](https://img.shields.io/badge/TEI-P5-blue) ![Stato](https://img.shields.io/badge/stato-attiva-brightgreen) ![Documentazione](https://img.shields.io/badge/documentazione-CC%20BY%204.0-green) ![Testi](https://img.shields.io/badge/testi-%C2%A9%20protetti-lightgrey)

## 3.1 `<handNotes>` / `<handNote>` (mani locali al file; vocabolario nell'header)

L'header di corpus (`header/corpus-header.xml`) dichiara, nel suo `<profileDesc>`, il **vocabolario
dei mezzi scrittori** (`@medium`): una `<handNote>` per mezzo (`medium-inchiostro-nero`,
`medium-inchiostro-blu`, `medium-matita-grigia`, `medium-dattiloscritto`). Le **mani** vere e proprie
(`#pen1`, `#pen2`, …) sono invece **locali a ciascun file**: ogni file le dichiara nelle proprie
`<handNotes>` facendole puntare a uno di quei `@medium`, e lo stesso id può indicare un mezzo diverso
in file diversi. Gli interventi del corpo le richiamano con `@hand`.

```xml
<!-- header di corpus: vocabolario dei @medium -->
<handNotes>
  <handNote xml:id="medium-inchiostro-nero" scribe="Bertolucci" medium="inchiostro-nero"/>
  <handNote xml:id="medium-matita-grigia"   scribe="Bertolucci" medium="matita-grigia"/>
</handNotes>

<!-- nel singolo file: mani locali che puntano a un @medium -->
<handNotes>
  <handNote xml:id="pen1" medium="inchiostro-nero" scribe="Bertolucci" script="handwritten"/>
  <handNote xml:id="pen2" medium="matita-grigia"   scribe="Bertolucci" script="handwritten"/>
</handNotes>
```

- **`@xml:id`** — identificativo (`pen1`, `pen2`): è il «ponte» fra la
  dichiarazione locale nel file e i richiami in `<text><body>` (`hand="#pen1"`).
- **`@medium`** — mezzo scrittorio, da **vocabolario controllato** (§3.3).
- **`@scribe`** — soggetto operante (qui sempre *Bertolucci*).

**Una mano, un mezzo.** Ogni `<handNote>` dichiara **un solo** `@medium`. Se in un
autografo convivono più strumenti, si dichiarano **più mani** (`#pen1`, `#pen2`),
mai un `@medium` composito.

## 3.2 Richiamo nel testo

Ogni intervento scrittorio dichiara la mano con `@hand`:

```xml
<add place="inline" type="integration" hand="#pen2">Sempre smorta e</add>
<del rend="overstrike" hand="#pen1">E stanca</del>
```

## 3.3 Vocabolario dei `@medium` (chiuso)

I valori di `@medium` sono **vincolati** dallo schema (ODD + Schematron): fuori
vocabolario, il file non valida.

| Valore | Significato |
|---|---|
| `inchiostro-nero` | penna a inchiostro nero |
| `inchiostro-blu` | penna a inchiostro blu |
| `matita-grigia` | matita grigia |
| `dattiloscritto` | battitura a macchina |

Mani standard del progetto (uso *tipico*): `#pen1` = `inchiostro-nero` (fasi a
inchiostro: Tb0/Tb1), `#pen2` = `matita-grigia` (interventi a matita: T1).

> Il numero di inchiostrazione, se serve distinguerlo, va tenuto separato
> (es. in `@n` o in nota), **non** fuso nel valore. Aggiungere un mezzo richiede
> **due** modifiche coordinate: la `valList` nell'ODD **e** la lista
> `$medium-ammessi` nello Schematron.
