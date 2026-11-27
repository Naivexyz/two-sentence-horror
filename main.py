# Two-Sentence Horror.
# One original horror story of exactly two sentences, written in this
# session. The program writes it to <output>/entry.txt
# (MAKEFUN_OUTPUT_DIR overrides /output for local checks) and prints
# exactly that story to stdout.
# Deterministic: no input, no network, no randomness, no clock.

import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# The scare works by delay: sentence one is relief (the monitor quiets,
# a child breathing again), sentence two reframes it — she has been dead
# since spring, and the breathing is on the narrator's side of the bed.
STORY = (
    "The baby monitor finally stopped crackling at 3 a.m., and for the "
    "first time in weeks I heard my daughter breathing in the next room. "
    "I smiled \u2014 until I remembered she's been dead since spring, and "
    "the breathing was coming from my side of the bed."
)

os.makedirs(OUT_DIR, exist_ok=True)
with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(STORY)
print(STORY)
