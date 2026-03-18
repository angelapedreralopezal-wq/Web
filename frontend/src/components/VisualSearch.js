import React, { useState } from 'react';
import { searchSimilar } from '../services/api';

const VisualSearch = () => {
  const [file, setFile] = useState(null);
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleDrop = (e) => {
    e.preventDefault();
    const droppedFile = e.dataTransfer.files[0];
    if (droppedFile) setFile(droppedFile);
  };

  const handleSubmit = async () => {
    if (!file) return;
    setLoading(true);
    setError(null);
    const formData = new FormData();
    formData.append('image', file);
    try {
      const response = await searchSimilar(formData);
      setResults(response.data.results);
    } catch (err) {
      setError('Error en búsqueda visual');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container mx-auto p-4">
      <div
        onDrop={handleDrop}
        onDragOver={(e) => e.preventDefault()}
        className="border-2 border-dashed p-8 text-center"
      >
        {file ? <p>Archivo: {file.name}</p> : <p>Arrastra una imagen aquí</p>}
        <input type="file" onChange={(e) => setFile(e.target.files[0])} className="mt-4" />
      </div>
      <button onClick={handleSubmit} className="bg-blue-500 text-white px-4 py-2 mt-4">Buscar</button>
      {loading && <div className="text-center mt-4">Buscando... (puede tardar)</div>}
      {error && <div className="text-center text-red-500 mt-4">{error}</div>}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mt-4">
        {results.map((result, index) => (
          <div key={index} className="border p-4">
            <img src={result.image} alt={result.name} className="w-full h-48 object-cover" />
            <h3>{result.name}</h3>
          </div>
        ))}
      </div>
    </div>
  );
};

export default VisualSearch;