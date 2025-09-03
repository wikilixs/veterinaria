import axios from 'axios';
import { useNotificationStore } from '../stores/notification';

const api = axios.create({
  baseURL: 'http://localhost:8000',
  headers: {
    'Content-Type': 'application/json'
  }
});

// Add request interceptor
api.interceptors.request.use(
  (config) => {
    // Aquí podrías mostrar el loading global si lo necesitas
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Add response interceptor
api.interceptors.response.use(
  (response) => {
    return response;
  },
  (error) => {
    const notificationStore = useNotificationStore();
    
    // Manejar diferentes tipos de errores
    if (error.response) {
      // Error de respuesta del servidor
      const status = error.response.status;
      const message = error.response.data.detail || 'Error en la solicitud';
      
      switch (status) {
        case 400:
          notificationStore.error('Error en la solicitud: ' + message);
          break;
        case 401:
          notificationStore.error('No autorizado: Por favor, inicie sesión');
          break;
        case 403:
          notificationStore.error('Acceso denegado');
          break;
        case 404:
          notificationStore.error('Recurso no encontrado');
          break;
        case 422:
          notificationStore.error('Datos inválidos: ' + message);
          break;
        case 500:
          notificationStore.error('Error del servidor: ' + message);
          break;
        default:
          notificationStore.error('Error: ' + message);
      }
    } else if (error.request) {
      // Error de red
      notificationStore.error('Error de conexión: No se pudo conectar con el servidor');
    } else {
      // Error en la configuración de la solicitud
      notificationStore.error('Error: ' + error.message);
    }

    return Promise.reject(error);
  }
);

export default api;
