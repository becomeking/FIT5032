<script setup>
const organisationName = 'Melbourne Green World Initiative'

const description =
  'Supporting urban greening, community tree planting and biodiversity conservation across Melbourne.'
</script>

<template>
  <main id="home" class="home-page">
    <section class="hero">
      <h2>{{ organisationName }}</h2>

      <p>
        {{ description }}
      </p>

      <a href="#events" class="event-button">
        Explore Environmental Events
      </a>
    </section>

    <section id="about" class="about-section">
      <h2>About MGWI</h2>

      <p>
        MGWI helps local residents participate in practical environmental
        activities and contribute to greener and more biodiverse communities.
      </p>
    </section>
  </main>
</template>

<style scoped>
.home-page {
  max-width: 1200px;
  margin: 0 auto;
  padding: 40px 24px;
}

.hero {
  text-align: center;
  padding: 60px 20px;
}

.hero h2 {
  font-size: 36px;
  margin-bottom: 20px;
}

.hero p {
  max-width: 700px;
  margin: 0 auto 30px;
  font-size: 18px;
  line-height: 1.6;
}

.event-button {
  display: inline-block;
  padding: 12px 20px;
  border: 1px solid #333;
  text-decoration: none;
  color: #333;
}

.event-button:hover {
  background-color: #f2f2f2;
}

.about-section {
  padding: 40px 20px;
}

.about-section h2 {
  margin-bottom: 16px;
}

.about-section p {
  line-height: 1.6;
}
</style>