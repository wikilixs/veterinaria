<template>
  <div class="dashboard container">
    <h1 class="mb-4">Panel de Control</h1>
    <div class="dashboard-grid">
      <div class="dashboard-card" v-for="card in filteredCards" :key="card.entity">
        <h2>{{ card.label }}</h2>
        <p class="dashboard-value">{{ card.count }}</p>
        <div class="dashboard-actions-row-vertical">
          <router-link :to="card.route" class="dashboard-btn view" title="Ver">
            <span class="material-icons">visibility</span>
            <span class="btn-label">Ver</span>
          </router-link>
          <button v-if="card.canAdd" @click="openModal(card.entity, 'add')" class="dashboard-btn add" title="Agregar">
            <span class="material-icons">add_circle</span>
            <span class="btn-label">Agregar</span>
          </button>
          <button v-if="card.canUpdate" @click="openModal(card.entity, 'update')" class="dashboard-btn update" title="Actualizar">
            <span class="material-icons">edit</span>
            <span class="btn-label">Actualizar</span>
          </button>
          <button v-if="card.canDelete" @click="openModal(card.entity, 'delete')" class="dashboard-btn delete" title="Eliminar">
            <span class="material-icons">delete</span>
            <span class="btn-label">Eliminar</span>
          </button>
        </div>
      </div>
    </div>
    <!-- Modal para acciones CRUD -->
    <div v-if="modalOpen" class="dashboard-modal">
      <div class="modal-content modal-scrollable">
        <h3 class="modal-title">{{ modalTitle }}</h3>
        <!-- Agregar y actualizar: scroll y campos -->
        <form v-if="modalAction === 'add'" @submit.prevent="handleAdd">
          <div v-for="field in entityFields[modalEntity]" :key="field.name" class="form-group">
            <label :for="field.name">{{ field.label }}</label>
            <select v-if="field.type === 'select'" v-model="formData[field.name]" :id="field.name" required class="form-control">
              <option v-if="field.entityRef" v-for="item in getEntityList(field.entityRef)" :key="item.id" :value="item.id">
                {{ getEntityLabel(field.entityRef, item) }}
              </option>
              <option v-else v-for="option in field.options" :key="option" :value="option">{{ option }}</option>
            </select>
            <input v-else-if="field.type === 'checkbox'" v-model="formData[field.name]" :id="field.name" type="checkbox" class="form-control-checkbox" />
            <input v-else v-model="formData[field.name]" :id="field.name" :type="field.type" :placeholder="field.label" required class="form-control" />
          </div>
          <div class="modal-actions">
            <button type="button" @click="closeModal" class="dashboard-btn secondary">Cancelar</button>
            <button type="submit" class="dashboard-btn primary">Agregar</button>
          </div>
        </form>
        <form v-else-if="modalAction === 'update'" @submit.prevent="handleUpdate">
          <div class="form-group">
            <label for="select-update">Selecciona por nombre</label>
            <select v-model="formData.id" id="select-update" class="form-control">
              <option v-for="item in getEntityList(modalEntity)" :key="item.id" :value="item.id">
                {{ getEntityLabel(modalEntity, item) }}
              </option>
            </select>
          </div>
          <div v-for="field in entityFields[modalEntity]" :key="field.name" class="form-group">
            <label :for="field.name">{{ field.label }}</label>
            <select v-if="field.type === 'select'" v-model="formData[field.name]" :id="field.name" required class="form-control">
              <option v-if="field.entityRef" v-for="item in getEntityList(field.entityRef)" :key="item.id" :value="item.id">
                {{ getEntityLabel(field.entityRef, item) }}
              </option>
              <option v-else v-for="option in field.options" :key="option" :value="option">{{ option }}</option>
            </select>
            <input v-else-if="field.type === 'checkbox'" v-model="formData[field.name]" :id="field.name" type="checkbox" class="form-control-checkbox" />
            <input v-else v-model="formData[field.name]" :id="field.name" :type="field.type" :placeholder="field.label" required class="form-control" />
          </div>
          <div class="modal-actions">
            <button type="button" @click="closeModal" class="dashboard-btn secondary">Cancelar</button>
            <button type="submit" class="dashboard-btn primary">Actualizar</button>
          </div>
        </form>
        <form v-else-if="modalAction === 'delete'" @submit.prevent="handleDelete">
          <div class="form-group">
            <label for="select-delete">Selecciona por nombre</label>
            <select v-model="formData.id" id="select-delete" class="form-control">
              <option v-for="item in getEntityList(modalEntity)" :key="item.id" :value="item.id">
                {{ getEntityLabel(modalEntity, item) }}
              </option>
            </select>
          </div>
          <div class="modal-actions">
            <button type="button" @click="closeModal" class="dashboard-btn secondary">Cancelar</button>
            <button type="submit" class="dashboard-btn danger">Eliminar</button>
          </div>
        </form>
        <div v-if="modalMessage" class="modal-message">{{ modalMessage }}</div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed, watch } from 'vue'
