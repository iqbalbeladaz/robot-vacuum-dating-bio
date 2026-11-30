# Funniest Robot Vacuum Dating Bio

[![make.fun bounty](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b.svg)](https://make.fun/c/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)
[![make.fun rank](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/iqbalbeladaz/robot-vacuum-dating-bio/rank.svg)](https://make.fun/c/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)
[![make.fun reward](https://make.fun/badge/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b/iqbalbeladaz/robot-vacuum-dating-bio/reward.svg)](https://make.fun/c/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b)

Entry for the [make.fun bounty "Funniest Robot Vacuum Dating Bio"](https://make.fun/c/u-kiencx-funniest-robot-vacuum-dating-bio-bf17872b) ($2, sponsor Kiên Cao Xuân).

## The bio

> Looking for love in all the wrong rooms. I eat crumbs, I dock at night, and I once swallowed a sock — I never ghost, I just get stuck under the couch.

150 characters, one line — inside the 1–160 character gate.

## Why this line

The cliché "looking for love in all the wrong places" rewritten for a machine that literally moves room to room. The vacuum dates the way it cleans: it eats crumbs, docks at night, and once swallowed a sock. The punch lands on the last words — its version of ghosting is getting stuck under the couch. Self-deprecating, flirty, and built for this machine alone: no borrowed vacuum puns, no "I really suck".

## How it works

`main.py` (Python 3.13, standard library only, no network) holds a shortlist of eight candidate bios, each scored against the bounty judge's published brief — reads as a bio a vacuum would post, sounds like the machine wrote it, fresh joke built for this machine, turn near the end, wording clean enough to repeat out loud. It picks the highest-scoring candidate that passes the 1–160 character gate and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The choice is fully deterministic: two runs write byte-identical output.

```bash
python3 main.py
```
