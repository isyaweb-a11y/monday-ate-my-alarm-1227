"""Monday Ate My Alarm: one funny excuse line, 160 characters or fewer.

Draft pass: the alarm clock delegates its one job to the cat, the cat
snoozes it with her whole body and then sleeps on the keys. The blame
stays where the brief wants it -- on the alarm -- and the cat's
rent-free nap is the turn at the end.

Revision pass: cut the warm-up ("clock", "this morning", "on top of")
so the whole disaster lands in one breath, and put the cat in the
present tense -- she is still on the keys while this is being texted.
"""

import os

LINE = (
    "Monday: my alarm outsourced its job to my cat, who snoozed it with "
    "her whole body and is now asleep on my keys, rent-free."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
