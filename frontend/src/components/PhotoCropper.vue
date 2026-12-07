<template>
  <div v-if="open" class="crop-overlay" role="dialog" aria-modal="true" :aria-label="t('photo.cropTitle')">
    <p class="crop-title">{{ t('photo.cropTitle') }}</p>

    <div
      ref="frameEl"
      class="crop-frame"
      :style="{ borderRadius: radius }"
      @pointerdown="startDrag"
      @pointermove="onDrag"
      @pointerup="endDrag"
      @pointercancel="endDrag"
      @wheel.prevent="onWheel"
    >
      <img ref="imgEl" :src="src" alt="" draggable="false" :style="imgStyle" @load="onLoad" />
    </div>

    <div class="crop-controls">
      <input
        v-model.number="zoom"
        class="crop-zoom"
        type="range"
        min="1"
        max="3"
        step="0.01"
        :aria-label="t('photo.cropZoom')"
        @input="clampPan"
      />
      <p class="crop-hint">{{ t('photo.cropHint') }}</p>
      <div class="crop-actions">
        <button type="button" class="crop-btn" @click="$emit('cancel')">
          {{ t('photo.cropCancel') }}
        </button>
        <button type="button" class="crop-btn is-primary" :disabled="!ready" @click="apply">
          {{ t('photo.cropApply') }}
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, nextTick, onBeforeUnmount, ref, watch } from 'vue'
import { useI18n } from '../i18n/index.js'

/* Telegram uslubidagi kadr tanlash: surish va kattalashtirish orqali kvadrat
   kadrga joylash. Natija kvadrat JPEG — taklifnomada rasm qirqilib qolmaydi.
   Fon (background) rejimida bu oyna umuman ochilmaydi. */

const props = defineProps({
  open: { type: Boolean, default: false },
  src: { type: String, default: '' },
  round: { type: String, default: 'md' },
})

const emit = defineEmits(['cancel', 'apply'])
const { t } = useI18n()

const RADIUS = {
  none: '0px',
  sm: '6%',
  md: '10%',
  lg: '14%',
  xl: '20%',
  full: '50%',
}

const frameEl = ref(null)
const imgEl = ref(null)
const frame = ref(300)
const natural = ref({ w: 0, h: 0 })
const zoom = ref(1)
const pan = ref({ x: 0, y: 0 })
const ready = ref(false)
const dragging = ref(null)

const radius = computed(() => RADIUS[props.round] || RADIUS.md)

/* cover nisbati: kadrni to'liq qoplash uchun eng kichik masshtab */
function coverScale(w, h) {
  return Math.max(frame.value / w, frame.value / h)
}

const imgStyle = computed(() => ({
  transform: `translate3d(${pan.value.x}px, ${pan.value.y}px, 0) scale(${zoom.value})`,
}))

function measure() {
  const el = frameEl.value
  if (!el) return
  frame.value = el.clientWidth || 300
  clampPan()
}

function onLoad() {
  const img = imgEl.value
  if (!img) return
  natural.value = { w: img.naturalWidth, h: img.naturalHeight }
  zoom.value = 1
  pan.value = { x: 0, y: 0 }
  nextTick(measure)
  ready.value = true
}

watch(
  () => props.open,
  (isOpen) => {
    if (!isOpen) return
    ready.value = false
    zoom.value = 1
    pan.value = { x: 0, y: 0 }
    nextTick(() => {
      measure()
      if (imgEl.value && imgEl.value.complete) onLoad()
    })
  },
)

/* Telefon burilganda kadr o'lchami o'zgaradi — qayta o'lchaymiz, aks holda
   kesish hisobi ko'rinishga to'g'ri kelmaydi. */
function onResize() {
  if (props.open) measure()
}
window.addEventListener('resize', onResize)
onBeforeUnmount(() => window.removeEventListener('resize', onResize))

function maxPan() {
  const { w, h } = natural.value
  if (!w || !h) return { x: 0, y: 0 }
  const s = coverScale(w, h) * zoom.value
  return {
    x: Math.max(0, (w * s - frame.value) / 2),
    y: Math.max(0, (h * s - frame.value) / 2),
  }
}

function clampPan() {
  const limit = maxPan()
  pan.value = {
    x: Math.min(limit.x, Math.max(-limit.x, pan.value.x)),
    y: Math.min(limit.y, Math.max(-limit.y, pan.value.y)),
  }
}

function startDrag(event) {
  if (!ready.value) return
  dragging.value = { x: event.clientX, y: event.clientY, px: pan.value.x, py: pan.value.y }
  // Ba'zi brauzerlar/sintetik hodisalarda pointer topilmaydi — surish baribir ishlaydi.
  try {
    event.currentTarget.setPointerCapture?.(event.pointerId)
  } catch {
    /* pointer capture qo'llanmadi */
  }
}

