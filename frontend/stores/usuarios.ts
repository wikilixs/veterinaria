import { defineStore } from 'pinia';
import { 
  getUsuarios, 
  getUsuario, 
  getUsuarioByNombre,
  getUsuarioByEmail,
  createUsuario, 
  updateUsuario, 
  updateUsuarioByNombre,
  deleteUsuario, 
  deleteUsuarioByNombre,
  buscarUsuarios
} from '../services/api';

export interface Usuario {
  id: number;
  nombre: string;
  apellido: string;
  email: string;
  telefono?: string;
  direccion?: string;
}

export const useUsuariosStore = defineStore('usuarios', {
  state: () => ({
    usuarios: [] as Usuario[],
    usuarioSeleccionado: null as Usuario | null,
    loading: false,
    error: null as string | null
  }),

  actions: {
    async fetchUsuarios() {
      this.loading = true;
      try {
        const response = await getUsuarios();
        this.usuarios = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al cargar usuarios';
        console.error('Error fetching usuarios:', err);
      } finally {
        this.loading = false;
      }
    },

    async fetchUsuario(id: number) {
      this.loading = true;
      try {
        const response = await getUsuario(id);
        this.usuarioSeleccionado = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al cargar usuario';
        console.error('Error fetching usuario:', err);
      } finally {
        this.loading = false;
      }
    },

    async fetchUsuarioByNombre(nombre: string) {
      this.loading = true;
      try {
        const response = await getUsuarioByNombre(nombre);
        this.usuarioSeleccionado = response.data;
        this.error = null;
        return response.data;
      } catch (err: any) {
        this.error = err.message || 'Error al buscar usuario por nombre';
        console.error('Error fetching usuario by nombre:', err);
        return null;
      } finally {
        this.loading = false;
      }
    },

    async fetchUsuarioByEmail(email: string) {
      this.loading = true;
      try {
        const response = await getUsuarioByEmail(email);
        this.usuarioSeleccionado = response.data;
        this.error = null;
        return response.data;
      } catch (err: any) {
        this.error = err.message || 'Error al buscar usuario por email';
        console.error('Error fetching usuario by email:', err);
        return null;
      } finally {
        this.loading = false;
      }
    },

    async addUsuario(usuarioData: Omit<Usuario, 'id'>) {
      this.loading = true;
      try {
        await createUsuario(usuarioData);
        await this.fetchUsuarios();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al crear usuario';
        console.error('Error creating usuario:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async updateUsuario(id: number, usuarioData: Partial<Usuario>) {
      this.loading = true;
      try {
        await updateUsuario(id, usuarioData);
        await this.fetchUsuarios();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al actualizar usuario';
        console.error('Error updating usuario:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async updateUsuarioByNombre(nombre: string, usuarioData: Partial<Usuario>) {
      this.loading = true;
      try {
        await updateUsuarioByNombre(nombre, usuarioData);
        await this.fetchUsuarios();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al actualizar usuario por nombre';
        console.error('Error updating usuario by nombre:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async deleteUsuario(id: number) {
      this.loading = true;
      try {
        await deleteUsuario(id);
        await this.fetchUsuarios();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al eliminar usuario';
        console.error('Error deleting usuario:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async deleteUsuarioByNombre(nombre: string) {
      this.loading = true;
      try {
        await deleteUsuarioByNombre(nombre);
        await this.fetchUsuarios();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al eliminar usuario por nombre';
        console.error('Error deleting usuario by nombre:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async buscarUsuarios(filtros: {
      nombre?: string;
      apellido?: string;
      email?: string;
    }) {
      this.loading = true;
      try {
        const response = await buscarUsuarios(filtros);
        this.usuarios = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error en búsqueda avanzada';
        console.error('Error searching usuarios:', err);
      } finally {
        this.loading = false;
      }
    },

    clearError() {
      this.error = null;
    },

    setUsuarioSeleccionado(usuario: Usuario | null) {
      this.usuarioSeleccionado = usuario;
    }
  },

  getters: {
    getUsuarioById: (state) => (id: number) => {
      return state.usuarios.find(usuario => usuario.id === id);
    },
    
    getUsuarioByNombre: (state) => (nombre: string) => {
      return state.usuarios.find(usuario => usuario.nombre === nombre);
    },

    getUsuarioByEmail: (state) => (email: string) => {
      return state.usuarios.find(usuario => usuario.email === email);
    },

    usuariosPorNombre: (state) => (nombre: string) => {
      return state.usuarios.filter(usuario => 
        usuario.nombre.toLowerCase().includes(nombre.toLowerCase())
      );
    }
  }
});
