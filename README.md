# Save the Burnt Rice: A Three-Step Kitchen Rescue

[![make.fun competition](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/m1651/makefun-burnt-rice-rescue/rank.svg)](https://make.fun/leaderboard)
[![reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/m1651/makefun-burnt-rice-rescue/reward.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)

An entry for the make.fun competition
`u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea`.

The program writes exactly three short steps, in English, for rescuing the
edible top layer of a pot of freshly cooked rice whose bottom has scorched.
The steps stop the cooking and vent the burnt steam without stirring, spoon
shallowly to lift only the pale top rice into a warm bowl while leaving the
dark crust and bits behind, then cover the rescued rice with bread or a damp
towel to absorb the burnt smell before removing it and gently fluffing —
with no added water, so the grains stay separate rather than mushy.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` creates `/output` if needed and writes the entry text to
`/output/entry.txt` as UTF-8 (277 characters, within the 1–280 limit).
No dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).
