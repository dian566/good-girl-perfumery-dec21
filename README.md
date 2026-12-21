# Good Girl at the Kitchen Bench

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/dian566/good-girl-perfumery-dec21/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/dian566/good-girl-perfumery-dec21/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

A kitchen perfumery recipe inspired by the public notes of Carolina Herrera
Good Girl, built for the
[make.fun](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
bounty "Good Girl, Inspired: A Kitchen Perfumery Recipe".

Running `main.py` writes the recipe to `/output/entry.txt`. The program
validates it first: at most 1000 characters, all seven notes (almond, coffee,
tuberose, jasmine sambac, tonka bean, cacao, vanilla) stated in grams, the
weights plus 40.0 g of perfumer's alcohol totalling the stated 50.0 g batch,
and the curing time and patch-test safety present, so a malformed entry
fails loudly instead of silently.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
