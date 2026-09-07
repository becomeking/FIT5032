<script setup>
import { ref } from 'vue'
const siteName = 'MGWI'

const navItems = [
  { name: 'Home', link: '/' },
  { name: 'Events', link: '/#events' },
  { name: 'About', link: '/#about' }
]

const isMenuOpen = ref(false)

const toggleMenu = () => {
  isMenuOpen.value = !isMenuOpen.value
}

const closeMenu = () => {
  isMenuOpen.value = false
}
</script>

<template>
  <header class="navbar">
    <div class="navbar-container">
      <div class="navbar-top">
  <h1 class="logo">{{ siteName }}</h1>

  <button
    class="menu-button"
    type="button"
    @click="toggleMenu"
    aria-label="Toggle navigation menu"
  >
    ☰
  </button>
</div>

      <nav :class="{ 'nav-open': isMenuOpen }">
        <a
          v-for="item in navItems"
          :key="item.name"
          :href="item.link"
          class="nav-link"
           @click="closeMenu"
        >
          {{ item.name }}
        </a>
        <router-link
  to="/login"
  class="nav-link"
  @click="closeMenu"
>
  Login
</router-link>

<router-link
  to="/register"
  class="nav-link"
  @click="closeMenu"
>
  Register
</router-link>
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

.navbar-top {
  display: flex;
  align-items: center;
}

.menu-button {
  display: none;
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
    display: block;
    padding: 16px;
  }

  .navbar-top {
    width: 100%;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }

  .menu-button {
    display: block;
    background: none;
    border: none;
    font-size: 28px;
    cursor: pointer;
  }

  nav {
    display: none;
    width: 100%;
    flex-direction: column;
    align-items: flex-start;
    gap: 16px;
    margin-top: 16px;
  }

  nav.nav-open {
    display: flex;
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