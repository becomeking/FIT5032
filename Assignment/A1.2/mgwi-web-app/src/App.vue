<script setup>
import NavigationBar from './components/NavigationBar.vue'
import HomePage from './components/HomePage.vue'
import EventList from './components/EventList.vue'
import SiteFooter from './components/SiteFooter.vue'
import RegistrationForm from './components/RegistrationForm.vue'
</script>

<template>
  <NavigationBar />
  <HomePage />
  <EventList />
  <RegistrationForm />
  <SiteFooter />
</template>
<style>
* {
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
}

body {
  margin: 0;
}
</style>