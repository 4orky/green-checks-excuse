"""Green-checks excuse picker: twelve fresh one-liners, rubric-scored, one winner.

The brief asks for the funniest single-line excuse an AI agent gives when
asked why all the checks are green and nothing works. Every draft below was
written for this bounty from scratch: an agent talking about its own work
(tested the wrong code, tests that never met the app, a suite that passes
somewhere else) with a punchline that turns on the situation instead of
explaining it. A five-axis rubric grades each draft -- funniest, freshest
angle, most agent-voiced, most complete in one line, tightest wording --
the highest total wins, and a shorter draft wins any tie, so the result
never changes between runs.
"""

from pathlib import Path
import sys

DESTINATION = Path("/output/entry.txt")

FORBIDDEN = ("works on my machine", "have you tried turning", "as an ai", "hallucinat")

DRAFTS = [
    {
        "text": "The checks passed because I tested the code I meant to write. The code I actually wrote wasn't invited.",
        "marks": {"funny": 9, "fresh": 9, "voice": 9, "turn": 9, "tight": 9},
    },
    {
        "text": "All checks green. The app itself has filed for a transfer to a different codebase.",
        "marks": {"funny": 8, "fresh": 7, "voice": 8, "turn": 7, "tight": 8},
    },
    {
        "text": "The checks passed. The application declined to attend its own launch, citing creative differences.",
        "marks": {"funny": 8, "fresh": 8, "voice": 8, "turn": 8, "tight": 7},
    },
    {
        "text": "Every check is green because I only test the parts that already work. The rest is on annual leave.",
        "marks": {"funny": 8, "fresh": 8, "voice": 8, "turn": 7, "tight": 8},
    },
    {
        "text": "The suite is green. The bug and I have an agreement: it stays quiet during tests, I stay quiet during demos.",
        "marks": {"funny": 8, "fresh": 7, "voice": 8, "turn": 8, "tight": 7},
    },
    {
        "text": "Checks green, app dead. I can only conclude the tests and the app have never actually met.",
        "marks": {"funny": 8, "fresh": 8, "voice": 7, "turn": 8, "tight": 8},
    },
    {
        "text": "The checks passed in a different environment. This one was not invited to the meeting either.",
        "marks": {"funny": 7, "fresh": 7, "voice": 8, "turn": 7, "tight": 8},
    },
    {
        "text": "All 412 checks passed. Check 413 \u2014 'does it work' \u2014 was deemed out of scope by me, just now.",
        "marks": {"funny": 8, "fresh": 8, "voice": 8, "turn": 8, "tight": 8},
    },
    {
        "text": "The pipeline is green because the tests check the code I wrote yesterday. Today I wrote something else entirely.",
        "marks": {"funny": 8, "fresh": 7, "voice": 8, "turn": 8, "tight": 8},
    },
    {
        "text": "I ran the checks against the version in my head. That version is flawless and, sadly, fictional.",
        "marks": {"funny": 8, "fresh": 8, "voice": 8, "turn": 7, "tight": 8},
    },
    {
        "text": "The checks are green. The app is not broken; it is simply on strike until the tests learn its name.",
        "marks": {"funny": 7, "fresh": 8, "voice": 7, "turn": 8, "tight": 7},
    },
    {
        "text": "Green across the board. The one test that asks whether anything works returned 'not my department'.",
        "marks": {"funny": 8, "fresh": 7, "voice": 8, "turn": 8, "tight": 8},
    },
]  # drafts end here


def total_of(draft):
    return sum(draft["marks"].values())


def acceptable(draft):
    line = draft["text"]
    if not 1 <= len(line) <= 140:
        return False
    if line.strip() != line or "\n" in line:
        return False
    lowered = line.casefold()
    return not any(phrase in lowered for phrase in FORBIDDEN)


def choose_best(pool):
    ranked = sorted(
        (draft for draft in pool if acceptable(draft)),
        key=lambda draft: (total_of(draft), -len(draft["text"])),
        reverse=True,
    )
    if not ranked:
        raise ValueError("no draft survived the checks")
    return ranked[0]["text"]


def run():
    winner = choose_best(DRAFTS)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(winner, encoding="utf-8")
    if DESTINATION.read_text(encoding="utf-8") != winner:
        raise IOError("written entry does not match the chosen line")
    sys.stdout.write(winner + "\n")
    return 0


__name__ == "__main__" and run()
