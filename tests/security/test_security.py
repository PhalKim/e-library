import os
import subprocess
import sys
import tempfile
from pathlib import Path

from django.test import Client, SimpleTestCase, TestCase, override_settings
from django.urls import reverse

BASE_DIR = Path(__file__).resolve().parents[2]


class RequestSecurityTests(TestCase):
    def test_sign_in_rejects_post_without_csrf_token(self):
        client = Client(enforce_csrf_checks=True)
        response = client.post(reverse("accounts:login"), {"username": "x", "password": "y"})
        self.assertEqual(response.status_code, 403)

    def test_security_headers(self):
        response = self.client.get(reverse("accounts:login"))
        self.assertEqual(response["X-Frame-Options"], "DENY")
        self.assertEqual(response["X-Content-Type-Options"], "nosniff")
        self.assertEqual(response["Referrer-Policy"], "same-origin")

    @override_settings(SECURE_SSL_REDIRECT=True)
    def test_https_redirect_exempts_only_health_check(self):
        response = self.client.get(reverse("accounts:login"))
        self.assertEqual(response.status_code, 301)
        self.assertTrue(response["Location"].startswith("https://"))
        self.assertEqual(self.client.get(reverse("healthz")).status_code, 200)


class ProductionSettingsTests(SimpleTestCase):
    """Import config.settings in a clean process, as the production container does."""

    def load_settings(self, **env):
        clean_env = {k: v for k, v in os.environ.items() if not k.startswith("DJANGO_")}
        clean_env.update(env, DJANGO_SETTINGS_MODULE="config.settings")
        code = (
            "import django; from django.conf import settings; django.setup(); "
            "from django.db import connection; "
            "print(settings.DEBUG, settings.SESSION_COOKIE_SECURE, settings.CSRF_COOKIE_SECURE, settings.SECURE_SSL_REDIRECT, "
            "settings.SECURE_PROXY_SSL_HEADER, connection.cursor().execute('PRAGMA journal_mode').fetchone()[0])"
        )
        return subprocess.run([sys.executable, "-c", code], cwd=BASE_DIR, env=clean_env, capture_output=True, text=True)

    def test_refuses_to_start_without_secret_key(self):
        result = self.load_settings()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("DJANGO_SECRET_KEY must be set", result.stderr)

    def test_defaults_are_secure(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = self.load_settings(DJANGO_SECRET_KEY="x" * 50, DJANGO_SQLITE_PATH=f"{tmp}/db.sqlite3")
        self.assertEqual(result.returncode, 0, result.stderr)
        # DEBUG off; secure cookies and HTTPS redirect on; proxy header untrusted; SQLite in WAL mode.
        self.assertEqual(result.stdout.split(), ["False", "True", "True", "True", "None", "wal"])
