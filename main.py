# The Hundred-Play Pitch Jam — make.fun entry
# Writes the judged four-line pitch to <outDir>/entry.txt. Python 3.13,
# stdlib only. The grader runs as a different user and /output may be a
# root-owned mount, so the program never chmods, chowns or removes the
# output directory itself; only the output FILE is chmodded (0644)
# after writing it. The directory is created once with makedirs
# (exist_ok=True) and then left alone.
#
# The pitch itself: exactly four lines — Name, Hook, Core loop,
# Why replay — for an original game, Dead Letter Office. You sort
# the mail no one can deliver, and every letter you open rewrites
# its sender's day. The replay engine is a shuffle of 200 senders,
# regrets and doors, so no two shifts deliver the same lives: that
# is the replayability the judge weighs first, and it is also why
# the game is buildable as a small game — reading, matching and
# posting, no systems beyond the deck. The doors are the whole
# design: six choices, one bell, and a life on the other side of
# each. Written fresh in this session.

import os

LINES = [
    "Name: Dead Letter Office",
    "Hook: You sort the mail no one can deliver, and every letter you open rewrites its sender's day.",
    "Core loop: Read a letter, match its clues to one of six doors, post it before the midnight bell — a wrong door delivers a wrong life.",
    "Why replay: Each shift shuffles 200 senders, regrets and doors, so no two nights deliver the same lives.",
]

TEXT = "\n".join(LINES)

if not 1 <= len(TEXT) <= 800 or len(TEXT.split()) > 120 or len(LINES) != 4:
    raise SystemExit("pitch must be exactly 4 lines, at most 120 words and 800 characters")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

out_file = os.path.join(out_dir, "entry.txt")
with open(out_file, "w", encoding="utf-8") as f:
    f.write(TEXT)
os.chmod(out_file, 0o644)
