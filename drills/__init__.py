"""Drill package — base class for all drills."""

import engine


class DrillBase:
    name      = "Drill"
    data_file = ".data.json"

    def __init__(self):
        self.active_pairs = []

    def setup(self) -> bool:
        """Show menus, populate active_pairs. Return False to abort."""
        return False

    def show_cheatsheet(self):
        """Display reference cheatsheet before the quiz begins."""

    def show_prompt(self, key: str, hist: list, streak: int):
        """Print the question prompt."""

    def evaluate(self, key: str, answer: str) -> tuple:
        """Return (correct, accent_only, correct_form, note)."""
        return False, False, "", ""

    def show_stats(self, data: dict, session_correct: int, session_total: int):
        """Print end-of-session stats."""


class ScenarioDrill(DrillBase):
    """Base for fill-in-the-blank / grammar-choice drills."""
    TAG        = "[?]"
    SCENARIOS  = []    # list of {sentence, answer, rule}; subclass must set
    KEY_PREFIX = "scenario"

    def setup(self) -> bool:
        self.active_pairs = [f"{self.KEY_PREFIX}|{i}" for i in range(len(self.SCENARIOS))]
        return True

    def show_prompt(self, key, hist, streak):
        idx = int(key.split("|")[1])
        s   = self.SCENARIOS[idx]
        tag        = engine.clr(self.TAG, engine.DIM)
        sentence   = s["sentence"].replace("___", engine.clr("___", engine.Y))
        streak_str = f"  {engine.clr(f'🔥{streak}', engine.Y)}" if streak >= 3 else ""
        print(f"{engine.clr('▶', engine.B)} {tag}  {sentence}   {engine.weakness_label(hist)}{streak_str}")

    def evaluate(self, key, answer):
        idx      = int(key.split("|")[1])
        s        = self.SCENARIOS[idx]
        correct  = s["answer"]
        rule     = s["rule"]
        ans_norm = answer.strip().lower()
        cor_norm = correct.strip().lower()
        exact    = ans_norm == cor_norm
        lenient  = engine.strip_accents(ans_norm) == engine.strip_accents(cor_norm)
        if exact:   return True, False, correct, rule
        if lenient: return True, True,  correct, rule
        return False, False, correct, rule

    def show_stats(self, data, session_correct, session_total):
        pairs_with_history = [(k, data[k]) for k in self.active_pairs if data.get(k)]
        if not pairs_with_history:
            return
        ranked = sorted(
            pairs_with_history,
            key=lambda x: 1.0 - sum(x[1][-engine.WINDOW:]) / len(x[1][-engine.WINDOW:]),
            reverse=True,
        )
        print(f"\n{engine.clr('━'*56, engine.DIM)}")
        pct = round(session_correct / session_total * 100) if session_total else 0
        print(f"{engine.BO}Session:{engine.RE}  {engine.clr(str(session_correct), engine.G)}/{session_total} correct  ({pct}%)")
        print(f"\n{engine.BO}Top weak items (last {engine.WINDOW} attempts):{engine.RE}")
        for k, hist in ranked[:8]:
            recent     = hist[-engine.WINDOW:]
            error_rate = 1.0 - sum(recent) / len(recent)
            if error_rate == 0 and len(ranked) > 8:
                break
            idx = int(k.split("|")[1])
            s   = self.SCENARIOS[idx]
            sent = s["sentence"]
            short = sent[:44] + ("…" if len(sent) > 44 else "")
            print(
                f"  {engine.bar(error_rate)}  "
                f"{engine.clr(short, engine.C)}"
                f"  →  {engine.clr(s['answer'], engine.BO)}"
                f"  {engine.clr(f'({len(hist)} seen)', engine.DIM)}"
            )
        print(f"{engine.clr('━'*56, engine.DIM)}\n")