function onDrag(event) {
  if (!dragging.value) return
  const limit = maxPan()
  pan.value = {
    x: Math.min(limit.x, Math.max(-limit.x, dragging.value.px + (event.clientX - dragging.value.x))),
    y: Math.min(limit.y, Math.max(-limit.y, dragging.value.py + (event.clientY - dragging.value.y))),
  }
}

function endDrag() {
  dragging.value = null
}

function onWheel(event) {
  const delta = event.deltaY > 0 ? -0.08 : 0.08
  zoom.value = Math.min(3, Math.max(1, +(zoom.value + delta).toFixed(2)))
  clampPan()
}

/* Kadrda ko'rinib turgan qismni kvadrat rasmga chiqaradi. */
function apply() {
  const img = imgEl.value
  const { w, h } = natural.value
  if (!img || !w || !h) return

  const size = 1200
  const s = coverScale(w, h) * zoom.value
  const side = frame.value / s
  const sx = (w * s - frame.value) / 2 - pan.value.x
  const sy = (h * s - frame.value) / 2 - pan.value.y

  const canvas = document.createElement('canvas')
  canvas.width = size
  canvas.height = size
  const ctx = canvas.getContext('2d')
  if (!ctx) return
  ctx.fillStyle = '#ffffff'
  ctx.fillRect(0, 0, size, size)
  ctx.drawImage(
    img,
    Math.min(Math.max(0, sx / s), w - side),
    Math.min(Math.max(0, sy / s), h - side),
    side,
    side,
    0,
    0,
    size,
    size,
  )
  emit('apply', canvas.toDataURL('image/jpeg', 0.88))
}
</script>

<style scoped>
.crop-overlay {
  position: fixed;
  inset: 0;
  z-index: 90;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 1.1rem;
  padding: 1.2rem;
  overflow-y: auto;
  background: rgba(6, 7, 12, 0.9);
  -webkit-backdrop-filter: blur(18px) saturate(150%);
  backdrop-filter: blur(18px) saturate(150%);
}

.crop-title {
  margin: 0;
  flex: none;
  font-size: 0.95rem;
  font-weight: 600;
  color: #fff;
}

.crop-frame {
  /* flex: none — qisqa ekranda flex element sifatida siqilib, kvadrat
     buzilmasin (aks holda kesish hisobi ko'rinishga mos kelmaydi). */
  flex: none;
  width: min(78vw, 54vh, 440px);
  aspect-ratio: 1 / 1;
  overflow: hidden;
  touch-action: none;
  cursor: grab;
  background: #111;
  border: 1px solid rgba(255, 255, 255, 0.3);
  box-shadow:
    inset 0 0 0 1px rgba(255, 255, 255, 0.12),
    0 30px 70px -30px rgba(0, 0, 0, 0.95);
}
.crop-frame:active {
  cursor: grabbing;
}

.crop-frame img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transform-origin: center;
  user-select: none;
  pointer-events: none;
}

.crop-controls {
  flex: none;
  width: min(78vw, 54vh, 440px);
  display: flex;
  flex-direction: column;
  gap: 0.55rem;
}

.crop-zoom {
  width: 100%;
  accent-color: #a78bfa;
}

.crop-hint {
  margin: 0;
  text-align: center;
  font-size: 0.75rem;
  color: rgba(255, 255, 255, 0.45);
}

.crop-actions {
  display: flex;
  gap: 0.6rem;
  justify-content: center;
}

.crop-btn {
  min-width: 8rem;
  padding: 0.55rem 1.1rem;
  border-radius: 999px;
  border: 1px solid rgba(255, 255, 255, 0.18);
  background: linear-gradient(160deg, rgba(255, 255, 255, 0.14), rgba(255, 255, 255, 0.05));
  -webkit-backdrop-filter: blur(14px) saturate(160%);
  backdrop-filter: blur(14px) saturate(160%);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.3);
  color: #fff;
  font-size: 0.85rem;
  font-weight: 600;
  cursor: pointer;
  transition:
    transform 0.28s cubic-bezier(0.22, 1, 0.36, 1),
    background 0.28s ease,
    box-shadow 0.28s ease;
}
.crop-btn:hover {
  background: linear-gradient(160deg, rgba(255, 255, 255, 0.2), rgba(255, 255, 255, 0.07));
  transform: translateY(-1px);
}
.crop-btn:active {
  transform: scale(0.98);
}
.crop-btn.is-primary {
  border-color: rgba(255, 255, 255, 0.4);
  background: linear-gradient(135deg, rgba(139, 92, 246, 0.9), rgba(232, 121, 249, 0.85));
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.5),
    0 12px 28px -14px rgba(167, 139, 250, 0.9);
}
.crop-btn.is-primary:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>
