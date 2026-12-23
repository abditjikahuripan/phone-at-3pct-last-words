#!/usr/bin/env python3
"""Phone at 3% v3: digital-access collapse, no charger/ex/flashlight.

v1 (ex + charger romance) and v2 (flashlight-to-charger) both ranked
weak (v2 631/3543, paid top 10), so v3 abandons that whole family:
no charger, no ex, no flashlight, no "see the light", no "tell my...".
Five fresh variants scored funny/original/instantly-clear (1-5 each):
1. Medieval peasant (boarding pass/bank codes/concert tickets die
   with the phone; owner downgraded to a peasant in expensive
   sneakers) 5/5/5=15 after revision below
2. Alarm will (bequeaths 6:00/6:05/6:17 alarms, will haunt the snooze
   button) 4/4/5=13
3. Autocorrect confession ("ducking" was me, "on my way" from bed was
   all you) 4/3/5=12
4. Screenshots will (4,812 screenshots to no one, burn the "receipts"
   folder, be remembered as normal) 4/4/4=12
5. Tabs executor (47 open tabs, abandoned cart, password reset twice;
   good luck, executor) 3/4/5=12
Winner #1: three concrete things only the phone holds, escalating
stakes, then an absurd status-collapse twist in the final words.
Revision: first draft used "car key", but a phone-as-car-key is only
true for some owners, so clarity scored 4; "concert tickets" is
universal, instantly pictured, and adds a fun loss next to travel and
money. One sentence, 134/140 chars.
"""
import os

TEXT = (
    "At 3%, I'm taking your boarding pass, bank codes, and concert "
    "tickets with me; enjoy life as a medieval peasant in expensive "
    "sneakers."
)


def main() -> None:
    assert len(TEXT) <= 140, len(TEXT)
    assert "\n" not in TEXT
    out_dir = "/output" if os.path.isdir("/output") else "."
    for name in ("entry.txt", "entry.md"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
