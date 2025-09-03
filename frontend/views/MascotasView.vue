<template>
  <div class="entity-view">
    <h1>Gestión de Mascotas</h1>
    
    <!-- Botones de acción -->
    <div class="actions">
      <button @click="showAddForm = true" class="btn btn-primary">
        <i class="fas fa-plus"></i> Agregar Mascota
      </button>
      <button @click="showSearchForm = !showSearchForm" class="btn btn-secondary">
        <i class="fas fa-search"></i> Búsqueda Avanzada
      </button>
    </div>

    <!-- Formulario de búsqueda avanzada -->
    <div v-if="showSearchForm" class="search-form">
      <h3>Búsqueda Avanzada</h3>
      <div class="form-row">
        <div class="form-group">
          <label>Nombre:</label>
          <input v-model="searchFilters.nombre" type="text" placeholder="Buscar por nombre">
        </div>
        <div class="form-group">
          <label>Especie:</label>
          <select v-model="searchFilters.especie">
            <option value="">Todas</option>
            <option value="canino">Canino</option>
            <option value="felino">Felino</option>
          </select>
        </div>
        <div class="form-group">
          <label>Raza:</label>
          <input v-model="searchFilters.raza" type="text" placeholder="Buscar por raza">
        </div>
        <div class="form-group">
          <label>Estado de Adopción:</label>
          <select v-model="searchFilters.adoptado">
            <option value="">Todos</option>
            <option :value="false">Disponibles</option>
            <option :value="true">Adoptados</option>
          </select>
        </div>
        <button @click="buscarMascotas" class="btn btn-primary">Buscar</button>
        <button @click="limpiarBusqueda" class="btn btn-secondary">Limpiar</button>
      </div>
    </div>

    <!-- Formulario de agregar/editar -->
    <div v-if="showAddForm || showEditForm" class="modal-overlay">
      <div class="modal">
        <h3>{{ showEditForm ? 'Editar' : 'Agregar' }} Mascota</h3>
        <form @submit.prevent="showEditForm ? updateMascota() : addMascota()">
          <div class="form-row">
            <div class="form-group">
              <label>Nombre *:</label>
              <input v-model="formData.nombre" type="text" required>
            </div>
            <div class="form-group">
              <label>Especie *:</label>
              <select v-model="formData.especie" required>
                <option value="">Seleccionar especie</option>
                <option value="canino">Canino</option>
                <option value="felino">Felino</option>
              </select>
            </div>
          </div>
          <div class="form-row">
            <div class="form-group">
              <label>Raza:</label>
              <input v-model="formData.raza" type="text">
            </div>
            <div class="form-group">
              <label>Edad:</label>
              <input v-model="formData.edad" type="number" min="0">
            </div>
          </div>
          <div class="form-row">
            <div class="form-group">
              <label>Género:</label>
              <select v-model="formData.genero">
                <option value="">Seleccionar género</option>
                <option value="Masculino">Masculino</option>
                <option value="Femenino">Femenino</option>
              </select>
            </div>
            <div class="form-group">
              <label>Estado de Salud:</label>
              <input v-model="formData.estado_salud" type="text">
            </div>
          </div>
          <div class="form-row">
            <div class="form-group">
              <label>Vacunado:</label>
              <input v-model="formData.vacunado" type="checkbox">
            </div>
            <div class="form-group">
              <label>Esterilizado:</label>
              <input v-model="formData.esterilizado" type="checkbox">
            </div>
            <div class="form-group">
              <label>Adoptado:</label>
              <input v-model="formData.adoptado" type="checkbox">
            </div>
          </div>
          <div class="form-group">
            <label>Foto URL:</label>
            <input v-model="formData.foto_url" type="url" placeholder="https://...">
          </div>
          <div class="form-actions">
            <button type="submit" class="btn btn-primary">
              {{ showEditForm ? 'Actualizar' : 'Agregar' }}
            </button>
            <button type="button" @click="closeForm" class="btn btn-secondary">
              Cancelar
            </button>
          </div>
        </form>
      </div>
    </div>

    <!-- Tabla de mascotas -->
    <div v-if="mascotasStore.loading" class="loading">
      <i class="fas fa-spinner fa-spin"></i> Cargando mascotas...
    </div>

    <div v-else-if="mascotasStore.error" class="error">
      <i class="fas fa-exclamation-triangle"></i> {{ mascotasStore.error }}
      <button @click="mascotasStore.clearError()" class="btn btn-small">Cerrar</button>
    </div>

    <div v-else-if="mascotas.length === 0" class="no-data">
      <i class="fas fa-info-circle"></i> No hay mascotas registradas
    </div>

    <div v-else class="table-container">
    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>Nombre</th>
          <th>Especie</th>
          <th>Raza</th>
          <th>Edad</th>
          <th>Género</th>
          <th>Estado Salud</th>
          <th>Vacunado</th>
          <th>Esterilizado</th>
          <th>Adoptado</th>
          <th>Foto</th>
            <th>Acciones</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="mascota in mascotas" :key="mascota.id">
          <td>{{ mascota.id }}</td>
          <td>{{ mascota.nombre }}</td>
            <td>
              <span :class="mascota.especie === 'canino' ? 'badge primary' : 'badge secondary'">
                {{ mascota.especie }}
              </span>
            </td>
            <td>{{ mascota.raza || '-' }}</td>
            <td>{{ mascota.edad || '-' }}</td>
            <td>{{ mascota.genero || '-' }}</td>
            <td>{{ mascota.estado_salud || '-' }}</td>
            <td>
              <span :class="mascota.vacunado ? 'badge success' : 'badge warning'">
                {{ mascota.vacunado ? 'Sí' : 'No' }}
              </span>
            </td>
            <td>
              <span :class="mascota.esterilizado ? 'badge success' : 'badge warning'">
                {{ mascota.esterilizado ? 'Sí' : 'No' }}
              </span>
            </td>
            <td>
              <span :class="mascota.adoptado ? 'badge info' : 'badge success'">
                {{ mascota.adoptado ? 'Sí' : 'No' }}
              </span>
            </td>
            <td>
              <img v-if="mascota.foto_url" :src="mascota.foto_url" alt="Foto" class="mascota-foto">
              <span v-else>-</span>
            </td>
            <td class="actions-cell">
              <button @click="editarMascota(mascota)" class="btn btn-small btn-primary">
                <i class="fas fa-edit"></i>
              </button>
              <button @click="eliminarMascota(mascota)" class="btn btn-small btn-danger">
                <i class="fas fa-trash"></i>
              </button>
            </td>
        </tr>
      </tbody>
    </table>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue';
