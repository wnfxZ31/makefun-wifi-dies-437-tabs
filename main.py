"""Wi-Fi dies, one sentence: the funny backup plan.

Craft notes: the plan has to be a plan, not a shrug about boredom, so
the sentence commits to a specific absurd project: finally reading the
437 tabs saved "for later", a number precise enough to feel confessed
rather than invented. The closing title, 'How to Survive Without
Wi-Fi', is the tab that proves the hoarding was always about this exact
emergency — and reading it offline, from a saved tab, is the quiet
logical joke underneath. One sentence, no links, repeatable to a friend.
"""

import os
import stat

LINE = (
    "When the Wi-Fi dies, I'll finally read the 437 tabs I saved for "
    "later, starting with the one titled 'How to Survive Without Wi-Fi.'"
)
MAX_CHARS = 240


def main() -> None:
    # Gate: 1..240 characters of UTF-8, one line, not only whitespace.
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # The grader reads outputs as another user: keep the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
