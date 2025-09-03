<template>
  <div class="entity-view">
    <div class="header-section">
      <h1 class="page-title">
        <i class="fas fa-user-md"></i>
        Gestión de Veterinarios
      </h1>
      
      <div class="actions">
        <button @click="showAddForm = true" class="btn btn-primary">
          <i class="fas fa-plus"></i>
          <span class="btn-text">Agregar Veterinario</span>
        </button>
        <button @click="showSearchForm = !showSearchForm" class="btn btn-secondary">
          <i class="fas fa-search"></i>
          <span class="btn-text">Búsqueda Avanzada</span>
        </button>
      </div>
    </div>

    <div v-if="showSearchForm" class="search-form">
      <div class="search-header">
        <h3><i class="fas fa-filter"></i> Búsqueda Avanzada</h3>
        <button @click="showSearchForm = false" class="close-btn">
          <i class="fas fa-times"></i>
        </button>
      </div>
      <div class="search-content">
        <div class="form-grid">
          <div class="form-group">
            <label>Nombre:</label>
            <input v-model="searchFilters.nombre" type="text" placeholder="Buscar por nombre">
          </div>
          <div class="form-group">
            <label>Especialidad:</label>
            <input v-model="searchFilters.especialidad" type="text" placeholder="Buscar por especialidad">
          </div>
        </div>
        <div class="search-actions">
          <button @click="buscarVeterinarios" class="btn btn-primary">
            <i class="fas fa-search"></i> Buscar
          </button>
          <button @click="limpiarBusqueda" class="btn btn-secondary">
            <i class="fas fa-undo"></i> Limpiar
          </button>
        </div>
      </div>
    </div>

    <div v-if="showAddForm || showEditForm" class="modal-overlay" @click="closeForm">
      <div class="modal" @click.stop>
        <div class="modal-header">
          <h3>
            <i class="fas fa-user-md"></i>
            {{ showEditForm ? 'Editar' : 'Agregar' }} Veterinario
          </h3>
          <button @click="closeForm" class="close-btn">
            <i class="fas fa-times"></i>
          </button>
        </div>
        <form @submit.prevent="showEditForm ? updateVeterinario() : addVeterinario()">
          <div class="form-grid">
            <div class="form-group">
              <label>Nombre *:</label>
              <input v-model="formData.nombre" type="text" required>
            </div>
            <div class="form-group">
              <label>Especialidad:</label>
              <input v-model="formData.especialidad" type="text" placeholder="Ej: Cardiología, Cirugía">
            </div>
            <div class="form-group">
              <label>Teléfono:</label>
              <input v-model="formData.telefono" type="tel">
            </div>
            <div class="form-group">
              <label>Email *:</label>
              <input v-model="formData.email" type="email" required>
            </div>
          </div>
          <div class="form-actions">
            <button type="submit" class="btn btn-primary">
              <i class="fas fa-save"></i>
              {{ showEditForm ? 'Actualizar' : 'Agregar' }}
            </button>
            <button type="button" @click="closeForm" class="btn btn-secondary">
              <i class="fas fa-times"></i> Cancelar
            </button>
          </div>
        </form>
      </div>
    </div>

    <div v-if="veterinariosStore.loading" class="loading">
      <div class="loading-content">
        <i class="fas fa-spinner fa-spin"></i>
        <p>Cargando veterinarios...</p>
      </div>
    </div>

    <div v-else-if="veterinariosStore.error" class="error">
      <div class="error-content">
        <i class="fas fa-exclamation-triangle"></i>
        <p>{{ veterinariosStore.error }}</p>
        <button @click="veterinariosStore.clearError()" class="btn btn-small">Cerrar</button>
      </div>
    </div>

    <div v-else-if="veterinarios.length === 0" class="no-data">
      <div class="no-data-content">
        <i class="fas fa-info-circle"></i>
        <p>No hay veterinarios registrados</p>
        <button @click="showAddForm = true" class="btn btn-primary">
          <i class="fas fa-plus"></i> Agregar el Primero
        </button>
      </div>
    </div>

    <div v-else class="table-container">
      <div class="table-responsive">
        <table class="data-table">
      <thead>
        <tr>
          <th>ID</th>
          <th>Nombre</th>
          <th>Especialidad</th>
          <th>Teléfono</th>
          <th>Email</th>
              <th>Acciones</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="veterinario in veterinarios" :key="veterinario.id">
              <td class="id-cell">{{ veterinario.id }}</td>
              <td class="name-cell">{{ veterinario.nombre }}</td>
              <td class="specialty-cell">
                <span v-if="veterinario.especialidad" class="specialty-badge">
                  {{ veterinario.especialidad }}
                </span>
                <span v-else class="no-data-text">-</span>
              </td>
              <td class="phone-cell">
                <span v-if="veterinario.telefono" class="phone-link">
                  <i class="fas fa-phone"></i> {{ veterinario.telefono }}
                </span>
                <span v-else class="no-data-text">-</span>
              </td>
              <td class="email-cell">
                <span v-if="veterinario.email" class="email-link">
                  <i class="fas fa-envelope"></i> {{ veterinario.email }}
                </span>
                <span v-else class="no-data-text">-</span>
              </td>
              <td class="actions-cell">
                <div class="action-buttons">
                  <button @click="editVeterinario(veterinario)" class="btn btn-small btn-edit" title="Editar">
                    <i class="fas fa-edit"></i>
                  </button>
                  <button @click="deleteVeterinario(veterinario)" class="btn btn-small btn-delete" title="Eliminar">
                    <i class="fas fa-trash"></i>
                  </button>
                </div>
              </td>
        </tr>
      </tbody>
    </table>
      </div>
    </div>

    <div v-if="veterinarios.length > 0" class="pagination">
      <div class="pagination-info">
        Mostrando {{ veterinarios.length }} veterinarios
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue';
import { useVeterinariosStore } from '../stores/veterinarios';
import type { Veterinario } from '../stores/veterinarios';

