import os
import sys
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch


os.environ.setdefault("SUPABASE_URL", "https://example.supabase.co")
os.environ.setdefault("SUPABASE_KEY", "test-key")
os.environ.setdefault(
    "CORS_ALLOWED_ORIGINS", "https://documind-ai-fronten.vercel.app"
)
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app import app  # noqa: E402


class AuthAndCorsTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()
        self.auth = Mock()
        self.supabase_patcher = patch("app.supabase")
        self.supabase_patcher.start().auth = self.auth
        self.addCleanup(self.supabase_patcher.stop)

    def test_register_sends_normalized_payload_and_returns_created(self):
        user = SimpleNamespace(id="user-1", email="person@example.com")
        self.auth.sign_up.return_value = SimpleNamespace(user=user, session=None)

        response = self.client.post(
            "/api/register",
            json={"name": " Person ", "email": "PERSON@EXAMPLE.COM", "password": "password123"},
        )

        self.assertEqual(response.status_code, 201)
        self.assertTrue(response.json["confirmation_required"])
        self.auth.sign_up.assert_called_once_with(
            {
                "email": "person@example.com",
                "password": "password123",
                "options": {"data": {"name": "Person"}},
            }
        )

    def test_login_returns_session_tokens(self):
        user = SimpleNamespace(
            id="user-1", email="person@example.com", user_metadata={"name": "Person"}
        )
        session = SimpleNamespace(access_token="access", refresh_token="refresh")
        self.auth.sign_in_with_password.return_value = SimpleNamespace(
            user=user, session=session
        )

        response = self.client.post(
            "/api/login", json={"email": "PERSON@EXAMPLE.COM", "password": "password123"}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["access_token"], "access")
        self.auth.sign_in_with_password.assert_called_once_with(
            {"email": "person@example.com", "password": "password123"}
        )

    def test_registration_validation_does_not_call_supabase(self):
        response = self.client.post(
            "/api/register", json={"name": "Person", "email": "bad", "password": "short"}
        )

        self.assertEqual(response.status_code, 400)
        self.auth.sign_up.assert_not_called()

    def test_cors_preflight_allows_production_frontend(self):
        response = self.client.options(
            "/api/register",
            headers={
                "Origin": "https://documind-ai-fronten.vercel.app",
                "Access-Control-Request-Method": "POST",
                "Access-Control-Request-Headers": "content-type",
            },
        )

        self.assertEqual(response.headers.get("Access-Control-Allow-Origin"),
                         "https://documind-ai-fronten.vercel.app")
        self.assertIn("POST", response.headers.get("Access-Control-Allow-Methods", ""))

    def test_cors_rejects_unconfigured_origin(self):
        response = self.client.options(
            "/api/register",
            headers={
                "Origin": "https://untrusted.example",
                "Access-Control-Request-Method": "POST",
            },
        )

        self.assertIsNone(response.headers.get("Access-Control-Allow-Origin"))


if __name__ == "__main__":
    unittest.main()
