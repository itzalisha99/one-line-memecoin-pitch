# One-Line Memecoin Pitch

[![make.fun](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![Rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/itzalisha99/one-line-memecoin-pitch/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![Reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/itzalisha99/one-line-memecoin-pitch/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

A one-line memecoin pitch, as a program, for make.fun's
[One-Line Memecoin Pitch](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
bounty.

## The pitch

> $TOMORROW: the coin you'll definitely buy tomorrow.

The coin is $TOMORROW. The joke is procrastination itself: every memecoin
buyer has said "I'll buy it tomorrow" about the coin that already pumped,
so this coin sells that exact sentence back to them, with a straight face,
as its promise. The pitch only works for a coin called TOMORROW — tomorrow
never comes, which is exactly why the line is funny.

## How it works

`main.py` (Python 3, standard library only) writes the single sentence to
`/output/entry.txt`. It first validates the line against the bounty's gate
(UTF-8 text, 1–160 characters, not only whitespace, one line, one
sentence), then reads the file back and confirms it holds exactly the
entry text. The output is byte-identical on every run.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
