<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { setCurrentUser } from '../data/auth.js'
import { signInWithEmailAndPassword } from 'firebase/auth'
import { auth } from '../firebase/init'

const router = useRouter()

const formData = ref({
  email: '',
  password: ''
})

const errors = ref({
  email: '',
  password: '',
  login: ''
})

const createAdminAccount = () => {
  const users = JSON.parse(localStorage.getItem('users')) || []

  const adminExists = users.some(
    user => user.email === 'admin@mgwi.org'
  )

  if (!adminExists) {
    users.push({
      id: 1,
      fullName: 'MGWI Administrator',
      email: 'admin@mgwi.org',
      password: 'Admin123',
      role: 'admin'
    })

    localStorage.setItem('users', JSON.stringify(users))
  }
}

createAdminAccount()

const validateForm = () => {
  let isValid = true

  errors.value.email = ''
  errors.value.password = ''
  errors.value.login = ''

  const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/

  if (!formData.value.email.trim()) {
    errors.value.email = 'Email is required.'
    isValid = false
  } else if (!emailPattern.test(formData.value.email)) {
    errors.value.email = 'Please enter a valid email address.'
    isValid = false
  }

  if (!formData.value.password) {
    errors.value.password = 'Password is required.'
    isValid = false
  }

  return isValid
}

const loginUser = () => {
  if (!validateForm()) {
    return
  }

  signInWithEmailAndPassword(
    auth,
    formData.value.email.trim(),
    formData.value.password
  )
    .then((userCredential) => {
      console.log('Firebase Sign In Successful!')
      console.log(userCredential.user)

      const users = JSON.parse(localStorage.getItem('users')) || []

      const user = users.find(
        savedUser =>
          savedUser.email.toLowerCase() ===
          userCredential.user.email.toLowerCase()
      )

    const loggedInUser = {
  id: user ? user.id : userCredential.user.uid,
  fullName: user ? (user.fullName || user.fullname || '') : '',
  email: userCredential.user.email,
  role: user ? user.role : 'user'
}

      setCurrentUser(loggedInUser)

      router.push('/')
    })
    .catch((error) => {
      console.log(error.code)
      errors.value.login = 'Incorrect email or password.'
    })
}
</script>

<template>
  <main id="main-content" class="auth-page" tabindex="-1">
    <section class="auth-card" aria-labelledby="login-heading">
      <h2 id="login-heading">Log In</h2>

      <p class="auth-description">
        Log in to access your MGWI account.
      </p>

      <form @submit.prevent="loginUser" novalidate>
        <div class="form-group">
          <label for="loginEmail">Email</label>

          <input
            id="loginEmail"
            v-model="formData.email"
            type="email"
            maxlength="100"
            placeholder="Enter your email"
            autocomplete="email"
            :aria-invalid="Boolean(errors.email)"
            :aria-describedby="errors.email ? 'loginEmailError' : undefined"
          />

          <p v-if="errors.email" id="loginEmailError" class="error-message" role="alert">
            {{ errors.email }}
          </p>
        </div>

        <div class="form-group">
          <label for="loginPassword">Password</label>

          <input
            id="loginPassword"
            v-model="formData.password"
            type="password"
            maxlength="50"
            placeholder="Enter your password"
            autocomplete="current-password"
            :aria-invalid="Boolean(errors.password)"
            :aria-describedby="errors.password ? 'loginPasswordError' : undefined"
          />

          <p v-if="errors.password" id="loginPasswordError" class="error-message" role="alert">
            {{ errors.password }}
          </p>
        </div>

        <p v-if="errors.login" class="error-message login-error" role="alert">
          {{ errors.login }}
        </p>

        <button type="submit" class="auth-button">
          Log In
        </button>
      </form>

      <p class="switch-page">
        Do not have an account?
        <router-link to="/register">Register</router-link>
      </p>
    </section>
  </main>
</template>

<style scoped>
.auth-page {
  min-height: 70vh;
  padding: 60px 24px;
  background-color: #f5f8f5;
}

.auth-card {
  max-width: 500px;
  margin: 0 auto;
  padding: 32px;
  background-color: white;
  border: 1px solid #cccccc;
}

.auth-card h2 {
  margin-top: 0;
  margin-bottom: 10px;
  text-align: center;
}

.auth-description {
  margin-bottom: 30px;
  text-align: center;
  line-height: 1.5;
}

.form-group {
  margin-bottom: 20px;
}

.form-group label {
  display: block;
  margin-bottom: 8px;
  font-weight: bold;
}

.form-group input {
  width: 100%;
  padding: 11px;
  border: 1px solid #999999;
  font-size: 16px;
}

.form-group input:focus {
  border-color: #276738;
  outline: 2px solid #cbe5d1;
}

.auth-button {
  width: 100%;
  padding: 12px;
  border: none;
  background-color: #276738;
  color: white;
  font-size: 16px;
  cursor: pointer;
}

.auth-button:hover {
  background-color: #1d502b;
}

.error-message {
  margin: 6px 0 0;
  color: #b00020;
  font-size: 14px;
}

.login-error {
  margin-bottom: 18px;
  text-align: center;
}

.success-message {
  margin-top: 18px;
  color: #276738;
  font-weight: bold;
  text-align: center;
}

.switch-page {
  margin-top: 24px;
  text-align: center;
}

.switch-page a {
  color: #276738;
  font-weight: bold;
}

@media (max-width: 576px) {
  .auth-page {
    padding: 30px 16px;
  }

  .auth-card {
    padding: 22px;
  }
}
</style>
