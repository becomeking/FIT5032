<script setup>
import { ref, computed, onMounted } from 'vue'
import { httpsCallable } from 'firebase/functions'
import { functions } from '../firebase/init.js'

const users = ref(
  JSON.parse(localStorage.getItem('users')) || []
)

const registrations = ref(
  JSON.parse(localStorage.getItem('eventRegistrations')) || []
)
const message = ref('')
const registrationMessage = ref('')
const userExportMessage = ref('')
const registrationExportMessage = ref('')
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
const registrationSummary = ref(null)
const summaryLoading = ref(false)
const summaryError = ref('')

const loadRegistrationSummary = async () => {
  summaryLoading.value = true
  summaryError.value = ''

  try {
    const getRegistrationSummary = httpsCallable(
      functions,
      'getRegistrationSummary'
    )
    const result = await getRegistrationSummary()
    registrationSummary.value = result.data
  } catch (error) {
    summaryError.value =
      'The server registration summary could not be loaded.'
  } finally {
    summaryLoading.value = false
  }
}

onMounted(loadRegistrationSummary)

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
  return Math.max(1, Math.ceil(filteredUsers.value.length / userPageSize))
})

const sortUsers = (key) => {
  userCurrentPage.value = 1

  if (userSortKey.value === key) {
    userSortOrder.value =
      userSortOrder.value === 'asc' ? 'desc' : 'asc'
  } else {
    userSortKey.value = key
    userSortOrder.value = 'asc'
  }
}

const getUserSortDirection = (key) => {
  if (userSortKey.value !== key) {
    return 'none'
  }

  return userSortOrder.value === 'asc' ? 'ascending' : 'descending'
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
  return Math.max(1, Math.ceil(
    filteredRegistrations.value.length / registrationPageSize
  ))
})

const sortRegistrations = (key) => {
  registrationCurrentPage.value = 1

  if (registrationSortKey.value === key) {
    registrationSortOrder.value =
      registrationSortOrder.value === 'asc' ? 'desc' : 'asc'
  } else {
    registrationSortKey.value = key
    registrationSortOrder.value = 'asc'
  }
}

const getRegistrationSortDirection = (key) => {
  if (registrationSortKey.value !== key) {
    return 'none'
  }

  return registrationSortOrder.value === 'asc'
    ? 'ascending'
    : 'descending'
}

const downloadFile = (content, fileName, fileType) => {
  const file = new Blob([content], { type: fileType })
  const fileUrl = URL.createObjectURL(file)
  const downloadLink = document.createElement('a')

  downloadLink.href = fileUrl
  downloadLink.download = fileName
  downloadLink.click()

  URL.revokeObjectURL(fileUrl)
}

const escapeCsvValue = (value) => {
  const text = String(value || '').replace(/"/g, '""')
  return `"${text}"`
}

const createCsv = (rows, columns) => {
  const headings = columns.map(column => escapeCsvValue(column.heading))
  const dataRows = rows.map(row => {
    return columns.map(column => escapeCsvValue(row[column.key]))
  })

  return [headings, ...dataRows]
    .map(row => row.join(','))
    .join('\n')
}

const currentDate = () => {
  return new Date().toISOString().slice(0, 10)
}

const exportUsers = (format) => {
  userExportMessage.value = ''

  const exportData = filteredUsers.value.map(user => ({
    fullName: user.fullName || user.fullname || '',
    email: user.email || '',
    role: user.role || ''
  }))

  if (exportData.length === 0) {
    userExportMessage.value = 'There are no matching users to export.'
    return
  }

  if (format === 'csv') {
    const csv = createCsv(exportData, [
      { heading: 'Full Name', key: 'fullName' },
      { heading: 'Email', key: 'email' },
      { heading: 'Role', key: 'role' }
    ])

    downloadFile(
      `\uFEFF${csv}`,
      `mgwi-users-${currentDate()}.csv`,
      'text/csv;charset=utf-8'
    )
  } else {
    downloadFile(
      JSON.stringify(exportData, null, 2),
      `mgwi-users-${currentDate()}.json`,
      'application/json;charset=utf-8'
    )
  }

  userExportMessage.value =
    `${exportData.length} matching users exported as ${format.toUpperCase()}.`
}

const exportRegistrations = (format) => {
  registrationExportMessage.value = ''

  const exportData = filteredRegistrations.value.map(registration => ({
    fullName: registration.fullName || '',
    eventTitle: registration.eventTitle || '',
    email: registration.email || '',
    phone: registration.phone || '',
    status: registration.status || ''
  }))

  if (exportData.length === 0) {
    registrationExportMessage.value =
      'There are no matching registrations to export.'
    return
  }

  if (format === 'csv') {
    const csv = createCsv(exportData, [
      { heading: 'Participant', key: 'fullName' },
      { heading: 'Event', key: 'eventTitle' },
      { heading: 'Email', key: 'email' },
      { heading: 'Phone', key: 'phone' },
      { heading: 'Status', key: 'status' }
    ])

    downloadFile(
      `\uFEFF${csv}`,
      `mgwi-registrations-${currentDate()}.csv`,
      'text/csv;charset=utf-8'
    )
  } else {
    downloadFile(
      JSON.stringify(exportData, null, 2),
      `mgwi-registrations-${currentDate()}.json`,
      'application/json;charset=utf-8'
    )
  }

  registrationExportMessage.value =
    `${exportData.length} matching registrations exported as ${format.toUpperCase()}.`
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
    userCurrentPage.value = Math.min(
      userCurrentPage.value,
      userTotalPages.value
    )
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
    registrationCurrentPage.value = Math.min(
      registrationCurrentPage.value,
      registrationTotalPages.value
    )
    registrationMessage.value =
  'Registration deleted successfully.'
  }
}
</script>

