<script setup>
import { reactive, ref } from 'vue'

const form = reactive({
  name: '',
  email: '',
  subject: '',
  message: ''
})

const attachment = ref(null)
const errors = reactive({
  name: '',
  email: '',
  subject: '',
  message: '',
  attachment: ''
})
const statusMessage = ref('')
const isSending = ref(false)

const formSubmitEndpoint = import.meta.env.VITE_FORMSUBMIT_ENDPOINT
const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
const maximumFileSize = 10 * 1024 * 1024

const clearErrors = () => {
  Object.keys(errors).forEach(key => {
    errors[key] = ''
  })
}

const validateForm = () => {
  clearErrors()

  if (!form.name.trim()) errors.name = 'Name is required.'
  if (!emailPattern.test(form.email.trim())) {
    errors.email = 'Enter a valid email address.'
  }
  if (!form.subject.trim()) errors.subject = 'Subject is required.'
  if (!form.message.trim()) errors.message = 'Message is required.'
  if (!attachment.value) {
    errors.attachment = 'Choose an attachment.'
  } else if (attachment.value.size > maximumFileSize) {
    errors.attachment = 'The attachment must be 10 MB or smaller.'
  }

  return !Object.values(errors).some(error => error)
}

const selectAttachment = event => {
  attachment.value = event.target.files[0] || null
  errors.attachment = ''
}

const sendEmail = event => {
  statusMessage.value = ''

  if (!validateForm()) {
    event.preventDefault()
    return
  }

  if (!formSubmitEndpoint) {
    event.preventDefault()
    statusMessage.value = 'Email service is not configured.'
    return
  }

  isSending.value = true
}
</script>

<template>
  <main id="main-content" class="email-page" tabindex="-1">
    <section class="email-card" aria-labelledby="email-heading">
      <h2 id="email-heading">Email the MGWI Team</h2>
      <p>Send a message and include one attachment of up to 10 MB.</p>

      <form
        :action="formSubmitEndpoint"
        method="POST"
        enctype="multipart/form-data"
        novalidate
        @submit="sendEmail"
      >
        <input type="hidden" name="_template" value="table" />
        <input type="hidden" name="_captcha" value="false" />
        <input type="hidden" name="_subject" :value="form.subject.trim()" />

        <div class="form-group">
          <label for="senderName">Name</label>
          <input
            id="senderName"
            v-model="form.name"
            name="name"
            type="text"
            maxlength="80"
            required
            :aria-invalid="Boolean(errors.name)"
            aria-describedby="nameError"
          />
          <p v-if="errors.name" id="nameError" class="error-message" role="alert">
            {{ errors.name }}
          </p>
        </div>

        <div class="form-group">
          <label for="senderEmail">Email</label>
          <input
            id="senderEmail"
            v-model="form.email"
            name="email"
            type="email"
            maxlength="100"
            required
            :aria-invalid="Boolean(errors.email)"
            aria-describedby="emailError"
          />
          <p v-if="errors.email" id="emailError" class="error-message" role="alert">
            {{ errors.email }}
          </p>
        </div>

        <div class="form-group">
          <label for="subject">Subject</label>
          <input
            id="subject"
            v-model="form.subject"
            name="displayedSubject"
            type="text"
            maxlength="120"
            required
            :aria-invalid="Boolean(errors.subject)"
            aria-describedby="subjectError"
          />
          <p v-if="errors.subject" id="subjectError" class="error-message" role="alert">
            {{ errors.subject }}
          </p>
        </div>

        <div class="form-group">
          <label for="message">Message</label>
          <textarea
            id="message"
            v-model="form.message"
            name="message"
            rows="6"
            maxlength="2000"
            required
            :aria-invalid="Boolean(errors.message)"
            aria-describedby="messageError"
          ></textarea>
          <p v-if="errors.message" id="messageError" class="error-message" role="alert">
            {{ errors.message }}
          </p>
        </div>

        <div class="form-group">
          <label for="attachment">Attachment</label>
          <input
            id="attachment"
            name="attachment"
            type="file"
            required
            :aria-invalid="Boolean(errors.attachment)"
            aria-describedby="attachmentHelp attachmentError"
            @change="selectAttachment"
          />
          <small id="attachmentHelp">Maximum total file size: 10 MB.</small>
          <p
            v-if="errors.attachment"
            id="attachmentError"
            class="error-message"
            role="alert"
          >
            {{ errors.attachment }}
          </p>
        </div>

        <button type="submit" :disabled="isSending">
          {{ isSending ? 'Sending…' : 'Send email' }}
        </button>
      </form>

      <p v-if="statusMessage" class="status-message" role="status" aria-live="polite">
        {{ statusMessage }}
      </p>
    </section>
  </main>
</template>

<style scoped>
.email-page {
  min-height: 70vh;
  padding: 60px 24px;
  background-color: #f5f8f5;
}

.email-card {
  max-width: 680px;
  margin: 0 auto;
  padding: 32px;
  background-color: white;
  border: 1px solid #cccccc;
}

.email-card h2 {
  margin-top: 0;
  color: #276738;
}

.form-group {
  margin-bottom: 20px;
}

label,
small {
  display: block;
}

label {
  margin-bottom: 6px;
  font-weight: bold;
}

input,
textarea {
  width: 100%;
  padding: 10px;
  border: 1px solid #777777;
  font: inherit;
}

input:focus,
textarea:focus,
button:focus {
  outline: 3px solid #f5b700;
  outline-offset: 2px;
}

small {
  margin-top: 6px;
}

.error-message {
  margin: 6px 0 0;
  color: #b00020;
  font-weight: bold;
}

.status-message {
  margin-top: 20px;
  padding: 12px;
  background-color: #e4f3e7;
  color: #1f5a30;
}

button {
  padding: 10px 18px;
  border: none;
  background-color: #276738;
  color: white;
  font: inherit;
  cursor: pointer;
}

button:disabled {
  background-color: #777777;
  cursor: wait;
}

@media (max-width: 576px) {
  .email-page {
    padding: 30px 16px;
  }

  .email-card {
    padding: 20px;
  }
}
</style>