import { createAdopcion, updateAdopcion, deleteAdopcion,
         getCarritos, createCarrito, updateCarrito, deleteCarrito,
         getCarritoProductos,
         createConsulta, updateConsulta, deleteConsulta,
         createMascota, updateMascota, deleteMascota,
         createProducto, updateProducto, deleteProducto,
         createUsuario, updateUsuario, deleteUsuario,
         createVeterinaria, updateVeterinaria, deleteVeterinaria,
         createVeterinario, updateVeterinario, deleteVeterinario } from '../services/api'
import { useMascotasStore } from '../stores/mascotas';
import { useUsuariosStore } from '../stores/usuarios';
import { useVeterinariasStore } from '../stores/veterinarias';
import { useVeterinariosStore } from '../stores/veterinarios';
import { useProductosStore } from '../stores/productos';
import { useAdopcionesStore } from '../stores/adopciones';
import { useConsultasStore } from '../stores/consultas';

const mascotasStore = useMascotasStore();
const usuariosStore = useUsuariosStore();
const veterinariasStore = useVeterinariasStore();
const veterinariosStore = useVeterinariosStore();
const productosStore = useProductosStore();
const adopcionesStore = useAdopcionesStore();
const consultasStore = useConsultasStore();


const adopcionesCount = ref(0)
const carritosCount = ref(0)
const carritoProductosCount = ref(0)
const consultasCount = ref(0)
const mascotasCount = ref(0)
const productosCount = ref(0)
const usuariosCount = ref(0)
const veterinariasCount = ref(0)
const veterinariosCount = ref(0)

const cards = ref([
  { entity: 'adopcion', label: 'Adopciones', count: adopcionesCount, route: '/adopciones', canAdd: true, canUpdate: true, canDelete: true },
  { entity: 'carrito', label: 'Carritos', count: carritosCount, route: '/carritos', canAdd: true, canUpdate: true, canDelete: true },
  { entity: 'carritoproducto', label: 'Carrito Producto', count: carritoProductosCount, route: '/carrito_productos', canAdd: false, canUpdate: false, canDelete: false },
  { entity: 'consulta', label: 'Consultas', count: consultasCount, route: '/consultas', canAdd: true, canUpdate: true, canDelete: true },
  { entity: 'mascota', label: 'Mascotas', count: mascotasCount, route: '/mascotas', canAdd: true, canUpdate: true, canDelete: true },
  { entity: 'producto', label: 'Productos', count: productosCount, route: '/tienda', canAdd: true, canUpdate: true, canDelete: true },
  { entity: 'usuario', label: 'Usuarios', count: usuariosCount, route: '/usuarios', canAdd: true, canUpdate: true, canDelete: true },
  { entity: 'veterinaria', label: 'Veterinarias', count: veterinariasCount, route: '/veterinarias', canAdd: true, canUpdate: true, canDelete: true },
  { entity: 'veterinario', label: 'Veterinarios', count: veterinariosCount, route: '/veterinarios', canAdd: true, canUpdate: true, canDelete: true }
])

const modalOpen = ref(false)
const modalTitle = ref('')
const modalEntity = ref('')
const modalAction = ref('')
const modalMessage = ref('')
interface FormData {
  [key: string]: any;
  id?: number;
}

const formData = ref<FormData>({})

interface EntityField {
  name: string;
  label: string;
  type: string;
  options?: string[];
  entityRef?: string;
}

