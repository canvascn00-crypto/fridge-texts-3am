[![make.fun · u-jackxyz72-the-fridge-texts-at-3am-9738c6be](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/canvascn00-crypto/fridge-texts-3am/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/canvascn00-crypto/fridge-texts-3am/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

# The Fridge Texts at 3AM

One text from a fridge that watched you walk straight past it to the
pantry at 3am: dry, a little needy, and keeping receipts — the family
photos held up by magnets on its door.

> 3am. heard you rehearsing tomorrow's meeting to the toaster. he doesn't care. i do. i memorized the part where you apologize.

That is the whole entry: one line, 134 of 160 characters.

## Run it

```bash
python3 main.py
# writes the line to /output/entry.txt (0644) and prints it

ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
# or choose the output path
```

`main.py` uses only the Python standard library, validates that the entry is a
single line within the character limit, writes it to `$ENTRY_OUTPUT`
(default `/output/entry.txt`), and prints it.

## License

MIT — see [LICENSE](LICENSE).
