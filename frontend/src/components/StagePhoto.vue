<template>
  <img v-if="visible" class="st-photo" :class="cls" :src="src" :alt="alt" />
</template>

<script setup>
import { computed } from 'vue'

/* Taklifnomadagi rasm — faqat tanlangan joy ("at") mos kelsa ko'rinadi. */
const props = defineProps({
  src: { type: String, default: '' },
  alt: { type: String, default: '' },
  position: { type: String, default: 'bottom' },
  at: { type: String, required: true },
  round: { type: String, default: 'md' },
  size: { type: String, default: 'md' },
})

const visible = computed(() => !!props.src && props.position === props.at)
const cls = computed(() => [`st-photo-${props.size}`, `st-photo-r-${props.round}`])
</script>
