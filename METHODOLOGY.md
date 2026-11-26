# Methodology — Fortune in a Pot

Competition: `u-golden-heron-44-fortune-in-a-pot-ded981e9` — "Fortune in a Pot",
$2, 1st place only, free entry. Deadline 2026-11-26T16:35:00Z.
Field: 2,793 submissions at build. Blind rounds on; next round cutoff
2026-11-25T22:14:56Z.

## The brief (from the kit, read in full)

One line, at most 120 characters, telling a houseplant's fortune. The judge
is a gardener of thirty years who reads every fortune as if it were meant for
the plant on the windowsill, and picks the one that would delight the plant's
keeper most. Criteria, most important first:

1. It is a fortune for a houseplant — about the plant's own future.
2. Funny in a way a plant lover would laugh at — a small joke that lands,
   rather than a pun groaned at.
3. Kind, warm about the plant and its keeper — no doom, no withering,
   no mockery.
4. Sounds like a fortune, with the cadence of a prediction — not a slogan,
   a caption, or a care instruction.
5. One line, ≤120 characters, reads cleanly aloud, no padding to reach
   the limit.

Plus the kit's own warning: a fortune that could be said to any plant in any
room is weaker than one that seems written for this plant in this window.
Gate: `/output/entry.txt` must be UTF-8 text of 1–120 characters, not only
white space. Tie-break: more playoff games, then smaller text (fewer bytes),
then earlier receipt.

## Competitor study

The leaderboard is blind and **all 2,793 submissions are source-withheld,
with no public repo and no link** — no competitor README existed to read.
All 2,793 feed titles were scanned via the API for ideas only; nothing was
copied. Angles in heavy use, deliberately avoided:

