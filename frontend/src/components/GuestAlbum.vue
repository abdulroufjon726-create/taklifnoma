<template>
  <div class="album">
    <!-- Ochish tugmasi -->
    <button v-if="!open" type="button" class="album-fab" :aria-label="t('album.open')" @click="toggle">
      <AppIcon name="ph:camera" size="1.15rem" />
      <span>{{ t('album.open') }}</span>
      <b v-if="count" class="album-badge">{{ count }}</b>
    </button>

    <!-- Albom paneli -->
    <div v-else class="album-panel">
      <div class="album-head">
        <span class="album-title"><AppIcon name="ph:users-three" /> {{ t('album.title') }}</span>
        <button type="button" class="album-x" :aria-label="t('album.close')" @click="open = false">✕</button>
      </div>
      <p class="album-sub">{{ tf('album.count', { n: count }) }} · {{ t('album.max') }}</p>

      <div v-if="loading" class="album-empty">{{ t('album.loading') }}</div>
      <div v-else-if="!photos.length" class="album-empty">{{ t('album.empty') }}</div>
      <div v-else class="album-grid">
        <div v-for="p in photos" :key="p.id" class="album-cell">
          <button
            type="button"
            class="album-thumb"
            :style="{ borderRadius: radius }"
            @click="viewPhoto(p.id)"
          >
            <img v-if="p.thumb" :src="p.thumb" alt="" />
          </button>
          <button
            v-if="canManage"
            type="button"
            class="album-del"
            :disabled="deleting === p.id"
            :aria-label="t('album.delete')"
            @click.stop="removePhoto(p)"
          >
            ✕
          </button>
        </div>
      </div>

      <label class="album-add" :class="{ 'is-busy': uploading }">
        <span v-if="uploading">{{ t('album.adding') }}</span>
        <span v-else><AppIcon name="ph:plus" /> {{ t('album.add') }}</span>
        <input type="file" :accept="PHOTO_ACCEPT" class="album-file" :disabled="uploading" @change="onPick" />
      </label>
      <p v-if="error" class="album-err" role="alert">{{ error }}</p>
      <p v-else-if="notice" class="album-ok">{{ notice }}</p>
    </div>

    <!-- Kattaroq ko'rinish -->
    <div v-if="viewer" class="album-viewer" @click.self="viewer = ''">
      <img :src="viewer" alt="" :style="{ borderRadius: radius }" />
      <button type="button" class="album-x album-viewer-x" :aria-label="t('album.close')" @click="viewer = ''">
        ✕
      </button>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import AppIcon from './AppIcon.vue'
import { useI18n } from '../i18n/index.js'
import {
  fetchInvitationPhotos,
  uploadInvitationPhoto,
  fetchInvitationPhoto,
  deleteInvitationPhoto,
} from '../api.js'
import { validatePhotoFile, fileToPhoto, PHOTO_ACCEPT } from '../lib/photo.js'
import { photoRadius } from '../data/catalog.js'

const { t, tf } = useI18n()

const props = defineProps({
  code: { type: String, required: true },
  round: { type: String, default: 'full' },
  /* Taklifnoma egasi bo'lsa — rasmlarni o'chirish tugmasi ko'rinadi */
  canManage: { type: Boolean, default: false },
  editKey: { type: String, default: '' },
})

const open = ref(false)
const loading = ref(true)
const uploading = ref(false)
const photos = ref([])
const count = ref(0)
const error = ref('')
const notice = ref('')
const viewer = ref('')
const deleting = ref(null)

const radius = computed(() => photoRadius(props.round))

function toggle() {
  open.value = !open.value
  if (open.value && !photos.value.length && !loading.value) load()
}

async function load() {
  loading.value = true
  error.value = ''
  try {
    const data = await fetchInvitationPhotos(props.code)
    photos.value = data.results || []
    count.value = typeof data.count === 'number' ? data.count : photos.value.length
  } catch (e) {
    error.value = e.message || t('album.err')
  } finally {
    loading.value = false
  }
}

async function onPick(event) {
  const input = event.target
  const file = input.files && input.files[0]
  input.value = ''
  if (!file || uploading.value) return

  error.value = ''
  notice.value = ''
  const check = validatePhotoFile(file)
  if (!check.ok) {
    error.value = check.reason === 'size' ? t('photo.errSize') : t('photo.errType')
    return
  }

  uploading.value = true
  try {
    const { image, thumb } = await fileToPhoto(file)
    const created = await uploadInvitationPhoto(props.code, { image, thumb })
    photos.value = [created, ...photos.value].slice(0, 60)
    count.value += 1
    notice.value = t('album.added')
  } catch (e) {
    error.value = e.message || t('album.err')
  } finally {
    uploading.value = false
  }
}

async function removePhoto(item) {
  if (deleting.value) return
  if (typeof window !== 'undefined' && !window.confirm(t('album.confirm'))) return
  deleting.value = item.id
  error.value = ''
  notice.value = ''
  try {
    const ok = await deleteInvitationPhoto(props.code, item.id, props.editKey)
    if (ok) {
      photos.value = photos.value.filter((p) => p.id !== item.id)
      count.value = Math.max(0, count.value - 1)
      notice.value = t('album.deleted')
    } else {
      error.value = t('album.deleteErr')
    }
  } catch (e) {
    error.value = e.message || t('album.deleteErr')
  } finally {
    deleting.value = null
  }
}

async function viewPhoto(id) {
  error.value = ''
  try {
    const data = await fetchInvitationPhoto(props.code, id)
    viewer.value = data.image
  } catch (e) {
    error.value = t('album.full')
  }
}

