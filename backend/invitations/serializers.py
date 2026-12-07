import re

from rest_framework import serializers

from accounts.auth import user_from_request

from .models import Invitation, InvitationPhoto

# Rasm chegarasi: 5 MB (brauzerda siqiladi, lekin server ham tekshiradi).
MAX_PHOTO_BYTES = 5 * 1024 * 1024
# data URL: "data:image/jpeg;base64,...." — faqat shu format qabul qilinadi.
IMAGE_DATA_RE = re.compile(r"^data:image/(?:jpeg|jpg|png|webp|gif);base64,([A-Za-z0-9+/=]+)$")

PHOTO_POSITIONS = ("top", "afterNames", "beforeTexts", "beforeWhen", "bottom", "background")
PHOTO_ROUNDS = ("none", "sm", "md", "lg", "xl", "full")
PHOTO_SIZES = ("sm", "md", "lg")


def clean_image_data(value, label="Rasm", required=True):
    """data URL'ni tekshiradi: format, o'lcham (5 MB) va bo'shlik."""
    if value in (None, ""):
        if required:
            raise serializers.ValidationError(f"{label} yuborilmagan.")
        return ""
    if not isinstance(value, str):
        raise serializers.ValidationError(f"{label} noto'g'ri formatda.")
    value = value.strip()
    match = IMAGE_DATA_RE.match(value)
    if not match:
        raise serializers.ValidationError(
            f"{label} formati noto'g'ri (JPEG, PNG yoki WebP kerak)."
        )
    payload = match.group(1)
    # base64: har 4 belgi ~3 bayt
    size = len(payload) * 3 // 4
    if size > MAX_PHOTO_BYTES:
        raise serializers.ValidationError(f"{label} hajmi 5 MB dan oshmasligi kerak.")
    return value


class InvitationCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Invitation
        fields = [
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
        ]

    def validate_first_name(self, value):
        value = (value or "").strip()
        if not value:
            raise serializers.ValidationError("Ismni kiriting.")
        return value

    def validate_place_lat(self, value):
        if value is None:
            return None
        if not -90 <= value <= 90:
            raise serializers.ValidationError("Kenglik -90..90 oralig'ida bo'lishi kerak.")
        return value

    def validate_place_lng(self, value):
        if value is None:
            return None
        if not -180 <= value <= 180:
            raise serializers.ValidationError("Uzunlik -180..180 oralig'ida bo'lishi kerak.")
        return value

    def validate_event_at(self, value):
        if value is None:
            raise serializers.ValidationError("Tadbir vaqtini kiriting.")
        return value

    def validate_category(self, value):
        value = (value or "").strip()
        if len(value) > 30:
            raise serializers.ValidationError("Kategoriya nomi juda uzun.")
        return value

    def validate_texts(self, value):
        if not isinstance(value, list):
            raise serializers.ValidationError("Matnlar ro'yxat bo'lishi kerak.")
        cleaned = []
        for item in value[:20]:
            if not isinstance(item, str):
                continue
            item = item.strip()
            if item:
                cleaned.append(item[:300])
        return cleaned

    def validate_fonts(self, value):
        """Har bir matn uchun shrift tanlovi: {"salute", "names", "from", "texts"}."""
        if value in (None, ""):
            return {}
        if not isinstance(value, dict):
            raise serializers.ValidationError("Shriftlar obyekt bo'lishi kerak.")
        allowed = {"cormorant", "playfair", "lora", "montserrat", "vibes"}

        def clean(font_id):
            return font_id if isinstance(font_id, str) and font_id in allowed else ""

        texts = value.get("texts") or []
        if not isinstance(texts, list):
            texts = []
        return {
            "salute": clean(value.get("salute")),
            "names": clean(value.get("names")),
            "from": clean(value.get("from")),
            "texts": [clean(t) for t in texts[:20]],
        }

    def validate_photo(self, value):
        # PATCH'da rasm yuborilmasa — mavjudi saqlanib qoladi.
        return clean_image_data(value, required=False)

    def validate_photo_position(self, value):
        value = (value or "bottom").strip()
        if value not in PHOTO_POSITIONS:
            raise serializers.ValidationError("Rasm joyi noto'g'ri tanlangan.")
        return value

    def validate_photo_round(self, value):
        value = (value or "md").strip()
        if value not in PHOTO_ROUNDS:
            raise serializers.ValidationError("Rasm shakli noto'g'ri tanlangan.")
        return value

    def validate_guest_photo_round(self, value):
        value = (value or "full").strip()
        if value not in PHOTO_ROUNDS:
            raise serializers.ValidationError("Albom rasmi shakli noto'g'ri tanlangan.")
        return value

    def validate_photo_size(self, value):
        value = (value or "md").strip()
        if value not in PHOTO_SIZES:
            raise serializers.ValidationError("Rasm o'lchami noto'g'ri tanlangan.")
        return value

    def validate(self, attrs):
        for key in ("ambient_effects", "particle_effects"):
            value = attrs.get(key) or []
            if not isinstance(value, list) or len(value) > 12:
                raise serializers.ValidationError({key: "Noto'g'ri effektlar ro'yxati."})
        return attrs


class InvitationSerializer(serializers.ModelSerializer):
    # Joriy so'rov egasi bo'lsa true — sahifada albom rasmlarini o'chirish
    # tugmasi shu maydonga qarab ko'rsatiladi.
    can_manage = serializers.SerializerMethodField()

    class Meta:
        model = Invitation
        fields = [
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
            "can_manage",
            "views",
            "created_at",
        ]

    def get_can_manage(self, obj):
        request = self.context.get("request")
        if request is None or obj is None:
            return False
        user = user_from_request(request)
        return bool(user and obj.owner_id == user.id)


class InvitationPhotoSerializer(serializers.ModelSerializer):
    """Albom ro'yxati — faqat kichik nusxa (to'liq rasm alohida so'raladi)."""

    class Meta:
        model = InvitationPhoto
        fields = ["id", "author", "thumb", "created_at"]


class InvitationPhotoCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = InvitationPhoto
        fields = ["image", "thumb", "author"]

    def validate_image(self, value):
        return clean_image_data(value, label="Rasm", required=True)

    def validate_thumb(self, value):
        return clean_image_data(value, label="Kichik rasm", required=False)

    def validate_author(self, value):
        return (value or "").strip()[:60]
