#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan: writes the plan to /output/entry.txt.

One routine a day, under 5 min, no equipment, at your desk. Every day
shares the same anchor: start by sitting tall with feet flat, and end
with eye rest (look 20 ft away for 20 sec) plus 3 slow breaths
(in 4 sec, out 6). Jargon moves are explained in plain words (chin
tucks = pull chin straight back; palms-together wrist stretch), and
every move carries an explicit hold time or repeat count, so a beginner
can follow the plan cold.

Round-2 fixes: (1) safety line added — "Stop any move that hurts";
(2) Day 7 Reset now covers the legs with ankle circles x10 each way
(instead of repeating shoulder rolls), so every body part gets a day.
"""

import os

PLAN = """Seven-Day Desk-Break Plan: one routine a day, under 5 min, no equipment, at your desk. Stop any move that hurts.
Every day: start by sitting tall, feet flat; end with eye rest (look 20 ft away, 20 sec) and 3 slow breaths (in 4 sec, out 6).

Day 1, Eyes (9:30 am): blink x10; palms over closed eyes, 30 sec; look far then near x5.
Day 2, Neck (11 am): chin tucks (pull chin straight back), hold 5 sec, x5; ear to shoulder, hold 15 sec each side.
Day 3, Shoulders (before lunch): shoulder rolls back, x10; squeeze shoulder blades 5 sec, x8.
Day 4, Back (after lunch): seated twist, hand on opposite knee, hold 20 sec each side; stand, reach up, hold 10 sec.
Day 5, Breathing (2 pm): box breaths: in 4 sec, hold 4, out 4, hold 4, x4; drop shoulders, unclench jaw 10 sec.
Day 6, Wrists (3 pm): palms together at chest, lower hands 15 sec; finger spreads, x10; wrist circles, 10 each way.
Day 7, Reset (4 pm): chin tucks x5; ankle circles x10 each way; twist 20 sec each side; box breaths x4."""


def main():
    # The gate accepts 1-1000 UTF-8 characters, not whitespace-only.
    # Fail loudly instead of writing an entry the gate would refuse.
    if not 1 <= len(PLAN) <= 1000 or not PLAN.strip():
        raise SystemExit(f"plan is {len(PLAN)} chars; gate needs 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN + "\n")


if __name__ == "__main__":
    main()
