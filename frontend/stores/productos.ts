import { defineStore } from 'pinia';
import { 
  getProductos, 
  getProducto, 
  getProductoByNombre,
  getProductosByCategoria,
  getProductosByStock,
  createProducto, 
  updateProducto, 
  updateProductoByNombre,
  deleteProducto, 
  deleteProductoByNombre,
  buscarProductos
} from '../services/api';

export interface Producto {
  id: number;
  nombre: string;
  categoria: string;
  descripcion?: string;
  precio: number;
  stock: number;
  imagen_url?: string;
}

export const useProductosStore = defineStore('productos', {
  state: () => ({
    productos: [] as Producto[],
    productoSeleccionado: null as Producto | null,
    loading: false,
    error: null as string | null
  }),

  actions: {
    async fetchProductos() {
      this.loading = true;
      try {
        const response = await getProductos();
        this.productos = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al cargar productos';
        console.error('Error fetching productos:', err);
      } finally {
        this.loading = false;
      }
    },

    async fetchProducto(id: number) {
      this.loading = true;
      try {
        const response = await getProducto(id);
        this.productoSeleccionado = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al cargar producto';
        console.error('Error fetching producto:', err);
      } finally {
        this.loading = false;
      }
    },

    async fetchProductoByNombre(nombre: string) {
      this.loading = true;
      try {
        const response = await getProductoByNombre(nombre);
        this.productoSeleccionado = response.data;
        this.error = null;
        return response.data;
      } catch (err: any) {
        this.error = err.message || 'Error al buscar producto por nombre';
        console.error('Error fetching producto by nombre:', err);
        return null;
      } finally {
        this.loading = false;
      }
    },

    async fetchProductosByCategoria(categoria: string) {
      this.loading = true;
      try {
        const response = await getProductosByCategoria(categoria);
        this.productos = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al cargar productos por categoría';
        console.error('Error fetching productos by categoria:', err);
      } finally {
        this.loading = false;
      }
    },

    async fetchProductosByStock(stock_minimo: number = 0) {
      this.loading = true;
      try {
        const response = await getProductosByStock(stock_minimo);
        this.productos = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al cargar productos por stock';
        console.error('Error fetching productos by stock:', err);
      } finally {
        this.loading = false;
      }
    },

    async addProducto(productoData: Omit<Producto, 'id'>) {
      this.loading = true;
      try {
        await createProducto(productoData);
        await this.fetchProductos();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al crear producto';
        console.error('Error creating producto:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async updateProducto(id: number, productoData: Partial<Producto>) {
      this.loading = true;
      try {
        await updateProducto(id, productoData);
        await this.fetchProductos();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al actualizar producto';
        console.error('Error updating producto:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async updateProductoByNombre(nombre: string, productoData: Partial<Producto>) {
      this.loading = true;
      try {
        await updateProductoByNombre(nombre, productoData);
        await this.fetchProductos();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al actualizar producto por nombre';
        console.error('Error updating producto by nombre:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async deleteProducto(id: number) {
      this.loading = true;
      try {
        await deleteProducto(id);
        await this.fetchProductos();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al eliminar producto';
        console.error('Error deleting producto:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async deleteProductoByNombre(nombre: string) {
      this.loading = true;
      try {
        await deleteProductoByNombre(nombre);
        await this.fetchProductos();
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error al eliminar producto por nombre';
        console.error('Error deleting producto by nombre:', err);
        throw err;
      } finally {
        this.loading = false;
      }
    },

    async buscarProductos(filtros: {
      nombre?: string;
      categoria?: string;
      precio_min?: number;
      precio_max?: number;
    }) {
      this.loading = true;
      try {
        const response = await buscarProductos(filtros);
        this.productos = response.data;
        this.error = null;
      } catch (err: any) {
        this.error = err.message || 'Error en búsqueda avanzada';
        console.error('Error searching productos:', err);
      } finally {
        this.loading = false;
      }
    },

    clearError() {
      this.error = null;
    },

    setProductoSeleccionado(producto: Producto | null) {
      this.productoSeleccionado = producto;
    }
  },

  getters: {
    getProductoById: (state) => (id: number) => {
      return state.productos.find(producto => producto.id === id);
    },
    
    getProductoByNombre: (state) => (nombre: string) => {
      return state.productos.find(producto => producto.nombre === nombre);
    },

    productosPorCategoria: (state) => (categoria: string) => {
      return state.productos.filter(producto => producto.categoria === categoria);
    },

    productosConStock: (state) => (stock_minimo: number = 0) => {
      return state.productos.filter(producto => producto.stock > stock_minimo);
    },

    productosPorPrecio: (state) => (precio_min: number, precio_max: number) => {
      return state.productos.filter(producto => 
        producto.precio >= precio_min && producto.precio <= precio_max
      );
    }
  }
});