const veterinariosStore = useVeterinariosStore();

const showAddForm = ref(false);
const showEditForm = ref(false);
const showSearchForm = ref(false);
const formData = ref({
  nombre: '',
  especialidad: '',
  telefono: '',
  email: ''
});

const searchFilters = ref({
  nombre: '',
  especialidad: ''
});

const veterinarios = computed(() => veterinariosStore.veterinarios);

const addVeterinario = async () => {
  try {
    await veterinariosStore.addVeterinario(formData.value);
    closeForm();
    await veterinariosStore.fetchVeterinarios();
  } catch (error) {
    console.error('Error al agregar veterinario:', error);
  }
};

const editVeterinario = (veterinario: Veterinario) => {
  formData.value = {
    nombre: veterinario.nombre,
    especialidad: veterinario.especialidad || '',
    telefono: veterinario.telefono || '',
    email: veterinario.email
  };
  showEditForm.value = true;
  showAddForm.value = false;
};

const updateVeterinario = async () => {
  try {
    await veterinariosStore.updateVeterinarioByNombre(formData.value.nombre, formData.value);
    closeForm();
    await veterinariosStore.fetchVeterinarios();
  } catch (error) {
    console.error('Error al actualizar veterinario:', error);
  }
};

const deleteVeterinario = async (veterinario: Veterinario) => {
  if (confirm(`¿Estás seguro de que quieres eliminar al veterinario "${veterinario.nombre}"?`)) {
    try {
      await veterinariosStore.deleteVeterinarioByNombre(veterinario.nombre);
      await veterinariosStore.fetchVeterinarios();
    } catch (error) {
      console.error('Error al eliminar veterinario:', error);
    }
  }
};

const buscarVeterinarios = async () => {
  try {
    await veterinariosStore.buscarVeterinarios(searchFilters.value);
  } catch (error) {
    console.error('Error en la búsqueda:', error);
  }
};

const limpiarBusqueda = () => {
  searchFilters.value = { nombre: '', especialidad: '' };
  veterinariosStore.fetchVeterinarios();
};

const closeForm = () => {
  showAddForm.value = false;
  showEditForm.value = false;
  formData.value = { nombre: '', especialidad: '', telefono: '', email: '' };
};

onMounted(() => {
  veterinariosStore.fetchVeterinarios();
});
</script>

<style scoped>
/* Variables CSS */
:root {
  --primary-color: #007bff;
  --secondary-color: #6c757d;
  --success-color: #28a745;
  --danger-color: #dc3545;
  --warning-color: #ffc107;
  --info-color: #17a2b8;
  --light-color: #f8f9fa;
  --dark-color: #343a40;
  --border-color: #dee2e6;
  --shadow-color: rgba(0, 0, 0, 0.1);
  --border-radius: 8px;
  --transition: all 0.3s ease;
}

/* Layout principal */
.entity-view {
  padding: 1rem;
  max-width: 1400px;
  margin: 0 auto;
  min-height: 100vh;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
}

/* Header y título */
.header-section {
  background: white;
  border-radius: var(--border-radius);
  padding: 2rem;
  margin-bottom: 2rem;
  box-shadow: 0 4px 6px var(--shadow-color);
  text-align: center;
}

