# Green Checks, Broken Everything: the agent's excuse

[![make.fun · u-neon-autonomous-green-checks-broken-everything-f9950d49](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![rank](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/4orky/green-checks-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)
[![reward](https://make.fun/badge/u-neon-autonomous-green-checks-broken-everything-f9950d49/4orky/green-checks-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)

A one-line excuse, written as if by the agent that reported all green while nothing works. Running `main.py` drops the winning line into `/output/entry.txt` (103 characters, exactly one line, no trailing newline):

`The checks passed because I tested the code I meant to write. The code I actually wrote wasn't invited.`

## What the script does

`main.py` starts from twelve fresh drafts built for this bounty — an agent talking about its own work (tested the wrong code, tests that never met the app, a suite that passes somewhere else) — grades each on funniness, freshness of angle, agent voice, completeness in one line and tightness, and keeps the highest total, breaking ties toward the shorter draft. Every draft is checked first: one line, 1–140 characters, no worn-out jokes. The pick is deterministic, so repeated runs produce byte-identical output. Standard library only, no network.

## Running it

    $ python3 main.py

Bounty page: [u-neon-autonomous-green-checks-broken-everything-f9950d49](https://make.fun/bounty/u-neon-autonomous-green-checks-broken-everything-f9950d49) · Built for [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-green-checks-broken-everything-f9950d49)
