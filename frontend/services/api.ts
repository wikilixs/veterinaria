import axios from 'axios';

const API_URL = 'http://localhost:8000';

export const api = axios.create({
  baseURL: API_URL,
  headers: { 'Content-Type': 'application/json' }
});

// Veterinaria
export const getVeterinarias = () => api.get('/veterinarias/');
export const getVeterinaria = (id: number) => api.get(`/veterinarias/${id}`);
export const getVeterinariaByNombre = (nombre: string) => api.get(`/veterinarias/nombre/${nombre}`);
export const createVeterinaria = (data: any) => api.post('/veterinarias/', data);
export const updateVeterinaria = (id: number, data: any) => api.put(`/veterinarias/${id}`, data);
export const updateVeterinariaByNombre = (nombre: string, data: any) => api.put(`/veterinarias/nombre/${nombre}`, data);
export const deleteVeterinaria = (id: number) => api.delete(`/veterinarias/${id}`);
export const deleteVeterinariaByNombre = (nombre: string) => api.delete(`/veterinarias/nombre/${nombre}`);

// Veterinario
export const getVeterinarios = () => api.get('/veterinarios/');
export const getVeterinario = (id: number) => api.get(`/veterinarios/${id}`);
export const getVeterinarioByNombre = (nombre: string) => api.get(`/veterinarios/nombre/${nombre}`);
export const createVeterinario = (data: any) => api.post('/veterinarios/', data);
export const updateVeterinario = (id: number, data: any) => api.put(`/veterinarios/${id}`, data);
export const updateVeterinarioByNombre = (nombre: string, data: any) => api.put(`/veterinarios/nombre/${nombre}`, data);
export const deleteVeterinario = (id: number) => api.delete(`/veterinarios/${id}`);
export const deleteVeterinarioByNombre = (nombre: string) => api.delete(`/veterinarios/nombre/${nombre}`);
export const buscarVeterinarios = (params: any) => api.get('/veterinarios/buscar/', { params });

// Usuario
export const getUsuarios = () => api.get('/usuarios/');
export const getUsuario = (id: number) => api.get(`/usuarios/${id}`);
export const getUsuarioByNombre = (nombre: string) => api.get(`/usuarios/nombre/${nombre}`);
export const getUsuarioByEmail = (email: string) => api.get(`/usuarios/email/${email}`);
export const createUsuario = (data: any) => api.post('/usuarios/', data);
export const updateUsuario = (id: number, data: any) => api.put(`/usuarios/${id}`, data);
export const updateUsuarioByNombre = (nombre: string, data: any) => api.put(`/usuarios/nombre/${nombre}`, data);
export const deleteUsuario = (id: number) => api.delete(`/usuarios/${id}`);
export const deleteUsuarioByNombre = (nombre: string) => api.delete(`/usuarios/nombre/${nombre}`);
export const buscarUsuarios = (params: any) => api.get('/usuarios/buscar/', { params });

// Mascota
export const getMascotas = () => api.get('/mascotas/');
export const getMascota = (id: number) => api.get(`/mascotas/${id}`);
export const getMascotaByNombre = (nombre: string) => api.get(`/mascotas/nombre/${nombre}`);
export const getMascotasByEspecie = (especie: string) => api.get(`/mascotas/especie/${especie}`);
export const getMascotasDisponibles = () => api.get('/mascotas/disponibles/');
export const createMascota = (data: any) => api.post('/mascotas/', data);
export const updateMascota = (id: number, data: any) => api.put(`/mascotas/${id}`, data);
export const updateMascotaByNombre = (nombre: string, data: any) => api.put(`/mascotas/nombre/${nombre}`, data);
export const deleteMascota = (id: number) => api.delete(`/mascotas/${id}`);
export const deleteMascotaByNombre = (nombre: string) => api.delete(`/mascotas/nombre/${nombre}`);
export const buscarMascotas = (params: any) => api.get('/mascotas/buscar/', { params });

// Adopcion
export const getAdopciones = () => api.get('/adopciones/');
export const getAdopcion = (id: number) => api.get(`/adopciones/${id}`);
export const getAdopcionesByEstado = (estado: string) => api.get(`/adopciones/estado/${estado}`);
export const getAdopcionesByUsuario = (usuario_id: number) => api.get(`/adopciones/usuario/${usuario_id}`);
export const getAdopcionesByMascota = (mascota_id: number) => api.get(`/adopciones/mascota/${mascota_id}`);
export const createAdopcion = (data: any) => api.post('/adopciones/', data);
export const updateAdopcion = (id: number, data: any) => api.put(`/adopciones/${id}`, data);
export const deleteAdopcion = (id: number) => api.delete(`/adopciones/${id}`);

// Consulta
export const getConsultas = () => api.get('/consultas/');
export const getConsulta = (id: number) => api.get(`/consultas/${id}`);
export const getConsultasByEstado = (estado: string) => api.get(`/consultas/estado/${estado}`);
export const getConsultasByUsuario = (usuario_id: number) => api.get(`/consultas/usuario/${usuario_id}`);
export const getConsultasByVeterinario = (veterinario_id: number) => api.get(`/consultas/veterinario/${veterinario_id}`);
export const getConsultasByFecha = (fecha: string) => api.get(`/consultas/fecha/${fecha}`);
export const createConsulta = (data: any) => api.post('/consultas/', data);
export const updateConsulta = (id: number, data: any) => api.put(`/consultas/${id}`, data);
export const deleteConsulta = (id: number) => api.delete(`/consultas/${id}`);

// Producto
export const getProductos = () => api.get('/productos/');
export const getProducto = (id: number) => api.get(`/productos/${id}`);
export const getProductoByNombre = (nombre: string) => api.get(`/productos/nombre/${nombre}`);
export const getProductosByCategoria = (categoria: string) => api.get(`/productos/categoria/${categoria}`);
export const getProductosByStock = (stock_minimo: number) => api.get(`/productos/stock/${stock_minimo}`);
export const createProducto = (data: any) => api.post('/productos/', data);
export const updateProducto = (id: number, data: any) => api.put(`/productos/${id}`, data);
export const updateProductoByNombre = (nombre: string, data: any) => api.put(`/productos/nombre/${nombre}`, data);
export const deleteProducto = (id: number) => api.delete(`/productos/${id}`);
export const deleteProductoByNombre = (nombre: string) => api.delete(`/productos/nombre/${nombre}`);
export const buscarProductos = (params: any) => api.get('/productos/buscar/', { params });

// Carrito
export const getCarritos = () => api.get('/carritos/');
export const getCarrito = (id: number) => api.get(`/carritos/${id}`);
export const getCarritoByUsuario = (usuario_id: number) => api.get(`/carritos/usuario/${usuario_id}`);
export const getCarritosByEstado = (estado: string) => api.get(`/carritos/estado/${estado}`);
export const createCarrito = (data: any) => api.post('/carritos/', data);
export const updateCarrito = (id: number, data: any) => api.put(`/carritos/${id}`, data);
export const deleteCarrito = (id: number) => api.delete(`/carritos/${id}`);

// CarritoProducto
export const getCarritoProductos = () => api.get('/carrito_productos/');
export const getCarritoProducto = (id: number) => api.get(`/carrito_productos/${id}`);
export const getProductosEnCarrito = (carrito_id: number) => api.get(`/carrito_productos/carrito/${carrito_id}`);
export const createCarritoProducto = (data: any) => api.post('/carrito_productos/', data);
export const updateCarritoProducto = (id: number, data: any) => api.put(`/carrito_productos/${id}`, data);
export const deleteCarritoProducto = (id: number) => api.delete(`/carrito_productos/${id}`);
