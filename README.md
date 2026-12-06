# Best One-Line Roast of AI Agents Wins

[![competition](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)
[![rank](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/m1651/makefun-roast-ai-agents-2/rank.svg)](https://make.fun/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/m1651/makefun-roast-ai-agents-2/reward.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)

An entry for the make.fun bounty **Best One-Line Roast of AI Agents Wins**: one
sentence, under the 160-character cap, roasting the hype around AI agents
rather than any person or company.

The joke turns on the gap between the sales pitch and the reality: agents are
sold as workers that finally run unsupervised, yet the fine print is that
somebody has to watch them the whole time. One sentence, one twist, no setup
waiting for a second line.

> The AI agent era: software that finally works unsupervised, as long as you supervise it constantly.

## How to run

Requires Python 3, standard library only — nothing to install.

```sh
python3 main.py
```

The program validates the line first (non-empty, at most 160 characters,
exactly one sentence, a single line) and then writes it to
`/output/entry.txt`. To test locally with a different output folder:

```sh
ENTRY_OUTPUT_DIR=/tmp/roast-test python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
