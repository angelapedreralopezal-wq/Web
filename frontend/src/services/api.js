import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:5000', // Ajusta si el backend corre en otro puerto
  headers: {
    'Content-Type': 'application/json',
  },
});

// Funciones para productos
export const getProducts = (params = {}) => api.get('/products', { params });
export const getProductById = (id) => api.get(`/products/${id}`);

// Funciones para búsqueda
export const searchSimilar = (data) => api.post('/search/similar', data);
export const filterSearch = (params = {}) => api.get('/search/filter', { params });

// Funciones para outfits
export const suggestOutfits = (data) => api.post('/outfits/suggest', data);

// Funciones para carrito
export const addToCart = (data) => api.post('/cart', data);
export const getCart = (sessionId) => api.get(`/cart/${sessionId}`);
export const removeFromCart = (sessionId, productId) => api.delete(`/cart/${sessionId}/${productId}`);

export default api;