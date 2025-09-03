<template>
  <div class="entity-view">
    <h1>Gestión de Adopciones</h1>
    
    <!-- Botones de acción -->
    <div class="actions">
      <button @click="showAddForm = true" class="btn btn-primary">
        <i class="fas fa-plus"></i> Agregar Adopción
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
          <label>Estado:</label>
          <select v-model="searchFilters.estado">
            <option value="">Todos</option>
            <option value="pendiente">Pendiente</option>
            <option value="completada">Completada</option>
            <option value="cancelada">Cancelada</option>
          </select>
        </div>
        <button @click="buscarAdopciones" class="btn btn-primary">Buscar</button>
        <button @click="limpiarBusqueda" class="btn btn-secondary">Limpiar</button>
      </div>
    </div>

    <!-- Formulario de agregar/editar -->
    <div v-if="showAddForm || showEditForm" class="modal-overlay">
      <div class="modal">
        <h3>{{ showEditForm ? 'Editar' : 'Agregar' }} Adopción</h3>
        <form @submit.prevent="showEditForm ? updateAdopcion() : addAdopcion()">
          <div class="form-row">
            <div class="form-group">
              <label>Mascota ID *:</label>
              <input v-model="formData.mascota_id" type="number" required min="1">
            </div>
            <div class="form-group">
              <label>Usuario ID *:</label>
              <input v-model="formData.usuario_id" type="number" required min="1">
            </div>
          </div>
          <div class="form-row">
            <div class="form-group">
              <label>Fecha de Adopción:</label>
              <input v-model="formData.fecha_adopcion" type="date">
            </div>
            <div class="form-group">
              <label>Estado *:</label>
              <select v-model="formData.estado" required>
                <option value="">Seleccionar</option>
                <option value="pendiente">Pendiente</option>
                <option value="completada">Completada</option>
                <option value="cancelada">Cancelada</option>
              </select>
            </div>
          </div>
          <div class="form-group">
            <label>Seguimiento Post-Adopción:</label>
            <textarea v-model="formData.seguimiento_post_adopcion" rows="3" placeholder="Notas de seguimiento"></textarea>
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

    <!-- Tabla de adopciones -->
    <div v-if="adopcionesStore.loading" class="loading">
      <i class="fas fa-spinner fa-spin"></i> Cargando adopciones...
    </div>

    <div v-else-if="adopcionesStore.error" class="error">
      <i class="fas fa-exclamation-triangle"></i> {{ adopcionesStore.error }}
      <button @click="adopcionesStore.clearError()" class="btn btn-small">Cerrar</button>
    </div>

    <div v-else-if="adopciones.length === 0" class="no-data">
      <i class="fas fa-info-circle"></i> No hay adopciones registradas
    </div>

    <div v-else class="table-container">
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Mascota ID</th>
            <th>Usuario ID</th>
            <th>Fecha de Adopción</th>
            <th>Estado</th>
            <th>Seguimiento</th>
            <th>Acciones</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="adopcion in adopciones" :key="adopcion.id">
            <td>{{ adopcion.id }}</td>
            <td>{{ adopcion.mascota_id }}</td>
            <td>{{ adopcion.usuario_id }}</td>
            <td>{{ adopcion.fecha_adopcion || '-' }}</td>
            <td>
              <span :class="getEstadoClass(adopcion.estado)">
                {{ adopcion.estado }}
              </span>
            </td>
            <td>{{ adopcion.seguimiento_post_adopcion || '-' }}</td>
            <td class="actions-cell">
              <button @click="editarAdopcion(adopcion)" class="btn btn-small btn-primary">
                <i class="fas fa-edit"></i>
              </button>
              <button @click="eliminarAdopcion(adopcion)" class="btn btn-small btn-danger">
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
import { useAdopcionesStore } from '../stores/adopciones';
import type { Adopcion } from '../stores/adopciones';

const adopcionesStore = useAdopcionesStore();

// Estado del componente
const showAddForm = ref(false);
const showEditForm = ref(false);
const showSearchForm = ref(false);
const adopcionEditando = ref<Adopcion | null>(null);