<template>
  <main id="main-content" class="admin-page" tabindex="-1">
    <section class="admin-panel">
      <section class="summary-section" aria-labelledby="summary-heading">
        <h2 id="summary-heading">Server Registration Summary</h2>

        <p>
          Registration totals calculated by a Firebase Cloud Function.
        </p>

        <button
          type="button"
          :disabled="summaryLoading"
          @click="loadRegistrationSummary"
        >
          {{ summaryLoading ? 'Loading...' : 'Refresh summary' }}
        </button>

        <p
          v-if="summaryError"
          class="error-message"
          role="alert"
        >
          {{ summaryError }}
        </p>

        <dl v-if="registrationSummary" class="summary-grid">
          <div>
            <dt>Total</dt>
            <dd>{{ registrationSummary.total }}</dd>
          </div>
          <div>
            <dt>Pending</dt>
            <dd>{{ registrationSummary.pending }}</dd>
          </div>
          <div>
            <dt>Confirmed</dt>
            <dd>{{ registrationSummary.confirmed }}</dd>
          </div>
          <div>
            <dt>Cancelled</dt>
            <dd>{{ registrationSummary.cancelled }}</dd>
          </div>
        </dl>
      </section>

      <h2 id="user-management-heading">Admin User Management</h2>

      <p>
        Manage registered MGWI user accounts and access roles.
      </p>

      <p
        v-if="message"
        class="success-message"
        role="status"
        aria-live="polite"
      >
        {{ message }}
      </p>

      <div v-if="users.length > 0" class="table-wrapper">
        <label for="userSearch">Search all user columns</label>
        <input
          id="userSearch"
          v-model="userSearch"
          type="search"
          placeholder="Search users"
          @input="userCurrentPage = 1"
        />
        <p class="table-summary" role="status" aria-live="polite">
          Showing {{ paginatedUsers.length }} of {{ filteredUsers.length }} matching users.
        </p>

        <div class="export-actions" aria-label="Export user data">
          <button type="button" @click="exportUsers('csv')">
            Export users as CSV
          </button>
          <button type="button" @click="exportUsers('json')">
            Export users as JSON
          </button>
        </div>

        <p
          v-if="userExportMessage"
          class="export-message"
          role="status"
          aria-live="polite"
        >
          {{ userExportMessage }}
        </p>

        <table>
          <caption>
            Registered MGWI users and their access roles
          </caption>
          <thead>
            <tr>
              <th scope="col" :aria-sort="getUserSortDirection('fullName')">
                <button
                  type="button"
                  class="sort-button"
                  @click="sortUsers('fullName')"
                >
                  Full Name
                </button>
              </th>
              <th scope="col" :aria-sort="getUserSortDirection('email')">
                <button
                  type="button"
                  class="sort-button"
                  @click="sortUsers('email')"
                >
                  Email
                </button>
              </th>
              <th scope="col" :aria-sort="getUserSortDirection('role')">
                <button
                  type="button"
                  class="sort-button"
                  @click="sortUsers('role')"
                >
                  Role
                </button>
              </th>
              <th scope="col">Action</th>
            </tr>
            <tr class="filter-row">
              <td>
                <label class="visually-hidden" for="userNameSearch">
                  Search users by full name
                </label>
                <input
                  id="userNameSearch"
                  v-model="userNameSearch"
                  type="search"
                  placeholder="Search name"
                  @input="userCurrentPage = 1"
                />
              </td>
              <td>
                <label class="visually-hidden" for="userEmailSearch">
                  Search users by email
                </label>
                <input
                  id="userEmailSearch"
                  v-model="userEmailSearch"
                  type="search"
                  placeholder="Search email"
                  @input="userCurrentPage = 1"
                />
              </td>
              <td>
                <label class="visually-hidden" for="userRoleSearch">
                  Search users by role
                </label>
                <input
                  id="userRoleSearch"
                  v-model="userRoleSearch"
                  type="search"
                  placeholder="Search role"
                  @input="userCurrentPage = 1"
                />
              </td>
              <td><span class="visually-hidden">No filter</span></td>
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
                  :aria-label="`Role for ${user.fullName || user.fullname}`"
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
                  :aria-label="`Delete ${user.fullName || user.fullname}`"
                  @click="deleteUser(user.id)"
                >
                  Delete
                </button>
              </td>
            </tr>
          </tbody>
        </table>

        <nav class="pagination" aria-label="User table pages">
          <button
            type="button"
            @click="userCurrentPage--"
            :disabled="userCurrentPage <= 1"
          >
            Previous
          </button>

          <span aria-live="polite">
            Page {{ userCurrentPage }} of {{ userTotalPages }}
          </span>

          <button
            type="button"
            @click="userCurrentPage++"
            :disabled="userCurrentPage >= userTotalPages"
          >
            Next
          </button>
        </nav>
      </div>

      <p v-else role="status">
        No registered users found.
      </p>
      <div class="registration-management">
  <h2 id="registration-management-heading">Event Registration Management</h2>

  <p>
    Review and manage registrations for MGWI environmental events.
  </p>
  <p
  v-if="registrationMessage"
  class="success-message"
  role="status"
  aria-live="polite"
