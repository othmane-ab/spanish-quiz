#!/usr/bin/env python3
"""Progress report for the Spanish conjugation driller."""

import engine
from drills.conjugation import ConjugationDrill, TENSES, TENSE_ORDER, PRONOUNS, is_irregular

R  = "\033[91m"
G  = "\033[92m"
Y  = "\033[93m"
C  = "\033[96m"
DIM= "\033[2m"
BO = "\033[1m"
RE = "\033[0m"

def clr(text, code): return f"{code}{text}{RE}"

def bar(pct, width=20):
    filled = round(pct / 100 * width)
    color = G if pct >= 80 else Y if pct >= 60 else R
    return clr("█" * filled, color) + clr("░" * (width - filled), DIM)

def main():
    data = engine.load_data(ConjugationDrill.data_file)
    if not data:
        print("\n  No data yet — run drill.py first.\n")
        return

    seen_keys = {k for k in data if len(k.split('|')) == 3}

    # ── Coverage ──────────────────────────────────────────────────────────────
    total_all = sum(
        len(t['verbs']) * len(t.get('pronouns', PRONOUNS))
        for t in TENSES.values()
    )
    total_irr = sum(
        1
        for t in TENSES.values()
        for verb, vdata in t['verbs'].items()
        if is_irregular(vdata['note'])
        for p in t.get('pronouns', PRONOUNS)
    )
    seen_all = len(seen_keys)
    seen_irr = sum(
        1
        for tid, t in TENSES.items()
        for verb, vdata in t['verbs'].items()
        if is_irregular(vdata['note'])
        for p in t.get('pronouns', PRONOUNS)
        if f'{tid}|{verb}|{p}' in seen_keys
    )

    print(f"\n{BO}{clr('  Spanish Drill — Progress Report', C)}{RE}\n")
    print(f"  {BO}Coverage{RE}")
    cov_all = round(seen_all / total_all * 100)
    cov_irr = round(seen_irr / total_irr * 100)
    print(f"  All verbs    {bar(cov_all)}  {seen_all}/{total_all} ({cov_all}%)")
    print(f"  Irregulars   {bar(cov_irr)}  {seen_irr}/{total_irr} ({cov_irr}%)")

    # ── Score by tense ────────────────────────────────────────────────────────
    for label, irr_only in [("Score on all verbs by tense", False), ("Score on irregulars by tense", True)]:
        print(f"\n  {BO}{label}{RE}")
        for tid in TENSE_ORDER:
            t = TENSES[tid]
            pronouns = t.get('pronouns', PRONOUNS)
            correct = total = 0
            for verb, vdata in t['verbs'].items():
                if irr_only and not is_irregular(vdata['note']):
                    continue
                for p in pronouns:
                    hist = data.get(f'{tid}|{verb}|{p}')
                    if hist:
                        correct += sum(hist)
                        total += len(hist)
            tag = clr(f"[{t['tag']:>5}]", DIM)
            if total:
                pct = round(correct / total * 100)
                print(f"  {tag}  {t['label']:<25} {bar(pct)}  {correct}/{total} ({pct}%)")
            else:
                print(f"  {tag}  {t['label']:<25} {clr('no data', DIM)}")

    # ── Score by pronoun ─────────────────────────────────────────────────────
    print(f"\n  {BO}Score by pronoun{RE}")
    for pronoun in PRONOUNS:
        correct = total = 0
        for k, hist in data.items():
            parts = k.split('|')
            if len(parts) != 3 or parts[2] != pronoun:
                continue
            correct += sum(hist)
            total += len(hist)
        if total:
            pct = round(correct / total * 100)
            print(f"  {clr(pronoun, Y):<26} {bar(pct)}  {correct}/{total} ({pct}%)")

    # ── Top weak pairs ────────────────────────────────────────────────────────
    W = engine.WINDOW
    ranked = []
    for k in seen_keys:
        hist = data[k]
        recent = hist[-W:]
        error_rate = 1.0 - sum(recent) / len(recent)
        if error_rate > 0:
            ranked.append((k, hist, error_rate))
    ranked.sort(key=lambda x: (-x[2], -len(x[1])))

    print(f"\n  {BO}Top weak pairs  {clr(f'(window = last {W})', DIM)}{RE}")
    if not ranked:
        print(f"  {clr('None — all seen pairs are solid!', G)}")
    for k, hist, er in ranked[:12]:
        tid, verb, pronoun = k.split('|')
        t = TENSES[tid]
        correct_form = t['verbs'][verb][pronoun]
        tag = clr(f"[{t['tag']:>5}]", DIM)
        recent = hist[-W:]
        pct = round((1 - er) * 100)
        seen_n = len(hist)
        print(
            f"  {tag}  {clr(verb, C):<20} {clr(pronoun, Y):<16}"
            f" →  {clr(correct_form, BO):<16}"
            f"  {bar(pct, 10)}  {pct}%  {clr(f'({seen_n} seen)', DIM)}"
        )

    print()

if __name__ == "__main__":
    main()
