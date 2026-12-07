<template>
  <div class="page-bg">
    <div class="orb orb-1"></div>
    <div class="orb orb-2"></div>
    <div class="grain"></div>
  </div>

  <SiteHeader />

  <main class="auth-wrap">
    <div class="glass card auth-card text-center">
      <div v-if="status === 'loading'" class="auth-spinner mx-auto mb-5"></div>
      <h1 class="auth-title">{{ title }}</h1>
      <p class="auth-sub">{{ message }}</p>

      <div class="prof-actions" style="justify-content: center; margin-top: 1.4rem">
        <RouterLink to="/login" class="btn btn-primary">Kirish sahifasiga</RouterLink>
        <RouterLink to="/" class="btn btn-ghost">Bosh sahifa</RouterLink>
      </div>
    </div>
  </main>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'

import { verifyEmail } from '../auth.js'
import SiteHeader from '../components/SiteHeader.vue'

const route = useRoute()
const status = ref('loading')
const title = ref('Email tekshirilmoqda…')
const message = ref('Iltimos, kuting.')

onMounted(async () => {
  document.title = 'Taklifnoma ✦ Email tasdiqlash'
  const token = typeof route.query.token === 'string' ? route.query.token : ''
  if (!token) {
    status.value = 'error'
    title.value = 'Token topilmadi'
    message.value = 'Tasdiqlash havolasi noto‘g‘ri. Emailingizdagi havolani qayta ochib ko‘ring.'
    return
  }
  try {
    await verifyEmail(token)
    status.value = 'ok'
    title.value = 'Email tasdiqlandi'
    message.value = 'Hisobingiz faollashtirildi. Endi tizimga kirishingiz mumkin.'
  } catch (e) {
    status.value = 'error'
    title.value = 'Tasdiqlash muvaffaqiyatsiz'
    message.value =
      e && e.code === 'invalid_or_expired'
        ? 'Havola noto‘g‘ri yoki muddati o‘tgan (48 soat). Qayta yuborish uchun profilingizga kiring.'
        : 'Xatolik yuz berdi. Keyinroq urinib ko‘ring.'
  }
})
</script>

<style scoped>
.auth-wrap {
  display: grid;
  place-items: center;
  padding: 2.5rem 1rem 3.5rem;
}
.auth-card {
  width: min(26rem, 100%);
  padding: 1.9rem 1.5rem 1.7rem !important;
}
.auth-title {
  margin-top: 0.3rem;
  font-family: var(--font-display);
  font-size: 1.6rem;
  font-weight: 600;
  line-height: 1.25;
}
.auth-sub {
  margin-top: 0.45rem;
  font-size: 0.82rem;
  line-height: 1.6;
  color: rgba(255, 255, 255, 0.5);
}
.auth-spinner {
  width: 34px;
  height: 34px;
  border-radius: 50%;
  border: 3px solid rgba(255, 255, 255, 0.15);
  border-top-color: #f5c451;
  animation: authSpin 0.9s linear infinite;
}
@keyframes authSpin {
  to {
    transform: rotate(360deg);
  }
}
.prof-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.6rem;
}
</style>
