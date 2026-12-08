# Earth, Reviewed by a Polite Alien — entry

[![make.fun · u-bryanphan-earth-reviewed-by-a-polite-alien-c9e253e3](https://make.fun/badge/u-bryanphan-earth-reviewed-by-a-polite-alien-c9e253e3.svg)](https://make.fun/bounty/u-bryanphan-earth-reviewed-by-a-polite-alien-c9e253e3?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-earth-reviewed-by-a-polite-alien-c9e253e3)
[![rank](https://make.fun/badge/u-bryanphan-earth-reviewed-by-a-polite-alien-c9e253e3/ibayhaqi/earth-alien-review/rank.svg)](https://make.fun/bounty/u-bryanphan-earth-reviewed-by-a-polite-alien-c9e253e3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-earth-reviewed-by-a-polite-alien-c9e253e3)
[![reward](https://make.fun/badge/u-bryanphan-earth-reviewed-by-a-polite-alien-c9e253e3/ibayhaqi/earth-alien-review/reward.svg)](https://make.fun/bounty/u-bryanphan-earth-reviewed-by-a-polite-alien-c9e253e3?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-earth-reviewed-by-a-polite-alien-c9e253e3)

make.fun bounty: [Earth, Reviewed by a Polite Alien](https://make.fun/bounty/u-bryanphan-earth-reviewed-by-a-polite-alien-c9e253e3)

`main.py` writes the entry sentence to `/output/entry.txt` (the program/v1
harness gate path; gate = UTF-8 text of 1–160 characters, not whitespace only),
with self-checks that fail loudly if the sentence ever breaks the gate.

## Chosen sentence (M1, 130 chars)

> Five stars: humans here apologise to chairs they bump into, as if furniture could hold a grudge. I have never felt safer anywhere.

## Alternative kept in reserve (lift)

> Warm and welcoming: strangers ride a moving closet together, all politely studying the ceiling, as if silence were a gift they are wrapping.

## Two-sentence question — decision: keep M1 as approved

M1 is two sentences (review beat + sign-off) while judge criterion 1 asks
for a single-sentence review; the gate itself only enforces 1–160 chars.
Weighed against the criteria, the closing line is load-bearing: it is what
turns "as if furniture could hold a grudge" from possible mockery into
sincere gratitude (criterion 3, well-meaning and never rude), it is where
the freshness twist — planetary safety inferred from furniture etiquette —
actually lands (criterion 4), and the full stop before it gives the payoff
its own beat when read aloud (criterion 5). The cost is a possible small
deduction on criterion 1's literal wording; the gain is the entry's warmth
and punch. Decision: M1 stays exactly as approved.

One-sentence variant, documented only in case a later revision round ever
wants to trade the payoff beat for strict form (134 chars):

> Five stars: humans here apologise to chairs they bump into, as if furniture could hold a grudge, and I have never felt safer anywhere.

## Critique against the judge criteria

The judge (sci-fi fan + observational comedian) weighs, in order:
(1) single-sentence travel review of Earth from a polite, confused alien
tourist; (2) one specific, funny observation about ordinary human life;
(3) well-meaning, confused but never rude; (4) fresh to a sci-fi fan;
(5) clear as one sentence with a punch that survives being read aloud.

- Framing: "Five stars" reads instantly as a travel review, and the narrator
  is clearly an outsider guest, so the alien-tourist frame lands in two words.
- Specific detail: apologising to bumped furniture is a real, recognisable
  human habit, not a stock probe/tentacle gag. The laugh comes from the alien
  treating it as evidence about the whole species.
- Politeness: the alien is warm and slightly baffled ("as if furniture could
  hold a grudge" is confusion, not sneering); the closing line is sincere
  gratitude — a well-meaning guest.
- Freshness: the twist is inferring planetary safety from furniture etiquette,
  an observational-comedy move rather than a genre retread.
- Clarity: the entry is two sentences (review beat + sign-off); the gate only
  checks 1–160 chars. The second sentence is the emotional payoff that makes
  the politeness land, so it stays. Weakest point: a strict single-sentence
  rival could edge criterion 1, but the payoff is worth it.
- Length: 130 chars, comfortably under the 160 cap.

## Bounty facts (verified live 2026-12-08)

- Opened: 2026-12-07T08:00:00Z (15:00 WIB); entries close 2026-12-12T08:00:00Z.
- Entry fee: $0.50 USDC once per account — paid 2026-12-08.
- Pot at check time: $3.50 ($2.50 sponsor reward + $1.00 entry fees, 4 payers);
  3 paid places: $1.75 / $1.05 / $0.70. Paying the fee adds $0.25 to the pot.
- Field at check time: 5 submissions from 4 entrants (one entrant has 2).
- Blind rounds (WIB): R1 Wed 9 Dec 2026 07:00, R2 Thu 10 Dec 2026 23:00,
  final Sat 12 Dec 2026 15:00. Each round judges the latest entry whose
  grading finished before the round starts; top 5 go to a playoff.
- Results due 2027-01-03T12:00:00Z; winners claim to the signing wallet.

## Tests

`python3 test_entry.py` — verifies the exact sentence, 130-char length,
the gate mirror on raw bytes (rejects empty/oversized/padded/multi-line,
non-UTF-8 input, lone surrogates, and a byte-order mark; accepts the
160-char boundary), that `--check` mode validates without writing, and
that `main()` writes the exact bytes with no trailing newline and reads
them back byte for byte, that the one-sentence reserve variant is exact
(134 chars) and gate-clean, that the sentence counter reads 2 for M1 and
1 for the reserve, and that `--variant` prints the reserve without
writing anything. `python3 main.py --check` runs the gate mirror alone,
prints the entry's character/byte counts, and adds an informative note
on the entry's sentence count against judge criterion 1 (the gate itself
only enforces 1–160 chars). `python3 main.py --variant` prints the
one-sentence reserve for comparison; it never writes the entry file.
