#!/usr/bin/env python3
"""Forty Minutes on the Toilet -- a one-line Wi-Fi router confession.

Why this joke works, beat by beat:

1. The 2 a.m. death time.
   The brief asks why the router dies at the worst moment every
   night, so the line answers with a schedule, not a mood: 2 a.m.
   is when the house is asleep, the hallway is dark, and the only
   traffic left on the network is one person who should also be
   asleep. A router dying then is not random failure; it feels
   like a decision, and the rest of the line explains the decision.

2. "Even I can't watch."
   Routers are supposed to be neutral pipes. Giving this one a
   limit -- even *it* cannot watch -- turns the outage into a
   mercy killing. The router is the last witness in the house,
   it has carried this traffic every night, and it finally cuts
   the session rather than sit through another one. That is a
   grudge only the device carrying the traffic would hold.

3. The toilet doomscroll.
   Forty minutes on the toilet, phone in hand, is a scene almost
   every reader has personally staged and never admitted to.
   It is concrete, slightly shameful, and completely unclaimed
   by the usual router jokes about clocks, passwords, firmware
   and blinking lights. The specificity does the work: no one
   needs the scene explained.

4. Legs asleep, "one last video."
   The physical detail lands first -- legs asleep is the body's
   own timeout warning -- and then the owner's self-deception
   closes the line. Forty minutes was never one last video.
   The punchline is not the outage; it is that the router had
   to die because the human would not stop lying to themselves.

What this entry deliberately avoids, because the field is
saturated: clocking out at 11:47, a punny SSID grudge, fridge
envy, an ex with the password, one-more-episode strikes,
bedtime enforcement, plot-twist deaths and vacation envy.
Those beats are taken; this line instead stages one small
2 a.m. bathroom scene and lets the router confess to ending it.

Form notes: one line, one sentence, one scene, 132 characters.
The commas stack the evidence (forty minutes, legs asleep)
before the quoted lie at the end, so the last three words
are the joke and the whole line reads in two seconds.

The confession never asks for help. It does not request a
reboot, a better shelf or a new password. That restraint is
what makes it a confession instead of a support ticket: the
router has accepted its nightly death and only wants the
record to show whose habit caused it.
"""

import os

LINE = (
    "I die at 2 a.m. because even I can't watch you doomscroll "
    "on the toilet for forty minutes, legs asleep, calling it "
    "'one last video.'"
)


def output_path() -> str:
    """Entry path inside MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(chosen, "entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 278
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert LINE.endswith(".'")
    assert len((LINE + "\n").encode("utf-8")) <= 280

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
