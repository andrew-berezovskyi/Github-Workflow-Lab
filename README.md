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
| [repo_inspector.py](scripts/repo_inspector.py) | Inspect public repository metadata using the GitHub REST API. |

```sh
python scripts/check_text.py README.md CONTRIBUTING.md
python scripts/sha256_file.py LICENSE
python scripts/repo_inspector.py andrew-berezovskyi/Github-Workflow-Lab
python scripts/repo_inspector.py octocat/Hello-World --json
python -m unittest discover -s tests -v
```

Pass `--expect SHA256` to the checksum tool with a trusted 64-character digest to verify a file. All utilities return a nonzero exit code on failure.

## GitHub Repository Inspector

The inspector makes a read-only request to the official [Get a repository](https://docs.github.com/en/rest/repos/repos#get-a-repository) REST API endpoint. It displays licensing, topics, default branch, stars, forks, and repository features in human-readable or JSON format. The open item count includes pull requests as well as issues.

No installation, token, or account permissions are required for public repositories. The tool makes one API request per run and reports rate limits and missing or private repositories. GitHub applies [unauthenticated rate limits](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api).

For support, use the repository's [Issues](https://github.com/andrew-berezovskyi/Github-Workflow-Lab/issues) or [Discussions](https://github.com/andrew-berezovskyi/Github-Workflow-Lab/discussions). Include the repository name, Python version, and error message. Keep private information and credentials out of reports.

## Continuous integration

The [checks workflow](.github/workflows/checks.yml) runs unit tests and basic text checks on pushes and pull requests to `main`. It uses the standard Ubuntu runner and read-only repository permissions.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the branch, commit, and review workflow.

## License

The project is available under the [MIT License](LICENSE).
