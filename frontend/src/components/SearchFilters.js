import React, { useState, useEffect } from 'react';
import { filterSearch } from '../services/api';

const SearchFilters = ({ onResults }) => {
  const [filters, setFilters] = useState({ color: '', type: '', minPrice: '', maxPrice: '' });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const applyFilters = async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await filterSearch(filters);
      onResults(response.data);
    } catch (err) {
      setError('Error al filtrar');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    applyFilters();
  }, [filters]);

  const handleChange = (e) => {
    setFilters({ ...filters, [e.target.name]: e.target.value });
  };

  return (
    <div className="p-4 border">
      <h3>Filtros</h3>
      <input name="color" placeholder="Color" onChange={handleChange} className="border p-2 block mb-2" />
      <input name="type" placeholder="Tipo" onChange={handleChange} className="border p-2 block mb-2" />
      <input name="minPrice" placeholder="Precio min" onChange={handleChange} className="border p-2 block mb-2" />
      <input name="maxPrice" placeholder="Precio max" onChange={handleChange} className="border p-2 block mb-2" />
      {loading && <p>Cargando...</p>}
      {error && <p className="text-red-500">{error}</p>}
    </div>
  );
};

export default SearchFilters;