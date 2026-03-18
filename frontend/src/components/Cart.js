import React from 'react';
import { useCart } from '../context/CartContext';

const Cart = ({ isOpen, onClose }) => {
  const { cart, loading, error, removeItem } = useCart();

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex justify-end">
      <div className="bg-white w-80 h-full p-4 overflow-y-auto">
        <button onClick={onClose} className="float-right">X</button>
        <h2 className="text-xl font-bold mb-4">Carrito</h2>
        {loading && <p>Cargando...</p>}
        {error && <p className="text-red-500">{error}</p>}
        {cart.map(item => (
          <div key={item.product_id} className="border-b py-2 flex justify-between">
            <span>Producto {item.product_id} (x{item.quantity})</span>
            <button onClick={() => removeItem(item.product_id)} className="text-red-500">Remover</button>
          </div>
        ))}
      </div>
    </div>
  );
};

export default Cart;