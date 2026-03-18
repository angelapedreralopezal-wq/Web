from flask import Blueprint, request, jsonify
import json

search_bp = Blueprint('search', __name__)

@search_bp.route('/search/similar', methods=['POST'])
def search_similar():
    from models.product import Product
    from services.clip_service import get_image_embedding, find_similar_products
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    try:
        if 'product_id' in data:
            product = Product.query.get_or_404(data['product_id'])
            if not product.embedding:
                return jsonify({'error': 'Product has no embedding'}), 400
            query_emb = json.loads(product.embedding)
        elif 'image' in data:
            query_emb = get_image_embedding(data['image'])
        else:
            return jsonify({'error': 'Provide product_id or image'}), 400
        
        similar = find_similar_products(query_emb, top_n=5)
        return jsonify(similar)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@search_bp.route('/search/filter', methods=['GET'])
def search_filter():
    # Similar a get_products, pero quizás para resultados filtrados
    # Por simplicidad, redirigir a products
    from routes.products import get_products
    return get_products()