const entityFields: Record<string, EntityField[]> = {
  adopcion: [
    { name: 'mascota_id', label: 'Mascota', type: 'select', entityRef: 'mascota' },
    { name: 'usuario_id', label: 'Usuario', type: 'select', entityRef: 'usuario' },
    { name: 'fecha_adopcion', label: 'Fecha Adopción', type: 'date' },
    { name: 'estado', label: 'Estado', type: 'select', options: ['pendiente', 'completada', 'cancelada'] },
    { name: 'seguimiento_post_adopcion', label: 'Seguimiento', type: 'text' }
  ],
  carrito: [
    { name: 'usuario_id', label: 'Usuario', type: 'select', entityRef: 'usuario' },
    { name: 'fecha_creacion', label: 'Fecha Creación', type: 'datetime-local' },
    { name: 'estado', label: 'Estado', type: 'select', options: ['activo', 'comprado', 'cancelado'] }
  ],
  consulta: [
    { name: 'usuario_id', label: 'Usuario', type: 'select', entityRef: 'usuario' },
    { name: 'mascota_id', label: 'Mascota', type: 'select', entityRef: 'mascota' },
    { name: 'veterinario_id', label: 'Veterinario', type: 'select', entityRef: 'veterinario' },
    { name: 'fecha', label: 'Fecha', type: 'date' },
    { name: 'hora', label: 'Hora', type: 'time' },
    { name: 'motivo', label: 'Motivo', type: 'text' },
    { name: 'estado', label: 'Estado', type: 'select', options: ['pendiente', 'confirmada', 'completada', 'cancelada'] },
    { name: 'notas', label: 'Notas', type: 'text' }
  ],
  mascota: [
    { name: 'nombre', label: 'Nombre', type: 'text' },
    { name: 'especie', label: 'Especie', type: 'select', options: ['canino', 'felino'] },
    { name: 'raza', label: 'Raza', type: 'text' },
    { name: 'edad', label: 'Edad', type: 'number' },
    { name: 'genero', label: 'Género', type: 'select', options: ['Masculino', 'Femenino'] },
    { name: 'estado_salud', label: 'Estado Salud', type: 'text' },
    { name: 'vacunado', label: 'Vacunado', type: 'checkbox' },
    { name: 'esterilizado', label: 'Esterilizado', type: 'checkbox' },
    { name: 'adoptado', label: 'Adoptado', type: 'checkbox' },
    { name: 'ubicacion_actual', label: 'Veterinaria', type: 'select', entityRef: 'veterinaria' },
    { name: 'foto_url', label: 'Foto URL', type: 'text' }
  ],
  producto: [
    { name: 'nombre', label: 'Nombre', type: 'text' },
    { name: 'categoria', label: 'Categoría', type: 'text' },
    { name: 'descripcion', label: 'Descripción', type: 'text' },
    { name: 'precio', label: 'Precio', type: 'number' },
    { name: 'stock', label: 'Stock', type: 'number' },
    { name: 'imagen_url', label: 'Imagen URL', type: 'text' }
  ],
  usuario: [
    { name: 'nombre', label: 'Nombre', type: 'text' },
    { name: 'apellido', label: 'Apellido', type: 'text' },
    { name: 'email', label: 'Email', type: 'email' },
    { name: 'telefono', label: 'Teléfono', type: 'text' },
    { name: 'direccion', label: 'Dirección', type: 'text' }
  ],
  veterinaria: [
    { name: 'nombre', label: 'Nombre', type: 'text' },
    { name: 'direccion', label: 'Dirección', type: 'text' },
    { name: 'telefono', label: 'Teléfono', type: 'text' },
    { name: 'email', label: 'Email', type: 'email' },
    { name: 'especialidades', label: 'Especialidades', type: 'text' },
    { name: 'horario', label: 'Horario', type: 'text' }
  ],
  veterinario: [
    { name: 'nombre', label: 'Nombre', type: 'text' },
    { name: 'especialidad', label: 'Especialidad', type: 'text' },
    { name: 'telefono', label: 'Teléfono', type: 'text' },
    { name: 'email', label: 'Email', type: 'email' }
  ]
}

const openModal = (entity: string, action: string) => {
  modalOpen.value = true
  modalEntity.value = entity
  modalAction.value = action
  modalTitle.value = `${action.charAt(0).toUpperCase() + action.slice(1)} ${entity.charAt(0).toUpperCase() + entity.slice(1)}`
  formData.value = {}
  modalMessage.value = ''
}
const closeModal = () => {
  modalOpen.value = false
  modalMessage.value = ''
}

