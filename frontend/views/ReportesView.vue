<template>
  <div class="container">
    <!-- Header responsivo -->
    <div class="card fade-in">
      <div class="card-header">
        <h1 class="text-center">
          <i class="fas fa-chart-bar"></i>
          Sistema de Reportes
        </h1>
        <p class="text-center">
          Genera reportes detallados de todas las entidades del sistema veterinario
        </p>
      </div>
    </div>

    <!-- Selector de reportes responsivo -->
    <div class="card fade-in slide-in-left">
      <div class="card-header">
        <h3>
          <i class="fas fa-list"></i>
          Tipos de Reportes Disponibles
        </h3>
      </div>
      <div class="card-body">
        <div class="grid grid-2 grid-3 grid-4" style="gap: 1rem;">
          <button
            v-for="tipo in tiposReportes"
            :key="tipo.id"
            @click="generarReporte(tipo.id)"
            :disabled="loading"
            class="btn btn-primary btn-large w-100"
            :class="{ 'loading-spinner': loading }"
          >
            <i class="fas fa-chart-bar"></i>
            <span>{{ tipo.nombre }}</span>
          </button>
        </div>
      </div>
    </div>

    <!-- Reporte actual responsivo -->
    <div v-if="reporteActual" class="card fade-in slide-in-right">
      <div class="card-header d-flex justify-between align-center">
        <h3>
          <i class="fas fa-chart-pie"></i>
          {{ reporteActual.titulo }}
        </h3>
        <div class="d-flex gap-2">
          <button
            @click="exportarReporteJSON"
            class="btn btn-success btn-small"
            title="Exportar a JSON"
          >
            <i class="fas fa-download"></i>
            <span class="d-none d-md-inline">JSON</span>
          </button>
          <button
            @click="exportarReporteCSV"
            class="btn btn-info btn-small"
            title="Exportar a CSV"
          >
            <i class="fas fa-file-csv"></i>
            <span class="d-none d-md-inline">CSV</span>
          </button>
        </div>
      </div>

      <div class="card-body">
        <!-- Estadísticas en grid responsivo -->
        <div v-if="reporteActual.estadisticas" class="grid grid-2 grid-3 grid-4" style="gap: 1rem; margin-bottom: 2rem;">
          <div
            v-for="(valor, clave) in reporteActual.estadisticas"
            :key="clave"
            class="card text-center"
            style="padding: 1rem; margin: 0;"
          >
            <h4 class="vet-badge vet-badge-primary" style="margin: 0 0 0.5rem 0;">
              {{ clave }}
            </h4>
            <p class="h3 m-0">{{ valor }}</p>
          </div>
        </div>

        <!-- Gráfico responsivo -->
        <div v-if="reporteActual.grafico" class="card" style="margin-bottom: 2rem;">
          <div class="card-header">
            <h4>
              <i class="fas fa-chart-line"></i>
              Visualización Gráfica
            </h4>
          </div>
          <div class="card-body">
            <div class="table-responsive">
              <table class="table">
                <thead>
                  <tr>
                    <th v-for="columna in reporteActual.grafico.columnas" :key="columna">
                      {{ columna }}
                    </th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="fila in reporteActual.grafico.datos" :key="fila[0]">
                    <td v-for="(celda, index) in fila" :key="index">
                      {{ celda }}
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>

        <!-- Tabla de datos responsiva -->
        <div v-if="reporteActual.datos" class="card">
          <div class="card-header">
            <h4>
              <i class="fas fa-table"></i>
              Datos Detallados
            </h4>
          </div>
          <div class="card-body">
            <div class="table-responsive">
              <table class="table">
                <thead>
                  <tr>
                    <th v-for="columna in reporteActual.datos.columnas" :key="columna">
                      {{ columna }}
                    </th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="fila in reporteActual.datos.filas" :key="fila[0]">
                    <td v-for="(celda, index) in fila" :key="index">
                      {{ celda }}
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>

        <!-- Resumen del reporte -->
        <div v-if="reporteActual.resumen" class="card" style="margin-top: 2rem;">
          <div class="card-header">
            <h4>
              <i class="fas fa-info-circle"></i>
              Resumen del Reporte
            </h4>
          </div>
          <div class="card-body">
            <p>{{ reporteActual.resumen }}</p>
            <div class="d-flex justify-center gap-2">
              <span class="vet-badge vet-badge-info">
                Generado: {{ new Date().toLocaleString() }}
              </span>
              <span class="vet-badge vet-badge-success">
                Total de registros: {{ reporteActual.total || 'N/A' }}
              </span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Mensaje de carga responsivo -->
    <div v-if="loading" class="card text-center fade-in">
      <div class="card-body">
        <div class="loading-spinner" style="width: 40px; height: 40px; margin: 0 auto 1rem;"></div>
        <h4>Generando reporte...</h4>
        <p>Por favor espera mientras procesamos la información</p>
      </div>
    </div>

    <!-- Mensaje de error responsivo -->
    <div v-if="error" class="card fade-in" style="border-color: var(--danger-color);">
      <div class="card-header">
        <h4 class="text-center" style="color: var(--danger-color);">
          <i class="fas fa-exclamation-triangle"></i>
          Error al Generar Reporte
        </h4>
      </div>
      <div class="card-body text-center">
        <p>{{ error }}</p>
        <button @click="clearError" class="btn btn-primary">
          <i class="fas fa-redo"></i>
          Intentar de Nuevo
        </button>
      </div>
    </div>

    <!-- Información adicional responsiva -->
    <div class="card fade-in">
      <div class="card-header">
        <h4>
          <i class="fas fa-lightbulb"></i>
          Consejos de Uso
        </h4>
      </div>
      <div class="card-body">
        <div class="grid grid-1 grid-2" style="gap: 1rem;">
          <div class="card" style="margin: 0; padding: 1rem;">
            <h5>
              <i class="fas fa-mobile-alt"></i>
              Uso en Móviles
            </h5>
            <p>Los reportes se adaptan automáticamente a cualquier tamaño de pantalla</p>
          </div>
          <div class="card" style="margin: 0; padding: 1rem;">
            <h5>
              <i class="fas fa-download"></i>
              Exportación
            </h5>
            <p>Descarga los reportes en formato JSON o CSV para análisis externos</p>
          </div>
          <div class="card" style="margin: 0; padding: 1rem;">
            <h5>
              <i class="fas fa-sync"></i>
              Actualización
            </h5>
            <p>Los datos se actualizan en tiempo real desde la base de datos</p>
          </div>
          <div class="card" style="margin: 0; padding: 1rem;">
            <h5>
              <i class="fas fa-chart-area"></i>
              Visualización
            </h5>
            <p>Los reportes incluyen estadísticas, gráficos y tablas detalladas</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { useReportesStore } from '../stores/reportes'

