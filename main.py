"""The alarm clock finally texts back after the fifth snooze.

One line, told by the clock itself: the exact snooze times pile up,
the blanket beats the cold floor, and the last short sentence hands
the blame back to the owner who kept pressing the button.
"""

from pathlib import Path

# Five alarms, nine minutes apart, then the text at 6:45.
SNOOZE_TIMES = ("6:00", "6:09", "6:18", "6:27", "6:36")
TEXT_TIME = "6:45"
OWNER_EXCUSE = "five more minutes"
MORNING_DETAIL = "the blanket beat the cold floor"
DEADPAN_ENDING = "You're the delay."


def fifth_snooze_text() -> str:
    """Build the clock's one-line text, escalation first, blame last."""
    alarms = ", ".join(SNOOZE_TIMES)
    return (
        f"{alarms} — five '{OWNER_EXCUSE}' while {MORNING_DETAIL}. "
        f"{TEXT_TIME}. {DEADPAN_ENDING}"
    )


def write_entry(destination: Path) -> str:
    """Write the single line where the grader reads it, and return it."""
    line = fifth_snooze_text()
    # The gate allows 1 to 139 characters; this line sits near the top
    # of that range so every snooze time and the sting both fit.
    assert 1 <= len(line) <= 139, f"line is {len(line)} characters"
    assert "\n" not in line, "the text must stay on one line"
    assert line.endswith(DEADPAN_ENDING), "the blame lands last"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    return line


def main() -> None:
    print(write_entry(Path("/output/entry.txt")))


if __name__ == "__main__":
    main()