>
  {{ registrationMessage }}
</p>

  <div
  v-if="registrations.length > 0"
  class="table-wrapper"
>
  <label for="registrationSearch">Search all registration columns</label>
  <input
    id="registrationSearch"
    v-model="registrationSearch"
    type="search"
    placeholder="Search registrations"
    @input="registrationCurrentPage = 1"
  />
  <p class="table-summary" role="status" aria-live="polite">
    Showing {{ paginatedRegistrations.length }} of
    {{ filteredRegistrations.length }} matching registrations.
  </p>

  <div class="export-actions" aria-label="Export registration data">
    <button type="button" @click="exportRegistrations('csv')">
      Export registrations as CSV
    </button>
    <button type="button" @click="exportRegistrations('json')">
      Export registrations as JSON
    </button>
  </div>

  <p
    v-if="registrationExportMessage"
    class="export-message"
    role="status"
    aria-live="polite"
  >
    {{ registrationExportMessage }}
  </p>

  
    <table>
      <caption>
        MGWI environmental event registrations
      </caption>
      <thead>
        <tr>
         <th scope="col" :aria-sort="getRegistrationSortDirection('fullName')">
           <button type="button" class="sort-button" @click="sortRegistrations('fullName')">
             Participant
           </button>
         </th>
         <th scope="col" :aria-sort="getRegistrationSortDirection('eventTitle')">
           <button type="button" class="sort-button" @click="sortRegistrations('eventTitle')">
             Event
           </button>
         </th>
         <th scope="col" :aria-sort="getRegistrationSortDirection('email')">
           <button type="button" class="sort-button" @click="sortRegistrations('email')">
             Email
           </button>
         </th>
         <th scope="col" :aria-sort="getRegistrationSortDirection('phone')">
           <button type="button" class="sort-button" @click="sortRegistrations('phone')">
             Phone
           </button>
         </th>
         <th scope="col" :aria-sort="getRegistrationSortDirection('status')">
           <button type="button" class="sort-button" @click="sortRegistrations('status')">
             Status
           </button>
         </th>
         <th scope="col">Action</th>
        </tr>
        <tr class="filter-row">
  <td>
    <label class="visually-hidden" for="registrationNameSearch">
      Search registrations by participant
    </label>
    <input
      id="registrationNameSearch"
      v-model="registrationNameSearch"
      type="search"
      placeholder="Search participant"
      @input="registrationCurrentPage = 1"
    />
  </td>

  <td>
    <label class="visually-hidden" for="registrationEventSearch">
      Search registrations by event
    </label>
    <input
      id="registrationEventSearch"
      v-model="registrationEventSearch"
      type="search"
      placeholder="Search event"
      @input="registrationCurrentPage = 1"
    />
  </td>

  <td>
    <label class="visually-hidden" for="registrationEmailSearch">
      Search registrations by email
    </label>
    <input
      id="registrationEmailSearch"
      v-model="registrationEmailSearch"
      type="search"
      placeholder="Search email"
      @input="registrationCurrentPage = 1"
    />
  </td>

  <td>
    <label class="visually-hidden" for="registrationPhoneSearch">
      Search registrations by phone
    </label>
    <input
      id="registrationPhoneSearch"
      v-model="registrationPhoneSearch"
      type="search"
      placeholder="Search phone"
      @input="registrationCurrentPage = 1"
    />
  </td>

  <td>
    <label class="visually-hidden" for="registrationStatusSearch">
      Search registrations by status
    </label>
    <input
      id="registrationStatusSearch"
      v-model="registrationStatusSearch"
      type="search"
      placeholder="Search status"
      @input="registrationCurrentPage = 1"
    />
  </td>

  <td></td>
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
              :aria-label="`Status for ${registration.fullName} at ${registration.eventTitle}`"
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
              :aria-label="`Delete registration for ${registration.fullName}`"
              @click="deleteRegistration(registration.id)"
            >
              Delete
            </button>
          </td>
        </tr>
      </tbody>
    </table>
    <nav class="pagination" aria-label="Registration table pages">
  <button
    type="button"
    @click="registrationCurrentPage--"
    :disabled="registrationCurrentPage <= 1"
  >
    Previous
  </button>

  <span aria-live="polite">
    Page {{ registrationCurrentPage }} of {{ registrationTotalPages }}
  </span>

  <button
    type="button"
    @click="registrationCurrentPage++"
    :disabled="registrationCurrentPage >= registrationTotalPages"
  >
    Next
  </button>
