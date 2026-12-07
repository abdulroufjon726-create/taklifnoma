import hashlib
import logging
import secrets

from django.conf import settings
from django.core.cache import cache
from django.db import connection, transaction
from django.db.models import F, Sum
from django.db.models.functions import Length
from django.utils import timezone
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.exceptions import NotFound

from accounts.auth import user_from_request

from .models import Invitation, InvitationPhoto, KeepAlivePing
from .serializers import (
    InvitationCreateSerializer,
    InvitationPhotoCreateSerializer,
    InvitationPhotoSerializer,
    InvitationSerializer,
)

logger = logging.getLogger(__name__)

# Bitta taklifnomadagi mehmon rasmlari chegarasi (albom og'irlashmasin).
PHOTO_LIMIT = 60
# Albomning jami hajmi (to'liq nusxa + kichik nusxa). Sonlar chegarasi yetarli
# emas: 60 ta 5 MB rasm bitta taklifnomada ~300 MB bo'lardi va anonim
# yuklash orqali bazani to'ldirib qo'yardi. Shuning uchun jami hajm ham
# cheklanadi — joriy rasmlar hajmi shundan oshsa yangi rasm qabul qilinmaydi.
TOTAL_PHOTO_BYTES = 24 * 1024 * 1024
# Bir IP'dan soatiga qabul qilinadigan rasm soni (anonim spam'ga qarshi).
PHOTO_IP_LIMIT = 20
PHOTO_IP_WINDOW = 60 * 60


@api_view(["GET"])
@permission_classes([AllowAny])
def health(request):
    """Health-check: servis va baza tirikmi (Render health probe).

    Postgres sozlangan bo'lsa — faqat Postgres hisobga olinadi: u ishlamasa
    503 qaytadi (SQLite'ga jimgina o'tish yo'q), shuning uchun muammo deployda
    darhol ko'rinadi.
    """
    engine = str(settings.DATABASES["default"].get("ENGINE", "")).rsplit(".", 1)[-1]
    expects_postgres = settings.DATABASE_URL.startswith(("postgres://", "postgresql://"))
    body = {
        "status": "ok",
        "database": "ok",
        "engine": engine,
        "expected": "postgresql" if expects_postgres else "sqlite",
    }
    migration_error = getattr(settings, "MIGRATION_ERROR", "")
    if migration_error:
        body["migration_error"] = migration_error

    if expects_postgres and engine != "postgresql":
        body.update(
            status="error",
            database="down",
            error="Postgres sozlangan, lekin ulanish ishlatilmayapti.",
        )
        return Response(body, status=status.HTTP_503_SERVICE_UNAVAILABLE)

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
    except Exception as exc:
        logger.exception("Health check failed")
        body.update(
            status="error",
            database="down",
            error=" ".join(str(exc).split())[:300],
        )
        return Response(body, status=status.HTTP_503_SERVICE_UNAVAILABLE)

    # Keep-alive izi: pinger'lar `X-Keep-Warm: phone|windows|linux|github`
    # yuboradi. Faqat shunday so'rovlar yoziladi — Render'ning o'z probe'i va
    # brauzer so'rovlari yozuvni yangilamaydi, aks holda "oxirgi ping" yolg'on
    # ko'rsatardi.
    source = (request.headers.get("X-Keep-Warm") or "").strip().lower()[:32]
    sources = {}
    try:
        if source:
            KeepAlivePing.objects.update_or_create(source=source)
        rows = KeepAlivePing.objects.all()[:10]
        now = timezone.now()
        for row in rows:
            sources[row.source] = {
                "at": row.seen_at.isoformat(),
                "age_seconds": int((now - row.seen_at).total_seconds()),
            }
        last = max(rows, key=lambda r: r.seen_at, default=None)
    except Exception:
        logger.warning("keep-alive izini yozib bo'lmadi", exc_info=True)
        now = timezone.now()
        last = None

    # Har bir manba alohida: GitHub pinger'i eng yangi bo'lsa ham telefon
    # holatini `.keep_warm.phone.age_seconds` dan o'qish mumkin.
    body["keep_warm"] = sources
    body["last_ping"] = (
        {
            "source": last.source,
            "at": last.seen_at.isoformat(),
            "age_seconds": sources[last.source]["age_seconds"],
        }
        if last
        else None
    )
    body["now"] = now.isoformat()
    return Response(body)


@api_view(["POST"])
@permission_classes([AllowAny])
def invitation_create(request):
    """
    Create a new invitation and return its unique code.
    NOTE: there is intentionally no GET list endpoint — invitations are
    reachable only via their exact code (privacy requirement).
    """
    user = user_from_request(request)
    if not user:
        return Response(
            {"detail": "Taklifnoma yaratish uchun Google bilan kiring."},
            status=status.HTTP_401_UNAUTHORIZED,
        )
    serializer = InvitationCreateSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    invitation = serializer.save(owner=user)
    data = dict(InvitationSerializer(invitation, context={"request": request}).data)
    # Tahrirlash kaliti faqat yaratuvchiga qaytariladi (GET'da hech qachon)
    data["edit_key"] = invitation.edit_key
    return Response(data, status=status.HTTP_201_CREATED)


