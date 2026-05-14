#!/usr/bin/env python3
"""Si clause drill — structure recognition, imperfecto subjuntivo, condicional."""

import os, random
import engine
from drills import DrillBase

_DIR  = os.path.dirname(os.path.abspath(__file__))
_BASE = os.path.dirname(_DIR)

PRONOUNS = ["yo", "tú", "él/ella", "nosotros", "vosotros", "ellos/ellas"]


def _v(yo, tu, el, nos, vos, ellos, note=""):
    return {
        "yo": yo, "tú": tu, "él/ella": el,
        "nosotros": nos, "vosotros": vos, "ellos/ellas": ellos,
        "note": note,
    }


# ── Imperfecto subjuntivo (-ra form) ─────────────────────────────────────────
# Stem = preterite 3rd-pl minus -ron, then add -ra endings
SUBJ_VERBS = {
    # Regular -AR  (stem + -ara/-aras/-ara/-áramos/-arais/-aran)
    "hablar":   _v("hablara",    "hablaras",    "hablara",    "habláramos",    "hablarais",    "hablaran",    "subj reg -ar"),
    "trabajar": _v("trabajara",  "trabajaras",  "trabajara",  "trabajáramos",  "trabajarais",  "trabajaran",  "subj reg -ar"),
    "escuchar": _v("escuchara",  "escucharas",  "escuchara",  "escucháramos",  "escucharais",  "escucharan",  "subj reg -ar"),
    "viajar":   _v("viajara",    "viajaras",    "viajara",    "viajáramos",    "viajarais",    "viajaran",    "subj reg -ar"),
    "comprar":  _v("comprara",   "compraras",   "comprara",   "compráramos",   "comprarais",   "compraran",   "subj reg -ar"),
    "llamar":   _v("llamara",    "llamaras",    "llamara",    "llamáramos",    "llamarais",    "llamaran",    "subj reg -ar"),
    "llegar":   _v("llegara",    "llegaras",    "llegara",    "llegáramos",    "llegarais",    "llegaran",    "subj reg -ar"),
    "buscar":   _v("buscara",    "buscaras",    "buscara",    "buscáramos",    "buscarais",    "buscaran",    "subj reg -ar"),
    "empezar":  _v("empezara",   "empezaras",   "empezara",   "empezáramos",   "empezarais",   "empezaran",   "subj reg -ar"),
    # Regular -ER/-IR  (stem + -iera/-ieras/-iera/-iéramos/-ierais/-ieran)
    "comer":    _v("comiera",    "comieras",    "comiera",    "comiéramos",    "comierais",    "comieran",    "subj reg -er"),
    "beber":    _v("bebiera",    "bebieras",    "bebiera",    "bebiéramos",    "bebierais",    "bebieran",    "subj reg -er"),
    "correr":   _v("corriera",   "corrieras",   "corriera",   "corriéramos",   "corrierais",   "corrieran",   "subj reg -er"),
    "leer":     _v("leyera",     "leyeras",     "leyera",     "leyéramos",     "leyerais",     "leyeran",     "subj → leyera (i→y)"),
    "vender":   _v("vendiera",   "vendieras",   "vendiera",   "vendiéramos",   "vendierais",   "vendieran",   "subj reg -er"),
    "vivir":    _v("viviera",    "vivieras",    "viviera",    "viviéramos",    "vivierais",    "vivieran",    "subj reg -ir"),
    "escribir": _v("escribiera", "escribieras", "escribiera", "escribiéramos", "escribierais", "escribieran", "subj reg -ir"),
    "abrir":    _v("abriera",    "abrieras",    "abriera",    "abriéramos",    "abrierais",    "abrieran",    "subj reg -ir"),
    "recibir":  _v("recibiera",  "recibieras",  "recibiera",  "recibiéramos",  "recibierais",  "recibieran",  "subj reg -ir"),
    "salir":    _v("saliera",    "salieras",    "saliera",    "saliéramos",    "salierais",    "salieran",    "subj reg -ir"),
    # Irregular (stem from pret. 3pl ellos form minus -ron)
    "ser":      _v("fuera",      "fueras",      "fuera",      "fuéramos",      "fuerais",      "fueran",      "irreg subj (fue-)"),
    "ir":       _v("fuera",      "fueras",      "fuera",      "fuéramos",      "fuerais",      "fueran",      "irreg subj (fue-) same as ser"),
    "tener":    _v("tuviera",    "tuvieras",    "tuviera",    "tuviéramos",    "tuvierais",    "tuvieran",    "irreg subj (tuv-)"),
    "estar":    _v("estuviera",  "estuvieras",  "estuviera",  "estuviéramos",  "estuvierais",  "estuvieran",  "irreg subj (estuv-)"),
    "hacer":    _v("hiciera",    "hicieras",    "hiciera",    "hiciéramos",    "hicierais",    "hicieran",    "irreg subj (hic-)"),
    "poder":    _v("pudiera",    "pudieras",    "pudiera",    "pudiéramos",    "pudierais",    "pudieran",    "irreg subj (pud-)"),
    "poner":    _v("pusiera",    "pusieras",    "pusiera",    "pusiéramos",    "pusierais",    "pusieran",    "irreg subj (pus-)"),
    "querer":   _v("quisiera",   "quisieras",   "quisiera",   "quisiéramos",   "quisierais",   "quisieran",   "irreg subj (quis-)"),
    "saber":    _v("supiera",    "supieras",    "supiera",    "supiéramos",    "supierais",    "supieran",    "irreg subj (sup-)"),
    "venir":    _v("viniera",    "vinieras",    "viniera",    "viniéramos",    "vinierais",    "vinieran",    "irreg subj (vin-)"),
    "decir":    _v("dijera",     "dijeras",     "dijera",     "dijéramos",     "dijerais",     "dijeran",     "irreg subj (dij-)"),
    "traer":    _v("trajera",    "trajeras",    "trajera",    "trajéramos",    "trajerais",    "trajeran",    "irreg subj (traj-)"),
    "dar":      _v("diera",      "dieras",      "diera",      "diéramos",      "dierais",      "dieran",      "irreg subj (die-)"),
    "ver":      _v("viera",      "vieras",      "viera",      "viéramos",      "vierais",      "vieran",      "irreg subj (vie-)"),
}

