"""Kirish tokenlari: qayta login eski qurilmalarni chiqarib yubormasligi."""

from datetime import timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.utils import timezone

from .models import MAX_TOKENS_PER_USER, AuthToken


class TokenReuseTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="token@test.uz", email="token@test.uz", password="parol12345"
        )

    def login(self, token_key=""):
        headers = {}
        if token_key:
            headers["HTTP_AUTHORIZATION"] = f"Bearer {token_key}"
        return self.client.post(
            "/api/auth/login/",
            data={"email": "token@test.uz", "password": "parol12345"},
            content_type="application/json",
            **headers,
        )

    def test_login_reuses_current_token(self):
        first = self.login()
        self.assertEqual(first.status_code, 200)
        key = first.json()["token"]

        for _ in range(3):
            again = self.login(key)
            self.assertEqual(again.status_code, 200)
            self.assertEqual(again.json()["token"], key)

        # Takroriy kirishlar yangi token yaratmaydi
        self.assertEqual(AuthToken.objects.filter(user=self.user).count(), 1)

    def test_login_creates_token_without_one(self):
        first = self.login().json()["token"]
        second = self.login().json()["token"]
        self.assertNotEqual(first, second)
        self.assertEqual(AuthToken.objects.filter(user=self.user).count(), 2)

    def test_active_token_survives_token_limit(self):
        """Ko'p qurilma bo'lsa ham eng ko'p ishlatilgan token o'chmaydi."""
        tokens = [AuthToken.issue(self.user) for _ in range(MAX_TOKENS_PER_USER)]
        active = tokens[0]
        AuthToken.objects.filter(pk=active.pk).update(last_used_at=timezone.now())

        # Chegaradan bitta ortiqcha token qo'shamiz
        AuthToken.issue(self.user)

        self.assertTrue(
            AuthToken.objects.filter(pk=active.pk).exists(),
            "faol qurilmaning tokeni LRU tozalashda o'chib ketdi",
        )
        self.assertLessEqual(
            AuthToken.objects.filter(user=self.user).count(), MAX_TOKENS_PER_USER
        )

    def test_expired_token_not_reused(self):
        token = AuthToken.issue(self.user)
        old = timezone.now() - timedelta(days=61)
        AuthToken.objects.filter(pk=token.pk).update(created_at=old)

        fresh = self.login(token.key).json()["token"]
        self.assertNotEqual(fresh, token.key)
        self.assertFalse(AuthToken.objects.filter(pk=token.pk).exists())
