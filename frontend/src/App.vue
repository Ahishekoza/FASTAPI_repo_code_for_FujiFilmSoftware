<script setup>
import { reactive } from "vue"
import {RouterView} from "vue-router"
const navItems = reactive(["Add Todos", "View Todos"])
</script>

<template>
  <div class="w-screen h-full bg-sky-700">
    <nav class="w-full p-5 text-white font-bold">
      <div class="flex flex-row gap-2">
        <span v-for="(key, index) in navItems" :key="index"
          class=" border border-amber-200  rounded-sm p-1 cursor-pointer">{{ key }}</span>
      </div>
    </nav>
  </div>
  <main class="p-2 h-full">
    <RouterView/>
  </main>
</template>

<style lang="css" scoped></style>
