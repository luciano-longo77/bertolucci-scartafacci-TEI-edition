#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
catalogo.py — genera il CATALOGO DEGLI AUTOGRAFI dai master TEI «Scartafacci».

Legge la <msDesc> (e la testata) di ogni file in texts/ e produce una tavola
d'insieme del corpus: una riga per componimento, con la sigla del testimone,
il titolo, l'anno, la segnatura d'archivio, le dimensioni, il numero di versi
e il numero di STRATIGRAFIE (le fasi redazionali, esclusa l'edizione critica),
più il link alla risorsa TEI. Serve da mappa del corpus e da controllo di
coerenza delle descrizioni.

Non contiene testo poetico oltre al titolo del componimento (identificatore):
l'output è quindi pubblicabile nel motore pubblico.

Uso:
    python3 build/catalogo.py texts/ --out documentation/08-catalogo-autografi.md
    python3 build/catalogo.py texts/            # stampa su schermo
Dipendenza: lxml.
"""
import argparse, re, sys, datetime
from pathlib import Path
from lxml import etree

T = "{http://www.tei-c.org/ns/1.0}"
XML_ID = "{http://www.w3.org/XML/1998/namespace}id"
def ln(e): return etree.QName(e).localname
def txt(e): return re.sub(r"\s+", " ", "".join(e.itertext())).strip() if e is not None else ""

def anno_di(data):
    anni = re.findall(r"\d{4}", data or "")
    if not anni: return "/"
    return anni[0] if len(set(anni)) == 1 else f"{min(anni)}–{max(anni)}"

def scheda(path: Path):
    r = etree.parse(str(path)).getroot()
    sigla = r.get(XML_ID) or path.stem
    titolo = txt(r.find(f".//{T}titleStmt/{T}title")) or "—"
    # nelle collazioni la scheda descrive l'autografo eponimo (ms-<sigla>), non il primo collazionato;
    # se l'autografo raccoglie più testi il suo id è senza numero del testo (AuIn32_2 → ms-AuIn32)
    md = r.find(f".//{T}msDesc[@{XML_ID}='ms-{sigla}']")
    if md is None:
        md = r.find(f".//{T}msDesc[@{XML_ID}='ms-{sigla.split('_')[0]}']")
    if md is None:
        md = r.find(f".//{T}msDesc")
    if md is None:
        md = r
    segnatura = txt(md.find(f".//{T}msIdentifier/{T}idno")) or "—"
    od = md.find(f".//{T}origin//{T}origDate")
    data = txt(od) if od is not None else txt(md.find(f".//{T}support//{T}date"))
    anno = anno_di(data)
    dim = md.find(f".//{T}dimensions")
    if dim is not None:
        h = txt(dim.find(f"{T}height")); w = txt(dim.find(f"{T}width")); u = dim.get("unit") or ""
        dimensioni = f"{h}×{w} {u}".strip() if (h or w) else "—"
    else:
        dimensioni = "—"
    ns = [int(m.group()) for l in r.iter(T + "l")
          for m in [re.fullmatch(r"\d+", (l.get("n") or "").strip())] if m]
    versi = max(ns) if ns else "—"
    stratigrafie = sum(1 for w in r.iter(T + "witness") if not (w.get(XML_ID) or "").endswith("-c"))  # txt-c, txt46-c…: testi critici
    return dict(sigla=sigla, titolo=titolo, segnatura=segnatura, ms=md.get(XML_ID) or segnatura,
                anno=anno, dimensioni=dimensioni, versi=versi, stratigrafie=stratigrafie)

def genera_md(schede, fonte="texts/"):
    schede = sorted(schede, key=lambda s: s["sigla"])
    manoscritti = {s["ms"] for s in schede}  # xml:id del msDesc: una segnatura può comprendere più autografi
    oggi = datetime.date.today().isoformat()
    o = []
    o.append("# Catalogo degli autografi — «Scartafacci» di Attilio Bertolucci\n")
    o.append(f"*Generato il {oggi} da `build/catalogo.py` dai file in `{fonte}` · "
             f"{len(manoscritti)} manoscritti, {len(schede)} componimenti. Autore: Attilio Bertolucci.*\n")
    o.append("| Testimone | Componimento | Anno | Segnatura | Dimensioni | Versi | Stratigrafie | TEI |")
    o.append("|---|---|---|---|---:|---:|---:|:--:|")
    for s in schede:
        tei = f"[TEI](../specimen/{s['sigla']}.public.xml)"
        o.append(f"| {s['sigla']} | {s['titolo']} | {s['anno']} | {s['segnatura']} | "
                 f"{s['dimensioni']} | {s['versi']} | {s['stratigrafie']} | {tei} |")
    o.append("")
    o.append("> «Testimone» è la sigla dell'autografo; «Stratigrafie» conta le fasi redazionali, "
             "esclusa l'edizione critica (Tc). Più componimenti con la stessa segnatura appartengono "
             "allo stesso manoscritto (così AuIn2 e AuIn2_2, le due carte dell'autografo 2), tranne i testi "
             "PreSirio, che sotto un'unica segnatura comprendono due autografi (PreSirio_1-4 e PreSirio_5-8). "
             "Il link «TEI» punta allo specimen pubblico (testo oscurato).")
    o.append("")
    return "\n".join(o)

def main():
    ap = argparse.ArgumentParser(description="Genera il catalogo degli autografi dai master TEI.")
    ap.add_argument("input"); ap.add_argument("--out")
    args = ap.parse_args()
    src = Path(args.input)
    files = sorted(src.glob("*.xml")) if src.is_dir() else [src]
    if not files:
        sys.exit("Nessun file .xml trovato.")
    md = genera_md([scheda(f) for f in files], (src.as_posix().rstrip("/") + "/") if src.is_dir() else src.name)
    if args.out:
        Path(args.out).parent.mkdir(parents=True, exist_ok=True)
        Path(args.out).write_text(md, encoding="utf-8")
        print(f"catalogo: {args.out}")
    else:
        print(md)

if __name__ == "__main__":
    main()
