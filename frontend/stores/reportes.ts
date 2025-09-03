import { defineStore } from 'pinia';
import { api } from '../services/api';

export interface Reporte {
  tipo: string;
  fecha_generacion: string;
  [key: string]: any;
}

export interface TipoReporte {
  id: string;
  nombre: string;
  descripcion: string;
  endpoint: string;
}

export const useReportesStore = defineStore('reportes', {
  state: () => ({
    reportes: {} as Record<string, Reporte>,
    tiposReportes: [] as TipoReporte[],
    loading: false,
    error: null as string | null,
    reporteActual: null as Reporte | null
  }),

  getters: {
    getReporte: (state) => (tipo: string) => state.reportes[tipo],
    getTiposDisponibles: (state) => state.tiposReportes,
    isLoading: (state) => state.loading,
    getError: (state) => state.error
  },

  actions: {
    async fetchTiposReportes() {
      try {
        this.loading = true;
        this.error = null;
        const response = await api.get('/reportes/tipos');
        this.tiposReportes = response.data.tipos_disponibles;
      } catch (error: any) {
        this.error = error.response?.data?.detail || 'Error al cargar tipos de reportes';
        console.error('Error fetching tipos de reportes:', error);
      } finally {
        this.loading = false;
      }
    },

    async generarReporte(tipo: string) {
      try {
        this.loading = true;
        this.error = null;
        
        let endpoint = '';
        switch (tipo) {
          case 'mascotas_especie':
            endpoint = '/reportes/mascotas/especie';
            break;
          case 'mascotas_disponibles':
            endpoint = '/reportes/mascotas/disponibles';
            break;
          case 'adopciones_estado':
            endpoint = '/reportes/adopciones/estado';
            break;
          case 'consultas_estado':
            endpoint = '/reportes/consultas/estado';
            break;
          case 'productos_categoria':
            endpoint = '/reportes/productos/categoria';
            break;
          case 'usuarios_activos':
            endpoint = '/reportes/usuarios/activos';
            break;
          case 'veterinarios_actividad':
            endpoint = '/reportes/veterinarios/actividad';
            break;
          case 'general_sistema':
            endpoint = '/reportes/sistema/general';
            break;
          default:
            throw new Error(`Tipo de reporte no válido: ${tipo}`);
        }
        
        const response = await api.get(endpoint);
        const reporte = response.data;
        
        this.reportes[tipo] = reporte;
        this.reporteActual = reporte;
        
        return reporte;
      } catch (error: any) {
        this.error = error.response?.data?.detail || 'Error al generar reporte';
        console.error('Error generando reporte:', error);
        throw error;
      } finally {
        this.loading = false;
      }
    },

    async generarReporteMascotasEspecie() {
      return await this.generarReporte('mascotas_especie');
    },

    async generarReporteMascotasDisponibles() {
      return await this.generarReporte('mascotas_disponibles');
    },

    async generarReporteAdopcionesEstado() {
      return await this.generarReporte('adopciones_estado');
    },

    async generarReporteConsultasEstado() {
      return await this.generarReporte('consultas_estado');
    },

    async generarReporteProductosCategoria() {
      return await this.generarReporte('productos_categoria');
    },

    async generarReporteUsuariosActivos() {
      return await this.generarReporte('usuarios_activos');
    },

    async generarReporteVeterinariosActividad() {
      return await this.generarReporte('veterinarios_actividad');
    },

    async generarReporteGeneralSistema() {
      return await this.generarReporte('general_sistema');
    },

    clearError() {
      this.error = null;
    },

    clearReporteActual() {
      this.reporteActual = null;
    },

    // Método para exportar reporte a JSON
    exportarReporteJSON(tipo: string) {
      const reporte = this.reportes[tipo];
      if (!reporte) {
        throw new Error('No hay reporte para exportar');
      }
      
      const dataStr = JSON.stringify(reporte, null, 2);
      const dataUri = 'data:application/json;charset=utf-8,'+ encodeURIComponent(dataStr);
      
      const exportFileDefaultName = `reporte_${tipo}_${new Date().toISOString().split('T')[0]}.json`;
      
      const linkElement = document.createElement('a');
      linkElement.setAttribute('href', dataUri);
      linkElement.setAttribute('download', exportFileDefaultName);
      linkElement.click();
    },

    // Método para exportar reporte a CSV (básico)
    exportarReporteCSV(tipo: string) {
      const reporte = this.reportes[tipo];
      if (!reporte) {
        throw new Error('No hay reporte para exportar');
      }
      
      let csvContent = '';
      
      // Convertir reporte a CSV según el tipo
      switch (tipo) {
        case 'mascotas_especie':
          csvContent = this.convertirMascotasEspecieACSV(reporte);
          break;
        case 'mascotas_disponibles':
          csvContent = this.convertirMascotasDisponiblesACSV(reporte);
          break;
        case 'productos_categoria':
          csvContent = this.convertirProductosCategoriaACSV(reporte);
          break;
        default:
          csvContent = this.convertirReporteGenericoACSV(reporte);
      }
      
      const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
      const link = document.createElement('a');
      const url = URL.createObjectURL(blob);
      link.setAttribute('href', url);
      link.setAttribute('download', `reporte_${tipo}_${new Date().toISOString().split('T')[0]}.csv`);
      link.style.visibility = 'hidden';
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
    },

    // Métodos auxiliares para convertir a CSV
    convertirMascotasEspecieACSV(reporte: Reporte): string {
      let csv = 'Especie,Total\n';
      if (reporte.por_especie) {
        reporte.por_especie.forEach((item: any) => {
          csv += `${item.especie},${item.total}\n`;
        });
      }
      return csv;
    },

    convertirMascotasDisponiblesACSV(reporte: Reporte): string {
      let csv = 'ID,Nombre,Especie,Raza,Edad,Género,Estado Salud,Vacunado,Esterilizado\n';
      if (reporte.mascotas) {
        reporte.mascotas.forEach((mascota: any) => {
          csv += `${mascota.id},${mascota.nombre},${mascota.especie},${mascota.raza || ''},${mascota.edad || ''},${mascota.genero || ''},${mascota.estado_salud || ''},${mascota.vacunado},${mascota.esterilizado}\n`;
        });
      }
      return csv;
    },

    convertirProductosCategoriaACSV(reporte: Reporte): string {
      let csv = 'Categoría,Total,Precio Promedio,Stock Total\n';
      if (reporte.por_categoria) {
        reporte.por_categoria.forEach((item: any) => {
          csv += `${item.categoria},${item.total},${item.precio_promedio},${item.stock_total}\n`;
        });
      }
      return csv;
    },

    convertirReporteGenericoACSV(reporte: Reporte): string {
      return `Tipo Reporte,${reporte.tipo}\nFecha Generación,${reporte.fecha_generacion}\n`;
    }
  }
});
