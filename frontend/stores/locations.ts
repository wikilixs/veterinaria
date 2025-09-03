import { defineStore } from 'pinia'

interface Location {
  id: string
  name: string
  address: string
  phone: string
  email: string
  specialties: string[]
  schedule: {
    [key: string]: string // e.g., "monday": "9:00 - 18:00"
  }
  coordinates: {
    lat: number
    lng: number
  }
}

export const useLocationsStore = defineStore('locations', {
  state: () => ({
    locations: [
      {
        id: '1',
        name: 'Clínica Veterinaria San Francisco',
        address: 'Av. Principal #123, Col. Centro',
        phone: '555-0123',
        email: 'info@vetsanfrancisco.com',
        specialties: ['Cirugía', 'Dermatología', 'Odontología'],
        schedule: {
          monday: '9:00 - 18:00',
          tuesday: '9:00 - 18:00',
          wednesday: '9:00 - 18:00',
          thursday: '9:00 - 18:00',
          friday: '9:00 - 18:00',
          saturday: '10:00 - 14:00',
          sunday: 'Cerrado'
        },
        coordinates: {
          lat: 19.4326,
          lng: -99.1332
        }
      },
      {
        id: '2',
        name: 'Hospital Veterinario 24/7',
        address: 'Blvd. Las Palmas #456, Col. Jardines',
        phone: '555-4567',
        email: 'emergencias@hospital24.com',
        specialties: ['Emergencias', 'Traumatología', 'Diagnóstico por imagen'],
        schedule: {
          monday: '24 horas',
          tuesday: '24 horas',
          wednesday: '24 horas',
          thursday: '24 horas',
          friday: '24 horas',
          saturday: '24 horas',
          sunday: '24 horas'
        },
        coordinates: {
          lat: 19.4361,
          lng: -99.1375
        }
      }
    ] as Location[]
  }),

  getters: {
    getLocationById: (state) => (id: string) =>
      state.locations.find(location => location.id === id),
      
    getLocationsBySpecialty: (state) => (specialty: string) =>
      state.locations.filter(location => 
        location.specialties.includes(specialty))
  }
})
