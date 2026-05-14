#!/usr/bin/env python3
"""Grammar-choice drills: ser/estar and por/para."""

import os
import engine
from drills import ScenarioDrill

_DIR  = os.path.dirname(os.path.abspath(__file__))
_BASE = os.path.dirname(_DIR)


# ── Ser vs. Estar ─────────────────────────────────────────────────────────────
class SerEstarDrill(ScenarioDrill):
    name       = "Ser vs. Estar"
    data_file  = os.path.join(_BASE, ".ser_estar_data.json")
    TAG        = "[Ser/Estar]"
    KEY_PREFIX = "ser_estar"
    SCENARIOS  = [
        # SER — identity, profession, origin, material, time/date, possession, events
        {"sentence": "Mi hermana ___ médica.",                       "answer": "es",      "rule": "ser: profession"},
        {"sentence": "Ellos ___ de España.",                         "answer": "son",     "rule": "ser: origin"},
        {"sentence": "La mesa ___ de madera.",                       "answer": "es",      "rule": "ser: material"},
        {"sentence": "Hoy ___ lunes.",                               "answer": "es",      "rule": "ser: day/date"},
        {"sentence": "La fiesta ___ en mi casa.",                    "answer": "es",      "rule": "ser: event location (not estar!)"},
        {"sentence": "Yo ___ estudiante.",                           "answer": "soy",     "rule": "ser: identity/profession"},
        {"sentence": "Nosotros ___ españoles.",                      "answer": "somos",   "rule": "ser: nationality"},
        {"sentence": "El libro ___ de Ana.",                         "answer": "es",      "rule": "ser: possession"},
        {"sentence": "La reunión ___ a las tres.",                   "answer": "es",      "rule": "ser: scheduled event (time)"},
        {"sentence": "Vosotros ___ muy inteligentes.",               "answer": "sois",    "rule": "ser: inherent characteristic"},
        {"sentence": "El examen ___ muy difícil.",                   "answer": "es",      "rule": "ser: inherent quality"},
        {"sentence": "Son las nueve. ¿Qué hora ___?",                "answer": "es",      "rule": "ser: telling time (¿qué hora es?)"},
        {"sentence": "La película ___ en el cine Colón.",            "answer": "es",      "rule": "ser: event location"},
        {"sentence": "Este coche ___ mío.",                          "answer": "es",      "rule": "ser: possession"},
        {"sentence": "El concierto ___ mañana.",                     "answer": "es",      "rule": "ser: event (time)"},
        # ESTAR — location, temporary state, emotion, progressive, result of action
        {"sentence": "El baño ___ al final del pasillo.",            "answer": "está",    "rule": "estar: physical location"},
        {"sentence": "Yo ___ cansado.",                              "answer": "estoy",   "rule": "estar: temporary state"},
        {"sentence": "Ellas ___ muy contentas.",                     "answer": "están",   "rule": "estar: emotion"},
        {"sentence": "El café ___ frío.",                            "answer": "está",    "rule": "estar: current condition"},
        {"sentence": "Madrid ___ en España.",                        "answer": "está",    "rule": "estar: geographic location"},
        {"sentence": "Nosotros ___ en clase ahora.",                 "answer": "estamos", "rule": "estar: location"},
        {"sentence": "La puerta ___ abierta.",                       "answer": "está",    "rule": "estar: result of action (past part. as adj)"},
        {"sentence": "Él ___ hablando con su jefe.",                 "answer": "está",    "rule": "estar: progressive"},
        {"sentence": "Vosotros ___ muy ocupados hoy.",               "answer": "estáis",  "rule": "estar: temporary state"},
        {"sentence": "Mi madre ___ enferma.",                        "answer": "está",    "rule": "estar: temporary state (illness)"},
        {"sentence": "La ventana ___ rota.",                         "answer": "está",    "rule": "estar: result of action"},
        # Tricky — adjectives that change meaning
        {"sentence": "La sopa ___ buena. (it tastes good right now)", "answer": "está",   "rule": "estar: sensory evaluation / current state"},
        {"sentence": "Es una persona muy buena. ___ buena.",          "answer": "Es",     "rule": "ser: inherent moral quality"},
        {"sentence": "Ese actor ___ muy guapo hoy.",                  "answer": "está",   "rule": "estar: current appearance"},
        {"sentence": "Mi abuela ___ muy aburrida. (she's a boring person)", "answer": "es", "rule": "ser: permanent personality trait"},
        {"sentence": "Los niños ___ aburridos. (right now)",          "answer": "están",  "rule": "estar: current emotional state"},
        {"sentence": "El presidente ___ muerto.",                     "answer": "está",   "rule": "estar: result of change of state"},
        {"sentence": "Ella ___ muy lista. (clever — her trait)",      "answer": "es",     "rule": "ser: inherent characteristic"},
        {"sentence": "¿___ listo? (ready?)",                          "answer": "Estás",  "rule": "estar: temporary state (ready)"},
    ]

    def show_cheatsheet(self):
        print(f"\n  {engine.BO}{engine.clr('Ser vs. Estar', engine.C)}{engine.RE}")
        print(f"  {engine.clr('─'*52, engine.DIM)}")
        lines = [
            "SER  — permanent / defining",
            "  Identity, profession, nationality, origin",
            "  Material, possession, time/date",
            "  Events (location + time): La fiesta es en...",
            "  Inherent qualities: Es difícil / Es buena persona",
            "",
            "ESTAR  — temporary / changeable",
            "  Physical location (people, places, things)",
            "  Temporary states & emotions: estoy cansado/feliz",
            "  Progressive: está hablando",
            "  Result of action: está abierto/roto/muerto",
            "  Sensory eval: está bueno (tastes good), está listo (ready)",
            "",
            "Tricky adjectives (change meaning):",
            "  ser aburrido = boring person  |  estar aburrido = bored",
            "  ser listo = clever            |  estar listo = ready",
            "  ser malo = evil/bad person    |  estar malo = sick",
            "  ser rico = wealthy            |  estar rico = tastes rich/delicious",
        ]
        for line in lines:
            print(f"  {engine.clr(line, engine.DIM)}")
        print()
        print("\n" * 15)


