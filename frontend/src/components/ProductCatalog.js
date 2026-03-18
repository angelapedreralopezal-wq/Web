import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { getProducts } from '../services/api';

const ProductCatalog = () => {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [filters, setFilters] = useState({ category: '', color: '', minPrice: '', maxPrice: '' });

  const fetchProducts = async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await getProducts(filters);
      setProducts(response.data);
    } catch (err) {
      setError('Error al cargar productos');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchProducts();
  }, [filters]);

  const handleFilterChange = (e) => {
    setFilters({ ...filters, [e.target.name]: e.target.value });
  };

  if (loading) return <div className="text-center">Cargando productos...</div>;
  if (error) return <div className="text-center text-red-500">{error} <button onClick={fetchProducts} className="ml-2 underline">Reintentar</button></div>;

  return (
    <div className="container mx-auto p-4">
      <div className="mb-4 flex flex-wrap gap-4">
        <input name="category" value={filters.category} placeholder="Categoría" onChange={handleFilterChange} className="border p-2" />
        <input name="color" value={filters.color} placeholder="Color" onChange={handleFilterChange} className="border p-2" />
        <input name="minPrice" value={filters.minPrice} placeholder="Precio min" onChange={handleFilterChange} className="border p-2" />
        <input name="maxPrice" value={filters.maxPrice} placeholder="Precio max" onChange={handleFilterChange} className="border p-2" />
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {products.map(product => (
          <div key={product.id} className="border p-4 rounded">
            <img src={product.image_url} alt={product.name} className="w-full h-48 object-cover" />
            <h3 className="text-lg font-bold">{product.name}</h3>
            <p>{product.price}€</p>
            <Link to={`/product/${product.id}`} className="bg-blue-500 text-white px-4 py-2 mt-2 inline-block">Ver detalle</Link>
          </div>
        ))}
      </div>
    </div>
  );
};

export default ProductCatalog;