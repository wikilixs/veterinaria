<template>
  <div class="container">
    <section class="locations">
      <div class="locations-header text-center mb-4">
        <h1>Directorio de Veterinarias</h1>
        <p>Encuentra veterinarias cercanas con especialidades específicas</p>
      </div>

      <!-- Filtro de Especialidades -->
      <div class="specialties-filter">
        <h2>Especialidades</h2>
        <div class="filter-buttons">
          <button
            v-for="specialty in specialties"
            :key="specialty"
            class="filter-btn"
            :class="{ active: selectedSpecialty === specialty }"
            @click="filterBySpecialty(specialty)"
          >
            {{ specialty }}
          </button>
        </div>
      </div>

      <!-- Lista de Veterinarias -->
      <div class="locations-grid">
        <div
          v-for="location in filteredLocations"
          :key="location.id"
          class="location-card"
        >
          <div class="location-info">
            <h3>{{ location.nombre }}</h3>
            <p class="address">
              <span class="icon">📍</span> {{ location.direccion }}
            </p>
            <p class="contact">
              <span class="icon">📞</span> {{ location.telefono }}
              <br>
              <span class="icon">✉️</span> {{ location.email }}
            </p>

            <div class="specialties">
              <h4>Especialidades:</h4>
              <div class="specialty-tags">
                <span 
                  v-for="specialty in location.especialidades ? location.especialidades.split(',') : []" 
                  :key="specialty"
                  class="specialty-tag"
                >
                  {{ specialty.trim() }}
                </span>
              </div>
            </div>

            <div class="schedule">
              <h4>Horario:</h4>
              <div class="schedule-grid">
                <div class="schedule-row">
                  <span class="day">{{ location.horario }}</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useVeterinariasStore } from '../stores/veterinarias'

const store = useVeterinariasStore()
const selectedSpecialty = ref('Todas')

onMounted(() => {
  store.fetchVeterinarias()
})

const specialties = computed(() => {
  const allSpecialties = new Set<string>(['Todas'])
  store.veterinarias.forEach((location: any) => {
    if (location.especialidades) {
      location.especialidades.split(',').forEach((specialty: string) => {
        allSpecialties.add(specialty.trim())
      })
    }
  })
  return Array.from(allSpecialties)
})

const filteredLocations = computed(() => {
  if (selectedSpecialty.value === 'Todas') {
    return store.veterinarias
  }
  return store.veterinarias.filter((location: any) =>
    location.especialidades && location.especialidades.split(',').map((s: string) => s.trim()).includes(selectedSpecialty.value)
  )
})

const filterBySpecialty = (specialty: string) => {
  selectedSpecialty.value = specialty
}
</script>

<style scoped>
.locations {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem 1rem;
}

.specialties-filter {
  margin-bottom: 2rem;
}

.filter-buttons {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-top: 1rem;
}

.filter-btn {
  padding: 0.5rem 1rem;
  border: 1px solid #ddd;
  border-radius: 20px;
  background: white;
  cursor: pointer;
  transition: all 0.2s;
}

.filter-btn:hover {
  background: #f5f5f5;
}

.filter-btn.active {
  background: var(--primary-color, #1a73e8);
  color: white;
  border-color: var(--primary-color, #1a73e8);
}

.locations-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: 2rem;
}

.location-card {
  background: white;
  border-radius: 12px;
  box-shadow: 0 4px 6px rgba(0,0,0,0.05);
  overflow: hidden;
  transition: transform 0.2s;
}

.location-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 8px 12px rgba(0,0,0,0.1);
}

.location-info {
  padding: 1.5rem;
}

.location-info h3 {
  color: var(--primary-color, #1a73e8);
  margin-bottom: 1rem;
}

.address, .contact {
  display: flex;
  gap: 0.5rem;
  align-items: flex-start;
  margin-bottom: 0.75rem;
  color: #666;
}

.icon {
  font-size: 1.2rem;
}

.specialties {
  margin: 1.5rem 0;
}

.specialty-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-top: 0.5rem;
}

.specialty-tag {
  background: #e3f2fd;
  color: #1565c0;
  padding: 0.25rem 0.75rem;
  border-radius: 15px;
  font-size: 0.9rem;
}

.schedule {
  margin-top: 1.5rem;
}

.schedule h4 {
  margin-bottom: 0.5rem;
}

.schedule-grid {
  display: grid;
  gap: 0.5rem;
}

.schedule-row {
  display: grid;
  grid-template-columns: 100px 1fr;
  gap: 1rem;
  font-size: 0.9rem;
}

.day {
  color: #666;
}

.hours {
  color: #333;
}

@media (max-width: 768px) {
  .locations-grid {
    grid-template-columns: 1fr;
  }

  .filter-buttons {
    justify-content: center;
  }

  .location-info {
    padding: 1rem;
  }

  .schedule-row {
    grid-template-columns: 80px 1fr;
  }
}
</style>
