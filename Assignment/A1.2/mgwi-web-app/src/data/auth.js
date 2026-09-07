import { ref } from 'vue'

const savedUser = JSON.parse(localStorage.getItem('currentUser'))

export const currentUser = ref(savedUser)

export const setCurrentUser = (user) => {
  currentUser.value = user
  localStorage.setItem('currentUser', JSON.stringify(user))
}

export const logoutUser = () => {
  currentUser.value = null
  localStorage.removeItem('currentUser')
}