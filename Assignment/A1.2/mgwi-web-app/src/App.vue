<script setup>
import NavigationBar from './components/NavigationBar.vue'
import SiteFooter from './components/SiteFooter.vue'
</script>

<template>
  <NavigationBar />
  <router-view></router-view>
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