<script setup>
const events = [
  {
    id: 1,
    title: 'Community Tree Planting Day',
    category: 'Tree Planting',
    date: '24 August 2026',
    location: 'Clayton'
  },
  {
    id: 2,
    title: 'Urban Greening Workshop',
    category: 'Urban Greening',
    date: '30 August 2026',
    location: 'Docklands'
  },
  {
    id: 3,
    title: 'Biodiversity Restoration Event',
    category: 'Biodiversity',
    date: '5 September 2026',
    location: 'Richmond'
  }
]
</script>

<template>
  <section id="events" class="events-section">
    <h2>Upcoming Environmental Events</h2>

    <p class="section-description">
      Discover local urban greening, tree-planting and biodiversity activities.
    </p>

    <div class="event-grid">
      <article
        v-for="event in events"
        :key="event.id"
        class="event-card"
      >
        <h3>{{ event.title }}</h3>

        <p><strong>Category:</strong> {{ event.category }}</p>
        <p><strong>Date:</strong> {{ event.date }}</p>
        <p><strong>Location:</strong> {{ event.location }}</p>

        <button type="button">
          View Details
        </button>
      </article>
    </div>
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
}

.event-card h3 {
  margin-top: 0;
}

.event-card p {
  line-height: 1.5;
}

.event-card button {
  margin-top: 10px;
  padding: 10px 16px;
  background-color: white;
  border: 1px solid #333;
  cursor: pointer;
}

.event-card button:hover {
  background-color: #f2f2f2;
}
</style>