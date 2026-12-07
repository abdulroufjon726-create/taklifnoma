#!/usr/bin/env bash
# =============================================================================
#  Kunlik kesh tozalash (Linux / macOS / Termux / Windows Git Bash)
#
#  Faqat KESHLARNI tozalaydi. Ma'lumotlarga (taklifnomalar, bazadagi rasmlar,
#  db.sqlite3, media, migrations) HECH QACHON tegmaydi.
#
#  Tozalanadi:
#    - Python:  __pycache__ papkalari va *.pyc fayllar
#    - Django:  kesh (cache.clear) va muddati o'tgan sessiyalar (clearsessions)
#    - Vite:    frontend/node_modules/.vite va .cache (qayta yig'iladi)
#
#  Ishlatish:
#    ./scripts/daily-cache-clean.sh              # tozalash
#    ./scripts/daily-cache-clean.sh --dry-run    # faqat ko'rsatish, o'chirmaydi
#
#  Har kuni avtomatik:
#    cron:     0 3 * * * /path/taklifnoma/scripts/daily-cache-clean.sh
#    Render:   Cron Job -> Command: bash scripts/daily-cache-clean.sh
#  Windows:   scripts/daily-cache-clean.ps1 (Task Scheduler) dan foydalaning.
# =============================================================================
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
LOG="$ROOT/cache-clean.log"
DRY=0

for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY=1 ;;
    -h|--help) sed -n '2,24p' "$0"; exit 0 ;;
    *) echo "Noma'lum argument: $arg" >&2; exit 2 ;;
  esac
done

# Himoya: faqat shu nomdagi kesh papkalari o'chiriladi (db/media hech qachon).
is_cache_dir() {
  case "$(basename "$1")" in
    __pycache__|.vite|.cache) return 0 ;;
    *) return 1 ;;
  esac
}

removed_dirs=0
removed_files=0

count_dir() { echo $((removed_dirs + 1)); }

log_line() {
  mkdir -p "$(dirname "$LOG")"
  printf '%s  %s\n' "$(date '+%Y-%m-%d %H:%M:%S')" "$*" >> "$LOG"
}

# Eski log juda kattalashmasin (bu log — kesh emas, lekin 200 KB yetarli).
if [ -f "$LOG" ] && [ "$(wc -c < "$LOG")" -gt 204800 ]; then
  tail -n 400 "$LOG" > "$LOG.tmp" && mv "$LOG.tmp" "$LOG"
fi

# ---- 1) __pycache__ / *.pyc (venv va node_modules'dan tashqari) -------------
while IFS= read -r dir; do
  [ -z "$dir" ] && continue
  is_cache_dir "$dir" || continue
  if [ "$DRY" = "1" ]; then
    echo "[dry] papka: ${dir#"$ROOT"/}"
  else
    rm -rf -- "$dir"
  fi
  removed_dirs=$((removed_dirs + 1))
done < <(find "$ROOT" -type d -name __pycache__ \
  -not -path "*/node_modules/*" -not -path "*/.venv/*" -not -path "*/venv/*" 2>/dev/null)

if [ "$DRY" = "1" ]; then
  while IFS= read -r f; do
    [ -z "$f" ] && continue
    echo "[dry] fayl: ${f#"$ROOT"/}"
    removed_files=$((removed_files + 1))
  done < <(find "$ROOT" -type f -name '*.pyc' \
    -not -path "*/node_modules/*" -not -path "*/.venv/*" -not -path "*/venv/*" 2>/dev/null)
else
  while IFS= read -r f; do
    [ -z "$f" ] && continue
    rm -f -- "$f"
    removed_files=$((removed_files + 1))
  done < <(find "$ROOT" -type f -name '*.pyc' \
    -not -path "*/node_modules/*" -not -path "*/.venv/*" -not -path "*/venv/*" 2>/dev/null)
fi

# ---- 2) Vite / Node kesh papkalari ------------------------------------------
for dir in "$ROOT/frontend/node_modules/.vite" "$ROOT/frontend/node_modules/.cache" "$ROOT/frontend/.vite"; do
  [ -d "$dir" ] || continue
  is_cache_dir "$dir" || continue
  if [ "$DRY" = "1" ]; then
    echo "[dry] papka: ${dir#"$ROOT"/}"
  else
    rm -rf -- "$dir"
  fi
  removed_dirs=$((removed_dirs + 1))
done

# ---- 3) Django kesh + muddati o'tgan sessiyalar -----------------------------
# Python topilsa ishlaydi; topilmasa jim o'tkazib yuboriladi.
PY=""
for candidate in python3 python py; do
  if command -v "$candidate" >/dev/null 2>&1; then
    PY="$candidate"
    break
  fi
done

if [ -n "$PY" ] && [ -f "$ROOT/backend/manage.py" ]; then
  cd "$ROOT/backend"
  export PYTHONUTF8=1 PYTHONIOENCODING=utf-8
  if [ "$DRY" = "1" ]; then
    echo "[dry] Django: cache.clear() + clearsessions"
  else
    if "$PY" manage.py shell -c \
      "from django.core.cache import cache; cache.clear(); print('cache: tozalandi')" 2>/dev/null; then
      :
    else
      echo "Django keshini tozalab bo'lmadi (o'tkazib yuborildi)" >&2
    fi
    # clearsessions FAQAT muddati o'tgan sessiyalarni o'chiradi — ma'lumot emas.
    "$PY" manage.py clearsessions >/dev/null 2>&1 || true
  fi
fi

summary="papka: $removed_dirs, fayl: $removed_files"
if [ "$DRY" = "1" ]; then
  echo "Sinov rejimi (hech narsa o'chirilmadi) — $summary"
else
  echo "Kesh tozalandi — $summary"
  log_line "kesh tozalandi — $summary"
fi
