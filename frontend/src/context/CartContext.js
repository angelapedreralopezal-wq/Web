import React, { createContext, useContext, useState, useEffect } from 'react';
import { addToCart, getCart, removeFromCart } from '../services/api';

const CartContext = createContext();

export const useCart = () => {
  const context = useContext(CartContext);
  if (!context) {
    throw new Error('useCart must be used within a CartProvider');
  }
  return context;
};

export const CartProvider = ({ children }) => {
  const [cart, setCart] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Generar o obtener session_id
  const getSessionId = () => {
    let sessionId = localStorage.getItem('session_id');
    if (!sessionId) {
      sessionId = `session_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`;
      localStorage.setItem('session_id', sessionId);
    }
    return sessionId;
  };

  // Cargar carrito desde backend
  const loadCart = async () => {
    setLoading(true);
    setError(null);
    try {
      const sessionId = getSessionId();
      const response = await getCart(sessionId);
      setCart(response.data.items || []);
    } catch (err) {
      setError('Error al cargar el carrito');
    } finally {
      setLoading(false);
    }
  };

  // Agregar producto al carrito
  const addItem = async (productId, quantity = 1) => {
    try {
      const sessionId = getSessionId();
      await addToCart({ session_id: sessionId, product_id: parseInt(productId), quantity });
      // Recargar el carrito después de agregar exitosamente
      loadCart();
    } catch (err) {
      setError('Error al agregar al carrito');
    }
  };

  // Remover producto del carrito
  const removeItem = async (productId) => {
    try {
      const sessionId = getSessionId();
      await removeFromCart(sessionId, parseInt(productId));
      setCart(prev => prev.filter(item => item.product_id !== parseInt(productId)));
    } catch (err) {
      setError('Error al remover del carrito');
    }
  };

  useEffect(() => {
    loadCart();
  }, []);

  return (
    <CartContext.Provider value={{ cart, loading, error, addItem, removeItem, loadCart }}>
      {children}
    </CartContext.Provider>
  );
};