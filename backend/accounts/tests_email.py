"""Email tasdiqlash oqimining testlari."""

import json
import urllib.parse
from unittest import mock

from django.contrib.auth.models import User
from django.core import mail
from django.core import signing
from django.test import TestCase, override_settings

from .models import AuthToken, EmailVerification
from .views import STATE_SALT


class FakeResponse:
    def __init__(self, payload):
        self.payload = payload

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self, *args):
        return json.dumps(self.payload).encode()


def fake_urlopen(request, timeout=None):
    url = request.full_url if hasattr(request, "full_url") else str(request)
    if "oauth2.googleapis.com/token" in url:
        return FakeResponse({"access_token": "ya29.fake-token"})
    return FakeResponse(
        {
            "email": "g2@test.uz",
            "email_verified": True,
            "given_name": "G",
            "family_name": "U",
        }
    )


@override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
class EmailVerificationTests(TestCase):
    def test_register_sends_verification_email(self):
        res = self.client.post(
            "/api/auth/register/",
            data={"email": "new@test.uz", "password": "parol12345", "name": "New User"},
            content_type="application/json",
        )
        self.assertEqual(res.status_code, 201)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn("verify-email?token=", mail.outbox[0].body)
        user = User.objects.get(username="new@test.uz")
        self.assertFalse(EmailVerification.is_verified(user))

    def test_verify_email_marks_verified(self):
        user = User.objects.create_user(username="v@test.uz", email="v@test.uz", password="parol12345")
        ev = EmailVerification.issue(user)
        res = self.client.post(
            "/api/auth/verify-email/",
            data={"token": ev.token},
            content_type="application/json",
        )
        self.assertEqual(res.status_code, 200)
        self.assertTrue(res.json()["ok"])
        self.assertTrue(EmailVerification.is_verified(user))

    def test_verify_email_rejects_invalid_token(self):
        res = self.client.post(
            "/api/auth/verify-email/",
            data={"token": "bogus-token"},
            content_type="application/json",
        )
        self.assertEqual(res.status_code, 400)
        self.assertEqual(res.json()["code"], "invalid_or_expired")

    def test_verify_email_rejects_expired_token(self):
        from django.utils import timezone
        from datetime import timedelta

        user = User.objects.create_user(username="e@test.uz", email="e@test.uz", password="parol12345")
        ev = EmailVerification.issue(user)
        EmailVerification.objects.filter(pk=ev.pk).update(
            created_at=timezone.now() - timedelta(hours=49)
        )
        res = self.client.post(
            "/api/auth/verify-email/",
            data={"token": ev.token},
            content_type="application/json",
        )
        self.assertEqual(res.status_code, 400)

    def test_verify_email_rejects_reused_token(self):
        user = User.objects.create_user(username="r@test.uz", email="r@test.uz", password="parol12345")
        ev = EmailVerification.issue(user)
        first = self.client.post(
            "/api/auth/verify-email/",
            data={"token": ev.token},
            content_type="application/json",
        )
        self.assertEqual(first.status_code, 200)
        second = self.client.post(
            "/api/auth/verify-email/",
            data={"token": ev.token},
            content_type="application/json",
        )
        self.assertEqual(second.status_code, 400)

    def test_resend_verification_requires_login(self):
        res = self.client.post("/api/auth/resend-verification/", content_type="application/json")
        self.assertEqual(res.status_code, 401)

    def test_resend_verification_sends_email(self):
        user = User.objects.create_user(username="s@test.uz", email="s@test.uz", password="parol12345")
        token = AuthToken.issue(user)
        res = self.client.post(
            "/api/auth/resend-verification/",
            content_type="application/json",
            HTTP_AUTHORIZATION=f"Bearer {token.key}",
        )
        self.assertEqual(res.status_code, 200)
        self.assertEqual(len(mail.outbox), 1)

    def test_resend_verification_already_verified(self):
        user = User.objects.create_user(username="a@test.uz", email="a@test.uz", password="parol12345")
        EmailVerification.mark_verified(user)
        token = AuthToken.issue(user)
        res = self.client.post(
            "/api/auth/resend-verification/",
            content_type="application/json",
            HTTP_AUTHORIZATION=f"Bearer {token.key}",
        )
        self.assertEqual(res.status_code, 200)
        self.assertTrue(res.json().get("already_verified"))

    def test_google_callback_marks_verified(self):
        with override_settings(GOOGLE_CLIENT_ID="c", GOOGLE_CLIENT_SECRET="s"):
            with mock.patch("accounts.views.urllib.request.urlopen", side_effect=fake_urlopen):
                state = signing.dumps({"next": "/create", "base": "http://localhost:5173"}, salt=STATE_SALT)
                res = self.client.get(
                    "/api/auth/google/callback/",
                    {"code": "auth-code", "state": state},
                )
        self.assertEqual(res.status_code, 302)
        user = User.objects.get(username="g2@test.uz")
        self.assertTrue(EmailVerification.is_verified(user))

    def test_user_payload_includes_email_verified(self):
        user = User.objects.create_user(username="p@test.uz", email="p@test.uz", password="parol12345")
        token = AuthToken.issue(user)
        res = self.client.get(
            "/api/auth/me/",
            HTTP_AUTHORIZATION=f"Bearer {token.key}",
        )
        self.assertEqual(res.status_code, 200)
        self.assertIn("email_verified", res.json())
        self.assertFalse(res.json()["email_verified"])
