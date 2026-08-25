<script setup>
const siteName = 'MGWI'

const navItems = [
  { name: 'Home', link: '#home' },
  { name: 'Events', link: '#events' },
  { name: 'About', link: '#about' }
]
</script>

<template>
  <header class="navbar">
    <div class="navbar-container">
      <h1 class="logo">{{ siteName }}</h1>

      <nav>
        <a
          v-for="item in navItems"
          :key="item.name"
          :href="item.link"
          class="nav-link"
        >
          {{ item.name }}
        </a>
      </nav>
    </div>
  </header>
</template>

<style scoped>
.navbar {
  width: 100%;
  border-bottom: 1px solid #ddd;
  background-color: white;
}

.navbar-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 16px 24px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.logo {
  margin: 0;
  font-size: 24px;
}

nav {
  display: flex;
  gap: 24px;
}

.nav-link {
  color: #333;
  text-decoration: none;
  font-size: 16px;
}

.nav-link:hover {
  text-decoration: underline;
}

/* Tablet and smaller screens */
@media (max-width: 768px) {
  .navbar-container {
    flex-direction: column;
    gap: 16px;
    padding: 16px;
  }

  nav {
    width: 100%;
    justify-content: center;
    flex-wrap: wrap;
    gap: 16px;
  }
}

/* Mobile */
@media (max-width: 576px) {
  .logo {
    font-size: 22px;
  }

  nav {
    gap: 12px;
  }

  .nav-link {
    font-size: 15px;
  }
}
</style>