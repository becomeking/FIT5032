//import './assets/main.css'
import { createApp } from 'vue'
import App from './App.vue'
import router from './router'

import 'bootstrap/dist/css/bootstrap.min.css'

import PrimeVue from 'primevue/config'
import Aura from '@primeuix/themes/aura'
import { initializeApp } from 'firebase/app'
const firebaseConfig = {
  apiKey: "AIzaSyBxkJqLylLLLXK66dAuBq5xj-wVzIY4lYM",
  authDomain: "fit5032-670a9.firebaseapp.com",
  projectId: "fit5032-670a9",
  storageBucket: "fit5032-670a9.firebasestorage.app",
  messagingSenderId: "199642894239",
  appId: "1:199642894239:web:639e82ae26a285ac19f7aa"
};
initializeApp(firebaseConfig)
const app = createApp(App)

app.use(PrimeVue, {
  theme: {
    preset: Aura
  }
})

app.use(router)
app.mount('#app')
