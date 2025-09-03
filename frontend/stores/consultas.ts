import { defineStore } from 'pinia'
import { getConsultas, createConsulta, updateConsulta, deleteConsulta } from '../services/api'

export interface Consulta {
  id: number
  usuario_id: number
  mascota_id: number
  veterinario_id: number
  fecha: string
  hora: string
  motivo: string
  estado: string
  notas: string
}

export const useConsultasStore = defineStore('consulta', {
  state: () => ({
    consultas: [] as Consulta[],
    loading: false,
    error: null as string | null
  }),
  actions: {
    async fetchConsultas() {
      this.loading = true
      try {
        const res = await getConsultas()
        this.consultas = res.data
        this.error = null
      } catch (err: any) {
        this.error = err.message
      } finally {
        this.loading = false
      }
    },
    async addConsulta(data: any) {
      this.loading = true
      try {
        await createConsulta(data)
        await this.fetchConsultas()
      } catch (err: any) {
        this.error = err.message
      } finally {
        this.loading = false
      }
    },
    async updateConsulta(id: number, data: any) {
      this.loading = true
      try {
        await updateConsulta(id, data)
        await this.fetchConsultas()
      } catch (err: any) {
        this.error = err.message
      } finally {
        this.loading = false
      }
    },
    async deleteConsulta(id: number) {
      this.loading = true
      try {
        await deleteConsulta(id)
        await this.fetchConsultas()
      } catch (err: any) {
        this.error = err.message
      } finally {
        this.loading = false
      }
    }
  }
})
