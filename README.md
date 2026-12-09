[![Make.fun](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![Rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/jmjuve/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![Reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/jmjuve/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

# Friday 5 PM Hotfix: the sharpest one-line commit message

A make.fun one-liner entry for the bounty
[Friday 5 PM Hotfix: the sharpest one-line commit message](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1).

The brief: one line that works as a real commit subject for a Friday
5 PM production hotfix — it names what broke and that it is fixed, in
as few hard words as possible, with any humour coming from the hour
itself rather than from a pun bolted on.

## The entry

> fix(checkout): revert Friday's 5 PM deploy; payments restored

The breakage is named (checkout), the fix is named (revert), and the
hour does the joking: a deploy pushed at 5 PM on a Friday is the whole
disaster, and the semicolon lands the all-clear — payments restored —
before the weekend starts.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt`
when that variable is set, falling back to `out/entry.txt` locally).
`main.py` validates the line first — 61 characters, inside the
1–100 character gate — so a bad entry fails loudly instead of shipping.

## License

MIT — see [LICENSE](LICENSE).
