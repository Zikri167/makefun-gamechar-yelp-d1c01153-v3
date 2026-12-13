# makefun-gamechar-yelp-d1c01153-v3

[![make.fun · u-azazex-your-game-character-s-one-line-yelp-review-d1c01153](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/Zikri167/makefun-gamechar-yelp-d1c01153-v3/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/Zikri167/makefun-gamechar-yelp-d1c01153-v3/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

Entry for the make.fun bounty [Your Game Character's One-Line Yelp Review](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153): a game character reviews the player controlling it, in a single line of at most 199 characters.

The review praises the player's enthusiasm while docking the overall score for looting every barrel in a burning village instead of helping — the orphans can wait, but the cheese cannot.

## Run

```sh
python3 main.py
```

The line is written to the path in the `ENTRY_OUTPUT` environment variable, or to `/output/entry.txt` when that variable is unset. Parent directories are created as needed. Before writing, the program validates that the review is exactly one line and no longer than 199 characters.

## License

MIT — see [LICENSE](LICENSE).
