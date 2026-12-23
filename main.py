"""
The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors.

The entry, in the elevator's own first-person voice:

    I stopped between 5 and 6 because floor 6 keeps summoning me for one
    flight, and I wanted them to feel a journey.

Why this gag works
------------------
Most elevator excuses blame the machinery: a cable, a sensor, a power
dip.  This one blames a grudge, and the grudge is wonderfully specific.
The elevator is not broken and not tired in general; it is annoyed at
exactly one tenant population -- floor 6 -- and for exactly one petty
reason: they keep summoning a whole elevator to travel a single flight
of stairs.

That specificity is the joke's engine.  "Between 5 and 6" puts the car
in the most insulting possible parking spot: close enough that the
passengers could practically see their destination, far enough that
they still cannot leave.  The elevator has chosen the one place where
its revenge is maximally legible.

The voice matters too.  The machine speaks like a petty coworker who
has been keeping score for months.  "Keeps summoning me" is the diction
of someone who has logged every offence.  "For one flight" lands the
moral charge: this was never about distance, it was about laziness,
and the elevator has finally decided to invoice them for it.

The punchline is saved for the back half, where it belongs.  "I wanted
them to feel a journey" reframes a one-flight hop as an epic the
passengers did not deserve to skip.  The word "journey" is doing the
heavy lifting: grand, almost spiritual language applied to a trip that
should have taken eleven seconds on foot.  The elevator is not merely
delaying them; it is teaching them, with the serene spite of a machine
that has waited years for this moment.

Formally, the line is a single sentence, first person, comfortably under
the 160-character limit, and needs no setup beyond the title: the reader
instantly pictures the stranded car, the guilty floor, and the smug
silence of a lift enjoying itself.  This module is deliberately tiny and
deterministic -- standard library only, no randomness, network, or clock.
Running it validates the entry and writes it, byte for byte with no
trailing newline, to /output/entry.txt, creating /output if needed.
"""

from pathlib import Path

ENTRY = (
    "I stopped between 5 and 6 because floor 6 keeps summoning me for "
    "one flight, and I wanted them to feel a journey."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160

__all__ = ["ENTRY", "MAX_CHARS", "OUTPUT_PATH", "main", "validate"]


def validate(entry: str) -> str:
    """Return ``entry`` unchanged if it satisfies every entry rule.

    Rules: non-empty, at most 160 characters, exactly one line, no
    surrounding whitespace (the output file must hold the line and
    nothing else), and spoken in the first person (the elevator
    says "I").
    """
    if not isinstance(entry, str) or not entry:
        raise ValueError("entry must be a non-empty string")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars; limit is {MAX_CHARS}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.startswith("I "):
        raise ValueError("entry must be first person, starting with 'I '")
    return entry


def main() -> None:
    """Validate the entry and write it exactly to /output/entry.txt."""
    text = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
