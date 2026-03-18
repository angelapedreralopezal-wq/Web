import React, { useState } from 'react';
import { suggestOutfits } from '../services/api';

const OutfitSuggestions = ({ productId }) => {
  const [outfits, setOutfits] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const fetchSuggestions = async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await suggestOutfits({ product_id: productId });
      setOutfits(response.data?.suggestions || []);
    } catch (err) {
      setError('Error al sugerir outfits');
      setOutfits([]);
    } finally {
      setLoading(false);
    }
  };

  React.useEffect(() => {
    if (productId) fetchSuggestions();
  }, [productId]);

  if (loading) return <div>Cargando sugerencias...</div>;
  if (error) return <div className="text-red-500">{error}</div>;
  if (!Array.isArray(outfits)) return <div>No hay sugerencias disponibles</div>;

  return (
    <div className="overflow-x-auto flex space-x-4 p-4">
      {outfits.map((outfit, index) => (
        <div key={index} className="flex-shrink-0 w-64 border p-4">
          <h4>Outfit {index + 1}</h4>
          {outfit.items && outfit.items.map(item => (
            <div key={item.id}>
              <img src={item.image} alt={item.name} className="w-20 h-20 object-cover" />
              <p>{item.name}</p>
            </div>
          ))}
        </div>
      ))}
    </div>
  );
};

export default OutfitSuggestions;