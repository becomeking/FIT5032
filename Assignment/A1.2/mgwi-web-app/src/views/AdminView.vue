<script setup>
import { ref, computed } from 'vue'

const users = ref(
  JSON.parse(localStorage.getItem('users')) || []
)

const registrations = ref(
  JSON.parse(localStorage.getItem('eventRegistrations')) || []
)
const message = ref('')
const registrationMessage = ref('')
const userSearch = ref('')
const userSortKey = ref('fullName')
const userSortOrder = ref('asc')
const userCurrentPage = ref(1)
const userPageSize = 10
const userNameSearch = ref('')
const userEmailSearch = ref('')
const userRoleSearch = ref('')
const registrationSearch = ref('')
const registrationSortKey = ref('fullName')
const registrationSortOrder = ref('asc')
const registrationCurrentPage = ref(1)
const registrationPageSize = 10

const registrationNameSearch = ref('')
const registrationEventSearch = ref('')
const registrationEmailSearch = ref('')
const registrationPhoneSearch = ref('')
const registrationStatusSearch = ref('')

const filteredUsers = computed(() => {
  const keyword = userSearch.value.toLowerCase()
  const nameKeyword = userNameSearch.value.toLowerCase()
  const emailKeyword = userEmailSearch.value.toLowerCase()
  const roleKeyword = userRoleSearch.value.toLowerCase()

  return users.value
    .filter(user => {
  const name = (user.fullName || user.fullname || '').toLowerCase()
  const email = (user.email || '').toLowerCase()
  const role = (user.role || '').toLowerCase()

  const matchesGlobal =
    name.includes(keyword) ||
    email.includes(keyword) ||
    role.includes(keyword)

  const matchesName = name.includes(nameKeyword)
  const matchesEmail = email.includes(emailKeyword)
  const matchesRole = role.includes(roleKeyword)

  return matchesGlobal && matchesName && matchesEmail && matchesRole
})
    .sort((a, b) => {
      const valueA = String(
  userSortKey.value === 'fullName'
    ? (a.fullName || a.fullname || '')
    : (a[userSortKey.value] || '')
).toLowerCase()

const valueB = String(
  userSortKey.value === 'fullName'
    ? (b.fullName || b.fullname || '')
    : (b[userSortKey.value] || '')
).toLowerCase()

      if (valueA < valueB) {
        return userSortOrder.value === 'asc' ? -1 : 1
      }

      if (valueA > valueB) {
        return userSortOrder.value === 'asc' ? 1 : -1
      }

      return 0
    })
})

const paginatedUsers = computed(() => {
  const start = (userCurrentPage.value - 1) * userPageSize
  const end = start + userPageSize

  return filteredUsers.value.slice(start, end)
})

const userTotalPages = computed(() => {
  return Math.ceil(filteredUsers.value.length / userPageSize)
})

const sortUsers = (key) => {
  if (userSortKey.value === key) {
    userSortOrder.value =
      userSortOrder.value === 'asc' ? 'desc' : 'asc'
  } else {
    userSortKey.value = key
    userSortOrder.value = 'asc'
  }
}

const filteredRegistrations = computed(() => {
  const keyword = registrationSearch.value.toLowerCase()
  const nameKeyword = registrationNameSearch.value.toLowerCase()
  const eventKeyword = registrationEventSearch.value.toLowerCase()
  const emailKeyword = registrationEmailSearch.value.toLowerCase()
  const phoneKeyword = registrationPhoneSearch.value.toLowerCase()
  const statusKeyword = registrationStatusSearch.value.toLowerCase()

  return registrations.value
    .filter(registration => {
      const name = (registration.fullName || '').toLowerCase()
      const event = (registration.eventTitle || '').toLowerCase()
      const email = (registration.email || '').toLowerCase()
      const phone = (registration.phone || '').toLowerCase()
      const status = (registration.status || '').toLowerCase()

      const matchesGlobal =
        name.includes(keyword) ||
        event.includes(keyword) ||
        email.includes(keyword) ||
        phone.includes(keyword) ||
        status.includes(keyword)

      const matchesName = name.includes(nameKeyword)
      const matchesEvent = event.includes(eventKeyword)
      const matchesEmail = email.includes(emailKeyword)
      const matchesPhone = phone.includes(phoneKeyword)
      const matchesStatus = status.includes(statusKeyword)

      return (
        matchesGlobal &&
        matchesName &&
        matchesEvent &&
        matchesEmail &&
        matchesPhone &&
        matchesStatus
      )
    })
    .sort((a, b) => {
      const valueA = String(a[registrationSortKey.value] || '').toLowerCase()
      const valueB = String(b[registrationSortKey.value] || '').toLowerCase()

      if (valueA < valueB) {
        return registrationSortOrder.value === 'asc' ? -1 : 1
      }

      if (valueA > valueB) {
        return registrationSortOrder.value === 'asc' ? 1 : -1
      }

      return 0
    })
})

