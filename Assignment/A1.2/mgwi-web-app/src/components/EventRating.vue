<script setup>
import { ref, computed } from 'vue'
import { currentUser } from '../data/auth.js'

const props = defineProps({
  eventId: {
    type: Number,
    required: true
  }
})

const ratings = ref(
  JSON.parse(localStorage.getItem('eventRatings')) || []
)

const message = ref('')

const eventRatings = computed(() => {
  return ratings.value.filter(
    rating => rating.eventId === props.eventId
  )
})

const averageRating = computed(() => {
  if (eventRatings.value.length === 0) {
    return '0.0'
  }

  const total = eventRatings.value.reduce(
    (sum, rating) => sum + rating.score,
    0
  )

  return (total / eventRatings.value.length).toFixed(1)
})

const selectedRating = computed(() => {
  if (!currentUser.value) {
    return 0
  }

  const existingRating = ratings.value.find(
    rating =>
      rating.eventId === props.eventId &&
      rating.userId === currentUser.value.id
  )

  return existingRating ? existingRating.score : 0
})

const rateEvent = (score) => {
  message.value = ''

  if (!currentUser.value) {
    message.value = 'Please log in before rating this event.'
    return
  }

  if (score < 1 || score > 5) {
    message.value = 'Rating must be between 1 and 5.'
    return
  }

  const existingIndex = ratings.value.findIndex(
    rating =>
      rating.eventId === props.eventId &&
      rating.userId === currentUser.value.id
  )

  if (existingIndex >= 0) {
    ratings.value[existingIndex].score = score
    message.value = 'Your rating has been updated.'
  } else {
    ratings.value.push({
      eventId: props.eventId,
      userId: currentUser.value.id,
      score: score
    })

    message.value = 'Thank you for rating this event.'
  }

  localStorage.setItem(
    'eventRatings',
    JSON.stringify(ratings.value)
  )
}
</script>

<template>
  <section class="rating-section">
    <h3>Rate This Event</h3>

    <div class="rating-summary">
      <strong>{{ averageRating }} / 5</strong>

      <span>
        Based on {{ eventRatings.length }}
        {{ eventRatings.length === 1 ? 'rating' : 'ratings' }}
      </span>
    </div>

    <div class="stars" role="group" aria-label="Choose an event rating">
      <button
        v-for="star in 5"
        :key="star"
        type="button"
        class="star-button"
        :class="{ selected: star <= selectedRating }"
        :aria-label="`Rate ${star} out of 5`"
        :aria-pressed="star === selectedRating"
        @click="rateEvent(star)"
      >
        ★
      </button>
    </div>

    <p v-if="currentUser && selectedRating > 0" class="your-rating">
      Your rating: {{ selectedRating }} / 5
    </p>

    <p v-if="!currentUser" class="login-message">
      Log in to submit a rating.
    </p>

    <p v-if="message" class="feedback-message" role="status" aria-live="polite">
      {{ message }}
    </p>
  </section>
</template>

<style scoped>
.rating-section {
  margin-top: 30px;
  padding: 24px;
  border: 1px solid #cccccc;
  background-color: #f5f8f5;
}

.rating-section h3 {
  margin-top: 0;
  margin-bottom: 16px;
}

.rating-summary {
  display: flex;
  align-items: center;
  gap: 14px;
  margin-bottom: 14px;
}

.rating-summary strong {
  color: #276738;
  font-size: 22px;
}

.stars {
  display: flex;
  gap: 6px;
}

.star-button {
  padding: 0;
  border: none;
  background: none;
  color: #999999;
  font-size: 32px;
  cursor: pointer;
}

.star-button:hover,
.star-button.selected {
  color: #e0a800;
}

.your-rating {
  margin: 12px 0 0;
  color: #276738;
  font-weight: bold;
}

.login-message {
  margin: 12px 0 0;
  color: #555555;
}

.feedback-message {
  margin: 12px 0 0;
  color: #276738;
  font-weight: bold;
}

@media (max-width: 576px) {
  .rating-section {
    padding: 18px;
  }

  .rating-summary {
    align-items: flex-start;
    flex-direction: column;
    gap: 5px;
  }

  .star-button {
    font-size: 28px;
  }
}
</style>