const validateForm = (): string | null => {
  const fields = entityFields[modalEntity.value] || [];
  for (const field of fields) {
    if (field.type !== 'checkbox' && (formData.value[field.name] === undefined || formData.value[field.name] === '' || formData.value[field.name] === null)) {
      return `El campo "${field.label}" es obligatorio.`;
    }
  }
  return null;
};

const handleAdd = async () => {
  const validationError = validateForm();
  if (validationError) {
    modalMessage.value = validationError;
    return;
  }
  try {
    if (modalEntity.value === 'adopcion') {
      await createAdopcion(formData.value);
      await adopcionesStore.fetchAdopciones();
    }
    if (modalEntity.value === 'carrito') {
      await createCarrito(formData.value);
      const carritosData = await getCarritos();
      carritosCount.value = carritosData.data.length;
    }
    if (modalEntity.value === 'consulta') {
      await createConsulta(formData.value);
      await consultasStore.fetchConsultas();
    }
    if (modalEntity.value === 'mascota') {
      await createMascota(formData.value);
      await mascotasStore.fetchMascotas();
    }
    if (modalEntity.value === 'producto') {
      await createProducto(formData.value);
      await productosStore.fetchProductos();
    }
    if (modalEntity.value === 'usuario') {
      await createUsuario(formData.value);
      await usuariosStore.fetchUsuarios();
    }
    if (modalEntity.value === 'veterinaria') {
      await createVeterinaria(formData.value);
      await veterinariasStore.fetchVeterinarias();
    }
    if (modalEntity.value === 'veterinario') {
      await createVeterinario(formData.value);
      await veterinariosStore.fetchVeterinarios();
    }
    
    updateCounts();
    modalMessage.value = 'Registro agregado correctamente.';
    setTimeout(() => closeModal(), 1500);
  } catch (e: any) {
    modalMessage.value = 'Error al agregar: ' + (e?.response?.data?.detail || e?.message || e);
  }
}
const handleUpdate = async () => {
  try {
    const id = formData.value.id;
    if (!id) return modalMessage.value = 'Debes seleccionar un registro para actualizar.';

    // Crear una copia del formData sin el ID
    const updateData = { ...formData.value };
    delete updateData.id;

    // Convertir los valores booleanos para los checkboxes
    if (modalEntity.value === 'mascota') {
      updateData.vacunado = Boolean(updateData.vacunado);
      updateData.esterilizado = Boolean(updateData.esterilizado);
      updateData.adoptado = Boolean(updateData.adoptado);
    }

    // Enviar la actualización
    if (modalEntity.value === 'adopcion') {
      await updateAdopcion(id, updateData);
      await adopcionesStore.fetchAdopciones();
    }
    if (modalEntity.value === 'carrito') {
      await updateCarrito(id, updateData);
      const carritosData = await getCarritos();
      carritosCount.value = carritosData.data.length;
    }
    if (modalEntity.value === 'consulta') {
      await updateConsulta(id, updateData);
      await consultasStore.fetchConsultas();
    }
    if (modalEntity.value === 'mascota') {
      await updateMascota(id, updateData);
      await mascotasStore.fetchMascotas();
    }
    if (modalEntity.value === 'producto') {
      await updateProducto(id, updateData);
      await productosStore.fetchProductos();
    }
    if (modalEntity.value === 'usuario') {
      await updateUsuario(id, updateData);
      await usuariosStore.fetchUsuarios();
    }
    if (modalEntity.value === 'veterinaria') {
      await updateVeterinaria(id, updateData);
      await veterinariasStore.fetchVeterinarias();
    }
    if (modalEntity.value === 'veterinario') {
      await updateVeterinario(id, updateData);
      await veterinariosStore.fetchVeterinarios();
    }

    updateCounts();
    modalMessage.value = 'Registro actualizado correctamente.';
    setTimeout(() => closeModal(), 1500);
  } catch (e: any) {
    modalMessage.value = 'Error al actualizar: ' + (e?.message || e);
  }
}
const handleDelete = async () => {
  try {
    const id = formData.value.id;
    if (!id) return modalMessage.value = 'Debes seleccionar un registro para eliminar.';

    if (modalEntity.value === 'adopcion') {
      await deleteAdopcion(id);
      await adopcionesStore.fetchAdopciones();
    }
    if (modalEntity.value === 'carrito') {
      await deleteCarrito(id);
      const carritosData = await getCarritos();
      carritosCount.value = carritosData.data.length;
    }
    if (modalEntity.value === 'consulta') {
      await deleteConsulta(id);
      await consultasStore.fetchConsultas();
    }
    if (modalEntity.value === 'mascota') {
      await deleteMascota(id);
      await mascotasStore.fetchMascotas();
    }
    if (modalEntity.value === 'producto') {
      await deleteProducto(id);
      await productosStore.fetchProductos();
    }
    if (modalEntity.value === 'usuario') {
      await deleteUsuario(id);
      await usuariosStore.fetchUsuarios();
    }
    if (modalEntity.value === 'veterinaria') {
      await deleteVeterinaria(id);
      await veterinariasStore.fetchVeterinarias();
    }
    if (modalEntity.value === 'veterinario') {
      await deleteVeterinario(id);
      await veterinariosStore.fetchVeterinarios();
    }

    updateCounts();
    modalMessage.value = 'Registro eliminado correctamente.';
    setTimeout(() => closeModal(), 1500);
  } catch (e: any) {
    modalMessage.value = 'Error al eliminar: ' + (e?.message || e);
  }
}

