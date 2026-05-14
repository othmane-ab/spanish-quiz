# Spanish Driller

Terminal quiz: `python3 drill.py`  
Progress report: `python3 report.py` (conjugation drill only)

## Drills available

| # | Name | Type | Pairs | Data file |
|---|------|------|-------|-----------|
| 1 | Conjugation | 6 tenses, verb conjugation | 966 | `.drill_data.json` |
| 2 | Present Subjunctive | conjugation | 198 all / 108 irreg | `.pres_subj_data.json` |
| 3 | Si Clauses | structure + imperfecto subj + condicional | 405 | `.si_data.json` |
| 4 | Ser vs. Estar | fill-in-the-blank sentences | 34 scenarios | `.ser_estar_data.json` |
| 5 | Por vs. Para | fill-in-the-blank sentences | 34 scenarios | `.por_para_data.json` |

## Architecture

```
spanish-quiz/
├── engine.py                  # colours, persistence, get_weight, run_quiz
├── drills/
│   ├── __init__.py            # DrillBase, ScenarioDrill
│   ├── conjugation.py         # ConjugationDrill + all 6 tense verb tables
│   ├── si.py                  # SiDrill (structure recognition, subj, cond)
│   ├── grammar.py             # SerEstarDrill, PorParaDrill
│   └── pres_subj.py           # PresSubjDrill
├── drill.py                   # entry point: pick drill → run
└── report.py                  # stats report for conjugation drill
```

### Adding a new drill
- Grammar-choice / fill-in-blank: subclass `ScenarioDrill` from `drills/__init__.py`, define `SCENARIOS`, `KEY_PREFIX`, `TAG`, `name`, `data_file`, `show_cheatsheet`.
- Conjugation-style: subclass `DrillBase`, implement `setup / show_cheatsheet / show_prompt / evaluate / show_stats`.
- Add to `DRILLS` list in `drill.py`.

## Engine behaviour
- Sliding window of last **6** attempts per pair; error rate drives weighted sampling
  - Weight = `1 + error_rate × 7` → range [1, 8]
  - Unseen pairs start at weight 3 (medium priority)
- Accent-lenient: answer accepted but correct accented form shown
- Streak counter shown at 3+
- Data saved after every answer

## Conjugation tenses
| # | ID | Tag | Marker | Pronouns |
|---|---|---|---|---|
| 1 | preterite | Indef | ayer | all 6 |
| 2 | imperfecto | Imperf | antes | all 6 |
| 3 | perfecto | Perf | ya | all 6 |
| 4 | futuro | Fut | mañana | all 6 |
| 5 | presente | Pres | cada día | all 6 |
| 6 | imperativo | Imper | ¡venga! | tú only |

## Irregular detection
`is_irregular(note)` → `"irreg" in note or "→" in note`

Per-tense notes, so a verb can be irregular in one tense and regular in another (e.g. `tener`: irreg in preterite/futuro/presente, regular in imperfecto/perfecto).

## Data file formats
`.drill_data.json`      — `"tense|verb|pronoun"` → `[1, 0, 1, ...]`  
`.si_data.json`         — `"si_struct|N"` / `"si_subj|verb|pronoun"` / `"si_cond|verb|pronoun"`  
`.pres_subj_data.json`  — `"pres_subj|verb|pronoun"`  
`.ser_estar_data.json`  — `"ser_estar|N"`  
`.por_para_data.json`   — `"por_para|N"`
