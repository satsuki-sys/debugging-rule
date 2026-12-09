# The One-Sentence Debugging Rule

[![make.fun · u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/satsuki-sys/debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/satsuki-sys/debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

One debugging rule, under 200 characters, for developers and AI coding
agents — entered in the
[make.fun](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
competition "The One-Sentence Debugging Rule".

## The rule

> When a step reports success, check the thing it was supposed to change actually changed — silent failures hide behind green checks, and one assert catches them.

The trap it names: the silent failure — a step that reports success while
changing nothing. The move: verify the promised effect actually happened
before moving on. One assert catches it.

## How it works

`main.py` (Python 3, standard library only) writes the rule to
`/output/entry.txt`.
