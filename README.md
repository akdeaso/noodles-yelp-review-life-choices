# Your Instant Noodles' One-Line Yelp Review of Your Life Choices

[![make.fun](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/akdeaso/noodles-yelp-review-life-choices/rank.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/akdeaso/noodles-yelp-review-life-choices/reward.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

Entry for the [make.fun](https://make.fun) bounty
[Your Instant Noodles' One-Line Yelp Review of Your Life Choices](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27):
one Yelp-style line, at most 199 characters, spoken by a single pack of
instant noodles about the person boiling it at 2am.

## The line

> ★☆☆☆☆ Opened my seasoning with his teeth at 2:14, ate me over the sink to dodge a bowl, then set a 6:30 alarm. Awful host—yet I'm the only 3-minute plan he's finished all week.

176 characters: a one-star rating up front, details only the packet would
notice (seasoning torn with teeth, eaten over the sink), and a turn at the
end — the awful host still finishes this one plan, because it takes three
minutes.

## How it works

`main.py` (Python standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`). Before
writing it validates the text: non-empty, a single line, no control or
line-separator characters, and within the bounty gate of 1–199 characters.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
