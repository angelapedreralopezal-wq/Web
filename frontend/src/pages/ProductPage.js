import React from 'react';
import { useParams } from 'react-router-dom';
import ProductDetail from '../components/ProductDetail';
import OutfitSuggestions from '../components/OutfitSuggestions';

const ProductPage = () => {
  const { id } = useParams();

  return (
    <div>
      <ProductDetail />
      <OutfitSuggestions productId={id} />
    </div>
  );
};

export default ProductPage;