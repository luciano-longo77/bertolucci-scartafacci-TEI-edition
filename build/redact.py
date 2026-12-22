#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
redact.py — genera lo SPECIMEN PUBBLICO di un file TEI «Scartafacci».

Dal master privato produce una copia in cui è OSCURATO (▒) il solo TESTO-EDIZIONE:
i versi del corpo (l), le letture dell'apparato (rdg/lem) e gli interventi che ne
fanno parte (del, add, retrace, supplied, hi…). È quella marcatura che, letta per
intero, RICOSTRUISCE il componimento inedito e tutte le sue fasi: riproduzione
dell'opera protetta, non citazione.

Restano LEGGIBILI:
  • identificazione — titolo, incipit, explicit (prassi catalografica);
  • descrizione — summary e tutta la msDesc;
  • COMMENTO del curatore — ogni <note> (critica, fisica, biografica).
Le note possono citare frammenti di verso: in sede di critica e ricerca la
citazione è legittima (diritto di citazione, art. 70 l. 633/1941). Ciò che non
si pubblica è l'opera per intero, non il commento che la discute.

ECCEZIONE — @rend="riservato": un elemento del commento che, pur essendo dentro
una <note>, riproduce l'opera per esteso (p.es. una tavola comparativa che
trascrive tutti i versi) va marcato rend="riservato". Il suo contenuto resta nel
master privato ma viene OSCURATO nello specimen: si pubblica la discussione, non
la ritrascrizione. Il marcatore vale anche dentro le note, dove ZONE non arriva.

ECCEZIONE INVERSA — <supplied resp="#LL"> fuori da una zona-opera: è una
integrazione editoriale di METADATO (tipicamente una datazione congetturale), non
una ricostruzione dell'opera, e resta LEGGIBILE. Un <supplied> che ricostruisce
un verso sta dentro <l>/<rdg> (zona-opera) e viene comunque oscurato.

Uso:
    python3 build/redact.py texts/AuIn1.xml --out specimen/AuIn1.public.xml
    python3 build/redact.py texts/ --out specimen/
Dipendenza: lxml.
"""
import argparse, sys
from pathlib import Path
from lxml import etree

def ln(el): return etree.QName(el).localname
BLOCK = "▒▒▒"
# elementi che trascrivono il TESTO dell'opera nel corpo: il loro contenuto si oscura.
# NON vi figurano incipit/explicit/title (identificazione) né note (commento).
ZONE = {"l", "rdg", "lem", "supplied"}
# marcatore esplicito: commento che riproduce l'opera per esteso, da oscurare
# nello specimen pur restando nel master (vale anche dentro una <note>).
RISERVATO = "riservato"

def oscura(s):
    if not s or not s.strip():
        return s
    lead = s[:len(s) - len(s.lstrip())]
    trail = s[len(s.rstrip()):]
    return lead + BLOCK + trail

def oscura_sottoalbero(el):
    """Oscura ogni testo nel sottoalbero di el (anche dentro le note), senza
    toccarne il tail, che appartiene al flusso del genitore."""
    if el.text:
        el.text = oscura(el.text)
    for figlio in el:
        oscura_sottoalbero(figlio)
        if figlio.tail:
            figlio.tail = oscura(figlio.tail)

# ---- oscura il testo nelle zone dell'opera; NON entra nelle note (il commento resta) ----
def processa(el, dentro):
    if not isinstance(el.tag, str):  # commento o PI: li toglie redigi(), ma il tail va oscurato dal genitore
        return
    if ln(el) == "note":
        return                       # le note (commento) restano integre
    # <supplied resp="#LL"> fuori da una zona-opera: integrazione editoriale di METADATO
    # (p.es. datazione congetturale), non ricostruzione dell'opera → resta leggibile.
    editoriale = (ln(el) == "supplied" and el.get("resp") == "#LL" and not dentro)
    qui = (dentro or (ln(el) in ZONE)) and not editoriale
    if qui and el.text:
        el.text = oscura(el.text)
    for figlio in el:
        processa(figlio, qui)
        if qui and figlio.tail:
            figlio.tail = oscura(figlio.tail)

PI = ('<?xml-model href="../schema/bertolucci.rng"\n'
      '            type="application/xml" schematypens="http://relaxng.org/ns/structure/1.0"?>\n'
      '<?xml-model href="../schema/bertolucci.isosch.sch"\n'
      '            type="application/xml" schematypens="http://purl.oclc.org/dsdl/schematron"?>\n')
NOTICE = ('<!-- SPECIMEN PUBBLICO — testo-edizione (versi e apparato) OSCURATO (▒).\n'
          '     Identificazione (titolo/incipit/explicit) e commento del curatore conservati\n'
          '     (diritto di citazione). Generato da build/redact.py dal master privato. -->\n')

def redigi(path: Path) -> str:
    tree = etree.parse(str(path))
    root = tree.getroot()
    for el in root.iter():                       # pre-passata: commento marcato riservato,
        if isinstance(el.tag, str) and el.get("rend") == RISERVATO:   # oscurato anche dentro le note
            oscura_sottoalbero(el)
    processa(root, False)                        # oscura i versi e l'apparato
    for c in root.xpath("//comment()"):          # via i commenti del master (possono citare versi)
        p = c.getparent()
        if p is not None:
            if c.tail:                            # lxml rimuove anche il tail: va conservato
                prev = c.getprevious()
                if prev is not None:
                    prev.tail = (prev.tail or "") + c.tail
                else:
                    p.text = (p.text or "") + c.tail
            p.remove(c)
    body = etree.tostring(root, encoding="unicode")
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + PI + NOTICE + body + "\n"

def main():
    ap = argparse.ArgumentParser(description="Genera specimen pubblici: versi e apparato oscurati, commento conservato.")
    ap.add_argument("input"); ap.add_argument("--out", required=True)
    args = ap.parse_args()
    src = Path(args.input); out = Path(args.out)
    files = sorted(src.glob("*.xml")) if src.is_dir() else [src]
    if not files:
        sys.exit("Nessun file .xml trovato.")
    (out if src.is_dir() else out.parent).mkdir(parents=True, exist_ok=True)
    for f in files:
        dst = (out / (f.stem + ".public.xml")) if src.is_dir() else out
        dst.write_text(redigi(f), encoding="utf-8")
        print(f"specimen: {dst}")

if __name__ == "__main__":
    main()
