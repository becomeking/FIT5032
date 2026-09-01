<script setup>
import { useRouter } from 'vue-router'
import { isAuthenticated, logout } from './auth'

const router = useRouter()

const handleLogout = () => {
  logout()
  router.push('/login')
}
</script>

<template>
  <div class="container">
    <header class="d-flex justify-content-center py-3">
      <nav aria-label="Main navigation">
        <ul class="nav nav-pills align-items-center">
          <li class="nav-item">
            <RouterLink
              to="/"
              class="nav-link"
              active-class="active"
              exact-active-class="active"
            >
              Home
            </RouterLink>
          </li>

          <li class="nav-item">
            <RouterLink
              to="/about"
              class="nav-link"
              active-class="active"
            >
              About
            </RouterLink>
          </li>

          <li v-if="!isAuthenticated" class="nav-item">
            <RouterLink
              to="/login"
              class="nav-link"
              active-class="active"
            >
              Login
            </RouterLink>
          </li>

          <li v-else class="nav-item">
            <button
              type="button"
              class="nav-link"
              @click="handleLogout"
            >
              Logout
            </button>
          </li>
        </ul>
      </nav>
    </header>

    <RouterView />
  </div>
</template>