<script setup>
import { useRoute } from 'vue-router'

const route = useRoute()
</script>

<template>
  <main class="container mt-5 text-center">
    <div class="alert alert-warning" role="alert">
      <h1>Access Denied</h1>

      <p>
        You must log in before accessing the members-only About page.
      </p>

      <RouterLink
        :to="{
          name: 'Login',
          query: {
            redirect:
              typeof route.query.redirect === 'string'
                ? route.query.redirect
                : '/about'
          }
        }"
        class="btn btn-primary"
      >
        Go to Login
      </RouterLink>
    </div>
  </main>
</template>