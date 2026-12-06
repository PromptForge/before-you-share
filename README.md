<!-- SPDX-License-Identifier: Apache-2.0 -->
# Before You Share
## Reproduce the worked example

From this directory run `python3 demo.py --check`. The reference run used CPython 3.12.16 and only the standard library. No installation, accounts, remote inference, or data downloads are needed. The command prints a receipt for each recipient and exits with status zero on an exact match to the bundled reference. The reference describes a mathematical illustration with artificial numbers.

## What the receipt means

The chosen private fact is whether Wednesday had a flagged reading. The model gives equal probability to all 128 weekly histories. The observations are answers to fixed, publicly specified queries. Neither the decision to send an answer nor the writer's wording conveys an additional signal under this model. Recipient A receives a weekly count, a second count excluding Wednesday, then a repeat of the second count. Recipient B receives only the second count. Recipient C knows the Wednesday flag in advance.

For an independent check, 35 histories have three flags. Of these, 15 have a Wednesday flag. Among the 35 histories compatible with the weekly total, learning that exactly two flags occurred outside Wednesday leaves 15 histories, all with Wednesday flagged. A paraphrase removes no additional history. With the second count alone, 15 of 30 possible histories have a Wednesday flag. The probability changes by 4/7 at recipient A's second release and by zero for B's first release and C's two releases.

The demo enumerates a seven-day state space exactly. Its three fixed sentences are explicitly mapped to count constraints. The funded study would test language interpretation, temporal dependence, selection effects, and alternative recipient models. The demo supplies no performance estimate for those tasks. The private receipt includes the protected fact and transcript and is intended for local inspection.

## Licensing

Code and documentation: Apache-2.0. Generated reference data: CC0-1.0. Full licence texts are in LICENSES. This package was prepared with assistance from OpenAI ChatGPT/Codex.
