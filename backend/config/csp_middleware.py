"""Content-Security-Policy sarlavhasini har bir javobga qo'shadi.

Django o'zida CSP middleware'ini bermaydi, shuning uchun kichik wrapper
orqali barcha javoblarga (API + SPA) bir xil siyosat qo'llanadi.
"""

import os

# Standart siyosat: skript/stil faqat o'z manbadan, rasm/data/blob/https,
# shriftlar Google Fonts'dan, xarita (Leaflet) OpenStreetMap'dan.
_DEFAULT_CSP = (
    "default-src 'self'; "
    "script-src 'self' 'unsafe-inline'; "
    "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
    "font-src 'self' https://fonts.gstatic.com; "
    "img-src 'self' data: blob: https:; "
    "connect-src 'self' https://taklifnoma-1.onrender.com "
    "https://*.tile.openstreetmap.org https://nominatim.openstreetmap.org; "
    "frame-ancestors 'none'; base-uri 'self'; form-action 'self'; "
    "object-src 'none'; upgrade-insecure-requests"
)


class ContentSecurityPolicyMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.policy = os.environ.get("DJANGO_CSP", _DEFAULT_CSP).strip()

    def __call__(self, request):
        response = self.get_response(request)
        # Agar view o'zi CSP qo'ygan bo'lsa — ustiga yozmaymiz.
        if "Content-Security-Policy" not in response:
            response["Content-Security-Policy"] = self.policy
        # Qo'shimcha himoya sarlavhalari (SecurityMiddleware ba'zilarini beradi,
        # lekin aniq bo'lishi uchun bu yerda ham qo'yamiz).
        response.setdefault("X-Content-Type-Options", "nosniff")
        response.setdefault("X-Frame-Options", "DENY")
        response.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
        response.setdefault(
            "Permissions-Policy",
            "camera=(), microphone=(), geolocation=(self), payment=()",
        )
        return response
