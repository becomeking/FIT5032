import { ref } from 'vue'

export const isAuthenticated = ref(false)

export const login = (username, password) => {
  if (username === 'student' && password === 'Password123!') {
    isAuthenticated.value = true
    return true
  }

  return false
}

export const logout = () => {
  isAuthenticated.value = false
}