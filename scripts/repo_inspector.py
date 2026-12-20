"""Inspect public GitHub repository metadata using the official REST API."""

import argparse
import json
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


def repository_name(value: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+", value):
        raise argparse.ArgumentTypeError("use OWNER/REPO, for example octocat/Hello-World")
    if value.split("/")[1] in {".", ".."}:
        raise argparse.ArgumentTypeError("repository name must not be a relative path")
    return value


def inspect_repository(name: str) -> dict:
    request = Request(
        f"https://api.github.com/repos/{repository_name(name)}",
        headers={
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2026-03-10",
            "User-Agent": "github-workflow-lab-repo-inspector",
        },
    )
    with urlopen(request, timeout=15) as response:
        repository = json.load(response)
    license_info = repository.get("license") or {}
    return {
        "repository": repository["full_name"],
        "url": repository["html_url"],
        "description": repository.get("description"),
        "default_branch": repository["default_branch"],
        "language": repository.get("language"),
        "license": license_info.get("spdx_id"),
        "topics": repository.get("topics", []),
        "stars": repository["stargazers_count"],
        "forks": repository["forks_count"],
        "open_issues_and_pull_requests": repository["open_issues_count"],
        "has_issues": repository["has_issues"],
        "has_discussions": repository.get("has_discussions", False),
        "archived": repository["archived"],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=repository_name, metavar="OWNER/REPO")
    parser.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    args = parser.parse_args()

    try:
        info = inspect_repository(args.repository)
    except HTTPError as error:
        if error.code == 404:
            print("Repository not found or not publicly accessible.", file=sys.stderr)
        elif error.code == 429 or (
            error.code == 403 and error.headers.get("X-RateLimit-Remaining") == "0"
        ):
            print("GitHub API rate limit reached. Try again later.", file=sys.stderr)
        else:
            print(f"GitHub API returned HTTP {error.code}.", file=sys.stderr)
        return 1
    except (URLError, TimeoutError, OSError, ValueError, KeyError) as error:
        print(f"Unable to read repository metadata: {error}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(info, indent=2, ensure_ascii=False))
    else:
        for key, value in info.items():
            if isinstance(value, list):
                value = ", ".join(value) or "(none)"
            print(f"{key.replace('_', ' ').capitalize()}: {value if value is not None else '(none)'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