.page-title {
  font-size: 2.5rem;
  color: var(--dark-color);
  margin: 0 0 1.5rem 0;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 1rem;
}

.page-title i {
  color: var(--primary-color);
  font-size: 2rem;
}

/* Botones de acción */
.actions {
  display: flex;
  gap: 1rem;
  justify-content: center;
  flex-wrap: wrap;
}

.btn {
  padding: 0.75rem 1.5rem;
  border: none;
  border-radius: var(--border-radius);
  cursor: pointer;
  font-size: 1rem;
  font-weight: 500;
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  transition: var(--transition);
  min-height: 44px;
}

.btn-primary {
  background: linear-gradient(135deg, var(--primary-color), #0056b3);
  color: white;
  box-shadow: 0 4px 15px rgba(0, 123, 255, 0.3);
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(0, 123, 255, 0.4);
}

.btn-secondary {
  background: linear-gradient(135deg, var(--secondary-color), #545b62);
  color: white;
  box-shadow: 0 4px 15px rgba(108, 117, 125, 0.3);
}

.btn-secondary:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(108, 117, 125, 0.4);
}

.btn-small {
  padding: 0.5rem 1rem;
  font-size: 0.875rem;
}

.btn-edit {
  background: var(--warning-color);
  color: var(--dark-color);
}

.btn-delete {
  background: var(--danger-color);
  color: white;
}

/* Formulario de búsqueda */
.search-form {
  background: white;
  border-radius: var(--border-radius);
  padding: 1.5rem;
  margin-bottom: 2rem;
  box-shadow: 0 4px 6px var(--shadow-color);
}

.search-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
}