# ── Condicional (conditional) ─────────────────────────────────────────────────
# Regular: infinitive + -ía/-ías/-ía/-íamos/-íais/-ían
# Irregular: same contracted stems as futuro
COND_VERBS = {
    "hablar":   _v("hablaría",   "hablarías",   "hablaría",   "hablaríamos",   "hablaríais",   "hablarían",   "cond reg"),
    "trabajar": _v("trabajaría", "trabajarías", "trabajaría", "trabajaríamos", "trabajaríais", "trabajarían", "cond reg"),
    "escuchar": _v("escucharía", "escucharías", "escucharía", "escucharíamos", "escucharíais", "escucharían", "cond reg"),
    "viajar":   _v("viajaría",   "viajarías",   "viajaría",   "viajaríamos",   "viajaríais",   "viajarían",   "cond reg"),
    "comprar":  _v("compraría",  "comprarías",  "compraría",  "compraríamos",  "compraríais",  "comprarían",  "cond reg"),
    "llamar":   _v("llamaría",   "llamarías",   "llamaría",   "llamaríamos",   "llamaríais",   "llamarían",   "cond reg"),
    "llegar":   _v("llegaría",   "llegarías",   "llegaría",   "llegaríamos",   "llegaríais",   "llegarían",   "cond reg"),
    "buscar":   _v("buscaría",   "buscarías",   "buscaría",   "buscaríamos",   "buscaríais",   "buscarían",   "cond reg"),
    "comer":    _v("comería",    "comerías",    "comería",    "comeríamos",    "comeríais",    "comerían",    "cond reg"),
    "beber":    _v("bebería",    "beberías",    "bebería",    "beberíamos",    "beberíais",    "beberían",    "cond reg"),
    "correr":   _v("correría",   "correrías",   "correría",   "correríamos",   "correríais",   "correrían",   "cond reg"),
    "leer":     _v("leería",     "leerías",     "leería",     "leeríamos",     "leeríais",     "leerían",     "cond reg"),
    "vender":   _v("vendería",   "venderías",   "vendería",   "venderíamos",   "venderíais",   "venderían",   "cond reg"),
    "vivir":    _v("viviría",    "vivirías",    "viviría",    "viviríamos",    "viviríais",    "vivirían",    "cond reg"),
    "escribir": _v("escribiría", "escribirías", "escribiría", "escribiríamos", "escribiríais", "escribirían", "cond reg"),
    "abrir":    _v("abriría",    "abrirías",    "abriría",    "abriríamos",    "abriríais",    "abrirían",    "cond reg"),
    "recibir":  _v("recibiría",  "recibirías",  "recibiría",  "recibiríamos",  "recibiríais",  "recibirían",  "cond reg"),
    "ser":      _v("sería",      "serías",      "sería",      "seríamos",      "seríais",      "serían",      "cond reg"),
    "ir":       _v("iría",       "irías",       "iría",       "iríamos",       "iríais",       "irían",       "cond reg"),
    "estar":    _v("estaría",    "estarías",    "estaría",    "estaríamos",    "estaríais",    "estarían",    "cond reg"),
    "dar":      _v("daría",      "darías",      "daría",      "daríamos",      "daríais",      "darían",      "cond reg"),
    "ver":      _v("vería",      "verías",      "vería",      "veríamos",      "veríais",      "verían",      "cond reg"),
    "traer":    _v("traería",    "traerías",    "traería",    "traeríamos",    "traeríais",    "traerían",    "cond reg"),
    # Irregular stems (same as futuro)
    "tener":    _v("tendría",    "tendrías",    "tendría",    "tendríamos",    "tendríais",    "tendrían",    "irreg cond (tendr-)"),
    "poner":    _v("pondría",    "pondrías",    "pondría",    "pondríamos",    "pondríais",    "pondrían",    "irreg cond (pondr-)"),
    "venir":    _v("vendría",    "vendrías",    "vendría",    "vendríamos",    "vendríais",    "vendrían",    "irreg cond (vendr-)"),
    "salir":    _v("saldría",    "saldrías",    "saldría",    "saldríamos",    "saldríais",    "saldrían",    "irreg cond (saldr-)"),
    "poder":    _v("podría",     "podrías",     "podría",     "podríamos",     "podríais",     "podrían",     "irreg cond (podr-)"),
    "querer":   _v("querría",    "querrías",    "querría",    "querríamos",    "querríais",    "querrían",    "irreg cond (querr-)"),
    "saber":    _v("sabría",     "sabrías",     "sabría",     "sabríamos",     "sabríais",     "sabrían",     "irreg cond (sabr-)"),
    "hacer":    _v("haría",      "harías",      "haría",      "haríamos",      "haríais",      "harían",      "irreg cond (har-)"),
    "decir":    _v("diría",      "dirías",      "diría",      "diríamos",      "diríais",      "dirían",      "irreg cond (dir-)"),
}

