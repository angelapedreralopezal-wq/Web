import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { CartProvider } from './context/CartContext';
import Home from './pages/Home';
import ProductPage from './pages/ProductPage';
import SearchPage from './pages/SearchPage';
import Cart from './components/Cart';

function App() {
  const [cartOpen, setCartOpen] = useState(false);

  return (
    <CartProvider>
      <Router>
        <div className="min-h-screen bg-gray-100">
          <nav className="bg-white shadow p-4 flex justify-between">
            <h1 className="text-xl font-bold">Tienda de Ropa IA</h1>
            <button onClick={() => setCartOpen(true)} className="bg-blue-500 text-white px-4 py-2">Carrito</button>
          </nav>
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/product/:id" element={<ProductPage />} />
            <Route path="/search" element={<SearchPage />} />
          </Routes>
          <Cart isOpen={cartOpen} onClose={() => setCartOpen(false)} />
        </div>
      </Router>
    </CartProvider>
  );
}

export default App;