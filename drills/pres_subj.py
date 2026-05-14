#!/usr/bin/env python3
"""Present subjunctive drill."""

import os, random
import engine
from drills import DrillBase

_DIR  = os.path.dirname(os.path.abspath(__file__))
_BASE = os.path.dirname(_DIR)

PRONOUNS = ["yo", "tú", "él/ella", "nosotros", "vosotros", "ellos/ellas"]

MARKERS = ["que", "ojalá que", "espero que", "quiero que", "es importante que", "necesito que"]


def _v(yo, tu, el, nos, vos, ellos, note=""):
    return {
        "yo": yo, "tú": tu, "él/ella": el,
        "nosotros": nos, "vosotros": vos, "ellos/ellas": ellos,
        "note": note,
    }


def is_irregular(note):
    return "irreg" in note or "→" in note


# ── Verb tables ───────────────────────────────────────────────────────────────
# Rule: take present-indicative yo form, drop -o, swap vowel (-AR → e, -ER/-IR → a)
# Stem-changing -AR/-ER: change in all persons except nosotros/vosotros
# Stem-changing -IR: change in all persons including nos/vos (different vowel shift)
PRES_SUBJ_VERBS = {
    # Regular -AR  (hablar: hablo → habl- → hable...)
    "hablar":   _v("hable",    "hables",    "hable",    "hablemos",    "habléis",    "hablen",    "pres subj reg -ar"),
    "trabajar": _v("trabaje",  "trabajes",  "trabaje",  "trabajemos",  "trabajéis",  "trabajen",  "pres subj reg -ar"),
    "escuchar": _v("escuche",  "escuches",  "escuche",  "escuchemos",  "escuchéis",  "escuchen",  "pres subj reg -ar"),
    "viajar":   _v("viaje",    "viajes",    "viaje",    "viajemos",    "viajéis",    "viajen",    "pres subj reg -ar"),
    "comprar":  _v("compre",   "compres",   "compre",   "compremos",   "compréis",   "compren",   "pres subj reg -ar"),
    "llamar":   _v("llame",    "llames",    "llame",    "llamemos",    "llaméis",    "llamen",    "pres subj reg -ar"),
    "llegar":   _v("llegue",   "llegues",   "llegue",   "lleguemos",   "lleguéis",   "lleguen",   "pres subj reg -ar (g→gu)"),
    "buscar":   _v("busque",   "busques",   "busque",   "busquemos",   "busquéis",   "busquen",   "pres subj reg -ar (c→qu)"),
    # Stem-changing -AR (e→ie; nos/vos keep original stem)
    "empezar":  _v("empiece",  "empieces",  "empiece",  "empecemos",   "empecéis",   "empiecen",  "pres subj e→ie + z→c (nos/vos reg)"),
    # Regular -ER  (comer: como → com- → coma...)
    "comer":    _v("coma",     "comas",     "coma",     "comamos",     "comáis",     "coman",     "pres subj reg -er"),
    "beber":    _v("beba",     "bebas",     "beba",     "bebamos",     "bebáis",     "beban",     "pres subj reg -er"),
    "correr":   _v("corra",    "corras",    "corra",    "corramos",    "corráis",    "corran",    "pres subj reg -er"),
    "leer":     _v("lea",      "leas",      "lea",      "leamos",      "leáis",      "lean",      "pres subj reg -er"),
    "vender":   _v("venda",    "vendas",    "venda",    "vendamos",    "vendáis",    "vendan",    "pres subj reg -er"),
    # Stem-changing -ER (e→ie, o→ue; nos/vos keep original stem)
    "querer":   _v("quiera",   "quieras",   "quiera",   "queramos",    "queráis",    "quieran",   "pres subj e→ie (not nos/vos)"),
    "poder":    _v("pueda",    "puedas",    "pueda",    "podamos",     "podáis",     "puedan",    "pres subj o→ue (not nos/vos)"),
    # Regular -IR  (vivir: vivo → viv- → viva...)
    "vivir":    _v("viva",     "vivas",     "viva",     "vivamos",     "viváis",     "vivan",     "pres subj reg -ir"),
    "escribir": _v("escriba",  "escribas",  "escriba",  "escribamos",  "escribáis",  "escriban",  "pres subj reg -ir"),
    "abrir":    _v("abra",     "abras",     "abra",     "abramos",     "abráis",     "abran",     "pres subj reg -ir"),
    "recibir":  _v("reciba",   "recibas",   "reciba",   "recibamos",   "recibáis",   "reciban",   "pres subj reg -ir"),
    # Irregular yo → spreads to all persons (yo drop -o → add opposite vowel endings)
    "tener":    _v("tenga",    "tengas",    "tenga",    "tengamos",    "tengáis",    "tengan",    "irreg pres subj (teng- from tengo)"),
    "hacer":    _v("haga",     "hagas",     "haga",     "hagamos",     "hagáis",     "hagan",     "irreg pres subj (hag- from hago)"),
    "poner":    _v("ponga",    "pongas",    "ponga",    "pongamos",    "pongáis",    "pongan",    "irreg pres subj (pong- from pongo)"),
    "salir":    _v("salga",    "salgas",    "salga",    "salgamos",    "salgáis",    "salgan",    "irreg pres subj (salg- from salgo)"),
    "venir":    _v("venga",    "vengas",    "venga",    "vengamos",    "vengáis",    "vengan",    "irreg pres subj (veng- from vengo)"),
    "decir":    _v("diga",     "digas",     "diga",     "digamos",     "digáis",     "digan",     "irreg pres subj (dig- from digo)"),
    "traer":    _v("traiga",   "traigas",   "traiga",   "traigamos",   "traigáis",   "traigan",   "irreg pres subj (traig- from traigo)"),
    # Completely irregular
    "ser":      _v("sea",      "seas",      "sea",      "seamos",      "seáis",      "sean",      "irreg pres subj"),
    "estar":    _v("esté",     "estés",     "esté",     "estemos",     "estéis",     "estén",     "irreg pres subj"),
    "ir":       _v("vaya",     "vayas",     "vaya",     "vayamos",     "vayáis",     "vayan",     "irreg pres subj"),
    "saber":    _v("sepa",     "sepas",     "sepa",     "sepamos",     "sepáis",     "sepan",     "irreg pres subj"),
    "dar":      _v("dé",       "des",       "dé",       "demos",       "deis",       "den",       "irreg pres subj"),
    "haber":    _v("haya",     "hayas",     "haya",     "hayamos",     "hayáis",     "hayan",     "irreg pres subj"),
}


