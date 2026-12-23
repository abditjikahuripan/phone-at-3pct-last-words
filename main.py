#!/usr/bin/env python3
"""Your Phone at 3%: one dying sentence, at most 140 characters.

Structure: a last-wishes list that spends the phone's final breath on
the two things its owner actually does at 3% -- checking an ex's profile
and hunting for the charger -- then the battery cuts the sentence off
mid-word, so the form itself delivers the punchline.
"""
import os

# 126 characters, one line: last wishes, then the battery cuts in.
TEXT = (
    "3% left. Final wishes: don't check your ex's profile with my "
    "dying breath, and tell my charger she was the one. I can see the\u2014"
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
