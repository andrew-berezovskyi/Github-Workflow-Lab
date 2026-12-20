# GitHub Workflow Lab

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Checks](https://github.com/andrew-berezovskyi/Github-Workflow-Lab/actions/workflows/checks.yml/badge.svg)](https://github.com/andrew-berezovskyi/Github-Workflow-Lab/actions/workflows/checks.yml)

A small, practical sandbox for learning GitHub workflows, automation, collaboration, and CI/CD.

## Getting started

```sh
git clone https://github.com/andrew-berezovskyi/Github-Workflow-Lab.git
cd Github-Workflow-Lab
```

Use a short-lived branch for each experiment and describe the change and its verification in a pull request.

## Utilities

Requires Python 3.10 or later. No third-party packages are needed.

| Tool | Purpose |
| --- | --- |
| [check_text.py](scripts/check_text.py) | Check text files for conflict markers, trailing whitespace, and missing final newlines. |
| [sha256_file.py](scripts/sha256_file.py) | Print or verify an artifact's SHA-256 digest. |

```sh
python scripts/check_text.py README.md CONTRIBUTING.md
python scripts/sha256_file.py LICENSE
python -m unittest discover -s tests -v
```

Pass `--expect SHA256` to the checksum tool with a trusted 64-character digest to verify a file. Both utilities return a nonzero exit code on failure.

## Continuous integration

The [checks workflow](.github/workflows/checks.yml) runs unit tests and basic text checks on pushes and pull requests to `main`. It uses the standard Ubuntu runner and read-only repository permissions.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the branch, commit, and review workflow.

## License

The project is available under the [MIT License](LICENSE).
