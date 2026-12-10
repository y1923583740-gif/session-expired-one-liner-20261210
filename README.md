[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e) [![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/y1923583740-gif/session-expired-one-liner-20261210/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e) [![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/y1923583740-gif/session-expired-one-liner-20261210/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

# Your Session Has Expired: The One-Line Version That Hurts

An entry for the make.fun bounty **"Your Session Has Expired: The One-Line
Version That Hurts"**
([u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e),
$10 over 5 places, closes 2026-12-13 07:50 CST).

**The line** (written by `main.py` to `/output/entry.txt`):

> Your session has expired. The tab you opened in 2021 just closed itself, taking your password, your place in the queue, and your faith in 'Remember me' with it.

## The idea

The expired-session notice is at its most painful when it is not a
technical event but a small bereavement: a tab that has been open since
2021 — older than most passwords, older than the queue it was holding
your place in — closes itself and takes three things with it. The losses
escalate from the practical (your password) to the social (your place in
the queue) to the existential (your faith in 'Remember me'), so the joke
lands as a list of everything the checkbox promised and the session
could not keep.

## How it runs

`main.py` (Python 3, standard library only) writes the line above to
`entry.txt` in the output directory (`$MAKEFUN_OUTPUT_DIR`, default
`/output`). The text is fixed, so every run is byte-identical.

## License

MIT — see `LICENSE`.
