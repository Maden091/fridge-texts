#!/usr/bin/env python3
"""A 3am text from the fridge: observant, dry, slightly needy.

The line is built as three short texts in one. First the
fridge counts the visits, because only it would know. Then
it names what the midnight raid is actually about. Finally
it lets slip that the contents have been talking, which is
the part that makes it a fridge and not a therapist.
"""

import os

# Kept as separate beats so the escalation stays visible:
# surveillance, diagnosis, betrayal by dairy.
VISIT = "third visit tonight."
DIAGNOSIS = "you're not hungry, you're sad."
CONFESSION = "the cheese told me everything."

MAX_CHARS = 160


def compose() -> str:
    """Join the three beats into the single 3am text."""
    return f"{VISIT} {DIAGNOSIS} {CONFESSION}"


def validate(line: str) -> str:
    """Reject anything that is not one tidy, in-budget line."""
    if not line or line != line.strip():
        raise ValueError("text must not be blank or padded")
    if any(mark in line for mark in ("\n", "\r", "\t")):
        raise ValueError("text must fit on exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError("text exceeds the character budget")
    return line


def enforce_brief(line: str) -> str:
    """Guard the brief itself, not just the formatting.

    The text must keep all three beats -- the counted visits,
    the hunger-versus-sadness call, and the cheese as source --
    stay in lowercase texting voice, and land inside the
    12-to-14-word window that reads like one real 3am message.
    """
    for beat in ("third visit tonight", "not hungry", "you're sad",
                 "cheese told me everything"):
        if beat not in line:
            raise ValueError(f"missing fridge beat: {beat}")
    if line != line.lower():
        raise ValueError("a 3am fridge text does not use capitals")
    if not 12 <= len(line.split()) <= 14:
        raise ValueError("text must stay within 12-14 words")
    if not line.endswith("."):
        raise ValueError("text must end with a full stop")
    return line


def deliver(line: str) -> None:
    """Write the grader file when /output exists; always print."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        pass
    print(line)


def main() -> int:
    deliver(enforce_brief(validate(compose())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
