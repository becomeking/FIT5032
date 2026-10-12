<script setup>
import NavigationBar from './components/NavigationBar.vue'
import SiteFooter from './components/SiteFooter.vue'
</script>

<template>
  <a class="skip-link" href="#main-content">Skip to main content</a>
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

.skip-link {
  position: absolute;
  top: -50px;
  left: 16px;
  z-index: 1000;
  padding: 10px 14px;
  background-color: #ffffff;
  color: #1d502b;
  border: 2px solid #1d502b;
}

.skip-link:focus {
  top: 10px;
}

a:focus-visible,
button:focus-visible,
input:focus-visible,
select:focus-visible,
textarea:focus-visible {
  outline: 3px solid #f5b700;
  outline-offset: 2px;
}
</style>
