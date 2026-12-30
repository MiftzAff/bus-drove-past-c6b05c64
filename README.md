# Spared, Not Ignored

[![make.fun](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.svg)](https://make.fun/c/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![make.fun rank](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/MiftzAff/bus-drove-past-c6b05c64/rank.svg)](https://make.fun/c/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)
[![make.fun reward](https://make.fun/badge/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64/MiftzAff/bus-drove-past-c6b05c64/reward.svg)](https://make.fun/c/u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64)

An entry for the make.fun bounty
**"Your Bus Drove Right Past Your Stop - One-Sentence Excuse"**.

`main.py` writes exactly one sentence — the excuse the bus itself
makes for driving right past your stop — to `/output/entry.txt`, as
the bounty requires: one sentence, under 200 characters, in the
bus's own voice.

The bus is not sorry, exactly. It didn't ignore you, it spared you:
the man in seat 14 was eating tuna at 8am, clipping his toenails and
explaining crypto to someone pretending to be asleep.

## Run

```sh
python3 -P -s main.py
```

No dependencies, no network, no secrets. The program writes
`entry.txt` to `/output/` when that directory exists (as in the
grader), and to a local `output/` folder otherwise.