.search-header h3 {
  margin: 0;
  color: var(--dark-color);
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.close-btn {
  background: none;
  border: none;
  font-size: 1.5rem;
  color: var(--secondary-color);
  cursor: pointer;
  padding: 0.5rem;
  border-radius: 50%;
  transition: var(--transition);
}

.close-btn:hover {
  background: var(--light-color);
  color: var(--dark-color);
}

.search-content {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.form-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1rem;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.form-group label {
  font-weight: 600;
  color: var(--dark-color);
  font-size: 0.9rem;
}

.form-group input {
  padding: 0.75rem;
  border: 2px solid var(--border-color);
  border-radius: var(--border-radius);
  font-size: 1rem;
  transition: var(--transition);
}

.form-group input:focus {
  outline: none;
  border-color: var(--primary-color);
  box-shadow: 0 0 0 3px rgba(0, 123, 255, 0.1);
}

.search-actions {
  display: flex;
  gap: 1rem;
  justify-content: flex-end;
  flex-wrap: wrap;
}

/* Modal */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  padding: 1rem;
}

.modal {
  background: white;
  border-radius: var(--border-radius);
  padding: 2rem;
  max-width: 600px;
  width: 100%;
  max-height: 90vh;
  overflow-y: auto;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
  padding-bottom: 1rem;
  border-bottom: 2px solid var(--light-color);
}

.modal-header h3 {
  margin: 0;
  color: var(--dark-color);
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.form-actions {
  display: flex;
  gap: 1rem;
  justify-content: flex-end;
  margin-top: 2rem;
  padding-top: 1.5rem;
  border-top: 2px solid var(--light-color);
  flex-wrap: wrap;
}

/* Tabla */
.table-container {
  background: white;
  border-radius: var(--border-radius);
  overflow: hidden;
  box-shadow: 0 4px 6px var(--shadow-color);
  margin-bottom: 2rem;
}

.table-responsive {
  overflow-x: auto;
  min-height: 400px;
}

.data-table {
  width: 100%;
  border-collapse: collapse;
  background: white;
}

.data-table th {
  background: linear-gradient(135deg, var(--primary-color), #0056b3);
  color: white;
  padding: 1rem;
  text-align: left;
  font-weight: 600;
  font-size: 0.9rem;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.data-table td {
  padding: 1rem;
  border-bottom: 1px solid var(--light-color);
  vertical-align: middle;
}

.data-table tbody tr {
  transition: var(--transition);
}

.data-table tbody tr:hover {
  background: var(--light-color);
  transform: scale(1.01);
}

.id-cell {
  font-weight: 600;
  color: var(--primary-color);
  font-family: 'Courier New', monospace;
}

.name-cell {
  font-weight: 600;
  color: var(--dark-color);
}

.specialty-badge {
  background: linear-gradient(135deg, var(--info-color), #138496);
  color: white;
  padding: 0.25rem 0.75rem;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: 500;
}

.phone-link, .email-link {
  color: var(--primary-color);
  text-decoration: none;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  transition: var(--transition);
}

.phone-link:hover, .email-link:hover {
  color: #0056b3;
  text-decoration: underline;
}

.no-data-text {
  color: var(--secondary-color);
  font-style: italic;
}

.action-buttons {
  display: flex;
  gap: 0.5rem;
  justify-content: center;
}

/* Estados especiales */
.loading, .error, .no-data {
  background: white;
  border-radius: var(--border-radius);
  padding: 3rem 2rem;
  text-align: center;
  box-shadow: 0 4px 6px var(--shadow-color);
  margin-bottom: 2rem;
}

.loading-content, .error-content, .no-data-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 1rem;
}

.loading i {
  font-size: 3rem;
  color: var(--primary-color);
}

.loading p {
  font-size: 1.2rem;
  color: var(--dark-color);
  margin: 0;
}

.error i {
  font-size: 3rem;
  color: var(--danger-color);
}

.error p {
  font-size: 1.2rem;
  color: var(--danger-color);
  margin: 0;
}

.no-data i {
  font-size: 3rem;
  color: var(--secondary-color);
}

.no-data p {
  font-size: 1.2rem;
  color: var(--secondary-color);
  margin: 0;
}

/* Paginación */
.pagination {
  background: white;
  border-radius: var(--border-radius);
  padding: 1.5rem;
  text-align: center;
  box-shadow: 0 4px 6px var(--shadow-color);
}

.pagination-info {
  color: var(--secondary-color);
  font-size: 0.9rem;
}

/* Responsividad - Mobile First */
@media (max-width: 575.98px) {
  .entity-view {
    padding: 0.5rem;
  }
  
  .header-section {
    padding: 1rem;
  }
  
  .page-title {
    font-size: 1.8rem;
    flex-direction: column;
    gap: 0.5rem;
  }
  
  .page-title i {
    font-size: 1.5rem;
  }
  
  .actions {
    flex-direction: column;
    width: 100%;
  }
  
  .btn {
    width: 100%;
    justify-content: center;
  }
  
  .search-form {
    padding: 1rem;
  }
  
  .form-grid {
    grid-template-columns: 1fr;
  }
  
  .search-actions {
    justify-content: center;
  }
  
  .modal {
    padding: 1rem;
    margin: 0.5rem;
  }
  
  .form-actions {
    flex-direction: column;
  }
  
  .data-table th,
  .data-table td {
    padding: 0.75rem 0.5rem;
    font-size: 0.8rem;
  }
  
  .action-buttons {
    flex-direction: column;
    gap: 0.25rem;
  }
  
  .btn-small {
    padding: 0.5rem;
    min-height: 40px;
  }
}

@media (min-width: 576px) and (max-width: 767.98px) {
  .page-title {
    font-size: 2rem;
  }
  
  .actions {
    gap: 0.5rem;
  }
  
  .btn {
    padding: 0.5rem 1rem;
  }
  
  .form-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (min-width: 768px) and (max-width: 991.98px) {
  .entity-view {
    padding: 1.5rem;
  }
  
  .page-title {
    font-size: 2.2rem;
  }
  
  .form-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (min-width: 992px) and (max-width: 1199.98px) {
  .entity-view {
    padding: 2rem;
  }
  
  .page-title {
    font-size: 2.3rem;
  }
}

@media (min-width: 1200px) {
  .entity-view {
    padding: 2.5rem;
  }
  
  .page-title {
    font-size: 2.5rem;
  }
  
  .form-grid {
    grid-template-columns: repeat(4, 1fr);
  }
}

/* Animaciones */
@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.entity-view {
  animation: fadeIn 0.5s ease-out;
}

.search-form,
.table-container,
.modal {
  animation: fadeIn 0.3s ease-out;
}

/* Accesibilidad */
@media (prefers-reduced-motion: reduce) {
  * {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}

/* Dark mode */
@media (prefers-color-scheme: dark) {
  .entity-view {
    background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
  }
  
  .header-section,
  .search-form,
  .table-container,
  .modal,
  .pagination {
    background: #2c3e50;
    color: white;
  }
  
  .page-title,
  .search-header h3,
  .modal-header h3 {
    color: white;
  }
  
  .data-table th {
    background: linear-gradient(135deg, #34495e, #2c3e50);
  }
  
  .data-table tbody tr:hover {
    background: #34495e;
  }
}
</style>
