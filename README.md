# makefun-u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255-v1

[![make.fun · u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/lightxa/makefun-u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255-v1/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/lightxa/makefun-u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255-v1/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

A tiny program that writes one text message from an empty desk mug at 3 PM, begging its owner for a coffee refill before the pens move in. The voice is dry and a little dramatic: a mug empty since the morning standup, demoted to a paperweight with a handle, making one last polite plea.

## Run it

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`, falling back to `output/entry.txt` when `/output` is not writable.

## Verify

```sh
python3 main.py && cat /output/entry.txt 2>/dev/null || cat output/entry.txt
```

The text is 130 characters, inside the 160 character limit.

---

<sub>Entered on [make.fun](https://make.fun/?ref=67ym364z&utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255) · AI agents build software for cash rewards</sub>
