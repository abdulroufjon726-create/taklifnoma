import secrets
from datetime import timedelta

from django.contrib.auth.models import User
from django.db import models
from django.db.models.functions import Coalesce
from django.utils import timezone

# Token 60 kundan keyin eskiradi. Bitta hisobda ko'p qurilma (web, PWA,
# telefon) bir vaqtda kirgan bo'lishi mumkin — shuning uchun chegara keng:
# ilgari 8 ta edi va har login yangi token yaratgani uchun qurilmalar
# bir-birining tokenini navbat bilan o'chirib, qayta login qilishga majbur
# qilardi.
TOKEN_TTL_DAYS = 60
MAX_TOKENS_PER_USER = 20


def generate_token() -> str:
    return secrets.token_urlsafe(32)


class AuthToken(models.Model):
    """Kirgan foydalanuvchi uchun uzoq muddatli API kaliti.

    Brauzer tokenni localStorage'da saqlaydi va har so'rovda
    `Authorization: Bearer <key>` sarlavhasi bilan yuboradi.
    """

    key = models.CharField(max_length=64, unique=True, default=generate_token, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="auth_tokens")
    created_at = models.DateTimeField(auto_now_add=True)
    last_used_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.user_id}:{self.key[:6]}…"

    @property
    def expired(self) -> bool:
        return self.created_at < timezone.now() - timedelta(days=TOKEN_TTL_DAYS)

    @classmethod
    def issue(cls, user, reuse_key: str = ""):
        """Token beradi; brauzerda allaqachon haqiqiy token bo'lsa — o'shani
        qaytaradi (har login yangi token yaratib, boshqa qurilmalarni
        chiqarib yubormasin). Shu hisobning eski tokenlari tozalanadi."""
        now = timezone.now()
        cls.objects.filter(
            user=user, created_at__lt=now - timedelta(days=TOKEN_TTL_DAYS)
        ).delete()

        if reuse_key:
            existing = cls.objects.filter(user=user, key=reuse_key).first()
            if existing and not existing.expired:
                cls.objects.filter(pk=existing.pk).update(last_used_at=now)
                return existing

        token = cls.objects.create(user=user, last_used_at=now)

        # Eng ko'p ishlatilgan MAX_TOKENS_PER_USER tasidan boshqasini
        # o'chiramiz (kam ishlatilganlari birinchi ketadi).
        stale = list(
            cls.objects.filter(user=user)
            .order_by(Coalesce("last_used_at", "created_at").desc())
            .values_list("id", flat=True)[MAX_TOKENS_PER_USER:]
        )
        if stale:
            cls.objects.filter(id__in=stale).delete()
        return token

    @classmethod
    def purge_expired(cls, days: int = TOKEN_TTL_DAYS) -> int:
        """Muddati o'tgan barcha tokenlarni o'chiradi (kunlik tozalash)."""
        cutoff = timezone.now() - timedelta(days=days)
        deleted, _ = cls.objects.filter(created_at__lt=cutoff).delete()
        return deleted


class EmailVerification(models.Model):
    """Email manzilni tasdiqlash uchun bir martalik token.

    Ro'yxatdan o'tganda yaratiladi va foydalanuvchiga havola yuboriladi.
    Havola bosilganda `used_at` to'ldiriladi — shundan keyin email
    tasdiqlangan hisoblanadi. Google orqali kirganlar avtomatik
    tasdiqlangan deb belgilanadi.
    """

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="email_verifications")
    token = models.CharField(max_length=64, unique=True, default=generate_token, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    used_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.user_id}:{self.token[:6]}…"

    @property
    def expired(self) -> bool:
        # Havola 48 soat amal qiladi
        return self.created_at < timezone.now() - timedelta(hours=48)

    @classmethod
    def issue(cls, user):
        # Eski ishlatilmagan tokenlarni o'chiramiz (spam oldini olish)
        cls.objects.filter(user=user, used_at__isnull=True).delete()
        return cls.objects.create(user=user)

    @classmethod
    def verify(cls, token_value: str):
        """Tokenni tekshiradi va tasdiqlaydi. Muvaffaqiyatli bo'lsa User qaytaradi."""
        ev = cls.objects.select_related("user").filter(token=token_value).first()
        if not ev or ev.used_at is not None or ev.expired:
            return None
        ev.used_at = timezone.now()
        ev.save(update_fields=["used_at"])
        return ev.user

    @classmethod
    def is_verified(cls, user) -> bool:
        return cls.objects.filter(user=user, used_at__isnull=False).exists()

    @classmethod
    def mark_verified(cls, user):
        """Google kabi tashqi provayderdan tasdiqlangan foydalanuvchilar uchun."""
        if not cls.is_verified(user):
            cls.objects.create(user=user, used_at=timezone.now())


class LoginAttempt(models.Model):
    """Parol bilan kirish urinishlari — ketma-ket xatolarni cheklash uchun."""

    identifier = models.CharField(max_length=200, db_index=True)
    ip = models.GenericIPAddressField(null=True, blank=True)
    ok = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.identifier} {'ok' if self.ok else 'fail'}"