const paginatedRegistrations = computed(() => {
  const start =
    (registrationCurrentPage.value - 1) * registrationPageSize
  const end = start + registrationPageSize

  return filteredRegistrations.value.slice(start, end)
})

const registrationTotalPages = computed(() => {
  return Math.ceil(
    filteredRegistrations.value.length / registrationPageSize
  )
})

const sortRegistrations = (key) => {
  if (registrationSortKey.value === key) {
    registrationSortOrder.value =
      registrationSortOrder.value === 'asc' ? 'desc' : 'asc'
  } else {
    registrationSortKey.value = key
    registrationSortOrder.value = 'asc'
  }
}

const saveUsers = () => {
  localStorage.setItem('users', JSON.stringify(users.value))
}

const updateRole = () => {
  saveUsers()
  message.value = 'User role updated successfully.'
}

const deleteUser = (userId) => {
  const selectedUser = users.value.find(
    user => user.id === userId
  )

  if (selectedUser.role === 'admin') {
    message.value = 'The administrator account cannot be deleted.'
    return
  }

  const confirmed = window.confirm(
    'Are you sure you want to delete this user?'
  )

  if (confirmed) {
    users.value = users.value.filter(
      user => user.id !== userId
    )

    saveUsers()
    message.value = 'User deleted successfully.'
  }
}
const saveRegistrations = () => {
  localStorage.setItem(
    'eventRegistrations',
    JSON.stringify(registrations.value)
  )
}

const updateRegistrationStatus = () => {
  saveRegistrations()
  registrationMessage.value =
  'Registration status updated successfully.'
}

const deleteRegistration = (registrationId) => {
  const confirmed = window.confirm(
    'Are you sure you want to delete this registration?'
  )

  if (confirmed) {
    registrations.value = registrations.value.filter(
      registration => registration.id !== registrationId
    )

    saveRegistrations()
    registrationMessage.value =
  'Registration deleted successfully.'
  }
}
</script>

<template>
  <main id="main-content" class="admin-page" tabindex="-1">
    <section class="admin-panel">
      <h2>Admin User Management</h2>

      <p>
        Manage registered MGWI user accounts and access roles.
      </p>

      <p v-if="message" class="success-message">
        {{ message }}
      </p>

      <div v-if="users.length > 0" class="table-wrapper">
        <input
           v-model="userSearch"
           type="text"
           placeholder="Search users"
         />

        <table>
          <thead>
            <tr>
              <th @click="sortUsers('fullName')">Full Name</th>
              <th @click="sortUsers('email')">Email</th>
              <th @click="sortUsers('role')">Role</th>
              <th>Action</th>
            </tr>
            <tr>
  <th>
    <input
      v-model="userNameSearch"
      type="text"
      placeholder="Search name"
    />
  </th>

  <th>
    <input
      v-model="userEmailSearch"
      type="text"
      placeholder="Search email"
    />
  </th>

  <th>
    <input
      v-model="userRoleSearch"
      type="text"
      placeholder="Search role"
    />
  </th>

  <th></th>
</tr>

          </thead>

          <tbody>
            <tr
              v-for="user in paginatedUsers"
              :key="user.id"
            >
              <td>{{ user.fullName || user.fullname }}</td>
              <td>{{ user.email }}</td>

              <td>
                <select
                  v-model="user.role"
                  :disabled="user.email === 'admin@mgwi.org'"
                  @change="updateRole"
                >
                  <option value="user">User</option>
                  <option value="admin">Admin</option>
                </select>
              </td>

              <td>
                <button
                  type="button"
                  class="delete-button"
                  :disabled="user.role === 'admin'"
                  @click="deleteUser(user.id)"
                >
                  Delete
                </button>
              </td>
            </tr>
          </tbody>
        </table>

<div class="pagination">
  <button
    @click="userCurrentPage--"
    :disabled="userCurrentPage === 1"
  >
    Previous
  </button>

  <span>
    Page {{ userCurrentPage }} of {{ userTotalPages }}
  </span>

  <button
    @click="userCurrentPage++"
    :disabled="userCurrentPage === userTotalPages"
  >
    Next
  </button>
