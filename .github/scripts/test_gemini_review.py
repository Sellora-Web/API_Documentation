import json
import os
import unittest
from unittest.mock import patch

import gemini_review as reviewer


def response(findings=(), incomplete=False):
    return {
        "status": reviewer.gate(findings, incomplete), "summary": "Reviewed changes",
        "counts": {s: sum(f["severity"] == s for f in findings) for s in reviewer.LEVELS},
        "findings": list(findings), "limitations": [],
        "unreviewed": ["example.yaml"] if incomplete else [],
    }


def envelope(result):
    return {"candidates": [{"finishReason": "STOP", "content": {
        "parts": [{"text": json.dumps(result)}]}}]}


class ReviewTests(unittest.TestCase):
    def test_severity_and_confirmation(self):
        for level in reviewer.LEVELS:
            for confirmed in (True, False):
                finding = dict(file="example.yaml", lineStart=2, lineEnd=2, category="API",
                               severity=level, description="Invalid field", impact="Invalid response",
                               solution="Align fields", suggestion="", confidence="high",
                               confirmed=confirmed)
                result = reviewer.parse(envelope(response([finding])), "example.yaml", {2})
                expected = "FAIL" if confirmed and level in ("HIGH", "CRITICAL") else "PASS"
                self.assertEqual(result["status"], expected)

    def test_invalid_response_and_incomplete_coverage(self):
        for change in ({"counts": {}}, {"status": "FAIL"}, {"summary": 123}):
            with self.assertRaises(reviewer.ReviewError):
                reviewer.parse(envelope(response() | change), "example.yaml", {1})
        self.assertEqual(reviewer.parse(envelope(response(incomplete=True)),
                                        "example.yaml", {1})["status"], "FAIL")

    def test_truncation(self):
        file = dict(filename="example.yaml", patch="@@ -0,0 +1,2 @@\n+first",
                    additions=2, deletions=0)
        with self.assertRaises(reviewer.ReviewError):
            list(reviewer.chunks(file))

    @patch.dict(os.environ, {"GEMINI_API_KEY": "dummy-test-value"})
    def test_secret_blocked_before_submission(self):
        with self.assertRaises(reviewer.ReviewError):
            reviewer.screen("sensitive input dummy-test-value")

    @patch("gemini_review.generate")
    @patch("gemini_review.gh")
    def test_mocked_pr(self, gh, generate):
        pr = {"number": 2, "base": {"sha": "a"}, "head": {"sha": "b"}, "changed_files": 1}
        gh.side_effect = [pr, [dict(filename="example.yaml", patch="@@ -1 +1 @@\n-old\n+new",
                                    additions=1, deletions=1)], pr]
        generate.return_value = envelope(response())
        status, report = reviewer.review(pr)
        self.assertEqual(status, "PASS")
        self.assertEqual(json.loads(report)["files"], 1)
        self.assertEqual(generate.call_args.args[1]["rows"], [[1, None, "-old"], [None, 1, "+new"]])

    def test_bearer_scheme_before_removed_schema_key(self):
        patch_text = "@@ -1,2 +1 @@\n   scheme: bearer\n-ProviderSignature:"
        file = dict(filename="schemes.yaml", patch=patch_text, additions=0, deletions=1)
        self.assertEqual(len(list(reviewer.chunks(file))), 1)
        for credential in ("+Authorization: Bearer " + "x" * 20,
                           "+scheme: bearer " + "x" * 20):
            with self.assertRaises(reviewer.ReviewError):
                reviewer.screen(patch_text + "\n" + credential, diff=True)

    def test_documentation_reference_and_field_name(self):
        reviewer.screen("+      checksumKey:\n+        writeOnly: true", diff=True)
        reviewer.screen("+      GEMINI_API_KEY: ${{ secrets.GEMINI_API }}", diff=True)

    def test_credential_after_scheme_still_fails_without_echo(self):
        from contextlib import redirect_stderr
        from io import StringIO
        from secrets import token_hex

        fixture = token_hex(20)
        for line, rule in [("+Authorization: Bearer " + fixture, "bearer"),
                           ("+token: " + repr(fixture), "credential_assignment")]:
            output = StringIO()
            with redirect_stderr(output), self.assertRaises(reviewer.ReviewError) as caught:
                reviewer.screen("+  scheme: bearer\n-ProviderSignature:\n" + line,
                                diff=True, source="PR file 2 patch")
            self.assertIn("PR file 2 patch, rule=" + rule, output.getvalue())
            self.assertNotIn(fixture, output.getvalue() + str(caught.exception))