import { useMascotasStore } from '../stores/mascotas';
import type { Mascota } from '../stores/mascotas';

const mascotasStore = useMascotasStore();

// Estado del componente
const showAddForm = ref(false);
const showEditForm = ref(false);
const showSearchForm = ref(false);
const mascotaEditando = ref<Mascota | null>(null);

// Filtros de búsqueda
const searchFilters = ref({
  nombre: '',
  especie: '',
  raza: '',
  adoptado: undefined as boolean | undefined
});

// Formulario
const formData = ref({
  nombre: '',
  especie: '',
  raza: '',
  edad: undefined as number | undefined,
  genero: '',
  estado_salud: '',
  vacunado: false,
  esterilizado: false,
  adoptado: false,
  foto_url: ''
});

// Computed properties
const mascotas = computed(() => mascotasStore.mascotas);

// Métodos
const cargarMascotas = async () => {
  await mascotasStore.fetchMascotas();
};

const buscarMascotas = async () => {
  await mascotasStore.buscarMascotas(searchFilters.value);
};

const limpiarBusqueda = async () => {
  searchFilters.value = {
    nombre: '',
    especie: '',
    raza: '',
    adoptado: undefined
  };
  await cargarMascotas();
};

const resetForm = () => {
  formData.value = {
    nombre: '',
    especie: '',
    raza: '',
    edad: undefined,
    genero: '',
    estado_salud: '',
    vacunado: false,
    esterilizado: false,
    adoptado: false,
    foto_url: ''
  };
};

const editarMascota = (mascota: Mascota) => {
  mascotaEditando.value = mascota;
  formData.value = {
    nombre: mascota.nombre,
    especie: mascota.especie,
    raza: mascota.raza || '',
    edad: mascota.edad,
    genero: mascota.genero || '',
    estado_salud: mascota.estado_salud || '',
    vacunado: mascota.vacunado,
    esterilizado: mascota.esterilizado,
    adoptado: mascota.adoptado,
    foto_url: mascota.foto_url || ''
  };
  showEditForm.value = true;
  showAddForm.value = false;
};

const addMascota = async () => {
  try {
    await mascotasStore.addMascota(formData.value);
    closeForm();
    await cargarMascotas();
  } catch (error) {
    console.error('Error al agregar mascota:', error);
  }
};

