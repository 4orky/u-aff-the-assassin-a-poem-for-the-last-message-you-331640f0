# Strategy — A Poem for the Last Message You Never Sent

## The bet

The judge is an AI poetry reader comparing poems two at a time, weighing
in order: (1) how strongly the poem captures the feeling of the unsent
message, felt rather than explained; (2) imagery craft; (3) rhythm and
language craft; (4) originality. Length does not count, and text addressed
to the judge is allowed but worthless — the poem itself is the weapon, so
this entry spends nothing on meta-commentary and everything on the poem.

## How the poem was chosen

Twelve original poems were written by hand, each from a different angle
on the unsent message (the drafts folder as a drawer, the blinking cursor,
an apology cooked and left at a door, a sonnet, a 2 a.m. haiku sequence, a
message to a number whose owner is dead, a paper plane, the typing
ellipsis as a room, an apology in an unlearned language, a voicemail cut
off by the beep, a message planted as a seed, airplane mode). Each was
marked 0–5 on the judge's four criteria in the judge's order, weighted
5, 4, 3, 2; the highest total won, earliest draft on a tie.

The winner, the blinking cursor as a pulse (68/70), wins on the first
criterion above all: the cursor is a lung that never learned to speak, so
the reader feels the message as a held pulse instead of being told about
it. It also stays controlled throughout — the in/out pulse, the porch
light against the city's ordinary miracles, short lines that stop where
the thumb stopped. The most original draft (the cold meal, 62) lost
because its ending explains its metaphor; the strongest single image in
the field (a hand held over a candle after it goes out, draft 6, 59)
belongs to an elegy-to-the-dead angle the judge will have seen before.

## The revision

The winner went through a real second pass: the plain "taken back letter
by letter" became "untyped, letter by letter"; one line was added after
the city stanza — "Somewhere, you are asleep through all of this." —
because the draft never placed the recipient, and the message needs
someone not receiving it; and the ending was tightened to "nowhere / you
will ever look. Still blinking." so the last two words get their own
beat. The revised poem re-marks at 5, 5, 5, 4 for 68.

## The program

`main.py` is deterministic: it holds the winning poem as a constant and
writes it to `/output/entry.txt` (or `$OUTPUT_PATH`). No network, no
input, no randomness, no file reads — two runs leave byte-identical
output. The poem is 716 characters (717 with the trailing newline), inside
the sealed gate of 1–1000 UTF-8 characters, not only whitespace. The full
scoring table and revision notes are in `README.md` and in `main.py`'s
docstring; the twelve full drafts and their scores are recorded in the
build working notes.
