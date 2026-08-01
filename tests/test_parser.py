"""Offline tests for the GitHub Actions log parser."""

import json
import unittest

from gh_log_parser import ActionsLogParser, GitHubAPIError, analyze_log, classify_failure, parse_run_url


class FakeClient:
    """Small deterministic client used to exercise the orchestration layer."""

    def __init__(self, jobs=None, logs=None, fail=False):
        self.jobs = jobs or []
        self.logs = logs or {}
        self.fail = fail

    def get_json(self, path):
        if self.fail:
            raise GitHubAPIError("mock API unavailable")
        self.last_json_path = path
        return {"jobs": self.jobs}

    def get_text(self, path):
        if self.fail:
            raise GitHubAPIError("mock API unavailable")
        return self.logs[path]


class ParserTests(unittest.TestCase):
    """Cover URL parsing, all requested failure families, and API errors."""

    def test_run_url_is_parsed(self):
        run = parse_run_url("https://github.com/acme/demo/actions/runs/12345")
        self.assertEqual(run.repository, "acme/demo")
        self.assertEqual(run.run_id, "12345")

    def test_invalid_run_url_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_run_url("https://example.com/not-an-actions-run")

    def test_test_failure(self):
        report = analyze_log("##[group]Run pytest\npytest: 1 failed\nAssertionError: wrong value")
        self.assertEqual(report["failure_type"], "test")
        self.assertEqual(report["suggested_fix_category"], "test-failure")
        self.assertEqual(report["failing_step"], "Run pytest")

    def test_build_failure(self):
        kind, fix = classify_failure("tsc --noEmit\nTS2322: Type string is not assignable")
        self.assertEqual((kind, fix), ("build", "build-configuration"))

    def test_lint_failure(self):
        report = analyze_log("##[error]eslint found 2 errors\nno-unused-vars")
        self.assertEqual(report["failure_type"], "lint")
        self.assertEqual(report["suggested_fix_category"], "linting-rules")

    def test_failed_job_is_fetched_and_reported(self):
        job_path = "/repos/acme/demo/actions/jobs/7/logs"
        client = FakeClient(
            jobs=[{"id": 7, "name": "unit tests", "conclusion": "failure"}],
            logs={job_path: "Run pytest\nFAILED test_api.py::test_auth\nAssertionError: bad token"},
        )
        report = ActionsLogParser(client).analyze("https://github.com/acme/demo/actions/runs/99")
        self.assertEqual(report["run_id"], "99")
        self.assertEqual(report["job_name"], "unit tests")
        self.assertIn("AssertionError", report["error_message"])

    def test_successful_run_has_no_failure(self):
        client = FakeClient(jobs=[{"id": 1, "name": "build", "conclusion": "success"}])
        report = ActionsLogParser(client).analyze("https://github.com/acme/demo/actions/runs/99")
        self.assertEqual(report["failure_type"], "none")
        self.assertEqual(report["jobs_examined"], 1)

    def test_api_error_is_propagated(self):
        with self.assertRaises(GitHubAPIError):
            ActionsLogParser(FakeClient(fail=True)).analyze(
                "https://github.com/acme/demo/actions/runs/99"
            )

    def test_report_is_json_serializable(self):
        report = analyze_log("##[error]pylint: invalid-name")
        self.assertIsInstance(json.dumps(report), str)


if __name__ == "__main__":
    unittest.main()
