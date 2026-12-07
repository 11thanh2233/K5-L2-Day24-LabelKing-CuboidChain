"""Regression checks for the CVAT setup command."""

from contextlib import redirect_stderr, redirect_stdout
from importlib import metadata
from io import BytesIO, StringIO
import json
import os
import unittest
from unittest.mock import patch

from cvat_sdk.api_client.exceptions import ApiException

import check_setup


class SetupTest(unittest.TestCase):
    def run_preflight(self, sdk_version, *, task_status=None):
        args = ["check_setup.py", "--cvat-url", "http://127.0.0.1:8080",
                "--cvat-user", "qa"]
        about = BytesIO(json.dumps({"version": "2.83.0"}).encode())
        output, errors = StringIO(), StringIO()
        with (patch("sys.argv", args),
              patch.dict(os.environ, {"CVAT_PASSWORD": "test-only"}),
              patch.object(metadata, "version", side_effect=sdk_version)
              if isinstance(sdk_version, Exception)
              else patch.object(metadata, "version", return_value=sdk_version),
              patch.object(check_setup, "urlopen", return_value=about),
              patch("cvat_sdk.api_client.ApiClient") as client_factory,
              redirect_stdout(output), redirect_stderr(errors)):
            client = client_factory.return_value.__enter__.return_value
            if task_status:
                client.tasks_api.list.side_effect = ApiException(status=task_status)
            try:
                check_setup.main()
                status = 0
            except SystemExit as exc:
                status = exc.code
        return status, output.getvalue(), errors.getvalue(), client

    def test_accepts_compatible_patch_and_checks_tasks_with_login(self):
        status, output, _, client = self.run_preflight("2.83.1")
        self.assertEqual(status, 0)
        self.assertIn("API task", output)
        self.assertIn("Sẵn sàng", output)
        client.auth_api.create_login.assert_called_once()
        client.tasks_api.list.assert_called_once_with(page_size=1, _request_timeout=5)

    def test_rejects_mismatched_sdk_before_logging_in(self):
        status, output, errors, client = self.run_preflight("2.84.0")
        self.assertEqual(status, 1)
        self.assertNotIn("Sẵn sàng", output)
        self.assertIn("cvat-sdk==2.83.*", errors)
        client.auth_api.create_login.assert_not_called()

    def test_rejects_missing_sdk(self):
        missing = metadata.PackageNotFoundError("cvat-sdk")
        status, output, errors, client = self.run_preflight(missing)
        self.assertEqual(status, 1)
        self.assertNotIn("Sẵn sàng", output)
        self.assertIn("cvat-sdk==2.83.*", errors)
        client.auth_api.create_login.assert_not_called()

    def test_rejects_task_api_error_after_login(self):
        status, output, errors, client = self.run_preflight("2.83.0", task_status=500)
        self.assertEqual(status, 1)
        self.assertNotIn("Sẵn sàng", output)
        self.assertIn("API task", errors)
        self.assertIn("HTTP 500", errors)
        client.auth_api.create_login.assert_called_once()