</nav>

  </div>

  <p v-else role="status">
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

.summary-section {
  margin-bottom: 32px;
  padding-bottom: 32px;
  border-bottom: 2px solid #dddddd;
}

.summary-section button {
  padding: 9px 12px;
  border: 1px solid #276738;
  background-color: white;
  cursor: pointer;
}

.summary-section button:disabled {
  cursor: not-allowed;
}

.summary-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 12px;
  margin-top: 20px;
}

.summary-grid div {
  padding: 16px;
  border: 1px solid #cccccc;
  text-align: center;
}

.summary-grid dt {
  font-weight: bold;
}

.summary-grid dd {
  margin: 8px 0 0;
  font-size: 24px;
  color: #276738;
}

.error-message {
  color: #b00020;
  font-weight: bold;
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

.table-wrapper > label {
  display: block;
  margin-bottom: 6px;
  font-weight: bold;
}

.table-wrapper > input {
  width: 100%;
  max-width: 360px;
  padding: 9px;
  border: 1px solid #777777;
  font: inherit;
}

.table-summary {
  margin: 10px 0;
}

.export-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin: 12px 0;
}

.export-actions button {
  padding: 9px 12px;
  border: 1px solid #276738;
  background-color: white;
  color: #1d502b;
  font: inherit;
  cursor: pointer;
}

.export-actions button:hover {
  background-color: #e4f3e7;
}

.export-message {
  margin: 10px 0;
  color: #1d502b;
  font-weight: bold;
}

table {
  width: 100%;
  border-collapse: collapse;
}

caption {
  padding: 12px 0;
  color: #1d502b;
  font-size: 18px;
  font-weight: bold;
  text-align: left;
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

.sort-button {
  padding: 4px 0;
  border: none;
  background: none;
  color: white;
  font: inherit;
  font-weight: bold;
  text-align: left;
  text-decoration: underline;
  cursor: pointer;
}

.sort-button:hover {
  text-decoration-thickness: 3px;
}

.filter-row td {
  background-color: #276738;
}

.filter-row input {
  width: 100%;
  min-width: 130px;
  padding: 7px;
  border: 1px solid #555555;
  font: inherit;
}

.pagination {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-top: 12px;
}

.pagination button {
  padding: 7px 10px;
}

.visually-hidden {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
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

  .summary-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  th,
  td {
    padding: 10px;
    font-size: 14px;
  }
}
</style>

