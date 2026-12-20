import argparse
import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch
from urllib.error import HTTPError

from scripts import repo_inspector


SAMPLE = {
    "full_name": "example/project",
    "html_url": "https://github.com/example/project",
    "description": "Example",
    "default_branch": "main",
    "language": "Python",
    "license": {"spdx_id": "MIT"},
    "topics": ["python"],
    "stargazers_count": 3,
    "forks_count": 1,
    "open_issues_count": 2,
    "has_issues": True,
    "has_discussions": True,
    "archived": False,
}


class RepositoryInspectorTests(unittest.TestCase):
    def test_valid_names(self):
        self.assertEqual(repo_inspector.repository_name("octocat/Hello-World"), "octocat/Hello-World")
        self.assertEqual(repo_inspector.repository_name("abc/.github"), "abc/.github")

    def test_invalid_names(self):
        for name in ("octocat", "../repo", "octocat/..", "https://github.com/octocat/repo"):
            with self.subTest(name=name), self.assertRaises(argparse.ArgumentTypeError):
                repo_inspector.repository_name(name)

    @patch("scripts.repo_inspector.urlopen")
    def test_public_api_metadata(self, open_url):
        open_url.return_value.__enter__.return_value = io.BytesIO(json.dumps(SAMPLE).encode())
        info = repo_inspector.inspect_repository("example/project")
        request = open_url.call_args.args[0]
        self.assertEqual(request.full_url, "https://api.github.com/repos/example/project")
        self.assertEqual(request.get_method(), "GET")
        self.assertIsNone(request.get_header("Authorization"))
        self.assertEqual(info["license"], "MIT")
        self.assertEqual(info["open_issues_and_pull_requests"], 2)

    @patch("scripts.repo_inspector.urlopen")
    def test_missing_license_and_optional_fields(self, open_url):
        sample = {**SAMPLE, "license": None, "description": None, "language": None}
        open_url.return_value.__enter__.return_value = io.BytesIO(json.dumps(sample).encode())
        self.assertIsNone(repo_inspector.inspect_repository("example/project")["license"])

    @patch("scripts.repo_inspector.inspect_repository")
    def test_json_output(self, inspect):
        inspect.return_value = {"repository": "example/project", "stars": 3}
        with patch("sys.argv", ["repo_inspector.py", "example/project", "--json"]):
            with redirect_stdout(io.StringIO()) as output:
                self.assertEqual(repo_inspector.main(), 0)
        self.assertEqual(json.loads(output.getvalue())["stars"], 3)

    @patch("scripts.repo_inspector.urlopen")
    def test_rate_limit_and_not_found(self, open_url):
        errors = (
            (403, {"X-RateLimit-Remaining": "0"}, "rate limit"),
            (404, {}, "not found"),
        )
        for code, headers, message in errors:
            with self.subTest(code=code):
                open_url.side_effect = HTTPError("", code, "Error", headers, None)
                with patch("sys.argv", ["repo_inspector.py", "example/project"]):
                    with redirect_stderr(io.StringIO()) as output:
                        self.assertEqual(repo_inspector.main(), 1)
                self.assertIn(message, output.getvalue())


if __name__ == "__main__":
    unittest.main()