# ── Por vs. Para ──────────────────────────────────────────────────────────────
class PorParaDrill(ScenarioDrill):
    name       = "Por vs. Para"
    data_file  = os.path.join(_BASE, ".por_para_data.json")
    TAG        = "[Por/Para]"
    KEY_PREFIX = "por_para"
    SCENARIOS  = [
        # PARA — purpose/goal, recipient, destination, deadline, employer, opinion, comparison
        {"sentence": "Este regalo es ___ ti.",                               "answer": "para", "rule": "para: recipient"},
        {"sentence": "Estudio español ___ hablar con mi familia.",           "answer": "para", "rule": "para: purpose/goal"},
        {"sentence": "Salgo ___ Madrid mañana.",                            "answer": "para", "rule": "para: destination"},
        {"sentence": "Necesito el informe ___ el lunes.",                   "answer": "para", "rule": "para: deadline"},
        {"sentence": "Trabaja ___ una empresa multinacional.",               "answer": "para", "rule": "para: employer"},
        {"sentence": "Compré flores ___ mi madre.",                         "answer": "para", "rule": "para: recipient"},
        {"sentence": "Este medicamento es ___ la tos.",                     "answer": "para", "rule": "para: purpose (treating)"},
        {"sentence": "La tarea es ___ mañana.",                             "answer": "para", "rule": "para: deadline"},
        {"sentence": "Siendo principiante, hablas muy bien ___ ti.",        "answer": "para", "rule": "para: considering/given that"},
        {"sentence": "Tengo mucho trabajo ___ hacer.",                      "answer": "para", "rule": "para: purpose (things to do)"},
        # POR — cause/motive, duration, exchange, agent (passive), movement through, means, approximate time
        {"sentence": "Gracias ___ tu ayuda.",                               "answer": "por", "rule": "por: cause/motive (gratitude for)"},
        {"sentence": "Estudié ___ tres horas.",                             "answer": "por", "rule": "por: duration"},
        {"sentence": "Te doy mi libro ___ el tuyo.",                        "answer": "por", "rule": "por: exchange"},
        {"sentence": "El libro fue escrito ___ Cervantes.",                 "answer": "por", "rule": "por: agent (passive voice)"},
        {"sentence": "Caminamos ___ el parque.",                            "answer": "por", "rule": "por: movement through/along"},
        {"sentence": "Llámame ___ la mañana.",                             "answer": "por", "rule": "por: approximate time of day"},
        {"sentence": "Lo hice ___ ti. (because of you / for your sake)",   "answer": "por", "rule": "por: motive / on behalf of"},
        {"sentence": "Pagué veinte euros ___ la camisa.",                   "answer": "por", "rule": "por: exchange/price"},
        {"sentence": "Vinieron ___ avión.",                                 "answer": "por", "rule": "por: means of transport"},
        {"sentence": "No puedo dormir ___ el ruido.",                       "answer": "por", "rule": "por: cause/reason"},
        {"sentence": "Llevo aquí ___ dos años.",                            "answer": "por", "rule": "por: duration (llevar + time)"},
        {"sentence": "Lo tomé ___ un taxi. (I mistook it for)",             "answer": "por", "rule": "por: mistaken identity"},
        {"sentence": "Habló ___ mí en la reunión. (on my behalf)",         "answer": "por", "rule": "por: on behalf of"},
        {"sentence": "El mensaje fue enviado ___ correo electrónico.",      "answer": "por", "rule": "por: means of communication"},
        # Tricky pairs
        {"sentence": "Salió ___ la puerta. (through)",                     "answer": "por", "rule": "por: movement through a space"},
        {"sentence": "Se fue ___ la puerta principal. (towards/to)",       "answer": "para", "rule": "para: direction/destination"},
        {"sentence": "Estudio ___ el examen. (in order to pass)",          "answer": "para", "rule": "para: goal/purpose"},
        {"sentence": "Estudia mucho ___ sacar buenas notas.",              "answer": "para", "rule": "para: purpose"},
        {"sentence": "Viajan ___ ver el mundo.",                            "answer": "para", "rule": "para: purpose (infinitive)"},
        {"sentence": "Le dieron un premio ___ su trabajo.",                "answer": "por",  "rule": "por: reason/cause (rewarded because of)"},
        {"sentence": "Cambié mi turno ___ el de María.",                   "answer": "por",  "rule": "por: exchange/substitution"},
        {"sentence": "Hay un examen ___ esta tarde.",                      "answer": "para", "rule": "para: deadline/time"},
        {"sentence": "Tiene talento ___ la música.",                       "answer": "para", "rule": "para: aptitude for"},
        {"sentence": "Me interesa ___ ser útil.",                          "answer": "por",  "rule": "por: motive (motivated by)"},
    ]

    def show_cheatsheet(self):
        print(f"\n  {engine.BO}{engine.clr('Por vs. Para', engine.C)}{engine.RE}")
        print(f"  {engine.clr('─'*52, engine.DIM)}")
        lines = [
            "PARA — forward-looking / goal-oriented",
            "  Purpose / goal:        Estudio para aprender.",
            "  Recipient:             Es para ti.",
            "  Destination:           Salgo para Madrid.",
            "  Deadline:              Es para el lunes.",
            "  Employer:              Trabaja para Google.",
            "  Opinion:               Para mí, es difícil.",
            "  Comparison / given:    Habla bien para principiante.",
            "",
            "POR — looking back / means / exchange",
            "  Cause / reason:        Gracias por tu ayuda.",
            "  Duration:              Estudié por dos horas.",
            "  Exchange / price:      Pagué 20€ por la camisa.",
            "  Agent (passive):       Escrito por Cervantes.",
            "  Movement through:      Caminamos por el parque.",
            "  Means:                 Hablaron por teléfono.",
            "  Approximate time:      Llámame por la mañana.",
            "  On behalf of:          Habló por mí.",
            "",
            "Memory trick:  PARA = destination/goal  |  POR = the journey/reason",
        ]
        for line in lines:
            print(f"  {engine.clr(line, engine.DIM)}")
        print()
        print("\n" * 15)
