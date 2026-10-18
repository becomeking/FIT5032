<script setup>
import { reactive, ref } from 'vue'
import { collection, addDoc } from 'firebase/firestore'
import { auth, db } from '../firebase/init.js'
import { currentUser } from '../data/auth.js'
const props = defineProps({
  event: {
    type: Object,
    required: true
  }
})

const form = reactive({
  fullName: currentUser.value ? currentUser.value.fullName : '',
  email: currentUser.value ? currentUser.value.email : '',
  phone: ''
  
})

const errors = reactive({
  fullName: '',
  email: '',
  phone: ''
  
})

const successMessage = ref('')
const submitError = ref('')

const validateForm = () => {
  let isValid = true

  errors.fullName = ''
  errors.email = ''
  errors.phone = ''
  successMessage.value = ''
  submitError.value = ''

  // Full Name validation
  if (!form.fullName.trim()) {
  errors.fullName = 'Full name is required.'
  isValid = false
} else if (form.fullName.trim().length < 2) {
  errors.fullName = 'Full name must contain at least 2 characters.'
  isValid = false
} else if (form.fullName.trim().length > 50) {
  errors.fullName = 'Full name cannot exceed 50 characters.'
  isValid = false
} else if (/[<>]/.test(form.fullName)) {
  errors.fullName = 'Full name contains invalid characters.'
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
} else if (form.email.trim().length > 100) {
  errors.email = 'Email cannot exceed 100 characters.'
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


  return isValid
}

const submitForm = async () => {
  if (!validateForm()) {
    return
  }

  const registrations =
    JSON.parse(localStorage.getItem('eventRegistrations')) || []

  const email = form.email.trim().toLowerCase()

  const alreadyRegistered = registrations.some(
    registration =>
      registration.eventId === props.event.id &&
      registration.email === email
  )

  if (alreadyRegistered) {
    errors.email =
      'This email is already registered for this event.'
    return
  }

 const newRegistration = {
  id: Date.now(),
  eventId: props.event.id,
  eventTitle: props.event.title,
  fullName: form.fullName.trim(),
  email: email,
  phone: form.phone.trim(),
  status: 'Pending',
  userId: auth.currentUser ? auth.currentUser.uid : null
}

  registrations.push(newRegistration)

  localStorage.setItem(
    'eventRegistrations',
    JSON.stringify(registrations)
  )

  successMessage.value =
    `Registration for ${props.event.title} was successful!`

  try {
    const documentReference = await addDoc(
      collection(db, 'registrations'),
      newRegistration
    )

    newRegistration.firestoreId = documentReference.id

    localStorage.setItem(
      'eventRegistrations',
      JSON.stringify(registrations)
    )
  } catch (error) {
    console.log(error.code)
    submitError.value =
      'The registration was saved here, but cloud sync was unavailable.'
  }

  form.fullName = currentUser.value ? currentUser.value.fullName : ''
  form.email = currentUser.value ? currentUser.value.email : ''
  form.phone = ''
}
</script>

<template>
  <section class="registration-section">
    <div class="registration-form">
      <h2 id="registration-heading">Register for an Event</h2>

      <form
        aria-labelledby="registration-heading"
        @submit.prevent="submitForm"
        novalidate
      >

        <div class="form-group">
          <label for="fullName">Full Name</label>

          <input
            id="fullName"
            v-model="form.fullName"
            type="text"
            maxlength="50"
            placeholder="Enter your full name"
            :aria-invalid="Boolean(errors.fullName)"
            :aria-describedby="errors.fullName ? 'registrationNameError' : undefined"
          />

          <p
            v-if="errors.fullName"
            id="registrationNameError"
            class="error-message"
            role="alert"
          >
            {{ errors.fullName }}
          </p>
        </div>

        <div class="form-group">
          <label for="email">Email</label>

          <input
            id="email"
            v-model="form.email"
            type="text"
            maxlength="100"
            placeholder="Enter your email"
            :readonly="Boolean(currentUser)"
            :aria-invalid="Boolean(errors.email)"
            :aria-describedby="errors.email ? 'registrationEmailError' : undefined"
          />

          <p
            v-if="errors.email"
            id="registrationEmailError"
            class="error-message"
            role="alert"
          >
            {{ errors.email }}
          </p>
        </div>

        <div class="form-group">
          <label for="phone">Phone</label>

          <input
            id="phone"
            v-model="form.phone"
            type="text"
            maxlength="12"
            placeholder="Enter your phone number"
            :aria-invalid="Boolean(errors.phone)"
            :aria-describedby="errors.phone ? 'registrationPhoneError' : undefined"
          />

          <p
            v-if="errors.phone"
            id="registrationPhoneError"
            class="error-message"
            role="alert"
          >
            {{ errors.phone }}
          </p>
        </div>


        <p v-if="submitError" class="error-message" role="alert">
          {{ submitError }}
        </p>

        <button type="submit">
          Confirm Registration
        </button>

        <p
          v-if="successMessage"
          class="success-message"
          role="status"
          aria-live="polite"
        >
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
