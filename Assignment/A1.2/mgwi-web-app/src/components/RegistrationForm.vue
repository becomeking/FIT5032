<script setup>
import { reactive, ref } from 'vue'

const form = reactive({
  fullName: '',
  email: '',
  phone: '',
  agreeToTerms: false
})

const errors = reactive({
  fullName: '',
  email: '',
  phone: '',
  agreeToTerms: ''
})

const successMessage = ref('')

const validateForm = () => {
  let isValid = true

  errors.fullName = ''
  errors.email = ''
  errors.phone = ''
  errors.agreeToTerms = ''
  successMessage.value = ''

  // Full Name validation
  if (!form.fullName.trim()) {
    errors.fullName = 'Full name is required.'
    isValid = false
  } else if (form.fullName.trim().length < 2) {
    errors.fullName = 'Full name must contain at least 2 characters.'
    isValid = false
  }

  // Email validation
  const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/

  if (!form.email.trim()) {
    errors.email = 'Email is required.'
    isValid = false
  } else if (!emailPattern.test(form.email)) {
    errors.email = 'Please enter a valid email address.'
    isValid = false
  }

  // Phone validation
  const phonePattern = /^[0-9]{8,12}$/

  if (!form.phone.trim()) {
    errors.phone = 'Phone number is required.'
    isValid = false
  } else if (!phonePattern.test(form.phone)) {
    errors.phone = 'Phone number must contain 8 to 12 digits.'
    isValid = false
  }

  // Terms validation
  if (!form.agreeToTerms) {
    errors.agreeToTerms = 'You must agree to the terms.'
    isValid = false
  }

  return isValid
}

const submitForm = () => {
  if (validateForm()) {
    successMessage.value = 'Registration successful!'

    form.fullName = ''
    form.email = ''
    form.phone = ''
    form.agreeToTerms = false
  }
}
</script>

<template>
  <section class="registration-section">
    <div class="registration-form">
      <h2>Register for an Event</h2>

      <form @submit.prevent="submitForm">

        <div class="form-group">
          <label for="fullName">Full Name</label>

          <input
            id="fullName"
            v-model="form.fullName"
            type="text"
            placeholder="Enter your full name"
          />

          <p v-if="errors.fullName" class="error-message">
            {{ errors.fullName }}
          </p>
        </div>

        <div class="form-group">
          <label for="email">Email</label>

          <input
            id="email"
            v-model="form.email"
            type="text"
            placeholder="Enter your email"
          />

          <p v-if="errors.email" class="error-message">
            {{ errors.email }}
          </p>
        </div>

        <div class="form-group">
          <label for="phone">Phone</label>

          <input
            id="phone"
            v-model="form.phone"
            type="text"
            placeholder="Enter your phone number"
          />

          <p v-if="errors.phone" class="error-message">
            {{ errors.phone }}
          </p>
        </div>

        <div class="terms-group">
          <label>
            <input
              v-model="form.agreeToTerms"
              type="checkbox"
            />
            I agree to the terms
          </label>

          <p v-if="errors.agreeToTerms" class="error-message">
            {{ errors.agreeToTerms }}
          </p>
        </div>

        <button type="submit">
          Confirm Registration
        </button>

        <p v-if="successMessage" class="success-message">
          {{ successMessage }}
        </p>

      </form>
    </div>
  </section>
</template>

<style scoped>
.registration-section {
  max-width: 1200px;
  margin: 0 auto;
  padding: 50px 24px;
}

.registration-form {
  max-width: 500px;
  margin: 0 auto;
  padding: 30px;
  border: 1px solid #ccc;
}

.registration-form h2 {
  text-align: center;
  margin-top: 0;
  margin-bottom: 30px;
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
  padding: 10px;
  font-size: 16px;
}

.terms-group {
  margin-bottom: 20px;
}

.error-message {
  color: #b00020;
  margin: 6px 0 0;
  font-size: 14px;
}

.success-message {
  margin-top: 20px;
  font-weight: bold;
  text-align: center;
}

button {
  padding: 10px 18px;
  cursor: pointer;
}

@media (max-width: 576px) {
  .registration-section {
    padding: 30px 16px;
  }

  .registration-form {
    padding: 20px;
  }
}
</style>