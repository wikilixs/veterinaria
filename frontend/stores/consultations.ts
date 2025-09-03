import { defineStore } from 'pinia'

interface Consultation {
  id: string
  petName: string
  ownerName: string
  date: string
  time: string
  reason: string
  status: 'pending' | 'confirmed' | 'completed' | 'cancelled'
}

export const useConsultationsStore = defineStore('consultations', {
  state: () => ({
    consultations: [] as Consultation[],
    showConsultationForm: false
  }),
  
  actions: {
    addConsultation(consultation: Omit<Consultation, 'id'>) {
      const newConsultation = {
        ...consultation,
        id: crypto.randomUUID()
      }
      this.consultations.push(newConsultation)
    },
    
    toggleConsultationForm() {
      this.showConsultationForm = !this.showConsultationForm
    },
    
    updateConsultationStatus(id: string, status: Consultation['status']) {
      const consultation = this.consultations.find(c => c.id === id)
      if (consultation) {
        consultation.status = status
      }
    }
  },

  getters: {
    pendingConsultations: (state) => 
      state.consultations.filter(c => c.status === 'pending'),
    
    upcomingConsultations: (state) =>
      state.consultations
        .filter(c => c.status === 'confirmed')
        .sort((a, b) => new Date(a.date).getTime() - new Date(b.date).getTime())
  }
})
