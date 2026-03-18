import requests
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import os
import json
from models.product import Product
from app import db

HUGGINGFACE_API_KEY = os.getenv('HUGGINGFACE_API_KEY')
MODEL_URL = "https://api-inference.huggingface.co/models/openai/clip-vit-base-patch32"

def get_image_embedding(image_input):
    """
    Obtiene el embedding vectorial de una imagen usando Hugging Face CLIP API.
    image_input puede ser una URL o base64 string.
    """
    headers = {"Authorization": f"Bearer {HUGGINGFACE_API_KEY}"}
    
    if image_input.startswith('http'):
        # Es URL
        payload = {"inputs": image_input}
    else:
        # Asumir base64
        payload = {"inputs": {"data": image_input}}
    
    response = requests.post(MODEL_URL, headers=headers, json=payload)
    if response.status_code != 200:
        raise Exception(f"Error en API de Hugging Face: {response.text}")
    
    data = response.json()
    if isinstance(data, list) and 'image_embeds' in data[0]:
        return np.array(data[0]['image_embeds'][0])  # Asumiendo que es lista de listas
    else:
        raise Exception("Respuesta inesperada de la API")

def find_similar_products(query_embedding, top_n=5):
    """
    Encuentra productos similares basados en similitud coseno con el embedding de consulta.
    """
    products = Product.query.filter(Product.embedding.isnot(None)).all()
    similarities = []
    
    for product in products:
        prod_emb = np.array(json.loads(product.embedding))
        sim = cosine_similarity([query_embedding], [prod_emb])[0][0]
        similarities.append((product, sim))
    
    # Ordenar por similitud descendente
    similarities.sort(key=lambda x: x[1], reverse=True)
    
    return [{'product': prod.to_dict(), 'similarity': sim} for prod, sim in similarities[:top_n]]