</div>

</div>

<p v-else>
  No registered users found.
</p>
      <div class="registration-management">
  <h2>Event Registration Management</h2>

  <p>
    Review and manage registrations for MGWI environmental events.
  </p>
  <p
  v-if="registrationMessage"
  class="success-message"
>
  {{ registrationMessage }}
</p>

  <div
  v-if="registrations.length > 0"
  class="table-wrapper"
>
  <input
    v-model="registrationSearch"
    type="text"
    placeholder="Search registrations"
  />

  
    <table>
      <thead>
        <tr>
         <th @click="sortRegistrations('fullName')">Participant</th>
         <th @click="sortRegistrations('eventTitle')">Event</th>
         <th @click="sortRegistrations('email')">Email</th>
         <th @click="sortRegistrations('phone')">Phone</th>
         <th @click="sortRegistrations('status')">Status</th>
<th>Action</th>
        </tr>
        <tr>
  <th>
    <input
      v-model="registrationNameSearch"
      type="text"
      placeholder="Search participant"
    />
  </th>

  <th>
    <input
      v-model="registrationEventSearch"
      type="text"
      placeholder="Search event"
    />
  </th>

  <th>
    <input
      v-model="registrationEmailSearch"
      type="text"
      placeholder="Search email"
    />
  </th>

  <th>
    <input
      v-model="registrationPhoneSearch"
      type="text"
      placeholder="Search phone"
    />
  </th>

  <th>
    <input
      v-model="registrationStatusSearch"
      type="text"
      placeholder="Search status"
    />
  </th>

  <th></th>
</tr>

      </thead>

      <tbody>
        <tr
          v-for="registration in paginatedRegistrations"
          :key="registration.id"
        >
          <td>{{ registration.fullName }}</td>
          <td>{{ registration.eventTitle }}</td>
          <td>{{ registration.email }}</td>
          <td>{{ registration.phone }}</td>

          <td>
            <select
              v-model="registration.status"
              @change="updateRegistrationStatus"
            >
              <option value="Pending">Pending</option>
              <option value="Approved">Approved</option>
              <option value="Rejected">Rejected</option>
            </select>
          </td>

          <td>
            <button
              type="button"
              class="delete-button"
              @click="deleteRegistration(registration.id)"
            >
              Delete
            </button>
          </td>
        </tr>
      </tbody>
    </table>
    <div class="pagination">
  <button
    @click="registrationCurrentPage--"
    :disabled="registrationCurrentPage === 1"
  >
    Previous
  </button>

  <span>
    Page {{ registrationCurrentPage }} of {{ registrationTotalPages }}
  </span>

  <button
    @click="registrationCurrentPage++"
    :disabled="registrationCurrentPage === registrationTotalPages"
  >
    Next
  </button>
</div>

  </div>

  <p v-else>
    No event registrations found.
  </p>
</div>
    </section>
  </main>
</template>
<style scoped>
.admin-page {
  min-height: 70vh;
  padding: 60px 24px;
  background-color: #f5f8f5;
}

.admin-panel {
  max-width: 1000px;
  margin: 0 auto;
  padding: 32px;
  background-color: white;
  border: 1px solid #cccccc;
}

.admin-panel h2 {
  margin-top: 0;
  color: #276738;
}

.success-message {
  padding: 12px;
  background-color: #e4f3e7;
  color: #276738;
  font-weight: bold;
}

.registration-management {
  margin-top: 48px;
  padding-top: 32px;
  border-top: 2px solid #dddddd;
}

.table-wrapper {
  margin-top: 24px;
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
}

th,
td {
  padding: 14px;
  border: 1px solid #cccccc;
  text-align: left;
}

th {
  background-color: #276738;
  color: white;
}

select {
  padding: 8px;
  font-size: 15px;
}

.delete-button {
  padding: 8px 12px;
  border: none;
  background-color: #b00020;
  color: white;
  cursor: pointer;
}

.delete-button:hover {
  background-color: #800018;
}

.delete-button:disabled {
  background-color: #999999;
  cursor: not-allowed;
}

@media (max-width: 576px) {
  .admin-page {
    padding: 30px 16px;
  }

  .admin-panel {
    padding: 20px;
  }

  th,
  td {
    padding: 10px;
    font-size: 14px;
  }
}
</style>

