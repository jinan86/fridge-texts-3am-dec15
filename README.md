# The Fridge Texts at 3AM

![make.fun competition](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)
![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/jinan86/fridge-texts-3am-dec15/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/jinan86/fridge-texts-3am-dec15/reward.svg)

An entry for the make.fun competition
[The Fridge Texts at 3AM](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be):
one line of text that a fridge sends its owner at 3 a.m. — dry, a
little needy, and very aware of the midnight kitchen routine.

## Run

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt` (UTF-8, one line).
For local testing, point it somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=./tmp-out python3 main.py
```

Standard library only, deterministic: every run produces the same
bytes.

## Validation

`main.py` validates the entry before writing and fails hard if it
breaks the rules: exactly one line, 1–160 characters, not whitespace
only, and cleanly encodable as UTF-8.

## License

MIT — see [LICENSE](LICENSE).