// onMounted que se encarga de cargar los datos iniciales

// Función para actualizar los contadores
const updateCounts = () => {
  mascotasCount.value = mascotasStore.mascotas.length;
  usuariosCount.value = usuariosStore.usuarios.length;
  veterinariasCount.value = veterinariasStore.veterinaria.length;
  veterinariosCount.value = veterinariosStore.veterinarios.length;
  productosCount.value = productosStore.productos.length;
  adopcionesCount.value = adopcionesStore.adopciones.length;
  consultasCount.value = consultasStore.consultas.length;
};

// Cargar datos iniciales
onMounted(async () => {
  try {
    // Primero cargar todos los datos
    await Promise.all([
      mascotasStore.fetchMascotas(),
      usuariosStore.fetchUsuarios(),
      veterinariasStore.fetchVeterinarias(),
      veterinariosStore.fetchVeterinarios(),
      productosStore.fetchProductos(),
      adopcionesStore.fetchAdopciones(),
      consultasStore.fetchConsultas()
    ]);

    // Actualizar contadores
    updateCounts();

    // Cargar datos de carritos
    const [carritosData, carritoProductosData] = await Promise.all([
      getCarritos(),
      getCarritoProductos()
    ]);

    carritosCount.value = carritosData.data.length;
    carritoProductosCount.value = carritoProductosData.data.length;
  } catch (error) {
    console.error('Error al cargar datos:', error);
  }
});

// Filtrar las tarjetas para excluir Carritos y CarritoProducto
const filteredCards = computed(() =>
  cards.value.filter(card => !['carrito', 'carritoproducto'].includes(card.entity))
);

function getEntityList(entity: string): any[] {
  switch (entity) {
    case 'mascota': return mascotasStore.mascotas;
    case 'usuario': return usuariosStore.usuarios;
    case 'veterinaria': return veterinariasStore.veterinaria;
    case 'veterinario': return veterinariosStore.veterinarios;
    case 'producto': return productosStore.productos;
    case 'adopcion': return adopcionesStore.adopciones;
    case 'consulta': return consultasStore.consultas;
    default: return [];
  }
}
function getEntityLabel(entity: string, item: any): string {
  switch (entity) {
    case 'usuario':
      return item.nombre && item.apellido ? `${item.nombre} ${item.apellido}` : item.nombre || item.id;
    case 'mascota':
    case 'veterinaria':
    case 'veterinario':
    case 'producto':
      return item.nombre || item.id;
    case 'consulta':
      // Si tiene los nombres detallados, los muestra, si no, muestra el motivo o el id
      if (item.motivo && item.mascota_nombre && item.usuario_nombre && item.veterinario_nombre) {
        return `${item.motivo} - Mascota: ${item.mascota_nombre} - Usuario: ${item.usuario_nombre} - Veterinario: ${item.veterinario_nombre}`;
      }
      if (item.motivo) return item.motivo;
      return `Consulta ${item.id}`;
    default:
      return item.nombre || item.id;
  }
}

