#!/usr/bin/env python3
"""Shared engine: colours, persistence, weights, quiz loop."""

import json, os, random, unicodedata

# ── Config ────────────────────────────────────────────────────────────────────
WINDOW     = 6
WEAK_MULT  = 7
NEW_WEIGHT = 3.0

# ── ANSI colours ──────────────────────────────────────────────────────────────
R  = "\033[91m"
G  = "\033[92m"
Y  = "\033[93m"
B  = "\033[94m"
M  = "\033[95m"
C  = "\033[96m"
DIM= "\033[2m"
BO = "\033[1m"
RE = "\033[0m"

def clr(text, code): return f"{code}{text}{RE}"

# ── Persistence ───────────────────────────────────────────────────────────────
def load_data(path):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return {}

def save_data(data, path):
    with open(path, "w") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

# ── Weight calculation (sliding-window error rate) ────────────────────────────
def get_weight(history):
    if not history:
        return NEW_WEIGHT
    recent = history[-WINDOW:]
    error_rate = 1.0 - sum(recent) / len(recent)
    return 1.0 + error_rate * WEAK_MULT

# ── Text normalisation ────────────────────────────────────────────────────────
def strip_accents(s):
    return "".join(
        c for c in unicodedata.normalize("NFD", s)
        if unicodedata.category(c) != "Mn"
    )

# ── Display helpers ───────────────────────────────────────────────────────────
def bar(error_rate, width=10):
    filled = round(error_rate * width)
    return clr("█" * filled, R) + clr("░" * (width - filled), DIM)

def weakness_label(history):
    if not history:
        return clr("new", Y)
    recent = history[-WINDOW:]
    error_rate = 1.0 - sum(recent) / len(recent)
    if error_rate == 0:    return clr("✓ solid", G)
    if error_rate <= 0.33: return clr("~ ok", Y)
    if error_rate <= 0.66: return clr("! weak", M)
    return clr("✗ struggling", R)

# ── Quiz loop ─────────────────────────────────────────────────────────────────
def run_quiz(drill, data):
    """Run the interactive quiz loop for any DrillBase subclass."""
    pairs = drill.active_pairs
    session_correct = 0
    session_total   = 0
    streak          = 0

    try:
        while True:
            weights = [get_weight(data.get(k, [])) for k in pairs]
            key = random.choices(pairs, weights=weights, k=1)[0]
            hist = data.get(key, [])

            drill.show_prompt(key, hist, streak)
            try:
                answer = input("  > ").strip()
            except EOFError:
                break

            if answer.lower() == "q":
                break
            if not answer:
                continue

            correct, accent_only, correct_form, note = drill.evaluate(key, answer)

            if correct and not accent_only:
                print(f"  {clr('✓ Correct!', G)}\n")
                hist.append(1)
                session_correct += 1
                streak += 1
            elif correct and accent_only:
                print(f"  {clr('✓ Correct', G)} {clr(f'(accent: {correct_form})', Y)}\n")
                hist.append(1)
                session_correct += 1
                streak += 1
            else:
                print(f"  {clr('✗ Wrong.', R)}  Answer: {clr(correct_form, BO)}   {clr(f'[{note}]', DIM)}\n")
                hist.append(0)
                streak = 0

            session_total += 1
            data[key] = hist
            save_data(data, drill.data_file)

    except KeyboardInterrupt:
        pass

    if session_total:
        drill.show_stats(data, session_correct, session_total)
    else:
        print()