@api_view(["GET", "PATCH", "DELETE"])
@permission_classes([AllowAny])
def invitation_detail(request, code):
    """Kod bo'yicha taklifnoma. PATCH/DELETE — egasi yoki edit_key bilan."""
    normalized = "".join(ch for ch in code.upper() if ch.isalnum())
    if len(normalized) != 8:
        raise NotFound("Bunday kodli taklifnoma topilmadi.")
    try:
        invitation = Invitation.objects.get(code=normalized)
    except Invitation.DoesNotExist:
        raise NotFound("Bunday kodli taklifnoma topilmadi.")

    if request.method in ("PATCH", "DELETE"):
        user = user_from_request(request)
        is_owner = bool(user and invitation.owner_id == user.id)
        if not is_owner:
            key = request.headers.get("X-Edit-Key", "")
            if not key or not secrets.compare_digest(key, invitation.edit_key):
                return Response(
                    {"detail": "Bu taklifnomani o'zgartirish huquqi yo'q."},
                    status=status.HTTP_403_FORBIDDEN,
                )

        if request.method == "DELETE":
            invitation.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)

        serializer = InvitationCreateSerializer(invitation, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(InvitationSerializer(invitation, context={"request": request}).data)

    # Fon yangilanishi (?noview=1) ko'rishlar sonini oshirmaydi — rasmda
    # keshni yengillashtirish uchun ishlatiladi.
    if request.query_params.get("noview") == "1":
        return Response(InvitationSerializer(invitation, context={"request": request}).data)

    # Atomar oshirish: bir vaqtda ochgan mehmonlar hisobni yo'qotmaydi.
    Invitation.objects.filter(pk=invitation.pk).update(views=F("views") + 1)
    invitation.views += 1
    return Response(InvitationSerializer(invitation, context={"request": request}).data)


@api_view(["GET"])
@permission_classes([AllowAny])
def invitation_mine(request):
    """Kirgan foydalanuvchining barcha taklifnomalari (yangi → eski)."""
    user = user_from_request(request)
    if not user:
        return Response(
            {"detail": "Kirish talab qilinadi."}, status=status.HTTP_401_UNAUTHORIZED
        )
    items = (
        Invitation.objects.filter(owner=user)
        .only(
            "code",
            "event_type",
            "category",
            "first_name",
            "last_name",
            "from_name",
            "to_name",
            "event_at",
            "place",
            "place_lat",
            "place_lng",
            "theme",
            "ambient_effects",
            "particle_effects",
            "text_anim",
            "card_anim",
            "texts",
            "fonts",
            "photo",
            "photo_position",
            "photo_round",
            "photo_size",
            "guest_photos",
            "guest_photo_round",
            "views",
            "created_at",
        )[:200]
    )
    data = InvitationSerializer(items, many=True, context={"request": request}).data
    return Response({"count": len(data), "results": data})


@api_view(["POST"])
@permission_classes([AllowAny])
def invitation_claim(request, code):
    """Login'dan oldin yaratilgan (egasiz) taklifnomani hisobga bog'lash.

    Faqat o'sha qurilmada saqlangan edit_key bilan — begona odam boshqa
    taklifnomani o'z hisobiga tortib ola olmaydi.
    """
    user = user_from_request(request)
    if not user:
        return Response({"detail": "Kirish talab qilinadi."}, status=status.HTTP_401_UNAUTHORIZED)

    normalized = "".join(ch for ch in code.upper() if ch.isalnum())
    if len(normalized) != 8:
        raise NotFound("Bunday kodli taklifnoma topilmadi.")
    try:
        invitation = Invitation.objects.get(code=normalized)
    except Invitation.DoesNotExist:
        raise NotFound("Bunday kodli taklifnoma topilmadi.")

    if invitation.owner_id == user.id:
        return Response(InvitationSerializer(invitation).data)
    if invitation.owner_id:
        return Response(
            {"detail": "Bu taklifnoma boshqa hisobga bog'langan."},
            status=status.HTTP_409_CONFLICT,
        )

    key = request.headers.get("X-Edit-Key", "")
    if not key or not secrets.compare_digest(key, invitation.edit_key):
        return Response(
            {"detail": "Tahrirlash kaliti noto'g'ri."},
            status=status.HTTP_403_FORBIDDEN,
        )

    invitation.owner = user
    invitation.save(update_fields=["owner"])
    return Response(InvitationSerializer(invitation, context={"request": request}).data)


def _client_ip(request):
    forwarded = request.META.get("HTTP_X_FORWARDED_FOR", "")
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.META.get("REMOTE_ADDR", "")


def _photo_ip_allowed(request):
    """Bitta IP'dan soatiga PHOTO_IP_LIMIT tadan ko'p rasm qabul qilinmasin.

    IP manzilning o'zi saqlanmaydi — faqat kalit uchun xesh ishlatiladi.
    """
    ip = _client_ip(request)
    if not ip:
        return True
    key = "photo-upload:" + hashlib.sha256(ip.encode()).hexdigest()[:32]
    cache.add(key, 0, PHOTO_IP_WINDOW)
    try:
        used = cache.incr(key)
    except ValueError:
        # Kalit oraliqda eskirgan bo'lsa — yangidan boshlaymiz.
        cache.set(key, 1, PHOTO_IP_WINDOW)
        used = 1
    return used <= PHOTO_IP_LIMIT


def _photo_bytes_total(invitation):
    """Albomdagi rasmlarning jami hajmi (belgi = bayt, base64 ASCII)."""
    total = invitation.photos.aggregate(
        total=Sum(Length("image") + Length("thumb"))
    )["total"]
    return int(total or 0)


def _invitation_by_code(code):
    """Kod bo'yicha taklifnoma yoki 404 (faqat shu kod bilan ochiladi)."""
    normalized = "".join(ch for ch in code.upper() if ch.isalnum())
    if len(normalized) != 8:
        raise NotFound("Bunday kodli taklifnoma topilmadi.")
    try:
        return Invitation.objects.get(code=normalized)
    except Invitation.DoesNotExist:
        raise NotFound("Bunday kodli taklifnoma topilmadi.")


@api_view(["GET", "POST"])
@permission_classes([AllowAny])
def invitation_photos(request, code):
    """Jamoa albomi: mehmonlar qo'shgan rasmlar.

    GET  — kichik nusxalar ro'yxati (rasmlar soni bilan).
    POST — yangi rasm; faqat "mehmonlar rasm qo'sha oladi" yoqilgan bo'lsa.
    Kodni bilgan har bir mehmon rasm qo'sha oladi — login talab qilinmaydi
    (jamoa/to'y rasmlari uchun shu kerak).
    """
    invitation = _invitation_by_code(code)

    if request.method == "GET":
        if not invitation.guest_photos:
            return Response({"enabled": False, "count": 0, "results": []})
        items = invitation.photos.all()[:PHOTO_LIMIT]
        return Response(
            {
                "enabled": True,
                "count": invitation.photos.count(),
                "results": InvitationPhotoSerializer(items, many=True).data,
            }
        )

    if not invitation.guest_photos:
        return Response(
            {"detail": "Bu taklifnomaga rasm qo'shish yopilgan."},
            status=status.HTTP_403_FORBIDDEN,
        )
    serializer = InvitationPhotoCreateSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    payload = serializer.validated_data
    incoming = len(payload.get("image") or "") + len(payload.get("thumb") or "")

    # Tekshiruv va yozish bitta tranzaksiyada: ikki mehmon bir vaqtda
    # yuklasa ham jami hajm chegarasidan oshib ketmaydi.
    with transaction.atomic():
        locked = Invitation.objects.select_for_update().get(pk=invitation.pk)
        if locked.photos.count() >= PHOTO_LIMIT:
            return Response(
                {"detail": f"Albom to'lgan — {PHOTO_LIMIT} tagacha rasm qo'shish mumkin."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        used = _photo_bytes_total(locked)
        if used + incoming > TOTAL_PHOTO_BYTES:
            return Response(
                {
                    "detail": (
                        f"Albomning jami hajmi to'lgan — {TOTAL_PHOTO_BYTES // (1024 * 1024)} MB "
                        "dan oshib ketadi. Avval eski rasmlarni o'chiring."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )
        if not _photo_ip_allowed(request):
            return Response(
                {"detail": "Juda ko'p rasm yuklandi. Iltimos, bir soatdan so'ng qayta urinib ko'ring."},
                status=status.HTTP_429_TOO_MANY_REQUESTS,
            )
        photo = serializer.save(invitation=locked)

    return Response(InvitationPhotoSerializer(photo).data, status=status.HTTP_201_CREATED)


@api_view(["GET", "DELETE"])
@permission_classes([AllowAny])
def invitation_photo_detail(request, code, pk):
    """Bitta rasm: to'liq nusxasi (GET) yoki o'chirish (DELETE).

    O'chirish faqat taklifnoma egasi (kirgan foydalanuvchi) yoki
    tahrirlash kaliti (X-Edit-Key) egasiga ruxsat etiladi — mehmonlar
    boshqalarning rasmlarini o'chira olmaydi.
    """
    invitation = _invitation_by_code(code)
    try:
        photo = invitation.photos.get(pk=pk)
    except InvitationPhoto.DoesNotExist:
        raise NotFound("Rasm topilmadi.")

    if request.method == "DELETE":
        user = user_from_request(request)
        is_owner = bool(user and invitation.owner_id == user.id)
        if not is_owner:
            key = request.headers.get("X-Edit-Key", "")
            if not key or not secrets.compare_digest(key, invitation.edit_key):
                return Response(
                    {"detail": "Bu rasmni faqat taklifnoma egasi o'chira oladi."},
                    status=status.HTTP_403_FORBIDDEN,
                )
        photo.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    if not invitation.guest_photos:
        raise NotFound("Rasm topilmadi.")
    return Response({"id": photo.id, "author": photo.author, "image": photo.image})


# DRF scoped rate limits (spam va brute-force'ga qarshi)
invitation_create.throttle_scope = "create"
invitation_claim.throttle_scope = "claim"
invitation_photos.throttle_scope = "upload"
