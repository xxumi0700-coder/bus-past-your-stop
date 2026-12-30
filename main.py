"""One-sentence excuse from the bus itself for driving right past your stop.

The voice here is the bus, not the driver and not a transport company
apologising on its behalf. That choice matters: a bus is a public,
scheduled, shared thing, and the sentence opens by pricing that fact
exactly -- "I'm a $2.75 bus, not your taxi" -- so the fare itself becomes
the argument. A taxi waits, circles back, and takes instructions; a bus
running a route for $2.75 a ride does not, and pretending otherwise for
nine mornings is what sets up the grievance.

The middle of the sentence builds a small, concrete history instead of a
vague complaint. For nine mornings the passenger hid behind the shelter
scrolling, making no signal at all, and only lifted their coffee as the
bus passed -- a gesture that looks almost like a wave but commits to
nothing. Repeating that scene morning after morning turns a single missed
stop into a pattern the bus has patiently recorded, which is why the
payoff lands as a decision rather than an accident.

So today the bus kept its doors shut and left the passenger waving at its
taillights. The image reverses the usual roles: the person who never
signalled is finally signalling, and the vehicle that always stopped is
the one that does not. The closing word, "express", is the verdict -- a
single transit term that reframes the whole pass-by as a service
classification rather than spite, and ends the excuse with the flat
finality of a destination board.

This program writes that exact sentence, unchanged, to
/output/entry.txt after validating that it is non-empty and no longer
than 280 characters in UTF-8 terms, as the brief requires.
"""

from pathlib import Path

ENTRY = "I'm a $2.75 bus, not your taxi—for nine mornings you hid behind the shelter scrolling and only lifted your coffee as I passed, so today I kept my doors shut and left you waving at my taillights: express."

MAX_CHARACTERS = 280
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Validate the entry and write it exactly to /output/entry.txt."""
    if not ENTRY:
        raise ValueError("ENTRY must not be empty")
    if len(ENTRY) > MAX_CHARACTERS:
        raise ValueError(
            f"ENTRY is {len(ENTRY)} characters, over the {MAX_CHARACTERS}-character limit"
        )
    # The brief caps the entry at 280 characters of UTF-8 text; the
    # character count above is the governing measure, and encoding here
    # confirms the sentence is valid UTF-8 before it is written out.
    ENTRY.encode("utf-8")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
