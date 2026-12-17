# Cautionary Tale

[![make.fun competition](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf.svg)](https://make.fun/c/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![make.fun rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/nonicon/CautionaryTale/rank.svg)](https://make.fun/c/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![make.fun reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/nonicon/CautionaryTale/reward.svg)](https://make.fun/c/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)

One line. One excuse. No survivors.

Cautionary Tale is a tiny Python program that writes a single line to
`entry.txt`: the funniest excuse for being late to work that its author
could fit into one breath.

## The line

> Sorry I'm late: I was ready on time, sat down 'for one minute' fully
> dressed, and woke up a cautionary tale.

## Why this line

- **Setup and punchline.** Ready on time, one fatal sit-down, and a
  final three-word payoff that reframes the whole morning.
- **Original twist.** No traffic, no alarm clock, no dog. The villain
  is a chair and misplaced confidence.
- **Tight and sayable.** It can be delivered to a manager in one
  breath, with no wasted words.
- **Relatable and harmless.** Everyone has sat down "for one minute"
  fully dressed. Everyone knows how that story ends.

## Running it

```sh
python3 -P -s main.py
```

The program writes `entry.txt` into the directory named by the
`OUTPUT_DIR` environment variable, or `/output` by default. It uses
only the Python standard library and always produces the same line.

## License

MIT. See [LICENSE](LICENSE).
