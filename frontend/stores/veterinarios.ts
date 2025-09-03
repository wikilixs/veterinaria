import { defineStore } from 'pinia';
import { 
  getVeterinarios, 
  getVeterinario, 
  getVeterinarioByNombre,
  createVeterinario, 
  updateVeterinario, 
  updateVeterinarioByNombre,
  deleteVeterinario, 
  deleteVeterinarioByNombre,
  buscarVeterinarios
} from '../services/api';

export interface Veterinario {
  id: number;
  nombre: string;
  especialidad?: string;
  telefono?: string;
  email: string;
}

export const useVeterinariosStore = defineStore('veterinarios', {
  state: () => ({
    veterinarios: [] as Veterinario[],
    veterinarioSeleccionado: null as Veterinario | null,
    loading: false,
    error: null as string | null
  }),

  actions: {
    async fetchVeterinarios() {
      this.loading = true;
      try {
        const response = await getVeterinarios();
        this.veterinarios = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al cargar veterinarios';
        console.error('Error fetching veterinarios:', err);
      } finally {
        this.loading = false;
      }
    },

    async fetchVeterinario(id: number) {
      this.loading = true;
      try {
        const response = await getVeterinario(id);
        this.veterinarioSeleccionado = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al cargar veterinario';
        console.error('Error fetching veterinario:', err);
      } finally {
        this.loading = false;
      }
    },

    async fetchVeterinarioByNombre(nombre: string) {
      this.loading = true;
      try {
        const response = await getVeterinarioByNombre(nombre);
        this.veterinarioSeleccionado = response.data;
        this.error = null;
        return response.data;
      } catch (err: any) {
        this.error = err.message || 'Error al buscar veterinario por nombre';
        console.error('Error fetching veterinario by nombre:', err);
        return null;
      } finally {
        this.loading = false;
      }
    },

    async addVeterinario(veterinarioData: Omit<Veterinario, 'id'>) {
      this.loading = true;
      try {
        await createVeterinario(veterinarioData);
        await this.fetchVeterinarios();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al crear veterinario';
        console.error('Error creating veterinario:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async updateVeterinario(id: number, veterinarioData: Partial<Veterinario>) {
      this.loading = true;
      try {
        await updateVeterinario(id, veterinarioData);
        await this.fetchVeterinarios();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al actualizar veterinario';
        console.error('Error updating veterinario:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async updateVeterinarioByNombre(nombre: string, veterinarioData: Partial<Veterinario>) {
      this.loading = true;
      try {
        await updateVeterinarioByNombre(nombre, veterinarioData);
        await this.fetchVeterinarios();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al actualizar veterinario por nombre';
        console.error('Error updating veterinario by nombre:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async deleteVeterinario(id: number) {
      this.loading = true;
      try {
        await deleteVeterinario(id);
        await this.fetchVeterinarios();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al eliminar veterinario';
        console.error('Error deleting veterinario:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async deleteVeterinarioByNombre(nombre: string) {
      this.loading = true;
      try {
        await deleteVeterinarioByNombre(nombre);
        await this.fetchVeterinarios();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al eliminar veterinario por nombre';
        console.error('Error deleting veterinario by nombre:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async buscarVeterinarios(filtros: {
      nombre?: string;
      especialidad?: string;
    }) {
      this.loading = true;
      try {
        const response = await buscarVeterinarios(filtros);
        this.veterinarios = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error en búsqueda avanzada';
        console.error('Error searching veterinarios:', err);
      } finally {
        this.loading = false;
      }
    },

    clearError() {
      this.error = null;
    },

    setVeterinarioSeleccionado(veterinario: Veterinario | null) {
      this.veterinarioSeleccionado = veterinario;
    }
  },

  getters: {
    getVeterinarioById: (state) => (id: number) => {
      return state.veterinarios.find(veterinario => veterinario.id === id);
    },
    
    getVeterinarioByNombre: (state) => (nombre: string) => {
      return state.veterinarios.find(veterinario => veterinario.nombre === nombre);
    },

    veterinariosPorEspecialidad: (state) => (especialidad: string) => {
      return state.veterinarios.filter(veterinario => 
        veterinario.especialidad === especialidad
      );
    },

    veterinariosPorNombre: (state) => (nombre: string) => {
      return state.veterinarios.filter(veterinario => 
        veterinario.nombre.toLowerCase().includes(nombre.toLowerCase())
      );
    }
  }
});
