<script setup>
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import L from 'leaflet'
import 'leaflet/dist/leaflet.css'

const props = defineProps({
  events: {
    type: Array,
    required: true
  }
})

const mapElement = ref(null)
const userLocation = ref(null)
const locationMessage = ref('Use your location to see distances and routes.')
const selectedEventId = ref(null)

let map
let userMarker
const eventMarkers = new Map()

const toRadians = value => value * Math.PI / 180

const calculateDistance = event => {
  if (!userLocation.value) {
    return null
  }

  const earthRadius = 6371
  const latitudeDifference = toRadians(
    event.latitude - userLocation.value.latitude
  )
  const longitudeDifference = toRadians(
    event.longitude - userLocation.value.longitude
  )

  const firstLatitude = toRadians(userLocation.value.latitude)
  const secondLatitude = toRadians(event.latitude)

  const value =
    Math.sin(latitudeDifference / 2) ** 2 +
    Math.cos(firstLatitude) *
      Math.cos(secondLatitude) *
      Math.sin(longitudeDifference / 2) ** 2

  const distance =
    2 * earthRadius * Math.atan2(Math.sqrt(value), Math.sqrt(1 - value))

  return distance
}

const eventsByDistance = computed(() => {
  const eventDistances = props.events.map(event => ({
    ...event,
    distance: calculateDistance(event)
  }))

  if (!userLocation.value) {
    return eventDistances
  }

  return eventDistances.sort((firstEvent, secondEvent) => {
    return firstEvent.distance - secondEvent.distance
  })
})

const showEventOnMap = event => {
  selectedEventId.value = event.id
  map.setView([event.latitude, event.longitude], 14)
  eventMarkers.get(event.id).openPopup()
}

const directionsUrl = event => {
  const origin =
    `${userLocation.value.latitude},${userLocation.value.longitude}`
  const destination = `${event.latitude},${event.longitude}`

  return 'https://www.google.com/maps/dir/?api=1' +
    `&origin=${origin}&destination=${destination}`
}

const findUserLocation = () => {
  if (!navigator.geolocation) {
    locationMessage.value = 'Geolocation is not supported by this browser.'
    return
  }

  locationMessage.value = 'Finding your location...'

  navigator.geolocation.getCurrentPosition(
    position => {
      userLocation.value = {
        latitude: position.coords.latitude,
        longitude: position.coords.longitude
      }

      if (userMarker) {
        userMarker.remove()
      }

      userMarker = L.circleMarker(
        [userLocation.value.latitude, userLocation.value.longitude],
        {
          radius: 9,
          color: '#003f8f',
          fillColor: '#1976d2',
          fillOpacity: 1
        }
      )
        .addTo(map)
        .bindPopup('Your current location')

      map.setView(
        [userLocation.value.latitude, userLocation.value.longitude],
        12
      )

      const nearestEvent = eventsByDistance.value[0]
      locationMessage.value =
        `Your nearest event is ${nearestEvent.title}, ` +
        `${nearestEvent.distance.toFixed(1)} km away.`
    },
    () => {
      locationMessage.value =
        'Your location could not be found. Please check browser permission.'
    }
  )
}

onMounted(() => {
  map = L.map(mapElement.value).setView([-37.8136, 144.9631], 11)

  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '&copy; OpenStreetMap contributors'
  }).addTo(map)

  props.events.forEach(event => {
    const marker = L.circleMarker([event.latitude, event.longitude], {
      radius: 8,
      color: '#1f5f31',
      fillColor: '#2f7d43',
      fillOpacity: 1
    })
      .addTo(map)
      .bindPopup(`<strong>${event.title}</strong><br>${event.location}`)

    marker.on('click', () => {
      selectedEventId.value = event.id
    })

    eventMarkers.set(event.id, marker)
  })
})

onBeforeUnmount(() => {
  if (map) {
    map.remove()
  }
})
</script>

<template>
  <section class="map-section" aria-labelledby="map-heading">
    <h3 id="map-heading">Find an Event Near You</h3>

    <p>
      View event locations, compare their distance and open route directions.
    </p>

    <button type="button" @click="findUserLocation">
      Use My Location
    </button>

    <p class="location-message" role="status" aria-live="polite">
      {{ locationMessage }}
    </p>

    <div
      ref="mapElement"
      class="event-map"
      role="region"
      aria-label="Interactive map showing MGWI event locations"
    ></div>

    <div class="map-event-list">
      <article
        v-for="event in eventsByDistance"
        :key="event.id"
        :class="{ selected: selectedEventId === event.id }"
      >
        <h4>{{ event.title }}</h4>
        <p>{{ event.location }}</p>
        <p v-if="event.distance !== null">
          {{ event.distance.toFixed(1) }} km from your location
        </p>

        <div class="map-actions">
          <button type="button" @click="showEventOnMap(event)">
            Show on Map
          </button>

          <a
            v-if="userLocation"
            :href="directionsUrl(event)"
            target="_blank"
            rel="noopener noreferrer"
          >
            Open Route
          </a>
        </div>
      </article>
    </div>
  </section>
</template>

<style scoped>
.map-section {
  margin: 32px 0;
  padding: 24px;
  border: 1px solid #cccccc;
}

.map-section h3 {
  margin-top: 0;
  color: #276738;
}

.map-section > button,
.map-actions button,
.map-actions a {
  display: inline-block;
  padding: 9px 12px;
  border: 1px solid #276738;
  background-color: white;
  color: #1d522c;
  font: inherit;
  text-decoration: none;
  cursor: pointer;
}

.map-section > button:hover,
.map-actions button:hover,
.map-actions a:hover {
  background-color: #e4f3e7;
}

.location-message {
  min-height: 24px;
  font-weight: bold;
}

.event-map {
  width: 100%;
  height: 400px;
  border: 1px solid #777777;
}

.map-event-list {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
  margin-top: 16px;
}

.map-event-list article {
  padding: 16px;
  border: 2px solid #dddddd;
}

.map-event-list article.selected {
  border-color: #276738;
  background-color: #f2f8f3;
}

.map-event-list h4 {
  margin: 0 0 8px;
}

.map-event-list p {
  margin: 6px 0;
}

.map-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 12px;
}

@media (max-width: 768px) {
  .map-event-list {
    grid-template-columns: 1fr;
  }

  .event-map {
    height: 320px;
  }
}
</style>
