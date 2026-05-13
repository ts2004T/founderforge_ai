import axios from 'axios'
const api = axios.create({ baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8000/api' })
export const generateBlueprint = (payload) => api.post('/generate-blueprint', payload)
export const saveBlueprint = (payload) => api.post('/save-blueprint', payload)
export const fetchBlueprints = () => api.get('/blueprints')
