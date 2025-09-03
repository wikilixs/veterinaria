<template>
  <div class="container">
    <section class="store">
      <!-- Header -->
      <div class="store-header text-center mb-4">
        <h1>Tienda de Productos</h1>
        <p>Todo lo que necesitas para el cuidado de tu mascota</p>
      </div>

      <!-- Categorías y Carrito -->
      <div class="store-nav">
        <div class="categories">
          <button
            v-for="category in categories"
            :key="category.value"
            class="category-btn"
            :class="{ active: store.selectedCategory === category.value }"
            @click="store.setCategory(category.value)"
          >
            {{ category.label }}
          </button>
        </div>

        <button class="cart-btn" @click="showCart = true">
          <span class="icon">🛒</span>
          <span class="cart-count" v-if="store.cartItems.length">
            {{ store.cartItems.length }}
          </span>
        </button>
      </div>

      <!-- Grid de Productos -->
      <div class="products-grid">
        <div
          v-for="product in store.filteredProducts"
          :key="product.id"
          class="product-card"
        >
          <div class="product-image">
            <div class="stock-badge" v-if="product.stock < 10">
              ¡Últimas unidades!
            </div>
          </div>
          <div class="product-info">
            <h3>{{ product.name }}</h3>
            <p class="description">{{ product.description }}</p>
            <div class="price">$ {{ product.price.toFixed(2) }}</div>
            <button 
              class="add-to-cart-btn"
              @click="addToCart(product.id)"
              :disabled="product.stock === 0"
            >
              {{ product.stock === 0 ? 'Agotado' : 'Agregar al Carrito' }}
            </button>
          </div>
        </div>
      </div>

      <!-- Modal del Carrito -->
      <div v-if="showCart" class="cart-modal">
        <div class="cart-content">
          <div class="cart-header">
            <h2>Tu Carrito</h2>
            <button class="close-btn" @click="showCart = false">×</button>
          </div>

          <div class="cart-items" v-if="store.cartItems.length">
            <div 
              v-for="item in store.cartItems" 
              :key="item.id"
              class="cart-item"
            >
              <div class="item-info">
                <h3>{{ item.name }}</h3>
                <p>$ {{ item.price.toFixed(2) }}</p>
              </div>
              <div class="item-quantity">
                <button 
                  class="quantity-btn"
                  @click="updateQuantity(item.id, (item.quantity || 1) - 1)"
                  :disabled="item.quantity === 1"
                >
                  -
                </button>
                <span>{{ item.quantity }}</span>
                <button 
                  class="quantity-btn"
                  @click="updateQuantity(item.id, (item.quantity || 1) + 1)"
                  :disabled="item.quantity >= (item.stock || 0)"
                >
                  +
                </button>
              </div>
              <button 
                class="remove-btn"
                @click="store.removeFromCart(item.id)"
              >
                🗑
              </button>
            </div>

            <div class="cart-total">
              <span>Total:</span>
              <span>$ {{ store.cartTotal.toFixed(2) }}</span>
            </div>

            <button class="checkout-btn">
              Proceder al Pago
            </button>
          </div>

          <div v-else class="empty-cart">
            <p>Tu carrito está vacío</p>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useStoreProducts } from '../stores/store'

const store = useStoreProducts()
const showCart = ref(false)

const categories = [
  { value: 'all', label: 'Todos' },
  { value: 'canine', label: 'Caninos' },
  { value: 'feline', label: 'Felinos' }
]

const addToCart = (productId: string) => {
  store.addToCart(productId)
}

const updateQuantity = (productId: string, quantity: number) => {
  if (quantity === 0) {
    store.removeFromCart(productId)
  } else {
    store.updateCartItemQuantity(productId, quantity)
  }
}
</script>

<style scoped>
.store {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem 1rem;
}

.store-nav {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
}

.categories {
  display: flex;
  gap: 1rem;
}

.category-btn {
  padding: 0.5rem 1.5rem;
  border: 1px solid #ddd;
  border-radius: 20px;
  background: white;
  cursor: pointer;
  transition: all 0.2s;
}

