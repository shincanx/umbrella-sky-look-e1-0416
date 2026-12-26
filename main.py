"""Umbrella excuse, entry one: the insurance-photo angle.

Six hand-written drafts were weighed manually against the judge's
published taste: a shameless excuse spoken by the umbrella itself,
almost reasonable for half a second, grounded in one specific
everyday detail, with the punchline landing inside a single line
of at most two hundred characters.

Draft one blamed the sky for finally looking at the umbrella's
side of the rain and seeing ribs it had been billing for. Draft
two claimed the policy covered drizzle only and called the storm
a pre-existing condition named weather. Draft three said the
umbrella turned inside out to show the sky its lining, since the
sky plainly thought it was enjoying itself. Draft four framed
the flip as a visual claim, ribs out and lining up, so the sky
could inspect the damage. Draft five had the umbrella looking up
to ask whether any of this was covered. Draft six called the
whole soggy pose an insurance photograph taken in a puddle,
proving the gust started it.

The strongest mechanism merges drafts four and six: denial
first ("I didn't snap"), then the absurdly bureaucratic reason
for flipping inside out, then the sky as the claims adjuster who
demands photographic proof, and finally the concrete cost, a
soaked morning meeting, which is the detail every commuter has
lived. The umbrella sounds shameless because it treats its own
collapse as paperwork, yet almost reasonable because anyone who
has fought an insurer knows the photo really is the whole game.
No title, no list, no second sentence: just the excuse, spoken
by the ribs themselves, ending where the laugh ends.
"""

import os
from pathlib import Path

# Revision after the first run: swapped the explanatory "because"
# clause for a dash so the sky-as-adjuster reveal lands faster,
# and "would cover" makes the insurer's reluctance the punchline.
ENTRY = (
    "I didn't snap, I flipped inside out for the insurance photo — "
    "the sky needed proof of my bent ribs before it would cover "
    "your soaked 9am meeting."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
