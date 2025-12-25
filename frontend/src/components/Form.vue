<template>
  <div class=" w-2xl h-auto p-3 rounded-sm border border-amber-400  flex flex-col gap-2">
    <h1 class="text-red-600 text-2xl mt-2 text-center">{{ formheader.toUpperCase() }}</h1>
    <form @submit.prevent="handleFormSubmit">
      <div v-for="(items, index) in formSchema" :key="index" class="flex flex-col gap-1 ">
        <label>
          {{ items.label }}
        </label>
        <input :type="items.type" :placeholder="items.placeholder" v-model=formData[items.model]
          class="border border-yellow-800 px-2 py-1" />
      </div>
      <button type="submit"
        class="bg-green-700 border border-transparent p-1 rounded-sm text-white font-bold  float-right cursor-pointer">Submit</button>
    </form>
  </div>
</template>

<script setup>
import { defineProps } from "vue"
const props = defineProps({
  formheader: {
    type: String,
    default: "Form header"
  },
  formData:{
    type:Object,
    default:{}
  },
  formSchema:{
    type:Array,
    default:[]
  },
  handleFormSubmit:{
    type:Function,
    default:()=>{}
  }
})



</script>


<style lang="css"></style>