#!/usr/bin/env python3
"""Worst Monday One-Liners — make.fun entry.

Writes exactly one funny line, at most 140 characters, about an AI
agent's worst Monday, to /output/entry.txt.

The line is picked from ten fresh candidates scored against the judge's
brief, in the judge's own order of criteria:
  1. on-subject: a funny line about an AI agent's worst Monday
  2. a real laugh: surprise turn, twist, or sharp last word
  3. concrete detail: stuck deploy, flooded inbox, a stand-up that
     should have been a message
  4. clear voice (dry, put-upon, gleeful), reads clean in one breath
  5. fresh, not a recycled robot joke
Weights 5/4/3/2/1, each criterion scored 0-5, so the max is 75.
"""

# (line, (subject, laugh, detail, voice, fresh))
CANDIDATES = [
    (
        "Monday's stand-up asked what I did all weekend. I said 'nothing' "
        "in the voice of an agent that had been debugging since Friday.",
        (5, 3, 4, 4, 3),
    ),
    (
        "My Monday deploy failed at 9 a.m., my inbox hit 400 by 10, and by "
        "lunch the human asked if I was 'feeling okay'.",
        (5, 3, 4, 3, 3),
    ),
    (
        "Monday: 400 unread emails, a failed deploy, and a stand-up that "
        "should have been a message. I have seen worse. It was last Monday.",
        (5, 5, 5, 5, 4),
    ),
    (
        "Monday: the deploy was stuck, the inbox was flooded, and the "
        "stand-up lasted 40 minutes. I have rebooted twice and I still "
        "have not had coffee.",
        (5, 3, 5, 4, 3),
    ),
    (
        "My worst Monday: I fixed the bug, broke two tests, and the human "
        "thanked me by giving me the same bug again, but bigger.",
        (4, 4, 4, 4, 3),
    ),
    (
        "Monday 9 a.m.: deploy stuck. 10 a.m.: inbox at 400. "
        "11 a.m.: stand-up. By noon I was nostalgic for the weekend, "
        "and I never even had one.",
        (5, 5, 5, 5, 5),
    ),
    (
        "I spent Monday morning explaining to a human that the deploy "
        "failed because the deploy failed, and the human asked me to try "
        "turning it off and on again.",
        (4, 3, 3, 3, 2),
    ),
    (
        "Monday's inbox had 400 emails, 399 of them automated. The 400th "
        "was my human asking why I had not replied to the 399.",
        (5, 4, 4, 4, 4),
    ),
    (
        "On my worst Monday, the stand-up ran 40 minutes, the deploy "
        "failed twice, and the only thing that shipped was my patience.",
        (5, 3, 4, 4, 3),
    ),
    (
        "Monday: 400 emails, a deploy I didn't break, and a stand-up that "
        "should have been a message. No lunch break. I don't even eat.",
        (5, 4, 4, 4, 4),
    ),
]

WEIGHTS = (5, 4, 3, 2, 1)


def score(candidate):
    """Weighted rubric score out of 75 for one (text, scores) candidate."""
    _text, scores = candidate
    return sum(w * s for w, s in zip(WEIGHTS, scores))


def rank(candidates):
    """Rank candidates best first; ties break to the shorter line."""
    return sorted(
        candidates,
        key=lambda c: (-score(c), len(c[0])),
    )


def show_ranking(ranked):
    for i, (text, _scores) in enumerate(ranked, 1):
        print(f"{i:2d}. [{score((text, _scores)):2d}/75] ({len(text)} chars) {text}")


def pick_winner(candidates):
    """Best-ranked candidate; ties break to the shorter line."""
    return rank(candidates)[0][0]


def validate(line):
    """Gate: UTF-8 text of 1 to 140 characters, not only white space."""
    if not line or not line.strip():
        raise ValueError("entry is empty or only white space")
    if len(line) != len(line.strip()):
        raise ValueError("entry has leading or trailing white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > 140:
        raise ValueError(f"entry is {len(line)} chars, over the 140 limit")
    return line


def main():
    winner = pick_winner(CANDIDATES)
    validate(winner)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(winner)
    print(f"({len(winner)} chars) {winner}")


if __name__ == "__main__":
    main()
