import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: HomeView
    },
    {
      path: '/consultas',
      name: 'consultas',
      component: () => import('../views/ConsultationsView.vue')
    },
    {
      path: '/adopciones',
      name: 'adopciones',
      component: () => import('../views/AdoptionsView.vue')
    },
    {
      path: '/veterinarias',
      name: 'veterinarias',
      component: () => import('../views/LocationsView.vue')
    },
    {
      path: '/tienda',
      name: 'tienda',
      component: () => import('../views/StoreView.vue')
    }
     ,
     {
       path: '/dashboard',
       name: 'dashboard',
       component: () => import('../views/DashboardView.vue')
     },
     {
      path: '/mascotas',
      name: 'Mascotas',
      component: () => import('../views/MascotasView.vue'),
    },
    {
      path: '/usuarios',
      name: 'Usuarios',
      component: () => import('../views/UsuariosView.vue'),
    },
    {
      path: '/veterinarios',
      name: 'Veterinarias',
      component: () => import('../views/VeterinariosView.vue'),
    },
    {
      path: '/reportes',
      name: 'Reportes',
      component: () => import('../views/ReportesView.vue'),
    },
  ]
})

export default router
