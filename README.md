# Washing Machine Speaks

[![make.fun](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.svg?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)](https://make.fun/competitions/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/indra260/washing-machine-speaks/rank.svg?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)](https://make.fun/competitions/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/indra260/washing-machine-speaks/reward.svg?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)](https://make.fun/competitions/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)

One short line in the voice of a washing machine — the funniest thing it
would say — for the make.fun bounty
**The Funniest Thing Your Washing Machine Would Say**
(`u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3`).

## The entry

> You overload me, never clean my filter, then act shocked when I walk across the laundry room. I'm not broken — I'm moving out.

**126 characters** (128 bytes UTF-8) — inside the 1–280 character gate.

The angle: not the tired "I eat socks" gag, but the machine's spin-cycle
vibration literally walking it across the laundry room — reframed as a
breakup. Overloaded, filter ignored, wounded and dramatic to the end.

## How it works

`main.py` (stdlib only, no network, fully deterministic) writes the line
to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and
validates the gate itself: 1–280 characters, not only whitespace, exiting
non-zero if the entry ever falls outside it.

## Run

```sh
python3 main.py
# writes 126 chars to /output/entry.txt

MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# writes to /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
