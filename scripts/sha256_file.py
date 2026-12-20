"""Print a file's SHA-256 digest or verify it against a trusted digest."""

import argparse
import hashlib
import re
import sys
from pathlib import Path


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def expected_digest(value: str) -> str:
    if not re.fullmatch(r"[0-9a-fA-F]{64}", value):
        raise argparse.ArgumentTypeError("expected a 64-character hexadecimal SHA-256 digest")
    return value.lower()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--expect", type=expected_digest)
    args = parser.parse_args()

    try:
        actual = sha256_file(args.file)
    except OSError as error:
        print(error, file=sys.stderr)
        return 1

    print(f"{actual}  {args.file}")
    if args.expect is not None and actual != args.expect:
        print("SHA-256 mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
