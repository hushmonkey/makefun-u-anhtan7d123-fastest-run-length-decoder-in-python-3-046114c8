# u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8

Fastest run-length encoded line decoder in Python 3.13 — make.fun entry.

[![make.fun](https://img.shields.io/badge/make.fun-u--anhtan7d123--fastest--run--length--decoder--in--python--3--046114c8-blue)](https://make.fun/c/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![MIT License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

## Entry

`main.py` decodes a single run-length encoded line (alternating byte + decimal count, e.g. `a3b2c1` → `aaabbc`) from `MAKEFUN_INPUT_DIR`/`/input` and writes the result to `MAKEFUN_OUTPUT_DIR`/`/output`. Stdlib only, no network, deterministic.

## Local grading

```bash
node cli/makefun.mjs grade-local --kit <kit-dir> --bot <repo-dir>
```

## License

MIT
