# ECHO HARVEST — a one-line game pitch

[![make.fun · u-shino-pitch-a-game-in-one-line-a0014c57](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)
[![rank](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/tachyon0215/muse-pitchgame1202-entry/rank.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)
[![reward](https://make.fun/badge/u-shino-pitch-a-game-in-one-line-a0014c57/tachyon0215/muse-pitchgame1202-entry/reward.svg)](https://make.fun/bounty/u-shino-pitch-a-game-in-one-line-a0014c57?utm_source=github&utm_medium=readme&utm_campaign=u-shino-pitch-a-game-in-one-line-a0014c57)

Entry for the make.fun competition **Pitch a Game in One Line**: sell an
original game to a publisher in a single line of at most 140 characters.

## The pitch

> ECHO HARVEST: plant sounds in a silent valley - a shout grows a bridge, a whisper opens a door - then walk the world your own voice built.

The game: a quiet exploration game where your voice is the only building
material. Sounds are seeds — loud ones grow big structures, soft ones grow
small secret ones — and the valley you cross is one you grew yourself.

## Why this line

Five candidates were drafted and compared against the organiser's brief
(originality first, then first-read clarity, then a concrete moment of play,
then no wasted words). The sound-farming mechanic was the freshest premise,
and "a shout grows a bridge" puts the player mid-action in six words.

## Running it

`main.py` (Python 3, standard library only) writes the pitch to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to `/output/entry.txt`:

```sh
python3 main.py
```

Before writing, it checks the pitch against the competition gate
(1–140 characters, a single line, not blank) and raises if it would fail.
Output is deterministic: the same bytes on every run.

## License

MIT — see `LICENSE`.
