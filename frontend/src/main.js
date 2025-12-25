import './assets/main.css'

import { createApp } from 'vue'
import { createPinia } from 'pinia'
import piniaPersist from 'pinia-plugin-persistedstate'

import App from './App.vue'
import router from './router'

const app = createApp(App)

const pina = createPinia()

pina.use(piniaPersist)
app.use(pina)
app.use(router)

app.mount('#app')
