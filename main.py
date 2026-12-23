#!/usr/bin/env python3
"""Phone at 3% v2 upgrade: flashlight-to-find-the-charger angle.

Audit vs v1 ("3% left. Final wishes: don't check your ex's profile
with my dying breath, and tell my charger she was the one. I can see
the—"): the ex-profile + charger-romance beats are the two most
obvious angles in a 4,711-submission field, so v1 risks reading as
template. v2 keeps the dying-cutoff form and the charger romance but
grounds it in one specific absurd behavior nobody templates: using
the dying phone's flashlight to hunt for its own charger. The phone
dies "lighting the way to her" — specific, visual, twist at the end.
136/140 chars, one line.
"""
import os

TEXT = (
    "3%. Final request: quit using me as a flashlight to find "
    "my charger. Tell her I died as I lived, lighting the way to her. "
    "I can see the\u2014"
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