# ── Structure recognition scenarios ──────────────────────────────────────────
SCENARIOS = [
    # Type 1: si + presente indicativo → futuro  (real/open condition)
    {"type": "1", "si": "Si estudias",          "main": "aprobarás"},
    {"type": "1", "si": "Si comes bien",        "main": "estarás sano"},
    {"type": "1", "si": "Si trabajas duro",     "main": "tendrás éxito"},
    {"type": "1", "si": "Si hace sol",          "main": "iremos a la playa"},
    {"type": "1", "si": "Si llegas tarde",      "main": "no entrarás"},
    # Type 2: si + imperfecto subjuntivo → condicional  (hypothetical)
    {"type": "2", "si": "Si estudiara más",           "main": "aprobaría"},
    {"type": "2", "si": "Si tuviera dinero",          "main": "viajaría al mundo"},
    {"type": "2", "si": "Si fuera rico",              "main": "compraría una casa"},
    {"type": "2", "si": "Si hablara español mejor",   "main": "conseguiría el trabajo"},
    {"type": "2", "si": "Si pudiera volar",           "main": "iría a todos los países"},
    # Type 3: si + pluscuamperfecto subjuntivo → condicional perfecto  (past hypothetical)
    {"type": "3", "si": "Si hubiera estudiado",          "main": "habría aprobado"},
    {"type": "3", "si": "Si hubieras llegado antes",     "main": "habrías visto el show"},
    {"type": "3", "si": "Si hubiera tenido dinero",      "main": "habría viajado"},
    {"type": "3", "si": "Si hubieran salido a tiempo",   "main": "no habrían perdido el tren"},
    {"type": "3", "si": "Si lo hubiera sabido",          "main": "te lo habría dicho"},
]

_STRUCT_KEYS = [f"si_struct|{i}" for i in range(len(SCENARIOS))]


def _is_irregular_subj(note):
    return "irreg" in note or "→" in note

def _is_irregular_cond(note):
    return "irreg" in note


