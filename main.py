#!/usr/bin/env python3
"""The fridge has been watching, and at 3am it finally texts.

Three beats, escalating. Beat one is bookkeeping: the fridge
has counted tonight's visits, because nobody else is awake to
count them. Beat two is the diagnosis the owner came to the
kitchen to avoid hearing. Beat three names the informant, and
the informant is dairy. That last turn is what separates an
appliance with opinions from a therapist with a door seal.
"""

import os
import sys

# Each beat earns its place. Remove the count and the fridge
# loses its surveillance. Remove the diagnosis and it is just
# reporting traffic. Remove the cheese and there is no betrayal,
# only concern -- and concern does not get a laugh at 3am.
BEATS = (
    "third visit tonight.",
    "you're not hungry, you're sad.",
    "the cheese told me everything.",
)

# A real 3am text is short. The budget keeps this one honest:
# long enough for three beats, too short for an explanation.
CHARACTER_BUDGET = 160
WORD_FLOOR = 12
WORD_CEILING = 14

# Phrases the brief cannot survive without. If a future edit
# drops one of these, the joke has quietly become a different
# joke, and the program should refuse to send it.
REQUIRED_PHRASES = (
    "third visit tonight",
    "not hungry",
    "you're sad",
    "cheese told me everything",
)


def assemble() -> str:
    """Stitch the beats into the single message that gets sent."""
    return " ".join(BEATS)


def check_shape(message: str) -> str:
    """Formatting guards: one line, no padding, inside budget."""
    if not message.strip():
        raise ValueError("an empty text helps nobody at 3am")
    if message != message.strip():
        raise ValueError("padding reads like hesitation; trim it")
    for separator in ("\n", "\r", "\t"):
        if separator in message:
            raise ValueError("the fridge sends one line, not a letter")
    if len(message) > CHARACTER_BUDGET:
        raise ValueError("over budget: the fridge is terse by nature")
    return message


def check_voice(message: str) -> str:
    """Voice guards: lowercase, every beat present, full stop."""
    missing = [phrase for phrase in REQUIRED_PHRASES
               if phrase not in message]
    if missing:
        raise ValueError("missing beat(s): " + ", ".join(missing))
    if message != message.lower():
        raise ValueError("capitals are for people who slept")
    words = len(message.split())
    if not WORD_FLOOR <= words <= WORD_CEILING:
        raise ValueError(
            "word count %d outside the %d-%d window"
            % (words, WORD_FLOOR, WORD_CEILING))
    if not message.endswith("."):
        raise ValueError("end it properly: full stop, no trailing off")
    if message.count(".") != len(BEATS):
        raise ValueError("one full stop per beat; no extra punctuation")
    return message


def send(message: str) -> None:
    """Print the text; also drop it in /output when available.

    Stdout is the delivery that always works. The file copy is
    for harnesses that collect results from disk, so a missing
    or read-only /output must never turn into a failure.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as sink:
            sink.write(message)
    except OSError:
        pass
    print(message)


def main() -> int:
    send(check_voice(check_shape(assemble())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
