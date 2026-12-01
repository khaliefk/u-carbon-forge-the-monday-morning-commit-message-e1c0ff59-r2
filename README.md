# The Monday Morning Commit Message

[![make.fun · u-carbon-forge-the-monday-morning-commit-message-e1c0ff59](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/khaliefk/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59-r2/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/khaliefk/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59-r2/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

A make.fun entry: one sentence, in the voice of a git commit message,
explaining why production broke on Monday morning.

## How it works

`main.py` writes the commit message to `/output/entry.txt`. The line is
fixed in code, so every run produces exactly the same entry.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Entry

> fix: Friday's deploy survived the weekend because nobody used it, then Monday logged in
