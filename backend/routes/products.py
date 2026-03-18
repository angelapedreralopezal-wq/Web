from flask import Blueprint, request, jsonify
from database import db
import json

products_bp = Blueprint('products', __name__)

@products_bp.route('/products', methods=['GET'])
def get_products():
    from models.product import Product
    category = request.args.get('category')
    color = request.args.get('color')
    price_min = request.args.get('price_min', type=float)
    price_max = request.args.get('price_max', type=float)
    
    query = Product.query
    
    if category:
        query = query.filter(Product.category == category)
    if color:
        # Filtrar productos donde color esté en la lista de colores
        query = query.filter(Product.colors.contains(f'"{color}"'))
    if price_min is not None:
        query = query.filter(Product.price >= price_min)
    if price_max is not None:
        query = query.filter(Product.price <= price_max)
    
    products = query.all()
    return jsonify([p.to_dict() for p in products])

@products_bp.route('/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    from models.product import Product
    product = Product.query.get_or_404(product_id)
    return jsonify(product.to_dict())

@products_bp.route('/products', methods=['POST'])
def add_product():
    from models.product import Product
    from services.clip_service import get_image_embedding
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    try:
        product = Product(
            name=data['name'],
            description=data['description'],
            sizes=json.dumps(data['sizes']),
            colors=json.dumps(data['colors']),
            price=data['price'],
            image_url=data['image_url'],
            category=data['category']
        )
        
        # Calcular embedding si hay image_url
        if data.get('image_url'):
            embedding = get_image_embedding(data['image_url'])
            product.embedding = json.dumps(embedding.tolist())
        
        db.session.add(product)
        db.session.commit()
        return jsonify(product.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500