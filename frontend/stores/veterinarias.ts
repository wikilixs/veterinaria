import { defineStore } from 'pinia'
import { getVeterinarias, createVeterinaria, updateVeterinaria, deleteVeterinaria } from '../services/api'

export const useVeterinariasStore = defineStore('veterinarias', {
  state: () => ({
    veterinaria: [] as Array<{
      id: number
      nombre: string
      direccion: string
      telefono: string
      email: string
      especialidades: string
      horario: string
    }>,
    loading: false,
    error: null as string | null
  }),
  actions: {
    async fetchVeterinarias() {
      this.loading = true
      try {
        const res = await getVeterinarias()
        this.veterinaria = res.data
        this.error = null
      } catch (err: any) {
        this.error = err.message
      } finally {
        this.loading = false
      }
    },
    async addVeterinaria(data: any) {
      this.loading = true
      try {
        await createVeterinaria(data)
        await this.fetchVeterinarias()
      } catch (err: any) {
        this.error = err.message
      } finally {
        this.loading = false
      }
    },
    async updateVeterinaria(id: number, data: any) {
      this.loading = true
      try {
        await updateVeterinaria(id, data)
        await this.fetchVeterinarias()
      } catch (err: any) {
        this.error = err.message
      } finally {
        this.loading = false
      }
    },
    async deleteVeterinaria(id: number) {
      this.loading = true
      try {
        await deleteVeterinaria(id)
        await this.fetchVeterinarias()
      } catch (err: any) {
        this.error = err.message
      } finally {
        this.loading = false
      }
    }
  }
})
