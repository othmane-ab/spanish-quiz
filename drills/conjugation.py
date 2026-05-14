#!/usr/bin/env python3
"""Conjugation drill — verb tables and ConjugationDrill class."""

import os, random
import engine
from drills import DrillBase

_DIR  = os.path.dirname(os.path.abspath(__file__))
_BASE = os.path.dirname(_DIR)   # spanish-quiz/

# ── Shared data ───────────────────────────────────────────────────────────────
PRONOUNS = ["yo", "tú", "él/ella", "nosotros", "vosotros", "ellos/ellas"]

HABER = {
    "yo": "he", "tú": "has", "él/ella": "ha",
    "nosotros": "hemos", "vosotros": "habéis", "ellos/ellas": "han",
}

def perfecto(participle, note=""):
    return {p: f"{HABER[p]} {participle}" for p in PRONOUNS} | {"note": note or f"perfecto reg: {participle}"}

def is_irregular(note):
    return "irreg" in note or "→" in note

# ── Verb tables ───────────────────────────────────────────────────────────────
TENSES = {
    "preterite": {
        "label": "Pretérito Indefinido",
        "tag": "Indef",
        "markers": ["ayer", "el lunes", "la semana pasada", "el año pasado", "hace dos días", "una vez", "entonces", "de repente"],
        "cheatsheet": [
            "-AR          -ER / -IR",
            "yo    -é     yo    -í",
            "tú    -aste  tú    -iste",
            "él    -ó     él    -ió",
            "nos   -amos  nos   -imos",
            "vos   -asteis vos  -isteis",
            "ellos -aron  ellos -ieron",
            "",
            "Irregulars:  ser/ir→fui  tener→tuv-  estar→estuv-",
            "             hacer→hic-  poner→pus-  querer→quis-",
            "             saber→sup-  venir→vin-  decir→dij-",
            "             traer→traj- dar→di/diste  ver→vi/viste",
        ],
        "verbs": {
            "hablar":   dict(note="reg -ar",  yo="hablé",    tú="hablaste",   **{"él/ella":"habló",    "nosotros":"hablamos",   "vosotros":"hablasteis",   "ellos/ellas":"hablaron"}),
            "trabajar": dict(note="reg -ar",  yo="trabajé",  tú="trabajaste", **{"él/ella":"trabajó",  "nosotros":"trabajamos", "vosotros":"trabajasteis", "ellos/ellas":"trabajaron"}),
            "escuchar": dict(note="reg -ar",  yo="escuché",  tú="escuchaste", **{"él/ella":"escuchó",  "nosotros":"escuchamos", "vosotros":"escuchasteis", "ellos/ellas":"escucharon"}),
            "viajar":   dict(note="reg -ar",  yo="viajé",    tú="viajaste",   **{"él/ella":"viajó",    "nosotros":"viajamos",   "vosotros":"viajasteis",   "ellos/ellas":"viajaron"}),
            "comprar":  dict(note="reg -ar",  yo="compré",   tú="compraste",  **{"él/ella":"compró",   "nosotros":"compramos",  "vosotros":"comprasteis",  "ellos/ellas":"compraron"}),
            "llamar":   dict(note="reg -ar",  yo="llamé",    tú="llamaste",   **{"él/ella":"llamó",    "nosotros":"llamamos",   "vosotros":"llamasteis",   "ellos/ellas":"llamaron"}),
            "llegar":   dict(note="reg -ar (g→gu yo)", yo="llegué", tú="llegaste", **{"él/ella":"llegó", "nosotros":"llegamos", "vosotros":"llegasteis", "ellos/ellas":"llegaron"}),
            "buscar":   dict(note="reg -ar (c→qu yo)", yo="busqué", tú="buscaste", **{"él/ella":"buscó", "nosotros":"buscamos", "vosotros":"buscasteis", "ellos/ellas":"buscaron"}),
            "empezar":  dict(note="reg -ar (z→c yo)", yo="empecé", tú="empezaste", **{"él/ella":"empezó", "nosotros":"empezamos", "vosotros":"empezasteis", "ellos/ellas":"empezaron"}),
            "comer":    dict(note="reg -er",  yo="comí",     tú="comiste",    **{"él/ella":"comió",    "nosotros":"comimos",    "vosotros":"comisteis",    "ellos/ellas":"comieron"}),
            "beber":    dict(note="reg -er",  yo="bebí",     tú="bebiste",    **{"él/ella":"bebió",    "nosotros":"bebimos",    "vosotros":"bebisteis",    "ellos/ellas":"bebieron"}),
            "correr":   dict(note="reg -er",  yo="corrí",    tú="corriste",   **{"él/ella":"corrió",   "nosotros":"corrimos",   "vosotros":"corristeis",   "ellos/ellas":"corrieron"}),
            "leer":     dict(note="reg -er (i→y 3rd)", yo="leí", tú="leíste", **{"él/ella":"leyó", "nosotros":"leímos", "vosotros":"leísteis", "ellos/ellas":"leyeron"}),
            "vender":   dict(note="reg -er",  yo="vendí",    tú="vendiste",   **{"él/ella":"vendió",   "nosotros":"vendimos",   "vosotros":"vendisteis",   "ellos/ellas":"vendieron"}),
            "vivir":    dict(note="reg -ir",  yo="viví",     tú="viviste",    **{"él/ella":"vivió",    "nosotros":"vivimos",    "vosotros":"vivisteis",    "ellos/ellas":"vivieron"}),
            "escribir": dict(note="reg -ir",  yo="escribí",  tú="escribiste", **{"él/ella":"escribió", "nosotros":"escribimos", "vosotros":"escribisteis", "ellos/ellas":"escribieron"}),
            "abrir":    dict(note="reg -ir",  yo="abrí",     tú="abriste",    **{"él/ella":"abrió",    "nosotros":"abrimos",    "vosotros":"abristeis",    "ellos/ellas":"abrieron"}),
            "recibir":  dict(note="reg -ir",  yo="recibí",   tú="recibiste",  **{"él/ella":"recibió",  "nosotros":"recibimos",  "vosotros":"recibisteis",  "ellos/ellas":"recibieron"}),
            "salir":    dict(note="reg -ir",  yo="salí",     tú="saliste",    **{"él/ella":"salió",    "nosotros":"salimos",    "vosotros":"salisteis",    "ellos/ellas":"salieron"}),
            "ser/ir":   dict(note="irreg (ser & ir share forms!)", yo="fui", tú="fuiste", **{"él/ella":"fue", "nosotros":"fuimos", "vosotros":"fuisteis", "ellos/ellas":"fueron"}),
            "tener":    dict(note="irreg (-uv-)", yo="tuve",  tú="tuviste",   **{"él/ella":"tuvo",     "nosotros":"tuvimos",    "vosotros":"tuvisteis",    "ellos/ellas":"tuvieron"}),
            "estar":    dict(note="irreg (-uv-)", yo="estuve",tú="estuviste", **{"él/ella":"estuvo",   "nosotros":"estuvimos",  "vosotros":"estuvisteis",  "ellos/ellas":"estuvieron"}),
            "hacer":    dict(note="irreg (hice/hizo)", yo="hice", tú="hiciste", **{"él/ella":"hizo", "nosotros":"hicimos", "vosotros":"hicisteis", "ellos/ellas":"hicieron"}),
            "poder":    dict(note="irreg (-ud-)", yo="pude",  tú="pudiste",   **{"él/ella":"pudo",     "nosotros":"pudimos",    "vosotros":"pudisteis",    "ellos/ellas":"pudieron"}),
            "poner":    dict(note="irreg (-us-)", yo="puse",  tú="pusiste",   **{"él/ella":"puso",     "nosotros":"pusimos",    "vosotros":"pusisteis",    "ellos/ellas":"pusieron"}),
            "querer":   dict(note="irreg (-is-)", yo="quise", tú="quisiste",  **{"él/ella":"quiso",    "nosotros":"quisimos",   "vosotros":"quisisteis",   "ellos/ellas":"quisieron"}),
            "saber":    dict(note="irreg (-up-)", yo="supe",  tú="supiste",   **{"él/ella":"supo",     "nosotros":"supimos",    "vosotros":"supisteis",    "ellos/ellas":"supieron"}),
            "venir":    dict(note="irreg (-in-)", yo="vine",  tú="viniste",   **{"él/ella":"vino",     "nosotros":"vinimos",    "vosotros":"vinisteis",    "ellos/ellas":"vinieron"}),
            "decir":    dict(note="irreg (dij-)", yo="dije",  tú="dijiste",   **{"él/ella":"dijo",     "nosotros":"dijimos",    "vosotros":"dijisteis",    "ellos/ellas":"dijeron"}),
            "traer":    dict(note="irreg (traj-)",yo="traje", tú="trajiste",  **{"él/ella":"trajo",    "nosotros":"trajimos",   "vosotros":"trajisteis",   "ellos/ellas":"trajeron"}),
            "dar":      dict(note="irreg (takes -er/-ir endings)", yo="di", tú="diste", **{"él/ella":"dio", "nosotros":"dimos", "vosotros":"disteis", "ellos/ellas":"dieron"}),
            "ver":      dict(note="irreg (no accents)", yo="vi", tú="viste",  **{"él/ella":"vio",      "nosotros":"vimos",      "vosotros":"visteis",      "ellos/ellas":"vieron"}),
        },
    },
    "perfecto": {
        "label": "Pretérito Perfecto",
        "tag": "Perf",
        "markers": ["ya", "hoy", "esta mañana", "esta semana", "alguna vez", "nunca", "todavía no", "últimamente"],
        "cheatsheet": [
            "haber (present) + participio",
            "",
            "yo    he       -AR → -ado   (hablado, trabajado)",
            "tú    has      -ER → -ido   (comido, bebido)",
            "él    ha       -IR → -ido   (vivido, salido)",
            "nos   hemos",
            "vos   habéis   Irregular participles:",
            "ellos han      hacer→hecho   poner→puesto",
            "               decir→dicho   ver→visto",
            "               escribir→escrito  abrir→abierto",
            "               traer→traído  leer→leído",
        ],
        "verbs": {
            "hablar":   perfecto("hablado"),
            "trabajar": perfecto("trabajado"),
            "escuchar": perfecto("escuchado"),
            "viajar":   perfecto("viajado"),
            "comprar":  perfecto("comprado"),
            "llamar":   perfecto("llamado"),
            "llegar":   perfecto("llegado"),
            "comer":    perfecto("comido"),
            "beber":    perfecto("bebido"),
            "correr":   perfecto("corrido"),
            "leer":     perfecto("leído", "perfecto → leído (accent on i)"),
            "vender":   perfecto("vendido"),
            "vivir":    perfecto("vivido"),
            "abrir":    perfecto("abierto", "irreg participle → abierto"),
            "recibir":  perfecto("recibido"),
            "salir":    perfecto("salido"),
            "escribir": perfecto("escrito", "irreg participle → escrito"),
            "ser":      perfecto("sido"),
            "ir":       perfecto("ido"),
            "tener":    perfecto("tenido"),
            "estar":    perfecto("estado"),
            "hacer":    perfecto("hecho", "irreg participle → hecho"),
            "poder":    perfecto("podido"),
            "poner":    perfecto("puesto", "irreg participle → puesto"),
            "querer":   perfecto("querido"),
            "saber":    perfecto("sabido"),
            "venir":    perfecto("venido"),
            "decir":    perfecto("dicho", "irreg participle → dicho"),
            "traer":    perfecto("traído", "perfecto → traído (accent on i)"),
            "dar":      perfecto("dado"),
            "ver":      perfecto("visto", "irreg participle → visto"),
        },
    },
    "futuro": {
        "label": "Futuro Simple",
        "tag": "Fut",
        "markers": ["mañana", "el próximo año", "la semana que viene", "pronto", "algún día", "dentro de un mes", "esta noche"],
        "cheatsheet": [
            "Regular: infinitive + endings",
            "",
            "yo    -é",
            "tú    -ás",
            "él    -á",
            "nos   -emos",
            "vos   -éis",
            "ellos -án",
            "",
            "Irregular stems (drop/change vowel):",
            "tener→tendr-  poner→pondr-  venir→vendr-  salir→saldr-",
            "poder→podr-   querer→querr- saber→sabr-",
            "hacer→har-    decir→dir-    haber→habr-",
        ],
        "verbs": {
            "hablar":   dict(note="reg futuro", yo="hablaré",   tú="hablarás",   **{"él/ella":"hablará",   "nosotros":"hablaremos",   "vosotros":"hablaréis",   "ellos/ellas":"hablarán"}),
            "trabajar": dict(note="reg futuro", yo="trabajaré", tú="trabajarás", **{"él/ella":"trabajará", "nosotros":"trabajaremos", "vosotros":"trabajaréis", "ellos/ellas":"trabajarán"}),
            "escuchar": dict(note="reg futuro", yo="escucharé", tú="escucharás", **{"él/ella":"escuchará", "nosotros":"escucharemos", "vosotros":"escucharéis", "ellos/ellas":"escucharán"}),
            "viajar":   dict(note="reg futuro", yo="viajaré",   tú="viajarás",   **{"él/ella":"viajará",   "nosotros":"viajaremos",   "vosotros":"viajaréis",   "ellos/ellas":"viajarán"}),
            "comprar":  dict(note="reg futuro", yo="compraré",  tú="comprarás",  **{"él/ella":"comprará",  "nosotros":"compraremos",  "vosotros":"compraréis",  "ellos/ellas":"comprarán"}),
            "llamar":   dict(note="reg futuro", yo="llamaré",   tú="llamarás",   **{"él/ella":"llamará",   "nosotros":"llamaremos",   "vosotros":"llamaréis",   "ellos/ellas":"llamarán"}),
            "llegar":   dict(note="reg futuro", yo="llegaré",   tú="llegarás",   **{"él/ella":"llegará",   "nosotros":"llegaremos",   "vosotros":"llegaréis",   "ellos/ellas":"llegarán"}),
            "buscar":   dict(note="reg futuro", yo="buscaré",   tú="buscarás",   **{"él/ella":"buscará",   "nosotros":"buscaremos",   "vosotros":"buscaréis",   "ellos/ellas":"buscarán"}),
            "comer":    dict(note="reg futuro", yo="comeré",    tú="comerás",    **{"él/ella":"comerá",    "nosotros":"comeremos",    "vosotros":"comeréis",    "ellos/ellas":"comerán"}),
            "beber":    dict(note="reg futuro", yo="beberé",    tú="beberás",    **{"él/ella":"beberá",    "nosotros":"beberemos",    "vosotros":"beberéis",    "ellos/ellas":"beberán"}),
            "correr":   dict(note="reg futuro", yo="correré",   tú="correrás",   **{"él/ella":"correrá",   "nosotros":"correremos",   "vosotros":"correréis",   "ellos/ellas":"correrán"}),
            "leer":     dict(note="reg futuro", yo="leeré",     tú="leerás",     **{"él/ella":"leerá",     "nosotros":"leeremos",     "vosotros":"leeréis",     "ellos/ellas":"leerán"}),
            "vender":   dict(note="reg futuro", yo="venderé",   tú="venderás",   **{"él/ella":"venderá",   "nosotros":"venderemos",   "vosotros":"venderéis",   "ellos/ellas":"venderán"}),
            "vivir":    dict(note="reg futuro", yo="viviré",    tú="vivirás",    **{"él/ella":"vivirá",    "nosotros":"viviremos",    "vosotros":"viviréis",    "ellos/ellas":"vivirán"}),
            "escribir": dict(note="reg futuro", yo="escribiré", tú="escribirás", **{"él/ella":"escribirá", "nosotros":"escribiremos", "vosotros":"escribiréis", "ellos/ellas":"escribirán"}),
            "abrir":    dict(note="reg futuro", yo="abriré",    tú="abrirás",    **{"él/ella":"abrirá",    "nosotros":"abriremos",    "vosotros":"abriréis",    "ellos/ellas":"abrirán"}),
            "recibir":  dict(note="reg futuro", yo="recibiré",  tú="recibirás",  **{"él/ella":"recibirá",  "nosotros":"recibiremos",  "vosotros":"recibiréis",  "ellos/ellas":"recibirán"}),
            "tener":    dict(note="irreg futuro (tendr-)", yo="tendré",  tú="tendrás",  **{"él/ella":"tendrá",  "nosotros":"tendremos",  "vosotros":"tendréis",  "ellos/ellas":"tendrán"}),
            "poner":    dict(note="irreg futuro (pondr-)", yo="pondré",  tú="pondrás",  **{"él/ella":"pondrá",  "nosotros":"pondremos",  "vosotros":"pondréis",  "ellos/ellas":"pondrán"}),
            "venir":    dict(note="irreg futuro (vendr-)", yo="vendré",  tú="vendrás",  **{"él/ella":"vendrá",  "nosotros":"vendremos",  "vosotros":"vendréis",  "ellos/ellas":"vendrán"}),
            "salir":    dict(note="irreg futuro (saldr-)", yo="saldré",  tú="saldrás",  **{"él/ella":"saldrá",  "nosotros":"saldremos",  "vosotros":"saldréis",  "ellos/ellas":"saldrán"}),
            "poder":    dict(note="irreg futuro (podr-)",  yo="podré",   tú="podrás",   **{"él/ella":"podrá",   "nosotros":"podremos",   "vosotros":"podréis",   "ellos/ellas":"podrán"}),
            "querer":   dict(note="irreg futuro (querr-)", yo="querré",  tú="querrás",  **{"él/ella":"querrá",  "nosotros":"querremos",  "vosotros":"querréis",  "ellos/ellas":"querrán"}),
            "saber":    dict(note="irreg futuro (sabr-)",  yo="sabré",   tú="sabrás",   **{"él/ella":"sabrá",   "nosotros":"sabremos",   "vosotros":"sabréis",   "ellos/ellas":"sabrán"}),
            "hacer":    dict(note="irreg futuro (har-)",   yo="haré",    tú="harás",    **{"él/ella":"hará",    "nosotros":"haremos",    "vosotros":"haréis",    "ellos/ellas":"harán"}),
            "decir":    dict(note="irreg futuro (dir-)",   yo="diré",    tú="dirás",    **{"él/ella":"dirá",    "nosotros":"diremos",    "vosotros":"diréis",    "ellos/ellas":"dirán"}),
            "haber":    dict(note="irreg futuro (habr-)",  yo="habré",   tú="habrás",   **{"él/ella":"habrá",   "nosotros":"habremos",   "vosotros":"habréis",   "ellos/ellas":"habrán"}),
            "ser":      dict(note="reg futuro (ser)",      yo="seré",    tú="serás",    **{"él/ella":"será",    "nosotros":"seremos",    "vosotros":"seréis",    "ellos/ellas":"serán"}),
            "ir":       dict(note="reg futuro (ir)",       yo="iré",     tú="irás",     **{"él/ella":"irá",     "nosotros":"iremos",     "vosotros":"iréis",     "ellos/ellas":"irán"}),
        },
    },
    "presente": {
        "label": "Presente",
        "tag": "Pres",
        "markers": ["cada día", "siempre", "normalmente", "a veces", "todos los días", "generalmente", "ahora", "hoy en día"],
        "cheatsheet": [
            "-AR          -ER          -IR",
            "yo    -o     yo    -o     yo    -o",
            "tú    -as    tú    -es    tú    -es",
            "él    -a     él    -e     él    -e",
            "nos   -amos  nos   -emos  nos   -imos",
            "vos   -áis   vos   -éis   vos   -ís",
            "ellos -an    ellos -en    ellos -en",
            "",
            "Stem changes:  e→ie (querer, tener, venir, empezar)",
            "               o→ue (poder)",
            "Yo irregulars: tengo vengo hago pongo salgo digo traigo",
            "               soy estoy voy sé veo doy",
        ],
        "verbs": {
            "hablar":   dict(note="reg pres -ar",  yo="hablo",    tú="hablas",   **{"él/ella":"habla",    "nosotros":"hablamos",   "vosotros":"habláis",   "ellos/ellas":"hablan"}),
            "trabajar": dict(note="reg pres -ar",  yo="trabajo",  tú="trabajas", **{"él/ella":"trabaja",  "nosotros":"trabajamos", "vosotros":"trabajáis", "ellos/ellas":"trabajan"}),
            "escuchar": dict(note="reg pres -ar",  yo="escucho",  tú="escuchas", **{"él/ella":"escucha",  "nosotros":"escuchamos", "vosotros":"escucháis", "ellos/ellas":"escuchan"}),
            "viajar":   dict(note="reg pres -ar",  yo="viajo",    tú="viajas",   **{"él/ella":"viaja",    "nosotros":"viajamos",   "vosotros":"viajáis",   "ellos/ellas":"viajan"}),
            "comprar":  dict(note="reg pres -ar",  yo="compro",   tú="compras",  **{"él/ella":"compra",   "nosotros":"compramos",  "vosotros":"compráis",  "ellos/ellas":"compran"}),
            "llamar":   dict(note="reg pres -ar",  yo="llamo",    tú="llamas",   **{"él/ella":"llama",    "nosotros":"llamamos",   "vosotros":"llamáis",   "ellos/ellas":"llaman"}),
            "llegar":   dict(note="reg pres -ar",  yo="llego",    tú="llegas",   **{"él/ella":"llega",    "nosotros":"llegamos",   "vosotros":"llegáis",   "ellos/ellas":"llegan"}),
            "buscar":   dict(note="reg pres -ar",  yo="busco",    tú="buscas",   **{"él/ella":"busca",    "nosotros":"buscamos",   "vosotros":"buscáis",   "ellos/ellas":"buscan"}),
            "empezar":  dict(note="pres e→ie (nosotros/vosotros reg)", yo="empiezo", tú="empiezas", **{"él/ella":"empieza", "nosotros":"empezamos", "vosotros":"empezáis", "ellos/ellas":"empiezan"}),
            "comer":    dict(note="reg pres -er",  yo="como",     tú="comes",    **{"él/ella":"come",     "nosotros":"comemos",    "vosotros":"coméis",    "ellos/ellas":"comen"}),
            "beber":    dict(note="reg pres -er",  yo="bebo",     tú="bebes",    **{"él/ella":"bebe",     "nosotros":"bebemos",    "vosotros":"bebéis",    "ellos/ellas":"beben"}),
            "correr":   dict(note="reg pres -er",  yo="corro",    tú="corres",   **{"él/ella":"corre",    "nosotros":"corremos",   "vosotros":"corréis",   "ellos/ellas":"corren"}),
            "leer":     dict(note="reg pres -er",  yo="leo",      tú="lees",     **{"él/ella":"lee",      "nosotros":"leemos",     "vosotros":"leéis",     "ellos/ellas":"leen"}),
            "vender":   dict(note="reg pres -er",  yo="vendo",    tú="vendes",   **{"él/ella":"vende",    "nosotros":"vendemos",   "vosotros":"vendéis",   "ellos/ellas":"venden"}),
            "querer":   dict(note="pres e→ie (nosotros/vosotros reg)", yo="quiero", tú="quieres", **{"él/ella":"quiere", "nosotros":"queremos", "vosotros":"queréis", "ellos/ellas":"quieren"}),
            "poder":    dict(note="pres o→ue (nosotros/vosotros reg)", yo="puedo",  tú="puedes",  **{"él/ella":"puede",  "nosotros":"podemos",  "vosotros":"podéis",  "ellos/ellas":"pueden"}),
            "vivir":    dict(note="reg pres -ir",  yo="vivo",     tú="vives",    **{"él/ella":"vive",     "nosotros":"vivimos",    "vosotros":"vivís",     "ellos/ellas":"viven"}),
            "abrir":    dict(note="reg pres -ir",  yo="abro",     tú="abres",    **{"él/ella":"abre",     "nosotros":"abrimos",    "vosotros":"abrís",     "ellos/ellas":"abren"}),
            "recibir":  dict(note="reg pres -ir",  yo="recibo",   tú="recibes",  **{"él/ella":"recibe",   "nosotros":"recibimos",  "vosotros":"recibís",   "ellos/ellas":"reciben"}),
            "escribir": dict(note="reg pres -ir",  yo="escribo",  tú="escribes", **{"él/ella":"escribe",  "nosotros":"escribimos", "vosotros":"escribís",  "ellos/ellas":"escriben"}),
            "ser":      dict(note="irreg pres",    yo="soy",      tú="eres",     **{"él/ella":"es",       "nosotros":"somos",      "vosotros":"sois",      "ellos/ellas":"son"}),
            "estar":    dict(note="irreg pres (estoy, accent on tú/él/ellos)", yo="estoy", tú="estás", **{"él/ella":"está", "nosotros":"estamos", "vosotros":"estáis", "ellos/ellas":"están"}),
            "ir":       dict(note="irreg pres",    yo="voy",      tú="vas",      **{"él/ella":"va",       "nosotros":"vamos",      "vosotros":"vais",      "ellos/ellas":"van"}),
            "tener":    dict(note="irreg yo (tengo), e→ie rest", yo="tengo", tú="tienes", **{"él/ella":"tiene", "nosotros":"tenemos", "vosotros":"tenéis", "ellos/ellas":"tienen"}),
            "venir":    dict(note="irreg yo (vengo), e→ie rest", yo="vengo", tú="vienes", **{"él/ella":"viene", "nosotros":"venimos", "vosotros":"venís", "ellos/ellas":"vienen"}),
            "hacer":    dict(note="irreg yo (hago), rest reg",  yo="hago",  tú="haces",  **{"él/ella":"hace",  "nosotros":"hacemos",  "vosotros":"hacéis",  "ellos/ellas":"hacen"}),
            "poner":    dict(note="irreg yo (pongo), rest reg", yo="pongo", tú="pones",  **{"él/ella":"pone",  "nosotros":"ponemos",  "vosotros":"ponéis",  "ellos/ellas":"ponen"}),
            "salir":    dict(note="irreg yo (salgo), rest reg", yo="salgo", tú="sales",  **{"él/ella":"sale",  "nosotros":"salimos",  "vosotros":"salís",   "ellos/ellas":"salen"}),
            "decir":    dict(note="irreg yo (digo), e→i rest",  yo="digo",  tú="dices",  **{"él/ella":"dice",  "nosotros":"decimos",  "vosotros":"decís",   "ellos/ellas":"dicen"}),
            "traer":    dict(note="irreg yo (traigo), rest reg",yo="traigo",tú="traes",  **{"él/ella":"trae",  "nosotros":"traemos",  "vosotros":"traéis",  "ellos/ellas":"traen"}),
            "saber":    dict(note="irreg yo (sé), rest reg",    yo="sé",    tú="sabes",  **{"él/ella":"sabe",  "nosotros":"sabemos",  "vosotros":"sabéis",  "ellos/ellas":"saben"}),
            "ver":      dict(note="irreg yo (veo), rest reg",   yo="veo",   tú="ves",    **{"él/ella":"ve",    "nosotros":"vemos",    "vosotros":"veis",    "ellos/ellas":"ven"}),
            "dar":      dict(note="irreg yo (doy), rest reg",   yo="doy",   tú="das",    **{"él/ella":"da",    "nosotros":"damos",    "vosotros":"dais",    "ellos/ellas":"dan"}),
        },
    },
    "imperfecto": {
        "label": "Pretérito Imperfecto",
        "tag": "Imperf",
        "markers": ["antes", "de niño", "cuando era joven", "siempre", "cada verano", "a menudo", "en aquella época"],
        "cheatsheet": [
            "-AR                  -ER / -IR",
            "yo    -aba           yo    -ía",
            "tú    -abas          tú    -ías",
            "él    -aba           él    -ía",
            "nos   -ábamos        nos   -íamos",
            "vos   -abais         vos   -íais",
            "ellos -aban          ellos -ían",
            "",
            "Only 3 irregulars:",
            "ser → era/eras/era/éramos/erais/eran",
            "ir  → iba/ibas/iba/íbamos/ibais/iban",
            "ver → veía/veías/veía/veíamos/veíais/veían",
        ],
        "verbs": {
            "hablar":   dict(note="reg imperf -ar",  yo="hablaba",   tú="hablabas",   **{"él/ella":"hablaba",   "nosotros":"hablábamos",   "vosotros":"hablabais",   "ellos/ellas":"hablaban"}),
            "trabajar": dict(note="reg imperf -ar",  yo="trabajaba", tú="trabajabas", **{"él/ella":"trabajaba", "nosotros":"trabajábamos", "vosotros":"trabajabais", "ellos/ellas":"trabajaban"}),
            "escuchar": dict(note="reg imperf -ar",  yo="escuchaba", tú="escuchabas", **{"él/ella":"escuchaba", "nosotros":"escuchábamos", "vosotros":"escuchabais", "ellos/ellas":"escuchaban"}),
            "viajar":   dict(note="reg imperf -ar",  yo="viajaba",   tú="viajabas",   **{"él/ella":"viajaba",   "nosotros":"viajábamos",   "vosotros":"viajabais",   "ellos/ellas":"viajaban"}),
            "comprar":  dict(note="reg imperf -ar",  yo="compraba",  tú="comprabas",  **{"él/ella":"compraba",  "nosotros":"comprábamos",  "vosotros":"comprabais",  "ellos/ellas":"compraban"}),
            "llamar":   dict(note="reg imperf -ar",  yo="llamaba",   tú="llamabas",   **{"él/ella":"llamaba",   "nosotros":"llamábamos",   "vosotros":"llamabais",   "ellos/ellas":"llamaban"}),
            "llegar":   dict(note="reg imperf -ar",  yo="llegaba",   tú="llegabas",   **{"él/ella":"llegaba",   "nosotros":"llegábamos",   "vosotros":"llegabais",   "ellos/ellas":"llegaban"}),
            "buscar":   dict(note="reg imperf -ar",  yo="buscaba",   tú="buscabas",   **{"él/ella":"buscaba",   "nosotros":"buscábamos",   "vosotros":"buscabais",   "ellos/ellas":"buscaban"}),
            "empezar":  dict(note="reg imperf -ar",  yo="empezaba",  tú="empezabas",  **{"él/ella":"empezaba",  "nosotros":"empezábamos",  "vosotros":"empezabais",  "ellos/ellas":"empezaban"}),
            "comer":    dict(note="reg imperf -er",  yo="comía",     tú="comías",     **{"él/ella":"comía",     "nosotros":"comíamos",     "vosotros":"comíais",     "ellos/ellas":"comían"}),
            "beber":    dict(note="reg imperf -er",  yo="bebía",     tú="bebías",     **{"él/ella":"bebía",     "nosotros":"bebíamos",     "vosotros":"bebíais",     "ellos/ellas":"bebían"}),
            "correr":   dict(note="reg imperf -er",  yo="corría",    tú="corrías",    **{"él/ella":"corría",    "nosotros":"corríamos",    "vosotros":"corríais",    "ellos/ellas":"corrían"}),
            "leer":     dict(note="reg imperf -er",  yo="leía",      tú="leías",      **{"él/ella":"leía",      "nosotros":"leíamos",      "vosotros":"leíais",      "ellos/ellas":"leían"}),
            "vender":   dict(note="reg imperf -er",  yo="vendía",    tú="vendías",    **{"él/ella":"vendía",    "nosotros":"vendíamos",    "vosotros":"vendíais",    "ellos/ellas":"vendían"}),
            "querer":   dict(note="reg imperf -er",  yo="quería",    tú="querías",    **{"él/ella":"quería",    "nosotros":"queríamos",    "vosotros":"queríais",    "ellos/ellas":"querían"}),
            "poder":    dict(note="reg imperf -er",  yo="podía",     tú="podías",     **{"él/ella":"podía",     "nosotros":"podíamos",     "vosotros":"podíais",     "ellos/ellas":"podían"}),
            "vivir":    dict(note="reg imperf -ir",  yo="vivía",     tú="vivías",     **{"él/ella":"vivía",     "nosotros":"vivíamos",     "vosotros":"vivíais",     "ellos/ellas":"vivían"}),
            "escribir": dict(note="reg imperf -ir",  yo="escribía",  tú="escribías",  **{"él/ella":"escribía",  "nosotros":"escribíamos",  "vosotros":"escribíais",  "ellos/ellas":"escribían"}),
            "abrir":    dict(note="reg imperf -ir",  yo="abría",     tú="abrías",     **{"él/ella":"abría",     "nosotros":"abríamos",     "vosotros":"abríais",     "ellos/ellas":"abrían"}),
            "recibir":  dict(note="reg imperf -ir",  yo="recibía",   tú="recibías",   **{"él/ella":"recibía",   "nosotros":"recibíamos",   "vosotros":"recibíais",   "ellos/ellas":"recibían"}),
            "salir":    dict(note="reg imperf -ir",  yo="salía",     tú="salías",     **{"él/ella":"salía",     "nosotros":"salíamos",     "vosotros":"salíais",     "ellos/ellas":"salían"}),
            "tener":    dict(note="reg imperf -er",  yo="tenía",     tú="tenías",     **{"él/ella":"tenía",     "nosotros":"teníamos",     "vosotros":"teníais",     "ellos/ellas":"tenían"}),
            "hacer":    dict(note="reg imperf -er",  yo="hacía",     tú="hacías",     **{"él/ella":"hacía",     "nosotros":"hacíamos",     "vosotros":"hacíais",     "ellos/ellas":"hacían"}),
            "poner":    dict(note="reg imperf -er",  yo="ponía",     tú="ponías",     **{"él/ella":"ponía",     "nosotros":"poníamos",     "vosotros":"poníais",     "ellos/ellas":"ponían"}),
            "saber":    dict(note="reg imperf -er",  yo="sabía",     tú="sabías",     **{"él/ella":"sabía",     "nosotros":"sabíamos",     "vosotros":"sabíais",     "ellos/ellas":"sabían"}),
            "decir":    dict(note="reg imperf -ir",  yo="decía",     tú="decías",     **{"él/ella":"decía",     "nosotros":"decíamos",     "vosotros":"decíais",     "ellos/ellas":"decían"}),
            "traer":    dict(note="reg imperf -er",  yo="traía",     tú="traías",     **{"él/ella":"traía",     "nosotros":"traíamos",     "vosotros":"traíais",     "ellos/ellas":"traían"}),
            "dar":      dict(note="reg imperf -ar",  yo="daba",      tú="dabas",      **{"él/ella":"daba",      "nosotros":"dábamos",      "vosotros":"dabais",      "ellos/ellas":"daban"}),
            "ser":      dict(note="irreg imperf",    yo="era",       tú="eras",       **{"él/ella":"era",       "nosotros":"éramos",       "vosotros":"erais",       "ellos/ellas":"eran"}),
            "ir":       dict(note="irreg imperf",    yo="iba",       tú="ibas",       **{"él/ella":"iba",       "nosotros":"íbamos",       "vosotros":"ibais",       "ellos/ellas":"iban"}),
            "ver":      dict(note="irreg imperf",    yo="veía",      tú="veías",      **{"él/ella":"veía",      "nosotros":"veíamos",      "vosotros":"veíais",      "ellos/ellas":"veían"}),
        },
    },
    "imperativo": {
        "label": "Imperativo",
        "tag": "Imper",
        "markers": ["¡venga!", "¡ahora!", "¡por favor!", "¡rápido!"],
        "pronouns": ["tú"],
        "cheatsheet": [
            "Affirmative imperative  (no yo form)",
            "él/ella = usted (formal),  ellos/ellas = ustedes",
            "",
            "tú:       -AR → 3rd pres sing   habla / trabaja",
            "          -ER/-IR → 3rd pres     come / vive",
            "usted:    -AR → subj sing        hable",
            "          -ER/-IR → subj sing    coma / viva",
            "nosotros: -AR → subj             hablemos",
            "          -ER/-IR → subj         comamos / vivamos",
            "vosotros: all → infin. -r +d     hablad / comed / vivid",
            "ustedes:  -AR → subj pl          hablen",
            "          -ER/-IR → subj pl      coman / vivan",
            "",
            "Irregular tú: sé ser | ve ir | ten tener | haz hacer",
            "              pon poner | ven venir | di decir | sal salir",
        ],
        "verbs": {
            "hablar":   dict(note="imper reg -ar",  **{"tú":"habla",   "él/ella":"hable",   "nosotros":"hablemos",   "vosotros":"hablad",   "ellos/ellas":"hablen"}),
            "trabajar": dict(note="imper reg -ar",  **{"tú":"trabaja", "él/ella":"trabaje", "nosotros":"trabajemos", "vosotros":"trabajad", "ellos/ellas":"trabajen"}),
            "escuchar": dict(note="imper reg -ar",  **{"tú":"escucha", "él/ella":"escuche", "nosotros":"escuchemos", "vosotros":"escuchad", "ellos/ellas":"escuchen"}),
            "viajar":   dict(note="imper reg -ar",  **{"tú":"viaja",   "él/ella":"viaje",   "nosotros":"viajemos",   "vosotros":"viajad",   "ellos/ellas":"viajen"}),
            "comprar":  dict(note="imper reg -ar",  **{"tú":"compra",  "él/ella":"compre",  "nosotros":"compremos",  "vosotros":"comprad",  "ellos/ellas":"compren"}),
            "llamar":   dict(note="imper reg -ar",  **{"tú":"llama",   "él/ella":"llame",   "nosotros":"llamemos",   "vosotros":"llamad",   "ellos/ellas":"llamen"}),
            "llegar":   dict(note="imper reg -ar",  **{"tú":"llega",   "él/ella":"llegue",  "nosotros":"lleguemos",  "vosotros":"llegad",   "ellos/ellas":"lleguen"}),
            "buscar":   dict(note="imper reg -ar",  **{"tú":"busca",   "él/ella":"busque",  "nosotros":"busquemos",  "vosotros":"buscad",   "ellos/ellas":"busquen"}),
            "comer":    dict(note="imper reg -er",  **{"tú":"come",    "él/ella":"coma",    "nosotros":"comamos",    "vosotros":"comed",    "ellos/ellas":"coman"}),
            "beber":    dict(note="imper reg -er",  **{"tú":"bebe",    "él/ella":"beba",    "nosotros":"bebamos",    "vosotros":"bebed",    "ellos/ellas":"beban"}),
            "correr":   dict(note="imper reg -er",  **{"tú":"corre",   "él/ella":"corra",   "nosotros":"corramos",   "vosotros":"corred",   "ellos/ellas":"corran"}),
            "leer":     dict(note="imper reg -er",  **{"tú":"lee",     "él/ella":"lea",     "nosotros":"leamos",     "vosotros":"leed",     "ellos/ellas":"lean"}),
            "vender":   dict(note="imper reg -er",  **{"tú":"vende",   "él/ella":"venda",   "nosotros":"vendamos",   "vosotros":"vended",   "ellos/ellas":"vendan"}),
            "vivir":    dict(note="imper reg -ir",  **{"tú":"vive",    "él/ella":"viva",    "nosotros":"vivamos",    "vosotros":"vivid",    "ellos/ellas":"vivan"}),
            "escribir": dict(note="imper reg -ir",  **{"tú":"escribe", "él/ella":"escriba", "nosotros":"escribamos", "vosotros":"escribid", "ellos/ellas":"escriban"}),
            "abrir":    dict(note="imper reg -ir",  **{"tú":"abre",    "él/ella":"abra",    "nosotros":"abramos",    "vosotros":"abrid",    "ellos/ellas":"abran"}),
            "recibir":  dict(note="imper reg -ir",  **{"tú":"recibe",  "él/ella":"reciba",  "nosotros":"recibamos",  "vosotros":"recibid",  "ellos/ellas":"reciban"}),
            "ser":      dict(note="irreg imper",    **{"tú":"sé",      "él/ella":"sea",     "nosotros":"seamos",     "vosotros":"sed",      "ellos/ellas":"sean"}),
            "ir":       dict(note="irreg imper",    **{"tú":"ve",      "él/ella":"vaya",    "nosotros":"vayamos",    "vosotros":"id",       "ellos/ellas":"vayan"}),
            "estar":    dict(note="imper reg tú=3rd pres", **{"tú":"está",  "él/ella":"esté",  "nosotros":"estemos",  "vosotros":"estad",  "ellos/ellas":"estén"}),
            "tener":    dict(note="irreg imper tú=ten", **{"tú":"ten",  "él/ella":"tenga",  "nosotros":"tengamos",  "vosotros":"tened",  "ellos/ellas":"tengan"}),
            "hacer":    dict(note="irreg imper tú=haz", **{"tú":"haz",  "él/ella":"haga",   "nosotros":"hagamos",   "vosotros":"haced",  "ellos/ellas":"hagan"}),
            "poner":    dict(note="irreg imper tú=pon", **{"tú":"pon",  "él/ella":"ponga",  "nosotros":"pongamos",  "vosotros":"poned",  "ellos/ellas":"pongan"}),
            "venir":    dict(note="irreg imper tú=ven", **{"tú":"ven",  "él/ella":"venga",  "nosotros":"vengamos",  "vosotros":"venid",  "ellos/ellas":"vengan"}),
            "decir":    dict(note="irreg imper tú=di",  **{"tú":"di",   "él/ella":"diga",   "nosotros":"digamos",   "vosotros":"decid",  "ellos/ellas":"digan"}),
            "salir":    dict(note="irreg imper tú=sal", **{"tú":"sal",  "él/ella":"salga",  "nosotros":"salgamos",  "vosotros":"salid",  "ellos/ellas":"salgan"}),
            "traer":    dict(note="imper reg tú=3rd pres", **{"tú":"trae", "él/ella":"traiga", "nosotros":"traigamos", "vosotros":"traed", "ellos/ellas":"traigan"}),
            "dar":      dict(note="imper reg tú=3rd pres", **{"tú":"da",   "él/ella":"dé",    "nosotros":"demos",    "vosotros":"dad",   "ellos/ellas":"den"}),
            "ver":      dict(note="imper reg tú=3rd pres", **{"tú":"ve",   "él/ella":"vea",   "nosotros":"veamos",   "vosotros":"ved",   "ellos/ellas":"vean"}),
            "saber":    dict(note="imper reg tú=3rd pres", **{"tú":"sabe", "él/ella":"sepa",  "nosotros":"sepamos",  "vosotros":"sabed", "ellos/ellas":"sepan"}),
        },
    },
}

