<template>
  <div class="store-item">
    <img :src="product.image" :alt="product.name">
    <h3>{{ product.name }}</h3>
    <p>{{ product.description }}</p>
    <div class="price">${{ product.price }}</div>
    <button class="add-to-cart">Agregar al carrito</button>
  </div>
</template>

<script lang="ts">
interface Product {
  name: string;
  description: string;
  image: string;
  price: number;
}

export default {
  name: 'StoreItem',
  props: {
    product: {
      type: Object as () => Product,
      required: true
    }
  }
}
</script>
