<template>
  <div class="entity-view">
    <h1>Gestión de Usuarios</h1>
    
    <!-- Botones de acción -->
    <div class="actions">
      <button @click="showAddForm = true" class="btn btn-primary">
        <i class="fas fa-plus"></i> Agregar Usuario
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
          <label>Apellido:</label>
          <input v-model="searchFilters.apellido" type="text" placeholder="Buscar por apellido">
        </div>
        <div class="form-group">
          <label>Email:</label>
          <input v-model="searchFilters.email" type="email" placeholder="Buscar por email">
        </div>
        <button @click="buscarUsuarios" class="btn btn-primary">Buscar</button>
        <button @click="limpiarBusqueda" class="btn btn-secondary">Limpiar</button>
      </div>
    </div>

    <!-- Formulario de agregar/editar -->
    <div v-if="showAddForm || showEditForm" class="modal-overlay">
      <div class="modal">
        <h3>{{ showEditForm ? 'Editar' : 'Agregar' }} Usuario</h3>
        <form @submit.prevent="showEditForm ? updateUsuario() : addUsuario()">
          <div class="form-row">
            <div class="form-group">
              <label>Nombre *:</label>
              <input v-model="formData.nombre" type="text" required>
            </div>
            <div class="form-group">
              <label>Apellido *:</label>
              <input v-model="formData.apellido" type="text" required>
            </div>
          </div>
          <div class="form-row">
            <div class="form-group">
              <label>Email *:</label>
              <input v-model="formData.email" type="email" required>
            </div>
            <div class="form-group">
              <label>Teléfono:</label>
              <input v-model="formData.telefono" type="tel">
            </div>
          </div>
          <div class="form-group">
            <label>Dirección:</label>
            <input v-model="formData.direccion" type="text">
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

    <!-- Tabla de usuarios -->
    <div v-if="usuariosStore.loading" class="loading">
      <i class="fas fa-spinner fa-spin"></i> Cargando usuarios...
    </div>

    <div v-else-if="usuariosStore.error" class="error">
      <i class="fas fa-exclamation-triangle"></i> {{ usuariosStore.error }}
      <button @click="usuariosStore.clearError()" class="btn btn-small">Cerrar</button>
    </div>

    <div v-else-if="usuarios.length === 0" class="no-data">
      <i class="fas fa-info-circle"></i> No hay usuarios registrados
    </div>

    <div v-else class="table-container">
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Nombre</th>
            <th>Apellido</th>
            <th>Email</th>
            <th>Teléfono</th>
            <th>Dirección</th>
            <th>Acciones</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="usuario in usuarios" :key="usuario.id">
            <td>{{ usuario.id }}</td>
            <td>{{ usuario.nombre }}</td>
            <td>{{ usuario.apellido }}</td>
            <td>{{ usuario.email }}</td>
            <td>{{ usuario.telefono || '-' }}</td>
            <td>{{ usuario.direccion || '-' }}</td>
            <td class="actions-cell">
              <button @click="editarUsuario(usuario)" class="btn btn-small btn-primary">
                <i class="fas fa-edit"></i>
              </button>
              <button @click="eliminarUsuario(usuario)" class="btn btn-small btn-danger">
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
import { useUsuariosStore } from '../stores/usuarios';
import type { Usuario } from '../stores/usuarios';

const usuariosStore = useUsuariosStore();

// Estado del componente
const showAddForm = ref(false);
const showEditForm = ref(false);
const showSearchForm = ref(false);
const usuarioEditando = ref<Usuario | null>(null);

// Filtros de búsqueda
const searchFilters = ref({
  nombre: '',
  apellido: '',
  email: ''
});

// Formulario
const formData = ref({
  nombre: '',
  apellido: '',
  email: '',
  telefono: '',
  direccion: ''
});

// Computed properties
const usuarios = computed(() => usuariosStore.usuarios);

// Métodos
const cargarUsuarios = async () => {
  await usuariosStore.fetchUsuarios();
};

const buscarUsuarios = async () => {
  await usuariosStore.buscarUsuarios(searchFilters.value);
};

const limpiarBusqueda = async () => {
  searchFilters.value = {
    nombre: '',
    apellido: '',
    email: ''
  };
  await cargarUsuarios();
};

const resetForm = () => {
  formData.value = {
    nombre: '',
    apellido: '',
    email: '',
    telefono: '',
    direccion: ''
  };
};

const editarUsuario = (usuario: Usuario) => {
  usuarioEditando.value = usuario;
  formData.value = {
    nombre: usuario.nombre,
    apellido: usuario.apellido,
    email: usuario.email,
    telefono: usuario.telefono || '',
    direccion: usuario.direccion || ''
  };
  showEditForm.value = true;
  showAddForm.value = false;
};

const addUsuario = async () => {
  try {
    await usuariosStore.addUsuario(formData.value);
    closeForm();
    await cargarUsuarios();
  } catch (error) {
    console.error('Error al agregar usuario:', error);
  }
};

const updateUsuario = async () => {
  if (!usuarioEditando.value) return;
  
  try {
    await usuariosStore.updateUsuario(usuarioEditando.value.id, formData.value);
    closeForm();
    await cargarUsuarios();
  } catch (error) {
    console.error('Error al actualizar usuario:', error);
  }
};

const eliminarUsuario = async (usuario: Usuario) => {
  if (confirm(`¿Estás seguro de que quieres eliminar a ${usuario.nombre} ${usuario.apellido}?`)) {
    try {
      await usuariosStore.deleteUsuario(usuario.id);
      await cargarUsuarios();
    } catch (error) {
      console.error('Error al eliminar usuario:', error);
    }
  }
};

const closeForm = () => {
  showAddForm.value = false;
  showEditForm.value = false;
  usuarioEditando.value = null;
  resetForm();
};

// Lifecycle
onMounted(() => {
  cargarUsuarios();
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
