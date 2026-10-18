<script setup>
import { ref } from 'vue'
import { deleteDoc, doc } from 'firebase/firestore'
import { currentUser } from '../data/auth.js'
import { db } from '../firebase/init.js'
import events from '../data/events.js'

const allRegistrations = JSON.parse(
  localStorage.getItem('eventRegistrations')
) || []

const registrations = ref(
  allRegistrations.filter(registration =>
    registration.email === currentUser.value.email.toLowerCase()
  )
)

const message = ref('')

const findEvent = (eventId) => {
  return events.find(event => event.id === eventId)
}

const cancelRegistration = async (registration) => {
  const confirmed = window.confirm(
    `Cancel your registration for ${registration.eventTitle}?`
  )

  if (!confirmed) {
    return
  }

  message.value = ''

  let cloudSyncFailed = false

  if (registration.firestoreId) {
    try {
      await deleteDoc(
        doc(db, 'registrations', registration.firestoreId)
      )
    } catch (error) {
      console.log(error.code)
      cloudSyncFailed = true
    }
  }

  const savedRegistrations = JSON.parse(
    localStorage.getItem('eventRegistrations')
  ) || []

  const updatedRegistrations = savedRegistrations.filter(
    item => item.id !== registration.id
  )

  localStorage.setItem(
    'eventRegistrations',
    JSON.stringify(updatedRegistrations)
  )

  registrations.value = registrations.value.filter(
    item => item.id !== registration.id
  )

  message.value = cloudSyncFailed
    ? 'Registration cancelled here, but cloud sync was unavailable.'
    : 'Your event registration was cancelled.'
}
</script>

<template>
  <main id="main-content" class="registrations-page" tabindex="-1">
    <section aria-labelledby="my-registrations-heading">
      <h2 id="my-registrations-heading">My Registrations</h2>
      <p class="page-description">
        Review your environmental event registrations and their current status.
      </p>

      <p v-if="message" class="status-message" role="status" aria-live="polite">
        {{ message }}
      </p>

      <div v-if="registrations.length > 0" class="registration-grid">
        <article
          v-for="registration in registrations"
          :key="registration.id"
          class="registration-card"
        >
          <h3>{{ registration.eventTitle }}</h3>

          <template v-if="findEvent(registration.eventId)">
            <p>
              <strong>Date:</strong>
              {{ findEvent(registration.eventId).date }}
            </p>
            <p>
              <strong>Time:</strong>
              {{ findEvent(registration.eventId).time }}
            </p>
            <p>
              <strong>Location:</strong>
              {{ findEvent(registration.eventId).location }}
            </p>
          </template>

          <p><strong>Name:</strong> {{ registration.fullName }}</p>
          <p><strong>Email:</strong> {{ registration.email }}</p>
          <p>
            <strong>Status:</strong>
            <span class="registration-status">{{ registration.status }}</span>
          </p>

          <button
            type="button"
            class="cancel-button"
            @click="cancelRegistration(registration)"
          >
            Cancel Registration
          </button>
        </article>
      </div>

      <div v-else class="empty-state">
        <p>You do not have any event registrations yet.</p>
        <router-link to="/#events">Browse Events</router-link>
      </div>
    </section>
  </main>
</template>

<style scoped>
.registrations-page {
  min-height: 70vh;
  padding: 50px 24px;
  background-color: #f5f8f5;
}

.registrations-page section {
  max-width: 1000px;
  margin: 0 auto;
}

.registrations-page h2,
.page-description {
  text-align: center;
}

.page-description {
  margin-bottom: 30px;
}

.status-message {
  padding: 12px;
  border: 1px solid #276738;
  background-color: white;
  color: #1d502b;
  text-align: center;
}

.registration-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20px;
}

.registration-card {
  padding: 24px;
  border: 1px solid #cccccc;
  background-color: white;
}

.registration-card h3 {
  margin-top: 0;
  color: #1d502b;
}

.registration-status {
  font-weight: bold;
}

.cancel-button {
  padding: 10px 16px;
  border: 1px solid #9b1c1c;
  background-color: white;
  color: #9b1c1c;
  cursor: pointer;
}

.cancel-button:hover {
  background-color: #9b1c1c;
  color: white;
}

.empty-state {
  padding: 40px;
  border: 1px solid #cccccc;
  background-color: white;
  text-align: center;
}

.empty-state a {
  color: #1d502b;
  font-weight: bold;
}

@media (max-width: 768px) {
  .registration-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 576px) {
  .registrations-page {
    padding: 30px 16px;
  }

  .registration-card,
  .empty-state {
    padding: 20px;
  }
}
</style>
