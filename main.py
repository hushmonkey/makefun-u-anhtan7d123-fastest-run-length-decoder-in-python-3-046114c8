"""Fastest run-length encoded line decoder.

Reads the single ``<id>.in`` file from MAKEFUN_INPUT_DIR (or /input) and
writes the decoded bytes to ``<id>.out`` in MAKEFUN_OUTPUT_DIR (or /output).

Format: alternating pairs of one raw byte followed by its decimal run count,
e.g. ``a3b2c1`` decodes to ``aaabbc``. Stdlib only, no network, deterministic.
"""

import os
import re

_PAIR = re.compile(rb"(.)(\d+)")


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    outp = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for entry in os.listdir(inp):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        return 1
    ident = name[:-3]
    with open(os.path.join(inp, name), "rb") as handle:
        data = handle.read()
    out = bytearray()
    extend = out.extend
    for ch, cnt in _PAIR.findall(data):
        extend(ch * int(cnt))
    os.makedirs(outp, exist_ok=True)
    with open(os.path.join(outp, ident + ".out"), "wb") as handle:
        handle.write(out + b"\n")
    return 0


main()