# ── Drill class ───────────────────────────────────────────────────────────────
class SiDrill(DrillBase):
    name      = "Si Clauses"
    data_file = os.path.join(_BASE, ".si_data.json")

    def setup(self) -> bool:
        mode = self._pick_mode()
        if mode is None:
            return False
        self._mode = mode

        if mode == "struct":
            self.active_pairs = list(_STRUCT_KEYS)
            return True

        verb_filter = self._pick_verb_filter()
        if verb_filter is None:
            return False

        subj_pairs = [
            f"si_subj|{v}|{p}"
            for v in SUBJ_VERBS
            for p in PRONOUNS
            if verb_filter == "all" or _is_irregular_subj(SUBJ_VERBS[v]["note"])
        ]
        cond_pairs = [
            f"si_cond|{v}|{p}"
            for v in COND_VERBS
            for p in PRONOUNS
            if verb_filter == "all" or _is_irregular_cond(COND_VERBS[v]["note"])
        ]

        if mode == "subj":
            self.active_pairs = subj_pairs
        elif mode == "cond":
            self.active_pairs = cond_pairs
        else:  # both
            self.active_pairs = subj_pairs + cond_pairs

        if not self.active_pairs:
            print(engine.clr("\n  No verbs found for the selected options.\n", engine.R))
            return False
        return True

    def show_cheatsheet(self):
        if self._mode == "struct":
            print(f"\n  {engine.BO}{engine.clr('Si Clause Types', engine.C)}{engine.RE}")
            print(f"  {engine.clr('─'*48, engine.DIM)}")
            lines = [
                "Type 1  (real/open):      si + presente → futuro",
                "        e.g.  Si estudias, aprobarás.",
                "",
                "Type 2  (hypothetical):   si + imp. subj → condicional",
                "        e.g.  Si estudiara, aprobaría.",
                "",
                "Type 3  (past hyp.):      si + pluscuamp. subj → cond. perfecto",
                "        e.g.  Si hubiera estudiado, habría aprobado.",
            ]
        elif self._mode in ("subj", "both"):
            print(f"\n  {engine.BO}{engine.clr('Imperfecto Subjuntivo  (-ra form)', engine.C)}{engine.RE}")
            print(f"  {engine.clr('─'*48, engine.DIM)}")
            lines = [
                "Stem = preterite ellos form minus -ron",
                "",
                "-AR  stem + -ara/-aras/-ara/-áramos/-arais/-aran",
                "     hablar → hablara, habláramos",
                "",
                "-ER/-IR  stem + -iera/-ieras/-iera/-iéramos/-ierais/-ieran",
                "     comer → comiera, comiéramos",
                "",
                "Irreg stems (pret. 3pl): tuv- pud- pus- quis- sup- vin-",
                "                         hic- dij- traj- fue- (ser/ir)",
            ]
            if self._mode == "both":
                lines += [
                    "",
                    "Condicional  (cond reg): infinitive + -ía/-ías/-ía/-íamos/-íais/-ían",
                    "Irreg stems (same as futuro): tendr- pondr- vendr- saldr-",
                    "                              podr- querr- sabr- har- dir-",
                ]
        else:  # cond only
            print(f"\n  {engine.BO}{engine.clr('Condicional', engine.C)}{engine.RE}")
            print(f"  {engine.clr('─'*48, engine.DIM)}")
            lines = [
                "Regular: infinitive + -ía/-ías/-ía/-íamos/-íais/-ían",
                "         hablar → hablaría, hablaríamos",
                "",
                "Irregular stems (same as futuro):",
                "  tener→tendr-  poner→pondr-  venir→vendr-  salir→saldr-",
                "  poder→podr-   querer→querr- saber→sabr-",
                "  hacer→har-    decir→dir-",
            ]

        for line in lines:
            print(f"  {engine.clr(line, engine.DIM)}")
        print()
        print("\n" * 15)

    def show_prompt(self, key, hist, streak):
        parts = key.split("|")
        streak_str = f"  {engine.clr(f'🔥{streak}', engine.Y)}" if streak >= 3 else ""

        if parts[0] == "si_struct":
            idx = int(parts[1])
            s = SCENARIOS[idx]
            sentence = f"{engine.clr(s['si'], engine.C)}, {engine.clr(s['main'], engine.C)}."
            tag = engine.clr("[Si-?]", engine.DIM)
            print(
                f"{engine.clr('▶', engine.B)} {tag}  {sentence}"
                f"   {engine.weakness_label(hist)}{streak_str}"
            )
            print(f"  Type? (1 / 2 / 3)")
        elif parts[0] == "si_subj":
            _, verb, pronoun = parts
            tag = engine.clr("[Si-subj]", engine.DIM)
            print(
                f"{engine.clr('▶', engine.B)} {tag}  {engine.clr('si,', engine.Y)}  "
                f"{engine.clr(pronoun, engine.BO)}  {engine.clr(f'({verb})', engine.C)}"
                f"   {engine.weakness_label(hist)}{streak_str}"
            )
        else:  # si_cond
            _, verb, pronoun = parts
            tag = engine.clr("[Si-cond]", engine.DIM)
            print(
                f"{engine.clr('▶', engine.B)} {tag}  {engine.clr('si ...,', engine.Y)}  "
                f"{engine.clr(pronoun, engine.BO)}  {engine.clr(f'({verb})', engine.C)}"
                f"   {engine.weakness_label(hist)}{streak_str}"
            )

    def evaluate(self, key, answer):
        parts = key.split("|")
        if parts[0] == "si_struct":
            idx = int(parts[1])
            correct = SCENARIOS[idx]["type"]
            note = "Type 1: presente→futuro | Type 2: imp.subj→cond | Type 3: pluscuamp.subj→cond.perf"
            return answer.strip() == correct, False, correct, note
        elif parts[0] == "si_subj":
            _, verb, pronoun = parts
            correct_form = SUBJ_VERBS[verb][pronoun]
            note = SUBJ_VERBS[verb]["note"]
        else:  # si_cond
            _, verb, pronoun = parts
            correct_form = COND_VERBS[verb][pronoun]
            note = COND_VERBS[verb]["note"]

        exact   = answer == correct_form
        lenient = engine.strip_accents(answer.lower()) == engine.strip_accents(correct_form.lower())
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
            parts = k.split("|")
            if parts[0] == "si_struct":
                idx = int(parts[1])
                s = SCENARIOS[idx]
                label = f"{engine.clr('[Si-?]', engine.DIM)} {engine.clr(s['si'], engine.C)}"
                answer = engine.clr(f"→ Type {s['type']}", engine.BO)
                print(f"  {engine.bar(error_rate)}  {label}  {answer}  {engine.clr(f'({len(hist)} seen)', engine.DIM)}")
            else:
                kind = "subj" if parts[0] == "si_subj" else "cond"
                _, verb, pronoun = parts
                table = SUBJ_VERBS if kind == "subj" else COND_VERBS
                correct_form = table[verb][pronoun]
                tag = engine.clr(f"[Si-{kind}]", engine.DIM)
                print(
                    f"  {engine.bar(error_rate)}  "
                    f"{tag} {engine.clr(verb, engine.C)} {engine.clr(pronoun, engine.Y)}  →  {engine.clr(correct_form, engine.BO)}"
                    f"  {engine.clr(f'({len(hist)} seen)', engine.DIM)}"
                )
        print(f"{engine.clr('━'*52, engine.DIM)}\n")

    # ── Private menus ─────────────────────────────────────────────────────────
    def _pick_mode(self):
        print(f"\n{engine.BO}{engine.clr('  Si Clause Drill', engine.C)}{engine.RE}")
        print(engine.clr("  Ctrl-C or 'q' to quit.\n", engine.DIM))
        print(f"  {engine.BO}Choose mode:{engine.RE}")
        print(f"    {engine.clr('1', engine.Y)})  Structure recognition  (identify Type 1 / 2 / 3)")
        print(f"    {engine.clr('2', engine.Y)})  Imperfecto subjuntivo  (si clause form)")
        print(f"    {engine.clr('3', engine.Y)})  Condicional            (main clause form)")
        print(f"    {engine.clr('4', engine.Y)})  Both conjugation       (modes 2 + 3)")
        print()
        MAP = {"1": "struct", "2": "subj", "3": "cond", "4": "both"}
        while True:
            try:
                raw = input("  > ").strip()
            except (EOFError, KeyboardInterrupt):
                return None
            if raw in MAP:
                return MAP[raw]
            print(engine.clr("  Enter 1, 2, 3, or 4.", engine.R))

    def _pick_verb_filter(self):
        print(f"  {engine.BO}Verbs:{engine.RE}")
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
