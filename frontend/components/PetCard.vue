<template>
  <div class="pet-card">
    <img :src="pet.image" :alt="pet.name">
    <h3>{{ pet.name }}</h3>
    <p>{{ pet.description }}</p>
    <div class="pet-info">
      <span>{{ pet.age }}</span>
      <span>{{ pet.breed }}</span>
    </div>
    <button class="adopt-button">Adoptar</button>
  </div>
</template>

<script lang="ts">
interface Pet {
  name: string;
  description: string;
  image: string;
  age: string;
  breed: string;
}

export default {
  name: 'PetCard',
  props: {
    pet: {
      type: Object as () => Pet,
      required: true
    }
  }
}
</script>
