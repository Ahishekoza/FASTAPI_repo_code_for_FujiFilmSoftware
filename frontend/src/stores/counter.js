import { reactive, ref } from 'vue'
import { defineStore } from 'pinia'
import { api } from '../../baseURL'

export const useFetchStoreUsers = defineStore('fetchUsersData', () => {
  const dataSchema = reactive({
    data: null,
    loading: false,
    error: null,
  })
  const lastFetched = ref(null)
  const CACHE_DURATION = 60 * 1000

  const fetch_users = async (force = false) => {
    const now = Date.now()
    if(!force && lastFetched.value && (now - lastFetched.value < CACHE_DURATION)){
      console.log("Using cache to fetch users")
      return
    }

    console.log("Fetching using api")
    dataSchema.loading = true
    dataSchema.error = null
    try {
      const result = await api.get("/v1/users/")
      dataSchema.data = result?.data
      lastFetched.value = now
    } catch (error) {
      dataSchema.error = error?.message
    } finally {
      dataSchema.loading = false
    }
  }

  const add_user = async (url, payload ,filetype = false) => {
    dataSchema.loading = true
    dataSchema.error = null
    let result
    try {
      if (filetype){
        const formdata = new FormData()
        formdata.append('file',payload)
        result =  await api.post(url,formdata,{
          headers:{
            'Content-Type': 'multipart/form-data'
          }
        })
      }
      else{
        result  = await api.post(url,payload)
      }
      // Update dataSchema.data directly if already fetched
      if (dataSchema.data) dataSchema.data.push(result.data?.message)
      return result?.data
    } catch (error) {
      dataSchema.error = error?.message
    } finally {
      dataSchema.loading = false
    }
  }

  return { dataSchema, fetch_users, add_user, lastFetched }
}, {
  persist: {
    key: 'users-store',       // key in localStorage
    paths: ['data', 'lastFetched'], // which state to persist
    storage: localStorage,     // default is localStorage
  }
})
