#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one excuse (a single line, at most 280 characters) to
/output/entry.txt. The program keeps a small field of candidate excuses
and picks the one that best fits the brief: on the subject (the "k"
reply to a three-paragraph message), specific, vivid, and landing like
a punchline. Deterministic: the same field always elects the same line.

Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output.
"""

import os
import re
import sys

# The candidate field. Each line is one excuse for the same crime:
# three heartfelt paragraphs went in, "k" came out.
CANDIDATES = [
    "Sorry — I drafted a reply so heartfelt my phone flagged it as a "
    "hostage note, so I panicked and sent the one letter that can't "
    "testify in court: k.",
    "I was fine until paragraph two made me cry; by paragraph three my "
    "tears had short-circuited the keyboard down to one surviving key: k.",
    "Your three paragraphs deserved a reply with chapters; my thumbs "
    "held an emergency meeting and voted 2–0 for 'k'.",
    "I read all three paragraphs twice, wrote a reply so deep it needed "
    "a table of contents — then my thumb unionized and only typed k.",
    "I meant to answer every paragraph, but my cat sat on the keyboard "
    "and legally she is now the author of 'k'.",
    "Three paragraphs in, my heart was full, my eyes were wet, and my "
    "vocabulary had exactly one letter left in the tank: k.",
]

# Concrete details and scenes the brief rewards over generic
# excuse-making, weighted by how sharply each one lands: an incongruous
# escalation (a heartfelt reply treated as a hostage note) outranks a
# merely concrete prop.
SPECIFIC_MARKERS = {
    "hostage": 1.3,
    "testify": 1.3,
    "court": 1.1,
    "flagged": 0.9,
    "short-circuited": 0.9,
    "unionized": 0.9,
    "emergency meeting": 0.9,
    "table of contents": 0.8,
    "chapters": 0.7,
    "tears": 0.7,
    "paragraph": 0.6,
    "keyboard": 0.6,
    "thumb": 0.6,
    "cat": 0.6,
    "tank": 0.5,
}


def score(line: str) -> float:
    """Rank an excuse the way the brief does: subject, specificity,
    vividness, punchline shape — in that order of importance."""
    text = line.strip()
    points = 0.0
    # On the subject: the excuse must be about the k reply itself.
    if re.search(r"\bk\b|'k'|\"k\"|: k\.$", text):
        points += 4.0
    if "paragraph" in text:
        points += 1.5
    # Specific and vivid: concrete details beat generic apology.
    points += sum(weight for marker, weight in SPECIFIC_MARKERS.items() if marker in text)
    # Punchline shape: a setup that twists into a final beat. The bare
    # ": k." ending is the sharpest form — the whole excuse collapses
    # into the single letter it is excusing.
    if text.endswith(": k."):
        points += 2.4
    elif "for 'k'." in text or "typed k." in text or "of 'k'." in text:
        points += 1.6
    if ";" in text or " — " in text:
        points += 0.5
    # A two-beat escalation (setup, then a consequence that forces the
    # k) reads funnier than a single flat claim.
    if ", so " in text:
        points += 0.8
    # Length for its own sake does not count, but a line needs room for
    # a setup and a twist; reward the 110-190 character band lightly.
    if 110 <= len(text) <= 190:
        points += 0.75
    return points


def pick() -> str:
    ranked = sorted(CANDIDATES, key=lambda line: (-score(line), line))
    winner = ranked[0].strip()
    assert 1 <= len(winner) <= 280, f"entry is {len(winner)} characters"
    assert "\n" not in winner, "entry must be one line"
    return winner


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry = pick()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