// Rellena automáticamente el formulario de actualización con los datos actuales del registro seleccionado
watch(() => formData.value.id, (newId) => {
  if (modalAction.value === 'update' && newId) {
    const selected = getEntityList(modalEntity.value).find((item: any) => item.id === newId);
    if (selected) {
      // Reiniciar el formulario
      formData.value = { id: newId };
      
      // Copiar los datos del registro seleccionado
      for (const field of entityFields[modalEntity.value]) {
        const fieldName = field.name as keyof typeof selected;
        if (field.type === 'select' && field.entityRef) {
          // Para campos que son referencias a otras entidades, mantener el ID
          formData.value[field.name] = selected[fieldName];
        } else if (field.type === 'checkbox') {
          // Para checkboxes, convertir a booleano
          formData.value[field.name] = Boolean(selected[fieldName]);
        } else {
          // Para otros campos, copiar el valor directamente
          formData.value[field.name] = selected[fieldName];
        }
      }
    }
  }
});
</script>

<style scoped>
.dashboard {
  padding: 2rem 0;
}
.dashboard-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2rem;
  align-items: stretch;
}
.dashboard-card {
  background: linear-gradient(135deg, #e3f2fd 0%, #fff 100%);
  border-radius: 16px;
  box-shadow: 0 4px 16px rgba(26,115,232,0.07);
  padding: 2rem 1rem 1.5rem 1rem;
  text-align: center;
  transition: box-shadow 0.2s, transform 0.2s;
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
  min-height: 280px;
  position: relative;
}
.dashboard-card:hover {
  box-shadow: 0 8px 24px rgba(26,115,232,0.15);
  transform: translateY(-4px) scale(1.02);
}
.dashboard-value {
  font-size: 2.5rem;
  font-weight: bold;
  color: #1a73e8;
  margin: 1rem 0 2rem 0;
}
.dashboard-actions-row-vertical {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.7rem;
  margin-top: 1.5rem;
  width: 100%;
}
.dashboard-btn {
  display: flex;
  align-items: center;
  gap: 0.3rem;
  background: #f7fbff;
  color: #1a73e8;
  border: 1px solid #e3f2fd;
  padding: 0.5rem 1rem;
  border-radius: 8px;
  cursor: pointer;
  font-weight: 500;
  transition: background 0.2s, color 0.2s, box-shadow 0.2s;
  box-shadow: 0 2px 6px rgba(26,115,232,0.08);
  text-decoration: none;
  font-size: 0.95rem;
  width: 80%;
  justify-content: center;
}
.dashboard-btn.view {
  background: #e3f2fd;
  color: #1a73e8;
}
.dashboard-btn.add {
  background: #e8f5e9;
  color: #2e7d32;
}
.dashboard-btn.update {
  background: #fffde7;
  color: #fbc02d;
}
.dashboard-btn.delete {
  background: #ffebee;
  color: #e53935;
}
.dashboard-btn.primary {
  background: #1a73e8;
  color: white;
}
.dashboard-btn.secondary {
  background: #e3f2fd;
  color: #1a73e8;
}
.dashboard-btn.danger {
  background: #e53935;
  color: white;
}
.dashboard-btn:hover {
  background: #1557b0;
  color: white;
}
.material-icons {
  font-size: 1.2rem;
  vertical-align: middle;
}
.btn-label {
  font-size: 0.95rem;
}
.dashboard-modal {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(26,115,232,0.12);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 2000;
}
.modal-content {
  background: white;
  padding: 2.5rem 2rem;
  border-radius: 18px;
  min-width: 320px;
  box-shadow: 0 8px 32px rgba(26,115,232,0.18);
  text-align: left;
  max-width: 400px;
  width: 100%;
  position: relative;
}
.modal-title {
  font-size: 1.3rem;
  font-weight: 600;
  color: #1a73e8;
  margin-bottom: 1.5rem;
  text-align: center;
}
.form-group {
  margin-bottom: 1rem;
}
.form-group label {
  display: block;
  margin-bottom: 0.4rem;
  font-weight: 500;
  color: #1557b0;
}
.form-control {
  width: 100%;
  padding: 0.7rem;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 1rem;
  background: #f7fbff;
  margin-bottom: 0.2rem;
}

.form-control-checkbox {
  width: 1.2rem;
  height: 1.2rem;
  margin-top: 0.5rem;
}
.modal-actions {
  display: flex;
  gap: 0.5rem;
  justify-content: flex-end;
  margin-top: 1.5rem;
}
.modal-message {
  margin-top: 1rem;
  color: #2e7d32;
  font-weight: 500;
  text-align: center;
}
.modal-scrollable {
  max-height: 80vh;
  overflow-y: auto;
}
</style>
