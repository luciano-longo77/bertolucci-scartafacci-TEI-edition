#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verifica_specimen.py — cancello di controllo da eseguire PRIMA di committare uno specimen.

Verifica che lo specimen pubblico rispetti la regola di redazione (vedi
documentation/00-convenzioni.md, «Regola di redazione pubblica»):

  R1  CORPO OSCURATO  (HARD) — versi <l> e apparato <rdg>/<lem> completamente ▒.
                               Si controlla sul solo specimen (niente master): adatto alla CI pubblica.
  R2  NIENTE VERSI INTERI (HARD) — nessuna parte leggibile FUORI dalle note (summary, descrizione…)
                               riproduce per intero un verso del componimento, SALVO incipit ed explicit
                               (identificatori ammessi dalla prassi catalografica). Le <note> sono
                               esentate: in nota critica la citazione di un verso è lecita (la somma
                               resta sorvegliata da R3). Richiede il master.
  R3  CITAZIONI = FRAMMENTI (WARN) — le parole del componimento recuperabili dalle sole <note> non
                               superano una soglia: le citazioni devono restare frammenti a fini di
                               critica, non sommarsi fino a ritrascrivere il testo. Richiede il master.

Uso:
  # completo (strato privato, prima del commit):
  python3 build/verifica_specimen.py --master texts/AuIn1.xml specimen/AuIn1.public.xml
  # solo R1 (struttura, senza master — es. in CI sul repo pubblico):
  python3 build/verifica_specimen.py specimen/AuIn1.public.xml

