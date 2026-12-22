# 7. Diritti e facsimili
## Edizione scientifica digitale degli «Scartafacci» di Attilio Bertolucci

*Edizione critico-genetica in TEI P5 degli autografi inediti di Attilio Bertolucci
(1930–1940) conservati presso l'Archivio di Stato di Parma.*

![TEI P5](https://img.shields.io/badge/TEI-P5-blue) ![Stato](https://img.shields.io/badge/stato-attiva-brightgreen) ![Documentazione](https://img.shields.io/badge/documentazione-CC%20BY%204.0-green) ![Testi](https://img.shields.io/badge/testi-%C2%A9%20protetti-lightgrey)

## 7.1 Testo poetico

Il testo di Attilio Bertolucci è protetto dal diritto d'autore (tutela sino al
2070) ed è edito a stampa in *Il fuoco e la cenere. Versi e prose dal tempo
perduto*, a cura di P. Lagazzi e G. Palli Baroni, Diabasis, 2014. **Non è
distribuito** nell'edizione digitale pubblica. La documentazione può citare
**brevi frammenti** a fini di studio e critica (art. 70, l. 633/1941).

> **Licenze.** Il **codice** (ODD, schemi derivati, script, fogli di trasformazione)
> è rilasciato con licenza MIT; la **documentazione** e i **contenuti del curatore**
> sono rilasciati CC BY 4.0. Il **testo poetico** e le **immagini** dei
> manoscritti **non** rientrano in queste licenze: restano tutelati e non
> distribuiti.

## 7.2 Facsimili

Le riproduzioni fotografiche dei manoscritti appartengono all'**Archivio di Stato
di Parma** e **non sono distribuite**. L'edizione **non** usa
`<facsimile>`/`<graphic>` né puntatori `@facs`: l'esistenza delle riproduzioni e
la loro sede sono documentate, in forma descrittiva, in
`<msDesc><additional><surrogates>`:

```xml
<additional>
  <surrogates>
    <p>Riproduzione fotografica consultabile presso l'Archivio di Stato di Parma;
       non distribuita in questa edizione.</p>
  </surrogates>
</additional>
```

## 7.3 I due strati

L'edizione è **una cosa sola in due strati**:

- un **master privato** (locale) coi file TEI a testo integrale;
- un **motore pubblico** (questo repository) che espone **metodo, schema,
  strumenti e documentazione** senza i testi protetti.

La build pubblica redatta si **genera** dal master oscurando i versi e conservando
struttura, apparato, note del curatore e descrizione dei manoscritti: così si
espone il **modello** senza distribuire il testo.

## 7.4 Regola di redazione pubblica

Il confine non è «parole sì / parole no»: è **opera** contro **citazione**. Non si
pubblica la **riproduzione dell'opera per intero**; la **citazione** di brani per
critica, discussione e ricerca è invece legittima (**diritto di citazione, art. 70
l. 633/1941**). Da qui tre regole, che valgono per ogni specimen in `specimen/`:

- **R1 — Corpo oscurato** *(vincolante)*. Nei file specimen, il testo dei versi
  (`<l>`) e dell'apparato (`<rdg>`/`<lem>`), con gli interventi che vi stanno dentro,
  è **sempre** sostituito da `▒`. È ciò che, letto in fila, ricostruirebbe il
  componimento integrale e tutte le sue fasi.
- **R2 — Niente versi interi** *(vincolante)*. Nessuna parte leggibile **fuori dalle
  note** (`summary`, descrizione) riproduce **per intero** un verso del componimento.
  Fanno eccezione **incipit** ed **explicit**, identificatori ammessi dalla prassi
  catalografica (e il titolo, che coincide con l'incipit). Le `<note>` sono **esentate**:
  in nota critica la citazione di un verso è legittima (diritto di citazione), e la somma
  complessiva resta sorvegliata da R3.
- **R3 — Citazioni = frammenti** *(giudizio del curatore)*. Le citazioni nelle note
  restano **frammenti** a fini di critica: non devono, **sommandosi**, equivalere a
  una ritrascrizione del testo. È responsabilità editoriale del curatore.

### Controllo prima del commit

La redazione è prodotta da [`build/redact.py`](../build/redact.py) (oscura il corpo
per struttura, non per lessico: non può mancare una lezione né mutilare la prosa).
**Prima di committare uno specimen** si esegue il cancello
[`build/verifica_specimen.py`](../build/verifica_specimen.py):

```bash
python3 build/verifica_specimen.py --master texts/AuIn1.xml specimen/AuIn1.public.xml
```

Verifica R1 e R2 (bloccanti: esce con errore se violate) e misura R3 (copertura del
lessico-verso da parte delle sole note, con soglia d'avviso). Senza `--master`
controlla il solo R1 (strutturale): questa forma può girare anche nella CI del repo
pubblico, dove il master non è presente. Lo specimen si committa solo a esito pulito.
