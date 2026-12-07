"""Jamoa albomi: jami hajm chegarasi, IP chegarasi va can_manage."""

import datetime
from unittest.mock import patch

from django.contrib.auth.models import User
from django.core.cache import cache
from django.test import TestCase
from django.utils import timezone

from accounts.models import AuthToken

from .models import Invitation, InvitationPhoto


def data_url(size=40):
    return "data:image/png;base64," + "A" * size


class InvitationPhotoTests(TestCase):
    def setUp(self):
        cache.clear()
        self.owner = User.objects.create_user("owner@test.uz", "owner@test.uz", "x")
        self.invitation = Invitation.objects.create(
            first_name="Aziz",
            to_name="Mehmonlar",
            from_name="Bizdan",
            event_at=timezone.now() + datetime.timedelta(days=5),
            guest_photos=True,
            owner=self.owner,
        )
        self.url = f"/api/invitations/{self.invitation.code}/photos/"

    def upload(self, image=None, thumb=None, ip="10.0.0.1"):
        return self.client.post(
            self.url,
            data={"image": image or data_url(), "thumb": thumb or data_url(10)},
            content_type="application/json",
            REMOTE_ADDR=ip,
        )

    def test_upload_works(self):
        res = self.upload()
        self.assertEqual(res.status_code, 201)
        self.assertEqual(InvitationPhoto.objects.count(), 1)

    def test_total_size_cap_rejects_new_photos(self):
        self.assertEqual(self.upload(image=data_url(100), thumb=data_url(10)).status_code, 201)
        with patch("invitations.views.TOTAL_PHOTO_BYTES", 150):
            res = self.upload(image=data_url(100), thumb=data_url(10))
        self.assertEqual(res.status_code, 400)
        self.assertIn("jami hajmi", res.json()["detail"])
        self.assertEqual(InvitationPhoto.objects.count(), 1)
        # Mavjud rasmlar o'chirilsa — yana joy bo'shaydi.
        InvitationPhoto.objects.all().delete()
        with patch("invitations.views.TOTAL_PHOTO_BYTES", 150):
            self.assertEqual(self.upload(image=data_url(50), thumb=data_url(10)).status_code, 201)

    def test_single_photo_over_5mb_is_rejected(self):
        res = self.upload(image=data_url(7 * 1024 * 1024), thumb=data_url(10))
        self.assertEqual(res.status_code, 400)
        self.assertEqual(InvitationPhoto.objects.count(), 0)

    def test_ip_upload_limit(self):
        with patch("invitations.views.PHOTO_IP_LIMIT", 2):
            self.assertEqual(self.upload(ip="10.1.1.1").status_code, 201)
            self.assertEqual(self.upload(ip="10.1.1.1").status_code, 201)
            blocked = self.upload(ip="10.1.1.1")
            self.assertEqual(blocked.status_code, 429)
            # Boshqa IP ta'sirlanmaydi.
            self.assertEqual(self.upload(ip="10.2.2.2").status_code, 201)

    def test_can_manage_only_for_owner(self):
        token = AuthToken.issue(self.owner).key
        url = f"/api/invitations/{self.invitation.code}/"
        owner = self.client.get(url, HTTP_AUTHORIZATION=f"Bearer {token}").json()
        anon = self.client.get(url).json()
        self.assertTrue(owner["can_manage"])
        self.assertFalse(anon["can_manage"])

    def test_guest_cannot_delete_photo(self):
        res = self.upload()
        photo_id = res.json()["id"]
        detail = f"{self.url}{photo_id}/"
        self.assertEqual(self.client.delete(detail).status_code, 403)
        token = AuthToken.issue(self.owner).key
        self.assertEqual(
            self.client.delete(detail, HTTP_AUTHORIZATION=f"Bearer {token}").status_code, 204
        )
