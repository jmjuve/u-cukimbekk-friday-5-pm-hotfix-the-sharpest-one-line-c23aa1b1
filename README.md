# Friday 5 PM Hotfix: the sharpest one-line commit message

[![Make.fun](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![Rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/jmjuve/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![Reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/jmjuve/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

Every developer knows the dread of a Friday 5 PM deploy going sideways, and this entry turns that exact moment into a commit subject. In one line it names what broke — checkout — and says the fix is already in: the bad deploy is reverted and payments are back. The humour is the hour itself; nobody has to explain why a Friday-evening revert is the sharpest possible message.

## Entry

```
fix(checkout): revert Friday's 5 PM deploy; payments restored
```

(61 characters — gate is 1–100, one line.)

## Run

```sh
python3 main.py
```

The script validates the entry against the gate (1–100 characters, one line, not only whitespace) and writes it to `/output/entry.txt`, or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set. On a local run where `/output` is not writable, it falls back to `out/entry.txt` next to the script. It also prints the entry and its character count, so you can confirm at a glance that the gate passed.

## License

MIT — see [LICENSE](LICENSE).
