<script setup>
import { ref, computed } from 'vue'
import events from '../data/events.js'
import RegistrationForm from './RegistrationForm.vue'
import EventRating from './EventRating.vue'
import EventMap from './EventMap.vue'

const searchTerm = ref('')
const selectedCategory = ref('All')
const selectedDate = ref('All')

const selectedEvent = ref(null)
const showRegistration = ref(false)

const categories = computed(() => {
  return ['All', ...new Set(events.map(event => event.category))]
})

const dates = computed(() => {
  return ['All', ...new Set(events.map(event => event.date))]
})

const filteredEvents = computed(() => {
  const search = searchTerm.value.trim().toLowerCase()

  return events.filter(event => {
    const matchesSearch =
      !search ||
      event.title.toLowerCase().includes(search) ||
      event.location.toLowerCase().includes(search)

    const matchesCategory =
      selectedCategory.value === 'All' ||
      event.category === selectedCategory.value

    const matchesDate =
      selectedDate.value === 'All' ||
      event.date === selectedDate.value

    return matchesSearch && matchesCategory && matchesDate
  })
})

const viewDetails = (event) => {
  selectedEvent.value = event
  showRegistration.value = false
}

const closeDetails = () => {
  selectedEvent.value = null
  showRegistration.value = false
}

const openRegistration = () => {
  showRegistration.value = true
}
</script>

<template>
  <section id="events" class="events-section" aria-labelledby="events-heading">
    <h2 id="events-heading">Upcoming Environmental Events</h2>

    <p class="section-description">
      Discover local urban greening, tree-planting and biodiversity activities.
    </p>

    <EventMap :events="events" />

    <div class="event-filters">
      <label class="visually-hidden" for="eventSearch">Search events</label>
      <input
        id="eventSearch"
        v-model="searchTerm"
        type="search"
        placeholder="Search events..."
      />

      <label class="visually-hidden" for="eventCategory">Filter by category</label>
      <select id="eventCategory" v-model="selectedCategory">
        <option
          v-for="category in categories"
          :key="category"
          :value="category"
        >
          {{ category }}
        </option>
      </select>

      <label class="visually-hidden" for="eventDate">Filter by date</label>
      <select id="eventDate" v-model="selectedDate">
        <option
          v-for="date in dates"
          :key="date"
          :value="date"
        >
          {{ date }}
        </option>
      </select>
    </div>

    <div
      v-if="filteredEvents.length > 0"
      class="event-grid"
    >
      <article
        v-for="event in filteredEvents"
        :key="event.id"
        class="event-card"
      >
        <h3>{{ event.title }}</h3>

        <p><strong>Category:</strong> {{ event.category }}</p>
        <p><strong>Date:</strong> {{ event.date }}</p>
        <p><strong>Time:</strong> {{ event.time }}</p>
        <p><strong>Location:</strong> {{ event.location }}</p>
        <p><strong>Available Places:</strong> {{ event.availablePlaces }}</p>

        <button
          type="button"
          @click="viewDetails(event)"
        >
          View Details
        </button>
      </article>
    </div>

    <p
      v-else
      class="no-results"
      role="status"
    >
      No events found.
    </p>

    <section
      v-if="selectedEvent"
      class="event-details"
      aria-labelledby="event-details-heading"
    >
      <div class="details-header">
        <h2 id="event-details-heading">{{ selectedEvent.title }}</h2>

        <button
          type="button"
          class="close-button"
          @click="closeDetails"
        >
          Close
        </button>
      </div>

      <p>
        <strong>Category:</strong>
        {{ selectedEvent.category }}
      </p>

      <p>
        <strong>Date:</strong>
        {{ selectedEvent.date }}
      </p>

      <p>
        <strong>Time:</strong>
        {{ selectedEvent.time }}
      </p>

      <p>
        <strong>Location:</strong>
        {{ selectedEvent.location }}
      </p>

      <p>
        <strong>Available Places:</strong>
        {{ selectedEvent.availablePlaces }}
      </p>

      <h3>About This Event</h3>

      <p>
        {{ selectedEvent.description }}
      </p>

      <h3>What to Bring</h3>

      <ul>
        <li
          v-for="item in selectedEvent.whatToBring"
          :key="item"
        >
          {{ item }}
        </li>
      </ul>
      <EventRating :event-id="selectedEvent.id" />

      <button
        type="button"
        class="register-button"
        @click="openRegistration"
      >
        Register for Event
      </button>

      <div
        v-if="showRegistration"
        class="registration-wrapper"
      >
        <p class="registration-event">
          Registration for:
          <strong>{{ selectedEvent.title }}</strong>
        </p>

        <RegistrationForm :event="selectedEvent" />
      </div>
    </section>
  </section>
</template>

<style scoped>
.events-section {
  max-width: 1200px;
  margin: 0 auto;
  padding: 50px 24px;
}

.events-section h2 {
  text-align: center;
  font-size: 30px;
  margin-bottom: 10px;
}

.section-description {
  text-align: center;
  margin-bottom: 30px;
}

.event-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
}

/* Tablet */
@media (max-width: 992px) {
  .event-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

/* Mobile */
@media (max-width: 576px) {
  .events-section {
    padding: 30px 16px;
  }

  .event-grid {
    grid-template-columns: 1fr;
  }

  .events-section h2 {
    font-size: 24px;
  }
}

.event-card {
  border: 1px solid #ccc;
  padding: 24px;

  display:flex;
  flex-direction: column;
}

.event-card h3 {
  margin-top: 0;
}

.event-card p {
  line-height: 1.5;
}

.event-card button {
  margin-top: auto;
  padding: 10px 16px;
  background-color: white;
  border: 1px solid #333;
  cursor: pointer;
  align-self: flex-start;
}

.event-card button:hover {
  background-color: #f2f2f2;
}

.event-filters {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr;
  gap: 16px;
  margin-bottom: 30px;
}

.event-filters input,
.event-filters select {
  width: 100%;
  padding: 10px;
  font-size: 16px;
}

.visually-hidden {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}

.no-results {
  text-align: center;
  padding: 30px;
}

.event-details {
  margin-top: 40px;
  padding: 30px;
  border: 1px solid #ccc;
}

.details-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 20px;
}

.details-header h2 {
  margin-top: 0;
}

.close-button {
  padding: 8px 14px;
  background-color: white;
  border: 1px solid #333;
  cursor: pointer;
}

.register-button {
  margin-top: 20px;
  padding: 10px 18px;
  background-color: white;
  border: 1px solid #333;
  cursor: pointer;
}

.registration-wrapper {
  margin-top: 30px;
}

.registration-event {
  text-align: center;
  font-size: 18px;
}

@media (max-width: 768px) {
  .event-filters {
    grid-template-columns: 1fr;
  }

  .details-header {
    flex-direction: column;
  }
}
</style>
