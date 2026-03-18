from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
import os
from dotenv import load_dotenv
import json

load_dotenv()

app = Flask(__name__)
CORS(app)  # Habilitar CORS para frontend

app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{os.path.join(os.getcwd(), "data", "products.db")}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

from database import db
db.init_app(app)

# Importar modelos después de db
from models.product import Product
from models.cart import CartItem

# Importar blueprints después
from routes.products import products_bp
from routes.search import search_bp
from routes.outfits import outfits_bp
from routes.cart import cart_bp

app.register_blueprint(products_bp)
app.register_blueprint(search_bp)
app.register_blueprint(outfits_bp)
app.register_blueprint(cart_bp)

@app.route('/')
def home():
    return {'message': 'Backend de Tienda de Ropa IA funcionando'}

# Crear DB y poblar datos reales
with app.app_context():
    db.create_all()
    if not Product.query.first():
        from data_ingestion import load_real_products
        real_products = load_real_products()
        
        for p_data in real_products:
            product = Product(
                id=p_data['id'],
                name=p_data['name'],
                description=p_data['description'],
                sizes=json.dumps(p_data['sizes']),
                colors=json.dumps(p_data['colors']),
                price=p_data['price'],
                image_url=p_data['image_url'],
                category=p_data['category'],
                embedding=p_data.get('embedding')
            )
            db.session.add(product)
        db.session.commit()

if __name__ == '__main__':
    app.run(debug=True)