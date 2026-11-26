#!/usr/bin/env python3
"""Name the Robot Band — entry for u-motasimfuad-name-the-robot-band-1ffc6a74.

Writes one funny robot band name plus a few words on its hit song to
/output/entry.txt (or $ENTRY_OUTPUT when set). Deterministic: no
randomness, no clock, no network, no file reads. Three candidate lines
are scored 0-5 per judge criterion, in the judge's own order, and the
highest total wins; ties break on the criteria in order.
"""

import os

# --- Three candidate lines, each scored 0-5 per judge criterion ---
# Criteria, in the judge's order:
#   1. Names a funny robot band and gives a few words on its hit song.
#   2. Makes you laugh on the first read, a real joke, not pun-shaped noise.
#   3. The hit song line adds a second laugh and fits the band's name.
#   4. Sounds like a band that could exist, a name you would repeat to a friend.
#   5. Says it in few words, with no filler and no explaining of the joke.

CANDIDATES = [
    {
        "text": "The Blue Screens of Death - hit single 'Ctrl+Alt+Defeat' crashed every speaker it played on.",
        # 1: 5 — band name is plainly robotic, hit single named and quoted.
        # 2: 5 — Ctrl+Alt+Defeat lands instantly, a real joke on a phrase
        #        every computer user has typed, not just a robot word.
        # 3: 4 — the crash line is a second laugh and it fits the band:
        #        a band named after crashes crashing the speakers.
        # 4: 5 — sounds exactly like a real metal band name.
        # 5: 4 — tight, but "it played on" could be trimmed.
        "scores": [5, 5, 4, 5, 4],
    },
    {
        "text": "The Rusty Bolts - hit single 'Oil Be There for You' topped the charts until the drummer leaked.",
        # 1: 5 — robot band name, hit single named.
        # 2: 4 — "Oil Be There for You" is a genuine joke with a second
        #        beat (the drummer leaking oil), not just a pun noise.
        # 3: 4 — the leak line fits the rusty/oil theme of the band name.
        # 4: 4 — plausible pub-band name, slightly generic.
        # 5: 3 — "topped the charts until" is filler padding the punchline.
        "scores": [5, 4, 4, 4, 3],
    },
    {
        "text": "404 Not Found - hit single 'Page Not Found' was so popular nobody could download it.",
        # 1: 4 — names a robot-ish band and a hit song, but 404 is more
        #        web than robot.
        # 2: 3 — one mild joke (a song nobody can find); no second gear.
        # 3: 3 — the download line fits the name but repeats the same gag.
        # 4: 3 — reads like a novelty act, not a band you would repeat.
        # 5: 4 — short, though "was so popular" slows the punchline.
        "scores": [4, 3, 3, 3, 4],
    },
]


# Totals: A = 23, B = 20, C = 17. A wins on total and also on the
# judge's first deciding criterion (2): its joke lands on the first
# read, while B's and C's need a beat to parse. A's name is the one
# you would actually repeat to a friend at a gig.
def pick_winner(candidates):
    """Highest total score wins; ties break on the criteria in order."""
    best = None
    best_key = None
    for cand in candidates:
        # Key: total first, then each criterion in judge order.
        key = (sum(cand["scores"]),) + tuple(cand["scores"])
        if best_key is None or key > best_key:
            best = cand
            best_key = key
    return best


def main():
    winner = pick_winner(CANDIDATES)
    text = winner["text"]

    # --- Gate: UTF-8 text, 1-200 characters, one line, no edge spaces ---
    assert isinstance(text, str)
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text == text.strip(), "entry has leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"

    out_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
