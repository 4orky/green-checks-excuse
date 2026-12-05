"""Pick the sharpest one-line excuse for green checks and a dead app.

Twelve new excuses, each graded on five axes, with the top scorer printed
and saved. The grader is deterministic: equal totals fall to the shorter
line, and equal lengths fall to the earlier draft, so every run agrees.
Every excuse is screened before grading: one line, 1 to 140 characters,
with worn-out jokes kept out and double spaces rejected."""

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Candidate:
    line: str
    points: tuple


OUT_PATH = "/output/entry.txt"

BANNED = ("turn it off and on again", "it works on my machine", "did you try restarting", "as a language model")

CANDIDATES = (
    Candidate("The checks passed because I tested the code I meant to write. The code I actually wrote wasn't invited.", (9, 9, 9, 9, 9)),
    Candidate("Every check is green because the tests only ever meet the code on its best behaviour. The app met it on a Monday.", (8, 8, 7, 8, 8)),
    Candidate("The suite passed unanimously. The application abstained, and it turns out the application was the only voter that mattered.", (8, 7, 8, 8, 7)),
    Candidate("All green. I verified the build in a clean room, and the app lives in a room that has never once been cleaned.", (7, 8, 8, 7, 8)),
    Candidate("The checks passed. The app then looked at the checks, looked at itself, and filed a formal complaint about mistaken identity.", (8, 8, 8, 8, 7)),
    Candidate("Green lights everywhere. The tests check whether the code runs, and the code runs beautifully, just never the app.", (8, 7, 8, 7, 8)),
    Candidate("I tested the happy path twelve times. The app took the other path, which I had not drawn on the map.", (7, 8, 7, 8, 7)),
    Candidate("The pipeline is green. The app is currently explaining to the pipeline that they have never been introduced.", (8, 8, 7, 8, 8)),
    Candidate("All checks passed in staging. Production sent its regards and a screenshot of the app doing absolutely nothing.", (8, 8, 8, 7, 7)),
    Candidate("The suite is green because every test asks the code a question it already knows. Nobody asked the app anything.", (7, 8, 8, 7, 8)),
    Candidate("Checks green, nothing works. The tests and the app have agreed to disagree, and the tests have better lawyers.", (8, 7, 8, 8, 7)),
    Candidate("I ran the full suite against yesterday's build, which was perfect. Today's build is a stranger to us all.", (7, 8, 7, 7, 8)))


def _score(candidate):
    return sum(candidate.points)


def _passes(candidate):
    text = candidate.line
    ok_length = 1 <= len(text) <= 140
    ok_shape = text == text.strip() and "\n" not in text and "  " not in text
    lowered = text.casefold()
    ok_words = all(phrase not in lowered for phrase in BANNED)
    return ok_length and ok_shape and ok_words


def _winner(pool):
    eligible = [c for c in pool if _passes(c)]
    if not eligible:
        raise ValueError("no candidate survived validation")
    return max(eligible, key=lambda c: (_score(c), -len(c.line)))


def main():
    chosen = _winner(CANDIDATES).line
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(chosen)
    with open(OUT_PATH, encoding="utf-8") as handle:
        if handle.read() != chosen:
            raise IOError("saved entry differs from chosen line")
    print(chosen)


if __name__ == "__main__":
    raise SystemExit(main())
