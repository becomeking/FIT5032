<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { currentUser, logoutUser } from '../data/auth.js'
import { signOut } from 'firebase/auth'
import { auth } from '../firebase/init'

const router = useRouter()

const siteName = 'MGWI'

const navItems = [
  { name: 'Home', link: '/' },
  { name: 'Events', link: '/#events' },
  { name: 'About', link: '/#about' },
  { name: 'Email', link: '/email' }
]

const isMenuOpen = ref(false)

const toggleMenu = () => {
  isMenuOpen.value = !isMenuOpen.value
}

const closeMenu = () => {
  isMenuOpen.value = false
}

const logout = () => {
  signOut(auth)
    .then(() => {
      logoutUser()
      closeMenu()
      router.push('/')
    })
    .catch((error) => {
      console.log(error.code)
    })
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
    :aria-expanded="isMenuOpen"
    aria-controls="primary-navigation"
  >
    ☰
  </button>
</div>

      <nav
        id="primary-navigation"
        aria-label="Primary navigation"
        :class="{ 'nav-open': isMenuOpen }"
      >
        <a
          v-for="item in navItems"
          :key="item.name"
          :href="item.link"
          class="nav-link"
           @click="closeMenu"
        >
          {{ item.name }}
        </a>
        <template v-if="!currentUser">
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
</template>

<template v-else>
  <router-link
    v-if="currentUser.role === 'user'"
    to="/my-registrations"
    class="nav-link"
    @click="closeMenu"
  >
    My Registrations
  </router-link>

  <router-link
  v-if="currentUser.role === 'admin'"
  to="/admin"
  class="nav-link"
  @click="closeMenu"
>
  Admin
</router-link>
  <span class="user-name">
    Welcome, {{ currentUser.fullName }}
  </span>

  <button
    type="button"
    class="logout-button"
    @click="logout"
  >
    Logout
  </button>
</template>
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
  align-items: center;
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
.user-name {
  color: #276738;
  font-size: 15px;
  font-weight: bold;
}

.logout-button {
  padding: 7px 12px;
  border: 1px solid #276738;
  background-color: white;
  color: #276738;
  font-size: 15px;
  cursor: pointer;
}

.logout-button:hover {
  background-color: #276738;
  color: white;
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
