[![Bounty](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![Rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/breaky443-sudo/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd-makefun/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![Reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/breaky443-sudo/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd-makefun/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

# The Hundred-Play Pitch Jam

A four-line pitch for an original game built to be replayed: **Rainy Day
Taxi** — you drive a cab that only picks up passengers who are already
soaked, and the meter runs on their stories, not their money. Each night
deals a new deck of passengers, weather, and detours, and every confession
you collect unlocks a different ending for the driver.

## Run

```sh
python3 main.py
```

Writes the four-line pitch to `/output/entry.txt` (UTF-8, 1–800 characters,
within 120 words). `main.py` runs a `self_check()` first: exactly four
lines (Name / Hook / Core loop / Why replay), no blank lines, no
consecutive spaces, within the 800-character and 120-word caps, valid
UTF-8. Set `ENTRY_OUTPUT` to write elsewhere.
