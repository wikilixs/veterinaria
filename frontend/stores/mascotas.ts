import { defineStore } from 'pinia';
import { 
  getMascotas, 
  getMascota, 
  getMascotaByNombre,
  getMascotasByEspecie,
  getMascotasDisponibles,
  createMascota, 
  updateMascota, 
  updateMascotaByNombre,
  deleteMascota, 
  deleteMascotaByNombre,
  buscarMascotas
} from '../services/api';

export interface Mascota {
  id: number;
  nombre: string;
  especie: string;
  raza?: string;
  edad?: number;
  genero?: string;
  estado_salud?: string;
  vacunado: boolean;
  esterilizado: boolean;
  adoptado: boolean;
  ubicacion_actual?: number;
  foto_url?: string;
}

export const useMascotasStore = defineStore('mascotas', {
  state: () => ({
    mascotas: [] as Mascota[],
    mascotaSeleccionada: null as Mascota | null,
    loading: false,
    error: null as string | null
  }),

  actions: {
    async fetchMascotas() {
      this.loading = true;
      try {
        const response = await getMascotas();
        this.mascotas = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al cargar mascotas';
        console.error('Error fetching mascotas:', err);
      } finally {
        this.loading = false;
      }
    },

    async fetchMascota(id: number) {
      this.loading = true;
      try {
        const response = await getMascota(id);
        this.mascotaSeleccionada = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al cargar mascota';
        console.error('Error fetching mascota:', err);
      } finally {
        this.loading = false;
      }
    },

    async fetchMascotaByNombre(nombre: string) {
      this.loading = true;
      try {
        const response = await getMascotaByNombre(nombre);
        this.mascotaSeleccionada = response.data;
        this.error = null;
        return response.data;
      } catch (err: any) {
        this.error = err.message || 'Error al buscar mascota por nombre';
        console.error('Error fetching mascota by nombre:', err);
        return null;
      } finally {
        this.loading = false;
      }
    },

    async fetchMascotasByEspecie(especie: string) {
      this.loading = true;
      try {
        const response = await getMascotasByEspecie(especie);
        this.mascotas = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al cargar mascotas por especie';
        console.error('Error fetching mascotas by especie:', err);
      } finally {
        this.loading = false;
      }
    },

    async fetchMascotasDisponibles() {
      this.loading = true;
      try {
        const response = await getMascotasDisponibles();
        this.mascotas = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al cargar mascotas disponibles';
        console.error('Error fetching mascotas disponibles:', err);
      } finally {
        this.loading = false;
      }
    },

    async addMascota(mascotaData: Omit<Mascota, 'id'>) {
      this.loading = true;
      try {
        await createMascota(mascotaData);
        await this.fetchMascotas();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al crear mascota';
        console.error('Error creating mascota:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async updateMascota(id: number, mascotaData: Partial<Mascota>) {
      this.loading = true;
      try {
        await updateMascota(id, mascotaData);
        await this.fetchMascotas();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al actualizar mascota';
        console.error('Error updating mascota:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async updateMascotaByNombre(nombre: string, mascotaData: Partial<Mascota>) {
      this.loading = true;
      try {
        await updateMascotaByNombre(nombre, mascotaData);
        await this.fetchMascotas();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al actualizar mascota por nombre';
        console.error('Error updating mascota by nombre:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async deleteMascota(id: number) {
      this.loading = true;
      try {
        await deleteMascota(id);
        await this.fetchMascotas();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al eliminar mascota';
        console.error('Error deleting mascota:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async deleteMascotaByNombre(nombre: string) {
      this.loading = true;
      try {
        await deleteMascotaByNombre(nombre);
        await this.fetchMascotas();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al eliminar mascota por nombre';
        console.error('Error deleting mascota by nombre:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async buscarMascotas(filtros: {
      nombre?: string;
      especie?: string;
      raza?: string;
      adoptado?: boolean;
    }) {
      this.loading = true;
      try {
        const response = await buscarMascotas(filtros);
        this.mascotas = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error en búsqueda avanzada';
        console.error('Error searching mascotas:', err);
      } finally {
        this.loading = false;
      }
    },

    clearError() {
      this.error = null;
    },

    setMascotaSeleccionada(mascota: Mascota | null) {
      this.mascotaSeleccionada = mascota;
    }
  },

  getters: {
    getMascotaById: (state) => (id: number) => {
      return state.mascotas.find(mascota => mascota.id === id);
    },
    
    getMascotaByNombre: (state) => (nombre: string) => {
      return state.mascotas.find(mascota => mascota.nombre === nombre);
    },

    mascotasDisponibles: (state) => {
      return state.mascotas.filter(mascota => !mascota.adoptado);
    },

    mascotasPorEspecie: (state) => (especie: string) => {
      return state.mascotas.filter(mascota => mascota.especie === especie);
    }
  }
});
