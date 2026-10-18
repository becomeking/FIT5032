<script setup>
import { ref, computed } from 'vue'
import events from '../data/events.js'
import RegistrationForm from './RegistrationForm.vue'
import EventRating from './EventRating.vue'
import EventMap from './EventMap.vue'
import EventComparison from './EventComparison.vue'

const searchTerm = ref('')
const selectedCategory = ref('All')
const selectedDate = ref('All')
const showFavouritesOnly = ref(false)

const favouriteEventIds = ref(
  JSON.parse(localStorage.getItem('favouriteEventIds')) || []
)

const comparisonEventIds = ref([])
const comparisonMessage = ref('Select two events to compare.')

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

    const matchesFavourite =
      !showFavouritesOnly.value ||
      favouriteEventIds.value.includes(event.id)

    return matchesSearch && matchesCategory && matchesDate && matchesFavourite
  })
})

const comparisonEvents = computed(() => {
  return events.filter(event => comparisonEventIds.value.includes(event.id))
})

const recommendedEvents = computed(() => {
  const favouriteEvents = events.filter(event =>
    favouriteEventIds.value.includes(event.id)
  )

  if (favouriteEvents.length === 0) {
    return []
  }

  const favouriteItems = favouriteEvents.flatMap(
    event => event.whatToBring
  )

  return events
    .filter(event => !favouriteEventIds.value.includes(event.id))
    .map(event => ({
      ...event,
      matchCount: event.whatToBring.filter(item =>
        favouriteItems.includes(item)
      ).length
    }))
    .filter(event => event.matchCount > 0)
    .sort((eventA, eventB) => eventB.matchCount - eventA.matchCount)
    .slice(0, 3)
})

const isFavourite = (eventId) => {
  return favouriteEventIds.value.includes(eventId)
}

const toggleFavourite = (eventId) => {
  if (isFavourite(eventId)) {
    favouriteEventIds.value = favouriteEventIds.value.filter(
      id => id !== eventId
    )
  } else {
    favouriteEventIds.value.push(eventId)
  }

  localStorage.setItem(
    'favouriteEventIds',
    JSON.stringify(favouriteEventIds.value)
  )
}

const isCompared = (eventId) => {
  return comparisonEventIds.value.includes(eventId)
}

const toggleComparison = (eventId) => {
  if (isCompared(eventId)) {
    removeFromComparison(eventId)
    return
  }

  if (comparisonEventIds.value.length >= 2) {
    comparisonMessage.value =
      'You can compare two events at a time. Remove one event first.'
    return
  }

  comparisonEventIds.value.push(eventId)

  comparisonMessage.value = comparisonEventIds.value.length === 2
    ? 'Two events selected. Review the comparison below.'
    : 'Select one more event to compare.'
}

const removeFromComparison = (eventId) => {
  comparisonEventIds.value = comparisonEventIds.value.filter(
    id => id !== eventId
  )

  comparisonMessage.value = comparisonEventIds.value.length === 0
    ? 'Select two events to compare.'
    : 'Select one more event to compare.'
}

const clearComparison = () => {
  comparisonEventIds.value = []
  comparisonMessage.value = 'Select two events to compare.'
}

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

    <div class="event-actions">
      <button
        type="button"
        :aria-pressed="showFavouritesOnly"
        @click="showFavouritesOnly = !showFavouritesOnly"
      >
        {{ showFavouritesOnly ? 'Show All Events' : 'Show Favourites Only' }}
      </button>

      <p role="status" aria-live="polite">
        {{ favouriteEventIds.length }} favourite
        {{ favouriteEventIds.length === 1 ? 'event' : 'events' }} saved.
      </p>
    </div>

    <section
      v-if="recommendedEvents.length > 0"
      class="recommendations"
      aria-labelledby="recommendations-heading"
    >
      <h3 id="recommendations-heading">Recommended for You</h3>
      <p>
        These activities are recommended from the interests in your saved
        events.
      </p>

      <div class="recommendation-grid">
        <article
          v-for="event in recommendedEvents"
          :key="event.id"
          class="recommendation-card"
        >
          <h4>{{ event.title }}</h4>
          <p><strong>Category:</strong> {{ event.category }}</p>
          <p><strong>Location:</strong> {{ event.location }}</p>
          <button type="button" @click="viewDetails(event)">
            View Recommended Event
          </button>
        </article>
      </div>
    </section>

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

        <div class="card-actions">
          <button
            type="button"
            @click="viewDetails(event)"
          >
            View Details
          </button>

          <button
            type="button"
            :aria-pressed="isCompared(event.id)"
            @click="toggleComparison(event.id)"
          >
            {{ isCompared(event.id) ? 'Remove Compare' : 'Compare' }}
          </button>
        </div>
      </article>
    </div>

    <p
      v-else
      class="no-results"
      role="status"
    >
      {{ showFavouritesOnly ? 'No favourite events found.' : 'No events found.' }}
    </p>

    <p class="comparison-message" role="status" aria-live="polite">
      {{ comparisonMessage }}
    </p>

    <EventComparison
      :events="comparisonEvents"
      @remove="removeFromComparison"
      @clear="clearComparison"
    />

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

      <div class="detail-actions">
        <button
          type="button"
          class="register-button"
          @click="openRegistration"
        >
          Register for Event
        </button>

        <button
          type="button"
          class="favourite-button"
          :aria-pressed="isFavourite(selectedEvent.id)"
          @click="toggleFavourite(selectedEvent.id)"
        >
          {{
            isFavourite(selectedEvent.id)
              ? 'Remove from Favourites'
              : 'Save to Favourites'
          }}
        </button>
      </div>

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

.card-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: auto;
}

.event-card button {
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

.event-actions {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 16px;
  margin-bottom: 24px;
}

.event-actions button,
.favourite-button {
  padding: 10px 16px;
  background-color: white;
  border: 1px solid #276738;
  color: #1d502b;
  cursor: pointer;
}

.event-actions p {
  margin: 0;
}

.comparison-message {
  margin: 24px 0 12px;
  font-weight: bold;
}

.recommendations {
  margin-bottom: 30px;
  padding: 24px;
  border: 1px solid #276738;
  background-color: #f5f8f5;
}

.recommendations h3 {
  margin-top: 0;
  color: #1d502b;
}

.recommendation-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
}

.recommendation-card {
  padding: 18px;
  border: 1px solid #cccccc;
  background-color: white;
}

.recommendation-card h4 {
  margin-top: 0;
}

.recommendation-card button {
  padding: 9px 14px;
  border: 1px solid #276738;
  background-color: white;
  color: #1d502b;
  cursor: pointer;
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
  padding: 10px 18px;
  background-color: white;
  border: 1px solid #333;
  cursor: pointer;
}

.detail-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  margin-top: 20px;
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

  .recommendation-grid {
    grid-template-columns: 1fr;
  }

  .details-header {
    flex-direction: column;
  }
}
</style>
