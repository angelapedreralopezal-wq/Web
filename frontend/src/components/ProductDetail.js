import React, { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { getProductById } from '../services/api';
import { useCart } from '../context/CartContext';

const ProductDetail = () => {
  const { id } = useParams();
  const [product, setProduct] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const { addItem } = useCart();

  useEffect(() => {
    const fetchProduct = async () => {
      setLoading(true);
      setError(null);
      try {
        const response = await getProductById(id);
        setProduct(response.data);
      } catch (err) {
        setError('Error al cargar producto');
      } finally {
        setLoading(false);
      }
    };
    fetchProduct();
  }, [id]);

  if (loading) return <div className="text-center">Cargando producto...</div>;
  if (error) return <div className="text-center text-red-500">{error}</div>;
  if (!product) return <div className="text-center">Producto no encontrado</div>;

  return (
    <div className="container mx-auto p-4">
      <img src={product.image_url} alt={product.name} className="w-full h-96 object-cover" />
      <h1 className="text-2xl font-bold mt-4">{product.name}</h1>
      <p className="text-lg">{product.price}€</p>
      <p>{product.description}</p>
      <div className="mt-4">
        <label>Talla: </label>
        <select className="border p-2">
          {product.sizes.map(size => <option key={size}>{size}</option>)}
        </select>
      </div>
      <div className="mt-4">
        <label>Color: </label>
        <select className="border p-2">
          {product.colors.map(color => <option key={color}>{color}</option>)}
        </select>
      </div>
      <button onClick={() => addItem(product.id)} className="bg-green-500 text-white px-4 py-2 mt-4">Agregar al carrito</button>
    </div>
  );
};

export default ProductDetail;