# ── Drill class ───────────────────────────────────────────────────────────────
class PresSubjDrill(DrillBase):
    name      = "Present Subjunctive"
    data_file = os.path.join(_BASE, ".pres_subj_data.json")

    def setup(self) -> bool:
        mode = self._pick_mode()
        if mode is None:
            return False
        self.active_pairs = [
            f"pres_subj|{v}|{p}"
            for v in PRES_SUBJ_VERBS
            for p in PRONOUNS
            if mode == "all" or is_irregular(PRES_SUBJ_VERBS[v]["note"])
        ]
        if not self.active_pairs:
            print(engine.clr("\n  No verbs found.\n", engine.R))
            return False
        return True

    def show_cheatsheet(self):
        print(f"\n  {engine.BO}{engine.clr('Presente de Subjuntivo', engine.C)}{engine.RE}")
        print(f"  {engine.clr('─'*52, engine.DIM)}")
        lines = [
            "Rule: take present-yo form, drop -o,",
            "      swap ending vowel  (-AR → e,  -ER/-IR → a)",
            "",
            "-AR  →  -e/-es/-e/-emos/-éis/-en",
            "        hablar: hablo → hable, hables, hable, hablemos, habléis, hablen",
            "",
            "-ER  →  -a/-as/-a/-amos/-áis/-an",
            "        comer:  como → coma, comas, coma, comamos, comáis, coman",
            "",
            "-IR  →  -a/-as/-a/-amos/-áis/-an",
            "        vivir:  vivo → viva, vivas, viva, vivamos, viváis, vivan",
            "",
            "Stem-changing (-AR/-ER): e→ie / o→ue in all except nos/vos",
            "  querer: quiera/quieras/quiera/queramos/queráis/quieran",
            "",
            "Irregular yo → applies to all persons:",
            "  tener(tengo)→tenga  hacer(hago)→haga  poner(pongo)→ponga",
            "  salir(salgo)→salga  venir(vengo)→venga  decir(digo)→diga",
            "  traer(traigo)→traiga",
            "",
            "Completely irregular:",
            "  ser→sea   estar→esté   ir→vaya   saber→sepa",
            "  dar→dé    haber→haya",
        ]
        for line in lines:
            print(f"  {engine.clr(line, engine.DIM)}")
        print()
        print("\n" * 15)

    def show_prompt(self, key, hist, streak):
        _, verb, pronoun = key.split("|")
        marker     = random.choice(MARKERS)
        tag        = engine.clr("[PSubj]", engine.DIM)
        streak_str = f"  {engine.clr(f'🔥{streak}', engine.Y)}" if streak >= 3 else ""
        print(
            f"{engine.clr('▶', engine.B)} {tag}  {engine.clr(marker + ',', engine.Y)}  "
            f"{engine.clr(pronoun, engine.BO)}  {engine.clr(f'({verb})', engine.C)}"
            f"   {engine.weakness_label(hist)}{streak_str}"
        )

    def evaluate(self, key, answer):
        _, verb, pronoun = key.split("|")
        correct_form = PRES_SUBJ_VERBS[verb][pronoun]
        note         = PRES_SUBJ_VERBS[verb]["note"]
        exact        = answer == correct_form
        lenient      = engine.strip_accents(answer.lower()) == engine.strip_accents(correct_form.lower())
        if exact:   return True, False, correct_form, note
        if lenient: return True, True,  correct_form, note
        return False, False, correct_form, note

    def show_stats(self, data, session_correct, session_total):
        pairs_with_history = [(k, data[k]) for k in self.active_pairs if data.get(k)]
        if not pairs_with_history:
            return
        ranked = sorted(
            pairs_with_history,
            key=lambda x: 1.0 - sum(x[1][-engine.WINDOW:]) / len(x[1][-engine.WINDOW:]),
            reverse=True,
        )
        print(f"\n{engine.clr('━'*52, engine.DIM)}")
        pct = round(session_correct / session_total * 100) if session_total else 0
        print(f"{engine.BO}Session:{engine.RE}  {engine.clr(str(session_correct), engine.G)}/{session_total} correct  ({pct}%)")
        print(f"\n{engine.BO}Top weak pairs (last {engine.WINDOW} attempts):{engine.RE}")
        for k, hist in ranked[:8]:
            recent     = hist[-engine.WINDOW:]
            error_rate = 1.0 - sum(recent) / len(recent)
            if error_rate == 0 and len(ranked) > 8:
                break
            _, verb, pronoun = k.split("|")
            correct_form = PRES_SUBJ_VERBS[verb][pronoun]
            print(
                f"  {engine.bar(error_rate)}  "
                f"{engine.clr('[PSubj]', engine.DIM)} {engine.clr(verb, engine.C)} {engine.clr(pronoun, engine.Y)}"
                f"  →  {engine.clr(correct_form, engine.BO)}"
                f"  {engine.clr(f'({len(hist)} seen)', engine.DIM)}"
            )
        print(f"{engine.clr('━'*52, engine.DIM)}\n")

    def _pick_mode(self):
        print(f"\n{engine.BO}{engine.clr('  Present Subjunctive Drill', engine.C)}{engine.RE}")
        print(engine.clr("  Ctrl-C or 'q' to quit.\n", engine.DIM))
        print(f"  {engine.BO}Mode:{engine.RE}")
        print(f"    {engine.clr('1', engine.Y)})  All verbs")
        print(f"    {engine.clr('2', engine.Y)})  Irregulars only")
        print()
        while True:
            try:
                raw = input("  > ").strip()
            except (EOFError, KeyboardInterrupt):
                return None
            if raw == "1": return "all"
            if raw == "2": return "irregular"
            print(engine.clr("  Enter 1 or 2.", engine.R))