Esce con codice 2 se una regola HARD (R1/R2) è violata; 0 altrimenti (le WARN non bloccano,
ma vanno lette: la responsabilità editoriale resta del curatore). Dipendenza: lxml.
"""
import argparse, re, sys
from lxml import etree

T = "{http://www.tei-c.org/ns/1.0}"
def ln(e): return etree.QName(e).localname

def norm(s):
    s = (s or "").replace("▒", " ")
    s = re.sub(r"[^0-9a-zàèéìòóùü]+", " ", s.lower())
    return re.sub(r"\s+", " ", s).strip()

# ── soglie, tarabili dal curatore ──────────────────────────────────────────────
MIN_PAROLE_VERSO = 4     # un «verso» più corto di così non fa testo ai fini di R2
SOGLIA_COPERTURA = 0.66  # oltre questa frazione di parole-verso recuperabili dalle note: WARN
# ────────────────────────────────────────────────────────────────────────────────

def testo_el(e):
    return "".join(e.itertext())

def testo_opera(e):
    """Testo di e ESCLUSO il contenuto delle <note> annidate: in un <l>/<rdg> il commento
    (una nota critica) è leggibile per sua natura e non è testo-edizione da oscurare."""
    parti = []
    def rec(x):
        if x.text:
            parti.append(x.text)
        for c in x:
            if isinstance(c.tag, str) and ln(c) == "note":
                pass                      # salta il commento
            else:
                rec(c)
            if c.tail:
                parti.append(c.tail)
    rec(e)
    return "".join(parti)

def versi_master(path):
    """Linee del componimento (da <l>, <rdg>, <lem>), vocabolario di contenuto e
    identificatori ammessi (TUTTI gli incipit/explicit: un ms a più testi ne ha più d'uno).
    Ritorna (linee, vocabolario, identificatori)."""
    r = etree.parse(path).getroot()
    linee = set()
    for l in r.iter(T + "l"):
        app = l.find(T + "app")
        if app is None:
            n = norm(testo_el(l))
            if n: linee.add(n)
        else:
            for rd in list(app.iter(T + "rdg")) + list(app.iter(T + "lem")):
                n = norm(testo_el(rd))
                if n: linee.add(n)
    vocab = {w for L in linee for w in L.split() if len(w) >= 4}
    ident = {norm(testo_el(e)) for e in r.iter(T + "incipit")}
    ident |= {norm(testo_el(e)) for e in r.iter(T + "explicit")}
    # il titolo dell'opera (titleStmt) è un identificatore: quando coincide col primo
    # verso (titolo = incipit), quel verso è pubblico come titolo e non va segnalato.
    t = r.find(f".//{T}titleStmt/{T}title")
    if t is not None:
        ident.add(norm(testo_el(t)))
    ident -= {""}
    return linee, vocab, ident

def _in_nota(el):
    """True se l'elemento è una <note> o sta dentro una <note>."""
    p = el
    while p is not None:
        if isinstance(p.tag, str) and ln(p) == "note":
            return True
        p = p.getparent()
    return False

def nodi_leggibili(root):
    """Stringhe di testo leggibile (non oscurato) dello specimen, nodo per nodo,
    ESCLUSO il contenuto delle <note>: la citazione di verso in nota critica è
    lecita (R2 esenta le note; la somma resta sorvegliata da R3)."""
    out = []
    for el in root.iter():
        if not isinstance(el.tag, str):
            continue
        # el.text appartiene a el: si salta se el è/sta in una nota
        if el.text and el.text.replace("▒", "").strip() and not _in_nota(el):
            out.append(el.text)
        # el.tail appartiene al genitore: si salta se il genitore è/sta in una nota
        if el.tail and el.tail.replace("▒", "").strip():
            par = el.getparent()
            if par is None or not _in_nota(par):
                out.append(el.tail)
    return out

def note_parole(root):
    """Tutte le parole (len>=4) contenute nelle <note> dello specimen."""
    words = set()
    for nota in root.iter(T + "note"):
        for w in norm(testo_el(nota)).split():
            if len(w) >= 4:
                words.add(w)
    return words

def main():
    ap = argparse.ArgumentParser(description="Controllo pre-commit di uno specimen pubblico.")
    ap.add_argument("specimen")
    ap.add_argument("--master", help="file master privato (per R2 e R3)")
    args = ap.parse_args()

    sroot = etree.parse(args.specimen).getroot()
    hard = []   # violazioni che BLOCCANO
    warn = []   # avvisi

    # ── R1: corpo oscurato ──────────────────────────────────────────────────
    r1 = []
    for tag in ("l", "rdg", "lem"):
        for e in sroot.iter(T + tag):
            t = testo_opera(e).strip()   # esclude le <note>: un rdg di solo commento è lecito
            if t and "▒" not in t:
                r1.append((tag, norm(t)[:60]))
    if r1:
        hard.append(("R1", f"{len(r1)} elementi di corpo con testo LEGGIBILE (devono essere ▒):",
                     [f"<{tag}> {t!r}" for tag, t in r1]))
    else:
        print("R1  corpo oscurato .......... OK (versi e apparato tutti ▒)")

    # ── R2 / R3: richiedono il master ───────────────────────────────────────
    if args.master:
        linee, vocab, ammessi = versi_master(args.master)   # ammessi = tutti gli incipit/explicit
        proibite = {L for L in linee if L not in ammessi and len(L.split()) >= MIN_PAROLE_VERSO}

        # R2: nessun verso intero (proibito) riprodotto in un nodo leggibile.
        # Si scartano i nodi che SONO un identificatore ammesso (incipit/explicit):
        # il loro testo è pubblicabile per intero, e un verso più breve può esservi
        # contenuto come sottostringa (p.es. l'explicit che ripete l'ultimo verso)
        # senza che ciò costituisca una riproduzione illecita.
        leggibili = [n for n in (norm(s) for s in nodi_leggibili(sroot)) if n and n not in ammessi]
        viol = []
        for L in proibite:
            for nodo in leggibili:
                if L and L in nodo:
                    viol.append(L)
                    break
        if viol:
            hard.append(("R2", f"{len(viol)} verso/i INTERO/I riprodotto/i in parti leggibili FUORI dalle note "
                               f"(ammessi solo incipit/explicit):",
                         [repr(v[:70]) for v in viol]))
        else:
            print(f"R2  niente versi interi ..... OK ({len(proibite)} versi controllati; "
                  f"note escluse, incipit/explicit esclusi)")

        # R3: copertura del vocabolario-verso da parte delle sole note
        nw = note_parole(sroot)
        recuperabili = vocab & nw
        cop = (len(recuperabili) / len(vocab)) if vocab else 0.0
        riga = f"R3  citazioni frammentarie .. copertura note = {cop:.0%} del lessico-verso " \
               f"({len(recuperabili)}/{len(vocab)} parole; soglia {SOGLIA_COPERTURA:.0%})"
        if cop > SOGLIA_COPERTURA:
            warn.append(("R3", riga + "  → le note recuperano gran parte del testo: verificare che "
                                      "restino frammenti e non una ritrascrizione.",
                         sorted(recuperabili)))
        else:
            print(riga + "  → OK")
    else:
        print("R2/R3  saltati (nessun --master): controllo solo strutturale (R1).")

    # ── esito ────────────────────────────────────────────────────────────────
    print()
    for code, msg, dett in warn:
        print(f"⚠  {code}  {msg}")
        if dett: print("     parole:", ", ".join(dett))
    for code, msg, dett in hard:
        print(f"✗  {code}  {msg}")
        for d in dett: print("     •", d)

    if hard:
        print(f"\nESITO: BLOCCATO — {len(hard)} regola/e HARD violata/e. Non committare lo specimen.")
        sys.exit(2)
    if warn:
        print(f"\nESITO: PASSA con {len(warn)} avviso/i — rileggere prima di committare (giudizio del curatore).")
        sys.exit(0)
    print("\nESITO: PASSA — lo specimen rispetta la regola di redazione.")
    sys.exit(0)

if __name__ == "__main__":
    main()