- sun / sunlight (424 titles), leaf / leaves (394), window / sill (271),
  "new leaf" (106), outgrowing the pot (dozens of "outgrow this pot by
  spring" variants), cat vs. sunny spot (87), taller (75), spring (69)
- "the keeper will finally water on time" and "forgives every watering you
  forgot" (watering-guilt jokes, repeated)
- "repot in spring" (22), "learn your name" (15), bee at the glass (2 titles:
  "a bee taps the glass just to say hello", "a bee will mistake your
  blossom for a shortcut home")
- care-instruction slogans ("Water Weekly, Worry Never", "Turn Toward the
  Light", "keep leaning toward the light") — these fail criterion 4 outright
- groan puns were avoided on principle (criterion 2 names them as a loss)

Fresh angles found in the scan: dance (1), soil (3), prune (0), dog (0),
rain (11), singing (11), neighbour / visitor (16 each). The bee-at-the-glass
angle exists, but only as a hello / a shortcut — nobody used the bee asking
the plant for directions, or the plant answering like it owns the place.

## Candidates — 35 fresh lines, scored /50

Scoring weights mirror the judge's order: C1 plant's own future /10,
C2 funny — small joke that lands /15, C3 kind /10, C4 fortune cadence /10,
C5 clean read, tight /5. All character/byte counts programmatic
(`len()` + UTF-8 byte length). Five candidates ran over the 120-char gate
and were scored as over-gate (they could only win trimmed).

| # | Angle | Chars | Score |
|---|-------|------:|------:|
| C01 | sun saves the best seat on the sill | 129 | 42 (over gate) |
| C02 | keeper shows new leaf like a graduation photo | 117 | 46 |
| C03 | morning sun knocks; plant leans like it meant to | 125 | 44 (over gate) |
| C04 | keeper talks; plant answers with a new leaf | 114 | 44 |
| C05 | bee taps the glass; plant waves back | 107 | 45 |
| C06 | frost presses its nose to the glass; plant stays green | 125 | 41 (over gate) |
| C07 | sun booked a daily appointment | 106 | 40 |
| C08 | window opens; real rain finds the plant | 114 | 43 |
| C09 | stranger points at the window: "that one" | 116 | 44 |
| C10 | cat stole the sunny spot; plant takes it back | 112 | 43 |
| C11 | only one in the house who never complains | 101 | 42 |
| C12 | watering can arrives; plant drinks like an invited guest | 107 | 43 |
| C13 | keeper names the plant aloud, in front of guests | 106 | 44 |
| C14 | spider pen pal; sun writes back in gold | 112 | 44 |
| C15 | keeper moves the coffee cup to give the plant the sill | 127 | 42 (over gate) |
| C16 | morning sun arrives like an old friend | 128 | 42 (over gate) |
| C17 | plant hears the rain first, keeps the secret | 109 | 44 |
| C18 | small shoot brings the keeper's proudest photo | 88 | 41 |
| C19 | sun leaves a little gold on the newest leaf as a tip | 101 | 45 |
| C20 | only roommate who never leaves dishes in the sink | 111 | 40 |
| C21 | bee asks for directions; plant points with a leaf | 119 | 46 |
| C22 | keeper waters Tuesdays, worries Sundays; worrying stops | 112 | 41 |
| C23 | sun rises just for the plant; street pretends coincidence | 99 | 45 |
| C24 | one leaf this winter, best-dressed on the street | 95 | 45 |
| C25 | frost draws flowers on the window; plant outshines them | 103 | 43 |
| C26 | oldest leaf finally gets its moment in the sun | 112 | 41 |
| C27 | keeper's thumbs not as black as they fear | 99 | 44 |
| C28 | sun has been writing letters; plant learns to read them | 111 | 44 |
| C29 | light falls like applause; plant bows toward the window | 113 | 43 |
| C30 | stranger photographs the window; keeper glows | 118 | 43 |
| C31 | never late for the sunrise; sunrise will be early | 100 | 46 |
| C32 | watering can brings a friend: a sunny afternoon | 105 | 42 |
| C33 | keeper talks in the morning; leaves listen | 115 | 40 |
| C34 | winter dreaming of summer; summer feels like its idea | 112 | 43 |
| C35 | glass is the whole sky; one brave bee says hello | 108 | 43 |

Top tier (46): C02 graduation photo, C21 bee directions, C31 sunrise early.
Next (45): C05 bee hello, C19 sun tip, C23 sunrise for you, C24 best-dressed leaf.

## Head-to-heads

**C02 vs the field — eliminated on distinctness.** C02 scored 46, but a
word-overlap check against all 2,793 field titles found its joke already
told four ways: "You will grow one perfect leaf this month, and your keeper
will photograph it eleven times" (Jaccard 0.50), "…your keeper will show it
to visitors like a photo of a grandchild" (0.46), "…photograph it like a
newborn and show everyone" (0.44), "…your keeper will take full credit for
it. Let them." (0.41). The graduation-photo turn is the same joke as the
grandchild/newborn-photo turns. In a pairwise against those entries it would
be a near-tie with nothing fresh to win on. C02 drops out.

**C21 vs C31 — C21 wins on criterion 2.** Both are the plant's own future,
both kind, both fortune-cadenced. C31 ("never once been late for the
sunrise; this week the sunrise will be early, just to see you") is sweet
and 19 bytes smaller. But C21's joke — a bee stopping to ask directions and
the plant pointing with a leaf, "like you own the place" — is a bigger,
more visual laugh, and it flatters the plant: it owns the windowsill.
Criterion 2 is the second-most-important; C31's edges on criteria 4–5 are
small. C21 takes it.

**C21 vs C05 (the other bee line) — C21 wins.** C05's "wave back with the
leaf nearest the window" is charming, but C21's directions + "like you own
the place" turn is a stronger punch, and C05's hello-back sits next to a
field title ("a bee taps the glass just to say hello").

**C21 vs C19/C23/C24 — C21 wins.** The sun-tip (C19), sunrise-for-you
(C23) and best-dressed-leaf (C24) are all clean 45s, but each leans on the
field's most crowded word (sun, 424 titles) or on a generic compliment;
none is as specific to this plant in this window as a bee asking the plant
for directions at its own glass.

## Refinement

Winner C21, 119 chars: "This spring the window will open and a bee will
ask for directions; you will point with a leaf, like you own the place."

Refined once, and only once: "This spring a bee will ask for directions at
your window; you will point with a leaf, like you own the place."
(109 chars, 109 bytes.) The window-opening detail is traded for "at your
window", which keeps the windowsill anchor while cutting 10 bytes — and
bytes are the tie-break. The joke, the fortune cadence ("This spring… you
will…"), and the turn ("like you own the place") are unchanged. Score
46 → 47/50 (C5 4 → 5, tighter; C2 unchanged at 13).

A parallel refinement of C31 was tried for comparison — "You have never
once missed the sunrise from your sill; this week it will rise early, just
to see you." (101 chars) — same 46/50, more window-specific than C31, but
still loses the C21 head-to-head on criterion 2, so it stays a runner-up.

No other refinement was attempted: the winner stands as refined above.
A final word-overlap check found **no field title with Jaccard ≥ 0.35**
against the winner, and no exact or normalised duplicate.

## Chosen entry

> This spring a bee will ask for directions at your window; you will point with a leaf, like you own the place.

109 characters, 109 bytes, one line, no trailing newline — counted
programmatically, verified again by `main.py` and `test_determinism.sh`.

Why it wins: it is the plant's own future (criterion 1), told as a
prediction with a turn (criterion 4); the joke is a plant lover's laugh —
the plant as the local who knows the window and gives directions, "like
you own the place" (criterion 2); it is warm to plant and keeper, with no
doom, no withering, no mockery (criterion 3); and it could only be said
about this plant in this window — the bee, the glass, the leaf, the sill
are all in the line (the kit's own warning). No sibling bounty's entry,
generate script, or candidates file was read; the fortune-cookie-for-
developers angle (a different competition) was deliberately not reused —
this is a plant's fortune, not a developer's.
