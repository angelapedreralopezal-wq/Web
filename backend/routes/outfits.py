from flask import Blueprint, request, jsonify
import json

outfits_bp = Blueprint('outfits', __name__)

@outfits_bp.route('/outfits/suggest', methods=['POST'])
def suggest_outfits():
    from models.product import Product
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    try:
        if 'product_id' in data:
            product = Product.query.get_or_404(data['product_id'])
            category = product.category
        elif 'image' in data:
            # Obtener categoría de la imagen? Difícil, asumir no.
            return jsonify({'error': 'For image, provide category'}), 400
        else:
            return jsonify({'error': 'Provide product_id or image with category'}), 400
        
        # Lógica simple: sugerir combinaciones basadas en categoría
        suggestions = []
        if category == 'tops':
            bottoms = Product.query.filter(Product.category == 'bottoms').limit(3).all()
            accessories = Product.query.filter(Product.category == 'accessories').limit(2).all()
            for b in bottoms:
                for a in accessories:
                    suggestions.append({
                        'top': product.to_dict(),
                        'bottom': b.to_dict(),
                        'accessory': a.to_dict()
                    })
        elif category == 'bottoms':
            tops = Product.query.filter(Product.category == 'tops').limit(3).all()
            accessories = Product.query.filter(Product.category == 'accessories').limit(2).all()
            for t in tops:
                for a in accessories:
                    suggestions.append({
                        'top': t.to_dict(),
                        'bottom': product.to_dict(),
                        'accessory': a.to_dict()
                    })
        # Para dresses, sugerir accessories
        elif category == 'dresses':
            accessories = Product.query.filter(Product.category == 'accessories').limit(3).all()
            for a in accessories:
                suggestions.append({
                    'dress': product.to_dict(),
                    'accessory': a.to_dict()
                })
        else:
            # Accessories, sugerir tops o bottoms
            tops = Product.query.filter(Product.category == 'tops').limit(2).all()
            bottoms = Product.query.filter(Product.category == 'bottoms').limit(2).all()
            for t in tops:
                suggestions.append({
                    'top': t.to_dict(),
                    'accessory': product.to_dict()
                })
            for b in bottoms:
                suggestions.append({
                    'bottom': b.to_dict(),
                    'accessory': product.to_dict()
                })
        
        return jsonify(suggestions[:5])  # Limitar a 5 sugerencias
    except Exception as e:
        return jsonify({'error': str(e)}), 500