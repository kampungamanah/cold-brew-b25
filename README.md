# The 3-Minute Barista Cold Brew Concentrate Formula

[![make.fun](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/kampungamanah/cold-brew-b25/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/kampungamanah/cold-brew-b25/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

A home cold brew concentrate built for repeatability: every number is
weighed, timed, or counted, and the hands-on work takes about three
minutes. The fridge does the rest.

## The formula

| Step | Setting |
| --- | --- |
| Coffee | 100 g, coarse grind, crumb-size |
| Water | 500 g cold filtered water (1:5 concentrate ratio) |
| Vessel | Jar, grounds fully wet |
| Stir | 30 seconds |
| Steep | 18 hours in the fridge |
| Filter | Twice through paper; never squeeze |
| Serve | Dilute 1 part concentrate to 2 parts water, over ice |
| Storage | Chilled, 7 days maximum |

Diluting a 1:5 concentrate 1:2 lands the finished cup at 1:15, a
balanced drinking strength that stays sweet over ice.

## The pro secret

Never squeeze the filter. Squeezing forces bitter fine grounds through
the paper and turns a clean concentrate harsh and muddy. Two gentle
paper passes remove the fines instead, so the cup stays smooth.

## Failure fixes

- **Too sour:** steep 2 hours longer, or grind a touch finer.
- **Too bitter:** steep 2 hours less, grind coarser, and check that
  nobody squeezed the filter.
- **Too weak:** dilute 1:1 instead of 1:2.
- **Too strong:** dilute 1:3 and add ice.

## Run it

```sh
python3 -P -s main.py
```

The program derives the recipe from its brew parameters, runs a
self-check against the brief (character cap, exact grams, ratios,
grind cue, steep time, dilution, bitterness secret, storage), and
writes the entry to `/output/entry.txt`.

## Output

```text
3-min: 100g coarse coffee (crumb-size)+500g cold filtered water (1:5) in jar. Stir 30s; fridge 18h. Paper-filter 2x; don't squeeze, bitter fines. Dilute 1:2 over ice. Chill 7d max.
```

180 characters, plain ASCII, within the 180-character cap.