const reportesStore = useReportesStore()

const {
  tiposReportes,
  loading,
  error,
  reporteActual
} = reportesStore

const {
  fetchTiposReportes,
  generarReporte,
  exportarReporteJSON,
  exportarReporteCSV,
  clearError
} = reportesStore

onMounted(async () => {
  await fetchTiposReportes()
})
</script>

<style scoped>
/* Estilos específicos del componente */
.container {
  padding: 1rem;
  max-width: 1400px;
  margin: 0 auto;
}

/* Animaciones personalizadas */
.fade-in {
  animation: fadeIn 0.6s ease-out;
}

.slide-in-left {
  animation: slideInLeft 0.6s ease-out;
}

.slide-in-right {
  animation: slideInRight 0.6s ease-out;
}

/* Mejoras para dispositivos móviles */
@media (max-width: 767.98px) {
  .container {
    padding: 0.5rem;
  }
  
  .card {
    margin-bottom: 1rem;
  }
  
  .btn {
    font-size: 0.875rem;
    padding: 0.5rem 1rem;
  }
  
  .grid {
    gap: 0.5rem;
  }
}

/* Mejoras para tablets */
@media (min-width: 768px) and (max-width: 991.98px) {
  .container {
    padding: 1.5rem;
  }
}

/* Mejoras para desktop */
@media (min-width: 992px) {
  .container {
    padding: 2rem;
  }
  
  .card {
    margin-bottom: 2rem;
  }
}

/* Hover effects para desktop */
@media (hover: hover) {
  .card:hover {
    transform: translateY(-2px);
  }
  
  .btn:hover {
    transform: translateY(-1px);
  }
}

/* Accesibilidad */
@media (prefers-reduced-motion: reduce) {
  .fade-in,
  .slide-in-left,
  .slide-in-right {
    animation: none;
  }
}

/* High contrast mode */
@media (prefers-contrast: high) {
  .card {
    border: 2px solid var(--dark-color);
  }
  
  .btn {
    border: 2px solid currentColor;
  }
}

/* Print styles */
@media print {
  .btn,
  .card-header {
    display: none !important;
  }
  
  .card {
    box-shadow: none;
    border: 1px solid #ccc;
    break-inside: avoid;
  }
}
</style>
