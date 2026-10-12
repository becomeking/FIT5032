<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { createUserWithEmailAndPassword } from 'firebase/auth'
import { auth } from '../firebase/init'

const router = useRouter()

const formData = ref({
  fullName: '',
  email: '',
  password: '',
  confirmPassword: ''
})

const errors = ref({
  fullName: '',
  email: '',
  password: '',
  confirmPassword: ''
})

const successMessage = ref('')

const validateForm = () => {
  let isValid = true

  errors.value.fullName = ''
  errors.value.email = ''
  errors.value.password = ''
  errors.value.confirmPassword = ''
  successMessage.value = ''

  if (!formData.value.fullName.trim()) {
  errors.value.fullName = 'Full name is required.'
  isValid = false
} else if (formData.value.fullName.trim().length < 2) {
  errors.value.fullName =
    'Full name must contain at least 2 characters.'
  isValid = false
} else if (formData.value.fullName.trim().length > 50) {
  errors.value.fullName =
    'Full name cannot exceed 50 characters.'
  isValid = false
} else if (/[<>]/.test(formData.value.fullName)) {
  errors.value.fullName =
    'Full name contains invalid characters.'
  isValid = false
}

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
} else if (formData.value.password.length < 8) {
  errors.value.password =
    'Password must contain at least 8 characters.'
  isValid = false
} else if (
  !/[A-Z]/.test(formData.value.password) ||
  !/[a-z]/.test(formData.value.password) ||
  !/[0-9]/.test(formData.value.password)
) {
  errors.value.password =
    'Password must include uppercase, lowercase and a number.'
  isValid = false
}

  if (!formData.value.confirmPassword) {
    errors.value.confirmPassword = 'Please confirm your password.'
    isValid = false
  } else if (
    formData.value.password !== formData.value.confirmPassword
  ) {
    errors.value.confirmPassword = 'Passwords do not match.'
    isValid = false
  }

  return isValid
}

const registerUser = () => {
  if (!validateForm()) {
    return
  }

  createUserWithEmailAndPassword(
    auth,
    formData.value.email.trim(),
    formData.value.password
  )
    .then((userCredential) => {
      console.log('Firebase Register Successful!')
      console.log(userCredential.user)

      const users = JSON.parse(localStorage.getItem('users')) || []

      const newUser = {
        id: Date.now(),
        firebaseUid: userCredential.user.uid,
        fullName: formData.value.fullName.trim(),
        email: formData.value.email.trim().toLowerCase(),
        role: 'user'
      }

      users.push(newUser)
      localStorage.setItem('users', JSON.stringify(users))

      successMessage.value =
        'Registration successful. Redirecting to login...'

      setTimeout(() => {
        router.push('/login')
      }, 1000)
    })
    .catch((error) => {
      console.log(error.code)

      if (error.code === 'auth/email-already-in-use') {
        errors.value.email = 'An account with this email already exists.'
      } else {
        errors.value.email = 'Registration failed. Please try again.'
      }
    })
}
</script>

<template>
  <main id="main-content" class="auth-page" tabindex="-1">
    <section class="auth-card" aria-labelledby="register-heading">
      <h2 id="register-heading">Create an Account</h2>

      <p class="auth-description">
        Register to join MGWI environmental activities.
      </p>

      <form @submit.prevent="registerUser" novalidate>
        <div class="form-group">
          <label for="registerName">Full Name</label>

          <input
            id="registerName"
            v-model="formData.fullName"
            type="text"
            maxlength="50"
            placeholder="Enter your full name"
            autocomplete="name"
            :aria-invalid="Boolean(errors.fullName)"
            :aria-describedby="errors.fullName ? 'registerNameError' : undefined"
          />

          <p v-if="errors.fullName" id="registerNameError" class="error-message" role="alert">
            {{ errors.fullName }}
          </p>
        </div>

        <div class="form-group">
          <label for="registerEmail">Email</label>

          <input
            id="registerEmail"
            v-model="formData.email"
            type="email"
            maxlength="100"
            placeholder="Enter your email"
            autocomplete="email"
            :aria-invalid="Boolean(errors.email)"
            :aria-describedby="errors.email ? 'registerEmailError' : undefined"
          />

          <p v-if="errors.email" id="registerEmailError" class="error-message" role="alert">
            {{ errors.email }}
          </p>
        </div>

        <div class="form-group">
          <label for="registerPassword">Password</label>

          <input
            id="registerPassword"
            v-model="formData.password"
            type="password"
            maxlength="50"
            placeholder="Enter at least 8 characters"
            autocomplete="new-password"
            :aria-invalid="Boolean(errors.password)"
            :aria-describedby="errors.password ? 'registerPasswordError' : undefined"
          />

          <p v-if="errors.password" id="registerPasswordError" class="error-message" role="alert">
            {{ errors.password }}
          </p>
        </div>

        <div class="form-group">
          <label for="confirmPassword">Confirm Password</label>

          <input
            id="confirmPassword"
            v-model="formData.confirmPassword"
            type="password"
            maxlength="50"
            placeholder="Enter your password again"
            autocomplete="new-password"
            :aria-invalid="Boolean(errors.confirmPassword)"
            :aria-describedby="errors.confirmPassword ? 'confirmPasswordError' : undefined"
          />

          <p v-if="errors.confirmPassword" id="confirmPasswordError" class="error-message" role="alert">
            {{ errors.confirmPassword }}
          </p>
        </div>

        <button type="submit" class="auth-button">
          Register
        </button>

        <p v-if="successMessage" class="success-message" role="status" aria-live="polite">
          {{ successMessage }}
        </p>
      </form>

      <p class="switch-page">
        Already have an account?
        <router-link to="/login">Log in</router-link>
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
