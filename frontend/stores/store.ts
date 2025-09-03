import { defineStore } from 'pinia'

interface Product {
  id: string
  name: string
  description: string
  price: number
  category: 'canine' | 'feline'
  subcategory: 'food' | 'toys' | 'accessories' | 'health'
  image: string
  stock: number
}

export const useStoreProducts = defineStore('storeProducts', {
  state: () => ({
    products: [
      {
        id: '1',
        name: 'Premium Dog Food',
        description: 'Alimento premium para perros adultos',
        price: 899.99,
        category: 'canine',
        subcategory: 'food',
        image: '/products/dog-food.jpg',
        stock: 50
      },
      {
        id: '2',
        name: 'Cat Tree House',
        description: 'Casa árbol para gatos con rascador',
        price: 1299.99,
        category: 'feline',
        subcategory: 'accessories',
        image: '/products/cat-tree.jpg',
        stock: 15
      },
      {
        id: '3',
        name: 'Dog Chew Toy',
        description: 'Juguete resistente para perros',
        price: 199.99,
        category: 'canine',
        subcategory: 'toys',
        image: '/products/dog-toy.jpg',
        stock: 100
      }
    ] as Product[],
    selectedCategory: 'all' as 'all' | 'canine' | 'feline',
    cart: [] as { productId: string, quantity: number }[]
  }),

  getters: {
    filteredProducts: (state) => {
      if (state.selectedCategory === 'all') {
        return state.products
      }
      return state.products.filter(p => p.category === state.selectedCategory)
    },

    cartTotal: (state) => {
      return state.cart.reduce((total, item) => {
        const product = state.products.find(p => p.id === item.productId)
        return total + (product?.price ?? 0) * item.quantity
      }, 0)
    },

    cartItems: (state) => {
      return state.cart.map(item => {
        const product = state.products.find(p => p.id === item.productId)
        return {
          ...product,
          quantity: item.quantity
        }
      })
    }
  },

  actions: {
    setCategory(category: 'all' | 'canine' | 'feline') {
      this.selectedCategory = category
    },

    addToCart(productId: string, quantity: number = 1) {
      const existingItem = this.cart.find(item => item.productId === productId)
      if (existingItem) {
        existingItem.quantity += quantity
      } else {
        this.cart.push({ productId, quantity })
      }
    },

    removeFromCart(productId: string) {
      const index = this.cart.findIndex(item => item.productId === productId)
      if (index !== -1) {
        this.cart.splice(index, 1)
      }
    },

    updateCartItemQuantity(productId: string, quantity: number) {
      const item = this.cart.find(item => item.productId === productId)
      if (item) {
        item.quantity = quantity
      }
    }
  }
})
