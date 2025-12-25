<template>
    <div class="flex flex-col gap-5">
        <FormVue :form-data="formData" :handle-form-submit="handleFormSubmit" :form-schema="formSchema" />
        <div class="mb-5">
            <label htmlFor="file" class="p-2 border border-amber-700 rounded-sm cursor-pointer">Upload File</label>
            <input id="file" type="file"  class="hidden" @change="handleFileUpload" />
        </div>
    </div>
    <div v-if="fetchstoreusers.dataSchema.loading">
        Its Loading...
    </div>
    <div v-else>
        {{ fetchstoreusers.dataSchema.data }}
    </div>
</template>

<script setup>
import FormVue from '@/components/Form.vue';
import { onMounted, reactive } from "vue"
import { useFetchStoreUsers } from '@/stores/counter';

const fetchstoreusers = useFetchStoreUsers()

onMounted(() => {
    fetchstoreusers.fetch_users()
})

const formData = reactive({
    username: "",
    email: "",
    password: "",
});

const formSchema = reactive([
    {
        label: "Username",
        model: "username",
        type: "text",
        placeholder: "Enter your name..."
    },
    {
        label: "Email",
        model: "email",
        type: "email",
        placeholder: "Enter your email..."
    },
    {
        label: "Password",
        model: "password",
        type: "text",
        placeholder: "Enter your password..."
    }
])

const handleFormSubmit = async () => {
    console.log("form submited", { ...formData })
    const result = await fetchstoreusers.add_user("/v1/users/", { ...formData })
    console.log(result?.message)
    Object.keys(formData).forEach((value) => formData[value] = "")
}

const handleFileUpload = async (event) => {
    const file = event.target.files[0]
    const result = await fetchstoreusers.add_user("/v1/users/upload-excel/add-users", file,true)
    console.log(result?.message)
}
</script>


<style lang="css"></style>