<template>
  <nav class="navbar">
    <div class="container">
      <router-link to="/" class="logo">
        <div class="logo-circle">
          <img src="@/assets/check.svg" alt="VetCare" />
        </div>
        <span class="logo-text">VetCare</span>
      </router-link>
      <button 
        @click="toggleMobileMenu" 
        class="mobile-menu-btn"
        :class="{ 'active': mobileMenuOpen }"
        aria-label="Toggle mobile menu"
      >
        <span></span>
        <span></span>
        <span></span>
      </button>
      <div class="nav-links" :class="{ 'mobile-open': mobileMenuOpen }">
        <router-link 
          v-for="link in navLinks" 
          :key="link.path"
          :to="link.path"
          @click="closeMobileMenu"
          class="nav-link"
          :class="{ 'active': $route.path === link.path }"
        >
          <i :class="link.icon"></i>
          <span class="nav-label">{{ link.name }}</span>
        </router-link>
      </div>
      <button class="btn btn-primary agendar-btn desktop-only">
        <i class="fas fa-calendar-plus"></i>
        <span>Agendar Consulta</span>
      </button>
    </div>
  </nav>
</template>

<script setup lang="ts">
import { ref } from 'vue'



const mobileMenuOpen = ref(false)

const navLinks = [
  { path: '/dashboard', name: 'Dashboard', icon: 'fas fa-tachometer-alt' },
  { path: '/mascotas', name: 'Mascotas', icon: 'fas fa-paw' },
  { path: '/usuarios', name: 'Usuarios', icon: 'fas fa-users' },
  { path: '/veterinarios', name: 'Veterinarios', icon: 'fas fa-user-md' },
  { path: '/consultas', name: 'Consultas', icon: 'fas fa-stethoscope' },
  { path: '/adopciones', name: 'Adopciones', icon: 'fas fa-heart' },
  { path: '/veterinarias', name: 'Veterinarias', icon: 'fas fa-hospital' },
  { path: '/tienda', name: 'Tienda', icon: 'fas fa-shopping-cart' },
  { path: '/reportes', name: 'Reportes', icon: 'fas fa-chart-bar' }
]

const toggleMobileMenu = () => {
  mobileMenuOpen.value = !mobileMenuOpen.value
}

const closeMobileMenu = () => {
  mobileMenuOpen.value = false
}
</script>

<style scoped>
.navbar {
  background: white;
  padding: 0;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  position: sticky;
  top: 0;
  z-index: 1000;
}
.container {
  max-width: 1400px;
  margin: 0 auto;
  padding: 0 1rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  min-height: 70px;
}
.logo {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  text-decoration: none;
  color: var(--primary-color);
  font-weight: 700;
  font-size: 1.5rem;
}
.logo-circle {
  width: 45px;
  height: 45px;
  background: linear-gradient(135deg, var(--primary-color), #0056b3);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4px 15px rgba(26, 115, 232, 0.3);
}
.logo-circle img {
  width: 26px;
  height: 26px;
  filter: brightness(0) invert(1);
}
.logo-text {
  font-size: clamp(1.2rem, 3vw, 1.5rem);
  font-weight: 800;
  background: linear-gradient(135deg, var(--primary-color), #0056b3);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.nav-links {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  transition: right 0.3s ease;
}
.nav-link {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  text-decoration: none;
  color: var(--dark-color);
  font-weight: 500;
  padding: 0.75rem 1rem;
  border-radius: var(--border-radius);
  transition: background 0.2s, color 0.2s;
  position: relative;
  white-space: nowrap;
}
.nav-link:hover {
  color: var(--primary-color);
  background: rgba(26, 115, 232, 0.1);
}
.nav-link.active {
  color: var(--primary-color);
  background: rgba(26, 115, 232, 0.15);
  font-weight: 600;
}
.nav-link.active::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 20px;
  height: 3px;
  background: var(--primary-color);
  border-radius: 2px;
}
.nav-link i {
  font-size: 1.1rem;
  width: 20px;
  text-align: center;
}
.nav-label {
  display: inline-block;
}
.agendar-btn {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-weight: 600;
  box-shadow: 0 4px 15px rgba(26, 115, 232, 0.3);
}
.desktop-only {
  display: none;
}
.mobile-menu-btn {
  display: none;
  flex-direction: column;
  justify-content: space-around;
  width: 30px;
  height: 30px;
  background: transparent;
  border: none;
  cursor: pointer;
  padding: 0;
  z-index: 1001;
}
.mobile-menu-btn span {
  width: 100%;
  height: 3px;
  background: var(--primary-color);
  border-radius: 2px;
  transition: 0.3s;
}
.mobile-menu-btn.active span:nth-child(1) {
  transform: rotate(45deg) translate(6px, 6px);
}
.mobile-menu-btn.active span:nth-child(2) {
  opacity: 0;
}
.mobile-menu-btn.active span:nth-child(3) {
  transform: rotate(-45deg) translate(6px, -6px);
}
@media (max-width: 767.98px) {
  .container {
    padding: 0 0.75rem;
    min-height: 60px;
  }
  .logo {
    gap: 0.5rem;
  }
  .logo-circle {
    width: 40px;
    height: 40px;
  }
  .logo-circle img {
    width: 22px;
    height: 22px;
  }
  .logo-text {
    font-size: 1.2rem;
  }
  .mobile-menu-btn {
    display: flex;
  }
  .nav-links {
    position: fixed;
    top: 0;
    right: -100%;
    width: 260px;
    height: 100vh;
    background: white;
    flex-direction: column;
    justify-content: flex-start;
    align-items: stretch;
    gap: 0;
    padding: 80px 1rem 2rem;
    box-shadow: -5px 0 15px rgba(0, 0, 0, 0.1);
    transition: right 0.3s ease;
    overflow-y: auto;
  }
  .nav-links.mobile-open {
    right: 0;
  }
  .nav-link {
    width: 100%;
    justify-content: flex-start;
    padding: 1rem;
    border-radius: var(--border-radius);
    margin-bottom: 0.5rem;
    font-size: 1.1rem;
  }
  .nav-label {
    display: inline-block;
  }
  .desktop-only {
    display: none;
  }
}
@media (min-width: 768px) {
  .desktop-only {
    display: flex;
  }
  .mobile-menu-btn {
    display: none;
  }
}
</style>
