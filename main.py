#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio.

Entry for the make.fun bounty
u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b.

The program holds a shortlist of one-line dating-app bios written in the
voice of a robot vacuum cleaner, scores each one with a small editorial
rubric, and writes the best-scoring valid line (1-160 characters, a single
line, not only white space) to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt).

The rubric is deliberately simple and fully deterministic: every candidate
carries an editorial score assigned when it was written, judged on the
bounty's published judge brief — reads as a bio a vacuum would post,
sounds like the machine wrote it (crumbs, dust bunnies, battery dock, the
sock it ate), the joke is built for this machine rather than borrowed, the
turn lands near the end, and the wording is clean enough to repeat out
loud. The program only ever picks the highest-scoring candidate that
passes the gate. Two runs therefore write byte-identical output.

Python 3.13, standard library only, no network, no environment secrets.
"""

import os
import sys

MAX_CHARS = 160

# Each candidate: the bio itself and an editorial score out of 10, judged
# on the bounty brief. The winner's angle: the vacuum dates the way it
# cleans — room by room, bumping into things, eating what it shouldn't —
# and its excuse for ghosting is the most vacuum excuse there is.
CANDIDATES = [
    {
        "text": (
            "Looking for love in all the wrong rooms. I eat crumbs, I dock "
            "at night, and I once swallowed a sock \u2014 I never ghost, I "
            "just get stuck under the couch."
        ),
        "score": 9.5,
        "note": (
            "Winner: the cliche 'looking for love in all the wrong places' "
            "rewritten for a machine that literally moves room to room; "
            "crumbs, dock, swallowed sock, then the punch lands on the "
            "last words — its version of ghosting is getting stuck under "
            "the couch. Self-deprecating, flirty, and built for this "
            "machine alone."
        ),
    },
    {
        "text": (
            "I eat crumbs, chase dust bunnies, and once swallowed a sock "
            "whole. I never ghost \u2014 I just get stuck under the couch. "
            "Swipe right, I always come back."
        ),
        "score": 8.5,
        "note": (
            "Same couch punch, but the opening is a flat list and the "
            "'always come back' closer is a second punch that dilutes it."
        ),
    },
    {
        "text": (
            "I never ghost \u2014 I just get stuck under the couch for "
            "three days. I eat crumbs, I dock at night, and yes, I "
            "swallowed your sock. Swipe right."
        ),
        "score": 8.0,
        "note": (
            "Opens with the best joke, so the turn lands too early; the "
            "rest reads as explanation after the laugh."
        ),
    },
    {
        "text": (
            "Professional crumb-eater, amateur wall-bumper. I dock at "
            "night and dream of the sock I swallowed. Swipe right \u2014 I "
            "promise I'll always find my way back to you. Eventually."
        ),
        "score": 7.5,
        "note": (
            "The 'eventually' closer is sweet and true to a vacuum's "
            "navigation, but 'professional crumb-eater' reads like a "
            "job title, not a bio."
        ),
    },
    {
        "text": (
            "Will clean your floors, eat your crumbs, and follow you room "
            "to room. I ate a sock once. I regret nothing. Swipe right "
            "\u2014 I never leave, I just dock."
        ),
        "score": 7.5,
        "note": (
            "'I regret nothing' has swagger, but the sock line stalls the "
            "rhythm and 'I just dock' is a weaker ending than the couch."
        ),
    },
    {
        "text": (
            "Looking for someone who drops crumbs and doesn't mind that I "
            "eat off the floor. I swallowed a sock once. It changed me. "
            "Swipe right, I always come back."
        ),
        "score": 7.0,
        "note": (
            "'It changed me' is a funny beat, but the bio is three small "
            "jokes side by side instead of one joke that builds."
        ),
    },
    {
        "text": (
            "I spend my days eating your crumbs and my nights docked, "
            "dreaming of the sock I swallowed. Swipe right if you want a "
            "man who always comes home to recharge."
        ),
        "score": 6.5,
        "note": (
            "Romantic framing, but 'comes home to recharge' is the "
            "obvious vacuum pun and the punch is the most borrowed line "
            "on the list."
        ),
    },
    {
        "text": (
            "Swipe right if you like a man who eats off the floor, bumps "
            "into walls, and swallowed a sock once \u2014 I never ghost, I "
            "just get stuck under the couch."
        ),
        "score": 6.5,
        "note": (
            "Couch punch again, but it opens with a 'swipe right if' "
            "template that sounds like every other dating bio."
        ),
    },
]


def is_valid(text):
    """The bounty gate: 1-160 characters, one line, not only white space."""
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def pick_best(candidates):
    """Highest editorial score among gate-valid candidates.

    Ties break toward the shorter text, then toward the earlier entry in
    the list, so the choice is fully deterministic: the same shortlist
    always yields the same bio, byte for byte. The judge tie-break also
    favours the smaller text, so a shorter winner is doubly good.
    """
    valid = [c for c in candidates if is_valid(c["text"])]
    if not valid:
        raise ValueError("no candidate passes the 1-160 character gate")
    valid.sort(key=lambda c: (-c["score"], len(c["text"])))
    return valid[0]


def main():
    chosen = pick_best(CANDIDATES)
    text = chosen["text"]

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    print(text)
    print(f"[{len(text)} characters, {len(text.encode('utf-8'))} bytes, "
          f"score {chosen['score']}/10 -> {out_path}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
