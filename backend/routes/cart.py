from flask import Blueprint, request, jsonify
from database import db

cart_bp = Blueprint('cart', __name__)

@cart_bp.route('/cart', methods=['POST'])
def add_to_cart():
    from models.cart import CartItem
    data = request.get_json()
    if not data or 'session_id' not in data or 'product_id' not in data:
        return jsonify({'error': 'session_id and product_id required'}), 400
    
    try:
        item = CartItem(
            session_id=data['session_id'],
            product_id=data['product_id'],
            quantity=data.get('quantity', 1)
        )
        db.session.add(item)
        db.session.commit()
        return jsonify(item.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@cart_bp.route('/cart/<session_id>', methods=['GET'])
def get_cart(session_id):
    from models.cart import CartItem
    items = CartItem.query.filter_by(session_id=session_id).all()
    return jsonify([i.to_dict() for i in items])

@cart_bp.route('/cart/<session_id>/<int:product_id>', methods=['DELETE'])
def remove_from_cart(session_id, product_id):
    from models.cart import CartItem
    item = CartItem.query.filter_by(session_id=session_id, product_id=product_id).first()
    if not item:
        return jsonify({'error': 'Item not found'}), 404
    
    try:
        db.session.delete(item)
        db.session.commit()
        return jsonify({'message': 'Removed'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500