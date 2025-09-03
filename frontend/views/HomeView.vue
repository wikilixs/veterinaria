<template>
  <main>
    <section class="hero">
      <div class="hero-content">
        <h1>Cuidamos de tus mascotas como si fueran nuestras</h1>
        <p>Agenda una consulta, adopta un amigo, y encuentra todo lo que necesitas para su bienestar.</p>
        <div class="hero-buttons">
          <button class="primary-button">Agendar Consulta</button>
          <button class="secondary-button">Ver Adopciones</button>
        </div>
      </div>
    </section>

    <section class="services">
      <h2>Nuestros Servicios</h2>
      <p class="services-description">Ofrecemos una amplia gama de servicios para mantener a tu mascota feliz y saludable</p>
      
      <div class="services-grid">
        <div class="service-card">
          <div class="service-icon">
            <span class="icon">📅</span>
          </div>
          <h3>Consultas Veterinarias</h3>
          <p>Agenda citas con nuestros veterinarios especializados</p>
          <button class="service-button">Agendar Consulta</button>
        </div>

        <div class="service-card">
          <div class="service-icon">
            <span class="icon">❤️</span>
          </div>
          <h3>Adopciones</h3>
          <p>Encuentra tu compañero perfecto entre nuestras mascotas disponibles</p>
          <button class="service-button">Ver Adopciones</button>
        </div>

        <div class="service-card">
          <div class="service-icon">
            <span class="icon">📍</span>
          </div>
          <h3>Directorio de Veterinarias</h3>
          <p>Encuentra veterinarias cercanas con especialidades específicas</p>
          <button class="service-button">Buscar Veterinarias</button>
        </div>

        <div class="service-card">
          <div class="service-icon">
            <span class="icon">🛍️</span>
          </div>
          <h3>Tienda de Productos</h3>
          <p>Todo lo que necesitas para el cuidado de tu mascota</p>
          <button class="service-button">Explorar Tienda</button>
        </div>

        <div class="service-card">
          <div class="service-icon">
            <span class="icon">⚕️</span>
          </div>
          <h3>Servicios Especializados</h3>
          <p>Cirugías, radiografías y tratamientos especializados</p>
          <button class="service-button">Ver Servicios</button>
        </div>

        <div class="service-card">
          <div class="service-icon">
            <span class="icon">🛡️</span>
          </div>
          <h3>Planes de Salud</h3>
          <p>Mantén a tu mascota saludable con nuestros planes preventivos</p>
          <button class="service-button">Ver Planes</button>
        </div>
      </div>
    </section>
  </main>
</template>

<style scoped>
.hero {
  background-color: #f8f9fa;
  padding: 4rem 2rem;
  text-align: center;
}

.hero-content {
  max-width: 800px;
  margin: 0 auto;
}

.hero h1 {
  font-size: 2.5rem;
  color: #1a1a1a;
  margin-bottom: 1.5rem;
}

.hero p {
  font-size: 1.25rem;
  color: #666;
  margin-bottom: 2rem;
}

.hero-buttons {
  display: flex;
  gap: 1rem;
  justify-content: center;
}

.services {
  padding: 4rem 2rem;
}

.services h2 {
  text-align: center;
  font-size: 2rem;
  margin-bottom: 1rem;
}

.services-description {
  text-align: center;
  color: #666;
  margin-bottom: 3rem;
  max-width: 600px;
  margin-left: auto;
  margin-right: auto;
}

.services-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 2rem;
  max-width: 1200px;
  margin: 0 auto;
}

.service-card {
  background: white;
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  text-align: center;
  transition: transform 0.2s;
}

.service-card:hover {
  transform: translateY(-5px);
}

.service-icon {
  width: 64px;
  height: 64px;
  background: #f0f4f8;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 1.5rem;
}

.icon {
  font-size: 2rem;
}

.service-card h3 {
  margin-bottom: 1rem;
  color: #1a1a1a;
}

.service-card p {
  color: #666;
  margin-bottom: 1.5rem;
}

.primary-button {
  background: #1a73e8;
  color: white;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 4px;
  font-weight: 500;
  cursor: pointer;
}

.secondary-button {
  background: white;
  color: #1a73e8;
  border: 1px solid #1a73e8;
  padding: 0.75rem 1.5rem;
  border-radius: 4px;
  font-weight: 500;
  cursor: pointer;
}

.service-button {
  background: transparent;
  color: #1a73e8;
  border: 1px solid #1a73e8;
  padding: 0.75rem 1.5rem;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.2s;
}

.service-button:hover {
  background: #1a73e8;
  color: white;
}
</style>

<style scoped>
.hero {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 4rem 2rem;
  background-color: #f8f9fa;
}

.hero-content {
  max-width: 600px;
}

.hero h1 {
  font-size: 3rem;
  color: #1a1a1a;
  margin-bottom: 1.5rem;
}

.hero p {
  font-size: 1.25rem;
  color: #666;
  margin-bottom: 2rem;
}

.hero-buttons {
  display: flex;
  gap: 1rem;
}

.hero-image {
  max-width: 50%;
  img {
    width: 100%;
    height: auto;
    border-radius: 8px;
  }
}

.services {
  padding: 4rem 2rem;
  text-align: center;
}

.services h2 {
  font-size: 2.5rem;
  color: #1a1a1a;
  margin-bottom: 1rem;
}

.services-description {
  font-size: 1.25rem;
  color: #666;
  max-width: 600px;
  margin: 0 auto 3rem;
}

.services-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2rem;
  max-width: 1200px;
  margin: 0 auto;
}

.service-card {
  background: white;
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  transition: transform 0.2s;
}

.service-card:hover {
  transform: translateY(-5px);
}

.service-icon {
  width: 64px;
  height: 64px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 1.5rem;
}

.calendar { background-color: #e8f0fe; }
.heart { background-color: #fce8e8; }
.location { background-color: #e8faf0; }
.shop { background-color: #fff0e8; }
.medical { background-color: #e8f5fe; }
.shield { background-color: #f5e8fe; }

.service-card h3 {
  font-size: 1.5rem;
  color: #1a1a1a;
  margin-bottom: 1rem;
}

.service-card p {
  color: #666;
  margin-bottom: 1.5rem;
}

.service-button {
  background: transparent;
  color: #1a73e8;
  border: 1px solid #1a73e8;
  padding: 0.75rem 1.5rem;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.2s;
}

.service-button:hover {
  background: #1a73e8;
  color: white;
}

.primary-button {
  background: #1a73e8;
  color: white;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 4px;
  font-weight: 500;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.secondary-button {
  background: white;
  color: #1a73e8;
  border: 1px solid #1a73e8;
  padding: 0.75rem 1.5rem;
  border-radius: 4px;
  font-weight: 500;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}
</style>

<style scoped>
.hero {
  background-color: #f5f7fa;
  padding: 4rem 2rem;
  text-align: center;
}
.hero-image {
  max-width: 100%;
  height: auto;
  margin-top: 2rem;
}
.services-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2rem;
  padding: 2rem;
}
.service-card {
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  text-align: center;
}
.primary-button {
  background-color: #1a73e8;
  color: white;
  padding: 0.75rem 1.5rem;
  border-radius: 4px;
  border: none;
  cursor: pointer;
}
.secondary-button {
  background-color: white;
  color: #1a73e8;
  border: 1px solid #1a73e8;
  padding: 0.75rem 1.5rem;
  border-radius: 4px;
  cursor: pointer;
}
</style>