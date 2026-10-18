import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import RegisterView from '../views/RegisterView.vue'
import LoginView from '../views/LoginView.vue'
import AdminView from '../views/AdminView.vue'
import EmailView from '../views/EmailView.vue'
import MyRegistrationsView from '../views/MyRegistrationsView.vue'
import { currentUser } from '../data/auth.js'

const routes = [
  {
    path: '/',
    name: 'home',
    component: HomeView
  },
  {
    path: '/register',
    name: 'register',
    component: RegisterView
  },
  {
    path: '/login',
    name: 'login',
    component: LoginView
  },
  {
    path: '/email',
    name: 'email',
    component: EmailView
  },
  {
    path: '/admin',
    name: 'admin',
    component: AdminView,
    meta: {
      requiresAuth: true,
      role: 'admin'
    }
  },
  {
    path: '/my-registrations',
    name: 'my-registrations',
    component: MyRegistrationsView,
    meta: {
      requiresAuth: true,
      role: 'user'
    }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const user = currentUser.value

  if (to.meta.requiresAuth && !user) {
    next('/login')
  } else if (
    to.meta.role &&
    (!user || user.role !== to.meta.role)
  ) {
    next('/')
  } else {
    next()
  }
})

export default router
