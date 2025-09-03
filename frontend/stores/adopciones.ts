import { defineStore } from 'pinia';
import { 
  getAdopciones, 
  getAdopcion, 
  getAdopcionesByEstado,
  getAdopcionesByUsuario,
  getAdopcionesByMascota,
  createAdopcion, 
  updateAdopcion, 
  deleteAdopcion
} from '../services/api';

export interface Adopcion {
  id: number;
  mascota_id: number;
  usuario_id: number;
  fecha_adopcion?: string;
  estado: string;
  seguimiento_post_adopcion?: string;
}

export const useAdopcionesStore = defineStore('adopciones', {
  state: () => ({
    adopciones: [] as Adopcion[],
    adopcionSeleccionada: null as Adopcion | null,
    loading: false,
    error: null as string | null
  }),

  actions: {
    async fetchAdopciones() {
      this.loading = true;
      try {
        const response = await getAdopciones();
        this.adopciones = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al cargar adopciones';
        console.error('Error fetching adopciones:', err);
      } finally {
        this.loading = false;
      }
    },

    async fetchAdopcion(id: number) {
      this.loading = true;
      try {
        const response = await getAdopcion(id);
        this.adopcionSeleccionada = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al cargar adopción';
        console.error('Error fetching adopcion:', err);
      } finally {
        this.loading = false;
      }
    },

    async fetchAdopcionesByEstado(estado: string) {
      this.loading = true;
      try {
        const response = await getAdopcionesByEstado(estado);
        this.adopciones = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al cargar adopciones por estado';
        console.error('Error fetching adopciones by estado:', err);
      } finally {
        this.loading = false;
      }
    },

    async fetchAdopcionesByUsuario(usuario_id: number) {
      this.loading = true;
      try {
        const response = await getAdopcionesByUsuario(usuario_id);
        this.adopciones = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al cargar adopciones por usuario';
        console.error('Error fetching adopciones by usuario:', err);
      } finally {
        this.loading = false;
      }
    },

    async fetchAdopcionesByMascota(mascota_id: number) {
      this.loading = true;
      try {
        const response = await getAdopcionesByMascota(mascota_id);
        this.adopciones = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al cargar adopciones por mascota';
        console.error('Error fetching adopciones by mascota:', err);
      } finally {
        this.loading = false;
      }
    },

    async addAdopcion(adopcionData: Omit<Adopcion, 'id'>) {
      this.loading = true;
      try {
        await createAdopcion(adopcionData);
        await this.fetchAdopciones();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al crear adopción';
        console.error('Error creating adopcion:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async updateAdopcion(id: number, adopcionData: Partial<Adopcion>) {
      this.loading = true;
      try {
        await updateAdopcion(id, adopcionData);
        await this.fetchAdopciones();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al actualizar adopción';
        console.error('Error updating adopcion:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async deleteAdopcion(id: number) {
      this.loading = true;
      try {
        await deleteAdopcion(id);
        await this.fetchAdopciones();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al eliminar adopción';
        console.error('Error deleting adopcion:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    clearError() {
      this.error = null;
    },

    setAdopcionSeleccionada(adopcion: Adopcion | null) {
      this.adopcionSeleccionada = adopcion;
    }
  },

  getters: {
    getAdopcionById: (state) => (id: number) => {
      return state.adopciones.find(adopcion => adopcion.id === id);
    },

    adopcionesPorEstado: (state) => (estado: string) => {
      return state.adopciones.filter(adopcion => adopcion.estado === estado);
    },

    adopcionesPorUsuario: (state) => (usuario_id: number) => {
      return state.adopciones.filter(adopcion => adopcion.usuario_id === usuario_id);
    },

    adopcionesPorMascota: (state) => (mascota_id: number) => {
      return state.adopciones.filter(adopcion => adopcion.mascota_id === mascota_id);
    },

    adopcionesPendientes: (state) => {
      return state.adopciones.filter(adopcion => adopcion.estado === 'pendiente');
    },

    adopcionesCompletadas: (state) => {
      return state.adopciones.filter(adopcion => adopcion.estado === 'completada');
    }
  }
});
