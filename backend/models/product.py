from database import db
import json

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    sizes = db.Column(db.Text, nullable=False)  # JSON list
    colors = db.Column(db.Text, nullable=False)  # JSON list
    price = db.Column(db.Float, nullable=False)
    image_url = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(50), nullable=False)  # e.g., 'tops', 'bottoms', 'dresses', 'accessories'
    embedding = db.Column(db.Text, nullable=True)  # JSON list of floats

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'sizes': json.loads(self.sizes),
            'colors': json.loads(self.colors),
            'price': self.price,
            'image_url': self.image_url,
            'category': self.category,
            'embedding': json.loads(self.embedding) if self.embedding else None
        }