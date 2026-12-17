"""Parse and rewrite every ``.sid`` under an HVSC tree, reporting files whose bytes differ:
``hvsc_roundtrip.py [ROOT] [--show N]`` (default ``/scratch/datasets/hvsc``)."""

import argparse
import pathlib
from collections import Counter

from tqdm import tqdm

from pypsid import SidFile, SidFormatError


def first_difference(a: bytes, b: bytes) -> int:
    """The first offset where ``a`` and ``b`` differ (their shorter length if one is a prefix)."""
    return next(
        (i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b))
    )


def main(argv=None) -> int:
    """Round-trip each file; 0 when every one is byte-identical."""
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "root", nargs="?", default="/scratch/datasets/hvsc", type=pathlib.Path
    )
    ap.add_argument("--show", type=int, default=10)
    args = ap.parse_args(argv)
    paths = sorted(args.root.rglob("*.sid"))
    bad, errors, where = [], [], Counter()
    for path in tqdm(paths, unit="file"):
        data = path.read_bytes()
        try:
            got = SidFile.parse(data).to_bytes()
        except SidFormatError as e:
            errors.append((path, e))
            continue
        if got != data:
            at = first_difference(got, data)
            bad.append((path, at))
            where[at] += 1
    print(f"{len(paths)} files, {len(bad)} differ, {len(errors)} refused")
    for at, n in where.most_common(args.show):
        print(f"  first difference at {at:#05x}: {n}")
    for path, e in errors[: args.show]:
        print(f"  refused {path}: {e}")
    for path, at in bad[: args.show]:
        print(f"  differs {path} at {at:#05x}")
    return 1 if bad or errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
