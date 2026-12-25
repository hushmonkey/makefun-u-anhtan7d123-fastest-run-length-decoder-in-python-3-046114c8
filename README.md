# u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8

Fastest run-length encoded line decoder in Python 3.13 — make.fun entry.

Decodes one run-length encoded line (alternating byte + decimal count, e.g. `a3b2c1` → `aaabbc`) from `MAKEFUN_INPUT_DIR`/`/input` into `MAKEFUN_OUTPUT_DIR`/`/output`. Stdlib only, no network, deterministic.

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/hushmonkey/makefun-u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/hushmonkey/makefun-u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

## Entry

`main.py` at the root selects python3.13 and is the entrypoint.

## Local grading

```bash
node cli/makefun.mjs grade-local --kit <kit-dir> --bot <repo-dir>
```

## License

MIT
