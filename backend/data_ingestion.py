import kagglehub
import pandas as pd
import os
import json
import random
# import services.clip_service  # Quitado para evitar circular import

# Descargar dataset
path = kagglehub.dataset_download("paramaggarwal/fashion-product-images-small")
print(f"Dataset descargado en: {path}")

# Cargar styles.csv
styles_path = os.path.join(path, 'styles.csv')
df = pd.read_csv(styles_path, on_bad_lines='skip')  # Manejar filas malformadas

# Rango de precios por masterCategory
price_ranges = {
    'Apparel': (10, 100),
    'Accessories': (5, 50),
    'Footwear': (20, 150),
    'Personal Care': (5, 30),
    'Free Items': (0, 10),
    'Sporting Goods': (15, 80),
    'Home': (10, 60)
}

def assign_price(master_category):
    if master_category in price_ranges:
        min_price, max_price = price_ranges[master_category]
        return round(random.uniform(min_price, max_price), 2)
    else:
        return round(random.uniform(10, 50), 2)  # Default

# Función para cargar productos
def load_real_products(limit=1000):  # Limitar para testing
    products = []
    count = 0
    for _, row in df.iterrows():
        if count >= limit:
            break
        try:
            product_id = int(row['id'])
            name = row.get('productDisplayName', f'Product {product_id}')
            master_category = row.get('masterCategory', 'Apparel')
            sub_category = row.get('subCategory', '')
            article_type = row.get('articleType', '')
            base_colour = row.get('baseColour', 'Unknown')
            season = row.get('season', '')
            year = row.get('year', '')
            usage = row.get('usage', '')

            # Construir description
            description = f"{name}. Category: {master_category}, Type: {article_type}, Color: {base_colour}, Season: {season}, Year: {year}, Usage: {usage}"

            # Sizes: no hay en dataset, usar default
            sizes = ['S', 'M', 'L', 'XL'] if master_category == 'Apparel' else ['Único']

            # Colors: usar baseColour
            colors = [base_colour] if pd.notna(base_colour) else ['Unknown']

            # Price
            price = assign_price(master_category)

            # Image URL: copiar imagen a static/images si existe
            static_images_dir = os.path.join(os.getcwd(), 'static', 'images')
            os.makedirs(static_images_dir, exist_ok=True)
            image_path = os.path.join(path, 'images', f'{product_id}.jpg')
            static_image_path = os.path.join(static_images_dir, f'{product_id}.jpg')
            if os.path.exists(image_path):
                import shutil
                shutil.copy(image_path, static_image_path)
                image_url = f'http://localhost:5000/static/images/{product_id}.jpg'
            else:
                image_url = 'https://via.placeholder.com/300?text=No+Image'

            # Category: usar articleType o masterCategory
            category = article_type.lower().replace(' ', '_') if pd.notna(article_type) else master_category.lower()

            # Embedding: omitir por ahora para velocidad
            embedding = None
            # try:
            #     if os.path.exists(image_path):
            #         emb = get_image_embedding(image_path)  # Asumir que puede manejar path local
            #         embedding = json.dumps(emb.tolist())
            # except Exception as e:
            #     print(f"Error calculando embedding para {product_id}: {e}")

            product = {
                'id': product_id,
                'name': name,
                'description': description,
                'sizes': sizes,
                'colors': colors,
                'price': price,
                'image_url': image_url,
                'category': category,
                'embedding': embedding
            }
            products.append(product)
            count += 1

        except Exception as e:
            print(f"Error procesando fila {row['id']}: {e}")
            continue

    return products