.category-btn:hover {
  background: #f5f5f5;
}

.category-btn.active {
  background: var(--primary-color, #1a73e8);
  color: white;
  border-color: var(--primary-color, #1a73e8);
}

.cart-btn {
  position: relative;
  background: none;
  border: none;
  font-size: 1.5rem;
  cursor: pointer;
  padding: 0.5rem;
}

.cart-count {
  position: absolute;
  top: 0;
  right: 0;
  background: #e53935;
  color: white;
  font-size: 0.8rem;
  padding: 0.2rem 0.5rem;
  border-radius: 10px;
}

.products-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 2rem;
}

.product-card {
  background: white;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 4px 6px rgba(0,0,0,0.05);
  transition: transform 0.2s;
}

.product-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 8px 12px rgba(0,0,0,0.1);
}

.product-image {
  height: 200px;
  background: #f0f0f0;
  position: relative;
}

.stock-badge {
  position: absolute;
  top: 1rem;
  right: 1rem;
  background: #ff9800;
  color: white;
  padding: 0.25rem 0.75rem;
  border-radius: 15px;
  font-size: 0.8rem;
}

.product-info {
  padding: 1.5rem;
}

.product-info h3 {
  margin-bottom: 0.5rem;
  color: var(--primary-color, #1a73e8);
}

.description {
  color: #666;
  font-size: 0.9rem;
  margin-bottom: 1rem;
}

.price {
  font-size: 1.25rem;
  font-weight: 600;
  color: #333;
  margin-bottom: 1rem;
}

.add-to-cart-btn {
  width: 100%;
  padding: 0.75rem;
  background: var(--primary-color, #1a73e8);
  color: white;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.2s;
}

.add-to-cart-btn:hover:not(:disabled) {
  background: #1557b0;
}

.add-to-cart-btn:disabled {
  background: #ccc;
  cursor: not-allowed;
}

.cart-modal {
  position: fixed;
  top: 0;
  right: 0;
  bottom: 0;
  width: 100%;
  max-width: 400px;
  background: white;
  box-shadow: -4px 0 12px rgba(0,0,0,0.1);
  z-index: 1000;
}

.cart-content {
  height: 100%;
  display: flex;
  flex-direction: column;
}

.cart-header {
  padding: 1.5rem;
  border-bottom: 1px solid #eee;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.close-btn {
  background: none;
  border: none;
  font-size: 1.5rem;
  cursor: pointer;
  color: #666;
}

.cart-items {
  flex: 1;
  overflow-y: auto;
  padding: 1.5rem;
}

.cart-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 1rem 0;
  border-bottom: 1px solid #eee;
}

.item-info h3 {
  margin: 0;
  font-size: 1rem;
}

.item-quantity {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.quantity-btn {
  background: #f5f5f5;
  border: none;
  width: 24px;
  height: 24px;
  border-radius: 4px;
  cursor: pointer;
}

.quantity-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.remove-btn {
  background: none;
  border: none;
  cursor: pointer;
  font-size: 1.2rem;
  color: #e53935;
}

.cart-total {
  display: flex;
  justify-content: space-between;
  padding: 1rem 0;
  font-weight: 600;
  font-size: 1.1rem;
  border-top: 2px solid #eee;
  margin-top: 1rem;
}

.checkout-btn {
  background: var(--primary-color, #1a73e8);
  color: white;
  border: none;
  padding: 1rem;
  border-radius: 6px;
  cursor: pointer;
  font-weight: 600;
  margin-top: 1rem;
}

.empty-cart {
  text-align: center;
  padding: 2rem;
  color: #666;
}

@media (max-width: 768px) {
  .store-nav {
    flex-direction: column;
    gap: 1rem;
  }

  .categories {
    width: 100%;
    overflow-x: auto;
    padding-bottom: 0.5rem;
  }

  .cart-modal {
    width: 100%;
    max-width: none;
  }
}
</style>
