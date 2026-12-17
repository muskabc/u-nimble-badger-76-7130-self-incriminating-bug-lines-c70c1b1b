# One Contact Called Everyone

[![make.fun bounty](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=badge&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![make.fun rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/muskabc/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=badge&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![make.fun reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/muskabc/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=badge&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

An entry for the make.fun bounty "Self-Incriminating Bug Lines: The Long
Comedy Jam": one funny subject line for a bug report whose reporter is
obviously the one at fault.

The program writes a single line to `/output/entry.txt`:

> BUG: I now have one contact called Everyone after merging 312 people to tidy up

The draft pool and the keep/kill reasoning behind the final line are
recorded in the docstring of `main.py`.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

For local testing, set `ENTRY_OUTPUT_PATH` to write somewhere else:

```bash
ENTRY_OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