// Filtros de búsqueda
const searchFilters = ref({
  estado: ''
});

// Formulario
const formData = ref({
  mascota_id: 0,
  usuario_id: 0,
  fecha_adopcion: '',
  estado: '',
  seguimiento_post_adopcion: ''
});

// Computed properties
const adopciones = computed(() => adopcionesStore.adopciones);

// Métodos
const cargarAdopciones = async () => {
  await adopcionesStore.fetchAdopciones();
};

const buscarAdopciones = async () => {
  if (searchFilters.value.estado) {
    await adopcionesStore.fetchAdopcionesByEstado(searchFilters.value.estado);
  } else {
    await cargarAdopciones();
  }
};

const limpiarBusqueda = async () => {
  searchFilters.value.estado = '';
  await cargarAdopciones();
};

const resetForm = () => {
  formData.value = {
    mascota_id: 0,
    usuario_id: 0,
    fecha_adopcion: '',
    estado: '',
    seguimiento_post_adopcion: ''
  };
};

const editarAdopcion = (adopcion: Adopcion) => {
  adopcionEditando.value = adopcion;
  formData.value = {
    mascota_id: adopcion.mascota_id,
    usuario_id: adopcion.usuario_id,
    fecha_adopcion: adopcion.fecha_adopcion || '',
    estado: adopcion.estado,
    seguimiento_post_adopcion: adopcion.seguimiento_post_adopcion || ''
  };
  showEditForm.value = true;
  showAddForm.value = false;
};

const addAdopcion = async () => {
  try {
    const adopcionData = {
      mascota_id: formData.value.mascota_id,
      usuario_id: formData.value.usuario_id,
      fecha_adopcion: formData.value.fecha_adopcion || undefined,
      estado: formData.value.estado,
      seguimiento_post_adopcion: formData.value.seguimiento_post_adopcion || undefined
    };
    await adopcionesStore.addAdopcion(adopcionData);
    closeForm();
    await cargarAdopciones();
  } catch (error) {
    console.error('Error al agregar adopción:', error);
  }
};

const updateAdopcion = async () => {
  if (!adopcionEditando.value) return;
  
  try {
    const adopcionData = {
      mascota_id: formData.value.mascota_id,
      usuario_id: formData.value.usuario_id,
      fecha_adopcion: formData.value.fecha_adopcion || undefined,
      estado: formData.value.estado,
      seguimiento_post_adopcion: formData.value.seguimiento_post_adopcion || undefined
    };
    await adopcionesStore.updateAdopcion(adopcionEditando.value.id, adopcionData);
    closeForm();
    await cargarAdopciones();
  } catch (error) {
    console.error('Error al actualizar adopción:', error);
  }
};

const eliminarAdopcion = async (adopcion: Adopcion) => {
  if (confirm(`¿Estás seguro de que quieres eliminar la adopción #${adopcion.id}?`)) {
    try {
      await adopcionesStore.deleteAdopcion(adopcion.id);
      await cargarAdopciones();
    } catch (error) {
      console.error('Error al eliminar adopción:', error);
    }
  }
};

const getEstadoClass = (estado: string) => {
  switch (estado) {
    case 'pendiente':
      return 'badge warning';
    case 'completada':
      return 'badge success';
    case 'cancelada':
      return 'badge danger';
    default:
      return 'badge secondary';
  }
};

const closeForm = () => {
  showAddForm.value = false;
  showEditForm.value = false;
  adopcionEditando.value = null;
  resetForm();
};

// Lifecycle
onMounted(() => {
  cargarAdopciones();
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
.form-group select,
.form-group textarea {
  width: 100%;
  padding: 0.5rem;
  border: 1px solid #ced4da;
  border-radius: 4px;
  font-size: 0.9rem;
}

.form-group textarea {
  resize: vertical;
  min-height: 80px;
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

.badge.warning {
  background-color: #ffc107;
  color: #212529;
}

.badge.success {
  background-color: #28a745;
  color: white;
}

.badge.danger {
  background-color: #dc3545;
  color: white;
}

.badge.secondary {
  background-color: #6c757d;
  color: white;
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