onMounted(() => {
  load()
})
</script>

<style scoped>
.album {
  position: fixed;
  right: 1rem;
  bottom: 1rem;
  z-index: 25;
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 0.6rem;
}

.album-fab {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  border-radius: 999px;
  border: 1px solid rgba(255, 255, 255, 0.22);
  background: linear-gradient(160deg, rgba(255, 255, 255, 0.16), rgba(20, 16, 32, 0.5));
  padding: 0.6rem 1rem;
  font-size: 0.82rem;
  font-weight: 600;
  color: #fff;
  cursor: pointer;
  -webkit-backdrop-filter: blur(16px) saturate(170%);
  backdrop-filter: blur(16px) saturate(170%);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.3);
  transition:
    transform 0.3s cubic-bezier(0.22, 1, 0.36, 1),
    border-color 0.3s ease,
    background 0.3s ease;
}
.album-fab:hover {
  transform: translateY(-2px);
  border-color: rgba(167, 139, 250, 0.7);
}

.album-badge {
  display: grid;
  place-items: center;
  min-width: 1.35rem;
  height: 1.35rem;
  padding: 0 0.3rem;
  border-radius: 999px;
  background: linear-gradient(135deg, #f5c451, #a78bfa);
  color: #140a25;
  font-size: 0.7rem;
  font-weight: 800;
}

.album-panel {
  width: min(92vw, 340px);
  max-height: 68vh;
  display: flex;
  flex-direction: column;
  gap: 0.55rem;
  border-radius: 1.2rem;
  border: 1px solid rgba(255, 255, 255, 0.2);
  background:
    radial-gradient(120% 90% at 10% -10%, rgba(255, 255, 255, 0.2), transparent 55%),
    linear-gradient(160deg, rgba(46, 38, 68, 0.72), rgba(14, 11, 26, 0.78));
  padding: 0.9rem;
  -webkit-backdrop-filter: blur(22px) saturate(170%);
  backdrop-filter: blur(22px) saturate(170%);
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.3),
    0 24px 50px -24px rgba(0, 0, 0, 0.95);
  animation: fadeUp 0.32s cubic-bezier(0.22, 1, 0.36, 1) both;
}

.album-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.5rem;
}

.album-title {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.92rem;
  font-weight: 600;
}

.album-x {
  display: grid;
  place-items: center;
  width: 1.9rem;
  height: 1.9rem;
  border: 0;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.08);
  color: rgba(255, 255, 255, 0.75);
  cursor: pointer;
}
.album-x:hover {
  background: rgba(255, 255, 255, 0.16);
  color: #fff;
}

.album-sub {
  margin: 0;
  font-size: 0.7rem;
  color: rgba(255, 255, 255, 0.45);
}

.album-empty {
  padding: 1rem 0.4rem;
  text-align: center;
  font-size: 0.8rem;
  color: rgba(255, 255, 255, 0.5);
}

.album-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 0.4rem;
  overflow-y: auto;
  overscroll-behavior: contain;
  padding-right: 0.15rem;
}

.album-cell {
  position: relative;
  min-width: 0;
}

.album-del {
  position: absolute;
  top: 0.2rem;
  right: 0.2rem;
  display: grid;
  place-items: center;
  width: 1.5rem;
  height: 1.5rem;
  padding: 0;
  border: 0;
  border-radius: 999px;
  background: rgba(220, 38, 38, 0.9);
  color: #fff;
  font-size: 0.7rem;
  cursor: pointer;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.5);
}
.album-del:disabled {
  opacity: 0.5;
  cursor: progress;
}

.album-thumb {
  position: relative;
  aspect-ratio: 1 / 1;
  overflow: hidden;
  padding: 0;
  border: 1px solid rgba(255, 255, 255, 0.12);
  background: rgba(255, 255, 255, 0.05);
  cursor: pointer;
}
.album-thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.album-add {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.4rem;
  min-height: 2.4rem;
  border-radius: 0.85rem;
  border: 1px solid rgba(200, 180, 255, 0.5);
  background: linear-gradient(135deg, rgba(139, 92, 246, 0.5), rgba(232, 121, 249, 0.35));
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.4);
  font-size: 0.82rem;
  font-weight: 600;
  color: #fff;
  cursor: pointer;
  transition: transform 0.3s cubic-bezier(0.22, 1, 0.36, 1), background 0.3s ease;
}
.album-add:hover:not(.is-busy) {
  transform: translateY(-1px);
  background: linear-gradient(135deg, rgba(139, 92, 246, 0.62), rgba(232, 121, 249, 0.45));
}
.album-add.is-busy {
  opacity: 0.6;
  cursor: progress;
}
.album-file {
  display: none;
}

.album-err {
  margin: 0;
  font-size: 0.72rem;
  color: #fca5a5;
}
.album-ok {
  margin: 0;
  font-size: 0.72rem;
  color: #86efac;
}

.album-viewer {
  position: fixed;
  inset: 0;
  z-index: 70;
  display: grid;
  place-items: center;
  padding: 1rem;
  background: rgba(0, 0, 0, 0.82);
  -webkit-backdrop-filter: blur(14px);
  backdrop-filter: blur(14px);
  animation: fadeUp 0.25s ease both;
}
.album-viewer img {
  max-width: min(92vw, 900px);
  max-height: 82vh;
  object-fit: contain;
}
.album-viewer-x {
  position: absolute;
  top: 1rem;
  right: 1rem;
}
</style>
