<template>
  <div class="container">
    <section class="consultations">
      <!-- Header -->
      <div class="consultations-header text-center mb-4">
        <h1>Consultas Veterinarias</h1>
        <p>Agenda citas con nuestros veterinarios especializados para cuidar de tu mascota.</p>
        <button class="primary-button" @click="showForm = true">
          <span class="icon">📅</span> Agendar Consulta
        </button>
      </div>

      <!-- Formulario de Consulta -->
      <div v-if="showForm" class="consultation-form-overlay">
        <div class="consultation-form">
          <h2>Nueva Consulta</h2>
          <form @submit.prevent="handleSubmit">
            <div class="form-group">
              <label for="usuario_id">ID Usuario</label>
              <input v-model="formData.usuario_id" id="usuario_id" type="number" required>
            </div>
            <div class="form-group">
              <label for="mascota_id">ID Mascota</label>
              <input v-model="formData.mascota_id" id="mascota_id" type="number" required>
            </div>
            <div class="form-group">
              <label for="veterinario_id">ID Veterinario</label>
              <input v-model="formData.veterinario_id" id="veterinario_id" type="number" required>
            </div>
            <div class="form-row">
              <div class="form-group">
                <label for="fecha">Fecha</label>
                <input v-model="formData.fecha" id="fecha" type="date" required>
              </div>
              <div class="form-group">
                <label for="hora">Hora</label>
                <input v-model="formData.hora" id="hora" type="time" required>
              </div>
            </div>
            <div class="form-group">
              <label for="motivo">Motivo de la Consulta</label>
              <textarea v-model="formData.motivo" id="motivo" rows="3" required></textarea>
            </div>
            <div class="form-actions">
              <button type="button" class="secondary-button" @click="showForm = false">
                Cancelar
              </button>
              <button type="submit" class="primary-button">
                Confirmar Cita
              </button>
            </div>
          </form>
        </div>
      </div>

      <!-- Lista de Consultas -->
      <div class="consultations-list">
        <h2 class="section-title">Próximas Consultas</h2>
        <div class="consultation-cards">
          <div 
            v-for="consultation in store.consultas" 
            :key="consultation.id"
            class="consultation-card"
          >
            <div class="card-header">
              <span class="date">{{ formatDate(consultation.fecha) }}</span>
              <span class="time">{{ consultation.hora }}</span>
            </div>
            <div class="card-body">
              <h3>ID Mascota: {{ consultation.mascota_id }}</h3>
              <p class="owner">ID Usuario: {{ consultation.usuario_id }}</p>
              <p class="reason">{{ consultation.motivo }}</p>
            </div>
            <div class="card-footer">
              <span class="status" :class="consultation.estado">
                {{ getStatusText(consultation.estado) }}
              </span>
              <button 
                v-if="consultation.estado === 'pendiente'"
                class="cancel-button"
                @click="cancelConsultation(consultation.id)"
              >
                Cancelar
              </button>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useConsultasStore } from '../stores/consultas'

const store = useConsultasStore()
const showForm = ref(false)
const formData = ref({
  usuario_id: 1,
  mascota_id: 1,
  veterinario_id: 1,
  fecha: '',
  hora: '',
  motivo: ''
})

const statusText = {
  pendiente: 'Pendiente',
  confirmada: 'Confirmada',
  completada: 'Completada',
  cancelada: 'Cancelada'
}

onMounted(() => {
  store.fetchConsultas()
})

const handleSubmit = async () => {
  await store.addConsulta({
    ...formData.value,
    estado: 'pendiente',
    notas: ''
  })
  showForm.value = false
  formData.value = {
    usuario_id: 1,
    mascota_id: 1,
    veterinario_id: 1,
    fecha: '',
    hora: '',
    motivo: ''
  }
}

const cancelConsultation = async (id: number) => {
  await store.updateConsulta(id, { estado: 'cancelada' })
}

const formatDate = (date: string) => {
  return new Date(date).toLocaleDateString('es-ES', {
    weekday: 'long',
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  })
}

const getStatusText = (estado: string) => statusText[estado as keyof typeof statusText] || estado
</script>

<style scoped>
.consultations {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem 1rem;
}

.consultations-header {
  margin-bottom: 3rem;
}

.primary-button {
  background-color: var(--primary-color, #1a73e8);
  color: white;
  padding: 0.75rem 1.5rem;
  border-radius: 8px;
  border: none;
  cursor: pointer;
  font-weight: 600;
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  transition: all 0.2s;
}

.primary-button:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 8px rgba(0,0,0,0.1);
}

.consultation-form-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0,0,0,0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.consultation-form {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  width: 100%;
  max-width: 500px;
  box-shadow: 0 8px 16px rgba(0,0,0,0.1);
}

.form-group {
  margin-bottom: 1rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: 500;
}

.form-group input,
.form-group textarea {
  width: 100%;
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 1rem;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 1rem;
  margin-top: 2rem;
}

.secondary-button {
  background-color: #f5f5f5;
  color: #333;
  padding: 0.75rem 1.5rem;
  border-radius: 8px;
  border: 1px solid #ddd;
  cursor: pointer;
  font-weight: 600;
}

.consultation-cards {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 2rem;
  margin-top: 2rem;
}

.consultation-card {
  background: white;
  border-radius: 12px;
  box-shadow: 0 4px 6px rgba(0,0,0,0.05);
  overflow: hidden;
  transition: transform 0.2s;
}

.consultation-card:hover {
  transform: translateY(-5px);
}

.card-header {
  background: var(--primary-color, #1a73e8);
  color: white;
  padding: 1rem;
  display: flex;
  justify-content: space-between;
}

.card-body {
  padding: 1rem;
}

.card-body h3 {
  margin: 0 0 0.5rem 0;
  color: var(--primary-color, #1a73e8);
}

.owner {
  color: #666;
  font-size: 0.9rem;
  margin-bottom: 0.5rem;
}

.reason {
  font-size: 0.95rem;
  line-height: 1.4;
}

.card-footer {
  padding: 1rem;
  background: #f9f9f9;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.status {
  font-size: 0.9rem;
  font-weight: 500;
  padding: 0.25rem 0.75rem;
  border-radius: 15px;
}

.status.pending { background: #fff3e0; color: #e65100; }
.status.confirmed { background: #e3f2fd; color: #1565c0; }
.status.completed { background: #e8f5e9; color: #2e7d32; }
.status.cancelled { background: #ffebee; color: #c62828; }

.cancel-button {
  background: none;
  border: none;
  color: #c62828;
  cursor: pointer;
  font-size: 0.9rem;
  padding: 0.25rem 0.5rem;
}

.cancel-button:hover {
  text-decoration: underline;
}

@media (max-width: 768px) {
  .consultation-cards {
    grid-template-columns: 1fr;
  }

  .form-row {
    grid-template-columns: 1fr;
  }

  .consultation-form {
    margin: 1rem;
    max-height: 90vh;
    overflow-y: auto;
  }
}
</style>