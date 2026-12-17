#!/usr/bin/env python3
"""The Fridge Gets Better Signal -- a one-line Wi-Fi router confession.

Why this joke works, beat by beat:

1. The 11:58 specificity.
   A vague "I die at night" is a mood; 11:58 is a schedule. The router
   is not failing randomly, it has a nightly appointment two minutes
   before midnight, which is exactly how flaky home hardware feels:
   precise enough to ruin a call, arbitrary enough to feel personal.
   The near-midnight timing also quietly borrows the gravity of a
   deathbed confession without ever claiming the full drama of 12:00.

2. The punny SSID grudge.
   "Pretty Fly for a Wi-Fi" is the kind of joke name every household
   sets once and then has to read aloud to guests for years. Giving
   the router a grudge about its own name turns a setup-screen gag
   into a character trait: it was branded as a punchline, and it has
   been keeping receipts ever since. The name is also instantly
   visual -- everyone has seen that network in a scan list.

3. The shoe-closet exile explaining the weak signal.
   Routers live where aesthetics put them, not where physics wants
   them. Exile to the shoe closet is a concrete, slightly humiliating
   location: low, enclosed, surrounded by footwear, far from every
   room that matters. That single image explains the weak signal
   better than any talk of bands or antennas, and it assigns blame
   to the owner, which is the confession's whole engine.

4. The fridge envy deadpan closer.
   Ending on the fridge getting better signal is a status injury,
   not a technical one. The fridge does not browse, stream, or ask
   for anything; it just sits there, connected, winning. The router's
   betrayal is therefore comic rather than tragic: it is jealous of
   an appliance. "Still act betrayed" flips the accusation back onto
   the owner, so the last laugh lands on the human.

What this entry deliberately avoids, because the field is saturated:
lunch break at the reveal, a clocks-out-at-11:47 finale, a resignation
at eleven, blinking at the wall, and hiding behind the fish tank.
Those beats are fine, but they are taken; this line instead stacks a
name grudge, a bad placement decision, and appliance envy into one
sentence with a single causal chain: you named me, you exiled me, and
now you blame me for the signal you caused.

Form notes: one line, one sentence, three clauses, escalating from
identity to location to humiliation. The commas do the timing work
that line breaks would do in a longer piece.

One more consideration: the confession never asks for help. It does
not request a reboot, a better shelf, or a new name. That restraint
is what makes it a confession instead of a support ticket -- the
router has accepted its nightly death and only wants the record to
show whose fault the signal was.
"""

import os

LINE = "I die at 11:58 because you named me 'Pretty Fly for a Wi-Fi', exiled me to the shoe closet, and still act betrayed when the fridge gets better signal."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 278
    assert "\n" not in LINE
    assert LINE == LINE.strip()
    assert LINE.count(".") == 1 and LINE.endswith(".")
    assert len((LINE + "\n").encode("utf-8")) <= 280

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
