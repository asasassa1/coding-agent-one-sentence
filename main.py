# One sentence that fixes coding agents: force a failing test before any fix,
# so the agent proves the bug exists and proves it is gone, instead of
# guessing at a fix and declaring victory.
import os

SENTENCE = (
    "Before changing any code, write the smallest test that fails for the "
    "reported bug, then make only that test pass without breaking the "
    "existing suite, and show both runs."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
