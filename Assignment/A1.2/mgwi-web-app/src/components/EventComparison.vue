<script setup>
defineProps({
  events: {
    type: Array,
    required: true
  }
})

const emit = defineEmits(['remove', 'clear'])
</script>

<template>
  <section
    v-if="events.length > 0"
    class="comparison-section"
    aria-labelledby="comparison-heading"
  >
    <div class="comparison-header">
      <h3 id="comparison-heading">Event Comparison</h3>

      <button type="button" @click="emit('clear')">
        Clear Comparison
      </button>
    </div>

    <div class="comparison-table-wrapper">
      <table>
        <caption class="visually-hidden">
          Compare selected environmental events
        </caption>
        <thead>
          <tr>
            <th scope="col">Feature</th>
            <th
              v-for="event in events"
              :key="event.id"
              scope="col"
            >
              {{ event.title }}
            </th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <th scope="row">Category</th>
            <td v-for="event in events" :key="`category-${event.id}`">
              {{ event.category }}
            </td>
          </tr>
          <tr>
            <th scope="row">Date</th>
            <td v-for="event in events" :key="`date-${event.id}`">
              {{ event.date }}
            </td>
          </tr>
          <tr>
            <th scope="row">Time</th>
            <td v-for="event in events" :key="`time-${event.id}`">
              {{ event.time }}
            </td>
          </tr>
          <tr>
            <th scope="row">Location</th>
            <td v-for="event in events" :key="`location-${event.id}`">
              {{ event.location }}
            </td>
          </tr>
          <tr>
            <th scope="row">Available Places</th>
            <td v-for="event in events" :key="`places-${event.id}`">
              {{ event.availablePlaces }}
            </td>
          </tr>
          <tr>
            <th scope="row">Action</th>
            <td v-for="event in events" :key="`action-${event.id}`">
              <button type="button" @click="emit('remove', event.id)">
                Remove
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </section>
</template>

<style scoped>
.comparison-section {
  margin: 0 0 32px;
  padding: 24px;
  border: 1px solid #ccc;
}

.comparison-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
  margin-bottom: 16px;
}

.comparison-header h3 {
  margin: 0;
}

.comparison-header button,
td button {
  padding: 8px 12px;
  background-color: white;
  border: 1px solid #333;
  cursor: pointer;
}

.comparison-table-wrapper {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
}

th,
td {
  padding: 12px;
  border: 1px solid #bbb;
  text-align: left;
  vertical-align: top;
}

thead th {
  background-color: #276738;
  color: white;
}

tbody th {
  background-color: #eef5ef;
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

@media (max-width: 576px) {
  .comparison-section {
    padding: 16px;
  }

  .comparison-header {
    align-items: flex-start;
    flex-direction: column;
  }
}
</style>
