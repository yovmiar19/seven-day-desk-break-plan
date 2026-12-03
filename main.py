#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan: writes the plan to /output/entry.txt.

One 5-minute desk-break routine a day, no equipment, safe for an
ordinary office worker and followable cold by a beginner.
"""

import os

PLAN = """Seven-Day Desk-Break Plan: one 5-minute routine a day, no equipment, at your desk.

Day 1 \u2014 Eyes (9:30 am): gaze 20 ft away, 20 sec; eye circles, 5 each way; 5 breaths: in 4 sec, out 6.

Day 2 \u2014 Neck and shoulders (before lunch): chin tucks, hold 5 sec, x5; shoulder rolls, 10 each way; ear to shoulder, hold 15 sec each side.

Day 3 \u2014 Back (after lunch): seated twist, hold 20 sec each side; arch and round your back, x5; stand, reach arms up, hold 10 sec.

Day 4 \u2014 Breathing (2 pm slump): box breaths: in 4, hold 4, out 4, hold 4, x4; drop shoulders, unclench jaw; neck half-circles, 3 each way.

Day 5 \u2014 Hands and wrists (mid-afternoon): prayer stretch, hold 15 sec; finger spreads, x10; wrist circles, 10 each way; shake hands 10 sec.

Day 6 \u2014 Posture (start of day): sit tall, feet flat; squeeze shoulder blades, hold 5 sec, x8; stand, arms wide, hold 15 sec.

Day 7 \u2014 Full reset (end of day): 1 min eyes (Day 1), 1 min neck (Day 2), 1 min twist (Day 3); 5 breaths: in 4 sec, out 6."""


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
