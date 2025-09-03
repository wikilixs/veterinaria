<template>
  <div class="container">
    <div class="row">
      <div class="col-12 text-center mb-4">
        <h1>Adopciones</h1>
        <p>Dale una segunda oportunidad a estas adorables mascotas que buscan un hogar lleno de amor</p>
      </div>
    </div>

    <div class="row mb-4">
      <div class="col-12 col-md-4">
        <div class="card">
          <div class="card-body text-center">
            <div class="feature-icon">❤️</div>
            <h3>Mascotas Rescatadas</h3>
            <p>Todas nuestras mascotas han sido rescatadas y rehabilitadas</p>
          </div>
        </div>
      </div>
      <div class="col-12 col-md-4">
        <div class="card">
          <div class="card-body text-center">
            <div class="feature-icon">🏥</div>
            <h3>Salud Garantizada</h3>
            <p>Vacunadas, desparasitadas y con chequeo veterinario</p>
          </div>
        </div>
      </div>
      <div class="col-12 col-md-4">
        <div class="card">
          <div class="card-body text-center">
            <div class="feature-icon">🏠</div>
            <h3>Seguimiento Post-Adopción</h3>
            <p>Te acompañamos en el proceso de adaptación</p>
          </div>
        </div>
      </div>
    </div>

    <section class="adoption-filter">
      <div class="filter-section">
        <h2>Filtros</h2>
        <div class="filter-group">
          <h3>Especie</h3>
          <div class="filter-buttons">
            <button class="filter-button active">Todos</button>
            <button class="filter-button">Caninos</button>
            <button class="filter-button">Felinos</button>
          </div>
        </div>
        <div class="filter-group">
          <h3>Edad</h3>
          <div class="filter-buttons">
            <button class="filter-button active">Todas</button>
            <button class="filter-button">Cachorro</button>
            <button class="filter-button">Adulto</button>
          </div>
        </div>
        <div class="filter-group">
          <h3>Tamaño</h3>
          <div class="filter-buttons">
            <button class="filter-button active">Todos</button>
            <button class="filter-button">Pequeño</button>
            <button class="filter-button">Mediano</button>
            <button class="filter-button">Grande</button>
          </div>
        </div>
        <div class="filter-group">
          <h3>Género</h3>
          <div class="filter-buttons">
            <button class="filter-button active">Todos</button>
            <button class="filter-button">Macho</button>
            <button class="filter-button">Hembra</button>
          </div>
        </div>
      </div>

      <div class="pets-grid">
        <div class="pet-card">
          <div class="pet-image">
            <div class="pet-badges">
              <span class="badge success">Vacunado</span>
              <span class="badge info">Esterilizado</span>
            </div>
            <button class="favorite-button">❤️</button>
          </div>
          <div class="pet-info">
            <h3>Luna</h3>
            <p class="pet-breed">Labrador Mix • 2 años • Hembra</p>
            <p class="pet-location">📍 Ciudad de México</p>
          </div>
        </div>

        <div class="pet-card">
          <div class="pet-image">
            <div class="pet-badges">
              <span class="badge success">Vacunado</span>
            </div>
            <button class="favorite-button">❤️</button>
          </div>
          <div class="pet-info">
            <h3>Milo</h3>
            <p class="pet-breed">Doméstico • 1 año • Macho</p>
            <p class="pet-location">📍 Guadalajara</p>
          </div>
        </div>

        <div class="pet-card">
          <div class="pet-image">
            <div class="pet-badges">
              <span class="badge success">Vacunado</span>
              <span class="badge info">Esterilizado</span>
            </div>
            <button class="favorite-button">❤️</button>
          </div>
          <div class="pet-info">
            <h3>Bella</h3>
            <p class="pet-breed">Pastor Alemán • 4 años • Hembra</p>
            <p class="pet-location">📍 Monterrey</p>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<style scoped>
.adoptions-page {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem 1rem;
}

.page-header {
  text-align: center;
  margin-bottom: 3rem;
}

.page-header h1 {
  font-size: 2.5rem;
  margin-bottom: 1rem;
}

.page-header p {
  color: #666;
  font-size: 1.1rem;
}

.adoption-features {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 2rem;
  margin-bottom: 3rem;
}

.feature-card {
  padding: 1.5rem;
  text-align: center;
  background: white;
  border-radius: 12px;
  box-shadow: 0 4px 6px rgba(0,0,0,0.1);
  transition: transform 0.2s, box-shadow 0.2s;
}

.feature-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 6px 12px rgba(0,0,0,0.15);
}

.feature-icon {
  font-size: 2.5rem;
  margin-bottom: 1rem;
  color: var(--primary-color);
}

.adoption-filter {
  display: grid;
  grid-template-columns: 280px 1fr;
  gap: 2rem;
  margin-top: 2rem;
}

@media (max-width: 768px) {
  .adoption-filter {
    grid-template-columns: 1fr;
  }
}

.filter-section {
  background: white;
  padding: 1.5rem;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.filter-group {
  margin-bottom: 1.5rem;
}

.filter-group h3 {
  margin-bottom: 0.5rem;
  font-size: 1rem;
}

.filter-buttons {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}

.filter-button {
  padding: 0.5rem 1rem;
  border: 1px solid #e0e0e0;
  border-radius: 20px;
  background: white;
  cursor: pointer;
  transition: all 0.2s;
}

.filter-button.active {
  background: #1a73e8;
  color: white;
  border-color: #1a73e8;
}

.pets-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 2rem;
}

.pet-card {
  background: white;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  transition: transform 0.2s;
}

.pet-card:hover {
  transform: translateY(-5px);
}

.pet-image {
  height: 200px;
  background: #f0f0f0;
  position: relative;
}

.pet-badges {
  position: absolute;
  top: 1rem;
  left: 1rem;
  display: flex;
  gap: 0.5rem;
}

.badge {
  padding: 0.25rem 0.75rem;
  border-radius: 15px;
  font-size: 0.8rem;
}

.badge.success {
  background: #e8f5e9;
  color: #2e7d32;
}

.badge.info {
  background: #e3f2fd;
  color: #1565c0;
}

.favorite-button {
  position: absolute;
  top: 1rem;
  right: 1rem;
  background: white;
  border: none;
  border-radius: 50%;
  width: 32px;
  height: 32px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.pet-info {
  padding: 1rem;
}

.pet-info h3 {
  margin-bottom: 0.5rem;
}

.pet-breed {
  color: #666;
  margin-bottom: 0.5rem;
}

.pet-location {
  color: #1a73e8;
  font-size: 0.9rem;
}

@media (max-width: 576px) {
  .pets-grid {
    grid-template-columns: 1fr;
  }
  
  .filter-section {
    position: sticky;
    top: 1rem;
    z-index: 10;
    margin-bottom: 1rem;
  }

  .page-header h1 {
    font-size: 2rem;
  }
}

/* Añadir animaciones suaves */
.pet-card, .filter-button, .favorite-button {
  transition: all 0.3s ease;
}

/* Mejorar accesibilidad */
.filter-button:focus, .favorite-button:focus {
  outline: 2px solid var(--primary-color);
  outline-offset: 2px;
}

/* Añadir hover states */
.filter-button:hover:not(.active) {
  background: #f5f5f5;
  border-color: #ccc;
}

.favorite-button:hover {
  transform: scale(1.1);
}
</style>
