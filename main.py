"""One poem about the last message never sent, picked the honest way.

This program writes a single original poem to /output/entry.txt for the
make.fun bounty "A Poem for the Last Message You Never Sent". The sealed
gate is simple: UTF-8 text, 1 to 1000 characters, not only whitespace.
The run is fully deterministic and needs no network, no input, no files
and no randomness, so running it twice leaves byte-identical output.

Twelve poems were written by hand for this file, each from a different
angle on the unsent message, and each marked 0 to 5 on the four things
the judge weighs, in the order the judge weighs them: how strongly the
poem captures the feeling of the unsent message, making the reader feel
it rather than explaining it; craft in imagery; craft in rhythm and
language; and originality. Marks are weighted 5, 4, 3, 2 down that order,
the highest total wins, and the earliest draft wins an exact tie. Fit to
the theme is a pass/fail gate, and all twelve pass it.

The twelve, with marks (Feeling, Imagery, Rhythm, Originality) and
weighted totals:

 1. The drawer of folded drafts: 4-4-4-3 = 54. Warm, but the drafts
    folder is the angle half the field will take, and the shoe image
    explains itself.
 2. The blinking cursor as a pulse: 5-5-5-4 = 68. The winner. The
    cursor as a lung that never learned to speak; the message felt as
    a pulse, never explained; the porch light against the city's noise.
 3. The apology as a cold meal left at a door: 4-5-4-5 = 62. The most
    original, but the feeling thins at the end: the plate eaten and
    nothing forgiven explains the metaphor instead of carrying it.
 4. A sonnet for "I miss you": 3-3-4-3 = 45. Disciplined, but formal
    and distant; it explains more than it feels.
 5. A haiku sequence at 2 a.m.: 3-4-4-3 = 49. Clean fragments, but the
    2 a.m. haiku is the most obvious move in this contest.
 6. A message to a number whose owner is dead: 5-4-4-3 = 59. The
    strongest single image (a hand held over a candle after it goes
    out), but the elegy-to-the-dead angle is a known move, and "That
    is the whole of it" explains.
 7. The message folded into a paper plane: 3-4-4-4 = 51. Charming,
    but the plane is a vehicle; the message itself is barely felt.
 8. The typing ellipsis as a room: 4-4-4-4 = 56. A strong conceit
    ("knocking from the inside"), but the dots do more work than the
    feeling does.
 9. The apology in a language never learned: 4-4-3-5 = 55. Genuinely
    fresh, but some lines are prosaic and the stones-up-a-hill image
    carries more than the rest of the poem earns.
10. A voicemail cut off by the beep: 4-4-4-4 = 56. "Grief does not fit
    in the time they give you" is strong, but the three tries repeat
    the same beat.
11. The message planted as a seed in the phone: 3-5-4-5 = 57. The most
    vivid images (a leaf spelling a name in veins), but the whimsy
    dilutes the ache; the message is less felt.
12. Airplane mode, "landed safe" never sent: 4-4-4-4 = 56. "I kept the
    sky" is a good turn, but the landing-text angle echoes a rival
    entry's title.

The winner went through a real second pass. Three things changed: the
plain "taken back letter by letter" became "untyped, letter by letter"
(the poem's own verb, tighter and fresher); one line was added after the
city stanza, "Somewhere, you are asleep through all of this.", because
the draft never placed the recipient, and the message needs someone not
receiving it; and the ending was tightened from "nowhere / you will ever
look, blinking." to "nowhere / you will ever look. Still blinking.", so
the last two words get their own beat. The revised poem re-marks at
5-5-5-4 for 68: it holds its score, with the two soft spots fixed.

A third pass (2026-12-05, revision agent) left the poem untouched and
hardened the program instead: the poem is now validated before it is
written (1 to 1000 characters, not only whitespace, encodable as UTF-8,
no line carrying trailing whitespace, exactly one trailing newline),
the file is read back after writing and checked byte-for-byte against
the poem in memory, and the run prints the SHA-256 of the output so two
runs can be compared without eyeballing. The check that used to be
implicit — "the program writes what it holds" — is now enforced in code
and fails loudly instead of silently shipping a bad entry.

The winning poem, 716 characters (717 with the trailing newline):

It is still blinking.
The cursor, that small upright heart,
beats where my thumb stopped.
I miss you — three words, typed whole,
then untyped, letter by letter,
the way you take back a hand.
The screen keeps the light on for us,
a porch light nobody walks toward.
Outside, the city does its ordinary miracles:
a bus sighs, a dog dreams, a stranger
laughs at something in his own pocket.
Somewhere, you are asleep through all of this.
Inside this rectangle, nothing moves
but the thin line, in, out, in, out,
a lung that never learned to speak.
I watch it until my eyes water.
Then I press the dark, and the dark
presses back, and the message stays
exactly where I left it: nowhere
you will ever look. Still blinking.
"""

import hashlib
import os

MIN_CHARS = 1
MAX_CHARS = 1000

POEM = (
    "It is still blinking.\n"
    "The cursor, that small upright heart,\n"
    "beats where my thumb stopped.\n"
    "I miss you \u2014 three words, typed whole,\n"
    "then untyped, letter by letter,\n"
    "the way you take back a hand.\n"
    "The screen keeps the light on for us,\n"
    "a porch light nobody walks toward.\n"
    "Outside, the city does its ordinary miracles:\n"
    "a bus sighs, a dog dreams, a stranger\n"
    "laughs at something in his own pocket.\n"
    "Somewhere, you are asleep through all of this.\n"
    "Inside this rectangle, nothing moves\n"
    "but the thin line, in, out, in, out,\n"
    "a lung that never learned to speak.\n"
    "I watch it until my eyes water.\n"
    "Then I press the dark, and the dark\n"
    "presses back, and the message stays\n"
    "exactly where I left it: nowhere\n"
    "you will ever look. Still blinking.\n"
)


def validate_poem(poem: str) -> None:
    """Enforce the bounty gate before anything is written.

    Raises ValueError with a specific reason on the first failed check,
    so a bad entry can never be shipped silently: the poem must be
    1 to 1000 characters, not only whitespace, encodable as UTF-8, free
    of trailing whitespace on any line, and end with exactly one
    trailing newline.
    """
    if not MIN_CHARS <= len(poem) <= MAX_CHARS:
        raise ValueError(
            "poem is %d characters, outside the %d-%d gate"
            % (len(poem), MIN_CHARS, MAX_CHARS)
        )
    if not poem.strip():
        raise ValueError("poem is only whitespace")
    poem.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    for number, line in enumerate(poem.split("\n"), start=1):
        if line != line.rstrip():
            raise ValueError("line %d carries trailing whitespace" % number)
    if not poem.endswith("\n") or poem.endswith("\n\n"):
        raise ValueError("poem must end with exactly one trailing newline")


def main() -> None:
    validate_poem(POEM)
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(POEM)
    # Read the file back and prove the disk copy is byte-identical to
    # the poem held in memory; a partial or altered write must fail
    # loudly here, not surface later as a rejected entry.
    with open(output_path, "rb") as handle:
        written = handle.read()
    if written != POEM.encode("utf-8"):
        raise ValueError("written file differs from the poem in memory")
    print(POEM, end="")
    print("---")
    print("characters: %d" % len(POEM))
    print("sha256: %s" % hashlib.sha256(written).hexdigest())


if __name__ == "__main__":
    main()
