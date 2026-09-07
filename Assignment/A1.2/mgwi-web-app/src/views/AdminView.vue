<script setup>
import { ref } from 'vue'

const users = ref(
  JSON.parse(localStorage.getItem('users')) || []
)

const message = ref('')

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
</script>

<template>
  <main class="admin-page">
    <section class="admin-panel">
      <h2>Admin User Management</h2>

      <p>
        Manage registered MGWI user accounts and access roles.
      </p>

      <p v-if="message" class="success-message">
        {{ message }}
      </p>

      <div v-if="users.length > 0" class="table-wrapper">
        <table>
          <thead>
            <tr>
              <th>Full Name</th>
              <th>Email</th>
              <th>Role</th>
              <th>Action</th>
            </tr>
          </thead>

          <tbody>
            <tr
              v-for="user in users"
              :key="user.id"
            >
              <td>{{ user.fullName }}</td>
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
      </div>

      <p v-else>
        No registered users found.
      </p>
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

