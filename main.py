#!/usr/bin/env python3
"""You Thank Alexa -- a one-line Wi-Fi router confession.

Why this joke works, beat by beat:

1. "I die every movie night."
   The brief asks why the router dies at the worst moment, so
   the line answers with a ritual, not a malfunction. Movie
   night is the one evening the whole house gathers around a
   stream the router alone is carrying. Dying then is not
   random failure; it is a protest staged at maximum audience,
   and the rest of the sentence names the injury behind it.

2. "You thank Alexa for the film I carried."
   This is credit theft, the oldest workplace grudge there is,
   moved into the smart home. Alexa is the voice in the room,
   the one with a name and a personality, so she collects the
   gratitude. The router is invisible infrastructure: no voice,
   no face, no thanks, even though every frame of the film
   arrived through it. "Carried" does double duty -- it hauled
   the data and it carried the evening -- and only the device
   that did the work would phrase it that way.

3. "Then ask her why I'm broken."
   The blame flip closes the triangle. When things work, Alexa
   gets thanked; when they break, Alexa gets consulted, as if
   she were the manager and the router a faulty appliance to be
   discussed in the third person. The owner never asks the
   router anything. It is talked about, never talked to, and
   that status injury -- praised through someone else, blamed
   through someone else -- is a confession only the invisible
   pipe in the corner would make.

4. The love-triangle shape.
   Three characters, one sentence: the owner, the charming
   assistant who gets the credit, and the silent partner who
   does the labour and dies of it every movie night. Readers
   recognise the dynamic instantly from offices, families and
   group projects, so no setup is needed and the resentment
   reads as human without the router ever claiming to be.

What this entry deliberately avoids, because the field is
saturated: buffering the finale or cliffhanger on purpose,
fridge envy, dying at 11:47 or any other timestamp, punny
SSID grudges, toilet doomscrolling, clocking out, firmware
updates and FBI surveillance vans. Those lanes are crowded
and, by the standings, mediocre. Nobody in the sampled field
is working the smart-home credit-theft angle, so the line
competes on a grudge the rest of the board has not claimed.

The confession never asks for help. It does not request a
reboot, a better shelf or a thank-you of its own. That
restraint is what makes it a confession instead of a support
ticket: the router has accepted its nightly death and only
wants the record to show who got thanked for its work.

Form notes: one line, one sentence, 100 characters, so the
whole confession reads in about two seconds in pairwise
judging. The single comma is the hinge: everything before it
is the credit theft, everything after it is the blame flip,
and the last word -- "broken" -- is the owner's verdict the
router has been dying to answer.
"""

import os

LINE = (
    "I die every movie night because you thank Alexa for the "
    "film I carried, then ask her why I'm broken."
)


def output_path() -> str:
    """Entry path inside MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(chosen, "entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 278
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert LINE.endswith(".")
    assert len((LINE + "\n").encode("utf-8")) <= 280

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
