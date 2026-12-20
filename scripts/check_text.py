"""Check UTF-8 text files for common pre-commit mistakes."""

import argparse
from pathlib import Path


def check_text(path: Path) -> list[str]:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        return [f"{path}: {error}"]

    problems = []
    for number, line in enumerate(text.splitlines(), start=1):
        if line == "=======" or line.startswith(("<<<<<<< ", ">>>>>>> ")):
            problems.append(f"{path}:{number}: merge conflict marker")
        if line.endswith((" ", "\t")):
            problems.append(f"{path}:{number}: trailing whitespace")
    if text and not text.endswith("\n"):
        problems.append(f"{path}: missing final newline")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    paths = parser.parse_args().files
    problems = [problem for path in paths for problem in check_text(path)]
    for problem in problems:
        print(problem)
    if not problems:
        print(f"Checked {len(paths)} file(s).")
    return int(bool(problems))


if __name__ == "__main__":
    raise SystemExit(main())