const updateMascota = async () => {
  if (!mascotaEditando.value) return;
  
  try {
    await mascotasStore.updateMascota(mascotaEditando.value.id, formData.value);
    closeForm();
    await cargarMascotas();
  } catch (error) {
    console.error('Error al actualizar mascota:', error);
  }
};

const eliminarMascota = async (mascota: Mascota) => {
  if (confirm(`¿Estás seguro de que quieres eliminar a ${mascota.nombre}?`)) {
    try {
      await mascotasStore.deleteMascota(mascota.id);
      await cargarMascotas();
    } catch (error) {
      console.error('Error al eliminar mascota:', error);
    }
  }
};

const closeForm = () => {
  showAddForm.value = false;
  showEditForm.value = false;
  mascotaEditando.value = null;
  resetForm();
};

// Lifecycle
onMounted(() => {
  cargarMascotas();
});
</script>

<style scoped>
.entity-view {
  padding: 2rem;
  max-width: 1400px;
  margin: 0 auto;
}

.actions {
  margin-bottom: 2rem;
  display: flex;
  gap: 1rem;
}

.btn {
  padding: 0.5rem 1rem;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 0.9rem;
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  transition: all 0.3s ease;
}

.btn-primary {
  background-color: #007bff;
  color: white;
}

.btn-primary:hover {
  background-color: #0056b3;
}

.btn-secondary {
  background-color: #6c757d;
  color: white;
}

.btn-secondary:hover {
  background-color: #545b62;
}

.btn-danger {
  background-color: #dc3545;
  color: white;
}

.btn-danger:hover {
  background-color: #c82333;
}

.btn-small {
  padding: 0.25rem 0.5rem;
  font-size: 0.8rem;
}

.search-form {
  background-color: #f8f9fa;
  padding: 1.5rem;
  border-radius: 8px;
  margin-bottom: 2rem;
}

.search-form h3 {
  margin-top: 0;
  margin-bottom: 1rem;
  color: #495057;
}

.form-row {
  display: flex;
  gap: 1rem;
  margin-bottom: 1rem;
  flex-wrap: wrap;
}

.form-group {
  flex: 1;
  min-width: 200px;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: 500;
  color: #495057;
}

.form-group input,
.form-group select {
  width: 100%;
  padding: 0.5rem;
  border: 1px solid #ced4da;
  border-radius: 4px;
  font-size: 0.9rem;
}

.form-actions {
  display: flex;
  gap: 1rem;
  justify-content: flex-end;
  margin-top: 1.5rem;
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal {
  background-color: white;
  padding: 2rem;
  border-radius: 8px;
  max-width: 600px;
  width: 90%;
  max-height: 90vh;
  overflow-y: auto;
}

.modal h3 {
  margin-top: 0;
  margin-bottom: 1.5rem;
  color: #495057;
}

.loading,
.error,
.no-data {
  text-align: center;
  padding: 2rem;
  color: #6c757d;
}

.error {
  color: #dc3545;
  background-color: #f8d7da;
  border: 1px solid #f5c6cb;
  border-radius: 4px;
  padding: 1rem;
  margin-bottom: 1rem;
}

.table-container {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
  background-color: white;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

th, td {
  border: 1px solid #dee2e6;
  padding: 0.75rem;
  text-align: left;
}

th {
  background-color: #e9ecef;
  font-weight: 600;
  color: #495057;
}

tr:nth-child(even) {
  background-color: #f8f9fa;
}

tr:hover {
  background-color: #e9ecef;
}

.actions-cell {
  display: flex;
  gap: 0.5rem;
  justify-content: center;
}

.badge {
  padding: 0.25rem 0.5rem;
  border-radius: 12px;
  font-size: 0.75rem;
  font-weight: 500;
}

.badge.primary {
  background-color: #007bff;
  color: white;
}

.badge.secondary {
  background-color: #6c757d;
  color: white;
}

.badge.success {
  background-color: #28a745;
  color: white;
}

.badge.warning {
  background-color: #ffc107;
  color: #212529;
}

.badge.info {
  background-color: #17a2b8;
  color: white;
}

.mascota-foto {
  max-width: 60px;
  max-height: 60px;
  border-radius: 8px;
  object-fit: cover;
}

@media (max-width: 768px) {
  .form-row {
    flex-direction: column;
  }
  
  .form-group {
    min-width: auto;
  }
  
  .actions {
    flex-direction: column;
  }
  
  .modal {
    width: 95%;
    padding: 1rem;
  }
}
</style>
