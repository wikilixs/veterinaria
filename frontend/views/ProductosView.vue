<template>
  <div class="entity-view">
    <h1>Gestión de Productos</h1>
    
    <!-- Botones de acción -->
    <div class="actions">
      <button @click="showAddForm = true" class="btn btn-primary">
        <i class="fas fa-plus"></i> Agregar Producto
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
          <label>Categoría:</label>
          <select v-model="searchFilters.categoria">
            <option value="">Todas</option>
            <option value="canino">Canino</option>
            <option value="felino">Felino</option>
          </select>
        </div>
        <div class="form-group">
          <label>Precio Mínimo:</label>
          <input v-model="searchFilters.precio_min" type="number" min="0" step="0.01" placeholder="0.00">
        </div>
        <div class="form-group">
          <label>Precio Máximo:</label>
          <input v-model="searchFilters.precio_max" type="number" min="0" step="0.01" placeholder="999.99">
        </div>
        <button @click="buscarProductos" class="btn btn-primary">Buscar</button>
        <button @click="limpiarBusqueda" class="btn btn-secondary">Limpiar</button>
      </div>
    </div>

    <!-- Formulario de agregar/editar -->
    <div v-if="showAddForm || showEditForm" class="modal-overlay">
      <div class="modal">
        <h3>{{ showEditForm ? 'Editar' : 'Agregar' }} Producto</h3>
        <form @submit.prevent="showEditForm ? updateProducto() : addProducto()">
          <div class="form-row">
            <div class="form-group">
              <label>Nombre *:</label>
              <input v-model="formData.nombre" type="text" required>
            </div>
            <div class="form-group">
              <label>Categoría *:</label>
              <select v-model="formData.categoria" required>
                <option value="">Seleccionar</option>
                <option value="canino">Canino</option>
                <option value="felino">Felino</option>
              </select>
            </div>
          </div>
          <div class="form-row">
            <div class="form-group">
              <label>Precio *:</label>
              <input v-model="formData.precio" type="number" min="0" step="0.01" required>
            </div>
            <div class="form-group">
              <label>Stock:</label>
              <input v-model="formData.stock" type="number" min="0" value="0">
            </div>
          </div>
          <div class="form-group">
            <label>Descripción:</label>
            <textarea v-model="formData.descripcion" rows="3" placeholder="Descripción del producto"></textarea>
          </div>
          <div class="form-group">
            <label>URL de Imagen:</label>
            <input v-model="formData.imagen_url" type="url" placeholder="https://...">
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

    <!-- Tabla de productos -->
    <div v-if="productosStore.loading" class="loading">
      <i class="fas fa-spinner fa-spin"></i> Cargando productos...
    </div>

    <div v-else-if="productosStore.error" class="error">
      <i class="fas fa-exclamation-triangle"></i> {{ productosStore.error }}
      <button @click="productosStore.clearError()" class="btn btn-small">Cerrar</button>
    </div>

    <div v-else-if="productos.length === 0" class="no-data">
      <i class="fas fa-info-circle"></i> No hay productos registrados
    </div>

    <div v-else class="table-container">
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Nombre</th>
            <th>Categoría</th>
            <th>Descripción</th>
            <th>Precio</th>
            <th>Stock</th>
            <th>Imagen</th>
            <th>Acciones</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="producto in productos" :key="producto.id">
            <td>{{ producto.id }}</td>
            <td>{{ producto.nombre }}</td>
            <td>
              <span :class="producto.categoria === 'canino' ? 'badge primary' : 'badge secondary'">
                {{ producto.categoria }}
              </span>
            </td>
            <td>{{ producto.descripcion || '-' }}</td>
            <td>${{ producto.precio.toFixed(2) }}</td>
            <td>
              <span :class="producto.stock > 0 ? 'badge success' : 'badge danger'">
                {{ producto.stock }}
              </span>
            </td>
            <td>
              <img v-if="producto.imagen_url" :src="producto.imagen_url" alt="Imagen" class="producto-imagen">
              <span v-else>-</span>
            </td>
            <td class="actions-cell">
              <button @click="editarProducto(producto)" class="btn btn-small btn-primary">
                <i class="fas fa-edit"></i>
              </button>
              <button @click="eliminarProducto(producto)" class="btn btn-small btn-danger">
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
import { useProductosStore } from '../stores/productos';
import type { Producto } from '../stores/productos';

const productosStore = useProductosStore();

// Estado del componente
const showAddForm = ref(false);
const showEditForm = ref(false);
const showSearchForm = ref(false);
const productoEditando = ref<Producto | null>(null);

// Filtros de búsqueda
const searchFilters = ref({
  nombre: '',
  categoria: '',
  precio_min: undefined as number | undefined,
  precio_max: undefined as number | undefined
});

// Formulario
const formData = ref({
  nombre: '',
  categoria: '',
  descripcion: '',
  precio: 0,
  stock: 0,
  imagen_url: ''
});

// Computed properties
const productos = computed(() => productosStore.productos);

// Métodos
const cargarProductos = async () => {
  await productosStore.fetchProductos();
};

const buscarProductos = async () => {
  await productosStore.buscarProductos(searchFilters.value);
};

const limpiarBusqueda = async () => {
  searchFilters.value = {
    nombre: '',
    categoria: '',
    precio_min: undefined,
    precio_max: undefined
  };
  await cargarProductos();
};

const resetForm = () => {
  formData.value = {
    nombre: '',
    categoria: '',
    descripcion: '',
    precio: 0,
    stock: 0,
    imagen_url: ''
  };
};

const editarProducto = (producto: Producto) => {
  productoEditando.value = producto;
  formData.value = {
    nombre: producto.nombre,
    categoria: producto.categoria,
    descripcion: producto.descripcion || '',
    precio: producto.precio,
    stock: producto.stock,
    imagen_url: producto.imagen_url || ''
  };
  showEditForm.value = true;
  showAddForm.value = false;
};

const addProducto = async () => {
  try {
    await productosStore.addProducto(formData.value);
    closeForm();
    await cargarProductos();
  } catch (error) {
    console.error('Error al agregar producto:', error);
  }
};

const updateProducto = async () => {
  if (!productoEditando.value) return;
  
  try {
    await productosStore.updateProducto(productoEditando.value.id, formData.value);
    closeForm();
    await cargarProductos();
  } catch (error) {
    console.error('Error al actualizar producto:', error);
  }
};

const eliminarProducto = async (producto: Producto) => {
  if (confirm(`¿Estás seguro de que quieres eliminar el producto "${producto.nombre}"?`)) {
    try {
      await productosStore.deleteProducto(producto.id);
      await cargarProductos();
    } catch (error) {
      console.error('Error al eliminar producto:', error);
    }
  }
};

const closeForm = () => {
  showAddForm.value = false;
  showEditForm.value = false;
  productoEditando.value = null;
  resetForm();
};

// Lifecycle
onMounted(() => {
  cargarProductos();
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

.badge.danger {
  background-color: #dc3545;
  color: white;
}

.producto-imagen {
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
