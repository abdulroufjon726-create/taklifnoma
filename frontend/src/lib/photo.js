/* ==========================================================================
   Rasm bilan ishlash: fayl tekshiruvi va brauzerda siqish.
   Katta telefon rasmlari (5 MB gacha) yuborishdan oldin kichraytiriladi —
   taklifnoma sahifasi tez ochiladi va albom og'irlashmaydi.
   ========================================================================== */

export const MAX_PHOTO_BYTES = 5 * 1024 * 1024
export const PHOTO_ACCEPT = 'image/jpeg,image/png,image/webp'

/** Faylni tekshirish: turi va hajmi (5 MB). */
export function validatePhotoFile(file) {
  if (!file) return { ok: false, reason: 'type' }
  const type = String(file.type || '').toLowerCase()
  if (!/^image\/(jpeg|jpg|png|webp|gif)$/.test(type)) return { ok: false, reason: 'type' }
  if (file.size > MAX_PHOTO_BYTES) return { ok: false, reason: 'size' }
  return { ok: true }
}

function loadImage(file) {
  return new Promise((resolve, reject) => {
    const url = URL.createObjectURL(file)
    const img = new Image()
    img.onload = () => {
      URL.revokeObjectURL(url)
      resolve(img)
    }
    img.onerror = () => {
      URL.revokeObjectURL(url)
      reject(new Error('read'))
    }
    img.src = url
  })
}

function toDataUrl(img, maxSide, quality) {
  const w0 = img.naturalWidth || img.width
  const h0 = img.naturalHeight || img.height
  if (!w0 || !h0) return ''
  const scale = Math.min(1, maxSide / Math.max(w0, h0))
  const w = Math.max(1, Math.round(w0 * scale))
  const h = Math.max(1, Math.round(h0 * scale))
  const canvas = document.createElement('canvas')
  canvas.width = w
  canvas.height = h
  const ctx = canvas.getContext('2d')
  if (!ctx) return ''
  // Shaffof PNG oq fonga qo'yiladi — JPEG shaffoflikni qo'llab-quvvatlamaydi.
  ctx.fillStyle = '#ffffff'
  ctx.fillRect(0, 0, w, h)
  ctx.drawImage(img, 0, 0, w, h)
  return canvas.toDataURL('image/jpeg', quality)
}

/**
 * Tanlangan faylni ikkita tayyor rasmga aylantiradi:
 *  - image — taklifnomadagi katta rasm (1400px)
 *  - thumb — albomdagi kichik nusxa (320px)
 */
export async function fileToPhoto(
  file,
  { maxSide = 1400, quality = 0.82, thumbSide = 320, thumbQuality = 0.6 } = {},
) {
  const img = await loadImage(file)
  const image = toDataUrl(img, maxSide, quality)
  const thumb = toDataUrl(img, thumbSide, thumbQuality)
  if (!image || !thumb) throw new Error('read')
  return { image, thumb }
}