TENSE_ORDER = ["preterite", "imperfecto", "perfecto", "futuro", "presente", "imperativo"]


# ── Drill class ───────────────────────────────────────────────────────────────
class ConjugationDrill(DrillBase):
    name      = "Conjugation"
    data_file = os.path.join(_BASE, ".drill_data.json")

    def setup(self) -> bool:
        selected = self._pick_tenses()
        if not selected:
            return False
        mode = self._pick_mode()
        if mode is None:
            return False
        self.selected_tenses = selected
        self.active_pairs = [
            f"{t}|{v}|{p}"
            for t in selected
            for v in TENSES[t]["verbs"]
            for p in TENSES[t].get("pronouns", PRONOUNS)
            if mode == "all" or is_irregular(TENSES[t]["verbs"][v]["note"])
        ]
        if not self.active_pairs:
            print(engine.clr("\n  No irregular verbs found for the selected tense(s).\n", engine.R))
            return False
        return True

    def show_cheatsheet(self):
        for tid in self.selected_tenses:
            t = TENSES[tid]
            marker_str = t["markers"][0]
            print(f"  {engine.BO}{engine.clr(t['label'], engine.C)}{engine.RE}  {engine.clr(f'({marker_str})', engine.Y)}")
            print(f"  {engine.clr('─'*48, engine.DIM)}")
            for line in t["cheatsheet"]:
                print(f"  {engine.clr(line, engine.DIM)}")
            print()
        print("\n" * 15)

    def show_prompt(self, key, hist, streak):
        tense, verb, pronoun = key.split("|")
        t = TENSES[tense]
        marker = random.choice(t["markers"])
        tense_tag  = engine.clr(f"[{t['tag']}]", engine.DIM)
        streak_str = f"  {engine.clr(f'🔥{streak}', engine.Y)}" if streak >= 3 else ""
        print(
            f"{engine.clr('▶', engine.B)} {tense_tag}  {engine.clr(marker, engine.Y)},  "
            f"{engine.clr(pronoun, engine.BO)}  {engine.clr(f'({verb})', engine.C)}"
            f"   {engine.weakness_label(hist)}{streak_str}"
        )

    def evaluate(self, key, answer):
        tense, verb, pronoun = key.split("|")
        correct_form = TENSES[tense]["verbs"][verb][pronoun]
        note         = TENSES[tense]["verbs"][verb]["note"]
        exact        = answer == correct_form
        lenient      = engine.strip_accents(answer.lower()) == engine.strip_accents(correct_form.lower())
        if exact:    return True, False, correct_form, note
        if lenient:  return True, True,  correct_form, note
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
            tense, verb, pronoun = k.split("|")
            correct_form = TENSES[tense]["verbs"][verb][pronoun]
            tense_tag    = engine.clr(f"[{TENSES[tense]['tag']}]", engine.DIM)
            print(
                f"  {engine.bar(error_rate)}  "
                f"{tense_tag} {engine.clr(verb, engine.C)} {engine.clr(pronoun, engine.Y)}  →  {engine.clr(correct_form, engine.BO)}"
                f"  {engine.clr(f'({len(hist)} seen)', engine.DIM)}"
            )
        print(f"{engine.clr('━'*52, engine.DIM)}\n")

    # ── Private menus ─────────────────────────────────────────────────────────
    def _pick_tenses(self):
        print(f"\n{engine.BO}{engine.clr('  Spanish Conjugation Driller', engine.C)}{engine.RE}")
        print(engine.clr("  Type the conjugated form. Ctrl-C or 'q' to quit.", engine.DIM))
        print(engine.clr("  Accents optional but shown in feedback.\n", engine.DIM))
        print(f"  {engine.BO}Choose tense(s):{engine.RE}  {engine.clr('e.g. 1  or  1,3  or  1,2,4', engine.DIM)}")
        for i, tid in enumerate(TENSE_ORDER, 1):
            print(f"    {engine.clr(str(i), engine.Y)})  {TENSES[tid]['label']}")
        print()
        while True:
            try:
                raw = input("  > ").strip()
            except (EOFError, KeyboardInterrupt):
                return []
            selected, valid = [], True
            for part in raw.replace(" ", ",").split(","):
                part = part.strip()
                if not part:
                    continue
                if part.isdigit() and 1 <= int(part) <= len(TENSE_ORDER):
                    tid = TENSE_ORDER[int(part) - 1]
                    if tid not in selected:
                        selected.append(tid)
                else:
                    valid = False
                    break
            if valid and selected:
                return selected
            print(engine.clr(f"  Enter numbers 1–{len(TENSE_ORDER)}, e.g. 1,3", engine.R))

    def _pick_mode(self):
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
